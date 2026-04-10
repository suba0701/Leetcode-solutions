class Solution:
    def countPrimes(self, n):
        if n < 2:
            return 0
        
        # 1. Create a boolean array "isPrime" for numbers 0 to n-1
        isPrime = [True] * n
        isPrime[0] = isPrime[1] = False
        
        # 2. Iterate up to the square root of n
        for i in range(2, int(n**0.5) + 1):
            if isPrime[i]:
                # 3. Mark all multiples of i as not prime starting from i*i
                # The step is i, marking i*i, i*i + i, i*i + 2i...
                for j in range(i * i, n, i):
                    isPrime[j] = False
        
        # 4. The number of True values is the count of primes
        return sum(isPrime)
