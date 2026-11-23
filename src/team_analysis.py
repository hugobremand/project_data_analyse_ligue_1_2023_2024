import pandas as pd
from pathlib import Path

from data_cleaning import load_processed_dataset
from data_visualization import plot_team_goals, plot_team_goals_difference, plot_teams_nb_shoot, plot_teams_nb_shoot_on_target, plot_goals_games_by_team


dataset = load_processed_dataset()

def nb_games(dataset, team_name):
    """
    Calculate the number of games played by a specific team.

    Parameters:
    dataset (pd.DataFrame): The dataset containing match information.
    team_name (str): The name of the team.

    Returns:
    int: The number of games played by the team.
    """
    home_games = dataset[dataset["equipe_domicile"] == team_name].shape[0]
    away_games = dataset[dataset["equipe_exterieur"] == team_name].shape[0]
    
    return home_games + away_games


def team_result(dataset, team_name):
    """
    Calculate the number of wins, draws, and losses for a specific team.

    Parameters:
    dataset (pd.DataFrame): The dataset containing match information.
    team_name (str): The name of the team.

    Returns:
    dict: A dictionary containing the counts of wins, draws, and losses.
    """
    home_wins = dataset[(dataset["equipe_domicile"] == team_name) & (dataset["resultat_final"] == "H")].shape[0]
    away_wins = dataset[(dataset["equipe_exterieur"] == team_name) & (dataset["resultat_final"] == "A")].shape[0]
    
    home_draws = dataset[(dataset["equipe_domicile"] == team_name) & (dataset["resultat_final"] == "D")].shape[0]
    away_draws = dataset[(dataset["equipe_exterieur"] == team_name) & (dataset["resultat_final"] == "D")].shape[0]
    
    home_losses = dataset[(dataset["equipe_domicile"] == team_name) & (dataset["resultat_final"] == "A")].shape[0]
    away_losses = dataset[(dataset["equipe_exterieur"] == team_name) & (dataset["resultat_final"] == "H")].shape[0]
    
    return {
        "wins": home_wins + away_wins,
        "draws": home_draws + away_draws,
        "losses": home_losses + away_losses
    }
    


def team_result_pourcentage(dataset, team_name):
    """
    Calculate the win, draw, and loss percentages for a specific team.

    Parameters:
    dataset (pd.DataFrame): The dataset containing match information.
    team_name (str): The name of the team.

    Returns:
    dict: A dictionary containing the percentages of wins, draws, and losses.
    """
    results = team_result(dataset, team_name)
    total_games = nb_games(dataset, team_name)
    
    if total_games == 0:
        return {"win_percentage": 0, "draw_percentage": 0, "loss_percentage": 0}
    
    return {
        "win_percentage": f"{round((results['wins'] / total_games) * 100)}%",
        "draw_percentage": f"{round((results['draws'] / total_games) * 100)}%",
        "loss_percentage": f"{round((results['losses'] / total_games) * 100)}%"
    }



def home_away_analysis(dataset, team_name):
    """
    Analyze the performance of a specific team in home and away games.

    Parameters:
    dataset (pd.DataFrame): The dataset containing match information.
    team_name (str): The name of the team.

    Returns:
    dict: A dictionary containing the counts of wins, draws, and losses for home and away games.
    """
    home_results = {
        "wins": dataset[(dataset["equipe_domicile"] == team_name) & (dataset["resultat_final"] == "H")].shape[0],
        "draws": dataset[(dataset["equipe_domicile"] == team_name) & (dataset["resultat_final"] == "D")].shape[0],
        "losses": dataset[(dataset["equipe_domicile"] == team_name) & (dataset["resultat_final"] == "A")].shape[0]
    }
    
    away_results = {
        "wins": dataset[(dataset["equipe_exterieur"] == team_name) & (dataset["resultat_final"] == "A")].shape[0],
        "draws": dataset[(dataset["equipe_exterieur"] == team_name) & (dataset["resultat_final"] == "D")].shape[0],
        "losses": dataset[(dataset["equipe_exterieur"] == team_name) & (dataset["resultat_final"] == "H")].shape[0]
    }
    
    home_goals = int(dataset[dataset["equipe_domicile"] == team_name]["buts_domicile"].sum())
    away_goals = int(dataset[dataset["equipe_exterieur"] == team_name]["buts_exterieur"].sum())
    
    # print("home_goals:", home_goals)
    # print("away_goals:", away_goals)

    # print("==================================")
    # return {"home": home_results, "away": away_results}

    home_points = home_results["wins"] * 3 + home_results["draws"]
    away_points = away_results["wins"] * 3 + away_results["draws"]
    
    home_analysis = {
        "home_results": home_results,
        "home_points": home_points,
        "home_goals": home_goals
    }
    
    away_analysis = {
        "away_results": away_results,
        "away_points": away_points,
        "away_goals": away_goals
    }
    
    return {"home": home_analysis, "away": away_analysis}
    


def nb_home_wins_by_team(dataset):
    """
    Calculate the number of home wins for each team.

    Parameters:
    dataset (pd.DataFrame): The dataset containing match information.

    Returns:
    pd.Series: A series with team names as index and number of home wins as values.
    """
    home_wins = dataset[dataset["resultat_final"] == "H"]
    return home_wins.groupby("equipe_domicile").size().sort_values(ascending=False)




def nb_goals_by_team(dataset):
    """
    Calculate the total number of goals scored by each team.

    Parameters:
    dataset (pd.DataFrame): The dataset containing match information.

    Returns:
    pd.Series: A series with team names as index and total goals scored as values.
    """
    home_goals = dataset.groupby("equipe_domicile")["buts_domicile"].sum()
    away_goals = dataset.groupby("equipe_exterieur")["buts_exterieur"].sum()
    
    total_goals = home_goals + away_goals
    
    return total_goals.sort_values(ascending=False)



def nb_goals_conceded_by_team(dataset):
    """
    Calculate the total number of goals conceded by each team.

    Parameters:
    dataset (pd.DataFrame): The dataset containing match information.

    Returns:
    pd.Series: A series with team names as index and total goals conceded as values.
    """
    home_goals = dataset.groupby("equipe_domicile")["buts_exterieur"].sum()
    away_goals = dataset.groupby("equipe_exterieur")["buts_domicile"].sum()
    
    total_goals = home_goals + away_goals
    
    return total_goals.sort_values(ascending=False)



def goals_difference_by_team(dataset):
    """
    Calculate the goal difference for each team.

    Parameters:
    dataset (pd.DataFrame): The dataset containing match information.

    Returns:
    pd.Series: A series with team names as index and goal difference as values.
    """
    goals_scored = nb_goals_by_team(dataset)
    goals_conceded = nb_goals_conceded_by_team(dataset)
    
    goal_difference = goals_scored - goals_conceded
    
    return goal_difference.sort_values(ascending=False)



def nb_goals_by_game_by_team(dataset):
    """
    Calculate the average number of goals scored per game for each team.

    Parameters:
    dataset (pd.DataFrame): The dataset containing match information.

    Returns:
    pd.Series: A series with team names as index and average goals scored per game as values.
    """
    home_goals = dataset.groupby("equipe_domicile")["buts_domicile"].sum()
    away_goals = dataset.groupby("equipe_exterieur")["buts_exterieur"].sum()

    total_goals = home_goals + away_goals
    average_goals = round(total_goals / 34, 2)

    return average_goals.sort_values(ascending=False)



def nb_shoots_by_game_by_team(dataset):
    """
    Calculate the average number of shots per game for each team.

    Parameters:
    dataset (pd.DataFrame): The dataset containing match information.

    Returns:
    pd.Series: A series with team names as index and average shots per game as values.
    """
    home_shots = dataset.groupby("equipe_domicile")["tirs_domicile"].sum()
    away_shots = dataset.groupby("equipe_exterieur")["tirs_exterieur"].sum()

    total_shots = home_shots + away_shots
    average_shots = round(total_shots / 34)

    return average_shots.sort_values(ascending=False)



def nb_shoots_on_target_by_game_by_team(dataset):
    """
    Calculate the average number of shots on target per game for each team.

    Parameters:
    dataset (pd.DataFrame): The dataset containing match information.

    Returns:
    pd.Series: A series with team names as index and average shots on target per game as values.
    """
    home_shots_on_target = dataset.groupby("equipe_domicile")["tirs_cadres_domicile"].sum()
    away_shots_on_target = dataset.groupby("equipe_exterieur")["tirs_cadres_exterieur"].sum()
    
    total_shots_on_target = home_shots_on_target + away_shots_on_target
    average_shots_on_target = round(total_shots_on_target / 34, 2)

    return average_shots_on_target.sort_values(ascending=False)



def shoot_accuracy_by_team(dataset):
    """
    Calculate the shooting accuracy percentage for each team.

    Parameters:
    dataset (pd.DataFrame): The dataset containing match information.

    Returns:
    pd.Series: Shooting accuracy percentage by team.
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
    accuracy = shoot_accuracy_by_team(dataset)
    return round(accuracy.mean(), 2)


def shot_conversion_rate_by_team(dataset):
    home_goals = dataset.groupby("equipe_domicile")["buts_domicile"].sum()
    away_goals = dataset.groupby("equipe_exterieur")["buts_exterieur"].sum()

    home_shots = dataset.groupby("equipe_domicile")["tirs_domicile"].sum()
    away_shots = dataset.groupby("equipe_exterieur")["tirs_exterieur"].sum()

    total_goals = home_goals + away_goals
    total_shots = home_shots + away_shots

    conversion_rate = (total_goals / total_shots) * 100

    return conversion_rate.round(2).sort_values(ascending=False)


def league_average_shoot_conversion_rate(dataset):
    conversion = shot_conversion_rate_by_team(dataset)
    return round(conversion.mean(), 2)


def home_away_offensive_comparison(dataset, team):
    home_matches = dataset[dataset["equipe_domicile"] == team]
    away_matches = dataset[dataset["equipe_exterieur"] == team]

    def calculate_stats(matches, goals_col, shots_col, shots_target_col):
        nb_matches = len(matches)

        if nb_matches == 0:
            raise ValueError("Aucun match trouvé pour cette équipe.")

        total_goals = matches[goals_col].sum()
        total_shots = matches[shots_col].sum()
        total_shots_target = matches[shots_target_col].sum()

        return {
            "Nombre de matchs": nb_matches,
            "Buts marqués": total_goals,
            "Buts par match": total_goals / nb_matches,
            "Tirs par match": total_shots / nb_matches,
            "Tirs cadrés par match": total_shots_target / nb_matches,
            "Précision des tirs (%)": total_shots_target / total_shots * 100,
            "Conversion des tirs (%)": total_goals / total_shots * 100
        }

    home_stats = calculate_stats(
        home_matches,
        "buts_domicile",
        "tirs_domicile",
        "tirs_cadres_domicile"
    )

    away_stats = calculate_stats(
        away_matches,
        "buts_exterieur",
        "tirs_exterieur",
        "tirs_cadres_exterieur"
    )

    comparison = pd.DataFrame({
        "Domicile": home_stats,
        "Extérieur": away_stats
    }).T

    return comparison.round(2)


def home_away_offensive_comparison_by_team(dataset):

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

    # Moyennes par match
    for location in ["domicile", "exterieur"]:
        comparison[f"buts_par_match_{location}"] = (
            comparison[f"buts_{location}"] /
            comparison[f"matchs_{location}"]
        )

        comparison[f"tirs_par_match_{location}"] = (
            comparison[f"tirs_{location}"] /
            comparison[f"matchs_{location}"]
        )

        comparison[f"tirs_cadres_par_match_{location}"] = (
            comparison[f"tirs_cadres_{location}"] /
            comparison[f"matchs_{location}"]
        )

        comparison[f"precision_{location}"] = (
            comparison[f"tirs_cadres_{location}"] /
            comparison[f"tirs_{location}"] * 100
        )

        comparison[f"conversion_{location}"] = (
            comparison[f"buts_{location}"] /
            comparison[f"tirs_{location}"] * 100
        )

    # Écarts entre extérieur et domicile
    for indicator in [
        "buts_par_match",
        "tirs_par_match",
        "tirs_cadres_par_match",
        "precision",
        "conversion"
    ]:
        comparison[f"ecart_{indicator}"] = (
            comparison[f"{indicator}_exterieur"] -
            comparison[f"{indicator}_domicile"]
        )

    return comparison.sort_values(
        "ecart_conversion",
        ascending=False
    )


print("==================================")
print("Nombre de matchs joués par Brest dans la saison :", nb_games(dataset, "Brest"))


print("==================================")
print("Résultat de Brest dans la saison :", team_result(dataset, "Brest"))


print("==================================")
print("Pourcentages de résultats pour Brest dans la saison :", team_result_pourcentage(dataset, "Brest"))


print("==================================")
print("Analyse de Brest dans la saison à domicile et à l'extérieur :", home_away_analysis(dataset, "Brest"))


print("==================================")
print("Nombre de victoires à domicile par équipe:")
print(nb_home_wins_by_team(dataset))


print("==================================")
print("Nombre total de buts par équipe:")
print(nb_goals_by_team(dataset))


print("==================================")
print("Nombre total de buts concédés par équipe:")
print(nb_goals_conceded_by_team(dataset))


print("==================================")
print("Différence de buts par équipe:")
print(goals_difference_by_team(dataset))


print("==================================")
print("Précision des tirs par équipe :")
print(shoot_accuracy_by_team(dataset))

print("==================================")
print("Moyenne de précision de la Ligue 1 :")
print(league_average_shoot_accuracy(dataset), "%")

print("==================================")
print("Moyenne de tirs convertis par équipe :")
print(shot_conversion_rate_by_team(dataset), "%")

print("==================================")
print("Moyenne de précision de la Ligue 1 :")
print(league_average_shoot_conversion_rate(dataset), "%")


comparison = home_away_offensive_comparison(dataset, "Brest")

print("Comparaison offensive du Stade Brestois :")
print(comparison)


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

# --------------------------------------------------
# CREATION DES GRAPHIQUES POUR LES BUTS MARQUÉS ET CONCÉDÉS PAR ÉQUIPE
# --------------------------------------------------

# goals_scored = nb_goals_by_team(dataset)
# goals_conceded = nb_goals_conceded_by_team(dataset)

# plot_team_goals(
#     goals_scored,
#     goals_conceded
# )





# --------------------------------------------------
# CREATION DU GRAPHIQUES POUR LA DIFFERENCE DE BUTS PAR ÉQUIPE
# --------------------------------------------------

# goals_difference = goals_difference_by_team(dataset)

# plot_team_goals_difference(goals_difference)


# --------------------------------------------------
# CREATION DU GRAPHIQUES POUR LE NOMBRE DE BUTS MOYEN PAR MATCH PAR ÉQUIPE
# --------------------------------------------------

# goals_per_game = nb_goals_by_game_by_team(dataset)

# plot_goals_games_by_team(goals_per_game)


# --------------------------------------------------
# CREATION DU GRAPHIQUES POUR LE NOMBRE DE TIRS PAR ÉQUIPE PAR MATCH
# --------------------------------------------------

# nb_shoots = nb_shoots_by_game_by_team(dataset)

# plot_teams_nb_shoot(nb_shoots)


# --------------------------------------------------
# CREATION DU GRAPHIQUES POUR LE NOMBRE DE TIRS CADRÉS PAR ÉQUIPE PAR MATCH
# --------------------------------------------------

# nb_shoots_on_target = nb_shoots_on_target_by_game_by_team(dataset)

# plot_teams_nb_shoot_on_target(nb_shoots_on_target)