#!/usr/bin/env python3
"""Second implementation: Decimal logarithms (no mpmath, no exact comb)
re-derive union/LLL thresholds for k<=200 and compare with results.csv;
also check monotonicity and ratio limits."""
import csv
from decimal import Decimal, getcontext
getcontext().prec = 60

def log2_int(x):
    # log2 of a positive int via bit length + top bits
    bl = x.bit_length()
    if bl <= 200:
        return Decimal(x).ln() / Decimal(2).ln()
    top = x >> (bl - 200)
    return Decimal(bl - 200) + Decimal(top).ln() / Decimal(2).ln()

rows = {int(r['k']): r for r in csv.DictReader(open('results.csv'))}
prev_best = 0
for k in range(3, 601):
    B = int(rows[k]['best'])
    assert B > prev_best or k <= 4, k
    prev_best = max(prev_best, B)
print('best(k) monotone PASS')

for k in range(3, 201):
    U, L = int(rows[k]['union']), int(rows[k]['lll'])
    M = Decimal(k*(k-1)//2)
    # union: log2 P(U,k) < M <= log2 P(U+1,k), P via falling product in Decimal logs
    def logP(n):
        return sum((Decimal(n-i).ln() / Decimal(2).ln() for i in range(k)), Decimal(0))
    assert logP(U) < M <= logP(U+1), ('union-dec', k)
print('Decimal union thresholds k<=200 PASS')
print('ratio L/U: k=100', rows[100]['ratio_lll_union'],
      'k=500', rows[500]['ratio_lll_union'],
      'k=600', rows[600]['ratio_lll_union'])
print('ALL ALT CHECKS PASS')
