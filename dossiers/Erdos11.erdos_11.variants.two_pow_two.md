# Odd integers as a squarefree number plus two powers of two

**Left to Solve ID** `Erdos11.erdos_11.variants.two_pow_two` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos11.erdos_11.variants.two_pow_two)

## Summary

Every odd integer greater than one should have such a representation. The chosen reduction leaves two one-power estimates in distinct residue classes. [Imported statement](https://wiki.lefttosolve.com/api/brief/Erdos11.erdos_11.variants.two_pow_two)

## Reduction tree

The current route uses Erdos11.erdos_11.variants.two_pow_two.R1, Erdos11.erdos_11.variants.two_pow_two.R1.H1.R1, Erdos11.erdos_11.variants.two_pow_two.R1.H2.R1. Its remaining leaves are listed below.

[`Erdos11.erdos_11.variants.two_pow_two.R1`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/reductions/Erdos11.erdos_11.variants.two_pow_two.R1.lean#L59-L69) [#911560] is conditional on `H1 → H2 → type_of% @Erdos11.erdos_11.variants.two_pow_two`.
[`Erdos11.erdos_11.variants.two_pow_two.R1.H1.R1`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/reductions/Erdos11.erdos_11.variants.two_pow_two.R1.H1.R1.lean#L16-L20) [#2099637] is conditional on `H1 → H2 → OMA.R_Erdos11_erdos_11_variants_two_pow_two_R1.H1`.
[`Erdos11.erdos_11.variants.two_pow_two.R1.H1.R2`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/reductions/Erdos11.erdos_11.variants.two_pow_two.R1.H1.R2.lean#L671-L705) [#911548] is conditional on `H1 → H2 → OMA.R_Erdos11_erdos_11_variants_two_pow_two_R1.H1`.
[`Erdos11.erdos_11.variants.two_pow_two.R1.H1.R3`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/reductions/Erdos11.erdos_11.variants.two_pow_two.R1.H1.R3.lean#L70-L119) [#911552] is conditional on `H1 → H2 → OMA.R_Erdos11_erdos_11_variants_two_pow_two_R1.H1`.
[`Erdos11.erdos_11.variants.two_pow_two.R1.H2.R1`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/reductions/Erdos11.erdos_11.variants.two_pow_two.R1.H2.R1.lean#L26-L30) [#911555] is conditional on `H1 → H2 → OMA.R_Erdos11_erdos_11_variants_two_pow_two_R1.H2`.
[`Erdos11.erdos_11.variants.two_pow_two.R2`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/reductions/Erdos11.erdos_11.variants.two_pow_two.R2.lean#L63-L74) [#2611910] is conditional on `H1 → H2 → type_of% @Erdos11.erdos_11.variants.two_pow_two`.
[Proof of Erdos11.erdos_11.variants.two_pow_two.R1.H1.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/proofs/Erdos11.erdos_11.variants.two_pow_two.R1.H1.R1.H1.lean#L242-L273) [#2099635]
[Proof of Erdos11.erdos_11.variants.two_pow_two.R1.H2.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/proofs/Erdos11.erdos_11.variants.two_pow_two.R1.H2.R1.H1.lean#L490-L499) [#911553]

## Open hypotheses

- [`Erdos11.erdos_11.variants.two_pow_two.R1.H1.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/reductions/Erdos11.erdos_11.variants.two_pow_two.R1.H1.R1.lean#L13-L14) [#2099636]

  `∀ n : ℕ, n % 8 = 1 → 1000000 < n → ∃ k l : ℕ, Squarefree k ∧ n = k + 2 ^ l`
- [`Erdos11.erdos_11.variants.two_pow_two.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/reductions/Erdos11.erdos_11.variants.two_pow_two.R1.H2.R1.lean#L23-L24) [#911554]

  `∀ n : ℕ, n % 8 = 5 → 10 ^ 7 ≤ n → ∃ k l : ℕ, Squarefree k ∧ n = k + 2 ^ l`

## Useful lemmas

The new finite proof checks the residue 5 modulo 8 below ten million by indexing candidates as 8q + 5 and applying E11Fin.ok_sound. The other tail starts strictly above one million in residue 1.

- [`Erdos11.erdos_11.variants.two_pow_two.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/reductions/Erdos11.erdos_11.variants.two_pow_two.R1.lean#L31-L32) [#911556] (open) `∀ n : ℕ, n % 8 = 1 → 1 < n → ∃ k l : ℕ, Squarefree k ∧ n = k + 2 ^ l`
- [`Erdos11.erdos_11.variants.two_pow_two.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/reductions/Erdos11.erdos_11.variants.two_pow_two.R1.lean#L35-L36) [#911557] (open) `∀ n : ℕ, n % 8 = 5 → ∃ k l : ℕ, Squarefree k ∧ n = k + 2 ^ l`
- [`Erdos11.erdos_11.variants.two_pow_two.R1.H1.R2.H1`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/reductions/Erdos11.erdos_11.variants.two_pow_two.R1.H1.R2.lean#L651-L660) [#911546] (open) `∀ n : ℕ, 1073741824 ≤ n → n%8 = 1 → (∀ e : ℕ, 3 ≤ e → 2^e ≤ 4*(Nat.sqrt n-2) → ∃ p : ℕ, p.Prime ∧ p^2*17 ≤ n ∧ p^2 ∣ n-2^e) → (∀ (E : Finset ℕ) (W : ℕ), 0 < W → (∀ e ∈ E, 3 ≤ e ∧ 2^e ≤ 4*(Nat.sqrt n-2)) → (∀ e ∈ E, ∀ p : ℕ, p.Prime → p^2*65 ≤ n → ¬p^2 ∣ n-2^e) → E.card ≤ (({1,17,33,41,57} : Finset ℕ).filter (fun c => c.Coprime n ∧ ∃ e ∈ E, c ∣ n-2^e ∧ ∃ x : ℕ, x < W ∧ x^2 ≡ (n-2^e)/c [MOD W])).card) → ∃ k l : ℕ, Squarefree k ∧ n = k+2^l`
- [`Erdos11.erdos_11.variants.two_pow_two.R1.H1.R2.H2`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/reductions/Erdos11.erdos_11.variants.two_pow_two.R1.H1.R2.lean#L664-L669) [#911547] (open) `∀ n p j : ℕ, 1073741824 ≤ n → n%8 = 1 → p.Prime → 3 ≤ j → 2^j ≤ 4*(Nat.sqrt n-2) → n = p^2+2^j → n < p^2*17 → (∀ e : ℕ, 3 ≤ e → 2^e ≤ 4*(Nat.sqrt n-2) → e ≠ j → ∃ q : ℕ, q.Prime ∧ q^2*17 ≤ n ∧ q^2 ∣ n-2^e) → ∃ k l : ℕ, Squarefree k ∧ n = k+2^l`
- [`Erdos11.erdos_11.variants.two_pow_two.R1.H1.R3.H1`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/reductions/Erdos11.erdos_11.variants.two_pow_two.R1.H1.R3.lean#L53-L55) [#911550] (open) `∀ n : ℕ, n % 8 = 1 → 1 < n → n < 2 ^ 50 + 2 ^ 30 → ∃ k e : ℕ, Squarefree k ∧ n = k + 2 ^ e`
- [`Erdos11.erdos_11.variants.two_pow_two.R1.H1.R3.H2`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/reductions/Erdos11.erdos_11.variants.two_pow_two.R1.H1.R3.lean#L59-L68) [#911551] (open) `∀ n : ℕ, n % 8 = 1 → 2 ^ 50 + 2 ^ 30 ≤ n → let L := Nat.log 2 (n - 1) let E := (Finset.range (L + 1)).filter fun e => 0 < e ∧ 2 ^ e < n ∧ ∀ p : Fin (n + 1), (p : ℕ).Prime → ((p : ℕ) ≤ L ∨ (p : ℕ) ^ 2 ∣ 2 ^ ((p : ℕ) - 1) - 1) → ¬ (p : ℕ) ^ 2 ∣ n - 2 ^ e let P := (Finset.range (n + 1)).filter fun p => p.Prime ∧ L < p ∧ ¬ p ^ 2 ∣ 2 ^ (p - 1) - 1 ∧ ∃ e ∈ E, p ^ 2 ∣ n - 2 ^ e P.card < E.card`
- [`Erdos11.erdos_11.variants.two_pow_two.R2.H1`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/reductions/Erdos11.erdos_11.variants.two_pow_two.R2.lean#L11-L15) [#2611905] (open) `∀ n : ℕ, Odd n → 1 < n → n < 1000 → Squarefree (n - 2) ∨ Squarefree (n - 3) ∨ Squarefree (n - 4) ∨ Squarefree (n - 5) ∨ Squarefree (n - 6) ∨ Squarefree (n - 9) ∨ Squarefree (n - 17)`
- [`Erdos11.erdos_11.variants.two_pow_two.R2.H2`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/reductions/Erdos11.erdos_11.variants.two_pow_two.R2.lean#L18-L20) [#2611906] (open) `∀ n : ℕ, Odd n → 1000 ≤ n → ∃ k l m : ℕ, Squarefree k ∧ n = k + 2 ^ l + 2 ^ m`
- [`Erdos11.erdos_11.variants.two_pow_two.R1.H1.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/reductions/Erdos11.erdos_11.variants.two_pow_two.R1.H1.R1.lean#L10-L11) [#2099635] (solved) `∀ n : ℕ, n % 8 = 1 → 1 < n → n ≤ 1000000 → ∃ k l : ℕ, Squarefree k ∧ n = k + 2 ^ l`
- [`Erdos11.erdos_11.variants.two_pow_two.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/reductions/Erdos11.erdos_11.variants.two_pow_two.R1.H2.R1.lean#L19-L20) [#911553] (solved) `∀ n : ℕ, n % 8 = 5 → n < 10 ^ 7 → ∃ k l : ℕ, Squarefree k ∧ n = k + 2 ^ l`

## Attempts and obstacles

For each odd prime p, bound the exponents l with p² dividing n − 2ˡ by counting one class modulo the order of 2 modulo p² when p does not divide n. Separate the large squares before summing. This sieve still needs a uniform positive lower bound in both tails.

Reviewed 2026-12-16 at wiki index `2d7e08e8f496e94fa5c41b790fac2a1101818efc` against upstream main `d510b30f03f945ee6ebd194a1247166a9c1b209d`. Checked paths `proofs/Erdos11.erdos_11.variants.two_pow_two.R1.H1.R1.H1.lean` `proofs/Erdos11.erdos_11.variants.two_pow_two.R1.H1.R1.H2.lean` `proofs/Erdos11.erdos_11.variants.two_pow_two.R1.H2.R1.H1.lean` `proofs/Erdos11.erdos_11.variants.two_pow_two.R1.H2.R1.H2.lean` `proofs/Erdos11.erdos_11.variants.two_pow_two.lean` `reductions/Erdos11.erdos_11.variants.two_pow_two.R1.H1.R1.lean` `reductions/Erdos11.erdos_11.variants.two_pow_two.R1.H1.R2.lean` `reductions/Erdos11.erdos_11.variants.two_pow_two.R1.H1.R3.lean` `reductions/Erdos11.erdos_11.variants.two_pow_two.R1.H2.R1.lean` `reductions/Erdos11.erdos_11.variants.two_pow_two.R1.lean` `reductions/Erdos11.erdos_11.variants.two_pow_two.R2.lean`. Root and frontier proof paths are absent at both revisions. Listed sources match. Source review only, without a local Lean run.
