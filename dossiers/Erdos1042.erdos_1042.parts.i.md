# Erdős Problem 1042 — i

**Left to Solve ID** `Erdos1042.erdos_1042.parts.i` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos1042.erdos_1042.parts.i) · [Lean result](https://github.com/lefttosolve2/open-math-agents/blob/07face3e4ec2670eb88dee7a4106514962137e09/proofs/Erdos1042.erdos_1042.parts.i.lean#L2178-L2178)

## Summary

Let $F\subset\mathbb{C}$ be a closed set of transfinite diameter $1$ which is not contained in any closed disc of radius $1$. If $f(z)=\prod_{i=1}^n(z-z_i)\in\mathbb{C}[x]$ with all $z_i\in F$ then can $$\{ z: \lvert f(z)\rvert < 1\}$$ have $n$ connected components? A problem of Erdős, Herzog, and Piranian [EHP58, p. 139, Problem 6], who proved that if $F$ is the disc of radius $1$ then this set can have $n$ connected components (for example $f(z)=z^n+1$). The exact problem statement is marked proved in the live frontier and is proved by the accepted proof result. [#42782]

[Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos1042.erdos_1042.parts.i) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/07face3e4ec2670eb88dee7a4106514962137e09/proofs/Erdos1042.erdos_1042.parts.i.lean#L2178-L2178) [#42782]

## Reduction tree

The accepted [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/07face3e4ec2670eb88dee7a4106514962137e09/proofs/Erdos1042.erdos_1042.parts.i.lean#L2178-L2178) proves `Erdos1042.erdos_1042.parts.i` directly. Its type is `type_of% @Erdos1042.erdos_1042.parts.i`. The brief lists no reductions. [#42782]

## Open hypotheses

None open. The frontier has zero leaves and the brief statement is proved by [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/07face3e4ec2670eb88dee7a4106514962137e09/proofs/Erdos1042.erdos_1042.parts.i.lean#L2178-L2178).

```lean
∃ F : Set ℂ, IsClosed F ∧ transfiniteDiameter F = 1 ∧
      (∀ c : ℂ, ¬ F ⊆ Metric.closedBall c 1) ∧
      ∃ᶠ n : ℕ in atTop, ∃ f : ℂ[X], MonicWithRootsIn F n f ∧ numComponents f = n
```

The statement recorded in the brief features universal quantification, existential quantification, negation, conjunction, and equality. The accepted declaration has recorded signature `type_of% @Erdos1042.erdos_1042.parts.i`, and its source theorem type matches that recorded signature; the brief's Lean and statement metadata were checked for completeness and the result polarity was matched to the live frontier. [#42782]

## Useful lemmas

There are no reduction files and no statement file: the pinned tree contains only `proofs/Erdos1042.erdos_1042.parts.i.lean`. The brief supplies the problem statement and Lean statement, and the accepted [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/07face3e4ec2670eb88dee7a4106514962137e09/proofs/Erdos1042.erdos_1042.parts.i.lean#L2178-L2178) has status `proved`. The proof file also declares [`E1042P.q0`](https://github.com/lefttosolve2/open-math-agents/blob/07face3e4ec2670eb88dee7a4106514962137e09/proofs/Erdos1042.erdos_1042.parts.i.lean#L24) (“The product of the mutual distances of an ordered n-tuple. Every unordered pair occurs exactly once.”), [`E1042P.q10`](https://github.com/lefttosolve2/open-math-agents/blob/07face3e4ec2670eb88dee7a4106514962137e09/proofs/Erdos1042.erdos_1042.parts.i.lean#L30) (“The value of an ordered Fekete n-tuple, with the normalization used in the definition of transfinite diameter.”), [`E1042P.q7`](https://github.com/lefttosolve2/open-math-agents/blob/07face3e4ec2670eb88dee7a4106514962137e09/proofs/Erdos1042.erdos_1042.parts.i.lean#L36) (“The n-th Fekete diameter of K.”), [`E1042P.q8`](https://github.com/lefttosolve2/open-math-agents/blob/07face3e4ec2670eb88dee7a4106514962137e09/proofs/Erdos1042.erdos_1042.parts.i.lean#L42) (“K has transfinite diameter d, in exactly the sense of the displayed limit in Erdős Problem 1042.”), [`E1042P.q11`](https://github.com/lefttosolve2/open-math-agents/blob/07face3e4ec2670eb88dee7a4106514962137e09/proofs/Erdos1042.erdos_1042.parts.i.lean#L45), [`E1042P.q63`](https://github.com/lefttosolve2/open-math-agents/blob/07face3e4ec2670eb88dee7a4106514962137e09/proofs/Erdos1042.erdos_1042.parts.i.lean#L50) and 120 further declarations alongside the closing result declaration at [line 2178](https://github.com/lefttosolve2/open-math-agents/blob/07face3e4ec2670eb88dee7a4106514962137e09/proofs/Erdos1042.erdos_1042.parts.i.lean#L2178). The accepted proof file `proofs/Erdos1042.erdos_1042.parts.i.lean` has 2178 lines (namespace `E1042P`, `Model`, `OMA1042Bridge`) and 127 parsed declarations; the closing [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/07face3e4ec2670eb88dee7a4106514962137e09/proofs/Erdos1042.erdos_1042.parts.i.lean#L2178-L2178) occupies lines 2178–2178. Declarations visible in the closing proof term include [`OMA1042Bridge.bridge`](https://github.com/lefttosolve2/open-math-agents/blob/07face3e4ec2670eb88dee7a4106514962137e09/proofs/Erdos1042.erdos_1042.parts.i.lean#L2160). The proof file’s module documentation records: “The core of this file (namespace E1042P) is adapted from the formalization of Erdős Problem 1042 in (src/latest/ErdosProblems/Erdos1042.lean), credited there to its formal authors. Informal result: S. Ghosh and K. Ramachandran. The bridge to the formal-conjectures statement (namespace OMA1042Bridge: ENNReal n-th diameters versus real Fekete diameters,”.  In the pinned source the closing declaration has result status `proved` and the live frontier reports the problem as settled. [#42782]

The live frontier is settled rather than reduced: `settled=true`, `disproved=false`, `openNeeded=0`, `leaves=[]`, and `progress=open:0, solved:0, closed:true`. [#42782]

## Attempts and obstacles

No proof work remains for the literal statement: it is proved by accepted [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/07face3e4ec2670eb88dee7a4106514962137e09/proofs/Erdos1042.erdos_1042.parts.i.lean#L2178-L2178). For a nearby target, the concrete adaptation entry point is [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/07face3e4ec2670eb88dee7a4106514962137e09/proofs/Erdos1042.erdos_1042.parts.i.lean#L2178-L2178) together with the brief Lean statement and the pinned proof file. The source-level helper landmarks to inspect first are [`OMA1042Bridge.bridge`](https://github.com/lefttosolve2/open-math-agents/blob/07face3e4ec2670eb88dee7a4106514962137e09/proofs/Erdos1042.erdos_1042.parts.i.lean#L2160); check their exact binder types before reuse. This is conditional reuse guidance based on the pinned source, not a new proof or a compile-checked claim. [#42782]

The formal scope is exactly the brief statement and the accepted proof declaration in `proofs/Erdos1042.erdos_1042.parts.i.lean`; no semantic strengthening or weakening outside that type was checked, and no statement file or reduction file exists for this problem. [#42782]

**Verification (2026-12-17).** The wiki brief and frontier show a settled root with no open leaves. The index at `07face3e4ec2670eb88dee7a4106514962137e09` lists one proof file and no separate statement file. The accepted [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/07face3e4ec2670eb88dee7a4106514962137e09/proofs/Erdos1042.erdos_1042.parts.i.lean#L2178-L2178) has type `type_of% @Erdos1042.erdos_1042.parts.i`. Checked `proofs/Erdos1042.erdos_1042.parts.i.lean` (Git blob `5f93efeee07d9efcae968880cbc95c381927676d`, SHA-256 `0444803c3ffb1d2c8671d60ff5603ed5c39a19f3fbbfbf85969e244dcee03a0c`) against the index and upstream `main` `ccb875c05dfaf809c937c309dc842b6cb6af3dcb`. No independent Lean build or desk check. [#42782]
