# Categorical: categoricity of the class of atomic models in every `ℵ_n`

**Left to Solve ID** `wp-categorical`

## Summary

The question: if the class of atomic models of a complete first order theory is categorical in
`ℵ_n` (for every `n < ω`), is it categorical in every cardinal? It is stated in its expected
positive form; a disproof answers it negatively.

Formalization notes

* As in the cited sources (Baldwin, Ch. on atomic classes; Shelah), the language is countable:
`L.card ≤ ℵ₀`. The theory `T` is complete in Mathlib's sense (`Theory.IsComplete`).
* A model `M` of `T` is *atomic* if every finite tuple `a` of `M` realizes a principal
(isolated) type: some formula `φ(x̄)` holds of `a` and implies in `M` every formula `ψ(x̄)` that
holds of `a`. Since `T` is complete and `M ⊨ T`, "`M ⊨ ∀ x̄, φ → ψ`" is equivalent to
"`T ⊢ ∀ x̄, φ → ψ`", so this is the usual definition of isolation over `T`.
* As in the sources (and in `OMA.S_wp_aec`), a class is *categorical in `κ`* if it has, up to
isomorphism, exactly one model of cardinality `κ` (in particular at least one).
* "Categorical in the `ℵ_n`" is read, as in the sources, as categorical in `ℵ_n` for every
natural number `n`. "Every cardinal" means every infinite cardinal: an atomic model of a theory
with infinite models is infinite, and the question is about infinite models only.
* The language, the structures and the cardinals live in a fixed universe `w`.

[Wiki problem](https://wiki.lefttosolve.com/problem/wp-categorical) · [Pinned Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/e60c9d82eabedc3729259f45cccb2a38a0ab94a3/statements/wp-categorical.lean).

## Reduction tree

The inspected wiki record is statement-only: its sole file is `statements/wp-categorical.lean`, and progress reports one open theorem, zero solved goals, and `closed: false`. The route is therefore the root `wp-categorical` itself, not a reduction with discharged hypotheses. No accepted proof or reduction is listed for this problem. The open root is [#1219171]. Its indexed copy count is 1; no proved duplicate is listed in this problem record.

## Open hypotheses

Exact open node: `wp-categorical`. Declaration: `OMA.S_wp_categorical.main` [#1219171] ([indexed source](https://github.com/lefttosolve2/open-math-agents/blob/305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94/statements/wp-categorical.lean#L54-L58)). The complete indexed signature is:

```lean
∀ (L : FirstOrder.Language.{w, w}) (T : L.Theory), L.card ≤ ℵ₀ → T.IsComplete → (∀ n : ℕ, AtomicCategorical T (ℵ_ n)) → ∀ κ : Cardinal.{w}, ℵ₀ ≤ κ → AtomicCategorical T κ
```

Names in this signature must be resolved in the statement's namespace and imports, including its local definitions; similarly named sequences in another statement are not interchangeable. The pinned file gives the full elaboration context. This is an open proposition, not an available theorem.

## Useful lemmas

- `OMA.S_wp_categorical.IsAtomicModel` [#1219169] is a definition, not a proved lemma. `M` is an atomic structure: every finite tuple of `M` realizes an isolated type, i.e. some
formula `φ` true of the tuple implies (in `M`) every formula true of the tuple.
- `OMA.S_wp_categorical.AtomicCategorical` [#1219170] is a definition, not a proved lemma. The class of atomic models of `T` is categorical in `κ`: it has a model of cardinality `κ`,
and any two of its models of cardinality `κ` are isomorphic.

Proposed proof lead (unverified): First bridge IsAtomicModel to isolation of complete finite types over T, using completeness to turn truth in a model into a consequence of T. Then isolate a categoricity transfer theorem for atomic classes; categoricity at the finite alephs alone does not supply a proved transfer to arbitrary cardinals.

No reusable OMA.solution is proposed or claimed checked here. The statement-only record supplies no accepted solution to compare against this exact root. No Lean proof or numerical experiment was run for this dossier.

## Attempts and obstacles

The read-only failure endpoint returned an empty items list. No recorded failed attempt was available; this is not evidence that the problem is easy or that no attempt has occurred.

The proposed route above remains a mathematical/formalization task; it has not been compiled or validated by the official Lean proof checker. The open statement itself cannot be used to fill its missing steps.

### Verification

Checked 2026-12-08. Wiki index commit: `305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94` (index build `2026-12-08T22:05:03.816Z`). Pinned upstream main revision: `e60c9d82eabedc3729259f45cccb2a38a0ab94a3`. The local bytes of `statements/wp-categorical.lean` were Git-blob hash checked against `upstream-statements.json`: `baebc7bbcf9addf3e4f8acefc8e5d7526dfc36e4`. The complete pinned proof and reduction trees have no files for this root or descendants; in particular there is no `proofs/wp-categorical.lean`; root and leaf are the same path for this direct target. The problem endpoint lists no additional problem files. The dossier endpoint returned “no dossier for this problem yet”, and the local destination was absent before writing. These checks establish absence in those inspected sources, not a global search of pending work. Pending submissions, desk availability, and alternative proofs were not checked. Only read-only problem, dossier, and failure lookups were used; no wiki submission was made.
