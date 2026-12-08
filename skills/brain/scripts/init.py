#!/usr/bin/env python3
"""Pose le squelette d'un Brain vierge dans un dépôt existant.

Usage : python3 init.py <dossier_du_depot> [--nom "Mon Brain"] [--langue français]
Copie template/ sans écraser aucun fichier existant, remplace {{nom}}, {{langue}} et {{date}}
dans README.md, AGENTS.md et index.md. Affiche les fichiers créés et ceux ignorés.
"""
import argparse
import shutil
import sys
from datetime import date
from pathlib import Path

TEMPLATE = Path(__file__).resolve().parents[3] / "template"
A_REMPLIR = {"README.md", "AGENTS.md", "index.md"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("depot")
    ap.add_argument("--nom", default="Mon Brain")
    ap.add_argument("--langue", default="français")
    args = ap.parse_args()
    depot = Path(args.depot)
    if not (depot / ".git").exists():
        sys.exit(f"{depot} n'est pas un dépôt git : fournis le dépôt GitHub cloné.")
    crees, ignores = [], []
    for source in sorted(TEMPLATE.rglob("*")):
        if source.is_dir():
            continue
        rel = source.relative_to(TEMPLATE)
        cible = depot / rel
        if cible.exists():
            ignores.append(rel.as_posix())
            continue
        cible.parent.mkdir(parents=True, exist_ok=True)
        if rel.as_posix() in A_REMPLIR:
            texte = (source.read_text(encoding="utf-8")
                     .replace("{{nom}}", args.nom).replace("{{langue}}", args.langue)
                     .replace("{{date}}", date.today().isoformat()))
            cible.write_text(texte, encoding="utf-8")
        else:
            shutil.copy2(source, cible)
        crees.append(rel.as_posix())
    print(f"{len(crees)} fichier(s) créé(s), {len(ignores)} déjà présent(s) et conservé(s).")
    for r in ignores:
        print(f"  conservé : {r}")


if __name__ == "__main__":
    main()
