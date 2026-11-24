# Analyse des performances du Stade Brestois — Ligue 1 2023-2024

## Présentation du projet

Ce projet porte sur l'analyse des performances du Stade Brestois lors de la saison 2023-2024 de Ligue 1. Il a pour objectif de dépasser la simple lecture du classement final afin de mieux comprendre les caractéristiques de la saison : production offensive, solidité défensive, différences entre les matchs à domicile et à l'extérieur, évolution des résultats et performances selon le niveau des adversaires.

L'analyse est réalisée principalement avec **Python et Pandas**. Les résultats sont documentés dans un rapport Markdown et illustrés par des graphiques produits avec Matplotlib.

## Problématique

Quelles caractéristiques expliquent la troisième place du Stade Brestois en Ligue 1 lors de la saison 2023-2024 ?

L'étude s'organise autour de plusieurs questions :

- Quel est le niveau offensif et défensif de Brest par rapport aux autres équipes ?
- Son efficacité offensive varie-t-elle entre les matchs à domicile et à l'extérieur ?
- Comment ses performances évoluent-elles au fil de la saison ?
- Ses résultats sont-ils différents contre les équipes les mieux classées et contre les autres formations ?

## Données utilisées

Le jeu de données contient les **306 rencontres** de Ligue 1 disputées lors de la saison 2023-2024, soit 18 équipes et 34 matchs par équipe.

Source : [DataHub — French Ligue 1, saison 2023-2024](https://datahub.io/football/french-ligue-1/_r/-/season-2324.csv).

Les données comprennent notamment les dates, les équipes, les scores, les résultats, les tirs, les tirs cadrés, les fautes, les corners et les cartons. La colonne relative à l'arbitre, entièrement vide dans le fichier source, a été écartée lors de la préparation.

Deux versions du jeu de données sont conservées dans le projet :

- `data/raw/season-2324.csv` : fichier source brut.
- `data/processed/season_23_24_cleaning.csv` : fichier nettoyé et utilisé par les analyses.

## Principaux résultats

Le Stade Brestois termine **3e de Ligue 1 avec 61 points**, après 17 victoires, 10 matchs nuls et 7 défaites. Il inscrit 53 buts, en encaisse 34 et termine avec une différence de buts de +19.

Les analyses réalisées mettent en évidence plusieurs caractéristiques de sa saison :

- **Une production offensive élevée :** Brest inscrit 53 buts, soit le 3e total le plus élevé du championnat, à égalité avec Rennes. Son taux de conversion des tirs atteint 11,00 %, contre 10,46 % pour la moyenne arithmétique des taux des 18 équipes.
- **Une défense solide :** Brest encaisse 34 buts. Il concède en moyenne 10,53 tirs par match, contre 12,76 pour la moyenne des équipes, et 3,94 tirs cadrés par match, contre 4,57.
- **Une efficacité offensive supérieure à l'extérieur :** Brest marque 1,65 but par match à l'extérieur contre 1,47 à domicile. Son taux de conversion est respectivement de 13,08 % et 9,33 %. À domicile, il tente toutefois davantage de tirs.
- **Une dynamique de saison contrastée :** entre le 26 novembre 2023 et le 7 avril 2024, Brest obtient 38 points en 17 matchs, soit 2,24 points par rencontre. Il connaît un passage difficile à l'automne et une fin de saison moins performante.
- **Une forte régularité contre les équipes moins bien classées :** Brest récolte 51 points sur 66 possibles contre les onze équipes classées de la 8e à la 18e place, avec une seule défaite en 22 matchs. Contre les six adversaires les mieux classés parmi les autres clubs, il obtient 10 points en 12 matchs.

Ces résultats sont descriptifs. Ils caractérisent les performances observées pendant cette saison, mais ne démontrent pas à eux seuls les causes tactiques ou sportives de ces performances.

## Méthodologie

Le projet suit les grandes étapes d'une démarche d'analyse de données :

1. **Inventaire des données** : examen de la structure du fichier, des types de variables, des valeurs manquantes et des doublons.
2. **Préparation** : nettoyage et harmonisation des données, puis sauvegarde d'un fichier traité.
3. **Analyse exploratoire et calcul d'indicateurs** : agrégations par équipe, calcul des moyennes par match, des taux de précision et de conversion, et comparaison de groupes.
4. **Visualisation** : création de graphiques pour faciliter la comparaison des équipes et la lecture des tendances.
5. **Interprétation** : formulation de constats, conclusions et limites à partir des résultats calculés.

Pour les comparaisons de moyennes de championnat, le rapport précise la méthode employée lorsque cela est nécessaire. Par exemple, certaines moyennes correspondent à la moyenne arithmétique des indicateurs calculés pour chaque équipe ; elles ne doivent pas être confondues avec un ratio global calculé sur l'ensemble des tirs ou des matchs.

## Structure du dépôt

```text
.
├── data/
│   ├── raw/
│   │   └── season-2324.csv
│   └── processed/
│       └── season_23_24_cleaning.csv
├── reports/
│   ├── analyse_performance_final.md
│   └── figures/
│       ├── evolution_performances_brest.png
│       ├── tirs_cadres_moyens_par_match.png
│       └── tirs_moyens_par_match.png
├── src/
│   ├── analyses/
│   │   ├── __init__.py
│   │   ├── defensive.py
│   │   ├── home_away.py
│   │   ├── offensive.py
│   │   ├── opponent_analysis.py
│   │   ├── results.py
│   │   └── temporal.py
│   ├── data_cleaning.py
│   ├── data_exploratory.py
│   ├── data_inventory.py
│   ├── data_visualization.py
│   ├── main.py
│   └── plot_main.py
├── .gitignore
├── README.md
└── requirements.txt
```

### Rôle des principaux modules

- `src/data_inventory.py` : inspection initiale du jeu de données.
- `src/data_cleaning.py` : nettoyage, préparation et chargement du jeu de données traité.
- `src/data_exploratory.py` : exploration générale des données.
- `src/analyses/` : fonctions de calcul regroupées par thème (offensif, défensif, résultats, domicile/extérieur, temporel et niveau des adversaires).
- `src/data_visualization.py` : fonctions de création des graphiques.
- `src/main.py` : exécution des analyses statistiques.
- `src/plot_main.py` : exécution des visualisations.

## Installation et exécution

Les commandes ci-dessous sont à lancer depuis la racine du dépôt.

### 1. Créer et activer un environnement virtuel

```bash
python -m venv .venv
source .venv/bin/activate
```

Sous Windows, l'activation peut se faire avec :

```powershell
.venv\Scripts\Activate.ps1
```

### 2. Installer les dépendances

```bash
pip install -r requirements.txt
```

### 3. Exécuter les analyses

```bash
python src/main.py
```

### 4. Générer les graphiques

```bash
python src/plot_main.py
```

## Rapport détaillé

Le rapport complet, avec les analyses, les interprétations et les limites méthodologiques, est disponible ici : [`reports/analyse_performance_final.md`](reports/analyse_performance_final.md).

Les graphiques utilisés dans le rapport sont stockés dans `reports/figures/`.

## Limites de l'étude

Cette analyse porte sur une seule saison et repose sur des statistiques agrégées au niveau des matchs et des équipes. Le jeu de données ne fournit pas toutes les informations qui permettraient d'expliquer les mécanismes de performance : qualité des occasions (expected goals ou xG), localisation des tirs, possession, pressing, séquences de jeu ou contribution individuelle des joueurs.

Les comparaisons selon le niveau des adversaires utilisent leur classement final. Les groupes étudiés sont donc définis rétrospectivement, et cette comparaison reste descriptive. De même, les différences observées entre domicile et extérieur ou entre périodes de la saison ne permettent pas, à elles seules, d'établir une relation de causalité.

## Pistes d'approfondissement

Le projet pourrait être prolongé avec des données plus détaillées (xG, événements de match, données individuelles des joueurs) ou avec une exploitation SQL des données. Ces extensions ne sont pas nécessaires pour comprendre les résultats descriptifs présentés dans cette étude.
