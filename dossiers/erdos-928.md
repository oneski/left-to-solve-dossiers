# Natural density of the two-parameter set S (Erdős 928)

**Left to Solve ID** `erdos-928`

For all $\alpha, \beta \in (0, 1)$ the set `S α β` has a natural density. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/statements/erdos-928.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/erdos-928)

## Reduction and accepted work

This is a statement-only problem in the checked wiki record. There is no indexed reduction or accepted proof route to shorten the root goal.

## Remaining Lean goal

- `erdos-928` · [Lean declaration 1037977](https://wiki.lefttosolve.com/api/decl/1037977).

```lean
∀ α ∈ Set.Ioo (0 : ℝ) 1, ∀ β ∈ Set.Ioo (0 : ℝ) 1, ∃ d : ℝ, HasNatDensity (S α β) d
```

Local definitions (from the same statement namespace):

`OMA.S_erdos_928.P`: The largest prime factor of `n`, or `0` if `n` has none. [Definition record](https://wiki.lefttosolve.com/api/decl/1037974).

`OMA.S_erdos_928.S`: The set of $n$ with $P(n) < n^{\alpha}$ and $P(n+1) < (n+1)^{\beta}$. [Definition record](https://wiki.lefttosolve.com/api/decl/1037975).

`OMA.S_erdos_928.HasNatDensity`: `A` has natural density `d`. [Definition record](https://wiki.lefttosolve.com/api/decl/1037976).

## Proof lead

Expand the membership condition for S α β and express its counting function as sums over the defining intervals. Seek an error term o(N) after dividing at interval endpoints, with α and β strictly between zero and one; existence of that estimate is unresolved here. No computation or Lean proof was run for this dossier. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `11f4e7370d10c88084285a0edf6fa6345e013807`. The wiki reported no existing dossier. Upstream revision `480c335ac5c68105c151e2b5664104e475baa8d5` has no file at `proofs/erdos-928.lean`. The checks cover the indexed declarations and exact proof paths. The full Lean source was not downloaded except where explicitly described; declaration records provide the statement evidence. Pending submissions and desk availability were not checked. [Wiki record](https://wiki.lefttosolve.com/api/problem/erdos-928)
