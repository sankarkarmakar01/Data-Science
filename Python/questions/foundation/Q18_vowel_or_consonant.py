# Q18. Check whether a character is a vowel or consonant.

v_list = ['a','e','i','o','u']

s = input("Enter any charecter(A-Z/a-z): ")
s1 = s.strip().lower()

if v_list.count(s1) == 1:
    print(f"{s} is Vowel")
else:
    print(f"{s} is Consonant")
