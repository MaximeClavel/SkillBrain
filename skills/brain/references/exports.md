# Exporter ses conversations

Les menus changent : **vérifier la procédure actuelle** (recherche web) avant de la donner à l'utilisateur. Dernière vérification connue : 8 décembre 2026.

| Source | Où exporter | Format | Remarque |
|---|---|---|---|
| ChatGPT | Settings > Data controls > Export data (ZIP reçu par e-mail) | JSON en arbre (`mapping`), découpé en `conversations-000.json`, `-001`… | Une branche par message modifié puis régénéré ; le script suit la branche active (`current_node`) |
| Claude | Réglages du compte > exporter les données (chemin à vérifier) | JSON, liste `conversations` avec `chat_messages` (`sender`, `text`) | Le plus simple à lire |
| Gemini | Google Takeout (Mon activité Gemini) | HTML | Le contenu des échanges n'y est pas toujours ; le script extrait au mieux, à vérifier sur un vrai export |
| Autre IA | Demander le nom, chercher la procédure | Selon l'IA | Si aucun export : se contenter du prompt (`prompt-export.md`) |
| Copier-coller | Dans la conversation | Markdown/texte | Repli universel ; `--source texte` |

## Après réception

```
python3 scripts/normaliser.py normaliser <zip|dossier|fichier> --sortie <dépôt>/.skillbrain
python3 scripts/normaliser.py lister --sortie <dépôt>/.skillbrain
```

Le ZIP lui-même ne doit pas être commité (données brutes). Le supprimer de `inbox/` une fois normalisé.
