# Prompt d'export à coller dans une autre IA

À donner tel quel à l'utilisateur. Pour Gemini, activer d'abord sa mémoire (Settings > Personal Intelligence > Memory). Le prompt ne ramène que la mémoire de l'IA : pour l'historique complet, passer par `exports.md`.

```
Je construis un second cerveau en Markdown et j'ai besoin d'exporter tout ce que tu sais de moi : ta mémoire enregistrée et ce que tu retiens de nos conversations.

Classe-le en :
1. Projets en cours (objectif, état, décisions)
2. Domaines de vie (travail, famille, finances…)
3. Sujets d'intérêt et connaissances
4. Personnes (qui, lien avec moi)
5. Préférences sur ta façon de me répondre

Pour chaque élément, indique si je te l'ai dit moi-même ou si tu l'as déduit, avec une date approximative si tu l'as.
N'invente rien et ne raccourcis pas : je veux tout. N'inclus aucun mot de passe, numéro de compte ou numéro d'identité.
Réponds dans un seul bloc de code Markdown, puis dis-moi si la liste est complète.
```

## Traitement de la réponse collée

- Sauvegarder la réponse brute hors du dépôt (ou dans `.skillbrain/`), jamais dans les notes.
- Éléments « dit par moi » → faits ; éléments « déduit » → à confirmer, marqués comme tels dans « Sources ».
- Passer par la même étape 4 du pipeline (classer, fusionner, relier).
