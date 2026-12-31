"""Finite checks accompanying the proofs for eighteen terms. Python 3.9+."""
from itertools import product
from math import comb, gcd, isqrt
if not __debug__:
    raise RuntimeError('Run without -O')

def mul(x,y):
    a,b=x
    c,d=y
    return a*c-b*d, a*d+b*c

def example(a,b):
    p=a*a+b*b
    assert p%252==53 and all(p%d for d in range(2,isqrt(p)+1))
    u=(-9,13)
    for _ in range(5):
        u=mul(u,(a,b))
    X,Y=u
    assert gcd(X,Y)==1 and X*X+Y*Y==250*p**5
    v=[2*abs(q) for q in (X,Y,X+Y,X-Y)]
    row=[v[0]]*8+[v[1]]*8+v[2:]
    y=100*p**3
    assert min(row)>0 and gcd(*row)==2 and sum(t**6 for t in row)==y**5
    assert sum(t%3==0 for t in row)==1 and not any(t%7==0 for t in row)
    print('p, four bases (8,8,1,1), y:',p,v,y)
    return v

def main():
    # Coefficients of the two sides of the binary identity.
    for j in range(7):
        left=8*(j in (0,6))+comb(6,j)*(1+(-1)**j)
        assert left==(0 if j%2 else 10*comb(3,j//2))
    assert gcd(53,252)==1
    assert [i for i in range(63) if i**5%7==18%7 and i**5%9==17%9]==[44]
    divisors=[i for i in range(1,101) if 100%i==0]
    assert [(d,j) for d,j in product(divisors,range(4)) if d*53**j%63==44]==[(100,3)]
    assert example(7,2)==[588818,267374,856192,321444]
    example(7,-2)
    example(59,-10)
    # The minimality of the two lower rows is verified by verify_special.py.
    upper=[96]*17+[192]
    assert sum(t**6 for t in upper)==576**5
    for row,y in [([3]*17+[6],9),([2]*3+[4]*7+[6]*5+[8]*3,16)]:
        assert len(row)==18 and sum(t**6 for t in row)==y**5
        assert 576%y==0 and all(a%b==0 for a,b in zip(upper,row))
    print('Coefficient, divisor and branching checks passed.')

if __name__=='__main__':
    main()
