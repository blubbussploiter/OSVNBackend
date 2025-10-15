import datetime
import gzip
import json
import random
import time
from datetime import date
from http.server import *
from http.cookies import SimpleCookie
import hashlib
import os
import string
from urllib import parse
from urllib.parse import urlparse, parse_qs
from threading import Thread

import requests

desiredPlacePosition = "D:\\07Places"
workingPlacePath = os.path.join(desiredPlacePosition, "places")
desiredUsersPosition = "D:\\07Users"
workingUsersPath = os.path.join(desiredUsersPosition, "users")

if not os.path.isdir(workingUsersPath):
    os.makedirs(workingUsersPath)

host = "10.0.1.5"
port = 20891

game_players = []
invite_keys = []

early_users_enabled = True

## TODO: Make passwords more secure, its not encrypted. Its hashed!!

def userexists(username):
    return os.path.isfile(os.path.join(workingUsersPath, f"{username}.txt"))

def userbyId(id):
    files = os.listdir(workingUsersPath)
    try:
        for p in files:

            f = open(os.path.join(workingUsersPath, p), "r")
            read = f.readline()
            f.close()

            parsed = json.loads(read)
            __id = parsed["userId"]

            if str(__id) == id:
                return parsed["username"]

    except: return "no player"

def doauth(username, password):
    if(userexists(username)):
        f = open(os.path.join(workingUsersPath, f"{username}.txt"), "r")
        read = f.readline()
        if read != "":
            parsed = json.loads(read)
            if password == parsed["password"]:
                return True
        f.close()
    return False

def saveuser(username, password):
    f = open(os.path.join(workingUsersPath, f"{username.replace(' ', '_')}.txt"), "w")
    userid = len(os.listdir(workingUsersPath))

    info = json.dumps({"username": username, "password": hashbrown(password), "userId": userid, "placeId": 0, "earlyUser": early_users_enabled, "bio": ""})
    f.write(info)

    f.close()

    return info

def getLatestUsers():
    players = os.listdir(workingUsersPath)
    n = datetime.datetime.now()
    v = []
    for file in players:
        file = os.path.join(workingUsersPath, file)
        t = datetime.datetime.fromtimestamp(os.path.getctime(file))
        if n.day == t.day:
            opened = open(file, "r")
            data = opened.readline()
            opened.close()
            v.append(data)
    return json.dumps({"players":data})


def changeAvatar(name, avatarInf):

    p = os.path.join(workingUsersPath, f"{name}.txt")
    r = open(p, "r")

    read = r.readline()
    load = json.loads(read)

    r.close()
    loadedAi = json.loads(avatarInf)

    load["avatarInfo"] = loadedAi
    w = open(p, "w")

    fix = json.dumps(load).replace(r'\"', "'")
    w.write(fix)

    w.close()

def changeBio(name, bio):

    p = os.path.join(workingUsersPath, f"{name}.txt")
    r = open(p, "r")

    read = r.readline()
    load = json.loads(read)

    r.close()
    load["bio"] = bio

    w = open(p, "w")
    fix = json.dumps(load)

    w.write(fix)
    w.close()

def makePlayerStarterPlace(name, password):

    fill = {"username": name, "password": password, "ipAddress": "", "placeName": "{}'s Place".format(name), "description": "This place is closed by default, for help with opening places, see /help/hosting.aspx"}
    response = requests.post("http://10.0.0.118:20881/uploadPlace", data=json.dumps(fill), headers={'content-type': 'application/json'})

    id = response.text

    p = os.path.join(workingUsersPath, f"{name}.txt")
    r = open(p, "r")

    read = r.readline()
    load = json.loads(read)
    r.close()

    load["placeId"] = int(id)
    w = open(p, "w")
    fix = json.dumps(load)

    w.write(fix)
    w.close()

def getuserInfo(username):
    if userexists(username):
        f = open(os.path.join(workingUsersPath, f"{username}.txt"), "r")
        return f.readline()

def hashbrown(password):
    todigest = hashlib.md5(password.encode())
    return todigest.hexdigest()

def hasbadchar(inp):
    for s in inp:
        if not s.isalnum() and not s.isdigit():
            return True
    return False

def getvaluebyeq(eq):
    return eq.split("=")[1]

def addplayer(plr):
    id = ''
    id = id.join(random.choice(string.ascii_lowercase) for i in range(64))
    t = Thread(target=expiration_gtk, args=(id,))
    game_players.append({"name":plr,"id":id})
    t.start()
    print(game_players)

def removeplayer(plr):
    for i in game_players:
        name = i["name"]
        id = i["id"]
        if name == plr:
            game_players.remove(i)
            break

def create_key():
    id = ''
    base = date.today()
    today = base.day
    month = base.month
    id = id.join(random.choice(string.ascii_lowercase) for i in range(12))
    key = "{}{}{}{}".format(string.ascii_letters[month],string.ascii_letters[month-2],string.ascii_letters[today], id)
    invite_keys.append(key)
    return key

def remove_key(k):
    for i in invite_keys:
        if i == k:
            invite_keys.remove(i)
            break

def expiration_gtk(i):
    time.sleep(120)
    if getplayerbyid(i) is not None:
        removeplayer(getplayerbyid(i))

def getplayerid(plr):
    for i in game_players:
        name = i["name"]
        id = i["id"]
        if name == plr:
            return id

def getplayerbyid(__id):
    for i in game_players:
        name = i["name"]
        id = i["id"]
        if id == __id:
            return name

class RobloxPythonThreshold(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/":
            self.send_response(200)
            self.send_header("Content-type", "text/plain")
            self.end_headers()
            self.wfile.write(bytes("Hello", "utf-8"))
        elif "/getUser/" in self.path:
            self.send_response(200)
            self.send_header("Content-type", "text/plain")
            self.end_headers()
            split = self.path.split("/")
            usernameInfo = split[2]
            username = getvaluebyeq(usernameInfo)
            self.wfile.write(bytes(getuserInfo(username), 'utf-8'))
        elif "/user/" in self.path:
            self.send_response(200)
            self.send_header("Content-type", "text/plain")
            self.end_headers()
            split = self.path.split("/")
            userid = split[3]
            inf = getuserInfo(userbyId(userid))
            ini = json.loads(inf)
            info = json.dumps({"username": ini["username"], "password": "", "userId": ini["userId"], "placeId": ini["placeId"], "bio": ini["bio"]})
            self.wfile.write(bytes(info, "utf-8"))
        elif "/latestUsers" in self.path:
            self.send_response(200)
            self.send_header("Content-type", "text/plain")
            self.end_headers()
            self.wfile.write(bytes(getLatestUsers(), "utf-8"))
        else:
            self.send_response(404)
    def do_POST(self):

        cl = int(self.headers.get('Content-Length'))
        body = self.rfile.read(cl)

        def load(inp):
            passandnamesplit = inp.split("&")
            charactername = passandnamesplit[1].split("=")[1]
            password = passandnamesplit[0].split("=")[1]
            return charactername[:min(len(charactername), 20)], password

        def loadWithHash(inp):
            passandnamesplit = inp.split("&")
            charactername = passandnamesplit[1].split("=")[1]
            password = passandnamesplit[0].split("=")[1]
            return charactername, password

        if self.path == "/signup":

            self.send_response(200)
            self.send_header("Content-type", "text/plain")
            self.end_headers()

            decode = body.decode('utf-8')
            fields = parse_qs(decode)

            password, username, invitekey = fields["password"][0], fields["charactername"][0], fields["invitekey"][0]
            name, password = load(body.decode("utf-8"))
            if len(password) >= 8 and not password.isspace() and not hasbadchar(name) and not userexists(name):
                if invitekey in invite_keys:
                    enc = saveuser(name, password)
                    remove_key(invitekey)
                else:
                    enc = json.dumps({'status': 'failed', 'password': '', 'reason': 'Wrong invite key!'})
            elif userexists(name):
                enc = json.dumps({'status': 'failed', 'password': '', 'reason': 'Username already exists!'})
            else:
                enc = json.dumps({'status': 'failed', 'password': '', 'reason': 'Invalid user or password, Check there is no spaces, and the password is atleast 8 characters'})
            if userexists(name):
                makePlayerStarterPlace(name, password)
            self.wfile.write(bytes(enc, "utf-8"))
            print("OK")

        if self.path == "/cookieAuth":
            self.send_response(200)
            self.send_header("Content-type", "text/plain")
            self.end_headers()
            name, password = loadWithHash(body.decode("utf-8"))
            enc = ""
            print(doauth(name, password))
            if(doauth(name, password)):
                enc = json.dumps({'status': 'success'})
            else:
                enc = json.dumps({'status': 'failed', 'password': 'XP'})
            self.wfile.write(bytes(enc, "utf-8"))
            print("OK")
        if self.path == "/login":
            self.send_response(200)
            self.send_header("Content-type", "text/plain")
            self.end_headers()
            name, password = load(body.decode("utf-8"))
            print(name, password, doauth(name, password))
            enc = ""
            if(doauth(name, hashbrown(password))):
                enc = json.dumps({'status': 'success', 'password': hashbrown(password)})
            elif not userexists(name):
                enc = json.dumps({'status': 'failed', 'password': '', 'reason': 'User doesn\'t exist!'})
            else:
                enc = json.dumps({'status': 'failed', 'password': '', 'reason': 'Invalid username or password'})
            self.wfile.write(bytes(enc, "utf-8"))
            print("OK")
        if self.path == "/clogin":
            self.send_response(200)
            self.send_header("Content-type", "text/plain")
            self.end_headers()
            name, password = loadWithHash(body.decode("utf-8"))
            print(name, password, doauth(name, password))
            enc = ""
            if(doauth(name, password)):
                addplayer(name)
                enc = getplayerid(name)
            elif not userexists(name):
                enc = "user doesnt exist"
            else:
                enc = "failure"
            self.wfile.write(bytes(enc, "utf-8"))
            print("OK")
        if self.path == "/gameplayToken":
            self.send_response(200)
            self.send_header("Content-type", "text/plain")
            self.end_headers()
            gzipd = gzip.decompress(body)
            id = gzipd.decode("utf-8")
            enc = ""
            plr = getplayerbyid(id)
            if plr is not None:
                enc = plr
                removeplayer(getplayerbyid(id))
            elif not getplayerbyid(id):
                enc = "user doesnt exist"
            else:
                enc = "failure"
            self.wfile.write(bytes(enc, "utf-8"))
            print("OK")
        if self.path == "/changeAvatar":
            self.send_response(200)
            self.send_header("Content-type", "text/plain")
            self.end_headers()
            if self.headers["Cookie"] != None:
                parsed = SimpleCookie()
                parsed.load(self.headers["Cookie"])
                dictionary = {k: v.value for k, v in parsed.items()}
                password, name = loadWithHash(dictionary["RBX07AUTH"])
                decode = body.decode("utf-8")
                if doauth(name, password):
                    changeAvatar(name, decode)
        if self.path == "/changeBio":
            self.send_response(200)
            self.send_header("Content-type", "text/plain")
            self.end_headers()
            if self.headers["Cookie"] != None:
                parsed = SimpleCookie()
                parsed.load(self.headers["Cookie"])
                dictionary = {k: v.value for k, v in parsed.items()}
                password, name = loadWithHash(dictionary["RBX07AUTH"])
                decode = body.decode("utf-8")
                load = json.loads(decode)
                print(load)
                if doauth(name, password):
                    changeBio(name, load["bio"])
        if self.path == "/report":
            self.send_response(200)
            self.send_header("Content-type", "text/plain")
            self.end_headers()
            data = body.decode("utf-8")

def docommands():
    while (1):
        try:

            cmdin = input(">> ")
            spl = cmdin.split(" ")
            cmd = spl[0]
            arg = spl[1]

            if cmd == "make":
                if arg == "invitekey":
                    key = create_key()
                    print("Created key: '{}'".format(key))
            elif cmd == "list":
                if arg == "keys":
                    for k in invite_keys:
                        print("<<",k)
                if arg == "users":
                    for f in os.listdir(workingUsersPath):
                        user = f.replace(".txt", "")
                        print("<<",user)
            elif cmd == "clear":
                if arg == "all":
                    yn = input('WARNING THIS DELETES ALL GAMES AND USERS! ARE YOU SURE? >> ')
                    if yn.upper() == 'Y':
                        for f in os.listdir(workingUsersPath):
                            p = os.path.join(workingUsersPath, f)
                            print("Removing file.. '{}'".format(p))
                            os.remove(p)
                        for f in os.listdir(workingPlacePath):
                            p = os.path.join(workingPlacePath, f)
                            print("Removing file.. '{}'".format(p))
                            os.remove(p)
        except Exception as e:
            print("Failed to execute command: {}, with exception: {}".format(cmd, e))

thread = Thread(target=docommands)
thread.start()
web = HTTPServer((host, port), RobloxPythonThreshold)
web.serve_forever()