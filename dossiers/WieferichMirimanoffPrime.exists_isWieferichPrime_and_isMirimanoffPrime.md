# A prime that is both Wieferich and Mirimanoff

**Left to Solve ID** `WieferichMirimanoffPrime.exists_isWieferichPrime_and_isMirimanoffPrime`

The question asks whether some prime `p` satisfies both `2^{p-1} ≡ 1 (mod p²)` and `3^{p-1} ≡ 1 (mod p²)`. The Lean statement is the existence claim.

[Wiki problem](https://wiki.lefttosolve.com/problem/WieferichMirimanoffPrime.exists_isWieferichPrime_and_isMirimanoffPrime) · [arXiv:1103.3907](https://arxiv.org/abs/1103.3907)

## Reduction and accepted work

The frontier route is `R1`. The reduction [#2865399] derives the root from:
- `H1` [#2865397], still open: `1093` or `3511` is a Mirimanoff prime.
- `H2` [#2865398], solved by `OMA.solution` [#3037961]: a Mirimanoff witness among those two known Wieferich primes yields the existential statement.

The only known Wieferich primes are `1093` and `3511`. The remaining check is whether either also satisfies the Mirimanoff congruence.

## Remaining Lean goal

Open leaf `WieferichMirimanoffPrime.exists_isWieferichPrime_and_isMirimanoffPrime.R1.H1` [#2865397], status `open`:

```lean
IsMirimanoffPrime 1093 ∨ IsMirimanoffPrime 3511
```

The root remains open through this leaf. No reuse candidate is listed.

## Proof lead

The remaining work is a finite modular computation: check `3^{1092} ≡ 1 (mod 1093²)` and `3^{3510} ≡ 1 (mod 3511²)`. If either holds, `H1` is proved and the root follows from the solved implication `H2`. If both fail, the reduction does not settle the original existence question, because a later Wieferich prime could still be Mirimanoff.

This draft did not run the modular computation. The lead is unverified.

## Verification

Checked 2026-12-23 against wiki index `3d785b59e5a4c47d7367f0f2351f300bf340549e`. Brief, problem, frontier, and failures endpoints returned HTTP 200; the dossier endpoint returned HTTP 404. Declaration bodies were read for the reduction hypotheses and the root Lean text. There is no statement file on the problem record. Upstream `main` was not independently listed. No Lean compilation and no `oma.sh check` were performed. This file is a local draft only.
