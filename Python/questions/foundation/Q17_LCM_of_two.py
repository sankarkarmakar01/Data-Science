# Q17. Write a program to find the LCM of two numbers.

def lcm(a, b):
    
    g = max(a, b) 
    s = min(a, b)  

    for i in range(g, a * b + 1, g):
        if i % s == 0:
            return i
    return a * b 


a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))

print(f"LCM of {a} and {b} is: {lcm(a,b)}")
