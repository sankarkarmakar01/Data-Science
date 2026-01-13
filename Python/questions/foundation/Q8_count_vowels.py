# Q8. Create a program to count the number of vowels in a string.

s = input("Enter the word or line: ")
s = s.strip().lower()

v_list = ['a','e','i','o','u']
count = 0

for i in s:
    if i in v_list:
        count = count + 1

print(f"Total vowels: {count}")
