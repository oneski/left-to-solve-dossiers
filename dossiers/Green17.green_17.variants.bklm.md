# Bhangale, Khot, Liu and Minzer.

**Left to Solve ID** `Green17.green_17.variants.bklm`

The target is a quantitative correlation inequality on powers of the three-element field. [Wiki problem](https://wiki.lefttosolve.com/api/problem/Green17.green_17.variants.bklm); [Lean statement record](https://wiki.lefttosolve.com/api/problem/Green17.green_17.variants.bklm).

## Reduction and accepted work

Selected frontier route: [`Green17.green_17.variants.bklm.R1`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Green17.green_17.variants.bklm.R1.lean) → [`Green17.green_17.variants.bklm.R1.H1.R1`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Green17.green_17.variants.bklm.R1.H1.R1.lean). Each reduction derives its parent from its hypotheses; it is not an unconditional proof.

At `Green17.green_17.variants.bklm.R1`, the indexed composition theorem has type `H1 → H2 → type_of% @Green17.green_17.variants.bklm`.

- Accepted `Green17.green_17.variants.bklm.R1.H2`: Prop := ∃ C₂ : ℝ, 1 ≤ C₂ ∧ ∀ (m : ℕ) (f : 𝔽₃ m → ℝ) (P : Fin m → ZMod 3 → ℂ) (δ : ℝ), 0 < δ → δ ≤ 1 / 2 → (∀ x, |f x| ≤ 1) → (∀ i, ∑ a : ZMod 3, ‖P i a‖ ^ 2 ≤ 3) → δ ≤ ‖(∑ x : 𝔽₃ m, (f x : ℂ) * ∏ i : Fin m, P i (x i)) / (3 : ℂ) ^ m‖ → ∃ Q : Fin m → ZMod 3 → ℂ, (∀ i a, ‖Q i a‖ ≤ 1) ∧ δ ^ C₂ ≤ ‖(∑ x : 𝔽₃ m, (f x : ℂ) * ∏ i : Fin m, Q i (x i)) / (3 : ℂ) ^ m‖ [Declaration](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Green17.green_17.variants.bklm.R1.lean#L47-L55); [proof](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/Green17.green_17.variants.bklm.R1.H2.lean).
At `Green17.green_17.variants.bklm.R1.H1.R1`, the indexed composition theorem has type `H1 → H2 → OMA.R_Green17_green_17_variants_bklm_R1.H1`.

- Accepted `Green17.green_17.variants.bklm.R1.H1.R1.H2`: Prop := ∀ α : ℝ, 0 < α → α ≤ 1 → ∃ C : ℝ, 1 ≤ C ∧ ∀ η : ℝ, 0 < η → η ≤ 1 → ∃ δ : ℝ, Real.exp (-(C * η ^ (-C))) ≤ δ ∧ δ ≤ 1 / 2 ∧ ∀ (n : ℕ) (f : 𝔽₃ n → ℝ), (∀ x, |f x| ≤ 1) → η ≤ ∑ J : Finset (Fin n), α ^ J.card * (1 - α) ^ (n - J.card) * ((∑ z : 𝔽₃ n, ∑ x : 𝔽₃ n, ∑ y : 𝔽₃ n, ∑ s : Fin n → Bool, f (fun i => if i ∈ J then x i else z i) * f (fun i => if i ∈ J then y i else z i) * f (fun i => if i ∈ J then (if s i then y i else x i) else z i) * f (fun i => if i ∈ J then (if s i then x i else y i) else z i)) / (54 : ℝ) ^ n) → δ ≤ ∑ J : Finset (Fin n), δ ^ J.card * (1 - δ) ^ (n - J.card) * (({z : 𝔽₃ n | ∃ P : Fin n → ZMod 3 → ℂ, (∀ i, ∑ a : ZMod 3, ‖P i a‖ ^ 2 ≤ 3) ∧ δ ≤ ‖(∑ w : 𝔽₃ n, ((f (fun i => if i ∈ J then w i else z i) : ℂ) * ∏ i ∈ J, P i (w i))) / (3 : ℂ) ^ n‖}.ncard : ℝ) / (3 : ℝ) ^ n) [Declaration](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Green17.green_17.variants.bklm.R1.H1.R1.lean#L31-L48); [proof](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/Green17.green_17.variants.bklm.R1.H1.R1.H2.lean).

## Remaining Lean goal

Open leaf **`Green17.green_17.variants.bklm.R1.H1.R1.H1`**, declaration `OMA.R_Green17_green_17_variants_bklm_R1_H1_R1.H1` ([pinned source](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Green17.green_17.variants.bklm.R1.H1.R1.lean#L15-L27); [wiki declaration](https://wiki.lefttosolve.com/api/decl/928361)).

```lean
∃ α : ℝ, 0 < α ∧ α ≤ 1 ∧ ∃ c : ℝ, 0 < c ∧ ∃ D : ℕ, 0 < D ∧ ∀ (n : ℕ) (f g h : 𝔽₃ n → ℝ), (∀ x, |f x| ≤ 1) → (∀ x, |g x| ≤ 1) → (∀ x, |h x| ≤ 1) → c * |((∑ x : 𝔽₃ n, ∑ b : Fin n → Bool, f x * g (x + fun i => if b i then 1 else 0) * h (x + 2 • fun i => if b i then 1 else 0)) / (6 : ℝ) ^ n)| ^ D ≤ ∑ J : Finset (Fin n), α ^ J.card * (1 - α) ^ (n - J.card) * ((∑ z : 𝔽₃ n, ∑ x : 𝔽₃ n, ∑ y : 𝔽₃ n, ∑ s : Fin n → Bool, f (fun i => if i ∈ J then x i else z i) * f (fun i => if i ∈ J then y i else z i) * f (fun i => if i ∈ J then (if s i then y i else x i) else z i) * f (fun i => if i ∈ J then (if s i then x i else y i) else z i)) / (54 : ℝ) ^ n)
```

The frontier lists no ready reuse proof for this leaf. No adapted `OMA.solution` was proposed or downloaded, and `oma.sh check` was not run.

## Proof lead

Rewrite the right-hand sum as an expectation over a random coordinate restriction J and a four-point box expression. The next lemma should bound the normalized three-term correlation by a power of this expectation with dimension-independent α,c,D. Verify the factors 6^n and 54^n before adapting an analytic inequality. This is a proposed, unverified route; no new Lean proof or computational range was checked.

## Verification

Checked 2026-12-07 using wiki index `5f302851fdad06232e043f894cce5cc07b09bb80` (built 2026-12-07T18:41:45.201Z). The wiki dossier endpoint reported no existing dossier; the local destination was absent before writing. Frontier data is the supplied batch snapshot. The supplied upstream `main` proof-tree snapshot is at `ebe92f25d4dfa0bcc7c365c3b9db0f980e670b95`. Exact paths checked: `proofs/Green17.green_17.variants.bklm.lean` and `proofs/Green17.green_17.variants.bklm.R1.H1.R1.H1.lean`: absent. This checks exact files, not all possible ancestor closures. Full Lean sources were not downloaded; pinned wiki declaration records and their signatures are the evidence used. Pending submissions and desk availability were not checked.
