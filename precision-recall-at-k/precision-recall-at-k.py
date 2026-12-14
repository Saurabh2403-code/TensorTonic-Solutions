def precision_recall_at_k(recommended: list, relevant: list, k: int) -> list[float]:
    """
    Returns [precision, recall] as a list of two floats.
    """
    # Write code here
    top_k=recommended[:k]
    count=0
    for i in top_k:
        for j in relevant:
            if i==j:
                count+=1

    return [count/k,count/len(relevant)]
        
        
    