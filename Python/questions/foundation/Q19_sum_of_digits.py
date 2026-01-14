# Q19. Write a program to calculate the sum of digits of a number. 

def sum_digits(num):
    if num < 9:
        return num
    else:
        add = 0
        while num > 0:
            rem = int(num % 10)
            add += rem
            num /= 10
        return add
            
        
num = int(input("Enter any positive number: "))
print(f"Sum of digits: {sum_digits(num)}")
