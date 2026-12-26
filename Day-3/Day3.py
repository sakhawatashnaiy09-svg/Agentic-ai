# Loops in python
#  for loops
# for i in range(1):
#     print("hello this is for loop today i am learning!")
# Range in python is used to generate a sequence of numbers. The range() function can take one, two, or three arguments.
# Range ki three forms hoti hai
# Range Stop
# for i in range(1):
#     print(i)
#     # range start stop
#     for i in range(2,6) :
#         print(i)
#     # range start stop step
#     for i in range (2 , 11 , 2):
#         print(i)
# while loops in python
# while loop tab tak execute hota hai jab tak condition true hou
from ast import Break


# count = 1
# while count  <= 5 :
#     print(count)
#     count += 1
# Break statement in python loop ko terminate karne ke liye use hota hai
# for i in range(1 , 11) :
#     if i==5 :
#         break
#     print(i)
# continue statement loop k current iteration ko skip karne ke liye use hota hai
# for i in range(1 , 6) :
#     if i==3 :
#         continue
#     print(i)
# Nested loop in python  agar ek loop ke andar dusra loop ajye tou wou nested kehtay ha
# for i in range(1 ,4) :
#     for j in range(1 , 4) :
#         print(i , j)
#  practical projects
# Multiplication table of 2
# number = input("Enter the number for multiplication table :")
# for i in range(1 , 11) :
#     print(f"{number} * {i} = {int(number) * i}")

# ATM PIN ATTEMPT
correct_pin = 1234
attempts = 3
while attempts > 0 :
    pin =  int(input("Enter your ATM PIN :"))
    if pin == correct_pin :
        print ("Access granted . Welcome to your account!")
        break
else :
    attempts -=1
    print("Incorrect PIN. Please try again.")
    if attempts == 0 :
        print ("your account temporarily locked due to multiple incorrect attempts. Please contact your bank for assistance.")
