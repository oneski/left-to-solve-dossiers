# Cuban Primes

**Left to Solve ID** `OeisA2407.conjecture`

The conjecture asks for infinitely many Cuban primes, primes of the form `3*k^2+3*k+1`. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/OEIS/2407.lean#L67) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/OeisA2407.conjecture)

## Reduction and accepted work

The selected conditional route is listed below; its open hypotheses must be supplied before its conclusion can be used. The indexed solved inputs contribute: `OMA.R_OeisA2407_conjecture_R1.H1`: The checked range: every `M <= 1000000` is passed by a cuban prime `p <= 120000600001`
(`3k^2 + 3k + 1` is prime for `28814` of the `k <= 200000`; the count below `10^6` is `173`). [R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/OeisA2407.conjecture.R1.lean)

Accepted proof files on this route include [R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/OeisA2407.conjecture.R1.H1.lean).

## Remaining Lean goal

- `OeisA2407.conjecture.R1.H2` · [Lean declaration 938976](https://wiki.lefttosolve.com/api/decl/938976).

```lean
∀ M : ℕ, 1000000 < M → ∃ p : ℕ, M < p ∧ OeisA2407.A p
```

For `OeisA2407.conjecture.R1.H2`: The open tail: every `M > 1000000` is passed by a cuban prime. Nothing is known here beyond
Bateman-Horn; it asks for cuban primes above every bound.

## Proof lead

Unfold A to identify the precise quadratic prime polynomial and prove its values are unbounded on prime outputs. A finite search beyond one million cannot establish this quantified infinitude; first isolate the prime-values theorem actually required. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80`. The wiki reported no existing dossier. Upstream revision `d7700836f6df0023beff5a609bf4f23ca80e080d` has no file at `proofs/OeisA2407.conjecture.lean`, `proofs/OeisA2407.conjecture.R1.H2.lean`. The checks cover the indexed declarations and exact proof paths using the downloaded upstream tree. Full Lean sources were not compiled locally; no `oma.sh check`, witness computation, desk availability check, or pending-submission check was performed. No reuse proof is asserted to match this leaf. [Frontier](https://wiki.lefttosolve.com/api/frontier/OeisA2407.conjecture)
