
##### What is the GIL, and how does it affect multithreaded Python programs?

`Cover CPU-bound vs I/O-bound work, why threads still help for I/O, and the workarounds (multiprocessing, C extensions, NumPy releasing the GIL).`

1. The Python Global Interpreter is a lock that allows one thread to hold control of the Python Interpretor. 
2. Programs whose threads are entirely cpu bound, e.g programs that process an image in parts using thread, would not only become single threaded due to the lock but also see an 
increase in the execution time. The GIL does not have much impact on the performance of the I/O-bound multi-threaded programs as the lock is shared between the threads while they are waiting for the I/O
3. The most popular way is to use multi-processing approach where you use multiple process instead of threads. Each process gets its own interpreter and memory space so GIL won't be any problem.
    

Notes:
1. A Python Interpretor is the program that reads and executes Python code. It translates the python code (instruction) into machine-redable form line by line. 

2. Python uses reference counting for memmory. It means that objects created in the Python have a reference count variable that keeps track of the number of references pointing to the object.


