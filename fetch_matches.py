import requests
import pandas as pd
from datetime import datetime, timedelta

# Your RapidAPI key
API_KEY = "74c02d2661mshc0a940b989ed542p19b664jsn049774656b6d"

# Base URL and headers for API-Football (RapidAPI)
BASE_URL = "https://api-football-v1.p.rapidapi.com/v3"
HEADERS = {
    "x-rapidapi-host": "api-football-v1.p.rapidapi.com",
    "x-rapidapi-key": API_KEY
}

def fetch_matches_with_odds(start_date, days=7):
    all_matches = []

    for i in range(days):
        match_date = (start_date + timedelta(days=i)).strftime("%Y-%m-%d")
        print(f"Fetching matches for {match_date}...")

        # Get fixtures
        fixture_url = f"{BASE_URL}/fixtures?date={match_date}"
        response = requests.get(fixture_url, headers=HEADERS)

        if response.status_code != 200:
            print(f"Failed to fetch fixtures for {match_date}")
            continue

        fixtures = response.json().get("response", [])

        for fixture in fixtures:
            match_id = fixture["fixture"]["id"]
            home_team = fixture["teams"]["home"]["name"]
            away_team = fixture["teams"]["away"]["name"]
            kickoff = fixture["fixture"]["date"]

            # Get odds for this match (bookmaker 5 = Bet365)
            odds_url = f"{BASE_URL}/odds?fixture={match_id}&bookmaker=5"
            odds_response = requests.get(odds_url, headers=HEADERS)
            odds_data = odds_response.json().get("response", [])

            home_odds = draw_odds = away_odds = "N/A"
            if odds_data:
                for bet in odds_data[0]["bookmakers"][0]["bets"]:
                    if bet["name"] == "Match Winner":
                        for value in bet["values"]:
                            if value["value"] == "Home":
                                home_odds = value["odd"]
                            elif value["value"] == "Draw":
                                draw_odds = value["odd"]
                            elif value["value"] == "Away":
                                away_odds = value["odd"]

            all_matches.append({
                "Date": match_date,
                "Time": pd.to_datetime(kickoff).strftime("%H:%M"),
                "Home": home_team,
                "Away": away_team,
                "1 (Home Win)": home_odds,
                "X (Draw)": draw_odds,
                "2 (Away Win)": away_odds,
                "Fixture ID": match_id
            })

    df = pd.DataFrame(all_matches)
    return df

# Start date
today = datetime(2025, 7, 29)
matches_df = fetch_matches_with_odds(today)

# Save for use or print preview
matches_df.to_csv("matches_with_odds.csv", index=False)
print(matches_df.head(10))

