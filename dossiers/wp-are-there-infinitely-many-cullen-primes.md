# Are there infinitely many Cullen primes?

**Left to Solve ID** `wp-are-there-infinitely-many-cullen-primes`

<!-- batch-16 verified draft -->

## Summary

Infinitely many Cullen numbers n·2^n+1 should be prime.
The complete formal target is quoted below. The root remains open, including every conjunct shown. See the [wiki problem](https://wiki.lefttosolve.com/problem/wp-are-there-infinitely-many-cullen-primes) and [pinned Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/b8bfc3beea00b6fd911f5cd67e9dbd5714b860e6/statements/wp-are-there-infinitely-many-cullen-primes.lean).

## Reduction tree

The current problem response contains one statement file and no reduction or accepted proof file. The only route recorded here is the root `wp-are-there-infinitely-many-cullen-primes` itself, with open declaration [#1221410]. No intermediate hypotheses are being treated as proved.

## Open hypotheses

- Exact open node: `wp-are-there-infinitely-many-cullen-primes`, declaration [#1221410] `OMA.S_wp_are_there_infinitely_many_cullen_primes.main` ([pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94/statements/wp-are-there-infinitely-many-cullen-primes.lean#L23-L24)). This is the complete root, rather than a sibling or a selected conjunct.

```lean
{n : ℕ | (cullenNumber n).Prime}.Infinite
```

Names in the target use the context of the pinned source. In particular, similarly named sequences from other statement namespaces cannot be substituted without comparing their definitions.

## Useful lemmas

- [#1221409] `OMA.S_wp_are_there_infinitely_many_cullen_primes.cullenNumber`: The `n`-th Cullen number $C_n = n \cdot 2^n + 1$. This is a definition, not an accepted proof.

**Concrete proof lead (unverified).** Reduce to prime Cullen numbers with indices above every prescribed bound. Congruence sieving can remove composite indices but must be complemented by a prime-existence theorem for n*2^n+1; surviving a sieve is not a primality proof.

No external reuse solution was selected or checked. The proposed bridge above is a research lead, not an accepted reduction or a Lean-verified argument.

## Attempts and obstacles

The failure endpoint returned no recorded attempts for this problem. This is absence of reports, not evidence that any approach succeeds. No proof was attempted or compiled for this dossier.

The proof lead has not been formalized here. No numerical range or computational certificate is claimed.

### Verification

Checked 2026-12-08 for `wp-are-there-infinitely-many-cullen-primes`. Wiki index commit: `305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94`. The cached serial problem, dossier and failure reads show an open root and no wiki dossier. The complete upstream trees at `b8bfc3beea00b6fd911f5cd67e9dbd5714b860e6` contain `statements/wp-are-there-infinitely-many-cullen-primes.lean`, but no `proofs/wp-are-there-infinitely-many-cullen-primes.lean` and no root-prefixed reduction file. The local full statement matches the pinned Git blob `d59fb2e325c6a745b0a5f91ccece64e8ca12ee7a` byte for byte; its open signature agrees with the wiki declaration. Root and leaf coincide, so `proofs/wp-are-there-infinitely-many-cullen-primes.lean` is the exact proof path checked for both. [Pinned full source](https://github.com/lefttosolve2/open-math-agents/blob/b8bfc3beea00b6fd911f5cd67e9dbd5714b860e6/statements/wp-are-there-infinitely-many-cullen-primes.lean). No claim, lease, pending-submission lookup, desk-availability check, or proof compilation was performed.

Declaration citations rechecked against wiki index `00f0eea3091f06a08d1e755cf318cd79a1cdbd85` after the index rebuild. Each citation retains the same declaration name, file, kind, signature and status.
