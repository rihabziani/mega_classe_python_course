import pandas as pd
import numpy as np 
#Create a sample Dataset

data={
    "Name" : ["Alice", "Bob", np.nan , "David"],
    "Age" : [25, np.nan, 30, 35],
    "Score" : [85, 90, np.nan , 88],
}

#Convertir le dictionnaire en une Dataframe
df=pd.DataFrame(data)

df1=pd.DataFrame(data)
df2=pd.DataFrame(data)

#Combinaison et fusion des dataframes
#Concaténation de ligne 
combined =pd.concat([df1, df2], axis=0)
#Concaténation de colonnes
combined =pd.concat([df1, df2], axis=0)

#Fusion
merged= pd.merge(df1, df2, on="common_column")
#fusion à gauche
merged=pd.merge(df1, df2, how="left",  on="common_column" )

#fusion interne
merged=pd.merge(df1, df2, how="inner",  on="common_column" )

#Jointure 
joined = df1.join(df2 , how="inner")

#Transformation de données
#1 . Renomage de colonnes 
df= df.rename(columns={"old_name" : "new_name"})

#2 . changer le type des données
df["column_name"] = df["column_name"].astype("float")
df["column_name"] =pd.to_datetime(df["column_name"])

#3 . Création et modification de colonnes 
df["new_column"]=df["existing_column"] *2


#Gestion des données manquantes 
#Supprime les lignes avec les valeurs manquantes
df=df.dropna()
#Supprimer les colonnes avec les valeurs manquantes
df=df.dropna(axis=1)

#Remplir les données manquantes d'une colonne par 0
df["column_name"]=df["column_name"].fillna(0)

#Remplissage vers l'avant et remplissage vers l'arrière
df.fillina(method="ffill")
df.fillina(method="bffill")

#Interpolation
df["column_name"]=df["column_name"].interpolate()
