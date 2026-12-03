#!/usr/bin/env python3
"""
Module that provide stats about Nginx logs stored in MongoDB
"""

from pymongo import MongoClient

METHODS = ["GET", "POST", "PUT", "PATCH", "DELETE"]


def logs(mongo_collection):
    """
    Provide stats about Nginx logs stored in MongoDB
    """

    print(f"{mongo_collection.count_documents({})} logs")
    print("Methods:")

    for method in METHODS:
        count = mongo_collection.count_documents({"method": method})
        print(f"\tmethod {method}: {count}")
    
    status = mongo_collection.count_documents({"method": "GET",
                                               "path": "/status"})
    print(f"{status} status check")

if __name__ == "__main__":
    client = MongoClient('mongodb://127.0.0.1:27017')
    logs(client.logs.nginx)
