import json

with open("requst.json", "r", encoding="utf-8") as f:
    data = json.load(f)

all_players_tags = []

# Loop through each game in "data"
for game in data["data"]:
    # Access all players in the game
    players = game["players"]["all_players"]

    # Loop through each player
    for player in players:
        # Combine name and tag
        full_tag = player["name"] + "#" + player["tag"]
        all_players_tags.append(full_tag)

print(all_players_tags)
