#Example 1 : checking a condition
num=-30 
if num>0:
    print("Positive number")
elif num==0:
    print("Zero")
else:
    print("Negative")

#Example 2 : Nested condition
age=25

if age>18 :
    if age<30 :
        print("Young Adult")
    else:
        print("Adult")

#Syntaxe for for-loop
#  for item in sequence
#     code block
print("For LOOP in a list")
fruits =["apple","banana","cherry"]
for fruit in fruits :
    print(fruit)

#Loop with rang
print("For LOOP with range")
for i in range(5) : #From 0 to 4
    print(i)

#While Loop
#Count down from 5 
print("While LOOP")
count = 5
while count>0:
    print(count)
    count-=1
print("outside while LOOP")

#Break
print("Break example")
for i in range(10) :
    if i==5:
        break
    print(i)

#Continue
print("Continue example")
for i in range(10) :
    if i==5:
        continue
    print(i)

print("Continue example 2")
for i in range(10) :
    if i%2==0:
        continue
    print(i)
#####################################################################################
#Excercise
#Verify if it is a prime number
num=int(input ("Enter number: "))
if num>1 :
    for i in range(2, int(num**0.5) +1):
        if num % i==0 :
           print(f"{num} is not a prime number")
           break 
    else:
        print(f"{num} is a prime number")
else:
    print(f"{num} is not a prime number")

#Create a Menu-Driven Calculator
def add(a, b):
    return a+b
def substract(a,b):
    return a-b
def multiply(a,b):
    return a*b
def divide(a,b):
    if b!=0:
        return a/b
    else:
        return "Division by zero is not allowed"

while True:
    print("\n Menu :")
    print("1. Addition")
    print("2. Substraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")

    choice=input("Enter your choice :")
    if choice=="5":
        print("Exiting Program.")
        break

    num1=float(input("Enter first number: "))
    num2=float(input("Enter second number: "))

    if choice=="1":
        print("Result:", add(num1,num2))

    elif choice=="2":
            print("Result:", substract(num1,num2))

    elif choice=="3":
                print("Result:", multiply(num1,num2))
    
    elif choice=="4":
                    print("Result:", divide(num1,num2))

    else:
         print("Invalid choice. Please Try again.")
