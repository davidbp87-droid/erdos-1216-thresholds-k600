#!/usr/bin/env python3
import math, csv, sys
from fractions import Fraction
from mpmath import mp, mpf, log, loggamma, psi, factorial as mpfact, binomial as mpbinom, e as mpe
# e bounds from series: sum_{i=0}^{N} 1/i! < e < that + 1/(N*N!)  (N>=2)
_N = 250
_E_PART = sum(Fraction(1, math.factorial(i)) for i in range(_N+1))
E_LO = _E_PART
E_HI = _E_PART + Fraction(1, _N*math.factorial(_N))

def perm(n,k): return math.perm(n,k)
def union_ok(n,k): return perm(n,k) < (1 << (k*(k-1)//2))
def d1(n,k):
    # #k-sets meeting a fixed k-set in >=2 points
    total = math.comb(n,k)
    disj = math.comb(n-k,k) if n-k >= k else 0
    one = k*math.comb(n-k,k-1) if n-k >= k-1 else 0
    return total - disj - one
def lll_ok(n,k):
    # e * k! * d1 <= 2^M, using e < E_HI (sufficient)
    return E_HI * math.factorial(k) * d1(n,k) <= (1 << (k*(k-1)//2))
def lll_fail(n,k):
    # using e > E_LO (necessary failure)
    return E_LO * math.factorial(k) * d1(n,k) > (1 << (k*(k-1)//2))

def candidate_union(k):
    if k<=12: return k
    mp.dps = 60 + k//3
    M = k*(k-1)/2; x = max(mpf(k-1)/2, log(k+2,2))
    for _ in range(8):
        n = mpf(2)**x
        if k<=120:
            f = sum(log(n-i,2) for i in range(k)) - M
            d = n*sum(1/(n-i) for i in range(k))
        else:
            f = (loggamma(n+1)-loggamma(n-k+1))/log(2) - M
            d = n*(psi(0,n+1)-psi(0,n-k+1))
        if d == 0: break
        x -= f/d
    return max(k, int(mpf(2)**x))
def candidate_lll(k):
    if k<=12: return k
    # d1 = sum_{j>=2} C(k,j)C(n-k,k-j); j=2 term dominates by factor O(k^2/n),
    # negligible at candidate precision; exact adjust afterwards.
    mp.dps = 60 + k//3
    M = k*(k-1)/2
    x = max(mpf(k)/2, log(k+2,2))
    for _ in range(10):
        n = mpf(2)**x
        if k<=120:
            lc = sum(log(n-k-i,2) for i in range(k-2)) - log(mpfact(k-2),2)
            d = n*sum(1/(n-k-i) for i in range(k-2))
        else:
            lc = (loggamma(n-k+1)-loggamma(k-1)-loggamma(n-2*k+3))/log(2)
            d = n*(psi(0,n-k+1)-psi(0,n-2*k+3))
        f = log(k*(k-1)//2,2) + lc + log(mpfact(k),2) + log(mpe,2) - M
        if abs(f) < mpf(10)**(-40): break
        x -= f/d
    return max(k, int(mpf(2)**x))
def candidate_del(k):
    if k<=12: return k
    mp.dps = 60 + k//3
    M = k*(k-1)/2; x = max(mpf(k)/2, log(k+2,2))
    for _ in range(8):
        n = mpf(2)**x
        if k<=120:
            f = log(k,2) + sum(log(n-i,2) for i in range(k-1)) - M
            d = n*sum(1/(n-i) for i in range(k-1))
        else:
            f = log(k,2) + (loggamma(n+1)-loggamma(n-k+2))/log(2) - M
            d = n*(psi(0,n+1)-psi(0,n-k+2))
        if d == 0: break
        x -= f/d
    return max(k, int(mpf(2)**x))

def adjust(cand, ok, fail_next):
    n = cand
    steps = 0
    while not ok(n):
        n -= 1; steps += 1
        if steps > 10000: raise RuntimeError('adjust down too far')
    while not fail_next(n+1):
        n += 1; steps += 1
        if steps > 10000: raise RuntimeError('adjust up too far')
    return n

def row(k):
    U = adjust(candidate_union(k), lambda n: union_ok(n,k), lambda n: not union_ok(n,k))
    L = adjust(candidate_lll(k), lambda n: lll_ok(n,k), lambda n: lll_fail(n,k))
    nd = candidate_del(k)
    bestD, bestn = -1, None
    rng = range(k,300) if k<=12 else range(max(k,nd-1), nd+2)
    for n in rng:
        val = n - perm(n,k)//(1 << (k*(k-1)//2))
        if val > bestD: bestD, bestn = val, n
    best = max(U, L, bestD)
    return dict(k=k, union=U, lll=L, deletion=bestD, deletion_n=bestn, best=best,
                ratio_lll_union=f"{L/U:.6f}", ratio_best_union=f"{best/U:.6f}")

if __name__ == '__main__':
    kmax = int(sys.argv[1]) if len(sys.argv)>1 else 1000
    out = sys.argv[2] if len(sys.argv)>2 else 'results.csv'
    rows = []
    for k in range(3, kmax+1):
        rows.append(row(k))
        if k % 50 == 0:
            print('done', k, flush=True)  # checkpoint
            with open(out,'w',newline='') as fh:
                w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
    with open(out,'w',newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
    for r in rows:
        if r['k'] in (3,4,5,6,7,8,10,15,20,30,50,100,200,500,1000):
            print(r)
