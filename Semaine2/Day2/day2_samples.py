import numpy as np

#Array and scalar broadcasting
arr =np.array([1, 2, 3])
print(arr + 10)  #[11 12 13]

matrix = np.array([[1, 2, 3], [4, 5, 6]])
vector= np.array([1, 0, 1])
print(matrix+ vector) # [[2 2 4] [5 5 7]] on ajoute vector à chaque ligne de matrix

#Fonctions d'agrégations
arr= np.array([[1, 2, 3], [4, 5, 6]])

print("Sum :", np.sum(arr)) #21
print("Mean :", np.mean(arr)) #3,5
print("Max :", np.max(arr)) #6
print("Min :", np.min(arr)) #1
#écartype du tableau
print("Standard Deviation :", np.std(arr)) # 1.707825127659933
#Somme des lignes 
print("Sum along rows :", np.sum(arr, axis=1)) #[6 15]
#Somme des colonnes
print("Sum along columns :", np.sum(arr, axis=0)) #[5 7 9]

#Indexation booléen et filtrage 
arr= np.array([1, 2, 3, 4, 5, 6])
evens= arr[arr %2 ==0]
print("evens :", evens) #[2 4 6]

arr[arr > 3]= 0
print("Modified Array: ", arr) #[1 2 3 0 0 0]


#Setting random seeds => ça sert a éviter d'avoir des random numbers différents dans chaque exécution de code 
np.random.seed(42)

#génération de nombres aléatoires
#Create an array of the given shape and populate it
# with random samples from a uniform distribution over [0, 1).
random_array=np.random.rand(3,3)
print("Random Array: \n", random_array)
#[[0.50453025 0.52323284 0.57417233] [0.50855643 0.04179736 0.36305395] [0.30494509 0.53860893 0.51072999]]

random_integers= np.random.randint(0, 10, size=(2,3))
print("Random Integers: \n", random_integers) 
#[[3 5 9] [0 4 6]]




