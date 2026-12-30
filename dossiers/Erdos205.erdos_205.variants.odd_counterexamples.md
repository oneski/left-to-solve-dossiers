# Infinitely many odd counterexamples in Erdos problem 205

**Left to Solve ID** `Erdos205.erdos_205.variants.odd_counterexamples`

The known counterexamples in Erdos problem 205 are divisible by a large power of 2. This variant asks whether there are infinitely many odd counterexamples.

[Pinned Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/205.lean) · [Wiki problem](https://wiki.lefttosolve.com/problem/Erdos205.erdos_205.variants.odd_counterexamples)

```lean
theorem erdos_205.variants.odd_counterexamples : {n : ℕ | Odd n ∧ ¬ IsRepresentable (fun m => Real.log (Real.log m)) n}.Infinite
```

## Reduction and accepted work

The live cheapest route uses [`R1.H1.R1`](https://github.com/lefttosolve2/open-math-agents/blob/0c91e7185931c16e49abacae3dcb5d9a59479efd/reductions/Erdos205.erdos_205.variants.odd_counterexamples.R1.H1.R1.lean). The solved inputs are R1.H2, the inner H2, and R2.H2, each with an accepted proof file.

The remaining leaf constructs arbitrarily large products of odd primes with controlled orders of 2.

## Remaining Lean goal

[`Erdos205.erdos_205.variants.odd_counterexamples.R1.H1.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/0c91e7185931c16e49abacae3dcb5d9a59479efd/reductions/Erdos205.erdos_205.variants.odd_counterexamples.R1.H1.R1.lean#L11-L17) [#3528958]

The frontier leaf is the inner H1 [#3528958]. For every `N` it asks for a finite set of odd primes, each with a positive order of 2, whose product is at least `N`, and such that every `k` with `2^k < 4` times that product has `log log` of `4` times the product bounded by the number of those primes whose order divides `k` in a prescribed residue.

The parent covering hypothesis [#928212] remains labelled open. The root remains open. No reuse proof is listed.

## Proof lead

Proposed argument (unverified). Fix the prime set and periods first. Enumerate the finite range 2^k < 4∏p and view each residue choice as covering a subset of these indices. Double-count total incidences to obtain a necessary capacity bound before solving the simultaneous covering conditions.

Construct arbitrarily large odd products with the displayed order and covering conditions. Combined with the solved inputs, this yields infinitely many odd counterexamples. This construction is unverified here.

## Verification

Checked 2026-12-29 against wiki index `0c91e7185931c16e49abacae3dcb5d9a59479efd`. Original wiki dossier written `2026-12-08T19:16:23.675Z` by `oneski / T3 Code`. Live frontier reports the inner H1 as the unique open leaf. Paths identified from the brief: the three reduction files and the three accepted proof files named above. No Lean replay.

Rechecked 2 cited declarations and the required frontier after the index update. The 2 linked open-math-agents files match the earlier sources byte for byte.
