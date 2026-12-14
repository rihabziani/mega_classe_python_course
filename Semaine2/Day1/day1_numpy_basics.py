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