numbers =[1,2,3]

fruits=["apple", "banana", "cherry"]

mixed=[1,"apple",True]

print(numbers[2])
print(fruits[0])
print(fruits[-1])
print(mixed[1])

fruits.append("orange")
fruits.insert(1, "grape")

print(fruits)
fruits.remove("banana")
print(fruits)

del fruits[0]

print(fruits)

fruits.pop()
print(fruits)


fruits2=["apple", "banana", "cherry","orange","grappe"]
sliced_fruits=fruits2[1:3]
print("Sliced fruits")
print(sliced_fruits)