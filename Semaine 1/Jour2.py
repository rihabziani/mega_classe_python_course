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