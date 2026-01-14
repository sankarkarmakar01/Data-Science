# Q24. Create a calculator app using if-else. 

result = 0.00

num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))
operator = input("Enter the operator(+,-,*,/,%): ")

if operator == '+':
    result = num1 + num2
elif operator == '-':
    result = num1 - num2
elif operator == '*':
    result = num1 * num2
elif operator == '/':
    if num2 == 0:
        print("Division by 0 is not possible.")
        result = None
    else:   
        result = num1 / num2
elif operator == '%':
    if num2 == 0:
        print("Division by 0 is not possible.")
        result = None
    else:   
        result = num1 % num2
else:
    print("Invalid inputs...")
    
    
print(f"Result: {result}")



