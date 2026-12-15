
def greet(func):
    print("Hello from python")
    def wrapper():
        func()
    return wrapper

@greet
def start():
    print("Lets start")

start()


