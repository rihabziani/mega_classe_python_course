#Import de module pour la gestion des expressions régulières
import re

#Concaténation
first ="hello"
sencond="World"
result=first+" "+sencond
print(result)
#Decoupage
text="Python Programming"
print(text[0:6])
print(text[-11:]) 
#Pour écrire Programming

#Formattage

name="Alice"
age=25
print(f"My name is {name} and I am {age} years old")

#Split : decoupage de chaine après chaque délimiteur , si on ne spécifie rien il utilisera espace comme délimiteur
sentence ="Python is fun"
words=sentence.split()
print(words) # ['Python', 'is', 'fun']

sentence2 ="Python,is,fun"
words2=sentence2.split(",")
print(words2) # ['Python', 'is', 'fun']

#Join : qui join les éléments d'une liste dans une seule chaîne
new_sentence=" ".join(words) #On joint les éléments de la liste avec un délimiteur entre chaque élément et autre dans notre cas c'est espace

#replace qui remplace une sous chaîne par une autre 
text="I love Java"
updated_text=text.replace("Java","Python")
print(updated_text)
#strip qui supprime les espaces blancs ou les caractères spécifiés du début et de la fin d'une chaîne
messy="            hello, World     "
cleaned_text=messy.strip()
print(cleaned_text)
