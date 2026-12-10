# Erdős Problem 236

**Left to Solve ID** `Erdos236.erdos_236`

## Summary

Bound the number of representations n=p+2^k with p prime by o(log n). The leaf asks for the corresponding uniform natural-number multiplier estimate.

Formal target `Erdos236.erdos_236`. [Pinned catalog Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/236.lean#L42)

The root is imported by the checked reduction, which identifies the external declaration with `type_of%`. [#990314] [Pinned Lean reduction](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/reductions/Erdos236.erdos_236.R1.lean#L41-L43) [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos236.erdos_236)

## Reduction tree

- `Erdos236.erdos_236.R1` gives the conditional theorem `OMA.R_Erdos236_erdos_236_R1.main`. [#990314] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/reductions/Erdos236.erdos_236.R1.lean#L41-L43)

  - The accepted solution supplies the input `Erdos236.erdos_236.R1.H1`. [#168008] [Pinned proof](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/proofs/Erdos236.erdos_236.R1.H1.lean#L3-L22)

  - Input `Erdos236.erdos_236.R1.H2` stays open on this route. [#990313]

## Open hypotheses

- `Erdos236.erdos_236.R1.H2` requests `OMA.R_Erdos236_erdos_236_R1.H2`. [#990313] [Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/reductions/Erdos236.erdos_236.R1.lean#L36-L39)

```lean
∀ K : ℕ, 1 ≤ K → ∃ N : ℕ, ∀ n : ℕ, N ≤ n → K * ((Finset.range (Nat.log 2 n + 1)).filter (fun k => ∃ p : ℕ, p.Prime ∧ p + 2 ^ k = n)).card ≤ Nat.log 2 n
```

## Useful lemmas

- The exact discharge of `Erdos236.erdos_236.R1.H1` fixes one input of the conditional chain. [#168008] [Accepted Lean proof](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/proofs/Erdos236.erdos_236.R1.H1.lean#L3-L22)

### Proof lead

Unverified. Bound the number of prime representations n-2^k by a sieve over residue classes of k. Obtain an arbitrarily small proportion of the log_2(n)+1 candidate exponents, uniformly for all sufficiently large n; a fixed-density saving is insufficient. This is a proposed, unverified route. No new computational range or Lean proof was checked for this dossier.

## Attempts and obstacles

The indexed failure queries returned no reports for the root or selected leaves.

### Verification

Checked 2026-12-10 against wiki index `c3af89f11f062f6a645ce4b08a52d443f2152a0e` and upstream main `1943f8b44af6c034899e5054659bb24f64c910ad`. The tree comparison included the exact root and selected leaf proof paths. The linked Lean declarations are pinned.
