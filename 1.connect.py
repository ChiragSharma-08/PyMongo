import pymongo

if __name__ == '__main__':
    client = pymongo.MongoClient('mongodb://localhost:27017')
    print(client)

    # List all database
    allDBs = client.list_database_names()
    print(allDBs)

    col = client['Chirag'] # iF IT SHOWS ERROR THENGO TO 2.INSERT.PY AND RUN IT FIRST
    print(col.list_collection_names())