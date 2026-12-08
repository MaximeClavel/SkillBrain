# Conventions des notes

- **Fichiers** : minuscules, kebab-case, sans accents ni espaces. Titre lisible dans `# Titre` et `title`.
- **Frontmatter** (sauf `README.md`) : `title`, `type` (`projet`, `note`, `source`, `personne`, `journal`), `tags`, `aliases`, `created`, `updated`. Partir de `templates/`.
- **Liens** : Markdown relatifs, jamais `[[wikilinks]]`. Chaque nouvelle note : au moins un lien sortant, un lien en retour depuis une note existante, une entrée dans le `README.md` de son dossier.
- **Tags** : courts, minuscules, sans accents, au singulier ; réutiliser avant d'en créer.
- **Section « Sources »** obligatoire. Formules : « Dit par l'utilisateur dans une conversation <IA> de <mois année> », « Mémoire de <IA> », « Déduit par l'IA : à confirmer ».
- **Journal** : une ligne par ingestion dans `journal/AAAA-MM-JJ.md` (source, nombre de notes créées/mises à jour).
- **Index** : `index.md` tenu à jour à chaque ajout.
- **Commits** : `ajout:`, `maj:`, `inbox:`, `archive:`, `entretien:`.
