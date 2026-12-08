# Decidability of the abstract isomorphism problem for finite-rank Coxeter groups

**Left to Solve ID** `wp-isomorphism-problem-of-coxeter-groups`

There is a total computable Boolean function on pairs of encoded Coxeter matrices that returns true iff the associated abstract Coxeter groups are isomorphic. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/db8e14c76273a10ba83031a530acc7013d906632/statements/wp-isomorphism-problem-of-coxeter-groups.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/wp-isomorphism-problem-of-coxeter-groups)

## Reduction and accepted work

The checked wiki record contains the root statement and no reduction or accepted proof file. The open goal is the root declaration itself.

## Remaining Lean goal

- `wp-isomorphism-problem-of-coxeter-groups` · [Lean declaration 1191637](https://wiki.lefttosolve.com/api/decl/1191637) (`OMA.S_wp_isomorphism_problem_of_coxeter_groups.main`).

```lean
∃ decision : (List (List ℕ) × List (List ℕ)) → Bool, Computable decision ∧ ∀ (m n : ℕ) (A : CoxeterMatrix (Fin m)) (B : CoxeterMatrix (Fin n)), decision (encode A, encode B) = true ↔ Nonempty (A.Group ≃* B.Group)
```

## Proof lead

Open problem of Bahls–Mihalik and others; known decidable in several subcases (right-angled, 2-dimensional, even Coxeter groups — Mühlherr, Caprace–Przytycki) but open in general. For a Lean formalization: `Computable` is Mathlib's `Nat.Partrec`-based predicate over an `Encodable` input. Key hurdle: no explicit algorithm is known, so the theorem asserts existence of a decider, which means showing the isomorphism relation on finite Coxeter matrices is (classically) decidable — equivalent to showing it is Σ⁰₁ ∩ Π⁰₁. The Π⁰₁ side (no isomorphism) is the hard half: it requires an effective procedure recognizing non-isomorphism, which is the open problem. Without that, the only proof is classical `Classical.dec` on a decidable predicate — but `Computable` requires an actual Turing-machine construction. Research-level; mark unproved. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `db8e14c76273a10ba83031a530acc7013d906632`. The wiki reported no existing dossier. Upstream revision `d3b1933a9c2d34036bcfd130ce02211b57c31ed1` has no file at `proofs/wp-isomorphism-problem-of-coxeter-groups.lean`. The checks cover the indexed declarations and exact proof paths. The proposed lead was not Lean-checked. Pending submissions and desk availability were not checked. [Wiki record](https://wiki.lefttosolve.com/api/problem/wp-isomorphism-problem-of-coxeter-groups)
