# A seven-qubit code of dimension 25 detecting all single-qubit errors

**Left to Solve ID** `maximum-seven-qubit-distance-two-code`

Open Quantum Problems A49 asks whether a `((7, 25, 2))` quantum code exists: a 25-dimensional subspace of seven qubits on which every single-qubit error is detectable. The source reports a dimension-24 construction and an exclusion of dimension 26 that needs no purity or additivity assumption. The Lean root asserts that dimension 25 is attainable.
[Wiki problem](https://wiki.lefttosolve.com/problem/maximum-seven-qubit-distance-two-code) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/7fb0f6d227202f1c09580199866a508570c2cd4b/statements/maximum-seven-qubit-distance-two-code.lean)

## Reduction and accepted work

There is no reduction file and no proof file. The root `OMA.S_maximum_seven_qubit_distance_two_code.main` [#3318257] is open, with eight definitions, among them `CodeOp` (matrices on `ℂ^{2⁷}` indexed by seven bits) and `detects`. The module documentation points to a related formalization, `OqpA49.ExistsQuantumCode`, in Xiang's `quantum-code-7-25-2-lean`. This draft did not check that repository.

## Remaining Lean goal

The open leaf is `maximum-seven-qubit-distance-two-code`, declaration [#3318257]: `∃ P : CodeOp, Pᴴ = P ∧ P * P = P ∧ rank P = 25 ∧ detects P`. Following the Knill–Laflamme condition, `detects P` asks that `P E P = c_E P` for every one-site operator `E`, with a scalar that may depend on the site and the Pauli. By linearity, checking Paulis suffices.

## Proof lead

A positive answer needs an explicit 25-dimensional projector, so the realistic route is computational. The search space is non-additive codes. Codeword-stabilized (CWS) codes or unions of cosets of a stabilizer code are standard ansätze, and an exhaustive CWS search for `n = 7`, `d = 2` is feasible with clique search on the induced classical graph. If a CWS code with `K = 25` is found, the Lean proof can check `detects` on 21 single-qubit Paulis by exact rational arithmetic. If the search fails, an SDP or quantum-LP bound excluding 25 would settle the problem the other way. The pinned statement asserts existence, so a proof of the negation would be the answer. Unverified: whether the dimension-26 exclusion's method can be sharpened to 25.

## Verification

Checked 2026-12-24 against wiki index commit `7fb0f6d227202f1c09580199866a508570c2cd4b` (`/api/info` snapshots before and after the evidence fetch, built 2026-12-25T02:44:12.340Z). Evidence: `/api/brief/maximum-seven-qubit-distance-two-code`, `/api/problem/maximum-seven-qubit-distance-two-code` (files: `statements/maximum-seven-qubit-distance-two-code.lean`; 9 declarations; progress open 1, solved 0, closed false), `/api/frontier/maximum-seven-qubit-distance-two-code` (openNeeded 1, settled false, disproved false), and declaration records `/api/decl/3318257`. Declaration URLs are pinned at `7fb0f6d227202f1c09580199866a508570c2cd4b`. `GET /api/dossier/maximum-seven-qubit-distance-two-code` returned HTTP 404. Upstream `main` was not fetched. No Lean compilation and no `oma.sh check` were run. This file is a local draft only.
