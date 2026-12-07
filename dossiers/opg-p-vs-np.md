# P vs. NP

**Left to Solve ID** `opg-p-vs-np`

State the problem EXACTLY as the source states it: same quantifiers, same ranges, no simplification. Do not prove it here: the theorem body stays `sorry`. A person reviews the translation before merging. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/statements/opg-p-vs-np.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/opg-p-vs-np)

## Reduction and accepted work

The selected conditional route is listed below; its open hypotheses must be supplied before its conclusion can be used. The indexed solved inputs contribute: `OMA.R_opg_p_vs_np_R1.H1`: Prop := (∃ (d : ℕ) (R : List Bool × List Bool → Bool) (L : List Bool → Bool), IsPolyTimeVerifier R ∧ (∀ x w : List Bool, R (x, w) = true → w.length = x.length ^ d + d) ∧ (∀ x : List Bool, L x = true ↔ ∃ w : List Bool, w.length = x.length ^ d + d ∧ R (x, w) = true) ∧ ¬ IsPolyTimeDecision L) → (PClass ≠ NPClass). [R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/opg-p-vs-np.R1.lean)

Accepted proof files on this route include [R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/opg-p-vs-np.R1.H1.lean).

## Remaining Lean goal

- `opg-p-vs-np.R1.H2` · [Lean declaration 1020126](https://wiki.lefttosolve.com/api/decl/1020126).

```lean
∃ (d : ℕ) (R : List Bool × List Bool → Bool) (L : List Bool → Bool), IsPolyTimeVerifier R ∧ (∀ x w : List Bool, R (x, w) = true → w.length = x.length ^ d + d) ∧ (∀ x : List Bool, L x = true ↔ ∃ w : List Bool, w.length = x.length ^ d + d ∧ R (x, w) = true) ∧ ¬ IsPolyTimeDecision L
```

## Proof lead

The leaf needs a decidable Boolean language with a polynomial verifier and no polynomial decision procedure. First formalise the exact machine model behind both predicates; diagonalisation over all algorithms does not preserve polynomial verification. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80`. The wiki reported no existing dossier. Upstream revision `d7700836f6df0023beff5a609bf4f23ca80e080d` has no file at `proofs/opg-p-vs-np.lean`, `proofs/opg-p-vs-np.R1.H2.lean`. The checks cover the indexed declarations and exact proof paths using the downloaded upstream tree. Full Lean sources were not compiled locally; no `oma.sh check`, witness computation, desk availability check, or pending-submission check was performed. No reuse proof is asserted to match this leaf. [Frontier](https://wiki.lefttosolve.com/api/frontier/opg-p-vs-np)
