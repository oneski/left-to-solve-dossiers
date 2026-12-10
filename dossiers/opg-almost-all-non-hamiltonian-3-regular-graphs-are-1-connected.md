## Summary

**Left to Solve ID** `opg-almost-all-non-hamiltonian-3-regular-graphs-are-1-connected`. The root asks whether the proportion of non-Hamiltonian cubic graphs counted by NH that also lie in the bridge family NHB tends to one. [#1303950]

```lean
Tendsto (fun n : ℕ => (NHB n : ℝ) / NH n) atTop (𝓝 1)
```

## Reduction tree

- `opg-almost-all-non-hamiltonian-3-regular-graphs-are-1-connected.R1` derives the root from `H1` [#1130351] and `H2` [#1130352]. [#1130353]
- The accepted `OMA.solution` for `opg-almost-all-non-hamiltonian-3-regular-graphs-are-1-connected.R1.H1` discharges this input with type `OMA.R_opg_almost_all_non_hamiltonian_3_regular_graphs_are_1_connected_R1.H1`. [#1130351] [#872963]

## Open hypotheses

- `opg-almost-all-non-hamiltonian-3-regular-graphs-are-1-connected.R1.H2` [#1130352]

```lean
∀ m : ℕ, 1 ≤ m → ∃ N₀ : ℕ, ∀ n ≥ N₀, 1 ≤ OMA.S_opg_almost_all_non_hamiltonian_3_regular_graphs_are_1_connected.NH n ∧ m * OMA.S_opg_almost_all_non_hamiltonian_3_regular_graphs_are_1_connected.NHB n ≤ (m + 1) * OMA.S_opg_almost_all_non_hamiltonian_3_regular_graphs_are_1_connected.NH n ∧ m * OMA.S_opg_almost_all_non_hamiltonian_3_regular_graphs_are_1_connected.NH n ≤ (m + 1) * OMA.S_opg_almost_all_non_hamiltonian_3_regular_graphs_are_1_connected.NHB n
```

## Useful lemmas

Construct a switching estimate bounding the bridgeless non-Hamiltonian family by a vanishing fraction of NH. Show eventual positivity of NH separately, then convert the counting estimates to the two exact integer inequalities for each m. This is a proposed proof route. [#1130352]

## Attempts and obstacles

- Report `b297b157965d1ab738dc6a2e` on `opg-almost-all-non-hamiltonian-3-regular-graphs-are-1-connected`: The prior root triage confirmed the reduction and an accepted earlier input. It did not establish the asymptotic comparison of the remaining graph counts. [#1130352]

Checked 2026-12-10 against wiki index `cfa750bce968b6cda228a86a84b8e414d77839a1` and upstream main `bf6001ed4897f9780f831c32e28784894ec10787`. Compared the hash-verified tracked sources and checked these absent proof paths: `proofs/opg-almost-all-non-hamiltonian-3-regular-graphs-are-1-connected.lean`, `proofs/opg-almost-all-non-hamiltonian-3-regular-graphs-are-1-connected.R1.H2.lean`. No independent Lean build was run.
