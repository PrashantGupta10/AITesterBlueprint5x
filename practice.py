# side1=input("Enter the firstside: ")
# side2=input("Enter the secondside: ")
# side3=input("Enter the thirdside: ")
# side1, side2, side3 = map(int, input("Enter the three sides separated by spaces: ").split())

# if side1==side2 and side2==side3:
#     print("The triangle is Equilateral")
# elif side1==side2 or side2==side3 or side1==side3:
#     print("The triangle is Isosceles")
# else:
#     print("The triangle is Scalene")


#swap two numbers without 3rd variable
num1=int(input("Enter the first number: "))
num2=int(input("Enter the second number: "))
print("Before swapping: num1 =", num1, "num2 =", num2)
num1=num1 + num2
num2=num1 - num2
num1=num1 - num2
print("After swapping: num1 =", num1, "num2 =", num2)


#find factorial of a number 
num=int(input("Enter a number: "))
result=1

def find_factorial(num):
    global result
    if num>0:
        result=result*num
        find_factorial(num-1)
    else:
        print("cannot find factorial of negative number")

find_factorial(num)
print("The factorial of", num, "is", result)


