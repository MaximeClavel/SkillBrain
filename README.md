# SkillBrain

Un skill qui recrée un **Brain** (un second cerveau en Markdown, méthode PARA) à partir de n'importe quelle conversation d'IA.

Tu fournis un dépôt GitHub ; le skill le remplit avec ce que l'IA sait déjà de toi, avec ce que tes autres IA (ChatGPT, Gemini, Claude…) savent, puis avec l'historique de tes conversations. Un tableau de bord de liens est proposé en option.

Format : [Agent Skills](https://agentskills.io) (`SKILL.md` + scripts + références), utilisable par toute IA qui le supporte.

## Contenu

```
skills/brain/
├─ SKILL.md        modes init et ingest, règles, pipeline en six étapes
├─ references/     PARA, conventions, prompt d'export, procédures d'export, tableau de bord
└─ scripts/        init.py, normaliser.py, garde_fous.py, verifier.py
template/          squelette d'un Brain vierge (PARA, AGENTS.md, modèles, config Obsidian)
exemples/          mini-exports fictifs (Claude, ChatGPT) pour tester les parseurs
```

## Utilisation

1. Installer le dossier `skills/brain/` comme skill de ton IA (pour Claude : `~/.claude/skills/brain/`), en gardant `template/` à côté (le skill le lit via `../../template`).
2. Dire : « crée mon brain dans <ton dépôt> » ou « importe mon export ChatGPT dans mon brain ».
3. Relire la pull request.

## Pipeline

normaliser (script) → filtrer et découper (IA) → extraire avec la provenance (IA) → classer en PARA et fusionner (IA) → écrire et relier (IA) → vérifier (script) → commit ou pull request.

Principes : scripts pour le mécanique, IA pour le jugement ; provenance stricte (une réponse d'IA n'est pas un fait sur toi) ; idempotent (`.skillbrain/etat.json`) ; filtre « ne jamais stocker » avant tout commit ; pull request par défaut.

## Tester les parseurs

```
python3 skills/brain/scripts/normaliser.py normaliser exemples/claude --sortie /tmp/sb
python3 skills/brain/scripts/normaliser.py normaliser exemples/chatgpt --sortie /tmp/sb
python3 skills/brain/scripts/normaliser.py lister --sortie /tmp/sb
```

## Limites connues

- Le parseur Gemini (Takeout HTML) est au mieux : à valider sur un vrai export.
- Le chemin d'export de Claude est à revérifier.
- Le dépôt est public : aucune donnée réelle, uniquement des exemples fictifs.
