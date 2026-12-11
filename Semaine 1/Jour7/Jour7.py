#Import du module  OS pour intéragir avec le système d'exploitation
import os
#Import pour la fonction reduce
from functools import reduce
#[expression from item in iterable if condition]

#Creation a list of squares in the same line of code
squres=[x**2 for x in range(10)]
print(squres)

#Filter Even Numbers  in the same line of code
evens=[x for x in range(100) if x%2==0]
print(evens)

# lambda argument : expression
#Les fonctions lambda sont de petites fonctions anonymes, écrites avec le mot-clé lambda. 
# Elles conviennent surtout à des opérations courtes.
add = lambda x, y : x+y
print(add(3,5))

#Map applique une fonction à chaque élément d’un itérable.
numbers=[1,2,3,4]
squares=map(lambda x: x**2, numbers)

print(list(squares))

#Filter
evenList= filter(lambda x:x%2==0, numbers)
print(list(evenList))

#reduce
#Dans cette exemple il va faire la multiplication de tous les éléments de la liste
product=reduce(lambda x,y: x*y, numbers)
print(product)

