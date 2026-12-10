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

[Wiki problem](https://wiki.lefttosolve.com/problem/wp-categorical) · [Pinned Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/cbca7557de8ea4239ee3de83b0393f888fadec57/statements/wp-categorical.lean#L54-L58)

## Reduction tree

The indexed route is the root `wp-categorical`. The indexed and upstream trees contain the same statement file and no proof or reduction for this root.

## Open hypotheses

- `wp-categorical`, `OMA.S_wp_categorical.main` [#1305465], is open.

```lean
∀ (L : FirstOrder.Language.{w, w}) (T : L.Theory), L.card ≤ ℵ₀ → T.IsComplete → (∀ n : ℕ, AtomicCategorical T (ℵ_ n)) → ∀ κ : Cardinal.{w}, ℵ₀ ≤ κ → AtomicCategorical T κ
```

## Useful lemmas

- `OMA.S_wp_categorical.IsAtomicModel` [#1305463]
- `OMA.S_wp_categorical.AtomicCategorical` [#1305464]

## Attempts and obstacles

The reports distinguish the ZFC target from transfers requiring additional set-theoretic hypotheses. The history does not provide an unconditional transfer to every infinite cardinal. [Indexed failure history](https://wiki.lefttosolve.com/api/failures?target=wp-categorical)

**Proof lead.** Match the definitions of atomic model and atomic categoricity to a candidate transfer theorem. State any extra hypothesis explicitly and identify where it is needed in the proof.

### Verification

Checked 2026-12-10 UTC against wiki index `cbca7557de8ea4239ee3de83b0393f888fadec57` and upstream `main` `cbca7557de8ea4239ee3de83b0393f888fadec57`. The pinned statement and upstream statement match by Git blob ID. The exact paths checked for pending work were `proofs/wp-categorical.lean`, `reductions/wp-categorical.R1.lean`, `reductions/wp-categorical.R2.lean`, `reductions/wp-categorical.R3.lean`, `reductions/wp-categorical.R4.lean`, `statements/wp-categorical.lean`. The pending API returned no matches for those paths.
