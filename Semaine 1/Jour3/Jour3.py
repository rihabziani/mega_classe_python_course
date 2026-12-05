#Importation de module entier
#import math
#importation de la fonction sqrt
from math import sqrt
#Function with parameters and return values
def add_numbers(a,b):
    return a+b

result=add_numbers(5,3)
print("Sum :",result)

#Local Scope
def greet():
    message="Hello World"
    print(message)
    
greet()
#la ligne si dessous ne peut pas s'exécuter car la portée de la variable ne le permet pas
#print(message)

#Global Scope
greeting="Hi"
def say_hello():
    print(greeting + " from inside function")

say_hello()
print(greeting+ " from outside the function")

#Utilisation de module entier
#print(math.sqrt(16))
#Utilisation de fonction spécifique importé
print(sqrt(16))

#Utilisation de l'alias
#import math as m
#print(m.sqrt(16))