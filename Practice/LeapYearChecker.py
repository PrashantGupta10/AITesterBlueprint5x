year = int(input("Enter year in yyyy"))

print(year)
if year % 400 == 0:
    print("YES")
elif year % 4 == 0 and year % 100 != 0:
    print("YES")
else:
    print("NO")