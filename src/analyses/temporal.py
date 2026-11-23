import pandas as pd


def team_temporal_performance(dataset, team_name, rolling_window=5):
    """
    Reconstitue les performances d'une équipe dans l'ordre chronologique
    et calcule sa moyenne de points sur les derniers matchs.
    """

    # Récupération des matchs disputés à domicile
    home_matches = dataset[
        dataset["equipe_domicile"] == team_name
    ].copy()

    home_matches = home_matches.assign(
        adversaire=home_matches["equipe_exterieur"],
        lieu="Domicile",
        buts_marques=home_matches["buts_domicile"],
        buts_encaisses=home_matches["buts_exterieur"]
    )

    # Récupération des matchs disputés à l'extérieur
    away_matches = dataset[
        dataset["equipe_exterieur"] == team_name
    ].copy()

    away_matches = away_matches.assign(
        adversaire=away_matches["equipe_domicile"],
        lieu="Extérieur",
        buts_marques=away_matches["buts_exterieur"],
        buts_encaisses=away_matches["buts_domicile"]
    )

    # Regroupement des matchs et classement chronologique
    matches = pd.concat(
        [home_matches, away_matches],
        ignore_index=True
    )

    if matches.empty:
        raise ValueError(f"Aucun match trouvé pour l'équipe {team_name}.")

    if rolling_window < 1:
        raise ValueError("La fenêtre de calcul doit être supérieure ou égale à 1.")

    matches["date_match"] = pd.to_datetime(matches["date_match"])

    matches = matches.sort_values(
        "date_match"
    ).reset_index(drop=True)

    # Numérotation chronologique des matchs
    matches["numero_match"] = range(1, len(matches) + 1)

    # Détermination du résultat du point de vue de l'équipe
    matches["resultat"] = "Nul"

    matches.loc[
        matches["buts_marques"] > matches["buts_encaisses"],
        "resultat"
    ] = "Victoire"

    matches.loc[
        matches["buts_marques"] < matches["buts_encaisses"],
        "resultat"
    ] = "Défaite"

    # Attribution des points
    matches["points"] = matches["resultat"].map({
        "Victoire": 3,
        "Nul": 1,
        "Défaite": 0
    })

    # Calcul des points cumulés et de la moyenne glissante
    matches["points_cumules"] = matches["points"].cumsum()

    matches["moyenne_points_5_matchs"] = (
        matches["points"]
        .rolling(window=rolling_window, min_periods=rolling_window)
        .mean()
        .round(2)
    )

    # Construction du tableau final
    matches["score"] = (
        matches["buts_marques"].astype(str)
        + " - "
        + matches["buts_encaisses"].astype(str)
    )

    columns = [
        "numero_match",
        "date_match",
        "adversaire",
        "lieu",
        "score",
        "resultat",
        "points",
        "points_cumules",
        "moyenne_points_5_matchs"
    ]

    return matches[columns]