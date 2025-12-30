import numpy as np
# --------------------------------------------------------------------
# Initialize 

# Create a array defined
a = np.array([12,22,33])
# print(a)
# print(a[0])

# Create a array with the shape defined and all your value in array is "zero"
b = np.zeros((2,3))
# print(a)

# Like the "zeros()" but your value changes to "one"
c = np.ones((3,3))
# print(a)

# Same the "ones()" and "zeros()" but your valuel will inital with the random numbers
d = np.random.rand(4,5)
# print(a)


# --------------------------------------------------------------------
# Indexing & slicing
a = np.array([1,2,3,4,5,6,7])
# print(a[0:2])

x = np.array([[1,2],[3,4]])
# print(x[0:,1:])


# --------------------------------------------------------------------
# Vectorized operations
a = np.array([1,2,3])
b = np.array([4,5,6])

# print(a/b)

# --------------------------------------------------------------------
# Broadcasting
x = np.array([[1,2,3],
              [4,5,6]])
# print(x+1)


# --------------------------------------------------------------------
# Dot / Matrix multiplication
x = np.array([[1,2,3],
              [4,5,6]])
y = np.array([[1,2],
              [3,4],
              [4,5]])
# print(y@x) 

# --------------------------------------------------------------------
# Math Functions usually
x = np.array([[1,2],
              [19,4],
              [4,5]])

mean = np.mean(x)
std  = np.std(x)
sum  = np.sum(x,axis=1) 
max  = np.max(x,axis=1)
# print(max)



# --------------------------------------------------------------------
# Preparing for pytorch
np.random.seed(3)
y= np.random.randn(3,3)
# print(x)
print(y)

# --------------------------------------------------------------------
# Numpy -> pytorch
import torch

a = np.array([1,2,3])
b = torch.from_numpy(a)
# print(b)