# Q12. Create a number guessing game.

import random

def number_guess(num):
    if num < 0 or num > 20:
        print("Invalid Input! Please input only in between 0 to 20...")
        return
    else:
        com_num = random.randint(0,21)
        if user_num == com_num:
            print("You Win. Both you and computer guess the same number.")
        else:
            print("Computer Win. Because both you and computer not guess the same number")
    

user_num = int(input("Enter any integer in between 0 to 20: "))
number_guess(user_num)

