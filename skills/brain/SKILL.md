---
name: brain
description: Crée ou enrichit un « Brain » (second cerveau en Markdown, méthode PARA) dans un dépôt GitHub fourni par l'utilisateur, à partir de ce que l'IA sait déjà de lui, de prompts d'export collés dans d'autres IA, ou d'exports officiels de conversations (ChatGPT, Claude, Gemini, autre). Optionnellement, produit un tableau de bord de liens. À utiliser pour « crée mon brain », « importe mes conversations ChatGPT dans mon brain », « ajoute ce que tu sais de moi à mon second cerveau ».
---

# Skill Brain

Recrée un second cerveau en Markdown à partir de n'importe quelle conversation IA. L'utilisateur fournit un dépôt GitHub ; tu le remplis, tu ne le crées pas.

Deux modes :
- **init** : poser les bases du Brain dans le dépôt, puis l'amorcer.
- **ingest** : enrichir un Brain existant à partir d'une source (mémoire, prompt collé, export).

Les scripts sont dans `scripts/` (relatif à ce skill), le squelette dans `../../template/`. Les scripts font le mécanique, toi le jugement : ne lis jamais un export brut.

## Règles qui valent partout

1. **Provenance stricte.** Ce que l'utilisateur a dit n'est pas ce que l'IA a répondu. Une réponse d'IA n'est jamais un fait sur l'utilisateur. Chaque note a une section « Sources » qui dit d'où vient l'information (« dit par l'utilisateur », « déduit par l'IA », date approximative).
2. **Ne jamais stocker** : mots de passe, jetons, clés d'API, numéros d'identité, de compte bancaire ou de carte. Avant tout commit : `python3 scripts/garde_fous.py <dépôt>`. Si un motif est signalé, le retirer.
3. **Pas d'invention.** Un fait douteux est signalé comme tel ou omis.
4. **Personnes tierces** : contexte de la relation seulement, jamais de santé, finances ou vie intime.
5. **Mettre à jour plutôt que dupliquer** : chercher dans le dépôt avant de créer une note.
6. **Pull request par défaut** : travailler sur une branche (`skillbrain/<date>-<source>`), ouvrir une PR pour relecture ; commit direct seulement si l'utilisateur le demande.
7. **Dépôt public** : si le dépôt est public, avertir l'utilisateur avant d'y écrire des données personnelles et proposer de le passer en privé.

## Mode init

1. **Entretien court** (une question à la fois, pas de formulaire) :
   - le dépôt GitHub (nom, cloné ou à cloner) ;
   - le nom du Brain et la langue des notes (défaut : celle de l'utilisateur) ;
   - les IA qu'il utilise (voir « Sources » plus bas).
2. Vérifier l'état du dépôt (`git status`, fichiers existants). Ne rien écraser.
3. `python3 scripts/init.py <dépôt> --nom "<nom>" --langue "<langue>"` : copie le squelette (PARA, `AGENTS.md`, `CLAUDE.md`, modèles, `outils/verifier.py`, config Obsidian).
4. Passer à l'amorçage (« Sources »). Le Brain n'est utile que rempli.
5. Terminer par `python3 <dépôt>/outils/verifier.py`, `garde_fous.py`, puis commit sur la branche et PR.

## Mode ingest

Même chaîne, sans l'étape 3 : lire d'abord `AGENTS.md` du dépôt et suivre ses conventions.

## Sources, dans cet ordre

### 1. Ta propre mémoire
Ce que tu sais déjà de l'utilisateur (mémoire enregistrée, contexte de la conversation). C'est peu coûteux et déjà résumé : commence ici. Marque ces éléments « mémoire de l'IA » dans les sources.

### 2. Les autres IA, deux voies
Demander quelles IA l'utilisateur utilise (ChatGPT, Gemini, Claude, autre).
- **Voie rapide** : lui donner le prompt de `references/prompt-export.md`, à coller dans chaque autre IA ; il te colle la réponse. Ne ramène que la mémoire de cette IA.
- **Voie complète** : l'export officiel des conversations. Pour la procédure à jour, lire `references/exports.md`. **Pour une IA non listée**, demander son nom, chercher sur le web la procédure d'export actuelle (les menus changent) et la lui expliquer ; si l'IA n'offre aucun export, se contenter du prompt.
- Quand l'IA n'a pas accès à son propre historique, l'export prend le relais.

### 3. L'historique de tes propres conversations
Si tu peux lister les conversations passées de l'utilisateur, lister d'abord par titre pour repérer les sujets, puis ne lire que les utiles.

## Pipeline d'un export (six étapes)

Déposer le ZIP ou le fichier dans `inbox/` (ou n'importe où hors du dépôt), puis :

1. **Normaliser** (script) : `python3 scripts/normaliser.py normaliser <export> --sortie <dépôt>/.skillbrain`. Produit un format commun et `index.json`. `.skillbrain/` est ignoré par git.
2. **Filtrer et découper** (toi) : `python3 scripts/normaliser.py lister --sortie <dépôt>/.skillbrain` ; écarter le trivial (« Bonjour », tests, doublons), regrouper par sujet, proposer à l'utilisateur la liste retenue. Traiter par lots.
3. **Extraire avec la provenance** (toi) : lire seulement les conversations retenues ; n'extraire que des faits portés par les messages `user` (projets, domaines de vie, intérêts, personnes, préférences, décisions) ; les réponses `assistant` servent de contexte, jamais de source de faits sur l'utilisateur.
4. **Classer et fusionner** (toi) : `references/para.md` pour l'emplacement ; chercher l'existant et fusionner plutôt que dupliquer.
5. **Écrire et relier** (toi) : notes d'après `templates/`, liens relatifs, README de dossier, `index.md`, journal du jour. Conventions : `references/conventions.md`.
6. **Vérifier** (script) : `python3 outils/verifier.py`, `python3 scripts/garde_fous.py <dépôt>`, puis `python3 scripts/normaliser.py marquer <ids>` pour les conversations traitées (idempotence : on peut relancer sans doublons). Commit, PR.

## Tableau de bord (optionnel)

Le proposer une fois le Brain amorcé. Voir `references/dashboard.md` : seulement des liens vers GitHub, jamais le corps des notes, aucune lecture en direct du dépôt.

## Fin de session

Résumer en quelques lignes : ce qui a été classé, ce qui reste à valider, les conversations non traitées, et ce que l'utilisateur doit relire dans la PR.
