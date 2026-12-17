import numpy as np

matrix =np.array([[1, 2, 3], [4, 5, 6],[7, 8, 9]])
vector= np.array([1, 0, -1])

result_add= matrix + vector
print("Add: \n", result_add)
# [[2 2 2]  [5 5 5]  [8 8 8]]

result_mul= matrix * vector
#[[ 1  0 -3] [ 4  0 -6] [ 7  0 -9]]
print("Multiplication: \n", result_mul)

result_mul= matrix * 2
#[[ 1  0 -3] [ 4  0 -6] [ 7  0 -9]]
print("Multiplication * 2: \n", result_mul)