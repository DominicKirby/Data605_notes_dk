import pymongo

client = pymongo.MongoClient("mongodb://3.72.111.208:27017")

db = client["ec2"]
col = db["test_collection"]
col.insert_one({"success" : True})

for document in col.find():
    print(document)



