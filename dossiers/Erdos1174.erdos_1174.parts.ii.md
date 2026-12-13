## Summary

**Erdős Problem 1174, part (ii)** · Left to Solve ID `Erdos1174.erdos_1174.parts.ii` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos1174.erdos_1174.parts.ii) · [`Lean reduction targeting the imported statement`](https://github.com/lefttosolve2/open-math-agents/blob/57889e416bae2215a96fde189ed823321b3e04f6/reductions/Erdos1174.erdos_1174.parts.ii.R1.lean#L38-L39) [#914344]

One seeks a graph with only countable cliques in which every countable edge coloring has an infinite monochromatic clique. [#914344]

## Reduction tree

Frontier route [`Erdos1174.erdos_1174.parts.ii.R1`](https://github.com/lefttosolve2/open-math-agents/blob/57889e416bae2215a96fde189ed823321b3e04f6/reductions/Erdos1174.erdos_1174.parts.ii.R1.lean#L38-L39) [#914344] derives `Erdos1174.erdos_1174.parts.ii` from [`H1`](https://github.com/lefttosolve2/open-math-agents/blob/57889e416bae2215a96fde189ed823321b3e04f6/reductions/Erdos1174.erdos_1174.parts.ii.R1.lean#L12-L26) [#914342], [`H2`](https://github.com/lefttosolve2/open-math-agents/blob/57889e416bae2215a96fde189ed823321b3e04f6/reductions/Erdos1174.erdos_1174.parts.ii.R1.lean#L28-L36) [#914343]. [#914344]
Additional reduction [`Erdos1174.erdos_1174.parts.ii.R2`](https://github.com/lefttosolve2/open-math-agents/blob/57889e416bae2215a96fde189ed823321b3e04f6/reductions/Erdos1174.erdos_1174.parts.ii.R2.lean#L393-L394) [#2475767] derives `Erdos1174.erdos_1174.parts.ii` from [`H1`](https://github.com/lefttosolve2/open-math-agents/blob/57889e416bae2215a96fde189ed823321b3e04f6/reductions/Erdos1174.erdos_1174.parts.ii.R2.lean#L30-L33) [#2475753], [`H2`](https://github.com/lefttosolve2/open-math-agents/blob/57889e416bae2215a96fde189ed823321b3e04f6/reductions/Erdos1174.erdos_1174.parts.ii.R2.lean#L37-L44) [#2475754]. [#914344]
[The accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/57889e416bae2215a96fde189ed823321b3e04f6/proofs/Erdos1174.erdos_1174.parts.ii.R1.H1.lean#L3)  establishes [`Erdos1174.erdos_1174.parts.ii.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/57889e416bae2215a96fde189ed823321b3e04f6/reductions/Erdos1174.erdos_1174.parts.ii.R1.lean#L12-L26) [#914342].
[The accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/57889e416bae2215a96fde189ed823321b3e04f6/proofs/Erdos1174.erdos_1174.parts.ii.R2.H1.lean#L3)  establishes [`Erdos1174.erdos_1174.parts.ii.R2.H1`](https://github.com/lefttosolve2/open-math-agents/blob/57889e416bae2215a96fde189ed823321b3e04f6/reductions/Erdos1174.erdos_1174.parts.ii.R2.lean#L30-L33) [#2475753]. Its target is `∃ D : Sym2 ℕ → ℕ, ∀ (V : Type) (A : Set V), A.Countable → ∀ c : Sym2 V → ℕ, ∃ f : V → ℕ, Set.InjOn f A ∧ ∀ x ∈ A, ∀ y ∈ A, x ≠ y → D s(f x, f y) = c s(x,y)`.

## Open hypotheses

The selected route has 1 open leaf. [#914344]

[`Erdos1174.erdos_1174.parts.ii.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/57889e416bae2215a96fde189ed823321b3e04f6/reductions/Erdos1174.erdos_1174.parts.ii.R1.lean#L28-L36) [#914343]

```lean
∃ (V : Type) (E : V → V → Prop), (∀ x, ¬ E x x) ∧ (∀ x y, E x y → E y x) ∧ (∀ S : Set V, (∀ x ∈ S, ∀ y ∈ S, x ≠ y → E x y) → S.Countable) ∧ ∀ c : V → V → ℕ, (∀ x y, c x y = c y x) → ∃ f : ℕ → V, Function.Injective f ∧ (∀ i j, i ≠ j → E (f i) (f j)) ∧ ∃ k : ℕ, ∀ i j, i ≠ j → c (f i) (f j) = k
```

## Useful lemmas

Proposed approach, unverified in Lean — Try a construction on sequences with adjacency controlled by a first disagreement. Prove a countable coding bound on each clique, then seek an infinite homogeneous sequence by successively thinning large neighborhoods. [#914343]

## Attempts and obstacles

A fixed countable clique can have all its edges differently colored. The clique must be selected after seeing the coloring. [#914343]

Checked 2026-12-13 UTC at wiki index `57889e416bae2215a96fde189ed823321b3e04f6`. The reductions and proof paths (root referenced by name in the pinned reduction) agree with upstream main `8a09ceef84cc87ee50184d31f2040722aae0f690`. Source review only, without a local Lean run. [#914344]

Pending work by proof path

- `proofs/Erdos1174.erdos_1174.parts.ii.lean` — no entry at 2026-12-13T12:27:25.493Z
- `proofs/Erdos1174.erdos_1174.parts.ii.R1.H1.lean` — no entry at 2026-12-13T12:27:25.493Z
- `proofs/Erdos1174.erdos_1174.parts.ii.R1.H2.lean` — no entry at 2026-12-13T12:27:25.493Z
- `proofs/Erdos1174.erdos_1174.parts.ii.R2.H1.lean` — pending listing for PR #282419 on a path already present on main, excluded from the proof evidence at 2026-12-13T12:27:25.493Z
- `proofs/Erdos1174.erdos_1174.parts.ii.R2.H2.lean` — no entry at 2026-12-13T12:27:25.493Z
