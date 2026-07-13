# Closest Prime Number in range (Brute Force)
from typing import List
def is_prime( num:int):
    if num <= 1:
        return False
        
    for i in range(2, int(num**0.5) + 1): # Range from 2 to Square root of n
        if num % i == 0: 
            return False # Not a prime
    
    return True
    

def closestPrimes(left: int, right: int) -> List[int]:
    num1 = -1
    num2 = -1
    min_diff  = float("inf")
    
    prime_numbers = []
    for i in range(left, right + 1):
        if is_prime(i):
            prime_numbers.append(i)

    if not prime_numbers:
        return [num1, num2]

    for j in range(len(prime_numbers) - 1):
        diff  = prime_numbers[j+1] - prime_numbers[j]
        if diff  < min_diff:
            min_diff = diff
            num1 = prime_numbers[j]
            num2 = prime_numbers[j+1]
        

    return [num1, num2]


# Optimized Approach using seive of Eratosthenes
def closestPrimes(left: int, right: int) -> List[int]:
    # Create a boolean array to mark prime numbers
    is_prime = [True] * (right + 1)
    is_prime[0] = is_prime[1] = False  # 0 and 1 are not prime numbers

    # Sieve of Eratosthenes algorithm to find all prime numbers in the range
    for i in range(2, int(right**0.5) + 1):
        if is_prime[i]:
            for j in range(i * i, right + 1, i):
                is_prime[j] = False

    num1 = -1
    num2 = -1
    min_diff = float("inf")

    # Find the closest prime numbers in the range
    for i in range(left, right + 1):
        if is_prime[i]:
            if num1 == -1:
                num1 = i
            else:
                diff = i - num1
                if diff < min_diff:
                    min_diff = diff
                    num2 = i
                num1 = i

    return [num1, num2]
 
