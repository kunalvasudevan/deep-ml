import numpy as np
from math import sqrt
def l2_normalize(x: np.ndarray, axis: int = -1, eps: float = 1e-12) -> list:
    """
    L2-normalize x along the given axis.

    Args:
        x: input NumPy array
        axis: axis along which to normalize
        eps: small constant for numerical stability

    Returns:
        Normalized array as a nested Python list.
    """
    # # Your code here
    # dim=x.ndim
    # root=[]
    # res=[]
    # if axis==1:

    #     if dim >1:
    #         sums=0
    #         for i in range(len(x)):
    #             for j in range(len(x[i])):
    #                 y=x[i]
    #                 sums+=y[j]*y[j]
    #             root.append(sqrt(sums))
    #             sums=0
    #         for i in range(len(x)):
    #             for j in range(len(x[i])):
    #                 y=x[i]
    #                 if root[i] < eps:
    #                    root[i] = eps
                    
    #                 y[j]=(y[j]/root[i])
            

    #         return x
                

            
        
    #     elif dim ==1:

    #         sums=0
    #         for i in range(len(x)):
    #             sums+=x[i]*x[i]
    #         root=sqrt(sums)
    #         res=[]
    #         for k in range(len(x)):
    #             if root < eps:
    #                root = eps
                
    #             res.append(x[k]/root)
                
            
    #         return res

    # elif axis == 0:

    #    for j in range(len(x)):

    #     sums = 0
    #     for i in range(len(x)):
    #             sums += x[i][j] * x[i][j]

    #     root = sqrt(sums)
    #     root = max(root, eps)

    #         # Normalize column
    #     for i in range(len(x)):
    #         res[i][j] = x[i][j] / root

    #     return res
        
    norm = np.sqrt(np.sum(x**2, axis=axis, keepdims=True))

    return (x / np.maximum(norm, eps)).tolist()
    pass
