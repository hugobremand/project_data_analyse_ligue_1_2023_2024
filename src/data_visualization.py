import matplotlib.pyplot as plt



def plot_team_goals(goals_scored, goals_conceded):

    fig, axes = plt.subplots(1, 2, figsize=(16, 8))

    # Graphique des buts marqués
    bars1 = axes[0].barh(goals_scored.index, goals_scored.values)
    axes[0].invert_yaxis()
    axes[0].set_title("Buts marqués par équipe")
    axes[0].set_xlabel("Nombre de buts")
    axes[0].bar_label(bars1, padding=4)

    # Graphique des buts encaissés
    bars2 = axes[1].barh(goals_conceded.index, goals_conceded.values)
    axes[1].invert_yaxis()
    axes[1].set_title("Buts encaissés par équipe")
    axes[1].set_xlabel("Nombre de buts")
    axes[1].bar_label(bars2, padding=4)

    plt.tight_layout()
    plt.show()
    
    
def plot_team_goals_difference(goals_difference):
    """
    Plot the goal difference for each team.

    Parameters:
    goals_difference (pd.Series): A series with team names as index and goal difference as values.
    """

    plt.figure(figsize=(12, 8))
    bars = plt.barh(goals_difference.index, goals_difference.values, color=['green' if x >= 0 else 'red' for x in goals_difference.values])
    plt.gca().invert_yaxis()
    plt.title("Différence de buts par équipe")
    plt.xlabel("Différence de buts")
    plt.ylabel("Équipe")
    plt.bar_label(bars, padding=4)
    plt.axvline(0, color='black', linewidth=0.8)
    plt.tight_layout()
    plt.show()
    
    
def plot_goals_games_by_team(goals_per_game):
    """
    Plot the average number of goals per game for each team.

    Parameters:
    goals_per_game (pd.Series): A series with team names as index and average goals per game as values.
    """

    plt.figure(figsize=(12, 8))
    bars = plt.barh(goals_per_game.index, goals_per_game.values, color='purple')
    plt.gca().invert_yaxis()
    plt.title("Nombre moyen de buts par équipe par match")
    plt.xlabel("Nombre de buts")
    plt.ylabel("Équipe")
    plt.bar_label(bars, padding=4)
    plt.tight_layout()
    plt.show()
    
    
def plot_teams_nb_shoot(nb_shoots):
    """
    Plot the number of shots for each team.

    Parameters:
    nb_shoots (pd.Series): A series with team names as index and number of shots as values.
    """

    plt.figure(figsize=(12, 8))
    bars = plt.barh(nb_shoots.index, nb_shoots.values, color='blue')
    plt.gca().invert_yaxis()
    plt.title("Nombre de tirs moyens par équipe par match")
    plt.xlabel("Nombre de tirs")
    plt.ylabel("Équipe")
    plt.bar_label(bars, padding=4)
    plt.tight_layout()
    plt.show()
    
    
def plot_teams_nb_shoot_on_target(nb_shoots_on_target):
    """
    Plot the number of shots on target for each team.

    Parameters:
    nb_shoots_on_target (pd.Series): A series with team names as index and number of shots on target as values.
    """

    plt.figure(figsize=(12, 8))
    bars = plt.barh(nb_shoots_on_target.index, nb_shoots_on_target.values, color='orange')
    plt.gca().invert_yaxis()
    plt.title("Nombre de tirs cadrés moyens par équipe par match")
    plt.xlabel("Nombre de tirs cadrés")
    plt.ylabel("Équipe")
    plt.bar_label(bars, padding=4)
    plt.tight_layout()
    plt.show()
    
    



