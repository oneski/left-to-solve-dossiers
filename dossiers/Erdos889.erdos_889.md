# Erdős Problem 889

**Left to Solve ID** `Erdos889.erdos_889`

Force arbitrarily many prime factors of n+k to exceed k, uniformly for large n. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/889.lean#L52) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos889.erdos_889)

## Reduction and accepted work

The frontier combines the following conditional reductions. [R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Erdos889.erdos_889.R1.lean)

Accepted proof files on this route include [R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/Erdos889.erdos_889.R1.H1.lean).

## Remaining Lean goal

- `Erdos889.erdos_889.R1.H2` · [Lean declaration 922273](https://wiki.lefttosolve.com/api/decl/922273).

```lean
∀ M : ℕ, ∃ N₀ : ℕ, ∀ n : ℕ, N₀ ≤ n → ∃ k : ℕ, M ≤ ((n + k).primeFactors.filter (fun p => k < p)).card
```

## Proof lead

Choose a collection of large prime divisors through a suitable shift k and prove their product divides n+k while each exceeds k. Chinese remainder arguments fix n modulo a product and do not directly handle every sufficiently large n. The next lemma must give a uniform shift-selection estimate; unbounded numbers of prime factors along a subsequence is weaker. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80`. The wiki reported no existing dossier. Upstream revision `d7700836f6df0023beff5a609bf4f23ca80e080d` has no file at `proofs/Erdos889.erdos_889.lean`, `proofs/Erdos889.erdos_889.R1.H2.lean`. The checks cover the indexed declarations and exact proof paths. [Frontier](https://wiki.lefttosolve.com/api/frontier/Erdos889.erdos_889)
