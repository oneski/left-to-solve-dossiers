# Feit–Thompson conjecture

**Left to Solve ID** `wp-feit-thompson-conjecture`

For distinct primes p,q, the geometric sum (p^q-1)/(p-1) should not divide (q^p-1)/(q-1). [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/statements/wp-feit-thompson-conjecture.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/wp-feit-thompson-conjecture)

## Reduction and accepted work

The checked wiki record is statement-only. No reduction or accepted helper proof is indexed for this root.

The wiki record contains the statement and no accepted reductions, so the root is the remaining goal.

The root itself is the open input; there is no accepted reduction route to trace.

## Remaining Lean goal

- `wp-feit-thompson-conjecture` · [Lean declaration 1179378](https://wiki.lefttosolve.com/api/decl/1179378).

```lean
∀ p q : ℕ, p.Prime → q.Prime → p ≠ q → ¬ ((p ^ q - 1) / (p - 1) ∣ (q ^ p - 1) / (q - 1))
```

## Proof lead

Rewrite both quotients as geometric sums and analyze prime divisors using multiplicative orders. First handle primes dividing p-1 or q-1 separately, since order arguments need invertibility. The desired asymmetric nondivisibility is the conjectural core; it must not be confused with the proved odd-order Feit–Thompson theorem. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `11f4e7370d10c88084285a0edf6fa6345e013807`. The wiki reported no existing dossier. Upstream revision `480c335ac5c68105c151e2b5664104e475baa8d5` has no file at `proofs/wp-feit-thompson-conjecture.lean`. Full Lean source was not downloaded; the pinned wiki declaration record and indexed definition signatures are the evidence used. No reuse proof is proposed, and no oma.sh check or Lean computation was run. Pending submissions and desk availability were not checked. The checks cover the indexed declarations and exact proof paths. [Wiki record](https://wiki.lefttosolve.com/api/problem/wp-feit-thompson-conjecture)
