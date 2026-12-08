#!/usr/bin/env python3

class Book:
    """Represents a book that can be read and have its pages turned."""

    def __init__(self, title, page_count):
        self.title = title
        # Assign through the property so the value is validated on creation.
        self.page_count = page_count

    @property
    def page_count(self):
        """Return the book's number of pages."""
        return self._page_count

    @page_count.setter
    def page_count(self, value):
        """Only accept integers; warn the user otherwise."""
        if not isinstance(value, int) or isinstance(value, bool):
            print("page_count must be an integer")
        else:
            self._page_count = value

    def turn_page(self):
        """Simulate reading the book by flipping to the next page."""
        print("Flipping the page...wow, you read fast!")
