# Erdős Problem 556

**Left to Solve ID** `Erdos556.erdos_556`

Erdős Problem 556 (Bondy–Erdős): for all $n \ge 4$,
$$R(C_n; 3) \le 4n - 3.$$
The case $n = 3$ is excluded since $R(K_3; 3) = 17$. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/556.lean#L60) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos556.erdos_556)

## Reduction and accepted work

The selected conditional route is [Erdos556.erdos_556.R1](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/reductions/Erdos556.erdos_556.R1.lean) → [Erdos556.erdos_556.R1.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/reductions/Erdos556.erdos_556.R1.H2.R1.lean) → [Erdos556.erdos_556.R1.H3.R1](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/reductions/Erdos556.erdos_556.R1.H3.R1.lean). Each reduction derives its parent from its hypotheses; the open inputs are listed below.

Accepted [Erdos556.erdos_556.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/proofs/Erdos556.erdos_556.R1.H1.lean): OMA.R_Erdos556_erdos_556_R1.H1

Accepted [Erdos556.erdos_556.R1.H2.R1.H3](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/proofs/Erdos556.erdos_556.R1.H2.R1.H3.lean): An auxiliary count for the two arcs obtained by cutting a Hamilton cycle.
Consecutive positions cannot simultaneously satisfy `q` then `p`.
Only the first position can contribute an unmatched `p`.

## Remaining Lean goal

- `Erdos556.erdos_556.R1.H2.R1.H1`: [`OMA.R_Erdos556_erdos_556_R1_H2_R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/reductions/Erdos556.erdos_556.R1.H2.R1.lean#L1324-L1326) · [Wiki declaration](https://wiki.lefttosolve.com/api/decl/911443). n = 5: every 3-colouring of the edges of K_17 contains a monochromatic 5-cycle.

```lean
∀ c : Fin 3 → SimpleGraph (Fin 17), (⊤ : SimpleGraph (Fin 17)).IsEdgeColouring c → ∃ i, cycleGraph 5 ⊑ c i
```

- `Erdos556.erdos_556.R1.H2.R1.H2`: [`OMA.R_Erdos556_erdos_556_R1_H2_R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/reductions/Erdos556.erdos_556.R1.H2.R1.lean#L1329-L1331) · [Wiki declaration](https://wiki.lefttosolve.com/api/decl/911444). n = 7: every 3-colouring of the edges of K_25 contains a monochromatic 7-cycle.

```lean
∀ c : Fin 3 → SimpleGraph (Fin 25), (⊤ : SimpleGraph (Fin 25)).IsEdgeColouring c → ∃ i, cycleGraph 7 ⊑ c i
```

- `Erdos556.erdos_556.R1.H3.R1.H1`: [`OMA.R_Erdos556_erdos_556_R1_H3_R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/reductions/Erdos556.erdos_556.R1.H3.R1.lean#L13-L16) · [Wiki declaration](https://wiki.lefttosolve.com/api/decl/911447). Even n at least 9 (hence at least 10): every 3-edge-colouring of K_{4n-3}
contains a monochromatic n-cycle. The bound 4n-3 has slack in the even case
(the actual Ramsey number is eventually 2n).

```lean
∀ n : ℕ, 9 ≤ n → Even n → ∀ c : Fin 3 → SimpleGraph (Fin (4 * n - 3)), (⊤ : SimpleGraph (Fin (4 * n - 3))).IsEdgeColouring c → ∃ i, cycleGraph n ⊑ c i
```

- `Erdos556.erdos_556.R1.H3.R1.H2`: [`OMA.R_Erdos556_erdos_556_R1_H3_R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/reductions/Erdos556.erdos_556.R1.H3.R1.lean#L21-L24) · [Wiki declaration](https://wiki.lefttosolve.com/api/decl/911448). Odd n at least 9: every 3-edge-colouring of K_{4n-3} contains a monochromatic
n-cycle. This is the tight case: 4n-3 is best possible for odd n, and n = 9 is
the first open odd order.

```lean
∀ n : ℕ, 9 ≤ n → Odd n → ∀ c : Fin 3 → SimpleGraph (Fin (4 * n - 3)), (⊤ : SimpleGraph (Fin (4 * n - 3))).IsEdgeColouring c → ∃ i, cycleGraph n ⊑ c i
```

The displayed quantifiers and side conditions are the exact target. Names in this signature refer to this statement's namespace and definitions; similarly named sequences elsewhere are not identified with them. No reuse proof is proposed or checked with `oma.sh check`.

## Proof lead

Prove the finite Ramsey assertion by a structural analysis of three color classes on 17 vertices, or generate an exhaustive certificate for colorings avoiding a monochromatic 5-cycle. Quotient the search by vertex permutations and color permutations only with a proved symmetry-reduction lemma. The relation displayed is graph containment, so verify whether chords are allowed before encoding forbidden configurations. The sibling finite case is a 7-cycle on 25 vertices. The two infinite families need a structural Ramsey theorem for every n>=9, separately for even and odd n; finite enumeration of n=5,7 cannot establish those families. This is an unverified research lead. No computational range or certificate was tested or Lean-checked for this dossier.

## Verification

Checked 2026-12-07 against wiki index `11f4e7370d10c88084285a0edf6fa6345e013807`. The wiki problem and dossier endpoints were checked; the latter reported no existing dossier. The pinned upstream proof tree at main revision `17b53fc6e6af43569512a7bbb03f2e8452a7e810` contains none of the exact root and leaf paths: `proofs/Erdos556.erdos_556.lean`, `proofs/Erdos556.erdos_556.R1.H2.R1.H1.lean`, `proofs/Erdos556.erdos_556.R1.H2.R1.H2.lean`, `proofs/Erdos556.erdos_556.R1.H3.R1.H1.lean`, `proofs/Erdos556.erdos_556.R1.H3.R1.H2.lean`. The full source was not downloaded; the pinned declaration and indexed problem definitions/documentation are the evidence used here. Pending submissions and desk availability were not checked.
