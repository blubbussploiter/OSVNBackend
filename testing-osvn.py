import requests
import json

def getName(js):
    return json.loads(js)["name"]

def getPlaceId(uinf):
    loaded = json.loads(uinf)
    return loaded["placeId"]

def getOwnerByPlaceId(id):
    users = requests.get("http://10.0.1.3:20891/users").content
    jusers = json.loads(users)
    for user in jusers["users"]:
        uname = getName(user)
        inf = requests.get(f"http://10.0.1.3:20891/getUser/characterName={uname}").content
        __id = getPlaceId(inf)
        if __id == id:
            return uname
    return uname

print(getOwnerByPlaceId(21))