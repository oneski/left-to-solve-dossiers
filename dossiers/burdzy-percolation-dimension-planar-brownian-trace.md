# Percolation dimension of the planar Brownian trace

**Left to Solve ID** `burdzy-percolation-dimension-planar-brownian-trace`

The problem concerns the percolation dimension of a planar Brownian trace. The remaining route asks for positive probability of a specified arc event at every dyadic scale. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/statements/burdzy-percolation-dimension-planar-brownian-trace.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/burdzy-percolation-dimension-planar-brownian-trace)

## Reduction and accepted work

The selected route reduces the root to the displayed remaining inputs; accepted siblings supply only their own hypotheses, not the unbounded assertions below. [R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/burdzy-percolation-dimension-planar-brownian-trace.R1.lean)

Accepted proof files on this route include [R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/burdzy-percolation-dimension-planar-brownian-trace.R1.H1.lean).

## Remaining Lean goal

- `burdzy-percolation-dimension-planar-brownian-trace.R1.H2` · [Lean declaration 959150](https://wiki.lefttosolve.com/api/decl/959150).

```lean
∀ (Ω : Type) [MeasurableSpace Ω] (P : Measure Ω) [IsProbabilityMeasure P] (X Y : ℝ≥0 → Ω → ℝ), IsBrownianReal X P → IsBrownianReal Y P → IndepFun (fun ω t => X t ω) (fun ω t => Y t ω) P → ∀ n : ℕ, (P.map (fun ω (t : RationalTimes) => (X (evalTime t) ω, Y (evalTime t) ω))) (arcEvent (1 + (1/2 : ℝ≥0∞)^n)) ≠ 0
```

## Proof lead

First unfold arcEvent and evalTime in the pinned declaration. Construct a finite corridor event of positive Wiener measure forcing the required rational-time arc property at scale 1+2⁻ⁿ, then bridge continuity of Brownian sample paths to the countable-coordinate pushforward. Independence of the two coordinate processes must be used at path level. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80`. The wiki reported no existing dossier. Upstream revision `d7700836f6df0023beff5a609bf4f23ca80e080d` has no file at `proofs/burdzy-percolation-dimension-planar-brownian-trace.lean`, `proofs/burdzy-percolation-dimension-planar-brownian-trace.R1.H2.lean`. The checks cover the indexed declarations and exact proof paths. [Frontier](https://wiki.lefttosolve.com/api/frontier/burdzy-percolation-dimension-planar-brownian-trace)
