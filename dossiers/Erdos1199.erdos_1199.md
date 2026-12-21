## Summary
For every coloring ℕ → Fin 2, [Erdős 1199](https://www.erdosproblems.com/1199) asks for an infinite set A whose entire sumset A+A has one color. Doubles count. The [direct proof](https://github.com/lefttosolve2/open-math-agents/blob/cb2942d5740e87773c52e473760056bed58a3350/proofs/Erdos1199.erdos_1199.lean) [#118228] tests whether each color equals 1 and recovers equality in Fin 2 from the Boolean result.

## Reduction tree
R1 [#914897] applies the conversion lemma [#914895] to an increasing sequence with c(aᵢ+aⱼ) constant for i ≤ j [#914896]. Its range is infinite, and commutativity handles the other order. The [nested reduction](https://github.com/lefttosolve2/open-math-agents/blob/cb2942d5740e87773c52e473760056bed58a3350/reductions/Erdos1199.erdos_1199.R1.H2.R1.lean) [#914894] uses a four-color finite-sums theorem [#914892] and a separate oscillation case [#914893].

## Open hypotheses
Both R1 inputs and both nested inputs are solved. In particular, the oscillation condition belongs to the special case and imposes no restriction on the original coloring.

## Useful lemmas
Encode (c(n), c(2n)) as one of four colors. On the sequence from [#914892] this pair is fixed for all nonempty finite sums of distinct indices. If its coordinates agree, use the first coordinate on {i,j} for i < j and the second on {i} for the diagonal. Repeating an index in a finite set would lose precisely this distinction.

## Attempts and obstacles
If the coordinates differ, complement colors as needed to make sums true and doubles false. For [#914893] every positive d and every N must admit k ≥ N with c(dk) ≠ c(dN). Failure gives a constant tail on multiples of d, so aᵢ = d(N+i+1) already works. Otherwise apply the oscillation case and undo the complement. The failure query returned no entries. No independent Lean build was run.
