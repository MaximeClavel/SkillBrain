#!/usr/bin/env python3
"""Normalise un export de conversations IA dans un format commun.

Usage :
  python3 normaliser.py normaliser <export> [--source auto|claude|chatgpt|gemini|texte] [--sortie .skillbrain]
  python3 normaliser.py lister [--sortie .skillbrain] [--tout]
  python3 normaliser.py marquer <id> [<id>...] [--sortie .skillbrain]

<export> : un ZIP, un dossier, un fichier JSON/HTML ou un fichier texte/Markdown.

Sortie (dans --sortie, ignoré par git) :
  normalise/<source>/<id>.json   une conversation : {id, source, titre, date, messages:[{role, texte, date}]}
  index.json                     liste légère (id, titre, date, nb de messages, longueur) pour repérer les sujets
  etat.json                      ids déjà traités, pour relancer sans doublons

L'IA ne lit jamais l'export brut : elle lit index.json, puis seulement les conversations utiles.
"""
import argparse
import html.parser
import json
import re
import sys
import zipfile
from datetime import datetime, timezone
from pathlib import Path


def iso(valeur):
    if valeur in (None, ""):
        return ""
    if isinstance(valeur, (int, float)):
        return datetime.fromtimestamp(valeur, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    return str(valeur)


def slug(texte):
    return re.sub(r"[^a-zA-Z0-9_-]+", "-", str(texte)).strip("-")[:80] or "sans-id"


# --- Claude : liste de conversations, chacune avec chat_messages -------------
def parse_claude(donnees):
    for conv in donnees:
        messages = []
        for m in conv.get("chat_messages", []):
            texte = m.get("text") or "\n".join(
                b.get("text", "") for b in m.get("content", []) if isinstance(b, dict))
            role = "user" if m.get("sender") == "human" else "assistant"
            if texte.strip():
                messages.append({"role": role, "texte": texte.strip(), "date": iso(m.get("created_at"))})
        yield {"id": conv.get("uuid", ""), "titre": conv.get("name") or "(sans titre)",
               "date": iso(conv.get("created_at")), "messages": messages}


# --- ChatGPT : arbre `mapping`, on suit la branche active (current_node) -----
def parse_chatgpt(donnees):
    for conv in donnees:
        mapping = conv.get("mapping", {})
        chaine, noeud = [], conv.get("current_node")
        while noeud and noeud in mapping:
            chaine.append(mapping[noeud])
            noeud = mapping[noeud].get("parent")
        messages = []
        for n in reversed(chaine):
            m = n.get("message")
            if not m:
                continue
            role = m.get("author", {}).get("role")
            if role not in ("user", "assistant"):
                continue  # on ignore system et tool
            parts = m.get("content", {}).get("parts") or []
            texte = "\n".join(p for p in parts if isinstance(p, str)).strip()
            if texte:
                messages.append({"role": role, "texte": texte, "date": iso(m.get("create_time"))})
        yield {"id": conv.get("id") or conv.get("conversation_id", ""),
               "titre": conv.get("title") or "(sans titre)",
               "date": iso(conv.get("create_time")), "messages": messages}


# --- Gemini (Takeout, HTML) : au mieux, la structure réelle reste à vérifier --
class _Texte(html.parser.HTMLParser):
    def __init__(self):
        super().__init__()
        self.blocs, self._cur, self._cell = [], [], False

    def handle_starttag(self, tag, attrs):
        if tag == "div" and "content-cell" in dict(attrs).get("class", ""):
            self._cell, self._cur = True, []

    def handle_endtag(self, tag):
        if tag == "div" and self._cell:
            texte = " ".join("".join(self._cur).split())
            if texte:
                self.blocs.append(texte)
            self._cell = False

    def handle_data(self, data):
        if self._cell:
            self._cur.append(data)


def parse_gemini(texte_html, nom):
    p = _Texte()
    p.feed(texte_html)
    for i, bloc in enumerate(p.blocs):
        yield {"id": f"{slug(nom)}-{i}", "titre": bloc[:60], "date": "",
               "messages": [{"role": "user", "texte": bloc, "date": ""}]}


# --- Texte ou Markdown collé : une seule conversation -----------------------
def parse_texte(texte, nom):
    yield {"id": slug(nom), "titre": nom, "date": "",
           "messages": [{"role": "user", "texte": texte.strip(), "date": ""}]}


def lire_entrees(chemin):
    """Renvoie [(nom, contenu texte)] pour un ZIP, un dossier ou un fichier."""
    p = Path(chemin)
    if p.suffix == ".zip":
        with zipfile.ZipFile(p) as z:
            return [(n, z.read(n).decode("utf-8", "replace")) for n in z.namelist()
                    if n.lower().endswith((".json", ".html", ".md", ".txt"))]
    if p.is_dir():
        return [(str(f.relative_to(p)), f.read_text(encoding="utf-8", errors="replace"))
                for f in sorted(p.rglob("*")) if f.suffix.lower() in (".json", ".html", ".md", ".txt")]
    return [(p.name, p.read_text(encoding="utf-8", errors="replace"))]


def detecter(nom, contenu):
    if nom.lower().endswith(".json"):
        try:
            donnees = json.loads(contenu)
        except ValueError:
            return None, None
        if isinstance(donnees, list) and donnees:
            premier = donnees[0]
            if isinstance(premier, dict) and "chat_messages" in premier:
                return "claude", donnees
            if isinstance(premier, dict) and "mapping" in premier:
                return "chatgpt", donnees
        return None, None
    if nom.lower().endswith(".html"):
        return "gemini", contenu
    return "texte", contenu


def normaliser(args):
    sortie = Path(args.sortie)
    index_path, etat_path = sortie / "index.json", sortie / "etat.json"
    index = {c["id"]: c for c in json.loads(index_path.read_text())} if index_path.exists() else {}
    total = 0
    for nom, contenu in lire_entrees(args.export):
        source, donnees = (args.source, None) if args.source != "auto" else (None, None)
        if args.source == "auto":
            source, donnees = detecter(nom, contenu)
            if source is None:
                continue
        else:
            source = args.source
            donnees = json.loads(contenu) if source in ("claude", "chatgpt") else contenu
        if source == "claude":
            convs = parse_claude(donnees)
        elif source == "chatgpt":
            convs = parse_chatgpt(donnees)
        elif source == "gemini":
            convs = parse_gemini(donnees, nom)
        else:
            convs = parse_texte(donnees, Path(nom).stem)
        dossier = sortie / "normalise" / source
        dossier.mkdir(parents=True, exist_ok=True)
        for c in convs:
            if not c["messages"]:
                continue
            c["id"] = f"{source}-{slug(c['id'] or c['titre'])}"
            c["source"] = source
            (dossier / f"{c['id']}.json").write_text(
                json.dumps(c, ensure_ascii=False, indent=1), encoding="utf-8")
            index[c["id"]] = {"id": c["id"], "source": source, "titre": c["titre"], "date": c["date"],
                              "messages": len(c["messages"]),
                              "longueur": sum(len(m["texte"]) for m in c["messages"])}
            total += 1
    sortie.mkdir(parents=True, exist_ok=True)
    index_path.write_text(json.dumps(list(index.values()), ensure_ascii=False, indent=1), encoding="utf-8")
    if not etat_path.exists():
        etat_path.write_text(json.dumps({"traitees": []}), encoding="utf-8")
    print(f"{total} conversations normalisées → {sortie}/ ({len(index)} au total dans l'index)")


def lister(args):
    sortie = Path(args.sortie)
    index = json.loads((sortie / "index.json").read_text())
    traitees = set(json.loads((sortie / "etat.json").read_text())["traitees"])
    for c in sorted(index, key=lambda c: c["date"]):
        fait = c["id"] in traitees
        if fait and not args.tout:
            continue
        print(f"{'[x]' if fait else '[ ]'} {c['id']} | {c['date'][:10]} | {c['messages']} msg | {c['titre']}")


def marquer(args):
    etat_path = Path(args.sortie) / "etat.json"
    etat = json.loads(etat_path.read_text())
    etat["traitees"] = sorted(set(etat["traitees"]) | set(args.ids))
    etat_path.write_text(json.dumps(etat, indent=1), encoding="utf-8")
    print(f"{len(args.ids)} conversation(s) marquée(s) comme traitées.")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    n = sub.add_parser("normaliser")
    n.add_argument("export")
    n.add_argument("--source", default="auto", choices=["auto", "claude", "chatgpt", "gemini", "texte"])
    n.add_argument("--sortie", default=".skillbrain")
    n.set_defaults(f=normaliser)
    l = sub.add_parser("lister")
    l.add_argument("--sortie", default=".skillbrain")
    l.add_argument("--tout", action="store_true")
    l.set_defaults(f=lister)
    m = sub.add_parser("marquer")
    m.add_argument("ids", nargs="+")
    m.add_argument("--sortie", default=".skillbrain")
    m.set_defaults(f=marquer)
    args = ap.parse_args()
    args.f(args)


if __name__ == "__main__":
    sys.exit(main())
