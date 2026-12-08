# Erdős Problem 1052: Unitary perfect numbers — bound on 2-adic valuation

**Left to Solve ID** `Erdos1052.erdos_1052`

The question concerns the prime factorization structure of unitary perfect numbers and whether all such numbers satisfy a 2-adic valuation bound [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/main/statements/Erdos1052.erdos_1052.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos1052.erdos_1052)

## Reduction and accepted work

The selected conditional route is Erdos1052.erdos_1052.R1. Its reduction theorem composes the hypotheses; the leaves below are the remaining inputs on this route.

No accepted sibling proof file appears in the checked upstream proof tree. The reduction remains conditional on the listed leaves.

## Remaining Lean goal

- `Erdos1052.erdos_1052.R1.H2.R3.H2.R1.H3.R1.H2.R1.H2` · [Pinned declaration record 870238](https://wiki.lefttosolve.com/api/decl/870238). For unitary perfect numbers, there is an absolute bound A on the 2-adic valuation.

  ```lean
  ∃ A : ℕ, ∀ n : ℕ, Erdos1052.IsUnitaryPerfect n → 0 < padicValNat 2 n → 2 ^ padicValNat 2 n + 1 ∣ n / 2 ^ padicValNat 2 n → (∃ p : ℕ, p.Prime ∧ p ≠ 2 ∧ 2 ≤ n.factorization p) → padicValNat 2 n ≤ A
  ```

## Proof lead

For this leaf, construct unitary perfect numbers and analyze their structure using the multiplicative properties of unitary divisors. Show that the 2-adic valuation of any unitary perfect number is bounded by an absolute constant A. Key steps: (1) classify the form of n based on its prime factorization conditions, (2) bound v_2(n) using divisibility constraints from the hypothesis, and (3) derive a contradiction or direct bound from these conditions. This is an unverified research lead.

## Verification

Checked 2026-12-07 against [wiki index](https://wiki.lefttosolve.com/api/frontier/Erdos1052.erdos_1052). The problem record was open with openNeeded=1; the repository had no dossier at this path. No accepted proof sources were found in checked upstream revisions; no computation or Lean-checking was performed. [Frontier](https://wiki.lefttosolve.com/api/frontier/Erdos1052.erdos_1052)
