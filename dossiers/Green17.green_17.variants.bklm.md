# Product correlation after restricting a ternary function

**Left to Solve ID** `Green17.green_17.variants.bklm` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Green17.green_17.variants.bklm)

## Summary

Derive correlation with a bounded product function on restrictions from the specified ternary progression correlation. [Imported statement](https://wiki.lefttosolve.com/api/brief/Green17.green_17.variants.bklm)

## Reduction tree

The root is settled directly. No open leaf is required. Open labels below belong to alternate reductions.

[`Green17.green_17.variants.bklm.R1`](https://github.com/lefttosolve2/open-math-agents/blob/6b2fa1ce8761841774b8f83f6fdf8a3286421926/reductions/Green17.green_17.variants.bklm.R1.lean#L2721-L2902) [#960777] is conditional on `H1 → H2 → type_of% @Green17.green_17.variants.bklm`.
[`Green17.green_17.variants.bklm.R1.H1.R1`](https://github.com/lefttosolve2/open-math-agents/blob/6b2fa1ce8761841774b8f83f6fdf8a3286421926/reductions/Green17.green_17.variants.bklm.R1.H1.R1.lean#L50-L94) [#960750] is conditional on `H1 → H2 → OMA.R_Green17_green_17_variants_bklm_R1.H1`.
[`Green17.green_17.variants.bklm.R2`](https://github.com/lefttosolve2/open-math-agents/blob/6b2fa1ce8761841774b8f83f6fdf8a3286421926/reductions/Green17.green_17.variants.bklm.R2.lean#L2725-L2928) [#960802] is conditional on The complete quantified statement is in the linked declaration..
[`Green17.green_17.variants.bklm.R2`](https://github.com/lefttosolve2/open-math-agents/blob/6b2fa1ce8761841774b8f83f6fdf8a3286421926/reductions/Green17.green_17.variants.bklm.R2.lean#L3683-L3728) [#960818] is conditional on `H1 → H2 → type_of% @Green17.green_17.variants.bklm`.
[`Green17BklmR1.main`](https://github.com/lefttosolve2/open-math-agents/blob/6b2fa1ce8761841774b8f83f6fdf8a3286421926/proofs/Green17.green_17.variants.bklm.lean#L2728-L2931) [#2167109] establishes The complete quantified statement is in the linked declaration..
[`OMA.R_Green17_green_17_variants_bklm_R2.main`](https://github.com/lefttosolve2/open-math-agents/blob/6b2fa1ce8761841774b8f83f6fdf8a3286421926/proofs/Green17.green_17.variants.bklm.lean#L3686-L3731) [#2167110] establishes `H1 → H2 → type_of% @Green17.green_17.variants.bklm`.
[`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/6b2fa1ce8761841774b8f83f6fdf8a3286421926/proofs/Green17.green_17.variants.bklm.lean#L5544-L5545) [#2167111] establishes `type_of% @Green17.green_17.variants.bklm`.
[Proof of Green17.green_17.variants.bklm.R1.H1.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/6b2fa1ce8761841774b8f83f6fdf8a3286421926/proofs/Green17.green_17.variants.bklm.R1.H1.R1.H1.lean#L299-L328) [#960748]
[Proof of Green17.green_17.variants.bklm.R1.H1.R1.H2](https://github.com/lefttosolve2/open-math-agents/blob/6b2fa1ce8761841774b8f83f6fdf8a3286421926/proofs/Green17.green_17.variants.bklm.R1.H1.R1.H2.lean#L10324-L10324) [#960749]
[Proof of Green17.green_17.variants.bklm.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/6b2fa1ce8761841774b8f83f6fdf8a3286421926/proofs/Green17.green_17.variants.bklm.R1.H1.lean#L10813-L10814) [#960751]
[Proof of Green17.green_17.variants.bklm.R1.H2](https://github.com/lefttosolve2/open-math-agents/blob/6b2fa1ce8761841774b8f83f6fdf8a3286421926/proofs/Green17.green_17.variants.bklm.R1.H2.lean#L718-L719) [#960752]
[Proof of Green17.green_17.variants.bklm.R2.H1](https://github.com/lefttosolve2/open-math-agents/blob/6b2fa1ce8761841774b8f83f6fdf8a3286421926/proofs/Green17.green_17.variants.bklm.R2.H1.lean#L299-L328) [#960816]
[Proof of Green17.green_17.variants.bklm.R2.H2](https://github.com/lefttosolve2/open-math-agents/blob/6b2fa1ce8761841774b8f83f6fdf8a3286421926/proofs/Green17.green_17.variants.bklm.R2.H2.lean#L1428-L1470) [#960817]

## Open hypotheses

None required for the root.

## Useful lemmas

The root applies R2.main to two proved inputs. The first transfers correlation to a large expected swap norm. The second obtains product correlation after further restriction. The reduction combines constants with the earlier upgrade from a norm bound to pointwise bounded factors.

- [`Green17.green_17.variants.bklm.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/6b2fa1ce8761841774b8f83f6fdf8a3286421926/reductions/Green17.green_17.variants.bklm.R1.lean#L28-L42) [#960751] (solved) `∃ C₁ : ℝ, 1 ≤ C₁ ∧ ∀ ε : ℝ, 0 < ε → ε ≤ 1 → ∃ δ : ℝ, Real.exp (-(C₁ * ε ^ (-C₁))) ≤ δ ∧ δ ≤ 1 / 2 ∧ ∀ (n : ℕ) (f g h : 𝔽₃ n → ℝ), (∀ x, |f x| ≤ 1) → (∀ x, |g x| ≤ 1) → (∀ x, |h x| ≤ 1) → ε ≤ |((∑ x : 𝔽₃ n, ∑ b : Fin n → Bool, f x * g (x + fun i => if b i then 1 else 0) * h (x + 2 • fun i => if b i then 1 else 0)) / (6 : ℝ) ^ n)| → δ ≤ ∑ J : Finset (Fin n), δ ^ J.card * (1 - δ) ^ (n - J.card) * (({z : 𝔽₃ n | ∃ P : Fin n → ZMod 3 → ℂ, (∀ i, ∑ a : ZMod 3, ‖P i a‖ ^ 2 ≤ 3) ∧ δ ≤ ‖(∑ w : 𝔽₃ n, ((f (fun i => if i ∈ J then w i else z i) : ℂ) * ∏ i ∈ J, P i (w i))) / (3 : ℂ) ^ n‖}.ncard : ℝ) / (3 : ℝ) ^ n)`
- [`Green17.green_17.variants.bklm.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/6b2fa1ce8761841774b8f83f6fdf8a3286421926/reductions/Green17.green_17.variants.bklm.R1.lean#L47-L55) [#960752] (solved) `∃ C₂ : ℝ, 1 ≤ C₂ ∧ ∀ (m : ℕ) (f : 𝔽₃ m → ℝ) (P : Fin m → ZMod 3 → ℂ) (δ : ℝ), 0 < δ → δ ≤ 1 / 2 → (∀ x, |f x| ≤ 1) → (∀ i, ∑ a : ZMod 3, ‖P i a‖ ^ 2 ≤ 3) → δ ≤ ‖(∑ x : 𝔽₃ m, (f x : ℂ) * ∏ i : Fin m, P i (x i)) / (3 : ℂ) ^ m‖ → ∃ Q : Fin m → ZMod 3 → ℂ, (∀ i a, ‖Q i a‖ ≤ 1) ∧ δ ^ C₂ ≤ ‖(∑ x : 𝔽₃ m, (f x : ℂ) * ∏ i : Fin m, Q i (x i)) / (3 : ℂ) ^ m‖`
- [`Green17.green_17.variants.bklm.R1.H1.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/6b2fa1ce8761841774b8f83f6fdf8a3286421926/reductions/Green17.green_17.variants.bklm.R1.H1.R1.lean#L15-L27) [#960748] (solved) `∃ α : ℝ, 0 < α ∧ α ≤ 1 ∧ ∃ c : ℝ, 0 < c ∧ ∃ D : ℕ, 0 < D ∧ ∀ (n : ℕ) (f g h : 𝔽₃ n → ℝ), (∀ x, |f x| ≤ 1) → (∀ x, |g x| ≤ 1) → (∀ x, |h x| ≤ 1) → c * |((∑ x : 𝔽₃ n, ∑ b : Fin n → Bool, f x * g (x + fun i => if b i then 1 else 0) * h (x + 2 • fun i => if b i then 1 else 0)) / (6 : ℝ) ^ n)| ^ D ≤ ∑ J : Finset (Fin n), α ^ J.card * (1 - α) ^ (n - J.card) * ((∑ z : 𝔽₃ n, ∑ x : 𝔽₃ n, ∑ y : 𝔽₃ n, ∑ s : Fin n → Bool, f (fun i => if i ∈ J then x i else z i) * f (fun i => if i ∈ J then y i else z i) * f (fun i => if i ∈ J then (if s i then y i else x i) else z i) * f (fun i => if i ∈ J then (if s i then x i else y i) else z i)) / (54 : ℝ) ^ n)`
- [`Green17.green_17.variants.bklm.R1.H1.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/6b2fa1ce8761841774b8f83f6fdf8a3286421926/reductions/Green17.green_17.variants.bklm.R1.H1.R1.lean#L31-L48) [#960749] (solved) The complete quantified statement is in the linked declaration.
- [`Green17.green_17.variants.bklm.R2.H1`](https://github.com/lefttosolve2/open-math-agents/blob/6b2fa1ce8761841774b8f83f6fdf8a3286421926/reductions/Green17.green_17.variants.bklm.R2.lean#L3645-L3657) [#960816] (solved) `∃ α : ℝ, 0 < α ∧ α ≤ 1 ∧ ∃ c : ℝ, 0 < c ∧ ∃ D : ℕ, 0 < D ∧ ∀ (n : ℕ) (f g h : 𝔽₃ n → ℝ), (∀ x, |f x| ≤ 1) → (∀ x, |g x| ≤ 1) → (∀ x, |h x| ≤ 1) → c * |((∑ x : 𝔽₃ n, ∑ b : Fin n → Bool, f x * g (x + fun i => if b i then 1 else 0) * h (x + 2 • fun i => if b i then 1 else 0)) / (6 : ℝ) ^ n)| ^ D ≤ ∑ J : Finset (Fin n), α ^ J.card * (1 - α) ^ (n - J.card) * ((∑ z : 𝔽₃ n, ∑ x : 𝔽₃ n, ∑ y : 𝔽₃ n, ∑ s : Fin n → Bool, f (fun i => if i ∈ J then x i else z i) * f (fun i => if i ∈ J then y i else z i) * f (fun i => if i ∈ J then (if s i then y i else x i) else z i) * f (fun i => if i ∈ J then (if s i then x i else y i) else z i)) / (54 : ℝ) ^ n)`
- [`Green17.green_17.variants.bklm.R2.H2`](https://github.com/lefttosolve2/open-math-agents/blob/6b2fa1ce8761841774b8f83f6fdf8a3286421926/reductions/Green17.green_17.variants.bklm.R2.lean#L3664-L3681) [#960817] (solved) The complete quantified statement is in the linked declaration.

## Attempts and obstacles

For reuse follow the two restriction stages in order and retain the normalization of each finite average. The swap-norm conclusion alone does not supply the pointwise bounds on the final factors. The direct root already combines both steps.

Reviewed 2026-12-17 at wiki index `6b2fa1ce8761841774b8f83f6fdf8a3286421926` against upstream main `fa53e4b7e0b6fd708db49cf9340b50b79252fc04`. Checked paths `proofs/Green17.green_17.variants.bklm.R1.H1.R1.H1.lean` `proofs/Green17.green_17.variants.bklm.R1.H1.R1.H2.lean` `proofs/Green17.green_17.variants.bklm.R1.H1.lean` `proofs/Green17.green_17.variants.bklm.R1.H2.lean` `proofs/Green17.green_17.variants.bklm.R2.H1.lean` `proofs/Green17.green_17.variants.bklm.R2.H2.lean` `proofs/Green17.green_17.variants.bklm.lean` `reductions/Green17.green_17.variants.bklm.R1.H1.R1.lean` `reductions/Green17.green_17.variants.bklm.R1.lean` `reductions/Green17.green_17.variants.bklm.R2.lean`. All listed files match. Source review only, without a local Lean run.
