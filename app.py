import requests
import os
from dotenv import load_dotenv
from collections import Counter




class User():
    def __init__(self, name, tag):
        self.name = name
        self.tag = tag

    def getUserData(self):
        load_dotenv()
        key = os.getenv("VALO_API_KEY")
        response = requests.get(
            f"https://api.henrikdev.xyz/valorant/v1/account/{self.name}/{self.tag}",
            headers={"Authorization": key, "Accept": "*/*"},
        )
        data = response.json()
        self.profileInfo = data["data"]


    def getMatchlist(self):
        load_dotenv()
        key = os.getenv("VALO_API_KEY")
        matchlist = requests.get(
            f"https://api.henrikdev.xyz/valorant/v3/matches/{self.profileInfo['region']}/{self.name}/{self.tag}?size=10&mode=competitive",
            headers={"Authorization": key, "Accept": "*/*"},
        )
        matchlist = matchlist.json()
        print(f"oto przed wpisanem  {type(matchlist['data'])}")
        self.matchlist = matchlist["data"]

    def KD(self):
        kills = 0
        deaths = 0
        killsList = []
        deathsList = []

        for game in self.matchlist:
            players = game["players"]["all_players"]
            for player in players:
                if player["name"].lower() == self.name.lower() and player["tag"] == self.tag:
                    kills += player["stats"]["kills"]
                    killsList.append(player["stats"]["kills"])
                    deaths += player["stats"]["deaths"]
                    deathsList.append(player["stats"]["deaths"])

        if deaths != 0:
            kd=kills/deaths
        else:
            kd=kills

        return {
            "kills": killsList,
            "deaths": deathsList,
            "kd": kd
        }
    def friends(self):
        all_players_tags = []

        for game in self.matchlist:
            players = game["players"]["all_players"]

            for player in players:
                name = player.get("name", "").strip()
                tag = player.get("tag", "").strip()

                if name and tag:
                    full_tag = f"{name}#{tag}"
                    all_players_tags.append(full_tag)

        counter = Counter(all_players_tags)
        most_common_list = counter.most_common()

        if len(most_common_list) > 1:
            return most_common_list[1][0]  # (player_name, times_seen)
        else:
            return None






