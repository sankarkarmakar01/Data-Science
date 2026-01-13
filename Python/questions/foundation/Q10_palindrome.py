# Q10. Check if a number is a palindrome.

num = int(input("Enter the number: "))

temp = num
ans = 0
while num > 0:
    rem = int(num % 10)
    ans = (ans * 10) + rem
    num = num // 10

if ans == temp:
    print(f"{temp} is a palindrome number")
else:
    print(f"{temp} is not a palindrome number")
