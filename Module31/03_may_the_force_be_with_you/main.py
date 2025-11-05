import json

import requests
# TODO здесь писать код


star_wars_api = requests.get("https://www.swapi.tech/api/starships/12")

# print(star_wars_api.status_code)
# print(star_wars_api.text)

# with open('star_wars_api.json', 'w') as outfile:
data = star_wars_api.json().get('result').get("properties")
pilots = {}
save_data = {}
save_data["max_atmosphering_speed"] = data.get('max_atmosphering_speed')
save_data["name"] = data.get('name')
pilots["pilots"] = data.get('pilots')
pilots["pilots_info"] = [requests.get(x).json() for x in pilots["pilots"]]
save_data["pilots"] = []
for pilot in pilots["pilots_info"]:
    # print(json.dumps(pilot, indent=4))
    name = pilot["result"]["properties"]["name"]
    mass = pilot["result"]["properties"]["mass"]
    height = pilot["result"]["properties"]["height"]
    homeworld_url = pilot["result"]["properties"]["homeworld"]
    homeworld_data = requests.get(homeworld_url).json()
    homeworld = homeworld_data["result"]["properties"]["name"]
    # print(name, mass, height, homeworld, homeworld_url)
    save_data["pilots"].append({"name": name,
                                "mass": mass,
                                "height": height,
                                "homeworld": homeworld,
                                "homeworld_url": homeworld_url})

print(json.dumps(save_data, indent=4))

with open("star_wars_info_X-wing.json", "w") as f:
    f.write(json.dumps(save_data, indent=4))
