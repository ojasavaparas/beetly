import os, json

class Database:
    def __init__(self, file:str):
        self.file = file
        if not os.path.exists(file):
            open(file, "w").close()
        
    def readfromDB(self, key:str):
        if key is None:
            raise ValueError("key is invalid")
        with open(self.file, "r") as f:
            for i in f:
                record = json.loads(i)
                if record["key"] == key:
                    return record["value"]
        return None

    def writetoDB(self, key:str, value):
        if key is None:
            raise ValueError("key is invalid")
        if self.readfromDB(key) is None:
            with open(self.file, "a") as f:
                f.write(json.dumps({"key": key, "value": value}) + "\n")
        else:
            records = []
            with open(self.file, "r") as f:
                for i in f:
                    record = json.loads(i)
                    if record["key"] == key:
                        records.append({"key": key, "value": value})
                    else:
                        records.append(record)
            with open(self.file, "w") as f:
                for r in records:
                    f.write(json.dumps(r) + "\n")

    def deletefromDB(self, key:str):
        if key is None:
            raise ValueError("key is invalid")
        temp = []
        with open(self.file, "r") as f:
            for i in f:
                record = json.loads(i)
                if record["key"] != key:
                    temp.append(record)
        with open(self.file, "w") as f:
            for s in temp:
                f.write(json.dumps(s) + "\n")

if __name__ == "__main__":
    if os.path.exists("bitly"):
        os.remove("bitly")
    db = Database("bitly")
    db.writetoDB("aviral", 29)
    db.writetoDB("niles", 28)
    db.writetoDB("kayla", 24)
    print(db.readfromDB("aviral"))
    db.writetoDB("aviral", 30)
    print(db.readfromDB("aviral"))


