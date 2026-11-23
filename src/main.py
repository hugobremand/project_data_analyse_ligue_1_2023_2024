from data_cleaning import load_processed_dataset

from analyses.offensive import (
    nb_goals_by_team,
    nb_goals_by_game_by_team,
    nb_shoots_by_game_by_team,
    nb_shoots_on_target_by_game_by_team,
    shoot_accuracy_by_team,
    league_average_shoot_accuracy,
    shot_conversion_rate_by_team,
    league_average_shoot_conversion_rate
)

from analyses.defensive import (
    nb_goals_conceded_by_team,
    nb_goals_conceded_by_game_by_team
)

from analyses.results import (
    nb_games,
    team_result,
    team_result_pourcentage,
    goals_difference_by_team
)

from analyses.home_away import (
    nb_home_wins_by_team,
    home_away_analysis,
    home_away_offensive_comparison,
    home_away_offensive_comparison_by_team
)

from analyses.temporal import team_temporal_performance


def main():
    """
    Charge le dataset et exécute les principales analyses du projet.
    """

    dataset = load_processed_dataset()

    team = "Brest"

    print("=" * 50)
    print("ANALYSE DES RÉSULTATS")
    print("=" * 50)

    print("\nNombre de matchs joués par Brest :")
    print(nb_games(dataset, team))

    print("\nRésultats de Brest :")
    print(team_result(dataset, team))

    print("\nPourcentages des résultats de Brest :")
    print(team_result_pourcentage(dataset, team))

    print("\nAnalyse domicile / extérieur de Brest :")
    print(home_away_analysis(dataset, team))

    print("\nVictoires à domicile par équipe :")
    print(nb_home_wins_by_team(dataset))

    print("\nDifférence de buts par équipe :")
    print(goals_difference_by_team(dataset))

    print("\n" + "=" * 50)
    print("ANALYSE DES PERFORMANCES OFFENSIVES")
    print("=" * 50)

    print("\nNombre total de buts marqués :")
    print(nb_goals_by_team(dataset))

    print("\nNombre moyen de buts par match :")
    print(nb_goals_by_game_by_team(dataset))

    print("\nNombre moyen de tirs par match :")
    print(nb_shoots_by_game_by_team(dataset))

    print("\nNombre moyen de tirs cadrés par match :")
    print(nb_shoots_on_target_by_game_by_team(dataset))

    print("\nPrécision des tirs par équipe :")
    print(shoot_accuracy_by_team(dataset))

    print("\nMoyenne de précision de la Ligue 1 :")
    print(league_average_shoot_accuracy(dataset), "%")

    print("\nTaux de conversion des tirs par équipe :")
    print(shot_conversion_rate_by_team(dataset))

    print("\nMoyenne de conversion de la Ligue 1 :")
    print(league_average_shoot_conversion_rate(dataset), "%")

    print("\n" + "=" * 50)
    print("ANALYSE DES PERFORMANCES DÉFENSIVES")
    print("=" * 50)

    print("\nNombre total de buts encaissés :")
    print(nb_goals_conceded_by_team(dataset))

    print("\nNombre moyen de buts encaissés par match :")
    print(nb_goals_conceded_by_game_by_team(dataset))

    print("\n" + "=" * 50)
    print("ANALYSE DOMICILE / EXTÉRIEUR")
    print("=" * 50)

    print("\nComparaison offensive de Brest :")
    print(home_away_offensive_comparison(dataset, team))

    comparison = home_away_offensive_comparison_by_team(dataset)

    columns = [
        "buts_par_match_domicile",
        "buts_par_match_exterieur",
        "ecart_buts_par_match",
        "tirs_par_match_domicile",
        "tirs_par_match_exterieur",
        "tirs_cadres_par_match_domicile",
        "tirs_cadres_par_match_exterieur",
        "ecart_precision",
        "conversion_domicile",
        "conversion_exterieur",
        "ecart_conversion"
    ]

    print("\nComparaison domicile / extérieur des équipes :")
    print(comparison[columns].round(2).to_string())

    print("\nBILAN DU CHAMPIONNAT")

    print(
        "Équipes marquant davantage à l'extérieur :",
        (comparison["ecart_buts_par_match"] > 0).sum()
    )

    print(
        "Équipes ayant une meilleure précision à l'extérieur :",
        (comparison["ecart_precision"] > 0).sum()
    )

    print(
        "Équipes ayant une meilleure conversion à l'extérieur :",
        (comparison["ecart_conversion"] > 0).sum()
    )
    
    print("\n" + "=" * 50)
    print("ÉVOLUTION DES PERFORMANCES DE BREST")
    print("=" * 50)

    temporal_analysis = team_temporal_performance(dataset, "Brest")

    print(temporal_analysis.to_string(index=False))


if __name__ == "__main__":
    main()