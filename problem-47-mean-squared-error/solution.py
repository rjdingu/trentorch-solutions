import numpy as np

def solve(y_true, y_pred):
    n = len(y_true)
    mse = 0
    sum = 0
    for i in range(0,n):
        mse = (y_pred[i] - y_true[i])**2
        sum += mse
    sum = sum/n
    return sum
        
    pass
