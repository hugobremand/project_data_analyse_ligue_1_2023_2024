import pandas as pd


def league_standings(dataset):
    """
    Calcule le classement final du championnat à partir des résultats des matchs.
    """

    home = dataset.assign(
        victoires=dataset["resultat_final"].eq("H").astype(int),
        nuls=dataset["resultat_final"].eq("D").astype(int),
        defaites=dataset["resultat_final"].eq("A").astype(int)
    ).groupby("equipe_domicile").agg(
        matchs=("resultat_final", "size"),
        victoires=("victoires", "sum"),
        nuls=("nuls", "sum"),
        defaites=("defaites", "sum"),
        buts_marques=("buts_domicile", "sum"),
        buts_encaisses=("buts_exterieur", "sum")
    )

    away = dataset.assign(
        victoires=dataset["resultat_final"].eq("A").astype(int),
        nuls=dataset["resultat_final"].eq("D").astype(int),
        defaites=dataset["resultat_final"].eq("H").astype(int)
    ).groupby("equipe_exterieur").agg(
        matchs=("resultat_final", "size"),
        victoires=("victoires", "sum"),
        nuls=("nuls", "sum"),
        defaites=("defaites", "sum"),
        buts_marques=("buts_exterieur", "sum"),
        buts_encaisses=("buts_domicile", "sum")
    )

    standings = home.add(away, fill_value=0).astype(int)

    standings["difference_buts"] = (
        standings["buts_marques"] - standings["buts_encaisses"]
    )

    standings["points"] = (
        standings["victoires"] * 3 + standings["nuls"]
    )

    standings = standings.sort_values(
        ["points", "difference_buts", "buts_marques"],
        ascending=False
    )

    standings.insert(0, "classement", range(1, len(standings) + 1))

    standings.index.name = "equipe"

    return standings


def top_opponents_by_final_standings(dataset, team_name, top_n=6):
    """
    Identifie les meilleurs adversaires d'une équipe selon le classement final.
    """

    standings = league_standings(dataset)

    if team_name not in standings.index:
        raise ValueError(f"L'équipe '{team_name}' n'existe pas dans le dataset.")

    if top_n < 1:
        raise ValueError("Le nombre d'adversaires doit être supérieur ou égal à 1.")

    opponents = standings.drop(index=team_name)

    return opponents.head(top_n).index.tolist()


def team_performance_by_opponent_level(dataset, team_name, top_opponents):
    """
    Compare les résultats d'une équipe contre les meilleurs adversaires
    et contre les autres formations du championnat.
    """

    home = dataset.loc[
        dataset["equipe_domicile"] == team_name,
        ["date_match", "equipe_exterieur", "buts_domicile", "buts_exterieur"]
    ].copy()

    home = home.rename(columns={
        "equipe_exterieur": "adversaire",
        "buts_domicile": "buts_marques",
        "buts_exterieur": "buts_encaisses"
    })

    home["lieu"] = "Domicile"

    away = dataset.loc[
        dataset["equipe_exterieur"] == team_name,
        ["date_match", "equipe_domicile", "buts_exterieur", "buts_domicile"]
    ].copy()

    away = away.rename(columns={
        "equipe_domicile": "adversaire",
        "buts_exterieur": "buts_marques",
        "buts_domicile": "buts_encaisses"
    })

    away["lieu"] = "Extérieur"

    matches = pd.concat([home, away], ignore_index=True)

    if matches.empty:
        raise ValueError(f"Aucun match trouvé pour l'équipe '{team_name}'.")

    if team_name in top_opponents:
        raise ValueError("L'équipe étudiée ne peut pas être son propre adversaire.")

    matches["resultat"] = "Nul"

    matches.loc[
        matches["buts_marques"] > matches["buts_encaisses"],
        "resultat"
    ] = "Victoire"

    matches.loc[
        matches["buts_marques"] < matches["buts_encaisses"],
        "resultat"
    ] = "Défaite"

    matches["points"] = matches["resultat"].map({
        "Victoire": 3,
        "Nul": 1,
        "Défaite": 0
    })

    top_group = f"Top {len(top_opponents)} adversaires"

    matches["groupe_adversaire"] = matches["adversaire"].apply(
        lambda opponent: top_group
        if opponent in top_opponents
        else "Autres adversaires"
    )

    summary = []

    for group_name in [top_group, "Autres adversaires"]:

        group = matches[matches["groupe_adversaire"] == group_name]

        if group.empty:
            continue

        nb_matches = len(group)
        wins = (group["resultat"] == "Victoire").sum()
        draws = (group["resultat"] == "Nul").sum()
        losses = (group["resultat"] == "Défaite").sum()

        goals_scored = group["buts_marques"].sum()
        goals_conceded = group["buts_encaisses"].sum()
        points = group["points"].sum()

        summary.append({
            "Groupe": group_name,
            "Matchs": nb_matches,
            "Victoires": wins,
            "Nuls": draws,
            "Défaites": losses,
            "Points": points,
            "Points par match": points / nb_matches,
            "Buts marqués": goals_scored,
            "Buts encaissés": goals_conceded,
            "Différence de buts": goals_scored - goals_conceded,
            "Buts marqués par match": goals_scored / nb_matches,
            "Buts encaissés par match": goals_conceded / nb_matches
        })

    return pd.DataFrame(summary).set_index("Groupe").round(2)