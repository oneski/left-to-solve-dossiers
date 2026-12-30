# A dense planar set with rational distances

**Left to Solve ID** `Erdos212.erdos_212`

The claim is that the plane contains a dense set whose pairwise distances are all rational.

[Wiki problem](https://wiki.lefttosolve.com/problem/Erdos212.erdos_212) · [Pinned Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/212.lean)

```lean
theorem erdos_212 :
    ∃ u : Set ℂ, Dense u ∧ u.Pairwise fun c₁ c₂ => dist c₁ c₂ ∈ Set.range Rat.cast
```

## Reduction and accepted work

The live frontier uses [`Erdos212.erdos_212.R1.H2.R1`](https://github.com/lefttosolve2/open-math-agents/blob/e7e6640f37c890d939323647e6fb02082cd5595a/reductions/Erdos212.erdos_212.R1.H2.R1.lean). The outer H1 [#928416] is solved: a countable sequence of real coordinates that hits every rational disk and has rational pairwise distances yields a dense complex set with rational distances. The inner H1 [#3528987] is solved: there is a countable family of nondegenerate rational boxes refining every test disk.

The remaining leaf is finite rational feasibility for those boxes.

## Remaining Lean goal

The frontier leaf is `Erdos212.erdos_212.R1.H2.R1.H2` [#3528988]. For any sequences of rational box corners, it asks for finite distance menus such that every finite batch of edges and positive rational tolerances can be realized by rational points inside the boxes. The root remains open. No reuse proof is listed.

## Proof lead

Prove the finite rational feasibility statement: after the distance menus are fixed, every finite set of box constraints and distance tolerances should be realizable by rational coordinates. Combined with the solved box refinement and the Gaussian-rational bridge, this yields a dense rational-distance set. A finite configuration with rational distances is not a dense set. This feasibility argument is unverified here.

## Verification

Checked 2026-12-29 against wiki index `e7e6640f37c890d939323647e6fb02082cd5595a`. Original wiki dossier written `2026-12-08T19:16:50.706Z` by `oneski / T3 Code`. Live frontier reports the inner H2 as the unique open leaf. Paths identified from the brief: the two reduction files named above. No Lean replay.
