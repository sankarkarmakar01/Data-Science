# Q11. Write a program to find the sum of first N natural numbers.

n = int(input("Enter the last number: "))

# Fast & Simple
# ans = (n*(n+1))/2

ans = 0
for i in range(1, n + 1):
    ans = ans + i

print(f"Sum of N is: {ans}")
