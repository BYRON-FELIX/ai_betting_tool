import pandas as pd

# Load the cleaned data from CSV or another script
# Or you can directly paste in df_cleaned from your other script
from fetch_matches import df_cleaned

# Create a dictionary to store each team's past matches
team_history = {}

# Add features step-by-step
features = []

for i, row in df_cleaned.iterrows():
    home = row["home_team"]
    away = row["away_team"]

    # Default values
    home_form = 0
    away_form = 0
    home_avg_goals = 1.0
    away_avg_goals = 1.0

    # Get team history if available
    if home in team_history:
        last_home_games = team_history[home][-5:]
        home_form = sum([g["points"] for g in last_home_games])
        home_avg_goals = sum([g["goals"] for g in last_home_games]) / len(last_home_games)

    if away in team_history:
        last_away_games = team_history[away][-5:]
        away_form = sum([g["points"] for g in last_away_games])
        away_avg_goals = sum([g["goals"] for g in last_away_games]) / len(last_away_games)

    # Add current game as training data row
    features.append({
        "home_form": home_form,
        "away_form": away_form,
        "home_avg_goals": home_avg_goals,
        "away_avg_goals": away_avg_goals,
        "is_home_game": 1,
        "result": row["result"]
    })

    # Save this game into history
    home_points = 3 if row["result"] == "H" else 1 if row["result"] == "D" else 0
    away_points = 3 if row["result"] == "A" else 1 if row["result"] == "D" else 0

    for team, goals, points in [(home, row["home_goals"], home_points), (away, row["away_goals"], away_points)]:
        if team not in team_history:
            team_history[team] = []
        team_history[team].append({"goals": goals, "points": points})

# Convert to DataFrame
df_features = pd.DataFrame(features)

# Preview
print(df_features.head())
