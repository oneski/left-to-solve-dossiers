# arxiv-2106.12953

**Left to Solve ID** `arxiv-2106.12953`

Certain truncated basic hypergeometric expressions evaluated at primitive roots of unity are conjectured nonzero. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/b5e5328b95fd573da1ae6e0464c7d6c0395b071f/statements/arxiv-2106.12953.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2106.12953)

## Reduction and accepted work

The selected conditional route is [R1](https://github.com/lefttosolve2/open-math-agents/blob/b5e5328b95fd573da1ae6e0464c7d6c0395b071f/reductions/arxiv-2106.12953.R1.lean). Its reduction theorems close their parent only after the listed inputs are supplied.

No accepted sibling proof file on this selected route was found in the checked upstream proof tree.

## Remaining Lean goal

`arxiv-2106.12953.R1.H1` · [declaration 955775](https://wiki.lefttosolve.com/api/decl/955775)

The exact goal (including its local definitions) is:

```lean
∀ (n : ℕ) (q : ℂ), Odd n → IsPrimitiveRoot q n → 1 < n → (¬ ∃ p a : ℕ, p.Prime ∧ n = p^(a+1)) → let Poch := fun (c b : ℂ) (k : ℕ) => ∏ j ∈ Finset.range k, (1 - c*b^j) let short := Finset.range ((n + 1) / 2) let long := Finset.range n ∀ z ∈ [ ∑ k ∈ short, (-1 : ℂ) ^ k * q ^ (k ^ 2) * Poch q (q ^ 2) k / Poch (-q) q (2*k), ∑ k ∈ short, (-1 : ℂ) ^ k * q ^ ((k + 1) ^ 2) * Poch q (q ^ 2) k / Poch (-q) q (2*k + 1), ∑ k ∈ short, (-q) ^ k * Poch q (q ^ 2) k / Poch (-q) q k, ∑ k ∈ short, (-1 : ℂ) ^ k * Poch q (q ^ 2) k / Poch (-q) q k, ∑ k ∈ long, (-q) ^ ((k + 1).choose 2) * Poch q (-q) k / Poch (-q) (q ^ 2) (k + 1), ∑ k ∈ long, (-q) ^ ((k + 2).choose 2) * Poch q (-q) k / Poch (-q) (q ^ 2) (k + 1), ∑ k ∈ short, (-q) ^ (k ^ 2) * Poch q (q ^ 2) k / Poch (-(q ^ 2)) (q ^ 2) k, ∑ k ∈ short, (-q) ^ (k * (k + 2)) * Poch q (q ^ 2) k / Poch (-(q ^ 2)) (q ^ 2) k, ∑ k ∈ short, (-q) ^ (k ^ 2) * Poch q (q ^ 2) k / Poch (-(q ^ 4)) (q ^ 4) k, ∑ k ∈ short, (-q) ^ ((k + 1) ^ 2) * Poch q (q ^ 2) k / Poch (-(q ^ 2
```

`arxiv-2106.12953.R1.H2` · [declaration 955776](https://wiki.lefttosolve.com/api/decl/955776)

The exact goal (including its local definitions) is:

```lean
∀ (n : ℕ) (q : ℂ), Odd n → IsPrimitiveRoot q n → 1 < n → (¬ ∃ p a : ℕ, p.Prime ∧ n = p^(a+1)) → let Poch := fun (c b : ℂ) (k : ℕ) => ∏ j ∈ Finset.range k, (1 - c*b^j) let short := Finset.range ((n + 1) / 2) let long := Finset.range n ∀ z ∈ [ ∑ k ∈ short, q ^ k * Poch q (q ^ 2) k / Poch (-q) q (2*k), ∑ k ∈ short, q ^ (-((k - 1).choose 2 : ℤ)) * Poch q (q ^ 2) k / Poch (-q) q k, ∑ k ∈ long, (-1 : ℂ) ^ k * Poch q q k / Poch (-q) (q ^ 2) (k + 1), ∑ k ∈ short, q ^ k * Poch q (q ^ 2) k / Poch (-q) q (2*k + 1), ∑ k ∈ short, q ^ (-(k.choose 2 : ℤ)) * Poch q (q ^ 2) k / Poch (-q) q k, ∑ k ∈ long, (-1 : ℂ) ^ k * q ^ (k + 1) * Poch q q k / Poch (-q) (q ^ 2) (k + 1), ∑ k ∈ short, (-1 : ℂ) ^ k * (-q) ^ (k * (k + 1)) * Poch q (q ^ 2) k / Poch (-(q ^ 2)) (q ^ 2) k, ∑ k ∈ short, (-1 : ℂ) ^ k * (-q) ^ (k * (k - 1)) * Poch q (q ^ 2) k / Poch (-(q ^ 2)) (q ^ 2) k, ∑ k ∈ short, (-1 : ℂ) ^ k * (-q) ^ (2*k*(k + 1)) * Poch q (q ^ 2) k / Poch (-(q ^ 4)) (q ^ 4) k, ∑ k ∈ short, (-1 : ℂ) ^ (k + 1) * (-q) ^ (2*k
```

## Proof lead

Rewrite the finite Pochhammer products as polynomial identities modulo the n-th cyclotomic polynomial. Evaluate only after establishing all denominators are nonzero at a primitive root. The selected leaves exclude prime-power n, so a result only for prime orders cannot close them; track the short and long truncation ranges exactly. This is an unverified research lead; no new computation or Lean check was performed for this dossier.

## Verification

Checked 2026-12-07 against wiki index `b5e5328b95fd573da1ae6e0464c7d6c0395b071f`. The wiki reported no existing dossier, and the repository target was absent before writing. Upstream `main` revision `1e99b5a3aec37484f26b0f846707cc3bc7f14151` has no file at `proofs/arxiv-2106.12953.lean`, `proofs/arxiv-2106.12953.R1.H1.lean`, `proofs/arxiv-2106.12953.R1.H2.lean`. Accepted sibling paths above were checked in that tree. This dossier uses indexed declaration records and pinned source links; full Lean sources were not downloaded or compiled. Pending submissions and desk availability were not checked. [Frontier](https://wiki.lefttosolve.com/api/frontier/arxiv-2106.12953)
