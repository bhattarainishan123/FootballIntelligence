import os
import requests
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("FOOTBALL_DATA_API_KEY")
print(api_key is not None)

api_url = "https://api.football-data.org/v4/competitions"

headers = {
'Authorization' : api_key
}
response = requests.get(api_url, headers=headers)
print(response.status_code)

if response.status_code == 200:
    data = response.json()
    print(data.keys())
else:
    print(response.status_code)

competitions = data["competitions"]

print(type(competitions))
print(len(competitions))
print(competitions[0])

target_codes = ["PL", "CL", "PD", "BL1", "SA", "FL1"]

for competition in competitions:
 if competition["code"] in target_codes:
    print (
        competition["name"],
        "|",
        competition["code"],
        "|",
        competition["area"]["name"]
    )

