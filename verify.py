#!/usr/bin/env python3
"""Adversarial verification, independent of compute.py candidate search.
Re-checks every row of results.csv from the definitions with exact integer
arithmetic, plus brute-force small cases and negative controls."""
import csv, math, itertools, random
from fractions import Fraction

# e bounds, different N from compute.py
N = 180
part = sum(Fraction(1, math.factorial(i)) for i in range(N+1))
E_LO, E_HI = part, part + Fraction(1, N*math.factorial(N))

def d1_bruteforce(n, k):
    fixed = set(range(k)); c = 0
    for S in itertools.combinations(range(n), k):
        if len(fixed & set(S)) >= 2: c += 1
    return c

def d1(n, k):
    return (math.comb(n, k)
            - (math.comb(n-k, k) if n-k >= k else 0)
            - (k*math.comb(n-k, k-1) if n-k >= k-1 else 0))

rows = list(csv.DictReader(open('results.csv')))
assert len(rows) == 598 and int(rows[0]['k']) == 3 and int(rows[-1]['k']) == 600
for r in rows:
    k = int(r['k']); U = int(r['union']); L = int(r['lll'])
    D = int(r['deletion']); nd = int(r['deletion_n']); B = int(r['best'])
    M = k*(k-1)//2; pow2 = 1 << M
    # union threshold exact and maximal
    assert math.perm(U, k) < pow2 <= math.perm(U+1, k), ('union', k)
    # LLL threshold exact and maximal (e bracketed)
    assert E_HI * math.factorial(k) * d1(L, k) <= pow2, ('lll ok', k)
    assert E_LO * math.factorial(k) * d1(L+1, k) > pow2, ('lll max', k)
    # deletion value recomputed
    assert D == nd - math.perm(nd, k)//pow2, ('deletion', k)
    assert B == max(U, L, D)
    assert abs(float(r['ratio_lll_union']) - L/U) < 1e-6
print('all 598 rows exact boundary checks PASS')

# dependency count vs brute force
for n in range(3, 13):
    for k in range(2, min(n, 6)+1):
        assert d1(n, k) == d1_bruteforce(n, k), (n, k)
print('d1 brute force n<=12 PASS')

# transitive-subset probability sanity: enumerate all tournaments n=6,
# count transitive 4-sets; mean must equal C(6,4)*4!/2^6 = 5.625
tot = 0; cnt = 0
pairs = [(i, j) for i in range(6) for j in range(i+1, 6)]
for bits in range(1 << len(pairs)):
    adj = [[False]*6 for _ in range(6)]
    for b, (i, j) in enumerate(pairs):
        if bits >> b & 1: adj[i][j] = True
        else: adj[j][i] = True
    c = 0
    for S in itertools.combinations(range(6), 4):
        degs = sorted(sum(adj[v][w] for w in S if w != v) for v in S)
        if degs == [0, 1, 2, 3]: c += 1
    tot += c; cnt += 1
assert cnt == 32768 and tot/cnt == 5.625, tot/cnt
print('tournament enumeration mean TT4 = 5.625 PASS')

# negative controls: perturbed thresholds must fail
r = rows[97]  # k=100
k, U, L = int(r['k']), int(r['union']), int(r['lll'])
assert not (math.perm(U+1, k) < (1 << (k*(k-1)//2)))
assert E_LO * math.factorial(k) * d1(L+1, k) > (1 << (k*(k-1)//2))
assert int(rows[17]['best']) == 841  # k=20 deletion beats union/LLL
print('negative controls PASS')
print('ALL CHECKS PASS')
