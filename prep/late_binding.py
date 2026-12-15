functions = [lambda i=i:i for i in range(3)]

for func in functions:
    print(func())

"""
o/p:

2
2
2

Lets understand:

Step1
lambda i -> This creates a function that returns i. It does not immediatly evaluate i

Step2
function = [lambda: i for i in range(3)]

Python creates three lambda functions. 

However, all three refer to the same loop variable i in the comprehension's enclosing scope

Step3
Lambda evaluates i when function is called, not when the lambda is created. 

This is called late binding

By the time we call these functions, the loop has finished and i is 2

Therefore

functions[0]()  # 2
functions[1]()  # 2
functions[2]()  # 2

How to fix late binding 

functions = [lambda i=i: i for i in range(3)]

here lambda i=i: i

There are two i variables here:
- The right hand i is evaluated when lambda is created 
- The left hand i is the lambda parameter, which receives the default value

"""

functions2 = []

for i in range(3):
    def inner(val):
        def func():
            return val
        return func
    
    functions2.append(inner(i))

for func in functions2:
    print(func())
