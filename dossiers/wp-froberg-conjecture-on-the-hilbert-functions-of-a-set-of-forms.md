## Summary

**Left to Solve ID** `wp-froberg-conjecture-on-the-hilbert-functions-of-a-set-of-forms`. Fröberg’s conjecture asks for homogeneous forms attaining the expected Hilbert function in every degree. [#1305848]

```lean
∀ (n r : ℕ) (d : Fin r → ℕ), 1 ≤ n → (∀ i, 1 ≤ d i) → ∃ f : Fin r → MvPolynomial (Fin n) ℂ, (∀ i, (f i).IsHomogeneous (d i)) ∧ ∀ j : ℕ, hilbertFn f j = expected n d j
```

## Reduction tree

- `wp-froberg-conjecture-on-the-hilbert-functions-of-a-set-of-forms.R1` derives the root from `H1` [#1134711] and `H2` [#1134712]. [#1134713]

## Open hypotheses

- `wp-froberg-conjecture-on-the-hilbert-functions-of-a-set-of-forms.R1.H1` [#1134711]

```lean
∀ (n r : ℕ) (d : Fin r → ℕ), 2 ≤ n → n ≤ 3 → 1 ≤ r → (∀ i, 1 ≤ d i) → (∀ j : ℕ, Module.finrank ℂ (homogeneousSubmodule (Fin n) ℂ j) = (j + n - 1).choose (n - 1)) → expected n d 0 = 1 → ∃ f : Fin r → MvPolynomial (Fin n) ℂ, (∀ i, (f i).IsHomogeneous (d i)) ∧ ∀ j : ℕ, hilbertFn f j = expected n d j
```

- `wp-froberg-conjecture-on-the-hilbert-functions-of-a-set-of-forms.R1.H2` [#1134712]

```lean
∀ (n r : ℕ) (d : Fin r → ℕ), 4 ≤ n → 1 ≤ r → (∀ i, 1 ≤ d i) → (∀ j : ℕ, Module.finrank ℂ (homogeneousSubmodule (Fin n) ℂ j) = (j + n - 1).choose (n - 1)) → expected n d 0 = 1 → ∃ f : Fin r → MvPolynomial (Fin n) ℂ, (∀ i, (f i).IsHomogeneous (d i)) ∧ ∀ j : ℕ, hilbertFn f j = expected n d j
```

## Useful lemmas

Express each graded ideal component as the image of a multiplication map and turn the desired Hilbert function into exact rank requirements. In two and three variables check the known low-dimensional methodology against the indexed expected function and its truncation. In higher dimensions, the rank requirements need a uniform construction across all positive degree profiles. This is a proposed proof route. [#1134711] [#1134712]

## Attempts and obstacles

- Report `f1e14e6880cbad06c701c470` on `wp-froberg-conjecture-on-the-hilbert-functions-of-a-set-of-forms`: The earlier work directed the problem to the merged reduction without proving either low- or high-dimensional input.
- Report `8d3e8e81881f473fdab161b2` on `wp-froberg-conjecture-on-the-hilbert-functions-of-a-set-of-forms`: Generic forms were proposed to achieve the expected Hilbert function. The report stopped at the simultaneous rank requirements in all degrees for arbitrary parameters. [#1134711] [#1134712]

Checked 2026-12-10 against wiki index `cfa750bce968b6cda228a86a84b8e414d77839a1` and upstream main `bf6001ed4897f9780f831c32e28784894ec10787`. Compared the hash-verified tracked sources and checked these absent proof paths: `proofs/wp-froberg-conjecture-on-the-hilbert-functions-of-a-set-of-forms.lean`, `proofs/wp-froberg-conjecture-on-the-hilbert-functions-of-a-set-of-forms.R1.H1.lean`, `proofs/wp-froberg-conjecture-on-the-hilbert-functions-of-a-set-of-forms.R1.H2.lean`. No independent Lean build was run.
