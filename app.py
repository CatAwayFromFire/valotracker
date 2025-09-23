import requests
import os
from dotenv import load_dotenv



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
        friendList = []
        friendsDict = {}
        print(type(self.matchlist))
        for game in self.matchlist:
            players = game["players"]["all_players"]
            for friend in players:
                if self.name == friend["name"].lower() and friend["tag"] == self.tag:
                    pass
                else:
                    friendList.append([friend["name"], friend["tag"]])
                    friendsDict[friend["name"]+friend["tag"]] = 0
        print(friendList)
        print(friendsDict)

        for friend in friendList:
            friendsDict[friend["name"]+friend["tag"]] += 1



        favorite = max(friendsDict.keys(), key= lambda x : friendsDict[x])
        print(favorite)
        return favorite






