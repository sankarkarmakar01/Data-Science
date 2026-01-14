# Q21. Write a program to count the number of digits in an integer. 

def count_digits(num):
    if num <= 0:
        print("Please enter a integer more than 0.")
    else:
        count = 0
        while num > 0:
            int(num % 10)
            count = count + 1
            num //= 10
        print(f"Sum of digits: {count}")
            

num = int(input("Enter any integer: "))
count_digits(num)
