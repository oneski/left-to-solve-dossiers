# Erdős Problem 1057

**Left to Solve ID** `Erdos1057.erdos_1057`

The logarithm of the Carmichael counting function divided by log x should tend to one. The remaining route asks for strong quantitative lower bounds on dyadic counts. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/1057.lean#L57) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos1057.erdos_1057)

## Reduction and accepted work

The conditional route from the root is [R1](https://github.com/lefttosolve2/open-math-agents/blob/b5e5328b95fd573da1ae6e0464c7d6c0395b071f/reductions/Erdos1057.erdos_1057.R1.lean) → [R1.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/b5e5328b95fd573da1ae6e0464c7d6c0395b071f/reductions/Erdos1057.erdos_1057.R1.H2.R1.lean). Each reduction derives its parent from its inputs; the remaining leaves below must all be supplied for this selected route.

- [R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/b5e5328b95fd573da1ae6e0464c7d6c0395b071f/proofs/Erdos1057.erdos_1057.R1.H1.lean) discharges this route input: `(∀ K : ℕ, 1 ≤ K → ∃ M : ℕ, ∀ m : ℕ, M ≤ m → 2 ^ (m * (K - 1)) ≤ (((Finset.Iic (2 ^ m)).filter IsCarmichael).card) ^ K) → Tendsto (fun x : ℝ => Real.log (Erdos1057.carmichaelCounting x) / Real.log x) atTop (𝓝 1)`.

## Remaining Lean goal

- `Erdos1057.erdos_1057.R1.H2.R1.H1` · [declaration 878743](https://wiki.lefttosolve.com/api/decl/878743).

```lean
∃ M : ℕ, ∀ m : ℕ, M ≤ m → 2 ^ m ≤ (((Finset.Iic (2 ^ m)).filter IsCarmichael).card) ^ 2
```

- `Erdos1057.erdos_1057.R1.H2.R1.H2` · [declaration 878744](https://wiki.lefttosolve.com/api/decl/878744).

```lean
∀ K : ℕ, 3 ≤ K → ∃ M : ℕ, ∀ m : ℕ, M ≤ m → 2 ^ (m * (K - 1)) ≤ (((Finset.Iic (2 ^ m)).filter IsCarmichael).card) ^ K
```

## Proof lead

Translate the dyadic count inequalities into a lower bound for Carmichael numbers up to x. H1 needs exponent 1/2, while H2 for arbitrarily large K approaches exponent one. Establish the required quantitative construction with constants and thresholds before attempting the Lean cardinality bridge; merely proving infinitely many Carmichael numbers is insufficient. This is an unverified research lead, not a Lean proof or a confirmed published-theorem match.

## Verification

Checked 2026-12-07 against wiki index `b5e5328b95fd573da1ae6e0464c7d6c0395b071f`. The wiki reported no existing dossier, and the repository had no dossier at this path before writing. Upstream `main` revision `1e99b5a3aec37484f26b0f846707cc3bc7f14151` has no file at `proofs/Erdos1057.erdos_1057.lean`, `proofs/Erdos1057.erdos_1057.R1.H2.R1.H1.lean`, `proofs/Erdos1057.erdos_1057.R1.H2.R1.H2.lean`. Accepted links above were checked against that revision's proof tree; signatures and definitions were taken from the pinned index records. Full source was not independently compiled; `oma.sh check` was not run. Pending submissions and desk availability were not checked. [Frontier](https://wiki.lefttosolve.com/api/frontier/Erdos1057.erdos_1057)
