# Q1. Write a Python program to swap two variables.

num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))

print("Before swapping: ")
print(f"num1: {num1}, num2: {num2}")

# simple & fast
num1, num2 = num2, num1

print("After swapping: ")
print(f"num1: {num1}, num2: {num2}") 
