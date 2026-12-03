#!/usr/bin/env python3
"""
Module that changes all topics of a school documents based on the name
"""


def update_topics(mongo_collection, name, topics):
    """
    Changes all topics of a school documents based on the name
    """

    return mongo_collection.update_many(
        {"name": name},
        {"$set": {"topics": topics}}
    )
