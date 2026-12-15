import math

def gaussian_kernel(size: int, sigma: float) -> list:
    """
    Returns a square two-dimensional list.
    """
    g=[]
    total_sum=0
    step=size//2
    for i in range(size):
        column=[]
        for j in range(size):
            x=i-step
            y=j-step
            column.append(math.exp(-(x**2+y**2)/(2*sigma**2)))
        total_sum+=sum(column)
        g.append(column)
    for i in range(size):
        for j in range(size):
            g[i][j]=g[i][j]/total_sum
    return g