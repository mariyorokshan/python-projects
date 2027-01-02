class Jar:
    def __init__(self, capacity=12):
        if capacity < 0:
            raise ValueError ("Capacity cannot be negative")
        self._capacity = capacity
        self._size = 0

    def __str__(self):
        amount = ""
        n = self.size
        for i in range(n):
            amount += "🍪"

        return amount

    def deposit(self, n):
        size = self.size
        capacity = self.capacity
        n = n + size

        if n > capacity or n < 0:
            raise ValueError ("Capacity exceeded")
        else:
            self._size = n

    def withdraw(self, n):
        size = self.size
        size = size - n

        if size < 0 or n < 0:
            raise ValueError ("Not enough cookies")
        else:
            self._size = size

    @property
    def capacity(self):
        return self._capacity

    @property
    def size(self):
        return self._size
