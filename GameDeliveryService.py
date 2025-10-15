import gzip
import json
import os
import subprocess
import time
import zlib
from http.server import *
import socket
from io import BytesIO
from urllib.parse import urlparse
from urllib.parse import parse_qs
import threading

import requests

host = "10.0.1.5"
port = 20911

class Game:
    def __init__(self):
        self.hosted = False
        self.h = ""
        self.gid = 0
        self.id = 0

    def __eq__(self, other):
        if type(other) is Game:
            return self.h == other.h
        else:
            return self == other

def getSessionById(id):
    for i in games:
        print(i.h)
        if i.id == int(id):
            return i

def getAvailableServer(gid):
    for i in games:
        if not i.hosted and i.gid == 0:
            return i

def getSessionByGid(gid):
    for i in games:
        if i.gid == int(gid):
            return i

def read_rbxl(rbxl):
    r = open(rbxl, "r")
    s = r.read()
    r.close()
    return s

def zip_payload(payload: str) -> bytes:
    btsio = BytesIO()
    g = gzip.GzipFile(fileobj=btsio, mode='w')
    g.write(bytes(payload, 'utf8'))
    g.close()
    return btsio.getvalue()

def requestPlace(id):
    global currently_hosted
    s = getAvailableServer(int(id))
    if s:
        if getSessionByGid(id):
            return "game already hosted"
        else:
            currently_hosted = int(id)
            s.gid = int(id)
            return "Server started"
    else:
        if not getSessionByGid(id):
            return "no available servers"
    return "Unknown error whilst trying to request server"

def format_join_script(id, auth=""):
    script = """
    
    local cl = game:GetService("NetworkClient")
	cl:Connect("192.168.56.1", {}, math.random(123, 2832), 12)
	cl.Ticket = "Hello, World!"

	cl.ConnectionAccepted:connect(function(peer, repl)

		local p = game.Players.LocalPlayer
		game.Players:CreateLocalPlayer(0)

		local mk = repl:SendMarker()
		local rcv = false

		game:SetMessageBrickCount()

		mk.Received:connect(function()
			rcv = true
			local plr = repl:GetPlayer()
			game:SetMessage(string.format("got player %s", tostring(p)))
			repl:RequestCharacter()
			
			local nv = Instance.new('StringValue', plr)
		    nv.Name = "plrname"
		    nv.Value = "{}"
		end)

		while not rcv do
			workspace:ZoomToExtents()
			wait()
		end

		game:SetMessage("Waiting for Character")

		game:service("Visit")

		wait(1)
		game:ClearMessage()
	end)
	
    """.format(id, auth)
    return script

games = []
currently_hosted = 0

class RobloxPythonThreshold(BaseHTTPRequestHandler):

    def do_POST(self):

        if self.headers.get('Content-Length'):
            global currently_hosted
            cl = int(self.headers.get('Content-Length'))
            body = self.rfile.read(cl)

            if "/getPlaceRbxl" in self.path:
                self.send_response(200)
                self.send_header("Content-type", "text/plain")
                self.end_headers()

                name = gzip.decompress(body).decode('utf-8')
                if (name != ""):
                    av = requests.get(f"http://10.0.1.6/Launcher.aspx?type=4&PlaceId={name}")
                    print(av.text)
                    requests.post("http://10.0.1.6:8019/saveRbxl", json={"placeId":name, "data":av.text})
                    self.wfile.write(bytes(av.text, "utf-8"))

            if "/startPlace" in self.path:
                self.send_response(200)
                self.send_header("Content-type", "text/plain")
                self.end_headers()
                s = gzip.decompress(body).decode("utf-8")
                g = Game()
                g.h = s
                if not g in games:
                    games.append(g)
                    g.id = len(games)
                    self.wfile.write(bytes(str(g.id), "utf-8"))

            if "/getSessionByPlace" in self.path:

                self.send_response(200)
                self.send_header("Content-type", "text/plain")
                self.end_headers()
                id = body.decode("utf-8")
                if (id != ""):
                    s = getSessionByGid(id)
                    if s:
                        self.wfile.write(bytes(s.h, "utf-8"))
                    else:
                        self.wfile.write(bytes("Not being hosted", "utf-8"))

            if "/requestPlace" in self.path:
                self.send_response(200)
                self.send_header("Content-type", "text/plain")
                self.end_headers()

                id = body.decode("utf-8")
                if (id != ""):
                    self.wfile.write(bytes(requestPlace(id), "utf-8"))

            if "/confirmDone" in self.path:
                self.send_response(200)
                self.send_header("Content-type", "text/plain")
                self.end_headers()
                id = gzip.decompress(body).decode("utf-8")
                if (id != ""):
                    s = getSessionByGid(id)
                    s.hosted = True

            if "/confirmStop" in self.path:
                self.send_response(200)
                self.send_header("Content-type", "text/plain")
                self.end_headers()
                id = gzip.decompress(body).decode("utf-8")
                if (id != ""):
                    print("Shutting down session for", id)
                    s = getSessionByGid(id)
                    s.hosted = False
                    s.gid = 0

            if "/getGame" in self.path:

                self.send_response(200)
                self.send_header("Content-type", "text/plain")
                self.end_headers()

                id = gzip.decompress(body).decode("utf-8")

                if(id != ""):
                    s = getSessionById(id)
                    if s:
                        self.wfile.write(bytes(str(s.gid), "utf-8"))

            if "/getPlayerAvatar" in self.path:

                self.send_response(200)
                self.send_header("Content-type", "text/plain")
                self.end_headers()

                name = gzip.decompress(body).decode("utf-8")
                if(name != ""):
                    pass
                    ##av = requests.get(f"http://10.0.1.6/Launcher.aspx?type=7&User={name}")
                    ##print(av.text)
                    ##self.wfile.write(bytes(av.text, "utf-8"))


            if "/getHosted" in self.path:

                self.send_response(200)
                self.send_header("Content-type", "text/plain")
                self.end_headers()

                id = gzip.decompress(body).decode("utf-8")
                if(id != ""):
                    s = getSessionById(id)
                    if s:
                        self.wfile.write(bytes(str(s.hosted), "utf-8"))

    def do_GET(self):
        global currently_hosted
        if "/getCurrent/Hosted" in self.path:
            self.send_response(200)
            self.send_header("Content-type", "text/plain")
            self.end_headers()

            parsed = urlparse(self.path)
            port = parse_qs(parsed.query)["port"][0]
            gid = parse_qs(parsed.query)["gid"][0]

            if(currently_hosted != 0):
                r = requests.get(f"http://10.0.1.3:20881/places/getPlace/{currently_hosted}").text
                p = json.loads(r)["rbxl"]
                s = getSessionById(int(gid))
                s.h = str(port)
                self.wfile.write(bytes(p, "utf-8"))

            print(currently_hosted)

        if "/getCurrent/game" in self.path:
             self.send_response(200)
             self.send_header("Content-type", "text/plain")
             self.end_headers()

             game_rbxm = """
             <roblox xmlns:xmime="http://www.w3.org/2005/05/xmlmime" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:noNamespaceSchemaLocation="http://www.roblox.com/roblox.xsd" version="4">
                <External>null</External>
                <External>nil</External>
                <Item class="NumberValue" referent="RBX0">
                    <Properties>
                        <string name="Name">Game</string>
                        <double name="Value">{}</double>
                        <bool name="archivable">true</bool>
                    </Properties>
                </Item>
             </roblox>""".format(currently_hosted)
             self.wfile.write(bytes(game_rbxm, "utf-8"))

        if "/stopHosting/" in self.path:

            self.send_response(200)
            self.send_header("Content-type", "text/plain")
            self.end_headers()

            gid = self.path.split('/')[-1]
            print(gid)

            if (gid != ""):
                print("Shutting down session for", gid)
                s = getSessionByGid(gid)
                if(s):
                    s.hosted = False
                    s.gid = 0
                currently_hosted = 0
                print(currently_hosted)

        if "/game/join" in self.path:

            self.send_response(200)
            self.send_header("Content-type", "text/plain")
            self.end_headers()

            parsed = urlparse(self.path)
            pq = parse_qs(parsed.query)

            id = pq["id"][0]
            auth = pq["auth"][0]

            if(id):
                print(id)
                s = getSessionByGid(int(id))
                if s:
                    port = s.h
                    self.wfile.write(bytes(format_join_script(port, auth), "utf-8"))
                else:
                    self.wfile.write(bytes("No server for game id %i", "utf-8"))

        if "/requestServer/" in self.path:

            self.send_response(200)
            self.send_header("Content-type", "text/plain")
            self.end_headers()

            id = self.path.split("/")[-1]
            if(id):
                self.wfile.write(bytes(requestPlace(id), "utf-8"))

        if "/token" in self.path:
            self.send_response(200)
            self.send_header("Content-type", "text/plain")
            self.end_headers()

            auth = self.path.split("/")[-1]
            headers = {"Content-Encoding":"gzip"}

            r = requests.post("http://10.0.1.3:20891/gameplayToken", data=zip_payload(auth), headers=headers)
            game_rbxm = """
            <roblox xmlns:xmime="http://www.w3.org/2005/05/xmlmime" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:noNamespaceSchemaLocation="http://www.roblox.com/roblox.xsd" version="4">
               <External>null</External>
               <External>nil</External>
               <Item class="StringValue" referent="RBX0">
                   <Properties>
                       <string name="Name">PlayerName</string>
                       <string name="Value">{}</string>
                       <bool name="archivable">true</bool>
                   </Properties>
               </Item>
            </roblox>""".format(r.text)
            self.wfile.write(bytes(game_rbxm, "utf-8"))

        if "/charapp" in self.path:

            self.send_response(200)
            self.send_header("Content-type", "text/plain")
            self.end_headers()

            try:
                parsed = urlparse(self.path)
                pq = parse_qs(parsed.query)

                name = pq["name"][0]
                r = requests.get(f"http://10.0.1.3:20891/getUser/characterName={name}").text

                j = json.loads(r)
                avi = j["avatarInfo"]

                hat = j["hat"]

                headColor = avi["HeadBrickColor"]
                torsoColor = avi["TorsoBrickColor"]
                rightArm = avi["RightArmBrickColor"]
                leftArm = avi["LeftArmBrickColor"]
                rightLeg = avi["RightLegBrickColor"]
                leftLeg = avi["LeftLegBrickColor"]

                game_rbxm = """
                <roblox xmlns:xmime="http://www.w3.org/2005/05/xmlmime" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:noNamespaceSchemaLocation="http://www.roblox.com/roblox.xsd" version="4">
                   <External>null</External>
                   <External>nil</External>
                   <Item class="StringValue" referent="RBX0">
                       <Properties>
                           <string name="Name">CharApp</string>
                           <string name="Value">{}\n{}\n{}\n{}\n{}\n{}</string>
                           <bool name="archivable">true</bool>
                       </Properties>
                   </Item>
                </roblox>""".format(headColor, torsoColor, rightArm, leftArm, rightLeg, leftLeg)
                self.wfile.write(bytes(game_rbxm, "utf-8"))
            except:
                pass

        if "/auth" in self.path:

            self.send_response(200)
            self.send_header("Content-type", "text/plain")
            self.end_headers()

            parsed = urlparse(self.path)
            pq = parse_qs(parsed.query)

            username = pq["username"][0]
            password = pq["password"][0]

            r = json.loads(requests.post("http://10.0.1.3:20891/login", data={"password":password,"characterName":username}).text)
            t = requests.post("http://10.0.1.3:20891/clogin", data={"password":r["password"],"characterName":username}).text

            self.wfile.write(bytes(t,"utf-8"))

        if "/asset/" in self.path:

            self.send_response(200)
            self.send_header("Content-type", "text/plain")
            self.end_headers()

            parsed = urlparse(self.path)
            id = parse_qs(parsed.query)["id"][0]

            if int(id) == 11911558:
                self.wfile.write(bytes(read_rbxl("D:\\humanoidHealth.rbxm"), "utf-8"))



g = Game()
games.append(g)
g.id = len(games)

web = HTTPServer((host, port), RobloxPythonThreshold)
web.serve_forever()
