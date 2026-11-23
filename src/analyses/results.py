from analyses.offensive import nb_goals_by_team
from analyses.defensive import nb_goals_conceded_by_team


def nb_games(dataset, team_name):
    """
    Calcule le nombre de matchs disputés par une équipe.
    """

    home_games = dataset[dataset["equipe_domicile"] == team_name].shape[0]
    away_games = dataset[dataset["equipe_exterieur"] == team_name].shape[0]

    return home_games + away_games


def team_result(dataset, team_name):
    """
    Calcule le nombre de victoires, matchs nuls et défaites d'une équipe.
    """

    home_wins = dataset[
        (dataset["equipe_domicile"] == team_name)
        & (dataset["resultat_final"] == "H")
    ].shape[0]

    away_wins = dataset[
        (dataset["equipe_exterieur"] == team_name)
        & (dataset["resultat_final"] == "A")
    ].shape[0]

    home_draws = dataset[
        (dataset["equipe_domicile"] == team_name)
        & (dataset["resultat_final"] == "D")
    ].shape[0]

    away_draws = dataset[
        (dataset["equipe_exterieur"] == team_name)
        & (dataset["resultat_final"] == "D")
    ].shape[0]

    home_losses = dataset[
        (dataset["equipe_domicile"] == team_name)
        & (dataset["resultat_final"] == "A")
    ].shape[0]

    away_losses = dataset[
        (dataset["equipe_exterieur"] == team_name)
        & (dataset["resultat_final"] == "H")
    ].shape[0]

    return {
        "wins": home_wins + away_wins,
        "draws": home_draws + away_draws,
        "losses": home_losses + away_losses
    }


def team_result_pourcentage(dataset, team_name):
    """
    Calcule les pourcentages de victoires, matchs nuls et défaites.
    """

    results = team_result(dataset, team_name)
    total_games = nb_games(dataset, team_name)

    if total_games == 0:
        return {
            "win_percentage": 0,
            "draw_percentage": 0,
            "loss_percentage": 0
        }

    return {
        "win_percentage": round(results["wins"] / total_games * 100, 2),
        "draw_percentage": round(results["draws"] / total_games * 100, 2),
        "loss_percentage": round(results["losses"] / total_games * 100, 2)
    }


def goals_difference_by_team(dataset):
    """
    Calcule la différence entre les buts marqués et les buts encaissés.
    """

    goals_scored = nb_goals_by_team(dataset)
    goals_conceded = nb_goals_conceded_by_team(dataset)

    goal_difference = goals_scored - goals_conceded

    return goal_difference.sort_values(ascending=False)