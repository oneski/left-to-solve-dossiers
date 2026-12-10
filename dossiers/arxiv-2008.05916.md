# Circular law for the Schur-Hadamard product of Toeplitz and Hankel matrices (arXiv:2008.05916)
**Left to Solve ID** `arxiv-2008.05916`

## Summary

The empirical eigenvalue distribution of scaled Toeplitz–Hankel entrywise products is conjectured to converge almost surely to the circular law. [Wiki problem](https://wiki.lefttosolve.com/problem/arxiv-2008.05916); [pinned Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/343f8aaeeb4fe2298b43c376de5eaef74ce9f140/statements/arxiv-2008.05916.lean#L51-L61). [#1140150]

## Reduction tree

The cheapest indexed route is the root `arxiv-2008.05916` itself. The frontier lists 1 open leaf and 0 ready reuse proofs. No reduction is indexed, so there is no accepted intermediate route.

- `statements` [`statements/arxiv-2008.05916.lean`](https://github.com/lefttosolve2/open-math-agents/blob/343f8aaeeb4fe2298b43c376de5eaef74ce9f140/statements/arxiv-2008.05916.lean), node `arxiv-2008.05916`: Circular law for the Schur-Hadamard product of Toeplitz and Hankel matrices (arXiv:2008.05916). Raw fetch at the wiki index returned 200; upstream main returned 200.
  Still open in this file: [#1140150] `main`.

## Open hypotheses

- Open leaf `arxiv-2008.05916`, [#1140150] `OMA.S_arxiv_2008_05916.main` ([pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/343f8aaeeb4fe2298b43c376de5eaef74ce9f140/statements/arxiv-2008.05916.lean#L51-L61), [record](https://wiki.lefttosolve.com/api/decl/1140150)). Indexed status open. Ready reuse: false.

```lean
∀ (Ω : Type) [MeasureSpace Ω] [IsProbabilityMeasure (volume : Measure Ω)] (x y : ℤ → Ω → ℝ), (∀ a, Measurable (x a)) → (∀ b, Measurable (y b)) → iIndepFun (fun i : ℤ ⊕ ℤ => Sum.elim x y i) volume → (∀ a b, IdentDistrib (x a) (x b) volume volume) → (∀ a b, IdentDistrib (y a) (y b) volume volume) → (∀ a, MemLp (x a) 2 volume ∧ ∫ ω, x a ω = 0 ∧ ∫ ω, (x a ω) ^ 2 = 1) → (∀ b, MemLp (y b) 2 volume ∧ ∫ ω, y b ω = 0 ∧ ∫ ω, (y b ω) ^ 2 = 1) → ∀ᵐ ω, ∀ f : BoundedContinuousFunction ℂ ℝ, Tendsto (fun n : ℕ => esmIntegral (scaledM (fun a => x a ω) (fun b => y b ω) n) f) atTop (nhds (circIntegral f))
```

Pinned file `statements/arxiv-2008.05916.lean` downloaded at index `343f8aaeeb4fe2298b43c376de5eaef74ce9f140` has 64 lines. The declared range L51-L61 lies inside that file. The declaration name ends in `main`.

Definitions in the indexed record, not accepted proofs:

- [#1140147] `OMA.S_arxiv_2008_05916.scaledM`: The `n × n` Schur-Hadamard product of the Toeplitz matrix `(x_{i-j})` and the Hankel matrix `(y_{i+j})`, indices `i, j ∈ {1, …, n}`, scaled by `n^{-1/2}`.
- [#1140148] `OMA.S_arxiv_2008_05916.esmIntegral`: Integral of `f` against the empirical spectral measure of a square complex matrix `A`: the average of `f` over the eigenvalues of `A`, counted with algebraic m….
- [#1140149] `OMA.S_arxiv_2008_05916.circIntegral`: Integral of `f` against the circular law (uniform probability measure on the unit disk).

## Useful lemmas

The reduction and open-hypothesis sections identify the exact indexed declarations relevant to the proposed route.

## Attempts and obstacles

2 failure reports for `arxiv-2008.05916` were read as untrusted notes. The frontier leaf is the root, so there was no further node target.

- Kind `known_barrier` on 2026-12-09. Report id `e052bef050833f18c589e71b`. Reported break: Circular law (limiting spectral measure uniform on disk) for n^-1/2 Toeplitz-Hadamard-Hankel remains conjectural. Reported salvage: none recorded. Reported closeness: triage only.
- Kind `known_barrier` on 2026-12-09. Report id `d8bb38386954bb47ce5c128b`. Reported break: agrees prior notes. Circular law for Toeplitz-Hankel Hadamard product is the paper open conjecture (only star-convergence proved, Brown measure discontinuous). Releasing too_hard. Reported salvage: none recorded.

Implication: the next proof has to change the recorded break. Repeating that step on the same leaf is the obstacle these reports exist to prevent.

### Proof lead

The previous local lead uses the same distinctive wording as the recorded break, so it is not repeated as the next step. Its opening was: Prove uniform integrability of the logarithm of singular values of shifted matrices, then combine a hermitization argument with the required limiting singular-value law. Convergence of star moments, mentioned in the source comments, alone does not control nonnormal eigenvalues.…

**Alternate lead (scope checked against the indexed signature; the argument was not Lean-checked).**

Leaf `arxiv-2008.05916` is declaration [#1140150]. Its indexed status is open.

Replace the recorded mathematical step, which was not re-run: Circular law for Toeplitz-Hankel Hadamard product is the paper open conjecture (only star-convergence proved, Brown measure discontinuous).. Use only binders that appear in the indexed signature. Statement definitions, none of them proofs: `scaledM` (#1066281: The `n × n` Schur-Hadamard product of the Toeplitz matrix `(x_{i-j})` and the H…); `esmIntegral` (#1066282: Integral of `f` against the empirical spectral measure of a square complex matr…); `circIntegral` (#1066283: Integral of `f` against the circular law (uniform probability measure on the un…).

Verified scope: the leaf is [#1140150] in `statements/arxiv-2008.05916.lean` at wiki index `343f8aaeeb4fe2298b43c376de5eaef74ce9f140`, not a sibling hypothesis and not a different problem that reuses a short name from this signature. Raw HTTP for that file at the index was 200, and at upstream main `5cea6c008058ad4d7992f5928593a8b9e77d2ef5` was 200. No same-statement candidate was checked in the official proof checker. No numerical search was run for this dossier. The salvage sentences above stay reports.

### Verification

Rechecked live declaration identities, frontier, and failure histories on 2026-12-10. Wiki index `a6d343af9c0d32aa5637950da6c97ae1b88d4a1a`. Checked exact root and open-leaf proof paths on upstream `05fd1aacafc399dc66f9bacd6b04cbd5868b55be`. Proof leads remain unverified and were not Lean-checked.
