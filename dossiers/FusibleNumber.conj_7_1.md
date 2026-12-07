# Main conjecture on fusible numbers

**Left to Solve ID** `FusibleNumber.conj_7_1`

Establish the gap recursion conjecture for fusible numbers. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Paper/FusibleNumber.lean#L72) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/FusibleNumber.conj_7_1)

Root statement (in its declaration context):

```lean
theorem conj_7_1 (x y q : ℚ) (n : ℕ) (fus_x : IsFusible x) (fus_y : IsFusible y) (lt : x < y)
    (nmem_Ioo : ∀ z, IsFusible z → z ∉ Set.Ioo x y) :
    let m := y - x
    let ℓ (n : ℕ) := y + 1 - m / 2 ^ n
    IsFusible q → q ∈ Set.Ico (ℓ n) (ℓ (n + 1)) → IsFusible (2 * q - 1 - x - (2 - 1 / 2 ^ n) * m)
```

## Reduction and accepted work

The selected conditional route reduces the root to the exact open inputs below; its reduction is not itself a proof of those inputs. [R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/FusibleNumber.conj_7_1.R1.lean)

Accepted proof files on this route include [R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/FusibleNumber.conj_7_1.R1.H1.lean).

The indexed accepted solutions contribute as follows:

- [FusibleNumber.conj_7_1.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/FusibleNumber.conj_7_1.R1.H1.lean#L140-L141): `OMA.solution` has target `OMA.R_FusibleNumber_conj_7_1_R1.H1`. Base reflection invariant (`n = 0, q = x + 1` instance of Conjecture 7.1 for `x > 0`): for every positive fusible number `x` and its fusible successor `y`, `2 * x + 1 - y` is fusible.

These are indexed declaration checks; full proof bodies were not independently downloaded or compiled.

## Remaining Lean goal

- `FusibleNumber.conj_7_1.R1.H2` · [Lean declaration 926182](https://wiki.lefttosolve.com/api/decl/926182).

```lean
∀ (x y q : ℚ) (n : ℕ), 0 < x → x < y → FusibleNumber.IsFusible x → FusibleNumber.IsFusible y → (∀ z, FusibleNumber.IsFusible z → z ∉ Set.Ioo x y) → FusibleNumber.IsFusible q → q ∈ Set.Ioo (y + 1 - (y - x) / 2 ^ n) (y + 1 - (y - x) / 2 ^ (n + 1)) → FusibleNumber.IsFusible (2 * q - 1 - x - (2 - 1 / 2 ^ n) * (y - x))
```

## Proof lead

Rewrite q in the indicated successive dyadic subinterval of (y,y+1). Seek a desubdivision lemma expressing the affine target as a fusion of known fusible numbers, using the absence of fusibles between x and y. Closure under fusion only proves forward constructions; the needed inverse structural lemma is the central unresolved step. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80`. The wiki reported no existing dossier. Upstream revision `d7700836f6df0023beff5a609bf4f23ca80e080d` has no file at `proofs/FusibleNumber.conj_7_1.lean`, `proofs/FusibleNumber.conj_7_1.R1.H2.lean`. The checks cover the indexed declarations and exact proof paths. [Frontier](https://wiki.lefttosolve.com/api/frontier/FusibleNumber.conj_7_1)

Desk availability and pending submissions were not checked. No reuse proof was proposed or run through `oma.sh check`; no Lean compilation was performed for this dossier.
