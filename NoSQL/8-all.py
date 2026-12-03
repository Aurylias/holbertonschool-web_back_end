#!/usr/bin/env python3
"""
Module that lists all documents in a collection
"""


def list_all(mongo_collection):
    """
    List all documents in the given collection
    """
    documents = list(mongo_collection.find()) 

    return documents if documents != [] else []
