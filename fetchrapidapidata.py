import requests
import csv
import json
from datetime import datetime
import time

class SportsTeamsAPI:
    def __init__(self, api_key):
        self.api_key = api_key
        self.headers = {
            'X-RapidAPI-Key': api_key,
            'X-RapidAPI-Host': 'api-football-v1.p.rapidapi.com'  # Default host
        }
    
    def get_football_teams_and_matches(self, league_id=39, season=2025):
        """
        Fetch football teams and current matches
        Default: Premier League (39) for 2025 season
        """
        teams_data = []
        matches_data = []
        
        try:
            # Get teams
            teams_url = "https://api-football-v1.p.rapidapi.com/v3/teams"
            teams_params = {'league': league_id, 'season': season}
            
            response = requests.get(teams_url, headers=self.headers, params=teams_params)
            response.raise_for_status()
            
            teams_result = response.json()
            
            if teams_result.get('response'):
                for team_info in teams_result['response']:
                    team = team_info['team']
                    venue = team_info['venue']
                    
                    teams_data.append({
                        'team_id': team['id'],
                        'team_name': team['name'],
                        'country': team['country'],
                        'founded': team['founded'],
                        'venue_name': venue['name'] if venue else 'N/A',
                        'venue_capacity': venue['capacity'] if venue else 'N/A',
                        'league_id': league_id,
                        'season': season
                    })
            
            # Get current/upcoming matches
            fixtures_url = "https://api-football-v1.p.rapidapi.com/v3/fixtures"
            fixtures_params = {'league': league_id, 'season': season, 'status': 'NS-1H-HT-2H-ET-BT-P-SUSP-INT-FT'}
            
            time.sleep(1)  # Rate limiting
            response = requests.get(fixtures_url, headers=self.headers, params=fixtures_params)
            response.raise_for_status()
            
            fixtures_result = response.json()
            
            if fixtures_result.get('response'):
                for match in fixtures_result['response'][:50]:  # Limit to 50 matches
                    fixture = match['fixture']
                    teams = match['teams']
                    
                    matches_data.append({
                        'match_id': fixture['id'],
                        'date': fixture['date'],
                        'status': fixture['status']['long'],
                        'home_team': teams['home']['name'],
                        'away_team': teams['away']['name'],
                        'venue': fixture['venue']['name'] if fixture.get('venue') else 'N/A',
                        'league_id': league_id
                    })
            
            return teams_data, matches_data
            
        except requests.exceptions.RequestException as e:
            print(f"Error fetching football data: {e}")
            return [], []
    
    def get_basketball_teams_and_games(self, league_id=12, season="2023-2025"):
        """
        Fetch basketball teams and current games
        Default: NBA (12) for 2023-2025 season
        """
        teams_data = []
        games_data = []
        
        # Update headers for basketball API
        basketball_headers = {
            'X-RapidAPI-Key': self.api_key,
            'X-RapidAPI-Host': 'api-basketball.p.rapidapi.com'
        }
        
        try:
            # Get teams
            teams_url = "https://api-basketball.p.rapidapi.com/teams"
            teams_params = {'league': league_id, 'season': season}
            
            response = requests.get(teams_url, headers=basketball_headers, params=teams_params)
            response.raise_for_status()
            
            teams_result = response.json()
            
            if teams_result.get('response'):
                for team in teams_result['response']:
                    teams_data.append({
                        'team_id': team['id'],
                        'team_name': team['name'],
                        'country': team['country']['name'] if team.get('country') else 'N/A',
                        'logo': team.get('logo', 'N/A'),
                        'league_id': league_id,
                        'season': season
                    })
            
            # Get current/upcoming games
            games_url = "https://api-basketball.p.rapidapi.com/games"
            games_params = {'league': league_id, 'season': season}
            
            time.sleep(1)  # Rate limiting
            response = requests.get(games_url, headers=basketball_headers, params=games_params)
            response.raise_for_status()
            
            games_result = response.json()
            
            if games_result.get('response'):
                for game in games_result['response'][:50]:  # Limit to 50 games
                    games_data.append({
                        'game_id': game['id'],
                        'date': game['date'],
                        'status': game['status']['long'],
                        'home_team': game['teams']['home']['name'],
                        'away_team': game['teams']['away']['name'],
                        'home_score': game['scores']['home']['total'] if game['scores']['home'] else 'N/A',
                        'away_score': game['scores']['away']['total'] if game['scores']['away'] else 'N/A',
                        'league_id': league_id
                    })
            
            return teams_data, games_data
            
        except requests.exceptions.RequestException as e:
            print(f"Error fetching basketball data: {e}")
            return [], []
    
    def save_to_csv(self, data, filename):
        """Save data to CSV file"""
        if not data:
            print(f"No data to save for {filename}")
            return
        
        try:
            with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
                fieldnames = data[0].keys()
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                
                writer.writeheader()
                writer.writerows(data)
            
            print(f"Successfully saved {len(data)} records to {filename}")
            
        except Exception as e:
            print(f"Error saving {filename}: {e}")

def main():
    # Replace with your actual RapidAPI key
    API_KEY = "74c02d2661mshc0a940b989ed542p19b664jsn049774656b6d"
    
    # Initialize the API client
    sports_api = SportsTeamsAPI(API_KEY)
    
    print("Fetching football data...")
    football_teams, football_matches = sports_api.get_football_teams_and_matches()
    
    print("Fetching basketball data...")
    basketball_teams, basketball_games = sports_api.get_basketball_teams_and_games()
    
    # Generate timestamp for unique filenames
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    
    # Save football data
    sports_api.save_to_csv(football_teams, f"football_teams_{timestamp}.csv")
    sports_api.save_to_csv(football_matches, f"football_matches_{timestamp}.csv")
    
    # Save basketball data
    sports_api.save_to_csv(basketball_teams, f"basketball_teams_{timestamp}.csv")
    sports_api.save_to_csv(basketball_games, f"basketball_games_{timestamp}.csv")
    
    print(f"\nSummary:")
    print(f"Football teams: {len(football_teams)}")
    print(f"Football matches: {len(football_matches)}")
    print(f"Basketball teams: {len(basketball_teams)}")
    print(f"Basketball games: {len(basketball_games)}")

# Alternative function for custom leagues/seasons
def fetch_custom_data(api_key, football_league=39, football_season=2025, 
                     basketball_league=12, basketball_season="2023-2025"):
    """
    Fetch data for custom leagues and seasons
    
    Popular Football League IDs:
    - 39: Premier League (England)
    - 140: La Liga (Spain)
    - 78: Bundesliga (Germany)
    - 135: Serie A (Italy)
    - 61: Ligue 1 (France)
    
    Popular Basketball League IDs:
    - 12: NBA
    - 120: EuroLeague
    - 117: EuroCup
    """
    sports_api = SportsTeamsAPI(api_key)
    
    print(f"Fetching football data for league {football_league}, season {football_season}...")
    football_teams, football_matches = sports_api.get_football_teams_and_matches(
        football_league, football_season
    )
    
    print(f"Fetching basketball data for league {basketball_league}, season {basketball_season}...")
    basketball_teams, basketball_games = sports_api.get_basketball_teams_and_games(
        basketball_league, basketball_season
    )
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    
    # Save with league-specific names
    sports_api.save_to_csv(football_teams, f"football_teams_L{football_league}_{timestamp}.csv")
    sports_api.save_to_csv(football_matches, f"football_matches_L{football_league}_{timestamp}.csv")
    sports_api.save_to_csv(basketball_teams, f"basketball_teams_L{basketball_league}_{timestamp}.csv")
    sports_api.save_to_csv(basketball_games, f"basketball_games_L{basketball_league}_{timestamp}.csv")
    
    return {
        'football_teams': len(football_teams),
        'football_matches': len(football_matches),
        'basketball_teams': len(basketball_teams),
        'basketball_games': len(basketball_games)
    }

if __name__ == "__main__":
    main()
    
    # Example of using custom function
    # API_KEY = "YOUR_RAPIDAPI_KEY_HERE"
    # results = fetch_custom_data(API_KEY, football_league=140, football_season=2025)  # La Liga
    # print(f"Custom fetch results: {results}")