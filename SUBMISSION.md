# Submission — Erdős #1216, finite partial (exact probabilistic thresholds)

Repository: https://github.com/davidbp87-droid/erdos-1216-thresholds-k600

Claim (finite PARTIAL; no complete solution, no prize attached to #1216,
no record claim): exact thresholds of three classical random methods for
the directed Ramsey number R(k) (least n forcing a transitive
subtournament on k vertices), for every k = 3..600: union bound U(k)
(largest n with P(n,k) < 2^{C(k,2)}), symmetric LLL bound L(k) (largest n
with e·k!·(d+1) <= 2^{C(k,2)}, d+1 = #k-sets meeting a fixed k-set in
>=2 points), and a deletion bound D(k) at tabulated n*. Hence
R(k) > best(k) = max(U,L,D). Examples: best(20)=841 (deletion),
best(50)=34557751, best(100)=1324899995395230 (LLL, ratio to union
1.664172), L(600)/U(600)=1.917476.

Context declared in README: the original f(n)=floor(log2 n)+1 question
was disproved by Reid–Parker (1970); R(6)=28, 34<=R(7)<=47
(Neiman–Mackey–Heule); structured constructions beat these random-method
bounds for small k. Novelty checked 2026-12-28 (EPAD #1216 exposition
62fqkn only; OEIS/Zenodo/DataCite/teorth searches located no exact
threshold table; negative search, not priority proof). The discussion
thread's LLL remark (f(n) <= 2 log2 n − 1 for large n) is credited.

Verification: exact integer boundary checks for all 598 rows
(verify.py), dependency-count brute force n<=12, full tournament
enumeration n=6, negative controls, Decimal second implementation
(alt_verify.py), clean-copy run.sh regeneration.

Signed: David Balsa <davidbp87@gmail.com>. Consent: yes. Produced with
Muse (Meta) Spark 1.3. David authorised this submission and did not
personally check the mathematics. No peer review.
