# Circular law for the Schur-Hadamard product of Toeplitz and Hankel matrices (arXiv:2008.05916)

**Left to Solve ID** `arxiv-2008.05916`

## Summary

The empirical eigenvalue distribution of scaled Toeplitz–Hankel entrywise products is conjectured to converge almost surely to the circular law. [Wiki problem](https://wiki.lefttosolve.com/problem/arxiv-2008.05916); [pinned Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/b56f7b7c224a079c0d7aa4a41e2985628bc5e8bb/statements/arxiv-2008.05916.lean#L51-L61).

## Reduction tree

The indexed route is the root `arxiv-2008.05916` itself: one statement file, one open theorem and no indexed accepted proof or reduction. The root declaration [#1064188] is an obligation, not an established lemma. No child hypotheses are introduced on this route.

## Open hypotheses

The exact open node is `arxiv-2008.05916`, declaration `OMA.S_arxiv_2008_05916.main` [#1064188] ([declaration record](https://wiki.lefttosolve.com/decl/1064188)). Its full target is:

```lean
∀ (Ω : Type) [MeasureSpace Ω] [IsProbabilityMeasure (volume : Measure Ω)]
    (x y : ℤ → Ω → ℝ),
    (∀ a, Measurable (x a)) → (∀ b, Measurable (y b)) →
    iIndepFun (fun i : ℤ ⊕ ℤ => Sum.elim x y i) volume →
    (∀ a b, IdentDistrib (x a) (x b) volume volume) →
    (∀ a b, IdentDistrib (y a) (y b) volume volume) →
    (∀ a, MemLp (x a) 2 volume ∧ ∫ ω, x a ω = 0 ∧ ∫ ω, (x a ω) ^ 2 = 1) →
    (∀ b, MemLp (y b) 2 volume ∧ ∫ ω, y b ω = 0 ∧ ∫ ω, (y b ω) ^ 2 = 1) →
    ∀ᵐ ω, ∀ f : BoundedContinuousFunction ℂ ℝ,
      Tendsto (fun n : ℕ => esmIntegral (scaledM (fun a => x a ω) (fun b => y b ω) n) f)
        atTop (nhds (circIntegral f))
```

## Useful lemmas

The indexed supporting declarations below are definitions, not proved helper lemmas. Their namespace is the one in the cited root; similarly named `a` or `f` from another problem cannot be substituted without comparing bodies.

- `OMA.S_arxiv_2008_05916.scaledM` [#1064185]: The `n × n` Schur-Hadamard product of the Toeplitz matrix `(x_{i-j})` and the Hankel matrix `(y_{i+j})`, indices `i, j ∈ {1, …, n}`, scaled by `n^{-1/2}`.
- `OMA.S_arxiv_2008_05916.esmIntegral` [#1064186]: Integral of `f` against the empirical spectral measure of a square complex matrix `A`: the average of `f` over the eigenvalues of `A`, counted with algebraic multiplicity.
- `OMA.S_arxiv_2008_05916.circIntegral` [#1064187]: Integral of `f` against the circular law (uniform probability measure on the unit disk).

**Concrete proof lead (unverified).** Prove uniform integrability of the logarithm of singular values of shifted matrices, then combine a hermitization argument with the required limiting singular-value law. Convergence of star moments, mentioned in the source comments, alone does not control nonnormal eigenvalues. No candidate proof was compiled or run through the official Lean checker for this dossier.

## Attempts and obstacles

The read-only failure lookup returned no registered items for this problem. This does not establish that no earlier attempt exists. No new proof attempt or computational range was tested here; the proposed route above remains unverified.

### Verification

Checked 2026-12-08 against wiki index `b56f7b7c224a079c0d7aa4a41e2985628bc5e8bb` (built `2026-12-08T21:02:27.338Z`). The problem, dossier and failures endpoints were read; the dossier endpoint reported no existing dossier. The [hash-matched upstream statement](https://github.com/lefttosolve2/open-math-agents/blob/8cd13c46b8e7a359dd0fcc51d7afb2a378f0f8b3/statements/arxiv-2008.05916.lean) was read in full from the local checkout and its Git blob SHA-1 `aa56818b8dfb4f85453179f37f0c5054f8c178a8` matched the complete statement tree at upstream revision `8cd13c46b8e7a359dd0fcc51d7afb2a378f0f8b3`. The open theorem signature was compared with that full source.

At upstream `main` revision `8cd13c46b8e7a359dd0fcc51d7afb2a378f0f8b3`, the complete proof tree contains neither root path `proofs/arxiv-2008.05916.lean` nor descendant paths `proofs/arxiv-2008.05916.*.lean`; the complete reduction tree likewise contains no root or descendant reduction for this ID. The root is therefore the only leaf on the checked route. This is a pinned-tree check, not a desk availability or pending-submission check; neither of those was queried. No claim or submission was made.
