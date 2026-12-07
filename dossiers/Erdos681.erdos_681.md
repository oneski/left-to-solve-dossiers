# Erdős problem 681.

**Left to Solve ID** `Erdos681.erdos_681`

The problem concerns Erdős problem 681.. The selected reduction isolates the precise obligations recorded below.

The root statement is:

```lean
theorem erdos_681 :
    ∀ᶠ n in .atTop, ∃ k > 0, (n + k).Composite ∧ ∀ p, IsLPF p (n + k) → p > k ^ 2
``` [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/681.lean#L40) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos681.erdos_681)

## Reduction and accepted work

The linked reduction route derives the root only after all listed open inputs are supplied. It is not an unconditional proof of the problem. [R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Erdos681.erdos_681.R1.lean)

The selected route lists its open inputs below.

## Remaining Lean goal

- `Erdos681.erdos_681.R1.H1` · [Lean declaration 915455](https://wiki.lefttosolve.com/api/decl/915455).

```lean
∃ P : ℕ, ∀ p : ℕ, P < p → p.Prime → p % 3 = 1 → ∃ h : ℕ, 2 ≤ h ∧ h % 2 = 0 ∧ (h+1)^4 < p+h ∧ (p+h).Composite ∧ (h+1)^2 < (p+h).minFac
```
- `Erdos681.erdos_681.R1.H2` · [Lean declaration 915456](https://wiki.lefttosolve.com/api/decl/915456).

```lean
∃ P : ℕ, ∀ p : ℕ, P < p → p.Prime → p % 3 = 2 → ∃ h : ℕ, 2 ≤ h ∧ h % 2 = 0 ∧ (h+1)^4 < p+h ∧ (p+h).Composite ∧ (h+1)^2 < (p+h).minFac
```

## Proof lead

Construct an even shift h with p+h composite but with all prime factors exceeding (h+1)² and h constrained by (h+1)^4<p+h. Start by expressing the target as a product of two large factors; the simultaneous small-shift and roughness constraints must be proved in both p mod 3 cases. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80`. The wiki reported no existing dossier. Upstream revision `d7700836f6df0023beff5a609bf4f23ca80e080d` has no file at `proofs/Erdos681.erdos_681.lean`, `proofs/Erdos681.erdos_681.R1.H1.lean`, `proofs/Erdos681.erdos_681.R1.H2.lean`. The checks cover the indexed declarations and exact proof paths. [Frontier](https://wiki.lefttosolve.com/api/frontier/Erdos681.erdos_681)
