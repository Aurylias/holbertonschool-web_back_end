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

    print("{} logs".format(mongo_collection.count_documents({})))
    print("Methods:")

    for method in METHODS:
        count = mongo_collection.count_documents({"method": method})
        print("\tmethod {}: {}".format(method, count))

    status = mongo_collection.count_documents({"method": "GET",
                                               "path": "/status"})
    print("{} status check".format(status))
