import numpy as np

def entropy_node(y: list[int]) -> float:
    """
    Returns the Shannon entropy as a Python float.
    """
    num_elements=len(y)
    classes=set(y)
    y=np.asarray(y)
    p=[]
    for item in classes:
        p.append(np.sum(item==y))
    p=np.asarray(p)/num_elements
    
    return -(p@(np.log2(p+1e-20).T))