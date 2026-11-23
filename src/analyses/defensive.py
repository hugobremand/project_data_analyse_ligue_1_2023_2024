def nb_goals_conceded_by_team(dataset):
    """
    Calcule le nombre total de buts encaissés par chaque équipe.
    """

    home_goals = dataset.groupby("equipe_domicile")["buts_exterieur"].sum()
    away_goals = dataset.groupby("equipe_exterieur")["buts_domicile"].sum()

    total_goals = home_goals + away_goals

    return total_goals.sort_values(ascending=False)


def nb_goals_conceded_by_game_by_team(dataset):
    """
    Calcule la moyenne de buts encaissés par match pour chaque équipe.
    """

    total_goals_conceded = nb_goals_conceded_by_team(dataset)

    home_matches = dataset.groupby("equipe_domicile").size()
    away_matches = dataset.groupby("equipe_exterieur").size()

    total_matches = home_matches + away_matches

    return (total_goals_conceded / total_matches).round(2).sort_values(ascending=False)