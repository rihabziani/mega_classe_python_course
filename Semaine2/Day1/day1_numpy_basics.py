import numpy as np

#Creating arrays : from a list
arr=np.array([1,2,3,4])
print(arr)

#Creating arrays : using built in functions
zeroes =np.zeros((3,3))
print(zeroes)

ones=np.ones((2,4))
print(ones)

# le résultat du code ci-dessous [1 3 5 7 9]
range_array=np.arange(1, 10, 2)
print(range_array)

#il nous donne une liste de cinq éléments espacée également commençant par 0 et se terminant par 1
#Résultat du code ci dessous  [0.   0.25  0.5  0.75 1.  ]
linspace_array=np.linspace(0, 1, 5 )
print(linspace_array)

#Manipulating Array
#Change dimensions
#resutat [[1 2 3]  [4 5 6]]
arr=np.array([1,2,3,4,5,6])
reshaped=arr.reshape((2,3))
print(reshaped)


#Resultat [[1] [2] [3]]
arr=np.array([1,2,3])
expanded= arr[:, np.newaxis]
print(expanded)

#Operations on arrays
a=np.array([1,2,3])
b=np.array([4,5,6])
#addition [5 7 9]
print(a+b)

# multplication [ 4 10 18]
print(a*b)

#division [0.25 0.4  0.5 ]
print(a/b)

#Racine carré [2. 4. 5.]
arr=np.array([4,16,25])
print(np.sqrt(arr))
#somme des éléments du tableau : 45
print(np.sum(arr))
#Moyenne : 15
print(np.mean(arr))
#Maximum
print(np.max(arr))

#indexation => le résultat est 30     60
arr=np.array([10,20,30,40,50,60])
print(arr[2])
print(arr[-1])

#Decoupage  [20 30 40]    [10 20 30]
print(arr[1:4])
print(arr[:3])

#Remodelage
reshaped= np.reshape(arr, (2, 3))
print("Remodelage")
print(reshaped)