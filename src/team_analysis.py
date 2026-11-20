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


# --------------------------------------------------
# CREATION DES GRAPHIQUES POUR LES BUTS MARQUÉS ET CONCÉDÉS PAR ÉQUIPE
# --------------------------------------------------

goals_scored = nb_goals_by_team(dataset)
goals_conceded = nb_goals_conceded_by_team(dataset)

plot_team_goals(
    goals_scored,
    goals_conceded
)


print("==================================")
print("Différence de buts par équipe:")
print(goals_difference_by_team(dataset))


# --------------------------------------------------
# CREATION DU GRAPHIQUES POUR LA DIFFERENCE DE BUTS PAR ÉQUIPE
# --------------------------------------------------

goals_difference = goals_difference_by_team(dataset)

plot_team_goals_difference(goals_difference)


# --------------------------------------------------
# CREATION DU GRAPHIQUES POUR LE NOMBRE DE BUTS MOYEN PAR MATCH PAR ÉQUIPE
# --------------------------------------------------

goals_per_game = nb_goals_by_game_by_team(dataset)

plot_goals_games_by_team(goals_per_game)


# --------------------------------------------------
# CREATION DU GRAPHIQUES POUR LE NOMBRE DE TIRS PAR ÉQUIPE PAR MATCH
# --------------------------------------------------

nb_shoots = nb_shoots_by_game_by_team(dataset)

plot_teams_nb_shoot(nb_shoots)


# --------------------------------------------------
# CREATION DU GRAPHIQUES POUR LE NOMBRE DE TIRS CADRÉS PAR ÉQUIPE PAR MATCH
# --------------------------------------------------

nb_shoots_on_target = nb_shoots_on_target_by_game_by_team(dataset)

plot_teams_nb_shoot_on_target(nb_shoots_on_target)