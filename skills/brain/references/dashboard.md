# Tableau de bord du Brain (optionnel)

Page de navigation, pas un lecteur de notes : la lecture se fait sur GitHub.

## Principe

- Contenu : titres, chemins, dates, tags et **liens vers GitHub** seulement. Jamais le corps des notes.
- Pas de copie des notes dans le tableau de bord, pas de lecture en direct via un connecteur GitHub (écartés).
- L'utilisateur choisit s'il en veut un ; ne jamais le créer sans accord.

## Étapes

1. Générer la carte : titre, zone PARA, type, tags, date de mise à jour, URL GitHub (`https://github.com/<utilisateur>/<dépôt>/blob/main/<chemin>`), liens entre notes (liens Markdown relatifs).
2. Publier en page ou artefact (carte par zone, recherche par titre/tag, liens sortants vers GitHub).
3. Afficher la date de l'instantané : la page ne peut pas relire le dépôt, elle se rafraîchit à chaque ingestion.
4. Si le dépôt est privé, prévenir que les liens ne s'ouvrent que pour son propriétaire.
