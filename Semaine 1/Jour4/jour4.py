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

#Tuples
colors=("red","green","blue")
#on est obligé de mettre , à la fin de tuple contenat un seul élément
single_item=("glass",)

print(colors[0])
print(colors[-1])

#Dictionnary

student={"name" : "Alice", "age":25 , "grade":"A"}
print(student)
#Accès au valeur via la clé
print(student["name"])
#Ajout d'une nouvelle valeur
student["subject"]="math"
#Modification d'une valeur
student["age"]=32
#Suppression d'un élément du dictionnaire
del student["grade"]
print(student)
#Autre façon pour supprimer un élément du dictionnaire
student.pop("subject")
print(student)

#Pour faire l'itération au sein d'un dictionnaire
for key, value in student.items():
    print(key, value)
    
#Set
numbers={1,2,3,4}
#Création de set vide
empty_set=set()
#Ajout d'éléments dans le set
print(numbers)
numbers.add(5)
print(numbers)
#Si on ajoute 4 rien ne se passe car il existe déjà un 4 dans le set et on ne peut pas avoir de doublons dans un set
numbers.add(4)
print(numbers)
#pour supprimer un élément de la liste
numbers.remove(2)
print(numbers)
#Operations on sets
#Union de set 1 2 3 4 5 
set1={1,2,3}
set2={3,4,5}
print(set1|set2)
#Intersection  =3
print(set1&set2)
#Difference c'est 1 2
print(set1-set2)
