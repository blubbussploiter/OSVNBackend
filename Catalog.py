import base64
import gzip
import hashlib
import json
import os
import subprocess
import time
import urllib
from http.server import *
import requests
import socket
import threading

import requests

host = "10.0.1.5"
port = 18273

plr = "10.0.1.3"
portp = 20891

desiredUsersPosition = "D:\\07Catalog"
workingHatsPath = os.path.join(desiredUsersPosition, "hats")
workingDecalsPath = os.path.join(desiredUsersPosition, "decals")
workingAudioPath = os.path.join(desiredUsersPosition, "audio")
workingTshirtsPath = os.path.join(desiredUsersPosition, "tshirts")

if not os.path.isdir(workingHatsPath):
    os.makedirs(workingHatsPath)

tshirts_approval_queue = []

def getHatById(id, jsony=False,ig=False):
    l = os.listdir(workingHatsPath)
    for f in l:
        p = os.path.join(workingHatsPath, f"{f}")
        if os.path.isfile(p):
            h = open(p, "r")

            r = h.read()
            h.close()

            jl = json.loads(r)
            __id = jl["Id"]
            if __id == id:
                if not jsony:
                    return f
                elif jsony:
                    return json.dumps({"name": jl["Name"], "desc": jl["Description"]})

    return "no hat with id"

def getDecalById(id):
    l = os.listdir(workingDecalsPath)
    for f in l:
        p = os.path.join(workingDecalsPath, f"{f}")
        print(p)
        split = p.split(".")
        if os.path.isfile(p) and split[1] == "txt":
            h = open(p, "r")

            r = h.read()
            h.close()

            jl = json.loads(r)
            __id = jl["id"]
            if __id == id:
                return readTexture(jl["decal"])

def getDecalFormat(id):
    l = os.listdir(workingDecalsPath)
    for f in l:
        p = os.path.join(workingDecalsPath, f"{f}")
        print(p)
        split = p.split(".")
        if os.path.isfile(p) and split[1] == "txt":
            h = open(p, "r")

            r = h.read()
            h.close()

            jl = json.loads(r)
            __id = jl["id"]
            if __id == id:
                return os.path.splitext(jl["decal"])[1]

def getAudioById(id):
    l = os.listdir(workingAudioPath)
    for f in l:
        p = os.path.join(workingAudioPath, f"{f}")
        print(p)
        split = p.split(".")
        if os.path.isfile(p) and split[1] == "txt":
            h = open(p, "r")

            r = h.read()
            h.close()

            jl = json.loads(r)
            __id = jl["id"]
            if __id == id:
                return readTexture(jl["audio"])

def getIngame(id):
    l = os.listdir(workingHatsPath)
    for f in l:
        p = os.path.join(workingHatsPath, f"{f}")
        if os.path.isfile(p):
            h = open(p, "r")

            r = h.read()
            h.close()

            jl = json.loads(r)
            __id = jl["Id"]
            if __id == id:
                return jl["Ingame"]
def readMesh(meshPath):
    h = open(meshPath, "r")
    return h.read()
    h.close()

def readModel(modelPath):
    h = open(modelPath, "r")
    return h.read()
    h.close()

def readTexture(meshPath):
    h = open(meshPath, "rb")
    return h.read()
    h.close()

def getMeshById(id):
    l = os.listdir(workingHatsPath)
    for f in l:
        p = os.path.join(workingHatsPath, f"{f}")
        if os.path.isfile(p):
            h = open(p, "r")

            r = h.read()
            h.close()

            jl = json.loads(r)
            __id = jl["Id"]
            mesh =  jl["Mesh"]
            if __id == id:
                return readMesh(mesh)
    return "no hat with id"

def getAttachmentPositions(id):
    l = os.listdir(workingHatsPath)
    for f in l:
        p = os.path.join(workingHatsPath, f"{f}")
        if os.path.isfile(p):
            h = open(p, "r")

            r = h.read()
            h.close()

            jl = json.loads(r)
            __id = jl["Id"]
            attachment =  jl["Attachment"]
            if __id == id:
                list = ""
                for pos in attachment:
                    list = list + f"{pos}\n"
                return list
    return "no hat with id"

def getScale(id):
    l = os.listdir(workingHatsPath)
    for f in l:
        p = os.path.join(workingHatsPath, f"{f}")
        if os.path.isfile(p):
            h = open(p, "r")

            r = h.read()
            h.close()

            jl = json.loads(r)
            __id = jl["Id"]
            scale =  jl["Scale"]
            if __id == id:
                list = ""
                for pos in scale:
                    list = list + f"{pos}\n"
                return list
    return "no hat with id"

def getTextureById(id):
    l = os.listdir(workingHatsPath)
    for f in l:
        p = os.path.join(workingHatsPath, f"{f}")
        if os.path.isfile(p):
            h = open(p, "r")

            r = h.read()
            h.close()

            jl = json.loads(r)
            __id = jl["Id"]
            texture =  jl["Texture"]
            if __id == id:
                return readTexture(texture)
    return "no hat with id"

def getThumbnail(id):
    l = os.listdir(workingHatsPath)
    for f in l:
        p = os.path.join(workingHatsPath, f"{f}")
        if os.path.isfile(p):
            h = open(p, "r")

            r = h.read()
            h.close()

            jl = json.loads(r)
            __id = jl["Id"]
            texture =  jl["Thumbnail"]
            if __id == id:
                return readTexture(texture)
    return "no hat with id"

def getPrice(id):
    l = os.listdir(workingHatsPath)
    for f in l:
        p = os.path.join(workingHatsPath, f"{f}")
        if os.path.isfile(p):
            h = open(p, "r")
            r = h.read()
            h.close()

            jl = json.loads(r)
            __id = jl["Id"]
            if __id == id:
                return jl["Price"]
    return "no hat with id"

def getHatRender(id):
    l = os.listdir(workingHatsPath)
    for f in l:
        p = os.path.join(workingHatsPath, f"{f}")
        if os.path.isfile(p):
            h = open(p, "r")

            r = h.read()
            h.close()

            jl = json.loads(r)
            __id = jl["Id"]
            model =  jl["Render"]
            if __id == id:
                return readModel(model)
    return "no hat with id"

def getHatOffsale(id):
    l = os.listdir(workingHatsPath)
    for f in l:
        p = os.path.join(workingHatsPath, f"{f}")
        if os.path.isfile(p):
            h = open(p, "r")

            r = h.read()
            h.close()

            jl = json.loads(r)
            __id = jl["Id"]
            if __id == id:
                try:
                    return "offsale" in jl or jl["offsale"]
                except:
                    return False
    return "no hat with id"

def getHatModel(id):
    l = os.listdir(workingHatsPath)
    for f in l:
        p = os.path.join(workingHatsPath, f"{f}")
        if os.path.isfile(p):
            h = open(p, "r")

            r = h.read()
            h.close()

            jl = json.loads(r)
            __id = jl["Id"]
            model =  jl["File"]
            if __id == id:
                return readModel(model)
    return "no hat with id"

def getFiles():
    l = os.listdir(workingHatsPath)
    c = 0
    for f in l:
        p = os.path.join(workingHatsPath, f"{f}")
        if os.path.isfile(p):
            c += 1
    return c

def check(auth):
    l = json.loads(auth.content)
    return l["status"] == "success"

class RobloxPythonThreshold(BaseHTTPRequestHandler):

    def do_GET(self):
        print(self.path)
        if "/hat" in self.path:
            self.send_response(200)
            self.send_header("Content-type", "text/plain")
            self.end_headers()
            split = self.path.split("/")
            id = split[-1]
            self.wfile.write(bytes(getHatById(int(id), True), "utf-8"))
        elif "/name" in self.path:
            self.send_response(200)
            self.send_header("Content-type", "text/plain")
            self.end_headers()
            split = self.path.split("/")
            id = split[-1]
            self.wfile.write(bytes(getIngame(int(id)), "utf-8"))
        elif "/mesh" in self.path:
            self.send_response(200)
            self.send_header("Content-type", "text/plain")
            self.end_headers()
            split = self.path.split("/")
            id = split[-1]
            self.wfile.write(bytes(getMeshById(int(id)), "utf-8"))
        elif "/attachments" in self.path:
            self.send_response(200)
            self.send_header("Content-type", "text/plain")
            self.end_headers()
            split = self.path.split("/")
            id = split[-1]
            self.wfile.write(bytes(getAttachmentPositions(int(id)), "utf-8"))
        elif "/scale" in self.path:
            self.send_response(200)
            self.send_header("Content-type", "text/plain")
            self.end_headers()
            split = self.path.split("/")
            id = split[-1]
            self.wfile.write(bytes(getScale(int(id)), "utf-8"))
        elif "/texture" in self.path:
            self.send_response(200)
            self.send_header("Content-type", "image/png")
            self.end_headers()
            split = self.path.split("/")
            id = split[-1]
            self.wfile.write(getTextureById(int(id)))
        elif "/decal" in self.path:

            split = self.path.split("/")
            id = split[-1]

            format = getDecalFormat(int(id))

            self.send_response(200)
            self.send_header("Content-type", f"image/{format}")
            self.end_headers()
            split = self.path.split("/")
            id = split[-1]
            self.wfile.write(getDecalById(int(id)))
        elif "/audio" in self.path:
            self.send_response(200)
            self.send_header("Content-type", "audio/wav")
            self.end_headers()
            split = self.path.split("/")
            id = split[-1]
            print(id)
            self.wfile.write(getAudioById(int(id)))
        elif "/model" in self.path:
            self.send_response(200)
            self.send_header("Content-type", "text/plain")
            self.end_headers()
            split = self.path.split("/")
            id = split[-1]
            self.wfile.write(bytes(getHatModel(int(id)), "utf-8"))
        elif "/price" in self.path:
            self.send_response(200)
            self.send_header("Content-type", "text/plain")
            self.end_headers()
            split = self.path.split("/")
            id = split[-1]
            print(id, getPrice(int(id)))
            self.wfile.write(bytes(str(getPrice(int(id))), "utf-8"))
            pass
        elif "/offsale" in self.path:
            split = self.path.split("/")
            id = split[-1]

            self.send_response(200)
            self.send_header("Content-type", "text/plain")
            self.end_headers()

            self.wfile.write(bytes(str(getHatOffsale(int(id))), "utf-8"))

        elif "/thumbnail" in self.path:

            split = self.path.split("/")
            id = split[-1]

            format = getDecalFormat(int(id))
            self.send_response(200)
            self.send_header("Content-type", f"image/png")
            self.end_headers()
            self.wfile.write(bytes(getThumbnail(int(id))))
            pass
        elif "/getHats" in self.path:
            self.send_response(200)
            self.send_header("Content-type", "text/plain")
            self.end_headers()
            amt = getFiles()
            f = []
            for i in range(amt, 0, -1):
                f.append(i)
            self.wfile.write(bytes(json.dumps({"hats":f}), "utf-8"))
        elif "/render" in self.path:
            self.send_response(200)
            self.send_header("Content-type", "text/plain")
            self.end_headers()
            split = self.path.split("/")
            id = split[-1]
            self.wfile.write(bytes(getHatRender(int(id)), "utf-8"))
        else:
            self.send_response(200)
            self.send_header("Content-type", "text/plain")
            self.end_headers()
            self.wfile.write(bytes("CatalogService", "utf-8"))
        pass

    def do_POST(self):

        if self.headers.get('Content-Length'):
            cl = int(self.headers.get('Content-Length'))
            body = self.rfile.read(cl)

            if "/doTransact" in self.path:
                self.send_response(200)
                self.send_header("Content-type", "text/plain")
                self.end_headers()
                decode = body.decode("utf-8")
                jl = json.loads(decode)
                username = jl["user"]
                passw = jl["password"]
                hat = jl["hat"]
                inf = urllib.parse.urlencode({"password": passw, "characterName": username})
                auth = requests.post(f"http://{plr}:{portp}/login", inf)
                if check(auth):
                    print("ok")
                    print(self.wfile.closed)
                    sd = []
                    def t(s):
                        c = requests.post(f"http://{plr}:{portp}/buyHat",
                                          json.dumps({"hat": hat, "user": username, "pass": passw})).content
                        s.append(c)
                        print(s)
                    s = threading.Thread(target=t, args=(sd,))
                    s.daemon = True
                    s.start()
                else:
                    self.wfile.write("access denied")

            if "/maketShirt":
                self.send_response(200)
                self.send_header("Content-type", "text/plain")
                self.end_headers()

                decode = body.decode("utf-8")
                jl = json.loads(decode)

web = HTTPServer((host, port), RobloxPythonThreshold)
web.serve_forever()