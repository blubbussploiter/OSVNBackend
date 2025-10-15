import base64
import gzip
import time
from http.server import *
import socket
import threading

import requests

host = "10.0.1.5"
port = 20921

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

def getAvailableServer():
    for i in games:
        if not i.hosted and i.gid == 0:
            return i

def getSessionByGid(gid):
    for i in games:
        if i.gid == int(gid):
            return i

games = []

class RobloxPythonThreshold(BaseHTTPRequestHandler):

    def do_GET(self):
            self.send_response(200)
            self.send_header("Content-type", "text/plain")
            self.end_headers()
            spl = self.path.split("/")
            ##b64 = spl[-1]

            print(spl)
            ##if b64:
                ##f = open("D:\\image.png", "wb")
                ##dec = base64.b64decode(b64)
                ##f.write(dec)
                ##f.close()

    def do_POST(self):

        if self.headers.get('Content-Length'):
            cl = int(self.headers.get('Content-Length'))
            body = self.rfile.read(cl)

            self.send_response(200)
            self.send_header("Content-type", "text/plain")
            self.send_header("Accept-Encoding", "rbxz")
            self.end_headers()

            ##id = gzip.decompress(body).decode("utf-8")
            print(self.headers)
            print(body)

web = HTTPServer((host, port), RobloxPythonThreshold)
web.serve_forever()