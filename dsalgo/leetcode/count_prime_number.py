import unittest

class Solution:
    def countPrimes(self, n: int) -> int:

        # Numbler less than two have no prime 
        if n <= 2:
            return 0
        
        # is_prime[i] is False if i is prime, True if composite
        is_prime = [False] * n

        for i in range(2,n):
            if not is_prime[i]:
                for j in range(2,(n - 1) // i + 1):
                    is_prime[i*j] = True

        count = 0
        for i in range(2, len(is_prime)):
            if not is_prime[i]:
                count += 1
        
        return count
    
    def countPrime2(self, n: int) -> int:
        if n <= 2: 
            return 0
        
        is_prime = bytearray([1])*n
        is_prime[0] = is_prime[1] = 0

        for i in range(2,int(n ** 0.5) + 1):
            if is_prime[i]:
                is_prime[i*i::i] = bytearray(len(is_prime[i*i::i]))

        return sum(is_prime)

solution = Solution()
solution.countPrimes(10)



