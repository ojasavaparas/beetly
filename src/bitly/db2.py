import os, json
import threading

class AppendOnlyDatabase:
    def __init__(self, file:str):
        self.file = file
        if not os.path.exists(file):
            open(file, "w").close()

    def appendonlywrites(self, key, value):
        '''
        pointer points to end of file 

        adds the value after the last row 
        '''
        if key is None:
            raise ValueError("key is invalid")
        with open(self.file, "a") as f:
            f.write(json.dumps({"key": key, "value": value}) + "\n")

    def readfromDB(self, key):
        '''last-match-wins: the newest line for a key is the truth'''
        if key is None:
            raise ValueError("key is invalid")
        result = None
        with open(self.file, "r") as f:
            for line in f:
                record = json.loads(line)
                if record["key"] == key:
                    result = record["value"]
        return result

if __name__ == "__main__":
    pass
    # if os.path.exists("append"):
    #         os.remove("append")
    # db = AppendOnlyDatabase("append")
    # db.appendonlywrites("a",1)
    # db.appendonlywrites("b",2)
    # db.appendonlywrites("c",3)
    # db.appendonlywrites("d",4)
    # db.appendonlywrites("e",5)
    # # t1 = thread 1 threading."someething" db.appendonlywrites("f",6)
    # t1 = threading.Thread(target=db.appendonlywrites, args=("f", 6))
    # # t2 = thread 2 threading."something" db.appendonlywrites("g",7)
    # t2 = threading.Thread(target=db.appendonlywrites, args=("g", 7))
    # # t1 start  and t2 start
    # t1.start()
    # t2.start()



