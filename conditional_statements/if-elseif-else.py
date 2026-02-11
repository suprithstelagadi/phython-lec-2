light = input("enter the traffic signal: ")
if (light == "red"):
    print("Stop")
elif (light == "yellow"):   #elif is eqaul to else if
    print("Get Ready")
elif light == "green":
    print("Go")
else:
    print("Invalid signal")
    
    
num=5
if(num>2):
    print("num is greater than 2")
if(num>3):
    print("num is greater than 3")

num1=1
if(num1>3):
    print("num 1 is greater than 3")
elif(num1<2):
    print("num 1 is less than 2")
else:
    print("num 1 is less than 2 hello got it")
print("End of program")


marks=int(input("Enter your marks: "))
if(marks>=90):
    print("Grade A")
elif( marks < 90 and    marks>=80): 
    print("Grade B")
elif(marks < 80 and marks >= 70):
    print("Grade C")
elif(marks < 70 ):
    print("Grade D")
    
    
    
    #nesting if statements
age = int(input("Enter your age: "))
if age >= 18:
    if age >= 80:
        print("You can't drive.")
    else:
        print("You can drive.")
else:
    print("You are not eligible to drive.")