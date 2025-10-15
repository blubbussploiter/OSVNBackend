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

host = "10.0.1.6"
port = 20912

curr = "no@*&@"
place_curr = 0

class RobloxPythonThreshold(BaseHTTPRequestHandler):

    def do_GET(self):

        if "/place" in self.path:

            self.send_response(200)
            self.send_header("Content-type", "text/plain")
            self.end_headers()

            spl = self.path.split('/')
            id = spl[-1]

            g = requests.get(f"https://blandosvn.uk/Launcher.aspx?type=4&PlaceId={id}").text
            if g != "":
                self.wfile.write(bytes(g, "utf-8"))


    def do_POST(self):

        global curr
        global place_curr

        if self.headers.get('Content-Length'):
            cl = int(self.headers.get('Content-Length'))
            body = self.rfile.read(cl)

            if self.path == "/curr":
                self.send_response(200)
                self.send_header("Content-type", "text/plain")
                self.end_headers()

                self.wfile.write(bytes(curr, "utf-8"))

            if self.path == "/pcurr":
                self.send_response(200)
                self.send_header("Content-type", "text/plain")
                self.end_headers()

                self.wfile.write(bytes(str(place_curr), "utf-8"))

            if self.path == "/curr_all":

                self.send_response(200)
                self.send_header("Content-type", "text/plain")
                self.end_headers()

                self.wfile.write(bytes(f"{place_curr} {curr}", "utf-8"))

            if "/getScreenshot" in self.path:

                p = body.decode('utf-8')
                l = json.loads(p)

                self.send_response(200)
                self.send_header("Content-type", "text/plain")
                self.end_headers()

                t = l["type"]
                if t == 1:

                    n = l["name"]
                    o = l["override"]
                    lnk = f"C:\\RCCCool\\client\\RCC\\{n}.txt"

                    if os.path.exists(lnk):
                        if not o:
                            op = open(lnk, "r")
                            self.wfile.write(bytes(op.read(), "utf-8"))
                            op.close()

                    if not os.path.exists(lnk) or o:
                        curr = n
                        while (curr != "no@*&@"):
                            print("waiting")
                            time.sleep(1)

                        print("Sending out.")

                        op = open(lnk, "r")
                        self.wfile.write(bytes(op.read(), "utf-8"))
                        op.close()
                if t == 2:

                    id = l["id"]
                    o = l["override"]

                    lnk = f"C:\\RCCCool\\client\\RCC\\place_-{id}.txt"

                    if os.path.exists(lnk):
                        if not o:
                            op = open(lnk, "r")
                            self.wfile.write(bytes(op.read(), "utf-8"))
                            op.close()

                    if not os.path.exists(lnk) or o:
                        place_curr = id
                        while (place_curr != 0):
                            print("waiting")
                            time.sleep(1)

                        print("Sending out.")

                        op = open(lnk, "r")
                        self.wfile.write(bytes(op.read(), "utf-8"))
                        op.close()

            if "/completeThumbnailCreation" in self.path:

                    self.send_response(200)
                    self.send_header("Content-type", "text/plain")
                    self.end_headers()

                    print(self.client_address)
                    if self.client_address[0] == "10.0.1.6":
                        curr = "no@*&@"
                    self.wfile.write(bytes("cool","utf-8"))

            if "/completePThumbnailCreation" in self.path:
                self.send_response(200)
                self.send_header("Content-type", "text/plain")
                self.end_headers()

                print(self.client_address)
                if self.client_address[0] == "10.0.1.6":
                    place_curr = 0
                self.wfile.write(bytes("cool", "utf-8"))


web = ThreadingHTTPServer((host, port), RobloxPythonThreshold)
web.serve_forever()