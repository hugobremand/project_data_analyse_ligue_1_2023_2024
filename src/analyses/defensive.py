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


def nb_shots_conceded_by_game_by_team(dataset):
    """
    Calcule le nombre moyen de tirs concédés par match pour chaque équipe.
    """

    home_shots_conceded = dataset.groupby("equipe_domicile")["tirs_exterieur"].sum()
    away_shots_conceded = dataset.groupby("equipe_exterieur")["tirs_domicile"].sum()

    total_shots_conceded = home_shots_conceded + away_shots_conceded

    home_matches = dataset.groupby("equipe_domicile").size()
    away_matches = dataset.groupby("equipe_exterieur").size()

    total_matches = home_matches + away_matches

    return (
        total_shots_conceded / total_matches
    ).round(2).sort_values()


def nb_shots_on_target_conceded_by_game_by_team(dataset):
    """
    Calcule le nombre moyen de tirs cadrés concédés par match pour chaque équipe.
    """

    home_shots_conceded = dataset.groupby("equipe_domicile")["tirs_cadres_exterieur"].sum()
    away_shots_conceded = dataset.groupby("equipe_exterieur")["tirs_cadres_domicile"].sum()

    total_shots_conceded = home_shots_conceded + away_shots_conceded

    home_matches = dataset.groupby("equipe_domicile").size()
    away_matches = dataset.groupby("equipe_exterieur").size()

    total_matches = home_matches + away_matches

    return (
        total_shots_conceded / total_matches
    ).round(2).sort_values()
    
    
def opponent_shot_conversion_by_team(dataset):
    """
    Calcule le pourcentage de tirs cadrés adverses transformés en buts
    pour chaque équipe du championnat.
    """

    home_goals_conceded = (
        dataset.groupby("equipe_domicile")["buts_exterieur"].sum()
    )

    away_goals_conceded = (
        dataset.groupby("equipe_exterieur")["buts_domicile"].sum()
    )

    home_shots_on_target_conceded = (
        dataset.groupby("equipe_domicile")["tirs_cadres_exterieur"].sum()
    )

    away_shots_on_target_conceded = (
        dataset.groupby("equipe_exterieur")["tirs_cadres_domicile"].sum()
    )

    total_goals_conceded = home_goals_conceded + away_goals_conceded

    total_shots_on_target_conceded = (
        home_shots_on_target_conceded + away_shots_on_target_conceded
    )

    conversion = (
        total_goals_conceded / total_shots_on_target_conceded
    ) * 100

    return conversion.round(2).sort_values()