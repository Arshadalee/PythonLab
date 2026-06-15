import numpy as np

#NumPy (Numerical Python) is the foundation of data science, 
# machine learning, and scientific computing in Python. 
# It provides fast, efficient array operations compared to Python lists.

numbers= np.array([1, 2, 3, 4, 5])

print(numbers)
result =numbers*3/2+7
print(result)

towArrays=np.ones((2,3))
print(towArrays.size)

#Indexing and Slicing-------------------------------
arr=np.array([10,20,30,40,50])
print(arr[0])  #it will show the first element of the array
print(arr[1:4])  #it will show the elements from index 1 to index 3 (4 is exclusive)