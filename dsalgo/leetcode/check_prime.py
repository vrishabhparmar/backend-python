import math
import unittest

class CheckPrime:
    def check_prime(self, n) -> bool:
        if n <= 1:
            return False
        # Loop through number from 2 to root n
        for i in range(2, math.ceil(math.sqrt(n)) + 1):
            if n != i and (n % i == 0):
                return False
            
        return True

class TestCheckPrime(unittest.TestCase):
    def test_checkprime(self):
        solution = CheckPrime()
        self.assertEqual(solution.check_prime(2), False)

"""
In Python, if __name__ == "__main__": acts as a module execution guard. 
It ensures that the code inside the block only runs when the script is executed directly from the terminal or IDE, 
and not when it is imported into another file.
"""
if __name__ == "__main__":
    unittest.main()