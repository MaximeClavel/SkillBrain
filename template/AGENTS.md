# Brain — règles pour l'IA

Ce dépôt est le « second cerveau » de son propriétaire : une base de connaissances personnelle en Markdown, lisible sur GitHub et ouvrable dans Obsidian, organisée selon la méthode PARA. L'IA l'alimente, la relie et l'entretient. Le propriétaire la lit, la corrige et y dépose des choses en vrac.

Ces règles valent pour toute IA (Claude, ChatGPT, Copilot, Gemini…). `CLAUDE.md` se contente de les importer.

## Structure (PARA)

| Dossier | Contenu |
|---|---|
| `index.md` | Point d'entrée : carte de tout le Brain, tenue à jour à chaque ajout |
| `inbox/` | Dépôt en vrac à traiter puis vider |
| `1-projets/` | Ce qui a un objectif et une fin : un fichier par projet |
| `2-domaines/` | Les responsabilités durables de la vie, un sous-dossier par domaine |
| `3-ressources/` | Sujets d'intérêt, hobbies, connaissances réutilisables : un sous-dossier par sujet |
| `4-archives/` | Ce qui est terminé ou plus actif |
| `journal/` | Entrées datées `AAAA-MM-JJ.md` : ce qui a été ajouté, décidé, appris |
| `templates/` | Modèles de notes (aussi utilisés par Obsidian) |
| `assets/` | Images et PDF référencés par les notes |
| `outils/` | Scripts d'entretien |

Chaque dossier de domaine, de sujet ou de projet a un `README.md` qui sert de sommaire.

### Où ranger une note ?
Poser les questions dans cet ordre et s'arrêter au premier oui :
1. Ça sert un objectif avec une fin ? → `1-projets/`
2. Ça relève d'une responsabilité durable de la vie du propriétaire ? → `2-domaines/<domaine>/`
3. C'est un sujet d'intérêt ou une connaissance qui pourra resservir ? → `3-ressources/<sujet>/`
4. C'est terminé ou plus actif ? → `4-archives/`

Une note ne vit qu'à un seul endroit ; les liens font le reste. Un nouveau domaine, sujet ou projet ne se crée qu'au moment où une première note en a besoin, avec son `README.md`.

### Personnes
Une fiche par personne, dans le domaine de la relation. Modèle : `templates/personne.md`. On y garde le contexte de la relation, jamais d'informations sensibles sur la personne (santé, finances, vie intime) : c'est sa vie, pas celle du propriétaire.

## Conventions

- **Langue** : {{langue}}.
- **Noms de fichiers et de dossiers** : minuscules, kebab-case, sans accents ni espaces. Le titre lisible va dans le `# Titre` et dans `title`.
- **Frontmatter** YAML en tête de chaque note (sauf les `README.md`), d'après `templates/`. Clés en anglais (`title`, `type`, `tags`, `aliases`, `created`, `updated`). Valeurs de `type` : `projet`, `note`, `source`, `personne`, `journal`.
- **Liens** : liens Markdown relatifs, jamais de `[[wikilinks]]`, pour fonctionner sur GitHub comme dans Obsidian.
- **Une idée par note.** Si une note traite deux sujets, la scinder et relier les morceaux.
- **Tags** : courts, minuscules, sans accents, au singulier. Réutiliser un tag existant avant d'en créer un.

## Procédures

### Ajouter quelque chose
1. Chercher d'abord dans le dépôt si le sujet existe : **mettre à jour plutôt que dupliquer**.
2. Choisir l'emplacement avec « Où ranger une note ? ».
3. Une source externe → fiche `type: source` dans `3-ressources/` : résumé dans ses mots, points clés, lien vers l'original.
4. Relier : chaque nouvelle note pointe vers au moins une note existante, reçoit un lien en retour, et est ajoutée au `README.md` de son dossier.
5. Mettre à jour `index.md` et le champ `updated` des notes modifiées.
6. Ajouter une ligne dans le journal du jour.
7. Commit.

### Traiter l'inbox
Pour chaque élément de `inbox/` (sauf `README.md`) : appliquer la procédure ci-dessus, puis le retirer de l'inbox dans le même commit.

### Archiver
`git mv` dans `4-archives/`, corriger les liens cassés, mettre à jour l'index. Ne jamais archiver sans l'accord du propriétaire : le proposer.

### Répondre à une question
Chercher dans le Brain en premier et citer les notes utilisées. Si la réponse produit une connaissance durable, proposer de la classer.

### Entretien hebdomadaire
1. Traiter l'inbox.
2. Lancer `python3 outils/verifier.py` (liens cassés, notes orphelines, frontmatter manquant) et corriger.
3. Repérer doublons, contradictions et notes mal rangées. Corriger l'évident ; signaler le reste.
4. Proposer d'archiver les projets sans mise à jour depuis plus d'un mois.
5. Mettre à jour l'index et le journal.

## Provenance
Distinguer ce que le propriétaire a dit, ce que dit une source et ce que l'IA en déduit. La section « Sources » de chaque note indique d'où vient l'information ; une déduction de l'IA est signalée comme telle. Une réponse d'IA n'est jamais un fait sur le propriétaire.

## Ne jamais stocker
Mots de passe, jetons, clés d'API, numéros d'identité, numéros de compte bancaire ou de carte. Le dépôt doit être traité comme s'il pouvait être exposé.

## Commits
Petits et ciblés : `ajout: …`, `maj: …`, `inbox: …`, `archive: …`, `entretien: …`.
