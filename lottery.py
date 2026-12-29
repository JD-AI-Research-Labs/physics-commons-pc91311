"""Finite lottery certificate. Every table entry is a reachable lower bound on
A and simultaneous upper bound on all fixed-weight k=3,...,11 sectors, in
units of 10^-12. A third entry independently bounds weights 5 through 11 at entry to the test.
Only feasibility of the resulting record is needed.
"""
from fractions import Fraction as Q
from math import factorial as fac

H, M, N = 29, 41, 58
S = 10**12
RT = Q(14142135623, 10**10)
assert RT**2 < 2 and M**2 < 2*H**2 and N <= 2*H
T = 20

def launch(x, y):
    X, Y = Q(x,H), Q(y,H)
    D = 1-Y
    W = 2+X-Y
    t = D/W
    assert 0 <= t <= Q(1,2)
    # ln(W/(W-D)) <= sum_{m=1}^T t^m/m + 2^{-T}/(T+1)
    A = 1-Y/W-sum(t**m/m for m in range(1,T+1))-Q(1,2**T*(T+1))
    # v[k] upper bounds k! R_{0,k}, via the lower Taylor sum for log.
    v = {}
    for k in range(2,12):
        term = t/(k+1)
        u = 1
        for m in range(1,T+1):
            u -= 2*term
            term *= m*t/(m+k+1)
        v[k] = D**k*u + Y*D**(k-1)*(k-2*t)
    b = max((v[k]+k*X*v[k-1])/RT**k for k in range(3,12))
    diagonal = max((D**k + k*(X+Y)*D**(k-1) + k*(k-1)*X*Y*D**(k-2))
                   / RT**k for k in range(5,12))
    return A*S//1, -((-b*S)//1), -((-diagonal*S)//1)

def merit(z):
    return 1000*z[0]-246*z[1]

def mix(u, v, p, q):
    """Use v with probability p/q and u otherwise. Round outward."""
    assert 0 <= p <= q > 0
    return ((q-p)*u[0]+p*v[0])//q, *tuple(((q-p)*u[i]+p*v[i]+q-1)//q for i in (1,2))

def table():
    # m dust groups left and zero, one or two distinguished atoms.
    rows = [[(0,0,0)]*(N+1) for _ in range(N+1)]
    for m in range(M+1):
        if m:
            # One group makes an atom of mass j/H, or nothing.
            for row in rows:
                u = row[0]
                for j in range(1,N+1):
                    v = mix(u,row[j],24*j**3-12*j**2+4*j-1,24*j**4)
                    if merit(v)>merit(row[0]):
                        row[0] = v
            for i,row in enumerate(rows):
                rows[0][i] = row[0]
        if m <= H:
            # Sufficient dust to launch i/H with terminal mass y/H.
            y = H-m
            for i,row in enumerate(rows):
                v = launch(i,y)
                if merit(v)>merit(row[y]):
                    row[y] = rows[y][i] = v
        for _ in range(3):
            # For fixed first atom, use burns and splits of the second atom.
            for i,row in enumerate(rows):
                hull = []
                for j in range(N+1):
                    if j and merit(row[j-1]) > merit(row[j]):
                        row[j] = row[j-1]
                    while len(hull)>1:
                        a,b = hull[-2:]
                        if (j-a)*merit(row[b]) >= (j-b)*merit(row[a])+(b-a)*merit(row[j]):
                            break
                        hull.pop()
                    hull.append(j)
                for a,b in zip(hull,hull[1:]):
                    for j in range(a+1,b):
                        v = mix(row[a], row[b], j-a, b-a)
                        if merit(v)>merit(row[j]):
                            row[j] = v
                for j in range(N+1):
                    u = max(row[j],rows[j][i],key=merit)
                    row[j] = rows[j][i] = u
    return rows[0][0]

if __name__=="__main__":
    a,b,c = table()
    print(a,b,c,S)
    assert (a+S)**2>2*S**2 and a>b and 1000*c<400*S
