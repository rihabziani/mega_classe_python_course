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

print("Original Dataset : \n", df)

#Gestion des valeurs manquantes 
#Remplissage des ages manquats avec des moyennes
df["Age"] = df["Age"].fillna(df["Age"].mean())
#Remplissage des valeurs manquantes par l'interpolation
df["Score"] = df["Score"].interpolate()


#Renommage des colonnes
df=df.rename(columns={"Name" : "Student_Name" , "Score": "Exam_Score"})

print("Dataset : \n", df)

#Supprimer la ligne avec le nom manquant 
df=df.dropna()
print("Dataset : \n", df)
