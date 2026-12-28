# Erdős #1216 — exact probabilistic thresholds for transitive subtournaments, k = 3..600

Finite PARTIAL result. No complete solution, no prize (none is attached to
#1216), no claim of a record lower bound for the directed Ramsey number.
The original question — is f(n) = floor(log2 n) + 1, where f(n) is the
largest transitive subtournament guaranteed in every tournament on n
vertices — was answered negatively by Reid and Parker (1970) for n >= 14.
What remains open is the quantitative determination of f(n), equivalently
of its inverse R(k), the least n forcing a transitive subtournament on
k vertices (directed Ramsey number). Known exact values: R(3)=4, R(4)=8,
R(5)=14, R(6)=28; 34 <= R(7) <= 47 (Neiman–Mackey–Heule). Algebraic and
structured constructions beat random methods for small k; this package
does not compete with them. It computes, exactly, what three classical
random methods give for every k = 3..600.

## Definitions and result

Orient each pair of an n-vertex complete graph independently and uniformly.
A fixed k-set is transitive with probability k! / 2^{C(k,2)}.

- **Union bound U(k)**: largest n with C(n,k)·k! = P(n,k) < 2^{C(k,2)}.
  Then a TT_k-free tournament on n vertices exists, so R(k) > U(k).
  This is the Erdős–Moser probabilistic argument.
- **Symmetric Lovász Local Lemma L(k)**: largest n with
  e · (k!/2^{C(k,2)}) · (d+1) <= 1, where d+1 is the number of k-sets
  meeting a fixed k-set in at least 2 points,
  d+1 = C(n,k) − C(n−k,k) − k·C(n−k,k−1)
  (events on k-sets meeting in <2 points involve disjoint pairs, hence
  are independent). Then R(k) > L(k).
- **Deletion D(k)**: value n* − floor(P(n*,k)/2^{C(k,2)}) at the
  explicitly tabulated n* (near the real optimum of n − E[#TT_k];
  maximality over n is NOT claimed for this column). Some tournament on
  n* vertices has at most floor(E[#TT_k]) transitive k-sets; deleting one
  vertex from each leaves a TT_k-free tournament, so R(k) > D(k).

`results.csv` gives U(k), L(k), D(k), n*, best(k) = max(U,L,D) and ratios
for every k = 3..600. Hence R(k) > best(k) for all these k, with the
method achieving the bound identified by the columns. Highlights:
best(20) = 841 (deletion; U=733, L=786), best(30) = 29006 (LLL),
best(50) = 34557751 (LLL), best(100) = 1324899995395230 (LLL),
L(100)/U(100) = 1.664172, L(600)/U(600) = 1.917476.
The LLL/union ratio tends to 2 as k grows (U(k) ~ 2^{(k−1)/2},
L(k) ~ 2^{(k+1)/2}/poly(k)^{1/k}); deletion wins only for small k
(strictly best for 11 <= k <= 26; LLL best for k >= 27). These are exact thresholds of the stated methods,
not lower-bound records for R(k): structured constructions are stronger
for small k (e.g. R(7) >= 34 against best(7) = 11).

## Exactness

U(k) and L(k) are proved maximal by exact integer boundary checks
(P(U,k) < 2^{C(k,2)} <= P(U+1,k); for LLL, e is bracketed by exact
rational series bounds sum_{i<=250} 1/i! < e < that + 1/(250·250!),
sufficient at L(k) and failing at L(k)+1). Candidates are located with
mpmath Newton iteration, but no floating-point value enters the claim:
`verify.py` re-checks every row from the definitions in exact integer
arithmetic, brute-forces the dependency count for n <= 12, enumerates
all 32768 tournaments on 6 vertices (mean #TT_4 = 5.625 as predicted),
and runs negative controls. `alt_verify.py` is a second implementation
(Decimal logarithms) re-deriving the union thresholds for k <= 200.

## Novelty check (2026-12-28, before computing and before publishing)

EPAD #1216: only the Reid–Parker n=15 exposition (62fqkn, VERIFIED
2026-12-22, classical result); no threshold table. OEIS: searches for the
directed Ramsey values / transitive tournament sequences located no
sequence for U(k), L(k) or D(k) (no b-file/Links entry found; negative
search, not a priority proof). Zenodo/DataCite: no #1216 threshold table
located. teorth/erdosproblems and the erdosproblems.com discussion thread
for #1216 state the union bound and remark that the LLL improves it to
f(n) <= 2 log2 n − 1 for large n, without exact thresholds. The methods
are classical; the exact finite table k = 3..600 is what is new here,
to the extent the searches above establish.

## Reproduce

    ./run.sh        # regenerates results.csv, runs both verifiers

## Disclosure

Signed: David Balsa <davidbp87@gmail.com>. Consent: yes. Produced with
Muse (Meta) Spark 1.3. David authorised this submission and did not
personally check the mathematics. No peer review.
