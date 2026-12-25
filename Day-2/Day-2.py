# 1. if statement
# 2. else statement
# 3. elif statement
# 4. Comparison operators
# 5. Logical operators
# 6. Nested conditions
# 7. Practical projects

# age = 20
# if age >= 18:
#     print("you are eligible for voting ")
# else :
#     print("you are not eligible for voting ")

# when checking only one condition
# temperature = 40
# if temperature > 30:
#     print("it is hot day")
#     number = 210
#     if number > 0:
#         print("number is positive")
#     else:
#         print("number is negative")
# jub multiple conditions check karna hou tou elif use hota ha
marks = 100
if marks >=90:
    print("A grade")
elif marks >=80:
    print("B grade")
elif marks >=70:
    print("C grade")
elif marks >=60:
    print("D grade")
elif marks >=50:
    print("E grade")
elif marks >=40:
    print("F grade")
elif marks >=30:
    print("failed")
day = "Monday"
if day == "sunday" or day == "saturday":
    print("it is holiday")
else : 
    print("it is working day")   
# Not conditions ka result true or false return karta ha
is_raining = False
if not is_raining:
    print("you can play outside")
# Nested condition ka kam ye ha k aik condition k andar dusri condition check karna ha 
balance = 5000 
Amount = 3000
if Amount > 0: 
    if balance >= Amount:
        print("widthdrawal successful")
    else:
        print("insufficient balance")
else:
    print("invalid amount")
#  Real World Mini Project:
# Abhi hum actual AI agent nahi bana rahe. Hum Python conditions ke through ek simple decision system bana rahe hain jo future mein agent permissions samajhne mein help karega.   

name = input("Enter your name: ")
age = int(input ("Enter your age: "))
verified = input("Are you verified? (yes/no): ").lower() == "yes"
if age >= 18 and verified:
    print(f"Welcome {name}, you have access to the system.")    
    print ("Access granted. You can now use the system.")
else : 
    print(f"Sorry {name}, you do not have access to the system.")
    print ("Access denied. You cannot use the system.")