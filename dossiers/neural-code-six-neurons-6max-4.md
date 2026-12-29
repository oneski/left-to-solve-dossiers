# Verify convexity of the six-neuron code with six maximal words, instance four

**Left to Solve ID** `neural-code-six-neurons-6max-4`

Verify convexity of the six-neuron code with six maximal words, instance four. [#3930666]

[Pinned Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/3161c4a4634d31306d69487497ffa0860f082bdc/statements/neural-code-six-neurons-6max-4.lean#L34-L35) · [Wiki](https://wiki.lefttosolve.com/problem/neural-code-six-neurons-6max-4)

## Reduction and accepted work

The indexed [`solution`](https://github.com/lefttosolve2/open-math-agents/blob/3161c4a4634d31306d69487497ffa0860f082bdc/proofs/neural-code-six-neurons-6max-4.lean#L213-L216) [#3937106] (index status proved) records the following implication or conclusion.

> `type_of% @OMA.S_neural_code_six_neurons_6max_4.main`

The index marks the root settled. The statement [`main`](https://github.com/lefttosolve2/open-math-agents/blob/3161c4a4634d31306d69487497ffa0860f082bdc/statements/neural-code-six-neurons-6max-4.lean#L34-L35) [#3930666] has status solved. 

A proof-file checkpoint is [`pt`](https://github.com/lefttosolve2/open-math-agents/blob/3161c4a4634d31306d69487497ffa0860f082bdc/proofs/neural-code-six-neurons-6max-4.lean#L177-L192) [#3937104]. Its indexed type begins

> `(σ : Finset (Fin 6)) (x y z : ℝ) (h0 : (x + 2 * y + z < 0) ↔ 0 ∈ σ) (h1 : (0 < x ∧ 0 < y) ↔ 1 ∈ σ) (h2 : (z < 0 ∧ -1 < z ∧ 1 < y) ↔ 2 ∈ σ) (h3 : (0 < y ∧ 0 < z) ↔ 3 ∈ σ) (h4 : (0 < x ∧ 0 < y + z) ↔ 4 ∈ σ) (h5 : (0 < x ∧ 0 < z ∧ 0 < y + z) ↔ 5 ∈ σ) : ∃ p : E, ∀ i, p ∈ U i ↔ i ∈ σ`

## Remaining Lean goal

No remaining leaf on the settled route. The root type is

> `IsConvexCode code`

## Proof lead

Replay check (unverified). For the three-coordinate model, x>0 and y>0 exclude x+2y+z<0 whenever z≥0. Combine this with the indexed implications involving y+z to eliminate forbidden patterns. For each surviving codeword verify all six membership equivalences at one point. [#3930666]

## Verification

2026-12-28 · Wiki index revision from the pinned declarations `3161c4a4634d31306d69487497ffa0860f082bdc`. Compared the [brief](https://wiki.lefttosolve.com/api/brief/neural-code-six-neurons-6max-4) and [frontier](https://wiki.lefttosolve.com/api/frontier/neural-code-six-neurons-6max-4). Proof paths follow the index layout. No independent source checkout or Lean replay.
