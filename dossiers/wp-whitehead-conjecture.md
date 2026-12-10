## Summary

**Left to Solve ID** `wp-whitehead-conjecture`. The conjecture asks whether connected subcomplexes of an aspherical two-dimensional CW complex are aspherical. [#1306957]

```lean
∀ (X : Type) [TopologicalSpace X] [T2Space X] (C : Set X) [CWComplex C], (skeleton C 2 : Set X) = C → (∀ n ≥ 2, ∀ x : C, Subsingleton (π_ n C x)) → ∀ E : Subcomplex C, IsConnected (E : Set X) → ∀ n ≥ 2, ∀ x : (E : Set X), Subsingleton (π_ n (E : Set X) x)
```

## Reduction tree

- `wp-whitehead-conjecture.R1` derives the root from `H1` [#1136184] and `H2` [#1136185]. [#1136186]
- The accepted `OMA.solution` for `wp-whitehead-conjecture.R1.H1` in `proofs/wp-whitehead-conjecture.R1.H1.lean` has type `OMA.R_wp_whitehead_conjecture_R1.H1`. [#1136184]

## Open hypotheses

- `wp-whitehead-conjecture.R1.H2` [#1136185]

```lean
∀ (X : Type) [TopologicalSpace X] [T2Space X] (C : Set X) [CWComplex C], Nontrivial (cell C 2) → (skeleton C 2 : Set X) = C → (∀ n ≥ 2, ∀ x : C, Subsingleton (π_ n C x)) → ∀ E : Subcomplex C, (E : Set X) ≠ C → ¬ ((E : Set X) ⊆ (skeleton C 0 : Set X)) → IsConnected (E : Set X) → ∀ n ≥ 2, ∀ x : (E : Set X), Subsingleton (π_ n (E : Set X) x)
```

## Useful lemmas

For a proper connected subcomplex with positive-dimensional cells, lift a higher sphere to a component of its preimage in the universal cover. A null-homotopy in the ambient cover has to be replaced by one staying in the lifted subcomplex. Seek a relative cellular lemma with that exact conclusion. This is a proposed proof route. [#1136185]

## Attempts and obstacles

- Report `8346892b2bc745273e55f07f` on `wp-whitehead-conjecture`: The report points to the residual subcomplex case after the root reduction.
- Report `d6090e71d7a20bf915fada82` on `wp-whitehead-conjecture`: The re-triage records finite-support and retraction arguments for partial cases. They do not yield asphericity for arbitrary proper connected subcomplexes.
- Report `3e1be29fc6795e70a1530c11` on `wp-whitehead-conjecture`: The direct check confirmed the 2-dimensional CW and higher homotopy conventions. It found no way to constrain ambient null-homotopies to the selected subcomplex. [#1136185]

Checked 2026-12-10 against wiki index `cfa750bce968b6cda228a86a84b8e414d77839a1` and upstream main `bf6001ed4897f9780f831c32e28784894ec10787`. Compared the hash-verified tracked sources and checked these absent proof paths: `proofs/wp-whitehead-conjecture.lean`, `proofs/wp-whitehead-conjecture.R1.H2.lean`. No independent Lean build was run.
