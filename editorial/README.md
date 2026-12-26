# Contrôle éditorial hors ligne

Les deux fichiers Markdown contiennent 90 brouillons pour un blog informatique. Exécuter `python editorial/validate.py` puis `python -m unittest discover -s tests` depuis la racine. Le contrôle vérifie les identifiants 1 à 90, les doublons exacts après normalisation et les textes de moins de 15 mots. Il ne vérifie ni les faits ni les similarités sémantiques : une relecture humaine reste nécessaire. Le workflow Editorial quality exécute ces contrôles sur les modifications concernées ou à la demande. Aucun envoi externe ni secret API.
