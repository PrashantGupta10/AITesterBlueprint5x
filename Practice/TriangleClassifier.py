side1, side2, side3 = map(int, input().split())

if (side1 and side2 and side3) > 0: 
    if side1 == side2 and side2 == side3:
        print("Equilateral")
    elif side1 == side2 or side2 == side3 or side1 == side3:
        print("Isosceles")
    elif side1 != side2 or side2 != side3 or side1 != side3:
        print("Scalene");
    
else: 
    print("Invalid input")