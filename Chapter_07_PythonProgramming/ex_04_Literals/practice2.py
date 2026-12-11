# A: 90-100, B: 80-89, C: 70-79, D: 60-69, F: below 60.

score=int(input("Enter your score: "))
if score>=90 and score<=100:
    print("Your grade is A")
elif score>=80 and score<90:    
    print("Your grade is B")
elif score>=70 and score<80:
    print("Your grade is C")
elif score>=60 and score<70:
    print("Your grade is D")
else:       
    print("Your grade is F")
