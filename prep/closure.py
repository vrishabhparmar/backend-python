"""
Closure are like memory equipped functions. They allows functions to remember values from the 
enviroment in which it was created even if that enviroment no longer exists.

Use Cases:
Function Factories: function that generate other functions with pre-set behavior 
Data Hiding: Protecting variables from direct access
Event Handling: remebering states between user interaction 
Callbacks: Functions passed around while keeping context

"""

def counter():
    count = 0
    def increment():
        nonlocal count
        count += 1
        return count
    return increment


count = counter()

print(count())
print(count())
print(count())




def greet():
    message = "Hello from python"
    def inner():
        print(message)
    return inner

start = greet()

start()