# Q23. Write a Python program to print a pattern of stars in a triangle.

#     *
#    ***
#   *****
#  *******
# *********

rows = int(input("Enter number of rows: "))

for i in range(1, rows + 1):
    print(" " * (rows - i) + "*" * (2 * i - 1))

