def recall_at_k(expected,retrieved,k):
    expected=set(expected)
    if not expected: raise ValueError("Expected sources required")
    return len(expected.intersection(retrieved[:k]))/len(expected)
