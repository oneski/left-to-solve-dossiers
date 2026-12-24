# Erdős Problem 930, consecutive integers: a product of consecutive integers is never a perfect power

**Left to Solve ID** `Erdos930.erdos_930.variants.consecutive_integers`

Erdős and Selfridge (1975, Theorem 1) proved that `(n+1)(n+2)···(n+k)` is never a
perfect power for `k ≥ 2`. This variant is that theorem, the `r = 1` case of the
wider Erdős 930 family.

- Lean statement:
  ```lean
  theorem erdos_930.variants.consecutive_integers :
      ∀ n k, 0 ≤ n → 2 ≤ k → ¬ IsPower (∏ m ∈ Icc (n + 1) (n + k), m)
  ```
  ([upstream `FormalConjectures/ErdosProblems/930.lean:90`](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/930.lean#L90))
- Wiki problem page: <https://wiki.lefttosolve.com/problem/Erdos930.erdos_930.variants.consecutive_integers>

## Reduction and accepted work

**Closed on Left to Solve**: settled, not disproved, `openNeeded: 0`,
`progress: {open: 6, solved: 10, closed: true}` over 265 declarations in 16 files.
The route mirrors the structure of the Erdős–Selfridge paper closely enough to be
read as a formalized table of contents.

[`R1.main`](https://github.com/lefttosolve2/open-math-agents/blob/e4c44277e4b78c5dd82c9318493a8994fb840871/reductions/Erdos930.erdos_930.variants.consecutive_integers.R1.lean#L167-L229)
takes four hypotheses:

- `H1` — Sylvester–Schur: for `3 ≤ k < n` some prime `p > k` divides the product
  ([L14–L15](https://github.com/lefttosolve2/open-math-agents/blob/e4c44277e4b78c5dd82c9318493a8994fb840871/reductions/Erdos930.erdos_930.variants.consecutive_integers.R1.lean#L14-L15));
- `H2` — the square case and the bounded-length odd-prime case `k < 30000`
  (Sections 2.2–3 of the paper)
  ([L18–L19](https://github.com/lefttosolve2/open-math-agents/blob/e4c44277e4b78c5dd82c9318493a8994fb840871/reductions/Erdos930.erdos_930.variants.consecutive_integers.R1.lean#L18-L19));
- `H3` — Erdős–Selfridge Lemma 2: after removing at most one position per small
  prime, the remaining smooth parts divide `k!`-type products
  ([L22–L24](https://github.com/lefttosolve2/open-math-agents/blob/e4c44277e4b78c5dd82c9318493a8994fb840871/reductions/Erdos930.erdos_930.variants.consecutive_integers.R1.lean#L22-L24));
- `H4` — Section 2.1: a multiplicative Sidon condition on the smooth parts cannot
  hold for a large subcollection with product below the factorial bound, for
  `k ≥ 30000`
  ([L28–L30](https://github.com/lefttosolve2/open-math-agents/blob/e4c44277e4b78c5dd82c9318493a8994fb840871/reductions/Erdos930.erdos_930.variants.consecutive_integers.R1.lean#L28-L30)).

`H4` is reduced
([`R1.H4.R1.main`](https://github.com/lefttosolve2/open-math-agents/blob/e4c44277e4b78c5dd82c9318493a8994fb840871/reductions/Erdos930.erdos_930.variants.consecutive_integers.R1.H4.R1.lean#L128-L172))
into: two explicit finite factor covers realizing inequalities (15) and (16) of
the paper (`H1`, solved); an explicit prime-counting estimate
`π(k)(log k − 6/5) ≤ k` for `k ≥ 30000` (`H2`); and the product-gain estimate for
the first `m` coefficients (`H3`, solved). The prime-counting branch descends
further to Dusart's bound at integers
([`…H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/e4c44277e4b78c5dd82c9318493a8994fb840871/reductions/Erdos930.erdos_930.variants.consecutive_integers.R1.H4.R1.H2.R1.lean#L14-L15):
`π(k)(log k − 11/10) ≤ k` for `k ≥ 60184`) and then to an explicit upper bound for
Chebyshev's `θ`. A direct proof of the root exists
(`proofs/Erdos930.erdos_930.variants.consecutive_integers.lean`).

## Remaining Lean goal

None required. The frontier reports `settled: true`, no leaves, `openNeeded: 0`.
Six declarations are still `open`, and they are all on the analytic
prime-counting branch below `R1.H4.R1.H2` — notably
`R1_H4_R1.H2` (`π(k)(log k − 6/5) ≤ k`, `k ≥ 30000`) and
`R1_H4_R1_H2_R1.H1` (Dusart's `π(k)(log k − 11/10) ≤ k`, `k ≥ 60184`). The root
was closed without them.

## Proof lead

- The open Dusart-type estimates are the useful standalone targets: explicit
  bounds `π(x)(log x − c) ≤ x` for explicit thresholds, together with the
  Chebyshev `θ` upper bound beneath them, are needed by many effective number
  theory problems and are currently unproved in this tree. Mathlib has
  Chebyshev-type bounds but, as far as this problem's reductions indicate, not in
  this explicit shape; a formalization should start from the `θ` reduction
  `…H2.R1.H1.R1.H3.R1` ("An explicit upper bound for Chebyshev's theta") rather
  than from scratch.
- Reusable solved work: Erdős–Selfridge Lemma 2 (`R1.H3`) as a general
  "one position per small prime" extraction, and the finite factor covers of
  `R1.H4.R1.H1`, which encode inequalities (15)–(16) as decidable statements about
  explicit finsets — the right pattern for the rest of the Erdős 930 family.
- The companion variants (`consecutive_strong`, and the `r ≥ 2` cases) are where
  new desk work lies; this dossier's route supplies them with `H1`–`H3`
  unchanged, since only the final counting step depends on `r`.

## Verification

Checked 2026-12-24 against LTS Wiki index commit
`e4c44277e4b78c5dd82c9318493a8994fb840871` (built 2026-12-24T07:01Z; upstream
formal-conjectures commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53`).
Evidence: `GET /api/problem/Erdos930.erdos_930.variants.consecutive_integers`
(16 files, 265 declarations, `open 6 / solved 10`, closed),
`GET /api/frontier/…` (settled, no leaves), `GET /api/failures?target=…` (none
recorded). No Lean checkout in this session; nothing was recompiled and no
`oma.sh check` was run. Line references are the pinned GitHub ranges above.
