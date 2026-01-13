print("Welcome to banking project...")

while True:
    try:
        register = int(input("1. SignUp\n2. SignIn"))
        
        if register == 1 or register == 2:
            pass
        else:
            print("Please enter a valid input from options.")
        
    except ValueError:
        print("Invalid Input! Try again with numbers.")