import sys
import re
#reverse string

# line = sys.stdin.readline().rstrip('\n').rstrip('\r')
# strRev = line[::-1]
# print(strRev)

# #remove duplicate characters
# result = ""

# for ch in line:
#     if ch not in result:
#         result += ch

# print("After removing duplicates:", result)

#Java Anagrams
# s1=input("Enter first word")
# s2=input("Enter second word")

# sorted1 = "".join(sorted(s1))
# sorted2 = "".join(sorted(s2))
# if sorted1==sorted2:
#     print("YES")
# else :
#     print("NO")


#verify email regex pattern
# email=input("Enter email address")
# regex_pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,3}$"

# if re.fullmatch(regex_pattern, email):
#     print("Valid")
# else:
#     print("Invalid")


data=input("Enter sentence")
str = data.replace(" ","")
print(str)


