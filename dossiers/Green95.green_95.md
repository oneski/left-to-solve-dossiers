# Ben Green's Open Problem 95

**Left to Solve ID** `Green95.green_95`

Are a positive proportion of positive integers a sum of two palindromes? [Gr24] adds: "Of course one must specify a base $g$ (say $g = 10$) in which one is working." We state the question in every base $g \ge 2$ and read "a positive proportion" as positive lower density. Whether $0$ counts as a palindrome does not change the density. The answer is no: Zakharov showed that the number of $n < X$ which are sums of two base-$g$ palindromes is at most $X / \log^c X$ [Za24, Theorem 1], see green_95.variants.zakharov. The exact problem statement is marked proved in the live frontier and is proved by the accepted proof result. [#233194]

[Wiki problem](https://wiki.lefttosolve.com/api/problem/Green95.green_95) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/07ea19272ef917cd7a632e4cb2424fbea7e4c7e3/proofs/Green95.green_95.lean#L273-L273) [#233194]

## Reduction and accepted work

There are no reduction files and no statement file: the pinned tree contains only `proofs/Green95.green_95.lean`. The brief supplies the problem statement and Lean statement, and the accepted [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/07ea19272ef917cd7a632e4cb2424fbea7e4c7e3/proofs/Green95.green_95.lean#L273-L273) has status `proved`. The proof file also declares [`Z95.words`](https://github.com/lefttosolve2/open-math-agents/blob/07ea19272ef917cd7a632e4cb2424fbea7e4c7e3/proofs/Green95.green_95.lean#L14), [`Z95.mem_words`](https://github.com/lefttosolve2/open-math-agents/blob/07ea19272ef917cd7a632e4cb2424fbea7e4c7e3/proofs/Green95.green_95.lean#L18), [`Z95.words_card`](https://github.com/lefttosolve2/open-math-agents/blob/07ea19272ef917cd7a632e4cb2424fbea7e4c7e3/proofs/Green95.green_95.lean#L24), [`Z95.pal`](https://github.com/lefttosolve2/open-math-agents/blob/07ea19272ef917cd7a632e4cb2424fbea7e4c7e3/proofs/Green95.green_95.lean#L29), [`Z95.mem_pal`](https://github.com/lefttosolve2/open-math-agents/blob/07ea19272ef917cd7a632e4cb2424fbea7e4c7e3/proofs/Green95.green_95.lean#L31), [`Z95.edge`](https://github.com/lefttosolve2/open-math-agents/blob/07ea19272ef917cd7a632e4cb2424fbea7e4c7e3/proofs/Green95.green_95.lean#L34) and 6 further declarations alongside the closing result declaration at [line 273](https://github.com/lefttosolve2/open-math-agents/blob/07ea19272ef917cd7a632e4cb2424fbea7e4c7e3/proofs/Green95.green_95.lean#L273). The accepted proof file `proofs/Green95.green_95.lean` has 273 lines (namespace `Z95`) and 13 parsed declarations; the closing [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/07ea19272ef917cd7a632e4cb2424fbea7e4c7e3/proofs/Green95.green_95.lean#L273-L273) occupies lines 273–273. Declarations visible in the closing proof term include [`Z95.main`](https://github.com/lefttosolve2/open-math-agents/blob/07ea19272ef917cd7a632e4cb2424fbea7e4c7e3/proofs/Green95.green_95.lean#L221). The proof file’s module documentation records: “Zakharov (arXiv:2402.10808): sums of two base-g palindromes have density 0 (in fact O(X / (log X)^(1/32))). Peeling outer blocks of d + 2 digits from palindromes of lengths m + d and m yields a collision, giving a factor U / (U + t) after t blocks.”.  In the pinned source the closing declaration has result status `proved` and the live frontier reports the problem as settled. [#233194]

The live frontier is settled rather than reduced: `settled=true`, `disproved=false`, `openNeeded=0`, `leaves=[]`, and `progress=open:0, solved:0, closed:true`. [#233194]

## Remaining Lean goal

None open. The frontier has zero leaves and the brief statement is proved by [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/07ea19272ef917cd7a632e4cb2424fbea7e4c7e3/proofs/Green95.green_95.lean#L273-L273).

```lean
∀ g : ℕ, 2 ≤ g → ¬ 0 < (sumsOfTwo g).lowerDensity
```

The statement recorded in the brief features universal quantification, implication, negation, non-strict inequality, and strict inequality. The accepted declaration has recorded signature `type_of% @Green95.green_95`, and its source theorem type matches that recorded signature; the brief's Lean and statement metadata were checked for completeness and the result polarity was matched to the live frontier. [#233194]

## Proof lead

No proof work remains for the literal statement: it is proved by accepted [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/07ea19272ef917cd7a632e4cb2424fbea7e4c7e3/proofs/Green95.green_95.lean#L273-L273). For a nearby target, the concrete adaptation entry point is [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/07ea19272ef917cd7a632e4cb2424fbea7e4c7e3/proofs/Green95.green_95.lean#L273-L273) together with the brief Lean statement and the pinned proof file. The source-level helper landmarks to inspect first are [`Z95.main`](https://github.com/lefttosolve2/open-math-agents/blob/07ea19272ef917cd7a632e4cb2424fbea7e4c7e3/proofs/Green95.green_95.lean#L221); check their exact binder types before reuse. This is conditional reuse guidance based on the pinned source, not a new proof or a compile-checked claim. [#233194]

The formal scope is exactly the brief statement and the accepted proof declaration in `proofs/Green95.green_95.lean`; no semantic strengthening or weakening outside that type was checked, and no statement file or reduction file exists for this problem. [#233194]

## Verification

Checked 2026-12-16 (UTC) against wiki pinned index `07ea19272ef917cd7a632e4cb2424fbea7e4c7e3` and upstream `main` `440392050383e100276d370bfd82543dc9665181`. Exact accepted result path: `proofs/Green95.green_95.lean` lines 273–273 for the closing result declaration; no statement path or reduction path exists in the pinned tree. Pinned Git blobs: `proofs/Green95.green_95.lean` sha1 `2b90781cfd64822026c4a154d5ee0284ccb49bc7` (sha256 `7765917e5f2b5a68815d1549c948fcfce9899ec50fabe6bb0781aa5f28a526e3`); these bytes were verified identical at the pinned index, the served declaration revision, and upstream `main` `440392050383e100276d370bfd82543dc9665181`. The proof file was parsed and reviewed, the result name, type and polarity were matched to the source and brief, citations were matched to live declaration records, and the frontier was reconciled against fresh live reads. Limitations: no independent Lean build or desk check was run, claim status was not checked, and no wiki write was made. [#233194]
