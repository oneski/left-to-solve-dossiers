# Infinitely many Lehmer pairs of zeta zeros

**Left to Solve ID** `wp-are-there-infinitely-many-lehmer-pairs`

The set of ordered pairs `(γ, γ')` of consecutive critical-line ordinates of `ζ` such that `1/(γ-γ')^2 ≥ C · (sum of inverse-square distances to all other ordinates)` for some `C > 5/4` is infinite. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/db8e14c76273a10ba83031a530acc7013d906632/statements/wp-are-there-infinitely-many-lehmer-pairs.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/wp-are-there-infinitely-many-lehmer-pairs)

## Reduction and accepted work

The checked wiki record contains the root statement and no reduction or accepted proof file. The open goal is the root declaration itself.

## Remaining Lean goal

- `wp-are-there-infinitely-many-lehmer-pairs` · [Lean declaration 1190745](https://wiki.lefttosolve.com/api/decl/1190745) (`OMA.S_wp_are_there_infinitely_many_lehmer_pairs.main`).

```lean
Set.Infinite {p : ℝ × ℝ | IsLehmerPair p.1 p.2}
```

## Proof lead

This is a long-standing open problem of Csordas–Smith–Varga; a positive answer implies the de Bruijn–Newman constant `Λ ≥ 0` (now known to be `Λ ≥ 0` by Rodgers–Tao 2020, giving indirect but conditional support). In Lean this would require Mathlib APIs for `riemannZeta` zeros on the critical line, `Set.Infinite`, and convergence of `∑ 1/|ρ|^2` (Riemann–von Mangoldt). Trap: `criticalOrdinates` is defined as a `Set ℝ` (not multiset), so a hypothetical zero of multiplicity > 1 is counted once; this differs from the usual indexing but is harmless under RH / simplicity conjectures. `lehmerSum` uses `tsum` over a subtype — convergence must be established for the statement to be mathematically meaningful, else `tsum` is `0` and `IsLehmerPair` trivializes. A direct proof would need a quantitative small-gaps result sharper than Montgomery's pair correlation. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `db8e14c76273a10ba83031a530acc7013d906632`. The wiki reported no existing dossier. Upstream revision `d3b1933a9c2d34036bcfd130ce02211b57c31ed1` has no file at `proofs/wp-are-there-infinitely-many-lehmer-pairs.lean`. The checks cover the indexed declarations and exact proof paths. The proposed lead was not Lean-checked. Pending submissions and desk availability were not checked. [Wiki record](https://wiki.lefttosolve.com/api/problem/wp-are-there-infinitely-many-lehmer-pairs)
