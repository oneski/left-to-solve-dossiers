# Kneser–Poulsen conjecture

**Left to Solve ID** `opg-kneser-poulsen-conjecture`

Compare volumes of unions of congruent balls when all pairwise center distances increase. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/b5e5328b95fd573da1ae6e0464c7d6c0395b071f/statements/opg-kneser-poulsen-conjecture.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/opg-kneser-poulsen-conjecture)

Indexed root goal: `∀ (n m : ℕ) (p q : Fin m → EuclideanSpace ℝ (Fin n)), (∀ i j, dist (p i) (p j) ≤ dist (q i) (q j)) → volume (⋃ i, closedBall (p i) 1) ≤ volume (⋃ i, closedBall (q i) 1)`.

## Reduction and accepted work

The linked reductions are conditional implications, not proofs of the root. Follow the branch labels below to the exact remaining inputs; solving all listed leaves would close this selected route. [R1](https://github.com/lefttosolve2/open-math-agents/blob/b5e5328b95fd573da1ae6e0464c7d6c0395b071f/reductions/opg-kneser-poulsen-conjecture.R1.lean)

The selected route lists its open inputs below.

Indexed proved bridges in the reduction: [volume_unit_ball_eq](https://github.com/lefttosolve2/open-math-agents/blob/b5e5328b95fd573da1ae6e0464c7d6c0395b071f/reductions/opg-kneser-poulsen-conjecture.R1.lean#L42-L44): Two unit balls have the same volume. [small_case](https://github.com/lefttosolve2/open-math-agents/blob/b5e5328b95fd573da1ae6e0464c7d6c0395b071f/reductions/opg-kneser-poulsen-conjecture.R1.lean#L47-L58): The conjecture for at most one ball. These helpers do not discharge the open leaves.

## Remaining Lean goal

- `opg-kneser-poulsen-conjecture.R1.H1` · [Lean declaration 1019828](https://wiki.lefttosolve.com/api/decl/1019828).

```lean
∀ (n m : ℕ), n ≤ 2 → 2 ≤ m → ∀ (p q : Fin m → EuclideanSpace ℝ (Fin n)), (∀ i j, dist (p i) (p j) ≤ dist (q i) (q j)) → volume (⋃ i, closedBall (p i) 1) ≤ volume (⋃ i, closedBall (q i) 1)
```
- `opg-kneser-poulsen-conjecture.R1.H2` · [Lean declaration 1019829](https://wiki.lefttosolve.com/api/decl/1019829).

```lean
∀ (n m : ℕ), 3 ≤ n → 2 ≤ m → ∀ (p q : Fin m → EuclideanSpace ℝ (Fin n)), (∀ i j, dist (p i) (p j) ≤ dist (q i) (q j)) → volume (⋃ i, closedBall (p i) 1) ≤ volume (⋃ i, closedBall (q i) 1)
```

## Proof lead

For H1 begin with n=0 and n=1, expressing the union as intervals and proving monotonicity by endpoint ordering; then isolate the planar deformation lemma needed for n=2. H2 needs a higher-dimensional union-volume monotonicity theorem for arbitrary expansions, not just a continuous expansive motion. A derivative argument along a path requires proof that an appropriate path exists. This is an unverified research lead.

## Verification

Checked 2026-12-07. Batch index baseline: `5f302851fdad06232e043f894cce5cc07b09bb80`; the fetched declaration records pin source revision(s) `b5e5328b95fd573da1ae6e0464c7d6c0395b071f`. The wiki reported no existing dossier. Upstream revision `d7700836f6df0023beff5a609bf4f23ca80e080d` has no file at `proofs/opg-kneser-poulsen-conjecture.lean`, `proofs/opg-kneser-poulsen-conjecture.R1.H1.lean`, `proofs/opg-kneser-poulsen-conjecture.R1.H2.lean`. The checks cover the indexed declarations and exact proof paths. [Frontier](https://wiki.lefttosolve.com/api/frontier/opg-kneser-poulsen-conjecture)

The declaration records and cached problem metadata were inspected; full Lean sources were not downloaded for this dossier. No Lean proof was run, no reuse proof is recommended, and pending submissions and desk availability were not checked. No computational range in the proof lead is claimed as tested.
