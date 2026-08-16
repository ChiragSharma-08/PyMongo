import pymongo

if __name__ == "__main__":
    client = pymongo.MongoClient("mongodb://localhost:27017")
    print(client)
    db = client['Chirag']
    collection = db['mySampleCollection']

    rec = {"name": "Harish"}

    #Delete One
    collection.delete_one(rec)

    # Delete Many
    collection.delete_many(rec)

    # We can also update manythis way to see the properties of our update like 'modified count'
    deleted = collection.delete_many(rec)
    print(deleted.deleted_count)