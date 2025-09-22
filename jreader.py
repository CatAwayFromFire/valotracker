import json

with open("requst.json", "r", encoding="utf-8") as f:
    data= json.load(f)

name="TenZ"
tag="00005"
kills=0
deaths=0
killsList=[]
deathsList=[]

for game in data["data"]:
    players = game["players"]["all_players"]
    for player in players:
        if player["name"].lower() == name.lower() and player["tag"] == tag:
             kills+=player["stats"]["kills"]
             killsList.append(player["stats"]["kills"])
             deaths+=player["stats"]["deaths"]
             deathsList.append(player["stats"]["deaths"])


print(kills/deaths)
print(killsList)
print(deathsList)
