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
port = 29281

print("Started on ", host, port)

CURRENT_LUA_SCRIPT = ""
CURRENT_LUA_RETURN = ""

LUA_KEY = "OSVN-[2381]"
RETURN_KEY = "OSVN-LUA-RETURN-KEY0[29323j2n3idnqwsiwNSidWMDkxnmZJWnsKWNwdmndiwNDwjswN]"

class RobloxPythonThreshold(BaseHTTPRequestHandler):

    def do_POST(self):

        global CURRENT_LUA_RETURN
        global CURRENT_LUA_SCRIPT

        cl = int(self.headers.get('Content-Length'))
        body = self.rfile.read(cl)

        if "/runLua" in self.path:

            self.send_response(200)
            self.send_header("Content-type", "text/plain")
            self.end_headers()

            LOADED = body.decode("utf-8")
            bogus_url = f"http://10.0.1.5:1337?{LOADED}"

            PARSED = urlparse(bogus_url).query
            QUERY = parse_qs(PARSED)

            LUA_SCRIPT = QUERY["lua"][0]
            KEY = QUERY["key"][0]

            print(KEY, LUA_KEY)

            if KEY == LUA_KEY:
                CURRENT_LUA_SCRIPT = LUA_SCRIPT
                while CURRENT_LUA_SCRIPT != "":
                    time.sleep(1)

                self.wfile.write(bytes(CURRENT_LUA_RETURN, "utf-8"))
            else:
                self.wfile.write(bytes("Access denied!", "utf-8"))

        if "/sendReturn" in self.path:

            self.send_response(200)
            self.send_header("Content-type", "text/plain")
            self.end_headers()

            ##RETURN = gzip.decompress(body).decode("utf-8")
            LOADED = json.loads(body.decode("utf-8"))

            print(LOADED)

            KEY = LOADED["key"]
            RET = LOADED["ret"]

            if KEY == RETURN_KEY:
                CURRENT_LUA_RETURN = RET
                CURRENT_LUA_SCRIPT = ""

        if "/getCurrentScript" in self.path:
            self.send_response(200)
            self.send_header("Content-type", "text/plain")
            self.end_headers()

            self.wfile.write(bytes(CURRENT_LUA_SCRIPT, "utf-8"))

web = ThreadingHTTPServer((host, port), RobloxPythonThreshold)
web.serve_forever()