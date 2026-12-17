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
df = pd.read_csv("data.csv")
#Sauvegarder les données dans un fichier csv
df.to_csv("data.csv", index=False) #index = false pour ne pas afficher les index
#Sauvegarder les données dans un fichier excel
df.to_excel("data.xlsx")

