import sys, json, urllib.request, urllib.error

BASE = "http://127.0.0.1:8001/db/"

def read(key):
    try:
        with urllib.request.urlopen(BASE + key) as r:
            print(json.load(r))
    except urllib.error.HTTPError as e:
        print(e.code, e.read().decode())

def write(key, raw):
    try:
        value = json.loads(raw)      # "31" becomes the number 31
    except json.JSONDecodeError:
        value = raw                  # plain words become strings
    req = urllib.request.Request(
        BASE + key,
        data=json.dumps({"value": value}).encode(),
        headers={"Content-Type": "application/json"},
        method="PUT",
    )
    try:
        with urllib.request.urlopen(req) as r:
            print(json.load(r))
    except urllib.error.HTTPError as e:
        print(e.code, e.read().decode())

if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "read":
        read(sys.argv[2])
    elif len(sys.argv) == 4 and sys.argv[1] == "write":
        write(sys.argv[2], sys.argv[3])
    else:
        print("usage: python3 client.py read <key>")
        print("       python3 client.py write <key> <value>")
