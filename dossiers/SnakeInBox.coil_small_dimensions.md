# Snake in the box — coil small dimensions

**Left to Solve ID** `SnakeInBox.coil_small_dimensions`

Upper bounds for induced cycles in the seven- and eight-dimensional hypercubes remain in a finite classification route. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/SnakeInTheBox.lean#L134) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/SnakeInBox.coil_small_dimensions)

## Reduction and accepted work

The frontier combines the following conditional reductions. [R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/SnakeInBox.coil_small_dimensions.R1.lean) → [R1.H3.R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/SnakeInBox.coil_small_dimensions.R1.H3.R1.lean)

Accepted proof files on this route include [R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/SnakeInBox.coil_small_dimensions.R1.H1.lean), [R1.H2](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/SnakeInBox.coil_small_dimensions.R1.H2.lean), [R1.H3.R1.H2](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/SnakeInBox.coil_small_dimensions.R1.H3.R1.H2.lean).

## Remaining Lean goal

- `SnakeInBox.coil_small_dimensions.R1.H3.R1.H1` · [Lean declaration 948138](https://wiki.lefttosolve.com/api/decl/948138).
- `SnakeInBox.coil_small_dimensions.R1.H4` · [Lean declaration 948161](https://wiki.lefttosolve.com/api/decl/948161).

```lean
SnakeInBox.LongestCoilInTheBox 8 <= 96
```

## Proof lead

For the six-bit E,O lemma, enumerate degree-two bipartite configurations modulo cube symmetries and certify that every nonlisted E admits the specified cut A with fewer than two crossing O vertices. The second leaf independently needs an upper bound 96 in dimension eight, likely through a checked branch-and-bound certificate. Explicitly preserve the listed exceptional masks and distinguish a cycle construction from an upper-bound proof. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80`. The wiki reported no existing dossier. Upstream revision `d7700836f6df0023beff5a609bf4f23ca80e080d` has no file at `proofs/SnakeInBox.coil_small_dimensions.lean`, `proofs/SnakeInBox.coil_small_dimensions.R1.H3.R1.H1.lean`, `proofs/SnakeInBox.coil_small_dimensions.R1.H4.lean`. The checks cover the indexed declarations and exact proof paths. [Frontier](https://wiki.lefttosolve.com/api/frontier/SnakeInBox.coil_small_dimensions)
