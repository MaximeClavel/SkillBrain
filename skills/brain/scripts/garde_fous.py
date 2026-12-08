#!/usr/bin/env python3
"""Filtre « ne jamais stocker » : cherche des secrets dans des fichiers avant commit.

Usage : python3 garde_fous.py <fichier_ou_dossier> [...]
Code de sortie 1 si un motif sensible est trouvé (le motif est signalé, jamais affiché en entier).
"""
import re
import sys
from pathlib import Path

MOTIFS = {
    "clé d'API (sk-…)": r"\bsk-[A-Za-z0-9_-]{20,}",
    "jeton GitHub": r"\bgh[pousr]_[A-Za-z0-9]{30,}",
    "clé AWS": r"\bAKIA[0-9A-Z]{16}\b",
    "clé privée": r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
    "mot de passe déclaré": r"(?i)\b(mot de passe|password|passwd|mdp)\s*[:=]\s*\S{4,}",
    "carte bancaire": r"(?<![\w-])(?:\d[ -]?){15}\d(?![\w-])",
    "IBAN": r"\b[A-Z]{2}\d{2}(?: ?[A-Z0-9]{4}){3,7}\b",
    "NIR / SIN": r"\b(?:\d{3}[ -]\d{3}[ -]\d{3}|[12] ?\d{2} ?\d{2} ?\d{2} ?\d{3} ?\d{3})\b",
}


def main():
    cibles = [Path(a) for a in sys.argv[1:]] or [Path(".")]
    trouves = 0
    for cible in cibles:
        fichiers = [cible] if cible.is_file() else [
            f for f in cible.rglob("*")
            if f.is_file() and ".git" not in f.parts and ".skillbrain" not in f.parts
            and f.suffix in (".md", ".txt", ".json")]
        for f in fichiers:
            texte = f.read_text(encoding="utf-8", errors="replace")
            for nom, motif in MOTIFS.items():
                for m in re.finditer(motif, texte):
                    ligne = texte.count("\n", 0, m.start()) + 1
                    print(f"{f}:{ligne}: {nom} ({m.group(0)[:4]}…)")
                    trouves += 1
    print(f"{trouves} motif(s) sensible(s) trouvé(s).")
    return 1 if trouves else 0


if __name__ == "__main__":
    sys.exit(main())
