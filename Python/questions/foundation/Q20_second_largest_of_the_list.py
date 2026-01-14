# Q20. Create a program to find the second largest number in a list. 

my_list = []

n = int(input("Enter the size of the list: "))

for i in range(0, n):
    elem = int(input(f"Enter element {i}: "))    
    my_list.append(elem)

print(f"List is: {my_list}")

my_list.sort()

print(f"Second largest number is: {my_list[-2]}")
