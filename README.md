# Analyse des performances du Stade Brestois — Ligue 1 2023-2024

## Présentation du projet

Pour ce projet, j'ai choisi d'étudier la saison 2023-2024 du Stade Brestois en Ligue 1.

L'idée était d'aller un peu plus loin que le classement final et de comprendre ce qui a marqué cette saison : les performances offensives et défensives, les différences entre les matchs à domicile et à l'extérieur, l'évolution des résultats au fil des journées ou encore les performances face aux équipes les mieux classées.

J'ai réalisé cette analyse principalement avec **Python et Pandas**. Les résultats sont présentés dans un rapport Markdown et accompagnés de graphiques réalisés avec Matplotlib.

## Problématique

Quelles caractéristiques expliquent la troisième place du Stade Brestois en Ligue 1 lors de la saison 2023-2024 ?

Pour répondre à cette question, je me suis intéressé à plusieurs aspects :

- Comment Brest se situe-t-il par rapport aux autres équipes sur le plan offensif et défensif ?
- Son efficacité offensive est-elle différente à domicile et à l'extérieur ?
- Comment ses résultats évoluent-ils au cours de la saison ?
- Brest obtient-il des résultats différents contre les équipes les mieux classées et les autres formations ?

## Données utilisées

L'analyse repose sur les **306 matchs de Ligue 1 de la saison 2023-2024**, avec 18 équipes et 34 rencontres par équipe.

Source : [DataHub — French Ligue 1, saison 2023-2024](https://datahub.io/football/french-ligue-1/_r/-/season-2324.csv).

Le fichier contient notamment les dates des matchs, les équipes, les scores, les résultats, les tirs, les tirs cadrés, les fautes, les corners et les cartons.

La colonne concernant les arbitres étant entièrement vide dans le fichier source, je l'ai supprimée lors du nettoyage.

J'ai conservé deux versions du jeu de données :

- `data/raw/season-2324.csv` : le fichier source.
- `data/processed/season_23_24_cleaning.csv` : le fichier nettoyé utilisé pour les analyses.

## Principaux résultats

Le Stade Brestois termine **3e de Ligue 1 avec 61 points**, après 17 victoires, 10 matchs nuls et 7 défaites.

L'équipe inscrit 53 buts, en encaisse 34 et termine la saison avec une différence de buts de +19.

Quelques résultats ressortent de l'analyse :

- **Une attaque parmi les meilleures du championnat :** Brest inscrit 53 buts, soit le 3e total le plus élevé, à égalité avec Rennes. Son taux de conversion des tirs atteint 11,00 %, contre 10,46 % pour la moyenne arithmétique des taux des 18 équipes.
- **Une défense solide :** Brest encaisse 34 buts. L'équipe concède en moyenne 10,53 tirs par match, contre 12,76 pour la moyenne des équipes, et 3,94 tirs cadrés par match, contre 4,57.
- **Une meilleure efficacité offensive à l'extérieur :** Brest marque 1,65 but par match à l'extérieur, contre 1,47 à domicile. Son taux de conversion est également plus élevé à l'extérieur, avec 13,08 % contre 9,33 %. À domicile, l'équipe tente toutefois davantage de tirs.
- **Une saison avec des périodes plus ou moins réussies :** entre le 26 novembre 2023 et le 7 avril 2024, Brest obtient 38 points en 17 matchs, soit 2,24 points par rencontre. L'équipe connaît un passage plus difficile à l'automne, puis une fin de saison moins performante.
- **Des résultats particulièrement réguliers contre les équipes moins bien classées :** Brest récolte 51 points sur 66 possibles contre les onze équipes classées de la 8e à la 18e place, avec une seule défaite en 22 matchs. Contre les six adversaires les mieux classés parmi les autres clubs, l'équipe obtient 10 points en 12 matchs.

Ces chiffres permettent de mieux décrire la saison de Brest. Ils ne suffisent cependant pas à expliquer toutes les raisons sportives ou tactiques de ces performances.

## Méthodologie

J'ai organisé le projet en plusieurs étapes, de la découverte des données jusqu'à l'analyse des résultats.

1. **Inventaire des données** : découverte du fichier, de ses colonnes, de ses types de variables, des valeurs manquantes et des doublons.
2. **Nettoyage et préparation** : traitement des données et création d'un fichier propre pour les analyses.
3. **Analyse exploratoire** : calcul des indicateurs par équipe, des moyennes par match, des taux de précision et de conversion, puis comparaison de différents groupes.
4. **Visualisation** : création de graphiques pour comparer les équipes et suivre les performances de Brest.
5. **Interprétation** : analyse des résultats obtenus et mise en évidence des principaux constats.

Pour certaines comparaisons, j'ai utilisé la moyenne arithmétique des indicateurs calculés pour chaque équipe. Cette méthode est différente d'un ratio calculé directement à partir de l'ensemble des tirs ou des matchs. La distinction est précisée dans le rapport lorsque cela est nécessaire.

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

- `src/data_inventory.py` : découverte et inspection du jeu de données.
- `src/data_cleaning.py` : nettoyage, préparation et chargement des données.
- `src/data_exploratory.py` : exploration générale du dataset.
- `src/analyses/` : fonctions d'analyse regroupées par thème (offensif, défensif, résultats, domicile/extérieur, évolution de la saison et adversaires).
- `src/data_visualization.py` : création des graphiques.
- `src/main.py` : lancement des analyses statistiques.
- `src/plot_main.py` : génération des visualisations.

## Installation et exécution

Les commandes suivantes sont à lancer depuis la racine du dépôt.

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

Le rapport complet, avec les analyses et les interprétations, est disponible ici : [`reports/analyse_performance_final.md`](reports/analyse_performance_final.md).

Les graphiques utilisés dans le rapport sont stockés dans `reports/figures/`.

## Limites de l'étude

Cette analyse porte uniquement sur la saison 2023-2024 et utilise des statistiques disponibles au niveau des matchs et des équipes.

Certaines données auraient permis d'aller plus loin, comme les expected goals (xG), la localisation des tirs, la possession, le pressing, les séquences de jeu ou encore les statistiques individuelles des joueurs.

Pour comparer les équipes selon leur niveau, j'ai utilisé leur classement final. Les groupes sont donc définis à partir des résultats de la saison, et non d'un classement connu avant les matchs. Ces comparaisons restent descriptives.

De la même manière, les différences observées entre les matchs à domicile et à l'extérieur, ou entre les périodes de la saison, ne permettent pas à elles seules d'établir une relation de cause à effet.

## Pistes d'approfondissement

Pour aller plus loin, le projet pourrait être complété avec des données plus détaillées, comme les xG, les événements de match ou les statistiques individuelles des joueurs.

Une autre possibilité serait d'intégrer une partie SQL pour approfondir le travail sur les données.

Ces pistes permettraient d'enrichir l'analyse, mais ne sont pas indispensables pour comprendre les résultats présentés dans ce projet.
