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

host = "10.0.1.5"
port = 21372

class RobloxPythonThreshold(BaseHTTPRequestHandler):
    def do_GET(self):
        print(self.path)
    def do_POST(self):

        cl = int(self.headers.get('Content-Length'))
        body = self.rfile.read(cl)
        print(self.path)

web = HTTPServer((host, port), RobloxPythonThreshold)
web.serve_forever()