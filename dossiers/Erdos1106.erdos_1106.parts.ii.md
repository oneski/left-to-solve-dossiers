# Erdős Problem 1106 — ii

**Left to Solve ID** `Erdos1106.erdos_1106.parts.ii`

Eventually, the product of the first n partition numbers has more than n distinct prime divisors. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/1106.lean#L51) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos1106.erdos_1106.parts.ii)

## Reduction and accepted work

Follow the root through the pinned reduction chain below. Each reduction proves its parent only assuming its hypotheses; accepted sibling proofs discharge only their own branches. `Erdos1106.erdos_1106.parts.ii.R1.H1` discharges Partition positivity and prime-witness bridge: existence of `> n` primes each dividing some
`Nat.partitionNumber i` (`1 ≤ i ≤ n`) implies `Erdos1106.erdos_1106.parts.ii`. [R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Erdos1106.erdos_1106.parts.ii.R1.lean)

Accepted proof files on this route include [R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/Erdos1106.erdos_1106.parts.ii.R1.H1.lean).

## Remaining Lean goal

- `Erdos1106.erdos_1106.parts.ii.R1.H2` · [Lean declaration 880486](https://wiki.lefttosolve.com/api/decl/880486).

```lean
∃ N : ℕ, ∀ n : ℕ, N ≤ n → ∃ S : Finset ℕ, n < S.card ∧ ∀ p ∈ S, p.Prime ∧ ∃ i : ℕ, 1 ≤ i ∧ i ≤ n ∧ p ∣ Nat.partitionNumber i
```

## Proof lead

Let S be the union of primeFactors of partitionNumber i for 1≤i≤n. The required new theorem is eventually n<S.card. A useful first lemma bounds the product of these partition values using their valuations at primes in S; ordinary infinitude of partition prime divisors is too weak. No Lean proof or computation was executed for this dossier. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80`. The wiki reported no existing dossier. Upstream revision `d7700836f6df0023beff5a609bf4f23ca80e080d` has no file at `proofs/Erdos1106.erdos_1106.parts.ii.lean`, `proofs/Erdos1106.erdos_1106.parts.ii.R1.H2.lean`. The checks cover the indexed declarations and exact proof paths in the supplied upstream tree snapshot. Full Lean source was not downloaded; the wiki declaration records are the source evidence. No reuse candidate was downloaded or checked with `oma.sh check`. Pending submissions and desk availability were not checked. [Frontier](https://wiki.lefttosolve.com/api/frontier/Erdos1106.erdos_1106.parts.ii)
