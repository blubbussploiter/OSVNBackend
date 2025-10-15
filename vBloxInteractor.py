import requests

BASE_URL = "http://overblox.ct8.pl/"
session = requests.Session()

s = session.post(f"{BASE_URL}data/logaction.php", data={"username":"whirlpool","password":"w42hX8xppTBAHcZ","_ctl0:Login1:LoginBtn":"Log+In","_ctl0:Login1:hiddenEmail":""})
print(session.cookies.get("PHPSESSID"))