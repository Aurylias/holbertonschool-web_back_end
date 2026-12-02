#!/usr/bin/env python3
"""Simple pagination over a CSV dataset."""
import csv
import math
from typing import List, Tuple, Dict


class Server:
    """
    Server class to paginate a database of popular baby names.
    """

    DATA_FILE = "Popular_Baby_Names.csv"

    def __init__(self):
        self.__dataset = None

    def dataset(self) -> List[List]:
        """
        Cached dataset
        """

        if self.__dataset is None:
            with open(self.DATA_FILE) as f:
                reader = csv.reader(f)
                dataset = [row for row in reader]
            self.__dataset = dataset[1:]

        return self.__dataset

    def index_range(self, page: int, page_size: int) -> Tuple[int, int]:
        """
        Return the start and end index for a given page.

        Pages are 1-indexed: page 1 covers [0, page_size].
        """

        start = (page - 1) * page_size
        end = page * page_size

        return start, end

    def get_page(self, page: int = 1, page_size: int = 10) -> List[List]:
        """
        Return the rows of the requested page.
        """

        assert isinstance(page, int) and page > 0
        assert isinstance(page_size, int) and page > 0

        start, end = self.index_range(page, page_size)

        return self.dataset()[start:end]

    def get_hyper(self, page: int = 1, page_size: int = 10) -> Dict:
        """
        Return a page plus hypermedia metadata.
        """

        data = self.get_page(page, page_size)
        total_page = math.ceil(len(self.dataset()) / page_size)
        return {
            "page_size": len(data),
            "page": page,
            "data": data,
            "next_page": page + 1 if page < total_page else None,
            "prev_page": page - 1 if page > 1 else None,
            "total_pages": total_page,
        }


if __name__ == "__main__":
    server = Server()

    print(server.get_hyper(1, 2))
