from data_cleaning import load_processed_dataset

from analyses.offensive import (
    nb_goals_by_team,
    nb_goals_by_game_by_team,
    nb_shoots_by_game_by_team,
    nb_shoots_on_target_by_game_by_team
)

from analyses.defensive import nb_goals_conceded_by_team

from analyses.results import goals_difference_by_team

from analyses.temporal import team_temporal_performance

from data_visualization import (
    plot_team_goals,
    plot_team_goals_difference,
    plot_teams_nb_shoot,
    plot_teams_nb_shoot_on_target,
    plot_goals_games_by_team,
    plot_team_temporal_performance
)


def main():
    """
    Charge les données et génère les graphiques du projet.
    """

    dataset = load_processed_dataset()

    # Buts marqués et buts encaissés par équipe
    goals_scored = nb_goals_by_team(dataset)
    goals_conceded = nb_goals_conceded_by_team(dataset)

    plot_team_goals(
        goals_scored,
        goals_conceded
    )

    # Différence de buts par équipe
    goals_difference = goals_difference_by_team(dataset)

    plot_team_goals_difference(goals_difference)

    # Nombre moyen de buts marqués par match
    goals_per_game = nb_goals_by_game_by_team(dataset)

    plot_goals_games_by_team(goals_per_game)

    # Nombre moyen de tirs par match
    shots_per_game = nb_shoots_by_game_by_team(dataset)

    plot_teams_nb_shoot(shots_per_game)

    # Nombre moyen de tirs cadrés par match
    shots_on_target = nb_shoots_on_target_by_game_by_team(dataset)

    plot_teams_nb_shoot_on_target(shots_on_target)
    
    temporal_data = team_temporal_performance(dataset, "Brest")

    plot_team_temporal_performance(
        temporal_data,
        "Brest",
        save_path="reports/figures/evolution_performances_brest.png"
    )


if __name__ == "__main__":
    main()