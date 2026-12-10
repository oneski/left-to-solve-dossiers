## Summary

**Left to Solve ID** `CunninghamChain.infinitely_many_firstKind_chains`

Cunningham chains — Jones's conjecture — infinitely many firstKind chains

[Wiki problem](https://wiki.lefttosolve.com/api/problem/CunninghamChain.infinitely_many_firstKind_chains). Formal statement [Pinned catalog Lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Arxiv/1104.1579/CunninghamChain.lean#L83).

```lean
theorem infinitely_many_firstKind_chains (k : ℕ) (hk : 0 < k) :
    Set.Infinite {p : ℕ | IsFirstKindChainOfLength p k}
```

## Reduction tree

- `CunninghamChain.infinitely_many_firstKind_chains.R1` uses the conditional theorem `OMA.R_CunninghamChain_infinitely_many_firstKind_chains_R1.main` [#899453] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/CunninghamChain.infinitely_many_firstKind_chains.R1.lean#L30-L35).

```lean
H1 → H2 → type_of% @CunninghamChain.infinitely_many_firstKind_chains
```

- `CunninghamChain.infinitely_many_firstKind_chains.R1.H2.R1` uses the conditional theorem `OMA.R_CunninghamChain_infinitely_many_firstKind_chains_R1_H2_R1.main` [#899442] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/CunninghamChain.infinitely_many_firstKind_chains.R1.H2.R1.lean#L100-L106).

```lean
H1 → H2 → OMA.R_CunninghamChain_infinitely_many_firstKind_chains_R1.H2
```

- `CunninghamChain.infinitely_many_firstKind_chains.R1.H2.R1.H1.R1` uses the conditional theorem `OMA.R_CunninghamChain_infinitely_many_firstKind_chains_R1_H2_R1_H1_R1.main` [#899431] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/CunninghamChain.infinitely_many_firstKind_chains.R1.H2.R1.H1.R1.lean#L26-L27).

```lean
H1 → H2 → OMA.R_CunninghamChain_infinitely_many_firstKind_chains_R1_H2_R1.H1
```

## Open hypotheses

### `CunninghamChain.infinitely_many_firstKind_chains.R1.H2.R1.H1.R1.H2`

`OMA.R_CunninghamChain_infinitely_many_firstKind_chains_R1_H2_R1_H1_R1.H2` [#899430] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/CunninghamChain.infinitely_many_firstKind_chains.R1.H2.R1.H1.R1.lean#L23-L24).

```lean
∀ L : ℕ, 1 ≤ L → ∃ k : ℕ, 1 ≤ k ∧ ∀ i < L, (6 * k * 2 ^ i - 1).Prime
```

## Useful lemmas

- `CunninghamChain.infinitely_many_firstKind_chains.R1.H1` is discharged by `OMA.solution` [#1340310] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/proofs/CunninghamChain.infinitely_many_firstKind_chains.R1.H1.lean#L6-L12).

```lean
OMA.R_CunninghamChain_infinitely_many_firstKind_chains_R1.H1
```
- `CunninghamChain.infinitely_many_firstKind_chains.R1.H2.R1.H2` is discharged by `OMA.solution` [#20289] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/proofs/CunninghamChain.infinitely_many_firstKind_chains.R1.H2.R1.H2.lean#L13-L51).

```lean
OMA.R_CunninghamChain_infinitely_many_firstKind_chains_R1_H2_R1.H2
```
- `CunninghamChain.infinitely_many_firstKind_chains.R1.H2.R1.H1.R1.H1` is discharged by `OMA.solution` [#20288] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/proofs/CunninghamChain.infinitely_many_firstKind_chains.R1.H2.R1.H1.R1.H1.lean#L17-L22).

```lean
OMA.R_CunninghamChain_infinitely_many_firstKind_chains_R1_H2_R1_H1_R1.H1
```

## Attempts and obstacles

- `CunninghamChain.infinitely_many_firstKind_chains` (known_barrier). Infinitely many first-kind Cunningham chains of each length k&gt;=2. Break point reported as Dickson prime-tuples type open: prime prefixes of length 2^r for the progression (2^(2^r)+1)(t+1)-2 cannot be forced by sieve methods (parity barrier for fixed patterns). R2.H2 order-of-(-2) argument proved; R2.H1 core remains..

[Failure records](https://wiki.lefttosolve.com/api/failures?target=CunninghamChain.infinitely_many_firstKind_chains)

**Proof lead (unverified).** Prove admissibility of the L linear forms `6*2^i*k-1` for i<L, showing a simultaneous nonzero residue exists at every prime. The separate prime-tuples theorem needed to produce a positive k remains conjectural.

### Verification

Checked 2026-12-10 against wiki index `df2f84311089e48341b6b83fdcdb3197eba3479e` and upstream main `fa0ae2353c75a8236c214f266e73297a6c40fe60`. Exact proof paths checked: `proofs/CunninghamChain.infinitely_many_firstKind_chains.lean`, `proofs/CunninghamChain.infinitely_many_firstKind_chains.R1.H2.R1.H1.R1.H2.lean`. The LTS pending-path snapshot at `2026-12-10T18:02:05.473Z` returned no earlier open PR for those paths.
