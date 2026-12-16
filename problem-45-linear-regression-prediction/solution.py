import numpy as np


def solve(X, w, b):
    arr = []
    ans = np.multiply(X,w)
    for i in range(0,len(ans)):
        val = np.sum(ans[i])+b
        arr.append(val)
    
    arr = np.array(arr)
    return arr
