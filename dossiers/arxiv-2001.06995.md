# Novák: symmetric disjoint transversal for cyclic Steiner triple systems

**Left to Solve ID** `arxiv-2001.06995`

For every `v ≡ 1 (mod 6)` and every cyclic Steiner triple system `blocks` on `ZMod v`, there is a set `reps ⊆ blocks` containing exactly one block per translation orbit, with pairwise-disjoint reps, `0 ∉ R` for each `R ∈ reps`, and `x ∈ R, -x ∈ R' ∈ reps` implies the reps are equal only when they coincide. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/db8e14c76273a10ba83031a530acc7013d906632/statements/arxiv-2001.06995.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2001.06995)

## Reduction and accepted work

The checked wiki record contains the root statement and no reduction or accepted proof file. The open goal is the root declaration itself.

## Remaining Lean goal

- `arxiv-2001.06995` · [Lean declaration 1037583](https://wiki.lefttosolve.com/api/decl/1037583) (`OMA.S_arxiv_2001_06995.main`).

```lean
∀ v : ℕ, v % 6 = 1 → ∀ blocks : Finset (Finset (ZMod v)), IsCyclicSteinerTripleSystem blocks → ∃ reps : Finset (Finset (ZMod v)), IsSymmetricRepresentativeFamily blocks reps
```

## Proof lead

This is Novák's cyclic STS conjecture (open since the 1970s). The route: first establish orbit decomposition — each translation orbit of `blocks` has exactly `v` elements for `v > 3` (short orbits are impossible when `v` is coprime to 3), so the number of orbits is `(v(v-1)/6)/v = (v-1)/6`. Then phrase the required `reps` as a perfect matching in an auxiliary graph whose vertices are orbits and edges forbid the `-x` symmetry; show this graph satisfies Hall's condition. Lean bridge: `Equiv.addRight` and `Finset.image` lemmas, plus `Finset.exists_bijective` for the matching. Watch the small cases `v = 7, 13, 19` which likely need `decide` checks; the general proof may need a probabilistic / explicit difference-family construction and is only partially known in the literature. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `db8e14c76273a10ba83031a530acc7013d906632`. The wiki reported no existing dossier. Upstream revision `d3b1933a9c2d34036bcfd130ce02211b57c31ed1` has no file at `proofs/arxiv-2001.06995.lean`. The checks cover the indexed declarations and exact proof paths. The proposed lead was not Lean-checked. Pending submissions and desk availability were not checked. [Wiki record](https://wiki.lefttosolve.com/api/problem/arxiv-2001.06995)
