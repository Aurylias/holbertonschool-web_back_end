#!/usr/bin/env python3
"""Helper function for pagination"""
from typing import Tuple


def index_range(page: int, page_size: int) -> Tuple[int, int]:
    """
    Return the start and end index for a given page.

    Pages are 1-indexed: page 1 covers [0, page_size].
    """

    start = (page - 1) * page_size
    end = page * page_size

    return start, end


if __name__ == "__main__":
    s, e = index_range(1, 7)
    print(f"The index start at '{s}' and stop at '{e}'")

    s, e = index_range(3, 15)
    print(f"The index start at '{s}' and stop at '{e}'")
