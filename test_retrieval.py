from evaluate import recall_at_k
def test_recall():
    assert recall_at_k(["a","b"],["a","c","b"],2)==.5
