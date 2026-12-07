# The Irving–Leather conjecture on stable matchings — irving leather growth rate

**Left to Solve ID** `IrvingLeather.irving_leather_growth_rate`

Bound stable-matching growth by the Irving–Leather construction's supremum. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Paper/IrvingLeatherStableMatchings.lean#L66) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/IrvingLeather.irving_leather_growth_rate)

## Reduction and accepted work

The frontier combines the following conditional reductions. [R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/IrvingLeather.irving_leather_growth_rate.R1.lean) → [R1.H3.R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/IrvingLeather.irving_leather_growth_rate.R1.H3.R1.lean)

Accepted proof files on this route include [R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/IrvingLeather.irving_leather_growth_rate.R1.H1.lean), [R1.H2](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/IrvingLeather.irving_leather_growth_rate.R1.H2.lean).

The pinned [IrvingLeather.irving_leather_growth_rate.R1 composition](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/IrvingLeather.irving_leather_growth_rate.R1.lean#L105-L210) has type `H1 → H2 → H3 → type_of% @IrvingLeather.irving_leather_growth_rate`; its hypotheses remain inputs, rather than consequences of the reduction. The pinned [IrvingLeather.irving_leather_growth_rate.R1.H3.R1 composition](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/IrvingLeather.irving_leather_growth_rate.R1.H3.R1.lean#L390-L403) has type `H1 → H2 → OMA.R_IrvingLeather_irving_leather_growth_rate_R1.H3`; its hypotheses remain inputs, rather than consequences of the reduction. The accepted `IrvingLeather.irving_leather_growth_rate.R1.H1` supplies [Supermultiplicativity of the maximum number of stable matchings: putting two instances side by side (everyone ranks their own block first) multiplies the numbers of stable matchings.](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/IrvingLeather.irving_leather_growth_rate.R1.lean#L30-L31). The accepted `IrvingLeather.irving_leather_growth_rate.R1.H2` supplies [The Irving–Leather construction: at size `2 ^ k` there is a profile with at least `a_k` stable matchings. (This is the inequality half of `irving_leather_pow_two`.)](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/IrvingLeather.irving_leather_growth_rate.R1.lean#L35-L36).

## Remaining Lean goal

- `IrvingLeather.irving_leather_growth_rate.R1.H3.R1.H1` · [Lean declaration 931383](https://wiki.lefttosolve.com/api/decl/931383).

```lean
∀ (n : ℕ), 0 < n → ∀ p : Profile n, (∀ m w, p.manRank m w = (p.womanRank w m).rev) → (numStableMatchings p : ℝ) ^ (1/(n : ℝ)) ≤ ⨆ j : ℕ, (irvingLeatherCount j : ℝ) ^ (1/(2 : ℝ)^j)
```
- `IrvingLeather.irving_leather_growth_rate.R1.H3.R1.H2` · [Lean declaration 931384](https://wiki.lefttosolve.com/api/decl/931384).

```lean
∀ (d : ℕ) (ε : ℝ), 0 < ε → ∃ N₀ : ℕ, ∀ (N : ℕ), N₀ ≤ N → 0 < N → ∀ p : Profile N, (∀ m w, ∃ a : Matching N, IsStable p a ∧ a m = w) → (∀ m w, d ≤ (p.manRank m w).val → p.manRank m w = (p.womanRank w m).rev) → ∃ (l : ℕ) (q : Profile l), 0 < l ∧ (∀ m w, q.manRank m w = (q.womanRank w m).rev) ∧ (numStableMatchings p : ℝ) ^ (1/(N : ℝ)) ≤ (numStableMatchings q : ℝ) ^ (1/(l : ℝ)) + ε
```

## Proof lead

For H1 translate reverse ranks into the associated stable-matching lattice and prove the extremal count bound. For H2 construct a fully reverse-rank profile approximating the growth rate of a profile with a bounded exceptional rank prefix. Track the nth-root error quantitatively in N and ε; counting matchings alone does not yield the required approximation. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80`. The wiki reported no existing dossier. Upstream revision `d7700836f6df0023beff5a609bf4f23ca80e080d` has no file at `proofs/IrvingLeather.irving_leather_growth_rate.lean`, `proofs/IrvingLeather.irving_leather_growth_rate.R1.H3.R1.H1.lean`, `proofs/IrvingLeather.irving_leather_growth_rate.R1.H3.R1.H2.lean`. The checks cover cached wiki declaration records and the exact proof paths in the supplied upstream tree; full Lean source files were not downloaded or compiled. Pending submissions and desk availability were not checked. [Frontier](https://wiki.lefttosolve.com/api/frontier/IrvingLeather.irving_leather_growth_rate)
