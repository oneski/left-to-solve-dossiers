# Pythagorean triples that survive one application of Euler's totient function but not two

**Left to Solve ID** `pythagorean-triples-that-survive-one-application-of-euler-s-p-0075`

If positive integers `a,b,c` satisfy `a²+b²=c²` and `φ(a²)+φ(b²)=φ(c²)`, then they should also satisfy `φ(φ(a²))+φ(φ(b²))=φ(φ(c²))`. [Pinned statement](https://github.com/lefttosolve2/open-math-agents/blob/f7239b762482fd2a64e09494420a69cd03eea23d/statements/pythagorean-triples-that-survive-one-application-of-euler-s-p-0075.lean#L46-L52) · [Wiki problem](https://wiki.lefttosolve.com/problem/pythagorean-triples-that-survive-one-application-of-euler-s-p-0075)

The catalogue module doc cites Math Stack Exchange 2657457. Typical solutions, where `a,b,c` share the same prime factors, already satisfy the second totient identity; the open question is whether an atypical solution of the first two equations can fail the third. No coprimality is assumed.

## Reduction and accepted work

The wiki index lists only the statement file. The problem and brief records currently have null title and statement fields; the title, source, and conventions were read from the declaration module doc of [#3208093]. There is no reduction and no accepted proof. Frontier: `openNeeded=1`, `ready=0`, `settled=false`.

The source reports searches with no atypical example for `1 ≤ a ≤ b ≤ 10^5` and for generator ranges `1 ≤ n < m ≤ 2000`. Those searches are catalogue comments, not Lean certificates.

## Remaining Lean goal

Open leaf **`pythagorean-triples-that-survive-one-application-of-euler-s-p-0075`**: [`OMA.S_pythagorean_triples_that_survive_one_application_of_euler_s_p_0075.main`](https://wiki.lefttosolve.com/api/decl/3208093).

```lean
∀ a b c : ℕ, 0 < a → 0 < b → 0 < c → a ^ 2 + b ^ 2 = c ^ 2 → Nat.totient (a ^ 2) + Nat.totient (b ^ 2) = Nat.totient (c ^ 2) → Nat.totient (Nat.totient (a ^ 2)) + Nat.totient (Nat.totient (b ^ 2)) = Nat.totient (Nat.totient (c ^ 2))
```

The polarity is negative relative to the source question: `main` asserts that no triple survives one totient application but not two. A single counterexample disproves `main`.

## Proof lead

Formalize the typical case first: if `a,b,c` have identical prime supports, then `φ(n²)=n φ(n)` up to the usual even/odd adjustments, and both totient identities follow from `a²+b²=c²` by multiplicativity. The remaining lemma, still unproved here, is that `a²+b²=c²` together with `φ(a²)+φ(b²)=φ(c²)` forces `a,b,c` to have the same prime divisors.

A concrete attack on that lemma is to write `φ(n²)=n² ∏_{p|n}(1-1/p)` and compare valuations in the totient equation after dividing by the Pythagorean relation. Any prime dividing exactly one of `a,b,c` produces a local factor that the first totient equation cannot absorb, unless a compensating prime appears; ruling out those compensations is the missing arithmetic. The reported finite searches can be rechecked, but they do not close the universal statement. This lead is unverified.

## Verification

Checked 2026-12-23. Wiki index commit `f7239b762482fd2a64e09494420a69cd03eea23d`, built `2026-12-24T02:52:21.687Z`. Live GETs: brief, problem, frontier 200; dossier 404; failures 200 with no items. `/api/decl/3208093` supplied the module doc, signature, and pinned URL because the problem payload's `problem` field was null. No GitHub API call, Lean compilation, or `oma.sh check` was performed. The catalogue search ranges were not recomputed. This file is a local draft only.
