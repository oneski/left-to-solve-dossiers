# Local Langlands for general reductive groups (axiomatized via LocalLanglandsModel)

**Left to Solve ID** `wpc-local-langlands`

For every `LocalLanglandsModel` (an abstract structure packaging representations, parameters, component characters and L/epsilon factors), the parameter map is finite-to-one on irreducible smooth reps, lands in L-parameters, each L-parameter's fibre matches its component characters, and L/epsilon factors transfer. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/db8e14c76273a10ba83031a530acc7013d906632/statements/wpc-local-langlands.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/wpc-local-langlands)

## Reduction and accepted work

The checked wiki record contains the root statement and no reduction or accepted proof file. The open goal is the root declaration itself.

## Remaining Lean goal

- `wpc-local-langlands` · [Lean declaration 1192641](https://wiki.lefttosolve.com/api/decl/1192641) (`OMA.S_wpc_local_langlands.main`). The full goal is in the [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/db8e14c76273a10ba83031a530acc7013d906632/statements/wpc-local-langlands.lean).

## Proof lead

The statement is axiomatic: `LocalLanglandsModel` has no field conditions, so the theorem as written asserts the conclusions for *every* such model, regardless of whether it models the real conjecture; i.e. the theorem is a universally-quantified proposition with no premises, making it false for most trivial models (e.g. take `Representation = Unit`, `parameterMap` constant, `isLParameter` false — then `isLParameter (parameterMap r)` fails). The theorem is vacuously too strong and almost certainly **false as stated**; a proof is impossible. The correct formalization would add hypotheses tying the model to actual reductive-group data, or state it conditionally. Flag: `main` is likely a stub placeholder; a counterexample exists via `LocalLanglandsModel` with `Representation := Unit, isIrreducibleSmooth := fun _ => True, parameterMap := fun _ => default, isLParameter := fun _ => False`; then `isLParameter (parameterMap r) = False` but `isIrreducibleSmooth r = True`, breaking the second conjunct. The dossier should note this Lean statement does not match the actual conjecture. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `db8e14c76273a10ba83031a530acc7013d906632`. The wiki reported no existing dossier. Upstream revision `d3b1933a9c2d34036bcfd130ce02211b57c31ed1` has no file at `proofs/wpc-local-langlands.lean`. The checks cover the indexed declarations and exact proof paths. The proposed lead was not Lean-checked. Pending submissions and desk availability were not checked. [Wiki record](https://wiki.lefttosolve.com/api/problem/wpc-local-langlands)
