import json

l = json.dumps({"a":1,"b":2})
d = json.loads(l)

d["c"] = 3

print(d)