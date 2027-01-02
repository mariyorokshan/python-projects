class Jar:
    def __init__(self, capacity=12):
        if capacity < 0:
            raise ValueError ("Capacity cannot be negative")
        self.capacity = capacity

    def __str__(self):
        amount = ""
        n = self.size()
        for i in range(n):
            amount.append("🍪")

        return amount

    def deposit(self, n):
        


    def withdraw(self, n):
        ...

    @property
    def capacity(self):
        ...

    @property
    def size(self):
        ...
