# Decidability of termination for two-rule string rewriting systems

**Left to Solve ID** `two-rule-termination`

A string rewriting system with two rules `ℓ₁ → r₁`, `ℓ₂ → r₂` over a finite alphabet terminates if no infinite rewrite sequence exists from any string. The indexed problem, citing arXiv:2608.19397, asks whether termination is decidable for two-rule systems. It is stated as `ComputablePred` of `Terminates [R.1, R.2]`, with words over `ℕ`. Recalled here without a check: termination is undecidable for systems with three rules (Matiyasevich–Sénizergues), and is open already for one-rule systems.
[Wiki problem](https://wiki.lefttosolve.com/problem/two-rule-termination) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/7fb0f6d227202f1c09580199866a508570c2cd4b/statements/two-rule-termination.lean#L30-L31)

## Reduction and accepted work

There is no reduction file and no proof file. The root `OMA.S_two_rule_termination.main` [#3355393] is open. The statement file defines `Terminates` (3 declarations in total). This draft did not read it.

## Remaining Lean goal

The open leaf is `two-rule-termination`, declaration [#3355393]:

```lean
ComputablePred fun R : (List ℕ × List ℕ) × (List ℕ × List ℕ) => Terminates [R.1, R.2]
```

Words are lists over `ℕ`, so the alphabet is unbounded, but each instance uses finitely many letters. Check whether `Terminates` quantifies over all strings over `ℕ` or only over the letters occurring in the rules. The two readings agree for termination, but this should be confirmed.

## Proof lead

If the one-rule problem is indeed open, as recalled above, a positive answer for two rules would settle it too. A negative answer would need a new encoding, since the three-rule undecidability proof does not obviously compress. Neither direction is realistic. Feasible partial work: prove `ComputablePred` for restricted classes, such as length-preserving two-rule systems or rules whose left-hand sides do not overlap. A useful sanity lemma is that `Terminates [(ℓ, r)]` fails whenever `ℓ` is a factor of `r`. That would test the definition.

## Verification

Checked 2026-12-24 against wiki index commit `7fb0f6d227202f1c09580199866a508570c2cd4b` (`/api/info` snapshots before and after the evidence fetch, built 2026-12-25T03:21:15.254Z). Evidence: `/api/brief/two-rule-termination`, `/api/problem/two-rule-termination` (files: `statements/two-rule-termination.lean`; 3 declarations; progress open 1, solved 0, closed false), `/api/frontier/two-rule-termination` (openNeeded 1, settled false, disproved false), and declaration records `/api/decl/3355393`. Declaration URLs are pinned at `7fb0f6d227202f1c09580199866a508570c2cd4b`. `GET /api/dossier/two-rule-termination` returned HTTP 404. Upstream `main` was not fetched. No Lean compilation and no `oma.sh check` were run. This file is a local draft only.
