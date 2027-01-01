"""Check every positive tuple for case 9185 through 8**14+1.
Column order is (x, a, b, c, p, q), with exponents (2,4,20,21,10,14).
"""
from itertools import combinations
from math import gcd, isqrt

LIMIT = 8**14+1

def powers(e):
    root=1
    while root**e < LIMIT:
        yield root, root**e
        root+=1

def all_solutions():
    values={k:list(powers(k)) for k in (4,20,21,10,14)}
    rows=[]
    count=0
    for p,pp in values[10]:
        for q,qq in values[14]:
            total=pp+qq
            if total>LIMIT:
                break
            for b,bb in values[20]:
                if bb>=total:
                    break
                for c,cc in values[21]:
                    if bb+cc>=total:
                        break
                    for a,aa in values[4]:
                        left=total-aa-bb-cc
                        if left<=0:
                            break
                        count+=1
                        x=isqrt(left)
                        if x*x==left:
                            rows.append((total,x,a,b,c,p,q))
    return count,sorted(rows)

def admissible(row):
    n,x,a,b,c,p,q=row
    vals=(x*x,a**4,b**20,c**21)
    if not (sum(vals)==p**10+q**14==n):
        raise ValueError("Incorrect equation")
    if gcd(x,a,b,c,p,q)!=1:
        return False
    return not any(sum(h) in (p**10,q**14)
                   for m in range(1,4) for h in combinations(vals,m))

if __name__=="__main__":
    count,raw=all_solutions()
    good=[v for v in raw if admissible(v)]
    print("Positive remainders",count,"solutions",len(raw),"primitive and indecomposable",len(good))
    expected=[(4398046511105, 2097151, 32, 2, 2, 1, 8)]
    if count!=682597 or raw!=expected or good!=expected:
        raise ValueError("Unexpected count, tuple or classification")
    print("Accepted",good)
