# The generalized twin-prime conjecture

**Left to Solve ID** `Dickson.generalized_twin_primes`

Prove infinitely many prime pairs at every prescribed positive even distance. The selected reduction asks for a strict surplus in a weighted two-shift prime sieve. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/Dickson.lean#L54) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Dickson.generalized_twin_primes)

## Reduction and accepted work

The frontier combines the following conditional reductions. [R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Dickson.generalized_twin_primes.R1.lean)

Accepted proof files on this route include [R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/Dickson.generalized_twin_primes.R1.H1.lean).

## Remaining Lean goal

- `Dickson.generalized_twin_primes.R1.H2` · [Lean declaration 811071](https://wiki.lefttosolve.com/api/decl/811071).

## Proof lead

Isolate the two-point singular series and prove convergence and positivity for S={0,2m}. Then compare the weighted prime sum with its main term and the positive δ surplus. This surplus is the hard prime-pair input: standard upper-bound sieve estimates do not establish it. Preserve the quantifier order r,l,δ before infinitely many N. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80`. The wiki reported no existing dossier. Upstream revision `d7700836f6df0023beff5a609bf4f23ca80e080d` has no file at `proofs/Dickson.generalized_twin_primes.lean`, `proofs/Dickson.generalized_twin_primes.R1.H2.lean`. The checks cover the indexed declarations and exact proof paths. [Frontier](https://wiki.lefttosolve.com/api/frontier/Dickson.generalized_twin_primes)
