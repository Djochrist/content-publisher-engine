# Content Publisher Engine

**Un laboratoire d'automatisation éditoriale en Python.**

Ce projet explore la gestion d'un catalogue de contenus, la validation automatique des brouillons et la prévisualisation de publications programmées avec GitHub Actions. Il fonctionne sans serveur dédié ni dépendance Python tierce.

## Fonctionnalités

- Catalogue de 90 brouillons pédagogiques en informatique.
- Calendrier de relecture sur 30 jours, à trois créneaux quotidiens.
- Validation des identifiants, titres et textes pour détecter les doublons exacts.
- Détection des brouillons incomplets.
- Sélection des exemples JSON arrivés à échéance et génération d'un aperçu local.
- Tests unitaires et intégration continue.

## Architecture

```text
content-publisher-engine/
├── .github/workflows/
│   ├── preview.yml
│   └── editorial-quality.yml
├── editorial/
│   ├── blog-drafts.md
│   ├── blog-drafts-16-90.md
│   ├── review-calendar.md
│   ├── validate.py
│   └── README.md
├── tests/
├── publisher.py
├── posts.json
└── README.md
```

## Démarrage rapide

Prérequis : Python 3.12 et Git.

Depuis la racine du dépôt :

```bash
python editorial/validate.py
python -m unittest discover -s tests
python publisher.py
```

Le dernier script génère un fichier `preview.json` contenant les exemples arrivés à échéance. Il ne transmet aucune donnée à un service externe.

## Intégration continue

| Workflow | Rôle |
| --- | --- |
| Editorial quality | Vérification du catalogue et tests unitaires lors des modifications concernées ou sur demande. |
| Editorial preview demo | Prévisualisation des exemples JSON à 06 h UTC, soit 08 h à Lubumbashi, ou sur demande. |

Les exécutions planifiées peuvent être retardées par GitHub Actions. Le fichier d'aperçu est disponible comme artefact du workflow.

## Catalogue éditorial

Les brouillons abordent l'intelligence artificielle, le génie logiciel, les statistiques, l'algorithmique, la sécurité informatique et la culture numérique.

- [Brouillons 1 à 15](editorial/blog-drafts.md)
- [Brouillons 16 à 90](editorial/blog-drafts-16-90.md)
- [Calendrier de relecture](editorial/review-calendar.md)
- [Documentation des contrôles](editorial/README.md)

## Limites et périmètre

Ce projet est un prototype de simulation. Le calendrier de relecture est documentaire et indépendant des exemples JSON. Les aperçus sont cumulatifs : aucun registre d'envois réels n'est implémenté. La validation détecte les doublons exacts normalisés, mais ne remplace pas une relecture humaine ni une vérification factuelle.

Aucune publication externe, intégration financière ou clé API n'est utilisée. Le dépôt est privé. Aucune licence de redistribution n'est actuellement déclarée.

## Auteur

**Djochrist Kuma-Kuma**

Développement logiciel, automatisation des workflows et outils éditoriaux.

Portfolio : [djochristk.com](https://djochristk.com/)

Vous souhaitez mettre en place un workflow éditorial adapté à votre blog ou à votre organisation ? Contactez-moi via mon portfolio.
