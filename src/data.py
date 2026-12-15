# def linear(x):
#     return 2*x + 3

# print(linear(5))
import numpy as np 

def generate_linear_data(n=100):
    X=np.random.rand(n,2)
    y=((X[:,0]>0)^(X[:,1]>0)).astype(int)
    return X,y