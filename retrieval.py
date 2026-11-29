"""Local lexical ranking with reciprocal rank fusion."""
import re
import math
from collections import Counter

def tokens(text):
    return re.findall(r"\w+",text.lower())

def rank(query, documents, k=5):
    if k<1: raise ValueError("k must be positive")
    terms=set(tokens(query))
    counts=[Counter(tokens(d)) for d in documents]
    n=len(counts)
    df={t:sum(t in c for c in counts) for t in terms}
    scores=[]
    for i,c in enumerate(counts):
        score=sum((1+math.log(c[t]))*math.log(1+(n-df[t]+0.5)/(df[t]+0.5)) for t in terms if c[t])
        if score: scores.append((i,score))
    return sorted(scores,key=lambda x:(-x[1],x[0]))[:k]

def fuse(rankings,k=5,constant=60):
    if k<1 or constant<1: raise ValueError("Invalid ranking parameters")
    scores=Counter()
    for ranking in rankings:
        for position,item in enumerate(dict.fromkeys(ranking),1):
            scores[item]+=1/(constant+position)
    return scores.most_common(k)
