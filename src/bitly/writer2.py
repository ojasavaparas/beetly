from db2 import AppendOnlyDatabase
from db import Database

db = AppendOnlyDatabase("append")
db.appendonlywrites("aviral", 29)
print("writer1 done")
# db = Database("append")
# db.writetoDB("ojas", 29)
# print("updater done")