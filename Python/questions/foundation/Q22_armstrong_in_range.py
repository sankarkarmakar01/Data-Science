# Q22. Create a program to print all Armstrong numbers between 1 to 1000. 

def count_digits(num):
    count = 0
    while num > 0:
        int(num % 10)
        count = count + 1
        num //= 10
    return count

def armstrong_number(num):
    count = count_digits(num)
    add = 0
    temp = num
    while num > 0:
        rem = int(num % 10)
        add = add + (rem**count)
        num //= 10
    
    if temp == add:
        return temp
        
print("All Armstrong numbers in between 1 to 1000: ")
for i in range(1,1001):
    ans = armstrong_number(i)
    if ans is not None:
        print(ans)


