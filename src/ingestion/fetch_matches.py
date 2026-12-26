import json
import os
import requests
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("FOOTBALL_DATA_API_KEY")

competition_code ="PL"

url = f"https://api.football-data.org/v4/competitions/{competition_code}/matches"

headers = {
"X-Auth-Token": api_key
}

response = requests.get(url, headers=headers)

print(response.status_code)

data = response.json()
print(data.keys())

matches = data["matches"]

print(type(matches))
print(len(matches))
print(matches[0])

clean_matches = []

for match in matches: 
    clean_match = {
    "match_id": match["id"],
    "utc_date": match["utcDate"],
    "home_team": match["homeTeam"]["name"],
    "away_team": match["awayTeam"]["name"],
    "home_score": match["score"]["fullTime"]["home"],
    "away_score": match["score"]["fullTime"]["away"],

    "season_id": match["season"]["id"],
    "competition_code": match["competition"]["code"],
    "competition_id": match["competition"]["id"],

    "status": match["status"],
    "matchday": match["matchday"],
  
    "home_team_id": match["homeTeam"]["id"],
    "away_team_id": match["awayTeam"]["id"],
    "stage": match["stage"],

    "winner": match["score"]["winner"]
}
    clean_matches.append(clean_match)

with open("data/processed/pl_matches.json", "w") as file:
	json.dump(clean_matches, file, indent=4)
print(len(clean_matches))
print(clean_matches[0])
