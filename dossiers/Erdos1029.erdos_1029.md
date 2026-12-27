## Summary

Finite graph certificates for a diagonal Ramsey lower bound

**Left to Solve ID** `Erdos1029.erdos_1029`

[Erdős problem 1029](https://www.erdosproblems.com/1029) asks whether the diagonal Ramsey number divided by k·2^(k/2) tends to infinity. The Google DeepMind Formal Conjectures statement requires eventual growth beyond every fixed multiplier.

[Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/1029.lean#L48) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos1029.erdos_1029)

Current route · [`Erdos1029.erdos_1029.R1.H1.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/Erdos1029.erdos_1029.R1.H1.R1.H2.R1.lean#L34-L47) [#851050] [`Erdos1029.erdos_1029.R1.H2.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/Erdos1029.erdos_1029.R1.H2.R1.H2.R1.lean#L33-L46) [#851086]

## Reduction tree

The two leaves use k = 4s and k = 4s + 2. In both, n = a·k·2^(k/2) and one seeks a finite sample of graphs on n + m vertices. Avoiding designated events must leave at most m monochromatic k-sets. One solved step converts the exponential inequality into a local lemma parameter [source](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/Erdos1029.erdos_1029.R1.H1.R1.H2.R1.lean#L29-L31) [#851049]. Another bounds the mass of samples with too many bad sets under a strict weighted first moment hypothesis [source](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/Erdos1029.erdos_1029.R1.H1.R1.H2.R2.lean#L32-L41) [#851053].

## Open hypotheses

**`Erdos1029.erdos_1029.R1.H1.R1.H2.R1.H2`** [declaration](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/Erdos1029.erdos_1029.R1.H1.R1.H2.R1.lean#L34-L47) [#851050]

```lean
∀ a : ℕ, ∃ N : ℕ, ∀ s : ℕ, N ≤ s → let k := 2 * (2 * s) let n := a * (k * 2 ^ (2 * s)) ∃ (m M K D : ℕ) (g : Fin M → SimpleGraph (Fin (n + m))) (I : Finset (Fin K)) (E : Fin K → Finset (Fin M)) (Γ : Fin K → Finset (Fin K)) (p : ℝ), 0 < M ∧ 0 ≤ p ∧ Real.exp 1 * p * ((D : ℝ) + 1) ≤ 1 ∧ (∀ i ∈ I, Γ i ⊆ I ∧ (Γ i).card ≤ D) ∧ (∀ i ∈ I, ∀ S ⊆ I, i ∉ S → Disjoint S (Γ i) → (((E i).filter (fun ω => ∀ j ∈ S, ω ∉ E j)).card : ℝ) ≤ p * ((((Finset.univ : Finset (Fin M)).filter (fun ω => ∀ j ∈ S, ω ∉ E j)).card : ℝ))) ∧ (∀ ω : Fin M, (∀ i ∈ I, ω ∉ E i) → {S : Finset (Fin (n + m)) | (g ω).IsNClique k S ∨ (g ω)ᶜ.IsNClique k S}.ncard ≤ m)
```

**`Erdos1029.erdos_1029.R1.H2.R1.H2.R1.H2`** [declaration](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/Erdos1029.erdos_1029.R1.H2.R1.H2.R1.lean#L33-L46) [#851086]

```lean
∀ a : ℕ, ∃ N : ℕ, ∀ s : ℕ, N ≤ s → let k := 2 * (2 * s + 1) let n := a * (k * 2 ^ (2 * s + 1)) ∃ (m M K D : ℕ) (g : Fin M → SimpleGraph (Fin (n + m))) (I : Finset (Fin K)) (E : Fin K → Finset (Fin M)) (Γ : Fin K → Finset (Fin K)) (p : ℝ), 0 < M ∧ 0 ≤ p ∧ Real.exp 1 * p * ((D : ℝ) + 1) ≤ 1 ∧ (∀ i ∈ I, Γ i ⊆ I ∧ (Γ i).card ≤ D) ∧ (∀ i ∈ I, ∀ S ⊆ I, i ∉ S → Disjoint S (Γ i) → (((E i).filter (fun ω => ∀ j ∈ S, ω ∉ E j)).card : ℝ) ≤ p * ((((Finset.univ : Finset (Fin M)).filter (fun ω => ∀ j ∈ S, ω ∉ E j)).card : ℝ))) ∧ (∀ ω : Fin M, (∀ i ∈ I, ω ∉ E i) → {S : Finset (Fin (n + m)) | (g ω).IsNClique k S ∨ (g ω)ᶜ.IsNClique k S}.ncard ≤ m)
```

## Useful lemmas

Proposed steps for [`Erdos1029.erdos_1029.R1.H1.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/Erdos1029.erdos_1029.R1.H1.R1.H2.R1.lean#L34-L47) [#851050] [`Erdos1029.erdos_1029.R1.H2.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/Erdos1029.erdos_1029.R1.H2.R1.H2.R1.lean#L33-L46) [#851086] (unverified)

For [#851050] and [#851086] first formalize a common construction for even k ≥ 4 with m = 0 as a test of the conditional counting clause. Index samples by all Boolean assignments to unordered pairs. Take an event per k-set that all its internal edges have one color. Put in its neighbourhood all other k-sets sharing at least two vertices. Fixing every bit outside the given set of internal edges determines avoidance of any collection of non-neighbours. On each surviving fibre exactly two of the 2^choose(k,2) internal assignments cause the event. Summing over fibres proves the required inequality even when no fibre survives.

For n ≥ k, the number of neighbours plus one is at most choose(k,2)·choose(n−2,k−2), by marking a shared pair. Substitute this bound and p = 2^(1−choose(k,2)) before attempting the exponential inequality. For the same samples with m > 0 one could instead count only a subset of events and budget the remaining monochromatic sets for deletion.

## Attempts and obstacles

The remaining obligations on this route are [`Erdos1029.erdos_1029.R1.H1.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/Erdos1029.erdos_1029.R1.H1.R1.H2.R1.lean#L34-L47) [#851050] [`Erdos1029.erdos_1029.R1.H2.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/Erdos1029.erdos_1029.R1.H2.R1.H2.R1.lean#L33-L46) [#851086]. No failures were indexed along this route. The elementary neighbourhood estimate grows too large for arbitrary fixed multipliers. Allowing m deletions also enlarges the graph to n + m vertices. A successful argument must control that tradeoff and the residual count for every avoiding sample. The proposed argument has not been Lean-checked.

Verified 2026-12-27 against wiki index `8f28ef159670fc0b6fca72fc12a84ca132752313` using the brief, frontier and pinned declaration records.
