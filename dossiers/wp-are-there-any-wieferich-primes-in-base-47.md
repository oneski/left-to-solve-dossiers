# Are there any Wieferich primes in base 47?

**Left to Solve ID** `wp-are-there-any-wieferich-primes-in-base-47`

State the problem EXACTLY as the source states it: same quantifiers, same ranges, no simplification. Do not prove it here: the theorem body stays `sorry`. A person reviews the translation before merging. A **Wieferich prime** is a prime `p` such that `p ^ 2` divides `2 ^ (p - 1) - 1`; the notion generalises to a base `a`: `p ^ 2` divides `a ^ (p - 1) - 1`, with `p` not dividing `a` (otherwise `a ^ (p - 1) - 1 ≡ -1 (mod p)` and the congruence could not hold).  The open question, item 6 of the base-dependent list in "List of unsolved problems in mathematics", is whether the base `47` admits any such prime. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/statements/wp-are-there-any-wieferich-primes-in-base-47.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/wp-are-there-any-wieferich-primes-in-base-47)

## Reduction and accepted work

The indexed record contains only `statements/wp-are-there-any-wieferich-primes-in-base-47.lean`, with one public open theorem. There is no accepted reduction or proof in this record: the route is the root itself, and the root remains the exact goal.

## Remaining Lean goal

- `wp-are-there-any-wieferich-primes-in-base-47` · [Lean declaration 1178907](https://wiki.lefttosolve.com/api/decl/1178907) · [Pinned statement](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/statements/wp-are-there-any-wieferich-primes-in-base-47.lean#L32-L33).

Are there any Wieferich primes in base 47?

```lean
∃ p : ℕ, IsWieferichPrimeInBase 47 p
```

## Proof lead

Search primes p for 47^(p−1)≡1 modulo p² using modular exponentiation. Once a candidate is found, provide a primality certificate and a Lean proof of the congruence, checking any base-coprimality condition in IsWieferichPrimeInBase. This is an unverified research lead. No computation or Lean check was run for this dossier, and no reuse proof is asserted.

## Verification

Checked 2026-12-07 against wiki index `11f4e7370d10c88084285a0edf6fa6345e013807`. The problem and dossier API records identify an open statement-only root and report no existing wiki dossier. The pinned upstream proof tree at `480c335ac5c68105c151e2b5664104e475baa8d5` contains no `proofs/wp-are-there-any-wieferich-primes-in-base-47.lean`; root and leaf are the same path. The exact declaration record supplies the goal above; the complete source was not downloaded. Pending submissions and desk availability were not checked.
