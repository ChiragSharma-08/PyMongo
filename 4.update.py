import pymongo

if __name__ == "__main__":
    client = pymongo.MongoClient("mongodb://localhost:27017")
    print(client)
    db = client['Chirag']
    collection = db['mySampleCollection']

    prev = {"name": "Chirag"}
    nextt = {"$set": {"marks": 60}}

    # Update one
    collection.update_one(prev,nextt)

    # Update Many
    collection.update_many(prev,nextt)

    # We can also update manythis way to see the properties of our update like 'modified count'
    up = collection.update_many(prev,nextt)
    print(up.modified_count)