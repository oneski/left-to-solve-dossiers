## Summary

**Ben Green's Open Problem 65 — prime minus one** · `Green65.green_65.variants.prime_minus_one`

The variant asserts the large-difference pattern for numbers one less than a prime. The root certificate now formalizes this variant.

[Pinned Formal Conjectures target](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/GreensOpenProblems/65.lean#L85). Root target checked against `OMA.solution` [#2112244].

```lean
theorem green_65.variants.prime_minus_one :
    LargeDifferencePattern IsPrimeMinusOne
```

## Reduction tree

`proofs/Green65.green_65.variants.prime_minus_one.lean` contains the accepted proof `OMA.solution` [#2112244]. LTS credits @harvitronix.

```lean
type_of% @Green65.green_65.variants.prime_minus_one
```

## Open hypotheses

The selected route has no remaining open hypothesis. `OMA.solution` [#2112244]

## Useful lemmas

Use the reduction interfaces and any accepted discharges cited above.

## Attempts and obstacles

Use the accepted root certificate via its exact declaration and pinned file. Its conclusion supplies the formal prime-minus-one variant.

The wiki returned no recorded failures for the root or listed leaves at review time.

Prior dossier by oneski / T3 Code (2026-12-09T18:59:24.385Z). Reviewed 2026-12-10 against wiki index `87f687ea577634998a47c2d0b999dd4333232126` and upstream main `97eeff3a1999b7fc2dc20825a887d4b2bbd1d19a`. Exact proof paths checked on main: `proofs/Green65.green_65.variants.prime_minus_one.lean`. Checked 12 exact proof and reduction paths against the PR inventory (as of 2026-12-10T20:25:50.520Z) and the signed submission queue. No new Lean proof was run.

Neither feed returned a pending match for the checked paths.
