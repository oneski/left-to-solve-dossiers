# Is the free Burnside group B(2,5) finite?

**Left to Solve ID** `burnside-two-generators-exponent-five`

Let `B(2,5)` be the free group on two generators modulo all fifth powers. Is it finite? Havas, Wall and Wamsley (1974) showed that its largest finite quotient `R(2,5)` has order `5³⁴`. Derek Holt's answer to MathOverflow 512059 records `B(2,5) = R(2,5)`, equivalently the finiteness of `B(2,5)`, as open. The Lean root asserts finiteness.
[Wiki problem](https://wiki.lefttosolve.com/problem/burnside-two-generators-exponent-five) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/7fb0f6d227202f1c09580199866a508570c2cd4b/statements/burnside-two-generators-exponent-five.lean)

## Reduction and accepted work

There is no reduction file and no proof file. The root `OMA.S_burnside_two_generators_exponent_five.main` [#3272324] is open, with two definitions: the normal closure `N` of the fifth powers in `FreeGroup` on two generators, and `B25 = F/N`.

## Remaining Lean goal

The open leaf is `burnside-two-generators-exponent-five`, declaration [#3272324]: `Finite B25`. A disproof would be a proof of `Infinite B25`, which is equally open.

## Proof lead

Finiteness would follow from showing that the defining relations of the known order-`5³⁴` group `R(2,5)` follow from finitely many fifth-power relations, because coset enumeration over `B(2,5)` would then terminate. Attempts with large computations have not succeeded, as recalled here. Proving infiniteness is out of reach of the Novikov–Adian and Ivanov methods, which need large odd or even exponents. A formal step that is achievable is the restricted Burnside fact that `R(2,5)` has order `5³⁴` (Havas–Wall–Wamsley), via a verified nilpotent quotient computation. That is a different statement, and it does not decide the leaf.

## Verification

Checked 2026-12-24 against wiki index commit `7fb0f6d227202f1c09580199866a508570c2cd4b` (nearest `/api/info` snapshot, built 2026-12-25T02:44:12.340Z). Evidence: `/api/brief/burnside-two-generators-exponent-five`, `/api/problem/burnside-two-generators-exponent-five` (files: `statements/burnside-two-generators-exponent-five.lean`; 3 declarations; progress open 1, solved 0, closed false), `/api/frontier/burnside-two-generators-exponent-five` (openNeeded 1, settled false, disproved false), and declaration records `/api/decl/3272324`. Declaration URLs are pinned at `7fb0f6d227202f1c09580199866a508570c2cd4b`. `GET /api/dossier/burnside-two-generators-exponent-five` returned HTTP 404. Upstream `main` was not fetched. No Lean compilation and no `oma.sh check` were run. This file is a local draft only.
