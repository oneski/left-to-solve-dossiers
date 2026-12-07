# Erdős Problem 950 — weaker pi

**Left to Solve ID** `Erdos950.erdos_950.variants.weaker_pi`

Erdős writes that a 'weaker conjecture which is perhaps not quite inaccessible' is that,
for every $\epsilon>0$, if $x$ is sufficiently large there exists $y<x$ such that
$\pi(x)< \pi(y)+\epsilon \pi(x-y)$. Compare this to [855].

[Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos950.erdos_950.variants.weaker_pi) · [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/950.lean#L85).

## Reduction and accepted work

- [Erdos950.erdos_950.variants.weaker_pi.R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Erdos950.erdos_950.variants.weaker_pi.R1.lean) — The weaker conjecture on π follows from f(n) = o(log log n). Its checked implication is `H1 → H2 → type_of% @Erdos950.erdos_950.variants.weaker_pi`; it composes hypotheses and is not a proof of the open input.
- Accepted sibling [Erdos950.erdos_950.variants.weaker_pi.R1.H2](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/Erdos950.erdos_950.variants.weaker_pi.R1.H2.lean): Mertens: the sum of 1 / p over the primes p ≤ x is at least log log x - C.

## Remaining Lean goal

[Exact Lean declaration](https://wiki.lefttosolve.com/api/decl/924304)

**`Erdos950.erdos_950.variants.weaker_pi.R1.H1`** — [pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Erdos950.erdos_950.variants.weaker_pi.R1.lean#L26-L26) (`OMA.R_Erdos950_erdos_950_variants_weaker_pi_R1.H1`).

Part (iii) of Erdős Problem 950: f(n) = o(log log n).

```lean
Erdos950.f =o[atTop] (fun n : ℕ ↦ Real.log (Real.log n))
```

The supplied frontier reports no ready reuse proof for this leaf. No adapted `OMA.solution` was proposed or downloaded, and `oma.sh check` was not run.

## Proof lead

Unfold Erdos950.f and prove the little-o estimate with an explicit ε-tail bound relative to log log n. First translate the combinatorial definition to an averaging or covering inequality; a fixed multiple of log log n is only big-O and does not meet this leaf. This is a proposed route, not a verified proof or a checked published-result match.

## Verification

Checked 2026-12-07. Wiki index `5f302851fdad06232e043f894cce5cc07b09bb80` (built 2026-12-07T18:41:45.201Z); formal-conjectures source revision `9097e2f90e66d2f6244209cb1c07f7120d17ec53`. The wiki dossier endpoint returned no dossier; no local dossier existed when this file was created. Used the shared throttled `get.py` for dossier and problem records.

Upstream main snapshot `ebe92f25d4dfa0bcc7c365c3b9db0f980e670b95`: checked exact paths `proofs/Erdos950.erdos_950.variants.weaker_pi.lean`, `proofs/Erdos950.erdos_950.variants.weaker_pi.R1.H1.lean` against the supplied proofs-tree listing; none was present. This is a path-presence check, not a source compilation or a pending-submission audit. Problem record returned 20 of 20 declarations; pinned declaration records above are the evidence used where full Lean sources were not downloaded. Desk availability and pending submissions were not checked.
