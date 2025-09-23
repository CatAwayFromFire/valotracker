import requests
import json
import numpy as np

import os
from dotenv import load_dotenv


load_dotenv()


key = os.getenv("VALO_API_KEY")

import requests
name="TenZ"
tag="00005"

response = requests.get(
    f"https://api.henrikdev.xyz/valorant/v1/account/{name}/{tag}",
    headers={"Authorization":key,"Accept":"*/*"},
)

data = response.json()

with open("requst.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
# region = data["data"]["region"]
#
#
#
#
# matchlist = requests.get(
#     f"https://api.henrikdev.xyz/valorant/v3/matches/{region}/{name}/{tag}?size=2&mode=competitive",
#     headers={"Authorization":key,"Accept":"*/*"},
# )
# data = matchlist.json()
#
# with open("requst.json", "w", encoding="utf-8") as f:
#     json.dump(data, f, ensure_ascii=False, indent=2)
# kills=0
# deaths=0
# killsList=[]
# deathsList=[]
#
# for game in data["data"]:
#     players = game["players"]["all_players"]
#     for player in players:
#         if player["name"].lower() == name.lower() and player["tag"] == tag:
#              kills+=player["stats"]["kills"]
#              killsList.append(player["stats"]["kills"])
#              deaths+=player["stats"]["deaths"]
#              deathsList.append(player["stats"]["deaths"])
#
#
# print(kills/deaths)
# print(killsList)
# print(deathsList)
#
#
#
#
# #     if name == i["name"] and tag == i["tag"]:
# #         kills = i["stats"]['kills']
# #         deaths = i["stats"]['deaths']
# #
# # print(f"kd is {kills/deaths}")
# #
#
