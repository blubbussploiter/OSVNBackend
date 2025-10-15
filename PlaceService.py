import hashlib
from http.server import *
import gzip
import json
import os

import requests

desiredPlacePosition = "D:\\07Places"
workingPlacePath = os.path.join(desiredPlacePosition, "places")
desiredUsersPosition = "D:\\07Users"
workingUsersPath = os.path.join(desiredUsersPosition, "users")

if not os.path.isdir(workingPlacePath):
    os.makedirs(workingPlacePath)

host = "10.0.1.5"
port = 20881

class Place():
    def __init__(self):
        self.id = 0
        self.description = ""
        self.name = ""

def getPlaces():
    s = []
    for p in os.listdir(workingPlacePath):
        fullName = os.path.join(workingPlacePath, p)
        with open(fullName, "r") as f:
            plc = Place()
            lines = f.readlines()
            plc.name = p.replace(".txt", "")
            plc.host = lines[0]
            plc.description = lines[1]
            plc.id = int(lines[2])
            s.append(plc)
    return s

def getPlaceInfo(p):
    fullName = os.path.join(workingPlacePath, f"{p}.txt")
    with open(fullName, "r") as f:
        plc = Place()
        lines = f.readlines()
        plc.name = p.replace(".txt", "")
        plc.id = int(lines[2])
        plc.host = lines[1]
        plc.description = lines[0]
        f.close()
        return plc
    return None

def addPlace(p):
    pf = open(os.path.join(workingPlacePath, f"{p.name}.txt"), "w")
    p.id = len(os.listdir(workingPlacePath))
    pf.write(f"{p.description}\n{p.id}")
    pf.close()

def getvaluebyeq(eq):
    return eq.split("=")[1]

def getPlaceById(id):
    files = os.listdir(workingPlacePath)
    try:
        for p in files:

            f = open(os.path.join(workingPlacePath, p), "r")
            read = f.readlines()
            f.close()

            __id = read[-1]

            if __id == str(id):
                print(p)
                return p.replace(".txt","")

    except: return "no place"

def hashbrown(password):
    todigest = hashlib.md5(password.encode())
    return todigest.hexdigest()

def userexists(username):
    return os.path.isfile(os.path.join(workingUsersPath, f"{username}.txt"))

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

def getPlayerPlaceId(name):

    p = os.path.join(workingUsersPath, f"{name}.txt")
    r = open(p, "r")

    read = r.readline()
    load = json.loads(read)
    r.close()

    return load["placeId"]

class RobloxPythonThreshold(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/":
            self.send_response(200)
            self.send_header("Content-type", "text/plain")
            self.end_headers()
            self.wfile.write(bytes("Hello Roblox", "utf-8"))
        if self.path == "/places/getPlaces":
            self.send_response(200)
            self.send_header("Content-type", "text/plain")
            self.end_headers()
            n = []
            for p in getPlaces():
                n.append(bytes(json.dumps({"placeName": p.name, "id": p.id, "description": p.description, "host": p.host}), "utf-8"))
            self.wfile.writelines(n)
        if "/places/getPlace/" in self.path:
            self.send_response(200)
            self.send_header("Content-type", "text/plain")
            self.end_headers()
            split = self.path.split("/")
            id = split[-1]
            p = getPlaceInfo(getPlaceById(id))
            self.wfile.write(bytes(json.dumps({"placeName": p.name, "id": p.id, "description": p.description, "host": p.host}), "utf-8"))
        elif self.path == "/places":
            self.send_response(403)
        else:
            self.send_response(404)

    def do_POST(self):

        cl = int(self.headers.get('Content-Length'))
        body = self.rfile.read(cl)

        decompressed = ""
        try:
            decompressed = gzip.decompress(body).decode("utf-8")
        except gzip.BadGzipFile:
            decompressed = body.decode("utf-8")

        if self.path == "/uploadPlace":

            self.send_response(200)
            self.send_header("Content-type", "text/plain")
            self.end_headers()

            try:

                parsed = json.loads(decompressed)
                username, password = parsed["username"], parsed["password"]

                if doauth(username, hashbrown(password)):

                    p = Place()

                    p.name = parsed["placeName"]
                    p.description = parsed["description"]

                    try:
                        if getPlayerPlaceId(username) == 0:
                            addPlace(p)
                        else:

                            plc = getPlaceById(getPlayerPlaceId(username))

                            plctxt = "{}.txt".format(plc)
                            ppath = os.path.join(workingPlacePath, plctxt)

                            nplctxt = "{}.txt".format(p.name)
                            npath = os.path.join(workingPlacePath, nplctxt)

                            os.rename(ppath, npath)

                            pf = open(os.path.join(workingPlacePath, f"{p.name}.txt"), "w")
                            pf.write(f"{p.description}\n{getPlayerPlaceId(username)}")

                            pf.close()

                    except Exception as e:
                        print(f"failed to write place: {e}")
                    self.wfile.write(bytes(str(p.id), "utf-8"))
                else:
                    self.wfile.write(bytes("unauthorized place publishing", "utf-8"))

            except json.JSONDecodeError:
                print("failed to parse json")


web = HTTPServer((host, port), RobloxPythonThreshold)
web.serve_forever()