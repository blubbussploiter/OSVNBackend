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
from urllib.parse import *

import threading

import requests

host = "10.0.1.5"
port = 2923

CURR_USER = ""

def read_rbxl(rbxl):
    r = open(rbxl, "r")
    s = r.read()
    r.close()
    return s

class RobloxPythonThreshold(BaseHTTPRequestHandler):

    def do_POST(self):
        global CURR_USER

        cl = int(self.headers.get('Content-Length'))
        body = self.rfile.read(cl)

        if "/top" in self.path:
            self.send_response(200)
            self.send_header("Content-type", "text/plain")
            self.end_headers()

            parsed = urlparse(self.path)
            type = parse_qs(parsed.query)["type"][0]

            if(type == "users"):
                self.wfile.write(bytes(CURR_USER, "utf-8"))

        if "/completeRender" in self.path:

            self.send_response(200)
            self.send_header("Content-type", "text/plain")
            self.end_headers()

            parsed = urlparse(self.path)
            p = parse_qs(parsed.query)["p"][0]

            lnk = f"D:\\07renders\\{p}.txt"

            if p == CURR_USER:
                CURR_USER = ""

            b64 = gzip.decompress(body)

            if (b64):
                op = open(lnk, "w")
                op.write(b64.decode("utf-8"))
                op.close()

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

                game_rbxm = "{}\n{}\n{}\n{}\n{}\n{}".format(headColor, torsoColor, rightArm, leftArm, rightLeg, leftLeg)
                self.wfile.write(bytes(game_rbxm, "utf-8"))
            except:
                pass

        if "/fetchRender" in self.path:
            self.send_response(200)
            self.send_header("Content-type", "text/plain")
            self.end_headers()

            parsed = json.loads(body.decode("utf-8"))
            type = parsed["type"]
            override = parsed["override"]

            if int(type) == 1:

                name = parsed["name"]
                lnk = f"D:\\07renders\\{name}.txt"

                if os.path.exists(lnk) and not bool(override):

                    op = open(lnk, "r")
                    self.wfile.write(bytes(op.read(), "utf-8"))
                    op.close()

                else:

                    CURR_USER = name

                    while(CURR_USER != ""):
                        time.sleep(1)

                    op = open(lnk, "r")
                    self.wfile.write(bytes(op.read(), "utf-8"))
                    op.close()

        pass
    def do_GET(self):
        if "/char" in self.path:

            self.send_response(200)
            self.send_header("Content-type", "text/plain")
            self.end_headers()

            self.wfile.write(bytes(read_rbxl("D:\\character.rbxm"), "utf-8"))

        pass

web = ThreadingHTTPServer((host, port), RobloxPythonThreshold)
web.serve_forever()