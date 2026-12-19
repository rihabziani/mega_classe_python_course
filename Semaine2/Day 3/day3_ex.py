# https://raw.githubusercontent.com/mwaskom/seaborn-data/master/iris.csv
import pandas as pd

#Load Dataset 
df = pd.read_csv("https://raw.githubusercontent.com/mwaskom/seaborn-data/master/iris.csv")

#Explore structure
#print("First 5 rows: \n", df.head())
#print("Last 5 rows: \n", df.tail())
#print(df.info())

#Nbr de champs non vides + moyenne + MIN + MAX + ECARTYPE pour chaque colonnes
print(df.describe())

#Ex2 : selection de colonnes et appliquer des filtres 
selected_columns=df[["species","sepal_length"]]
print("\n\n--------------------Selected Columns:------------------------- \n", selected_columns)

#Filtre
filtered_rows=df[(df["sepal_length"] > 5.0) & (df["species"]=="setosa")]
print("\nFiltred rows : ", filtered_rows)