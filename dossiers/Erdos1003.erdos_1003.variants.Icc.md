# Erdős Problem 1003 — Icc

**Left to Solve ID** `Erdos1003.erdos_1003.variants.Icc`

The problem concerns Erdős Problem 1003 — Icc. The selected frontier leaves below specify the remaining quantified cases. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/1003.lean#L48) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos1003.erdos_1003.variants.Icc)

## Reduction and accepted work

The selected route is conditional: its reduction derives the parent from its hypotheses, and the listed open leaves remain obligations. [R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Erdos1003.erdos_1003.variants.Icc.R1.lean)

Accepted proof files on this route include [R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/Erdos1003.erdos_1003.variants.Icc.R1.H1.lean).

## Remaining Lean goal

- `Erdos1003.erdos_1003.variants.Icc.R1.H2` · [Lean declaration 812663](https://wiki.lefttosolve.com/api/decl/812663).

```lean
∀ k : ℕ, 1 ≤ k → ∀ N : ℕ, ∃ n : ℕ, N ≤ n ∧ 1 ≤ n ∧ ∀ i : ℕ, i < k → (n + i) * (∏ p ∈ (n + i).primeFactors, (p - 1)) * (∏ q ∈ (n + i + 1).primeFactors, q) = (n + i + 1) * (∏ q ∈ (n + i + 1).primeFactors, (q - 1)) * (∏ p ∈ (n + i).primeFactors, p)
```

## Proof lead

Rewrite the displayed cross-product equality as phi(n+i)=phi(n+i+1), using the prime-factor product formula for the totient and positivity of the radical products. Then seek arbitrarily long runs of equal totients. CRT control of small prime divisors leaves uncontrolled factors and does not by itself produce these exact equalities. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80`. The wiki reported no existing dossier. Upstream revision `d7700836f6df0023beff5a609bf4f23ca80e080d` has no file at `proofs/Erdos1003.erdos_1003.variants.Icc.lean`, `proofs/Erdos1003.erdos_1003.variants.Icc.R1.H2.lean`. The checks cover the indexed declarations and exact proof paths. [Frontier](https://wiki.lefttosolve.com/api/frontier/Erdos1003.erdos_1003.variants.Icc)
