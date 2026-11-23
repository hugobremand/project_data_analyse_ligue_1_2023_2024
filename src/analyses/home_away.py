import pandas as pd


def nb_home_wins_by_team(dataset):
    """
    Calcule le nombre de victoires à domicile pour chaque équipe.
    """

    home_wins = dataset[dataset["resultat_final"] == "H"]

    return home_wins.groupby("equipe_domicile").size().sort_values(ascending=False)


def home_away_analysis(dataset, team_name):
    """
    Compare les résultats, les points et les buts d'une équipe à domicile et à l'extérieur.
    """

    home_results = {
        "wins": dataset[
            (dataset["equipe_domicile"] == team_name)
            & (dataset["resultat_final"] == "H")
        ].shape[0],

        "draws": dataset[
            (dataset["equipe_domicile"] == team_name)
            & (dataset["resultat_final"] == "D")
        ].shape[0],

        "losses": dataset[
            (dataset["equipe_domicile"] == team_name)
            & (dataset["resultat_final"] == "A")
        ].shape[0]
    }

    away_results = {
        "wins": dataset[
            (dataset["equipe_exterieur"] == team_name)
            & (dataset["resultat_final"] == "A")
        ].shape[0],

        "draws": dataset[
            (dataset["equipe_exterieur"] == team_name)
            & (dataset["resultat_final"] == "D")
        ].shape[0],

        "losses": dataset[
            (dataset["equipe_exterieur"] == team_name)
            & (dataset["resultat_final"] == "H")
        ].shape[0]
    }

    home_goals = int(
        dataset[dataset["equipe_domicile"] == team_name]["buts_domicile"].sum()
    )

    away_goals = int(
        dataset[dataset["equipe_exterieur"] == team_name]["buts_exterieur"].sum()
    )

    home_points = home_results["wins"] * 3 + home_results["draws"]
    away_points = away_results["wins"] * 3 + away_results["draws"]

    return {
        "home": {
            "home_results": home_results,
            "home_points": home_points,
            "home_goals": home_goals
        },
        "away": {
            "away_results": away_results,
            "away_points": away_points,
            "away_goals": away_goals
        }
    }


def home_away_offensive_comparison_by_team(dataset):
    """
    Compare les indicateurs offensifs à domicile et à l'extérieur pour toutes les équipes.
    """

    home = dataset.groupby("equipe_domicile").agg(
        matchs=("date_match", "count"),
        buts=("buts_domicile", "sum"),
        tirs=("tirs_domicile", "sum"),
        tirs_cadres=("tirs_cadres_domicile", "sum")
    )

    away = dataset.groupby("equipe_exterieur").agg(
        matchs=("date_match", "count"),
        buts=("buts_exterieur", "sum"),
        tirs=("tirs_exterieur", "sum"),
        tirs_cadres=("tirs_cadres_exterieur", "sum")
    )

    home.columns = [f"{col}_domicile" for col in home.columns]
    away.columns = [f"{col}_exterieur" for col in away.columns]

    comparison = pd.concat([home, away], axis=1)

    for location in ["domicile", "exterieur"]:

        comparison[f"buts_par_match_{location}"] = (
            comparison[f"buts_{location}"]
            / comparison[f"matchs_{location}"]
        )

        comparison[f"tirs_par_match_{location}"] = (
            comparison[f"tirs_{location}"]
            / comparison[f"matchs_{location}"]
        )

        comparison[f"tirs_cadres_par_match_{location}"] = (
            comparison[f"tirs_cadres_{location}"]
            / comparison[f"matchs_{location}"]
        )

        comparison[f"precision_{location}"] = (
            comparison[f"tirs_cadres_{location}"]
            / comparison[f"tirs_{location}"] * 100
        )

        comparison[f"conversion_{location}"] = (
            comparison[f"buts_{location}"]
            / comparison[f"tirs_{location}"] * 100
        )

    indicators = [
        "buts_par_match",
        "tirs_par_match",
        "tirs_cadres_par_match",
        "precision",
        "conversion"
    ]

    for indicator in indicators:
        comparison[f"ecart_{indicator}"] = (
            comparison[f"{indicator}_exterieur"]
            - comparison[f"{indicator}_domicile"]
        )

    return comparison.sort_values("ecart_conversion", ascending=False)


def home_away_offensive_comparison(dataset, team):
    """
    Compare les performances offensives à domicile et à l'extérieur d'une équipe.
    """

    comparison = home_away_offensive_comparison_by_team(dataset)

    if team not in comparison.index:
        raise ValueError(f"L'équipe '{team}' n'existe pas dans le dataset.")

    team_data = comparison.loc[team]

    home_stats = {
        "Nombre de matchs": team_data["matchs_domicile"],
        "Buts marqués": team_data["buts_domicile"],
        "Buts par match": team_data["buts_par_match_domicile"],
        "Tirs par match": team_data["tirs_par_match_domicile"],
        "Tirs cadrés par match": team_data["tirs_cadres_par_match_domicile"],
        "Précision des tirs (%)": team_data["precision_domicile"],
        "Conversion des tirs (%)": team_data["conversion_domicile"]
    }

    away_stats = {
        "Nombre de matchs": team_data["matchs_exterieur"],
        "Buts marqués": team_data["buts_exterieur"],
        "Buts par match": team_data["buts_par_match_exterieur"],
        "Tirs par match": team_data["tirs_par_match_exterieur"],
        "Tirs cadrés par match": team_data["tirs_cadres_par_match_exterieur"],
        "Précision des tirs (%)": team_data["precision_exterieur"],
        "Conversion des tirs (%)": team_data["conversion_exterieur"]
    }

    return pd.DataFrame({
        "Domicile": home_stats,
        "Extérieur": away_stats
    }).T.round(2)