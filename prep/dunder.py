"""
Dunder methods
Everything we have in python is a obj. There are some special methods 
which exists in each class to provide particular functionality
"""
class Car:
    def __init__(self, name, make, year) -> None:
        self.name = name
        self.make = make
        self.year = year
    
    def __str__(self):
        return f"{self.year}*{self.make}*{self.name}"
    
    def __repr__(self):
        return f"Repr{self.make}*{self.make}*{self.name}"

class Calculator:
    def __init__(self, val) -> None:
        self.val = val
    def __add__(self, other):
         return self.val + other.val
    
class Countdown:
    def __init__(self, val) -> None:
        self.val = val
    
    def __iter__(self):
        """Returns the iterator object"""
        return self
    def __next__(self):
        """Returns the next value"""
        if self.val > 0:
            self.val -= 1
            return self.val
        else: raise StopIteration 

for count in Countdown(5):
    print(count)