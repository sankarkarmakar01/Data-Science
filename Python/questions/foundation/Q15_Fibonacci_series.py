# Q15. Create a program to print the Fibonacci series up to N terms.

a = 0
b = 1

n = int(input("Enter the N'th number: "))

print(a)
print(b)

for i in range(0, n - 2):
    c = a + b
    print(c)
    a = b
    b = c
