#!/usr/bin/env python3
"""Entretien du Brain : liens cassés, notes orphelines, frontmatter manquant.

Usage : python3 outils/verifier.py
Code de sortie 1 s'il y a des liens cassés, 0 sinon.
"""
import re
import sys
from pathlib import Path
from urllib.parse import unquote

RACINE = Path(__file__).resolve().parent.parent
DOSSIERS_IGNORES = {".git", ".obsidian", ".trash", "templates", "outils", ".skillbrain"}
FICHIERS_HUBS = {"index.md", "README.md", "CLAUDE.md", "AGENTS.md"}
LIEN = re.compile(r"\[[^\]]*\]\(\s*<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\s*\)")


def fichiers_markdown():
    for chemin in sorted(RACINE.rglob("*.md")):
        if chemin.relative_to(RACINE).parts[0] in DOSSIERS_IGNORES:
            continue
        yield chemin


def sans_code(texte):
    texte = re.sub(r"```.*?```", "", texte, flags=re.S)
    return re.sub(r"`[^`\n]*`", "", texte)


def main():
    notes = list(fichiers_markdown())
    liens_entrants = {note: 0 for note in notes}
    casses, sans_frontmatter = [], []

    for note in notes:
        texte = note.read_text(encoding="utf-8")
        if note.name not in FICHIERS_HUBS and not texte.startswith("---\n"):
            sans_frontmatter.append(note)
        for cible in LIEN.findall(sans_code(texte)):
            if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", cible) or cible.startswith("#"):
                continue  # URL externe ou ancre interne
            destination = (note.parent / unquote(cible.split("#")[0])).resolve()
            if not destination.exists():
                casses.append((note, cible))
            elif destination in liens_entrants and destination != note:
                liens_entrants[destination] += 1

    orphelines = [
        note for note, n in liens_entrants.items()
        if n == 0 and note.name not in FICHIERS_HUBS
    ]

    def rel(p):
        return p.relative_to(RACINE).as_posix()

    print(f"{len(notes)} fichiers analysés.\n")
    print(f"Liens cassés : {len(casses)}")
    for note, cible in casses:
        print(f"  - {rel(note)} → {cible}")
    print(f"Notes orphelines : {len(orphelines)}")
    for note in orphelines:
        print(f"  - {rel(note)}")
    print(f"Notes sans frontmatter : {len(sans_frontmatter)}")
    for note in sans_frontmatter:
        print(f"  - {rel(note)}")

    return 1 if casses else 0


if __name__ == "__main__":
    sys.exit(main())
