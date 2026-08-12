from db2 import AppendOnlyDatabase
from db import Database

db = AppendOnlyDatabase("append")
db.appendonlywrites("ojas", 29)
print("writer1 done")
# db = Database("append")
# db.writetoDB("aviral", 30)
# print("updater done")