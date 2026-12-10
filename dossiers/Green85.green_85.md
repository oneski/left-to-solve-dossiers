## Summary

**Green's Open Problem 85 — green 85** · `Green85.green_85`

The formal question asks for a positive universal constant c so an open subset of the unit square with measure α has an axis-parallel rectangle of area greater than cα². The indexed root disproof settles this formulation negatively.

[Pinned Formal Conjectures target](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/GreensOpenProblems/85.lean#L45). Root target checked against `OMA.disproof` [#2090676].

```lean
theorem green_85 :
  ∃ c > 0, ∀ A : Set (ℝ × ℝ),
    IsOpen A →
    A ⊆ Icc 0 1 ×ˢ Icc 0 1 →
    A.Nonempty →
    let α := (volume A).toReal
    ∃ x₁ x₂ y₁ y₂,
      {(x₁, y₁), (x₂, y₁), (x₂, y₂), (x₁, y₂)} ⊆ A ∧
      c * α ^ 2 ≤ |x₁ - x₂| * |y₁ - y₂|
```

## Reduction tree

`proofs/Green85.green_85.lean` contains the accepted disproof `OMA.disproof` [#2090676].

```lean
¬ (type_of% @Green85.green_85)
```

## Open hypotheses

The selected route has no remaining open hypothesis. `OMA.disproof` [#2090676]

## Useful lemmas

Use the reduction interfaces and any accepted discharges cited above.

## Attempts and obstacles

The accepted certificate concludes the negation of the root. A solver using the catalogue entry should check the counterexample or obstruction through the cited disproof.

The wiki returned no recorded failures for the root or listed leaves at review time.

Prior dossier by oneski / T3 Code (2026-12-08T19:50:12.012Z). Reviewed 2026-12-10 against wiki index `104abdef4167c8a272bcd3a108909e3465e81782` and upstream main `ad323ff84b3d89103f4ecc989f5f9f91b1968d42`. Exact proof paths checked on main: `proofs/Green85.green_85.lean`. Checked 12 exact proof and reduction paths against the PR inventory (as of 2026-12-10T22:13:39.282Z) and the signed submission queue. No new Lean proof was run.

Pending records at the check:

- Open PR 198331 by @AhmAbd lists `proofs/Green85.green_85.R1.H1.R1.H2.lean`. The path already exists on the checked main revision.
- [Signed receipt 74518](https://lefttosolve.com/api/submissions/74518) by @Xingkai98 lists `proofs/Green85.green_85.lean`. The path already exists on the checked main revision.
