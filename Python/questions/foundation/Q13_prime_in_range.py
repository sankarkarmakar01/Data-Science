# Q13. Write a program to print all prime numbers between 1 and 100.

def prime_in_range(n):
    if n == 1:
        return False
    
    for i in range(2,n):
        if n % i == 0:
            return False
    return True
    
    
N = 100
for i in range(1, N + 1):
    if prime_in_range(i):
        print(i, end=" ")
