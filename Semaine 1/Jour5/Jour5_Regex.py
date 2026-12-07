import re

text="Contact me at 123-456-7890"
#Trouver toutes les chiffres
digits=re.findall(r"\d+", text)
print(digits) #['123', '456', '7890'] 

#Remplacer les chiffres par X
updated_text=re.sub(r"\d", "X", text)
print(updated_text)