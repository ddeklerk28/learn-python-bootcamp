import requests
import json

r = requests.get("https://api.github.com/users/ddeklerk28")

with open("ddeklerk28.txt", "w") as f:
    print(r.json())
    f.write(json.dumps(r.json(), indent=4, sort_keys=True))