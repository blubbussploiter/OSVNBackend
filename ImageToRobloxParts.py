from http.server import *
from PIL import Image
import json
import os

host = "localhost"
port = 1337

def fileToRobloxParts(file):
    if os.path.isfile(file):
        opened = Image.open(file)
        opened = opened.convert("RGB")

        if opened.size[0] > 100:
            opened = opened.resize((round(opened.size[0] / (opened.size[1] / 50)), opened.size[1]))
            print("resize")
        if opened.size[1] > 100:
            opened = opened.resize((opened.size[0], round(opened.size[1] / (opened.size[1] / 50))))
            print("resize")
        width, height = opened.size
        Packet = []
        for x in range(0, width):
            for z in range(0, height):
                r, g, b = opened.getpixel((x, z))
                Json = json.dumps({"x": x, "z": z, "r": r, "g": g, "b": b})
                Packet.append(Json)
        return Packet
    else:
        print("Invalid file")

class RobloxPythonThreshold(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/plain")
        self.end_headers()
        pckt = fileToRobloxParts("D:\\lua.png")
        if(pckt != ""):
            self.wfile.write(bytes('\n'.join(pckt), "utf-8"))
        else:
            self.wfile.write(bytes("Failed", "utf-8"))
        print("Sent")

web = HTTPServer((host, port), RobloxPythonThreshold)
web.serve_forever()