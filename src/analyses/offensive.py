def _matches_by_team(dataset):
    """
    Calcule le nombre de matchs disputés par chaque équipe.
    """

    home_matches = dataset.groupby("equipe_domicile").size()
    away_matches = dataset.groupby("equipe_exterieur").size()

    return home_matches + away_matches


def nb_goals_by_team(dataset):
    """
    Calcule le nombre total de buts marqués par chaque équipe.
    """

    home_goals = dataset.groupby("equipe_domicile")["buts_domicile"].sum()
    away_goals = dataset.groupby("equipe_exterieur")["buts_exterieur"].sum()

    total_goals = home_goals + away_goals

    return total_goals.sort_values(ascending=False)


def nb_goals_by_game_by_team(dataset):
    """
    Calcule la moyenne de buts marqués par match pour chaque équipe.
    """

    total_goals = nb_goals_by_team(dataset)
    total_matches = _matches_by_team(dataset)

    return (total_goals / total_matches).round(2).sort_values(ascending=False)


def nb_shoots_by_game_by_team(dataset):
    """
    Calcule le nombre moyen de tirs tentés par match pour chaque équipe.
    """

    home_shots = dataset.groupby("equipe_domicile")["tirs_domicile"].sum()
    away_shots = dataset.groupby("equipe_exterieur")["tirs_exterieur"].sum()

    total_shots = home_shots + away_shots
    total_matches = _matches_by_team(dataset)

    return (total_shots / total_matches).round(2).sort_values(ascending=False)


def nb_shoots_on_target_by_game_by_team(dataset):
    """
    Calcule le nombre moyen de tirs cadrés par match pour chaque équipe.
    """

    home_shots = dataset.groupby("equipe_domicile")["tirs_cadres_domicile"].sum()
    away_shots = dataset.groupby("equipe_exterieur")["tirs_cadres_exterieur"].sum()

    total_shots = home_shots + away_shots
    total_matches = _matches_by_team(dataset)

    return (total_shots / total_matches).round(2).sort_values(ascending=False)


def shoot_accuracy_by_team(dataset):
    """
    Calcule le pourcentage de tirs cadrés par équipe sur la saison.
    """

    home_shots = dataset.groupby("equipe_domicile")["tirs_domicile"].sum()
    away_shots = dataset.groupby("equipe_exterieur")["tirs_exterieur"].sum()

    home_shots_on_target = dataset.groupby("equipe_domicile")["tirs_cadres_domicile"].sum()
    away_shots_on_target = dataset.groupby("equipe_exterieur")["tirs_cadres_exterieur"].sum()

    total_shots = home_shots + away_shots
    total_shots_on_target = home_shots_on_target + away_shots_on_target

    accuracy = (total_shots_on_target / total_shots) * 100

    return accuracy.round(2).sort_values(ascending=False)


def league_average_shoot_accuracy(dataset):
    """
    Calcule la précision moyenne des tirs des équipes de Ligue 1.
    """

    accuracy = shoot_accuracy_by_team(dataset)

    return round(accuracy.mean(), 2)


def shot_conversion_rate_by_team(dataset):
    """
    Calcule le pourcentage de tirs transformés en buts par équipe.
    """

    home_goals = dataset.groupby("equipe_domicile")["buts_domicile"].sum()
    away_goals = dataset.groupby("equipe_exterieur")["buts_exterieur"].sum()

    home_shots = dataset.groupby("equipe_domicile")["tirs_domicile"].sum()
    away_shots = dataset.groupby("equipe_exterieur")["tirs_exterieur"].sum()

    total_goals = home_goals + away_goals
    total_shots = home_shots + away_shots

    conversion_rate = (total_goals / total_shots) * 100

    return conversion_rate.round(2).sort_values(ascending=False)


def league_average_shoot_conversion_rate(dataset):
    """
    Calcule le taux de conversion moyen des équipes de Ligue 1.
    """

    conversion = shot_conversion_rate_by_team(dataset)

    return round(conversion.mean(), 2)