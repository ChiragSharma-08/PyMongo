import pymongo

if __name__ == '__main__':
    client = pymongo.MongoClient('mongodb://localhost:27017')
    print(client)
    db = client["Chirag"]
    collection = db["mySampleCollection"]

    #InsertOne
    dictionary = {"name": "Chirag", "marks":50}
    collection.insert_one(dictionary)

    #InsertMany
    insertThese=  [
        {'Name': 'Harish', 'Location': 'Delhi', 'Marks': 34},
        {'Name': 'Rahul', 'Location': 'Chennai', 'Marks' : 24},
        {'Name': 'Shubham', 'Location': 'Bangalore', 'Marks': 36},
        {'Name': 'Lovish', 'Location': 'Kolkata', 'Marks' : 24}
    ]
    collection.insert_many(insertThese)

    # customID
    dictionary = {"_id":55,"name": "Rahul", "marks":55}
    # collection.insert_one(dictionary)
    