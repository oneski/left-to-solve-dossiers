# Erdős Problem 643 — i

**Left to Solve ID** `Erdos643.erdos_643.parts.i`

Estimate the edge threshold forcing two disjoint pairs of uniform edges with the same union. [#3154349]

[Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/643.lean#L56) · [Wiki](https://wiki.lefttosolve.com/problem/Erdos643.erdos_643.parts.i)

## Reduction and accepted work

The [final theorem](https://github.com/lefttosolve2/open-math-agents/blob/e34b8236d24dbdc79db6aae53a3fdc11c6303125/proofs/Erdos643.erdos_643.parts.i.lean#L13173-L13190) [#3154349] uses the explicit answer defined immediately above it. For fixed uniformity t the comparison function is n at t = 1, n^(3/2)/2 at t = 2 and n^(t−1)/(t−1)! for t ≥ 3. The theorem takes identification of the upstream answer with that function as an explicit input.

## Remaining Lean goal

The frontier is settled with no remaining leaf. The answer is an asymptotic equivalent for each fixed t. No uniformity in growing t is asserted.

## Proof lead

Unverified proof or audit lead

Audit the t = 2 branch separately. In the case of two-element edges, two distinct decompositions of a four-point union into disjoint edges produce an alternating four-cycle. Conversely the two alternating matchings in a four-cycle have equal union. Check the conversion from a maximum size avoiding that pattern to a forcing threshold by adding one, then show this shift vanishes after division by n^(3/2)/2.

## Verification

No failure reports were indexed for the root or the required leaves at review.

Checked 2026-12-27 against wiki index `e34b8236d24dbdc79db6aae53a3fdc11c6303125` using the current brief, frontier and pinned declarations. The proposed steps have not been Lean-checked.
