#Lecture
#with open("sample.txt", "r") as file:
    #content=file.read() =>lire tout le fichier
    #content=file.readline() #lire une seule ligne
    #content=file.readlines() 
    #print(content)

#Ecriture
#with open("sample.txt", "w") as file:
    #file.write("Hello, world")
    #file.writelines(["Alice","Bob","Cherry"])

#fichier est auto fermé

try:
    with open("sample.txt","r") as file:
     content=file.read()   
except FileNotFoundError:
   print("File Not Found!")