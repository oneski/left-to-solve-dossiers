# The factor-two question for the asymmetric traveling salesman problem

**Left to Solve ID** `atsp-subtour-factor-two`

The degree-constrained subtour relaxation of asymmetric TSP asks whether every feasible flow is at most twice the cost of some Hamiltonian cycle, once every feasible flow has positive cost. The indexed Lean root states that factor-two comparison for directed costs on `n ≥ 2` vertices.

[Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/165b91ca67fac19a4a8192970c67f941269b8333/statements/atsp-subtour-factor-two.lean#L51-L58) · [Wiki problem](https://wiki.lefttosolve.com/problem/atsp-subtour-factor-two) · [Wiki declaration](https://wiki.lefttosolve.com/api/decl/3231624)

## Reduction and accepted work

Indexed files: only `statements/atsp-subtour-factor-two.lean`. No reduction and no accepted proof. Frontier: `openNeeded=1`, `ready=0`, `reduced=False`. The module documentation uses the subtour LP of TCS-6590, notes that a Hamiltonian cycle supplies a feasible flow, and records that the feasible set is compact. No algorithm for finding the tour is required.

`OMA.S_atsp_subtour_factor_two.main` [#3231624] is open.

## Remaining Lean goal

The only open leaf is the root:

```lean
∀ (n : ℕ) (hn : 2 ≤ n) (c : Fin n → Fin n → ℝ), directedCosts c → (∀ y : Fin n → Fin n → ℝ, feasibleFlow y → 0 < flowCost c y) → ∀ x : Fin n → Fin n → ℝ, feasibleFlow x → ∃ order : Equiv.Perm (Fin n), cycleCost (lt_of_lt_of_le (by decide : 0 < (2 : ℕ)) hn) c order ≤ 2 * flowCost c x
```

The leaf is `ready=false`. The positivity hypothesis excludes the zero-cost case.

## Proof lead

A proof must, for every directed cost and every feasible flow, produce a permutation whose cycle cost is at most twice the flow cost. The usual route is to compare an optimal tour with an optimal subtour flow, then round a circulation. Unfold `directedCosts`, `feasibleFlow`, `flowCost`, and `cycleCost` first. A disproof would exhibit costs and a feasible flow whose cost is less than half of every tour. This lead is unverified.

## Verification

Checked 2026-12-23 against wiki index `f7239b762482fd2a64e09494420a69cd03eea23d` (built `2026-12-24T02:52:21.687Z`). Upstream commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53`. Declaration URL pointed at blob `165b91ca67fac19a4a8192970c67f941269b8333`. Indexed files: `statements/atsp-subtour-factor-two.lean`. `GET /api/dossier/atsp-subtour-factor-two` returned HTTP 404. Failure reports: 0. No Lean compilation and no `oma.sh check`. This file is a local draft only.
