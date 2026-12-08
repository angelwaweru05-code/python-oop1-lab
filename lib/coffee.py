#!/usr/bin/env python3

class Coffee:
    """Represents a coffee sold by the bookstore."""

    # Allowed cup sizes.
    SIZES = ("Small", "Medium", "Large")

    def __init__(self, size, price):
        # Assign through the property so the size is validated on creation.
        self.size = size
        self.price = price

    @property
    def size(self):
        """Return the coffee's size."""
        return self._size

    @size.setter
    def size(self, value):
        """Only accept Small, Medium, or Large; warn the user otherwise."""
        if value not in self.SIZES:
            print("size must be Small, Medium, or Large")
        else:
            self._size = value

    def tip(self):
        """Thank the customer with a message and add a dollar to the price."""
        print("This coffee is great, here’s a tip!")
        self.price += 1
