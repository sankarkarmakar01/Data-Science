# Q4. Create a program that prints the multiplication table of a given number.

num = int(input("Enter the number: "))

for i in range(1,11):
    mul = num * i
    print(f"{num} x {i} = {mul}")
    
