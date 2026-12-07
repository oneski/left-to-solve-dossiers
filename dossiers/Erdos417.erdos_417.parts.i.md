# Erdős Problem 417 — i

**Left to Solve ID** `Erdos417.erdos_417.parts.i`

Let$$V'(x)=\#\{\phi(m) : 1\leq m\leq x\}$$and$$V(x)=\#\{\phi(m) \leq x : 1\leq m\}.$$
Does $\lim V(x)/V'(x)$ exist? [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/417.lean#L41) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos417.erdos_417.parts.i)

## Reduction and accepted work

The selected conditional route is shown below; its reduction theorems require the remaining inputs, rather than asserting them unconditionally. [R1](https://github.com/lefttosolve2/open-math-agents/blob/b5e5328b95fd573da1ae6e0464c7d6c0395b071f/reductions/Erdos417.erdos_417.parts.i.R1.lean)

The selected route lists its open inputs below.

## Remaining Lean goal

- `Erdos417.erdos_417.parts.i.R1.H1` · [Lean declaration 908205](https://wiki.lefttosolve.com/api/decl/908205). Regular variation of the number of distinct totients under fixed contractions.

```lean
let V (x : ℝ) := ({k : ℕ | k ∈ range totient ∧ (k : ℝ) ≤ x}.ncard : ℝ) ∀ t ∈ Ioc (0 : ℝ) 1, Tendsto (fun x ↦ V (t*x) / V x) atTop (𝓝 t)
```
- `Erdos417.erdos_417.parts.i.R1.H2` · [Lean declaration 908206](https://wiki.lefttosolve.com/api/decl/908206). For each efficiency threshold t, the fraction of totients k admitting a positive preimage m with k/m ≥ t has a limiting frequency.

```lean
let V (x : ℝ) := ({k : ℕ | k ∈ range totient ∧ (k : ℝ) ≤ x}.ncard : ℝ) let S (t x : ℝ) := {k : ℕ | (k : ℝ) ≤ x ∧ ∃ m : ℕ, 1 ≤ m ∧ totient m = k ∧ t * m ≤ (k : ℝ)} ∀ t ∈ Icc (0 : ℝ) 1, ∃ p ∈ Icc (0 : ℝ) 1, Tendsto (fun x ↦ ((S t x).ncard : ℝ) / V x) atTop (𝓝 p)
```

## Proof lead

Prove regular variation of the totient-value counting function, then the weighted image-density limit in the second leaf. Distinct totient values are counted once, so estimates for the number of preimages cannot be substituted directly. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `b5e5328b95fd573da1ae6e0464c7d6c0395b071f`. The wiki reported no existing dossier. Upstream revision `1e99b5a3aec37484f26b0f846707cc3bc7f14151` has no file at `proofs/Erdos417.erdos_417.parts.i.lean`, `proofs/Erdos417.erdos_417.parts.i.R1.H1.lean`, `proofs/Erdos417.erdos_417.parts.i.R1.H2.lean`. The checks cover the indexed declarations and exact proof paths. Full Lean source bodies were not downloaded for this dossier; the linked pinned declarations and indexed signatures supply the goal evidence. No Lean compilation, new numerical experiment, pending-submission audit, or desk-availability check was performed. [Frontier](https://wiki.lefttosolve.com/api/frontier/Erdos417.erdos_417.parts.i)
