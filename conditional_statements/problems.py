num = int(input("Enter a number: "))
if(num %2==0):
    print("The number is even.")
else:
    print("The number is odd.")
    
    
    
    
    
    
num1 = int(input("Enter first number: "))
num2 = int(input("Enter a second number: "))
num3 = int(input("Enter a third number: "))
if(num1 > num2 and num1 > num3):
    print("The first number is the largest.", num1)
elif(num2 > num1 and num2 > num3):
    print("The second number is the largest.", num2)
elif(num3 > num1 and num3 > num2):
    print("The third number is the largest.", num3)
else:
    print("There is no largest number, all numbers are equal or two numbers are equal.")
print("End of program")







                                                                             # Check if a number is a multiple of 7 or not
num = int(input("Enter a number to check if it is a multiple of 7: "))
if num % 7 == 0:                                                             # Checking the remainder, when num is divided by 7 is zero
    print(num, "is a multiple of 7.")
else:
    print(num, "is not a multiple of 7.")


