from bisect import bisect_left,bisect_right
from math import gcd

def five_primitive():
    limit = 3125
    w = [0]
    while len(w)**6 <= limit**5 - 4:
        w.append(len(w)**6)
    pairs = {}
    for b in range(1,len(w)):
        for a in range(1,b+1):
            pairs.setdefault(w[a]+w[b], []).append((a,b))
    # For each z = a^6+b^6+c^6, retain only c for which the residue
    # of z-c^6 can be supplied by two sixth powers modulo 7, 8 and 9.
    options = [[c for c in range(1,len(w))
                if all((z-w[c]) % m <= 2 for m in (7,8,9))]
               for z in range(504)]
    hits = []
    count = 0
    for y in range(1,limit+1):
        n = y**5
        if any(n%m not in range(1,6) for m in (7,8,9)):
            continue
        count += 1
        for e in range(bisect_left(w,(n+4)//5),bisect_right(w,n-4)):
            r = n - w[e]
            for d in range(bisect_left(w,(r+3)//4),
                           min(e+1,bisect_right(w,r-3))):
                z = r - w[d]
                allowed = options[z % 504]
                lo = bisect_left(allowed,bisect_left(w,(z+2)//3))
                hi = bisect_right(allowed,min(d,bisect_right(w,z-2)-1))
                for c in allowed[lo:hi]:
                    for a,b in pairs.get(z-w[c], ()):
                        if b <= c and gcd(a,b,c,d,e) == 1:
                            hits.append((y,(a,b,c,d,e)))
    return count,hits

if __name__=='__main__':
    count,hits = five_primitive()
    print("Five terms, primitive, y <= 3125:",count,"candidates,",hits)
    if count != 373 or hits:
        raise RuntimeError("Unexpected primitive scan result.")
