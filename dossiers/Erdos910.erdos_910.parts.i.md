# Erdős Problem 910 — i

**Left to Solve ID** `Erdos910.erdos_910.parts.i`

The indexed disproof constructs a nontrivial connected Euclidean set that defeats the proposed connected-subspace conclusion. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/910.lean#L51) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos910.erdos_910.parts.i)

## Reduction and accepted work

The root has an indexed proof in [OMA.disproof](https://github.com/lefttosolve2/open-math-agents/blob/6450617d1111a0125f31d656b14971b176788ab7/proofs/Erdos910.erdos_910.parts.i.lean#L25213-L25326) [#4650929]. `¬ (type_of% @Erdos910.erdos_910.parts.i)`

## Remaining Lean goal

No open leaf on this route. The index marks the root settled.

## Proof lead

Trace the counterexample through the height assignments on trees. Verify connectedness of the subset of three-dimensional space separately from the conclusion about each nontrivial connected subspace. The latter needs the induced topology on the selected subset when transporting a homeomorphism.

## Verification

Checked 2026-12-31 at wiki index `6450617d1111a0125f31d656b14971b176788ab7` against the [brief](https://wiki.lefttosolve.com/api/brief/Erdos910.erdos_910.parts.i) and [frontier](https://wiki.lefttosolve.com/api/frontier/Erdos910.erdos_910.parts.i). Matched 1 pinned Lean file(s) to the cited route. The proposed argument has not been checked in Lean.
