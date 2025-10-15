import base64
import gzip
import hashlib
import json
import os
import subprocess
import time
from urllib import parse
from http.server import *
import requests
import socket
import threading

import requests

host = "10.0.1.5"
port = 18273

desiredUsersPosition = "D:\\07Catalog"
workingHatsPath = os.path.join(desiredUsersPosition, "hats")
workingMeshPath = os.path.join(desiredUsersPosition, "mesh")
workingDecalsPath = os.path.join(desiredUsersPosition, "decals")
workingAudioPath = os.path.join(desiredUsersPosition, "audio")
workingTshirtsPath = os.path.join(desiredUsersPosition, "tshirts")
workingBadgesPath = os.path.join(desiredUsersPosition, "badges")
workingScriptsPath = os.path.join(desiredUsersPosition, "scripts")
workingShirtsPath = os.path.join(desiredUsersPosition, "shirts")
workingFacesPath = os.path.join(desiredUsersPosition, "face")
workingGearsPath = os.path.join(desiredUsersPosition, "gears")

if not os.path.isdir(workingHatsPath):
    os.makedirs(workingHatsPath)

def readfilebytes(file):
    handle = open(file, "rb")
    return handle.read()
    handle.close()

def readfile(file):
    handle = open(file, "r")
    return handle.read()
    handle.close()

def encode(file):
    with open(file, "rb") as image_file:
        return base64.b64encode(image_file.read())

def get_mesh_by_id(id):
    for f in os.listdir(workingMeshPath):
        joined = os.path.join(workingMeshPath, f)
        if os.path.isfile(joined):
            ext = os.path.splitext(joined)[1]
            if ext == ".txt":
                read = readfile(joined)
                parsed = json.loads(read)
                if parsed["id"] == id:
                    return read
    return "No mesh with id"

def get_gear_by_id(id):
    for f in os.listdir(workingGearsPath):
        joined = os.path.join(workingGearsPath, f)
        if os.path.isfile(joined):
            ext = os.path.splitext(joined)[1]
            if ext == ".txt":
                read = readfile(joined)
                parsed = json.loads(read)
                if parsed["id"] == id:
                    return read
    return "No gear with id"

def get_badge_by_id(id):
    for f in os.listdir(workingBadgesPath):
        joined = os.path.join(workingBadgesPath, f)
        if os.path.isfile(joined):
            ext = os.path.splitext(joined)[1]
            if ext == ".txt":
                read = readfile(joined)
                parsed = json.loads(read)
                if parsed["id"] == id:
                    return read
    return "No badge with id"

def get_face_by_id(id):
    for f in os.listdir(workingFacesPath):
        joined = os.path.join(workingFacesPath, f)
        if os.path.isfile(joined):
            ext = os.path.splitext(joined)[1]
            if ext == ".txt":
                read = readfile(joined)
                parsed = json.loads(read)
                if parsed["id"] == id:
                    return read
    return "No face with id"

def get_decal_by_id(id):
    for f in os.listdir(workingDecalsPath):
        joined = os.path.join(workingDecalsPath, f)
        if os.path.isfile(joined):
            ext = os.path.splitext(joined)[1]
            if ext == ".txt":
                read = readfile(joined)
                parsed = json.loads(read)
                if parsed["id"] == id:
                    return parsed["decal"]
    return "No decal with id"

def get_sound_by_id(id):
    for f in os.listdir(workingAudioPath):
        joined = os.path.join(workingAudioPath, f)
        if os.path.isfile(joined):
            ext = os.path.splitext(joined)[1]
            if ext == ".txt":
                read = readfile(joined)
                parsed = json.loads(read)
                if parsed["id"] == id:
                    return parsed["audio"]
    return "No sound with id"

def get_script_by_id(id):
    for f in os.listdir(workingScriptsPath):
        joined = os.path.join(workingScriptsPath, f)
        if os.path.isfile(joined):
            ext = os.path.splitext(joined)[1]
            if ext == ".txt":
                read = readfile(joined)
                parsed = json.loads(read)
                if parsed["id"] == id:
                    return parsed
    return "No script with id"

def get_hat_by_id(id):
    for f in os.listdir(workingHatsPath):
        joined = os.path.join(workingHatsPath, f)
        if os.path.isfile(joined):
            ext = os.path.splitext(joined)[1]
            if ext == ".txt":
                read = readfile(joined)
                parsed = json.loads(read)
                if parsed["id"] == id:
                    return parsed
    return "No hat with id"

def get_shirt_by_id(id):
    for f in os.listdir(workingShirtsPath):
        joined = os.path.join(workingShirtsPath, f)
        if os.path.isfile(joined):
            ext = os.path.splitext(joined)[1]
            if ext == ".txt":
                read = readfile(joined)
                parsed = json.loads(read)
                if parsed["id"] == id:
                    return read
    return "No shirt with id"

def get_badge_image(badge):
    r = get_badge_by_id(badge)
    loaded = json.loads(r)

    joined = os.path.join(workingBadgesPath, loaded["icon"])
    base64 = encode(joined)

    return base64

def get_gear_rbxl(id):
    r = get_gear_by_id(id)
    loaded = json.loads(r)

    joined = os.path.join(workingGearsPath, loaded["rbxm"])
    return readfile(joined)

def handle_badge_request(self):
    if "/getBadge" in self.path:
        self.send_response(200)
        self.send_header("Content-type", "text/plain")
        self.end_headers()

        try:
            parsed = parse.urlparse(self.path).query
            query = parse.parse_qs(parsed)

            info = get_badge_by_id(int(query["id"][0]))

            loaded = json.loads(info)
            loaded["icon"] = get_badge_image(int(query["id"][0])).decode("utf-8")

            self.wfile.write(bytes(json.dumps(loaded), "utf-8"))
        except:
            self.wfile.write(bytes("No badge with id %i", "utf-8"))

def getFiles(path):
    l = os.listdir(path)
    c = []
    for f in l:
        p = os.path.join(path, f"{f}")
        if os.path.isfile(p) and os.path.splitext(p)[1] == ".txt":
            c.append(p)
    return c

def handle_gear_request(self):

    if "/getGear" in self.path:

        self.send_response(200)
        self.send_header("Content-type", "text/plain")
        self.end_headers()

        try:
            parsed = parse.urlparse(self.path).query
            query = parse.parse_qs(parsed)

            rbxm = get_gear_rbxl(int(query["id"][0]))
            self.wfile.write(bytes(rbxm,"utf-8"))

        except Exception as e:
            self.wfile.write(bytes(f"Internal error: {e}", "utf-8"))
        pass

    if "/gears" in self.path:
        self.send_response(200)
        self.send_header("Content-type", "text/plain")
        self.end_headers()
        amt = getFiles(workingGearsPath)
        f = []
        for i in range(0,len(amt)):
            r = readfile(amt[i])
            p = json.loads(r)
            f.append(p["id"])
        self.wfile.write(bytes(json.dumps({"hats": f}), "utf-8"))

    if "/getPlayerGears" in self.path:

        self.send_response(200)
        self.send_header("Content-type", "text/plain")
        self.end_headers()

        try:
            parsed = parse.urlparse(self.path).query
            query = parse.parse_qs(parsed)

            user = query["user"][0]

            r = requests.get(f"http://10.0.1.3:20891/getUser/characterName={user}").text
            loaded = json.loads(r)

            self.wfile.write(bytes(json.dumps({"gears":loaded["equippedgears"]}), "utf-8"))

        except Exception as e:
            self.wfile.write(bytes(f"Internal error: {e}", "utf-8"))
        pass

def handle_face_request(self):
    if "/face" in self.path and not "/faces" in self.path:

        self.send_response(200)
        self.send_header("Content-type", "image/png")
        self.end_headers()

        split = self.path.split("/")
        id = split[-1]

        l = get_face_by_id(int(id))
        print(l)
        loaded = json.loads(l)

        d = readfilebytes(loaded["face"])
        self.wfile.write(d)
    if "/faces" in self.path:
        self.send_response(200)
        self.send_header("Content-type", "text/plain")
        self.end_headers()
        amt = getFiles(workingFacesPath)
        f = []
        for i in range(0,len(amt)):
            r = readfile(amt[i])
            p = json.loads(r)
            f.append(p["id"])
        self.wfile.write(bytes(json.dumps({"hats": f}), "utf-8"))

def handle_shirt_request(self):

    if "/shirt" in self.path and not "/shirts" in self.path:

        self.send_response(200)
        self.send_header("Content-type", "image/png")
        self.end_headers()

        split = self.path.split("/")
        id = split[-1]

        l = get_shirt_by_id(int(id))
        print(l)
        loaded = json.loads(l)

        d = readfilebytes(loaded["shirt"])
        self.wfile.write(d)
    if "/shirts" in self.path:
        self.send_response(200)
        self.send_header("Content-type", "text/plain")
        self.end_headers()
        amt = getFiles(workingShirtsPath)
        f = []
        for i in range(0,len(amt)):
            r = readfile(amt[i])
            p = json.loads(r)
            f.append(p["id"])
        self.wfile.write(bytes(json.dumps({"hats": f}), "utf-8"))
    
def handle_decal_request(self):
    if "/decal" in self.path:

        self.send_response(200)
        self.send_header("Content-type", "image/png")
        self.end_headers()

        split = self.path.split("/")
        id = split[-1]

        print(get_decal_by_id(int(id)))

        d = readfilebytes(get_decal_by_id(int(id)))
        self.wfile.write(d)

def handle_script_request(self):
    if "/script" in self.path:

        self.send_response(200)
        self.send_header("Content-type", "text/plain")
        self.end_headers()

        split = self.path.split("/")
        id = split[-1]

        m = get_script_by_id(int(id))

        script = readfile(m["script"])
        self.wfile.write(bytes(script, "utf-8"))

def handle_mesh_request(self):
    if "/mesh" in self.path:

        self.send_response(200)
        self.send_header("Content-type", "text/plain")
        self.end_headers()

        split = self.path.split("/")
        id = split[-1]

        m = get_mesh_by_id(int(id))
        loaded = json.loads(m)

        mesh = readfile(loaded["mesh"])
        self.wfile.write(bytes(mesh, "utf-8"))

def handle_sound_request(self):

    if "/sound" in self.path:

        self.send_response(200)
        self.send_header("Content-type", "audio/wav")
        self.end_headers()

        split = self.path.split("/")
        id = split[-1]

        s = get_sound_by_id(int(id))
        r = readfilebytes(s)

        self.wfile.write(r)

def handle_hat_request(self):

    if "/hat" in self.path:

        self.send_response(200)
        self.send_header("Content-type", "text/plain")
        self.end_headers()

        split = self.path.split("/")
        id = split[-1]

        p = get_hat_by_id(int(id))
        rbxm = p["rbxm"]
        joined = os.path.join(workingHatsPath, rbxm)
        h = open(joined, "r")
        r = h.read()
        h.close()

        self.wfile.write(bytes(r, "utf-8"))

    if "/infoHat" in self.path:
        self.send_response(200)
        self.send_header("Content-type", "text/plain")
        self.end_headers()

        split = self.path.split("/")
        id = split[-1]

        type = get_content_type(int(id))

        if type == "hat":
            p = get_hat_by_id(int(id))
            dumped = json.dumps({"name": p["name"], "desc": p["desc"], "owner": p["owner"]})

            self.wfile.write(bytes(dumped, "utf-8"))
        if type == "gear":
            p = json.loads(get_gear_by_id(int(id)))
            dumped = json.dumps({"name": p["name"], "desc": p["desc"], "owner": p["owner"]})

            self.wfile.write(bytes(dumped, "utf-8"))
        if type == "face":
            p = json.loads(get_face_by_id(int(id)))
            dumped = json.dumps({"name": p["name"], "desc": p["desc"], "owner": p["owner"]})

            self.wfile.write(bytes(dumped, "utf-8"))
        if type == "shirt":
            p = json.loads(get_shirt_by_id(int(id)))
            dumped = json.dumps({"name": p["name"], "desc": p["desc"], "owner": p["owner"]})

            self.wfile.write(bytes(dumped, "utf-8"))

    if "/getHats" in self.path:

        self.send_response(200)
        self.send_header("Content-type", "text/plain")
        self.end_headers()
        amt = getFiles(workingHatsPath)
        f = []
        for i in range(0,len(amt)):
            r = readfile(amt[i])
            p = json.loads(r)
            f.append(p["id"])
        self.wfile.write(bytes(json.dumps({"hats": f}), "utf-8"))

def get_content_type(content_id):

    d = get_decal_by_id(content_id)
    g = get_gear_by_id(content_id)
    b = get_badge_by_id(content_id)
    m = get_mesh_by_id(content_id)
    s = get_sound_by_id(content_id)
    h = get_hat_by_id(content_id)
    sc = get_script_by_id(content_id)
    f = get_face_by_id(content_id)
    sh = get_shirt_by_id(content_id)

    if not "No decal" in d:
        return "decal"
    if not "No gear" in g:
        return "gear"
    if not "No badge" in b:
        return "badge"
    if not "No mesh" in m:
        return "mesh"
    if not "No sound" in s:
        return "sound"
    if not "No hat" in h:
        return "hat"
    if not "No script" in sc:
        return "script"
    if not "No face" in f:
        return "face"
    if not "No shirt" in sh:
        return "shirt"

def get_content_by_id(content_id):
    type = get_content_type(content_id)

    if type == "gear":
        return get_gear_by_id(content_id)
    if type == "hat":
        return json.dumps(get_hat_by_id(content_id))
    if type == "decal":
        return get_decal_by_id(content_id)
    if type == "face":
        return get_face_by_id(content_id)
    if type == "shirt":
        return get_shirt_by_id(content_id)
    else:
        return None

class RobloxPythonThreshold(BaseHTTPRequestHandler):

    def do_GET(self):

        if "/content_type" in self.path:

            self.send_response(200)
            self.send_header("Content-type", "text/plain")
            self.end_headers()

            parsed = parse.urlparse(self.path).query
            query = parse.parse_qs(parsed)

            user = query["id"][0]
            type = get_content_type(int(user))

            self.wfile.write(bytes(type, "utf-8"))

        if "/contentThumbnail" in self.path:

            self.send_response(200)
            self.send_header("Content-type", "text/plain")
            self.end_headers()

            parsed = parse.urlparse(self.path).query
            query = parse.parse_qs(parsed)

            user = query["id"][0]
            type = get_content_type(int(user))

            print(type)

            if type == "hat":
                hat = get_hat_by_id(int(user))
                name = hat["name"].lower().replace(" ", "")
                print("thumb:",name)
                r = os.path.join(workingHatsPath, f"{name}.png")
                self.wfile.write(encode(r))
            if type == "shirt":
                self.wfile.write(requests.post("http://10.0.1.6:2923/fetchRender", json={"type":3,"id":int(user),"override":False}).content)
            if type == "gear":
                hat = json.loads(get_gear_by_id(int(user)))
                name = hat["name"].lower().replace(" ", "")
                r = os.path.join(workingGearsPath, f"{name}.png")
                self.wfile.write(encode(r))
            if type == "face":
                f = json.loads(get_face_by_id(int(user)))
                d = encode(f["face"])
                self.wfile.write(d)                

        if "/offsale" in self.path:
            split = self.path.split("/")
            id = split[-1]

            self.send_response(200)
            self.send_header("Content-type", "text/plain")
            self.end_headers()

            type = get_content_type(int(id))

            if type == "hat":
                p = get_hat_by_id(int(id))
                self.wfile.write(bytes(str(p["offsale"]), 'utf-8'))
            if type == "gear":
                p = json.loads(get_gear_by_id(int(id)))
                self.wfile.write(bytes(str(p["offsale"]), 'utf-8'))
            if type == "face":
                p = json.loads(get_face_by_id(int(id)))
                self.wfile.write(bytes(str(False),"utf-8"))
        if "/price" in self.path:
            split = self.path.split("/")
            id = split[-1]

            self.send_response(200)
            self.send_header("Content-type", "text/plain")
            self.end_headers()

            c = get_content_by_id(int(id))
            if c != None:
                print(c)
                p = json.loads(c)
                self.wfile.write(bytes(str(p["price"]), "utf-8"))
            else:
                self.wfile.write(bytes("0", "utf-8"))

        if "/exists" in self.path:

            split = self.path.split("/")
            id = split[-1]

            self.send_response(200)
            self.send_header("Content-type", "text/plain")
            self.end_headers()

            self.wfile.write(bytes(str(get_content_by_id(int(id)) != None), "utf-8"))

        handle_badge_request(self)
        handle_gear_request(self)
        handle_decal_request(self)
        handle_mesh_request(self)
        handle_sound_request(self)
        handle_hat_request(self)
        handle_script_request(self)
        handle_face_request(self)
        handle_shirt_request(self)

    def do_POST(self):

        if self.headers.get('Content-Length'):
            cl = int(self.headers.get('Content-Length'))
            body = self.rfile.read(cl)

            print(body)

web = ThreadingHTTPServer((host, port), RobloxPythonThreshold)
web.serve_forever()
