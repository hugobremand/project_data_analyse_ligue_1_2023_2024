# Site vitrine — Stade Brestois 2023–2024

Application de présentation des résultats de l'analyse de performance du Stade Brestois lors de la saison 2023–2024.

## Stack

- Vue 3
- TypeScript
- Vite
- CSS responsive

Le site est statique : aucune API ni base de données n'est nécessaire pour cette première version. Les indicateurs présentés sont intégrés dans l'interface et les graphiques sont rendus côté navigateur en SVG/CSS.

## Installation locale

Prérequis : Node.js 20.19+ ou 22.12+.

```bash
npm install
npm run dev
```

Vite affiche ensuite l'adresse locale à ouvrir dans le navigateur.

## Vérification de production

```bash
npm run build
npm run preview
```

Le site compilé est généré dans `dist/`.

## Déploiement envisagé

Le site est conçu pour un hébergement statique. Pour un déploiement Vercel depuis le dépôt Git, sélectionner `web/` comme répertoire racine du projet. Les paramètres Vite standards sont :

- Build command : `npm run build`
- Output directory : `dist`

La configuration exacte sera vérifiée au moment du déploiement.

## Données et limites

Les chiffres affichés proviennent de l'analyse du dataset de la Ligue 1 2023–2024 décrite dans le rapport `../reports/analyse_performance_final.md`. Cette vitrine est une restitution descriptive, pas un outil de suivi temps réel.
