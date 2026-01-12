name = input("Enter Your Name")
rolnumber = input("Enter Your Rolnumber")
English = int(input("Enter Your English"))
Math = int(input("Enter Your Math"))
Physics = int(input("Enter Your Physics"))
Chenistry = int(input("Enter Your Chemistry"))
Urdu = int(input("Enter Your Urdu"))
Islamiat = int(input("Enter Your Islamiat"))
totalMarks = 600
obtainMarks = English+Math+Physics+Chenistry+Urdu

percentage=(obtainMarks/totalMarks)*100

if percentage >= 80:
    print("You got A+ Grade")
    
elif percentage >=70:
    print("You got A Grade")
    
elif percentage >= 60:
    print("You got B Grade")
    
elif percentage >= 50:
    print("You got C Grade")
    
elif percentage >=40:
    print("You got D Grade")
    
elif percentage >=30:
    print("You are fail")
    
else:
    print(f"(name)You are fail")
    
    
    