# Q5. Write a program to find the largest of three numbers.

num1 = int(input("Enter the Number 1: "))
num2 = int(input("Enter the Number 2: "))
num3 = int(input("Enter the Number 3: "))

if num1 > num2 and num1 > num3:
    print(f"{num1}(Number 1) is largest.")
elif num2 > num1 and num2 > num3:
    print(f"{num2}(Number 2) is largest.")
else:
    print(f"{num3}(Number 3) is largest.")
