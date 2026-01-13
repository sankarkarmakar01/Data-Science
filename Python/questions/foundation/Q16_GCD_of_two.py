# Q16. Write a program to find the GCD of two numbers.

def gcd(a,b):
    result = min(a,b)
    
    while result > 0:
        if a % result == 0 and b % result == 0:
            break
        result -= 1
    
    return result

a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))

print(f"GCD of {a} and {b} is: {gcd(a,b)}")
