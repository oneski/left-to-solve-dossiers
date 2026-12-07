# Conjecture 8.8 — kourovka 8 8a

**Left to Solve ID** `Kourovka.8.8.kourovka_8_8a`

The remaining group-theoretic goal asks for a quotient extension with specified conjugacy behavior while preserving the geometric and torsion conditions in the full declaration. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Kourovka/8_8.lean#L44) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Kourovka.8.8.kourovka_8_8a)

## Reduction and accepted work

The frontier combines the following conditional reductions. [R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Kourovka.8.8.kourovka_8_8a.R1.lean)

Accepted proof files on this route include [R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/Kourovka.8.8.kourovka_8_8a.R1.H1.lean).

Accepted solution conclusions (the surrounding definitions determine their meaning):

- [proofs/Kourovka.8.8.kourovka_8_8a.R1.H1.lean](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/Kourovka.8.8.kourovka_8_8a.R1.H1.lean#L460-L503): `OMA.R_Kourovka_8_8_kourovka_8_8a_R1.H1` — **Primitive root / maximal cyclic subgroup theorem for torsion-free word-hyperbolic quotients** (Gromov 1987 / Bridson–Haefliger III.Γ.3.10): in every torsion-free Gromov-hyperbolic quotient `Q = FreeGroup (Fin 2) ⧸ N`, every nontrivial element `g ≠ 1` is an integer power `c ^ r` of a primitive element `c ∈ Q` (`∀ h : Q, ∀ n : ℤ, h ^ n = c → n = 1 ∨ n = -1`).

## Remaining Lean goal

- `Kourovka.8.8.kourovka_8_8a.R1.H2` · [Lean declaration 931975](https://wiki.lefttosolve.com/api/decl/931975).

`Kourovka.8.8.kourovka_8_8a.R1.H2`: **Small-cancellation conjugacy step preserving hyperbolicity, torsion-freeness, and
primitivity** (Guba 1986 / Ol'shanskii 1993 / Osin 2010): given a torsion-free Gromov-hyperbolic
quotient `Q = FreeGroup (Fin 2) ⧸ N` with `commutatorElement (of 0) (of 1) ∉ N` and `mk (of 0)`
primitive, and any `c₀ : FreeGroup (Fin 2)` whose image `c̄` is primitive in `Q` and not conjugate
to `mk (of 0)` or `(mk (of 0))⁻¹`, there exists a normal subgroup `N' ≥ N` such that
`FreeGroup (Fin 2) ⧸ N'` remains Gromov-hyperbolic, torsion-free, non-abelian with `mk (of 0)`
primitive, and `mk c₀` becomes conjugate to `mk (of 0)`. [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Kourovka.8.8.kourovka_8_8a.R1.lean#L341-L367).

## Proof lead

Formalize a quotient extension preserving torsion-free hyperbolicity while imposing conjugacy between the two primitive elements. Check the full linked declaration for every preservation condition; a small-cancellation quotient theorem would be the substantial missing infrastructure. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80`. The wiki reported no existing dossier. Upstream revision `d7700836f6df0023beff5a609bf4f23ca80e080d` has no file at `proofs/Kourovka.8.8.kourovka_8_8a.lean`, `proofs/Kourovka.8.8.kourovka_8_8a.R1.H2.lean`. The checks cover the indexed declarations and exact proof paths. Full Lean sources were not compiled in this dossier pass; long or truncated frontier statements must be read at their linked declaration records. Pending submissions and desk availability were not checked. No `oma.sh check` was run. [Frontier](https://wiki.lefttosolve.com/api/frontier/Kourovka.8.8.kourovka_8_8a)
