# Erdős Problem 627

**Left to Solve ID** `Erdos627.erdos_627`

Determine sharp asymptotic chromatic-to-clique ratios for all graphs. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/627.lean#L67) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos627.erdos_627)

Root statement (in its declaration context):

```lean
theorem erdos_627 :
    ∃ L : ℝ, Tendsto (fun n : ℕ ↦ maxChromaticCliqueRatio n / ((n : ℝ) / Real.logb 2 n ^ 2))
      atTop (𝓝 L)
```

## Reduction and accepted work

The selected conditional route reduces the root to the exact open inputs below; its reduction is not itself a proof of those inputs. [R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Erdos627.erdos_627.R1.lean)

Accepted proof files on this route include [R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/Erdos627.erdos_627.R1.H1.lean).

The indexed accepted solutions contribute as follows:

- [Erdos627.erdos_627.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/Erdos627.erdos_627.R1.H1.lean#L66-L192): `OMA.solution` has target `OMA.R_Erdos627_erdos_627_R1.H1`. Lossless pure-`ℕ` Cauchy-pinching reduction of Erdős Problem #627: replaces `Real.logb 2 n` by `Nat.log 2 n` (ratio `→ 1`) and expresses convergence of `maxChromaticCliqueRatio n / (n / (Nat.log 2 n)^2)` via pure-`ℕ` rational traps `p / q ≤ v n ≤ p / q + 1 / k` using explicit proper vertex colorings and cliques, eliminating `L`, `Tendsto`, `𝓝`, `maxChromaticCliqueRatio`, `⨆`, `chromaticNumber`, `cliqueNum`, `Real.logb`, and `ℝ`.

These are indexed declaration checks; full proof bodies were not independently downloaded or compiled.

## Remaining Lean goal

- `Erdos627.erdos_627.R1.H2` · [Lean declaration 912633](https://wiki.lefttosolve.com/api/decl/912633).

For every k≥1, the leaf requires a common rational parameter p/q (q≥1) and cutoff N. Above N it simultaneously bounds every graph’s chromatic/clique ratio and constructs a graph with the matching lower ratio, using the exact factors kq, kp+q and (Nat.log 2 n)² in the linked declaration.

## Proof lead

Separate the two conjuncts: a universal coloring upper bound and a family witnessing a matching lower bound. Formalize the elementary conversions between colorings, chromatic obstruction and clique bounds first. The common rational p/q must work for both and for every sufficiently large n, so independent loose estimates will not establish the stated asymptotic precision. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80`. The wiki reported no existing dossier. Upstream revision `d7700836f6df0023beff5a609bf4f23ca80e080d` has no file at `proofs/Erdos627.erdos_627.lean`, `proofs/Erdos627.erdos_627.R1.H2.lean`. The checks cover the indexed declarations and exact proof paths. [Frontier](https://wiki.lefttosolve.com/api/frontier/Erdos627.erdos_627)

Desk availability and pending submissions were not checked. No reuse proof was proposed or run through `oma.sh check`; no Lean compilation was performed for this dossier.
