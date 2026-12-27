# Greenstein's permanent spectrum of 3-regular zero-one matrices of order 13

**Left to Solve ID** `minc-greenstein-permanent-spectrum-cubic-zero-one`

Greenstein (1978), listed as Problem 3 in Minc's list, asks for the set P₁₃ of permanents of 13 × 13 zero-one matrices with every row and column sum equal to 3. Equivalently, it asks for the possible numbers of perfect matchings in cubic bipartite graphs with 13 + 13 vertices. Cheon and Wanless (2005) studied these spectra. The formal root asserts P₁₃ = `spectrum13`, an explicit set of 335 values: every integer from 153 to 336, plus 151 listed values up to 1944 = 6·6·6·9.

[Pinned Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/statements/minc-greenstein-permanent-spectrum-cubic-zero-one.lean#L65-L66) · [Wiki problem page](https://wiki.lefttosolve.com/problem/minc-greenstein-permanent-spectrum-cubic-zero-one). The root declaration `OMA.S_minc_greenstein_permanent_spectrum_cubic_zero_one.main` [#3650218] has index status `open`.

```lean
P13 = spectrum13
```

## Reduction and accepted work

`R1.main` [#3678350] proves the lower inclusion spectrum13 ⊆ P₁₃ outright, without hypotheses: the reduction file checks one explicit matrix for each of the 335 values. It leaves the upper inclusion to two exclusion statements.
- H1 [#3678329] lists every permanent attainable at orders 3 through 10. The file states that the lists for orders 9 and 10 agree with McKone's data for OEIS A185179. A disconnected 13 + 13 cubic bipartite graph splits off a block of order 3 to 6, so its permanent is a product of values at complementary orders.
- H2 [#3678330] covers connected matrices. They are encoded by a cut condition: no s × t block with |s| = |t| between 3 and 6 contains all the ones of the rows in s. They are also taken in canonical form: the 169-bit word is maximal under independent row and column permutations and under transpose. For these, H2 asserts that the permanent lies in spectrum13. The permanent is read off as one 21-bit digit of the product Π_i Σ_j A_ij·(2²¹)^{2^j}. A sum of 13 powers of two equals 2¹³ − 1 only when the powers are distinct, so this digit is exactly the number of permutations.

Reduction steps on the frontier route, each a proved implication from its hypotheses to its target:

- `minc-greenstein-permanent-spectrum-cubic-zero-one.R1`: `OMA.R_minc_greenstein_permanent_spectrum_cubic_zero_one_R1.main` [#3678350] (status `proved`, [pinned](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/minc-greenstein-permanent-spectrum-cubic-zero-one.R1.lean#L931-L933)) targets `OMA.S_minc_greenstein_permanent_spectrum_cubic_zero_one.main`. Hypotheses: `H1` open [#3678329], `H2` open [#3678330].

## Remaining Lean goal

Frontier summary: openNeeded=2, ready=0, reduced=True, settled=False, disproved=False, progress={"open": 3, "solved": 0, "closed": false}.

- `minc-greenstein-permanent-spectrum-cubic-zero-one.R1.H1` · `OMA.R_minc_greenstein_permanent_spectrum_cubic_zero_one_R1.H1` [#3678329] · [pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/minc-greenstein-permanent-spectrum-cubic-zero-one.R1.lean#L31-L43) · ready=false

```lean
let values := fun n : ℕ => if n = 3 then [6] else if n = 4 then [9] else if n = 5 then [12,13] else if n = 6 then [17,18,20,36] else if n = 7 then [24,25,26,27,30,31,32,54] else if n = 8 then [33,34,35,36,37,38,39,40,41,42,44,45,48,49,52,72,78,81] else if n = 9 then [42,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,62,63,64,66,68,70,72,78,84,102,108,117,120,216] else ([60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,92,93,94,96,97,98,100,101,102,104,105,106,108,110,112,114,117,125,126,136,144,150,153,156,162,169,180,186,192,324] : List ℕ) ∀ n : ℕ, 3 ≤ n → n ≤ 10 → ∀ A : Fin n → Fin n → ℕ, (∀ i j, A i j ≤ 1) → (∀ i, ∑ j,A i j = 3) → (∀ j, ∑ i,A i j = 3) → (∑ σ : Equiv.Perm (Fin n), ∏ i,A i (σ i)) ∈ values n
```

- `minc-greenstein-permanent-spectrum-cubic-zero-one.R1.H2` · `OMA.R_minc_greenstein_permanent_spectrum_cubic_zero_one_R1.H2` [#3678330] · [pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/minc-greenstein-permanent-spectrum-cubic-zero-one.R1.lean#L45-L55) · ready=false

```lean
let word := fun A : Fin 13 → Fin 13 → ℕ => ∑ i, ∑ j,A i j * 2^(13*i.val+j.val) ∀ A : Fin 13 → Fin 13 → ℕ, (∀ i j, A i j ≤ 1) → (∀ i, ∑ j,A i j = 3) → (∀ j, ∑ i,A i j = 3) → (∀ s t : Finset (Fin 13), 3 ≤ s.card → s.card ≤ 6 → s.card = t.card → ∃ i ∈ s, ∃ j ∉ t, A i j = 1) → (∀ ρ τ : Equiv.Perm (Fin 13), word (fun i j => A (ρ i) (τ j)) ≤ word A ∧ word (fun i j => A (ρ j) (τ i)) ≤ word A) → (((((∏ i, ∑ j, A i j * (2^21)^(2^j.val)) >>> (21*8191)) % (2^21) : ℕ) : ℤ) ∈ spectrum13)
```

Both leaves are finite but large exclusion statements. H1 quantifies over all 3-regular 0-1 matrices of order at most 10, and H2 over all canonical connected ones of order 13. Neither is within reach of `decide`.

## Proof lead

Both leaves need a certified exhaustive enumeration.
(1) Generation. Enumerate connected cubic bipartite graphs on 13 + 13 vertices up to isomorphism, together with the swap of the two sides, using orderly generation or canonical augmentation (nauty's `genbg` does this). Compute each permanent by Ryser's formula or by the product-digit trick that H2 already uses. Check that every value lies in spectrum13. Do the same for orders up to 10 for H1, where the counts are much smaller.
(2) Lean certificate. Lean cannot redo the isomorphism-class enumeration directly. A workable design: (a) a verified Lean function that enumerates canonical representatives by a simple, provably complete orderly scheme, (b) evaluation by `native_decide` or kernel reduction on a compiled checker, and (c) a lemma that the canonical-form condition in H2 picks a representative of each orbit. Whether `native_decide` is accepted by the wiki's checker should be confirmed first. If it is not, the kernel-only computation at order 13 is likely infeasible, and the leaf would need a proof-producing SAT or enumeration certificate instead.
(3) Sanity check before formalizing: confirm the external count of connected cubic bipartite graphs of order 13 and compare the computed spectrum with spectrum13. A value outside it would disprove the root. Nothing has been computed here.

## Verification

Checked 2026-12-26 (US time; index built 2026-12-27T01:47Z UTC) against wiki index commit `8f28ef159670fc0b6fca72fc12a84ca132752313`, with `/api/info` reporting upstream commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53`. The brief and frontier above come from `/api/brief/minc-greenstein-permanent-spectrum-cubic-zero-one` and `/api/frontier/minc-greenstein-permanent-spectrum-cubic-zero-one` read at that index.
Proof paths checked by HTTP status against raw GitHub at the pinned index commit: `proofs/minc-greenstein-permanent-spectrum-cubic-zero-one.lean` (root) 404; `proofs/minc-greenstein-permanent-spectrum-cubic-zero-one.R1.H1.lean` (leaf) 404; `proofs/minc-greenstein-permanent-spectrum-cubic-zero-one.R1.H2.lean` (leaf) 404.
The failure-record endpoint returned HTTP 401 to this unauthenticated reader, so earlier failed attempts were not consulted. Pending submissions and desk availability were not checked. No claim or submission was made while drafting.
Every proof lead above is unverified and was not Lean-checked.
