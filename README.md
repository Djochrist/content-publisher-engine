# Content Publisher — simulation éditoriale

Prototype Python sans dépendances externes. Il sélectionne les publications arrivées à échéance et produit un fichier JSON de prévisualisation. Aucun compte ni API externe, aucune publication réelle.

## Test local

```sh
python -m unittest discover -s tests
python publisher.py
```

Modifier `posts.json` pour définir les textes et dates ISO 8601 avec fuseau horaire. Le workflow GitHub Actions génère un aperçu chaque jour à 06:00 UTC (08:00 à Lubumbashi), sous réserve des délais de GitHub. Il est aussi déclenchable manuellement. Les aperçus sont cumulatifs : il n'existe pas de statut d'envoi réel. Les fichiers restent des exemples de simulation.
