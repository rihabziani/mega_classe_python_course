import pandas as pd
import numpy as np


df= pd.DataFrame({
    "ID" : [1, 2, 3],
    "Name" : ["Alice", "Bob", "Charlie"],
    "Age" : [25, 30, 35],
})


#Création de groupe
grouped = df.groupby("column_name")

#Itération dans les groupes
for name, group in grouped:
    print(name)
    print(group)

#Agrégation
grouped.mean()
grouped.sum()


#Fonction d'agrégation
#1. par groupby
#La moyenne d'une colonnes numeric des lignes regroupées
df.groupby("category_column")["numeric_column"].mean()

df.groupby("category_column").agg({"numeric_column":["mean", "max","min"]})

#2. par pivot_table
pivot=df.pivot_table(
    values="numeric_column",
    index="category_column",
    aggfunc="mean"
)

#3. Agrégation customisée
def range_func(x):
    return x.max() - x.min()

df.groupby("category_column")["numeric_column"].agg(range_func)

df.groupby("category_column")["numeric_column"].mean()
df.groupby("category_column")["numeric_column"].max()
df.groupby("category_column")["numeric_column"].min()

df.groupby("category_column").agg({"numeric_column":["mean", "max","min"]})


