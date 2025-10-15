
import socket
from random import randrange

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind(("10.0.1.5", 5364))

class Client:
    def __init__(self):
        self.socket = None
        self.id = None
    def __eq__(self, other):
        return self.id == other.id

play_its = []

while True:
    data, addr = sock.recvfrom(32768)

    if addr[0] == "10.0.1.5":
        if addr[1] != 53640:

            try:
                sock1 = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
                new = ("10.0.1.5", randrange(2, 5873))

                print(f"From Playit:{addr[1]} <==> RobloxServer {len(data)} bytes")

                c = Client()
                c.socket = sock1
                c.id = new[1]

                if c in play_its:
                    pass
                else:
                    print(f"Got playit {new[1]}")

                    play_its.append(c)
                    sock1.bind(new)

                sock1.sendto(data, ("10.0.1.5", 53640))

            except:
                pass
