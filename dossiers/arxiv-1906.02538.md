# Hejda–Kala: finiteness and classification of `(p,l)`-universal diagonal ternary forms

**Left to Solve ID** `arxiv-1906.02538`

The set of prime–residue pairs `(p, l)` with `1 ≤ l < p` admitting some positive diagonal ternary `(p,l)`-universal form is finite; moreover the complete list of normalized triples `(p, l, a, b, c)` with `a ≤ b ≤ c` is exactly the explicit 22-entry `table`. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/db8e14c76273a10ba83031a530acc7013d906632/statements/arxiv-1906.02538.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-1906.02538)

## Reduction and accepted work

The checked wiki record contains the root statement and no reduction or accepted proof file. The open goal is the root declaration itself.

## Remaining Lean goal

- `arxiv-1906.02538` · [Lean declaration 1036924](https://wiki.lefttosolve.com/api/decl/1036924) (`OMA.S_arxiv_1906_02538.main`).

```lean
{q : ℕ × ℕ | q.1.Prime ∧ 1 ≤ q.2 ∧ q.2 < q.1 ∧ ∃ a b c : ℕ, 0 < a ∧ 0 < b ∧ 0 < c ∧ IsUniversal q.1 q.2 a b c}.Finite ∧ ∀ p l a b c : ℕ, (p.Prime ∧ 1 ≤ l ∧ l < p ∧ 0 < a ∧ a ≤ b ∧ b ≤ c ∧ IsUniversal p l a b c) ↔ (p, l, a, b, c) ∈ table
```

## Proof lead

Conjecture 3 implies Conjecture 2, so the proof strategy is to reduce `main` to the classification. The classification itself is open. For a formal attack: separate the forward and reverse directions of the `↔` with `table`. Reverse (membership in `table` → universality) is a finite but nontrivial check — for each of the 22 forms `(a,b,c)` and each `x ≥ 0` provide integers `u, v, w` with `au^2 + bv^2 + cw^2 = px + l`. This is itself an infinite claim; invoke genus theory via Mathlib's quadratic-form API (not yet available in the required generality) or specialize `Fin.sum_univ_three`-style decompositions from the literature. Forward direction needs the 15-theorem analogue (Bhargava–Hanke) restricted to arithmetic progressions, not in Mathlib. Pitfall: `IsUniversal` uses integers `u,v,w : ℤ`, so negative values are allowed, which Hejda–Kala also assume. A tractable first PR is just the 22 certificates for small `x` and a decidable predicate `IsUniversal` on a truncated range. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `db8e14c76273a10ba83031a530acc7013d906632`. The wiki reported no existing dossier. Upstream revision `d3b1933a9c2d34036bcfd130ce02211b57c31ed1` has no file at `proofs/arxiv-1906.02538.lean`. The checks cover the indexed declarations and exact proof paths. The proposed lead was not Lean-checked. Pending submissions and desk availability were not checked. [Wiki record](https://wiki.lefttosolve.com/api/problem/arxiv-1906.02538)
