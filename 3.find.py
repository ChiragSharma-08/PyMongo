import pymongo

if __name__ == "__main__":
    client = pymongo.MongoClient("mongodb://localhost:27017")
    print(client)
    db = client['Chirag']

    collection = db['mySampleCollection']
    one = collection.find_one({'name':'Chirag'})
    print(one)

    # finde Many
    allDocs = collection .find({"name":"Chirag"})
    for item in allDocs:
        print(item)

    # finde Specific
    allDocs = collection .find({"name":"Chirag"}, {"name":1, "_id":0})
    for item in allDocs:
        print(item)

    # Count documents
    count = collection.count_documents({})
    print(count)
    count = collection.count_documents({'marks':{'$gt':36}})
    print(count)