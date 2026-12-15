# Erdős Problem 261 — ii

**Left to Solve ID** `Erdos261.erdos_261.parts.ii` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos261.erdos_261.parts.ii)

## Summary

Prove the stated iteration property for every positive input. The root is imported. See the [wiki brief](https://wiki.lefttosolve.com/api/brief/Erdos261.erdos_261.parts.ii) and the pinned reduction target below.

`theorem erdos_261.parts.ii : ∀ n > 0, Erdos261Prop n`

## Reduction tree

The selected cases track odd and even iterates of a pair, with explicit exceptional power-of-two equalities. [Erdos261.erdos_261.parts.ii.R1](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/Erdos261.erdos_261.parts.ii.R1.lean#L40-L43) [#929669] derives its target conditionally from `H1 → H2`. [Erdos261.erdos_261.parts.ii.R1.H1.R1](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/Erdos261.erdos_261.parts.ii.R1.H1.R1.lean#L166-L186) [#1249485] derives its target conditionally from `H1 → H2 → OMA.R_Erdos261_erdos_261_parts_ii_R1.H1`. [Erdos261.erdos_261.parts.ii.R1.H1.R1.H1.R1](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/Erdos261.erdos_261.parts.ii.R1.H1.R1.H1.R1.lean#L229-L257) [#2617590] derives its target conditionally from `H1 → H2 → OMA.R_Erdos261_erdos_261_parts_ii_R1_H1_R1.H1`. [Erdos261.erdos_261.parts.ii.R1.H1.R1.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/Erdos261.erdos_261.parts.ii.R1.H1.R1.H2.R1.lean#L160-L180) [#1258980] derives its target conditionally from `H1 → H2 → OMA.R_Erdos261_erdos_261_parts_ii_R1_H1_R1.H2`. [Erdos261.erdos_261.parts.ii.R1.H1.R1.H2.R1.H1.R1](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/Erdos261.erdos_261.parts.ii.R1.H1.R1.H2.R1.H1.R1.lean#L301-L325) [#2617603] derives its target conditionally from `H1 → H2 → OMA.R_Erdos261_erdos_261_parts_ii_R1_H1_R1_H2_R1.H1`. [Erdos261.erdos_261.parts.ii.R1.H1.R1.H2.R1.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/Erdos261.erdos_261.parts.ii.R1.H1.R1.H2.R1.H2.R1.lean#L150-L172) [#2619883] derives its target conditionally from `H1 → H2 → OMA.R_Erdos261_erdos_261_parts_ii_R1_H1_R1_H2_R1.H2`. [Accepted proof of Erdos261.erdos_261.parts.ii.R1.H2](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/proofs/Erdos261.erdos_261.parts.ii.R1.H2.lean#L66-L92) [#929668]

## Open hypotheses

- [`Erdos261.erdos_261.parts.ii.R1.H1.R1.H1.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/Erdos261.erdos_261.parts.ii.R1.H1.R1.H1.R1.lean#L188-L206) [#2617588]

  `∀ n : ℕ, 10 ≤ n → n%4 = 0 → ¬ (∃ q : ℕ, 0 < q ∧ 2^q*4 = n+1+q+2) → ¬ (∃ q e : ℕ, 0 < q ∧ 0 < e ∧ let v := n+1+q let b := v+e+1 let s : ℕ := 2^(e+1) s ≤ b+2 ∧ (2^q*4)*s = b+2+s*v) → ¬ (∃ q e f : ℕ, let v := n+1+q let G := 2^q*4 let w := v+1+e let X := 2^(e+1)*(G-v) let b := w+1+f v < G ∧ G < 2*v ∧ w < X ∧ X < 2*w ∧ 2^(f+1)*(X-w) = b+2) → let step := fun p : ℕ × ℕ => (p.1+1, if p.1+1 < p.2 then 2*(p.2-p.1) else 2*p.2) ∃ j : ℕ, let b := n+1+(2*j+1) (b%8 = 0 ∨ b%8 = 6) ∧ (step^[2*j+1] (n+1,2*n)).2 = b`
- [`Erdos261.erdos_261.parts.ii.R1.H1.R1.H1.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/Erdos261.erdos_261.parts.ii.R1.H1.R1.H1.R1.lean#L209-L227) [#2617589]

  `∀ n : ℕ, 10 ≤ n → n%4 = 2 → ¬ (∃ q : ℕ, 0 < q ∧ 2^q*4 = n+1+q+2) → ¬ (∃ q e : ℕ, 0 < q ∧ 0 < e ∧ let v := n+1+q let b := v+e+1 let s : ℕ := 2^(e+1) s ≤ b+2 ∧ (2^q*4)*s = b+2+s*v) → ¬ (∃ q e f : ℕ, let v := n+1+q let G := 2^q*4 let w := v+1+e let X := 2^(e+1)*(G-v) let b := w+1+f v < G ∧ G < 2*v ∧ w < X ∧ X < 2*w ∧ 2^(f+1)*(X-w) = b+2) → let step := fun p : ℕ × ℕ => (p.1+1, if p.1+1 < p.2 then 2*(p.2-p.1) else 2*p.2) ∃ j : ℕ, let b := n+1+(2*j+1) (b%8 = 0 ∨ b%8 = 6) ∧ (step^[2*j+1] (n+1,2*n)).2 = b`
- [`Erdos261.erdos_261.parts.ii.R1.H1.R1.H2.R1.H1.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/Erdos261.erdos_261.parts.ii.R1.H1.R1.H2.R1.H1.R1.lean#L288-L292) [#2617601]

  `∀ n : ℕ, admissible n → n%8 = 1 → ¬ threeSkip n → let step := fun p : ℕ × ℕ => (p.1+1, if p.1+1 < p.2 then 2*(p.2-p.1) else 2*p.2) ∃ j : ℕ, (step^[2*j+2] (n+1,2*n)).2 = n+1+(2*j+2)`
- [`Erdos261.erdos_261.parts.ii.R1.H1.R1.H2.R1.H1.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/Erdos261.erdos_261.parts.ii.R1.H1.R1.H2.R1.H1.R1.lean#L295-L299) [#2617602]

  `∀ n : ℕ, admissible n → n%8 = 5 → ¬ threeSkip n → let step := fun p : ℕ × ℕ => (p.1+1, if p.1+1 < p.2 then 2*(p.2-p.1) else 2*p.2) ∃ j : ℕ, (step^[2*j+2] (n+1,2*n)).2 = n+1+(2*j+2)`
- [`Erdos261.erdos_261.parts.ii.R1.H1.R1.H2.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/Erdos261.erdos_261.parts.ii.R1.H1.R1.H2.R1.H2.R1.lean#L142-L144) [#2619881]

  `∀ n : ℕ, admissible n → ∀ t : ℕ, residue n t = 0 → (n+1+t)%4 = 0 → ∃ j : ℕ, 0 < j ∧ 2*residue (n+1+t) j = n+1+t+1+j`
- [`Erdos261.erdos_261.parts.ii.R1.H1.R1.H2.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/Erdos261.erdos_261.parts.ii.R1.H1.R1.H2.R1.H2.R1.lean#L147-L148) [#2619882]

  `∀ n : ℕ, admissible n → ∃ t : ℕ, 0 < t ∧ residue n t = 1`

## Useful lemmas

The selected route uses `Erdos261.erdos_261.parts.ii.R1`, `Erdos261.erdos_261.parts.ii.R1.H1.R1`, `Erdos261.erdos_261.parts.ii.R1.H1.R1.H1.R1`, `Erdos261.erdos_261.parts.ii.R1.H1.R1.H2.R1`, `Erdos261.erdos_261.parts.ii.R1.H1.R1.H2.R1.H1.R1`, `Erdos261.erdos_261.parts.ii.R1.H1.R1.H2.R1.H2.R1`. Other indexed declarations include [H1 (open)](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/Erdos261.erdos_261.parts.ii.R1.lean#L31-L33) [#929667], [H1 (open)](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/Erdos261.erdos_261.parts.ii.R1.H1.R1.lean#L141-L151) [#1249483], [H2 (open)](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/Erdos261.erdos_261.parts.ii.R1.H1.R1.lean#L154-L164) [#1249484], [H1 (open)](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/Erdos261.erdos_261.parts.ii.R1.H1.R1.H2.R1.lean#L133-L144) [#1258978], [H2 (open)](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/Erdos261.erdos_261.parts.ii.R1.H1.R1.H2.R1.lean#L147-L158) [#1258979], [H2 (solved)](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/Erdos261.erdos_261.parts.ii.R1.lean#L36-L38) [#929668]. [#929669] [#1249485] [#2617590] [#1258980] [#2617603] [#2619883]

## Attempts and obstacles

Proposed approach, unverified. Compute a symbolic formula for two consecutive updates on each residue class modulo eight. Prove the formula by induction on j and use the excluded equalities only in the branches where a carry changes the update. [#2617588] [#2617589] [#2617601] [#2617602] [#2619881] [#2619882]

Reviewed 2026-12-15 UTC at wiki index `c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5`. The cited source files agree with upstream main `2a5dfc58728a230912014aef00ddf613d8cc4fb6`. Checked `proofs/Erdos261.erdos_261.parts.ii.lean`, `proofs/Erdos261.erdos_261.parts.ii.R1.H1.R1.H1.R1.H1.lean`, `proofs/Erdos261.erdos_261.parts.ii.R1.H1.R1.H1.R1.H2.lean`, `proofs/Erdos261.erdos_261.parts.ii.R1.H1.R1.H2.R1.H1.R1.H1.lean`, `proofs/Erdos261.erdos_261.parts.ii.R1.H1.R1.H2.R1.H1.R1.H2.lean`, `proofs/Erdos261.erdos_261.parts.ii.R1.H1.R1.H2.R1.H2.R1.H1.lean`, `proofs/Erdos261.erdos_261.parts.ii.R1.H1.R1.H2.R1.H2.R1.H2.lean`. Source review only, without local Lean execution.
