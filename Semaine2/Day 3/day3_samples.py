import pandas as pd

#Les séries dans pandas
s=pd.Series([10, 20, 30], index=["a", "b", "c"])
print(s)
#a    10
#b    20
#c    30


#Dataframe dans pandas
data={"Name": ["Alice", "Bob"], "Age":[25, 30] }
df=pd.DataFrame(data)
print(df)
#    Name  Age
#0  Alice   25
#1    Bob   30


#Chargement de données à partir d'un csv , excel
#df = pd.read_csv("data.csv")
#df=pd.read_excel("data.xls")
#df=pd.read_excel("data.xlsx")

#Sauvegarder les données
#df = pd.read_csv("data.csv")
#Sauvegarder les données dans un fichier csv
#df.to_csv("data.csv", index=False) #index = false pour ne pas afficher les index
#Sauvegarder les données dans un fichier excel
#df.to_excel("data.xlsx")

#Visualisation des données 
#Afficher les cinq premières lignes d'un dataframe
print(df.head())
#Afficher les 3 dernières lignes d'un dataframe
print(df.tail(3))

#Afficher les informations sur le head
print(df.info())

#Afficher des statistiques détaillées
print(df.describe())

#La séléction et l'indexation
print(df[["Name" , "Age"]]) #Afficher les colonnes name et age du tableau

#Filtrage
print("Faire un filtre")
print(df[df["Age"] > 25])

#Selection par position
print("Selection première ligne ")
print(df.iloc[0])
#Name    Alice
#Age        25

#Afficher première colonne
print(df.iloc[:,0])
#0    Alice
#1      Bob

#Selection par le label (étiqutte)
print("--------------------E1")
print(df.loc[0])
#Name    Alice
#Age        25
print("-------------------E2")
print(df.loc[:, "Name"])
#0    Alice
#1      Bob
