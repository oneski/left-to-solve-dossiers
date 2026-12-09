# Erdős Problem 1182 — small values

**Left to Solve ID** `Erdos1182.erdos_1182.variants.small_values`

## Summary

The root gives the values of both graph functions F and f for n from 2 through 12. [Pinned root](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/1182.lean#L270) [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos1182.erdos_1182.variants.small_values)

```lean
theorem erdos_1182.variants.small_values :
    (F 2 = 1 ∧ F 3 = 2 ∧ F 4 = 5 ∧ F 5 = 7 ∧ F 6 = 8 ∧ F 7 = 11 ∧ F 8 = 11 ∧ F 9 = 16 ∧
      F 10 = 18 ∧ F 11 = 23 ∧ F 12 = 23) ∧
    (f 2 = 1 ∧ f 3 = 2 ∧ f 4 = 5 ∧ f 5 = 8 ∧ f 6 = 12 ∧ f 7 = 16 ∧ f 8 = 20 ∧ f 9 = 27 ∧
      f 10 = 33 ∧ f 11 = 41 ∧ f 12 = 49)
```

## Reduction tree

- `Erdos1182.erdos_1182.variants.small_values.R2` derives `Erdos1182.erdos_1182.variants.small_values` from its inputs. [#915407] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/reductions/Erdos1182.erdos_1182.variants.small_values.R2.lean#L5225-L5233)
- `Erdos1182.erdos_1182.variants.small_values.R2.H1.R1` derives `Erdos1182.erdos_1182.variants.small_values.R2.H1` from its inputs. [#915389] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/reductions/Erdos1182.erdos_1182.variants.small_values.R2.H1.R1.lean#L1848-L1854)
  - The index marks `Erdos1182.erdos_1182.variants.small_values.R2.H1.R1.H1` solved. [#915386] [Indexed input](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/reductions/Erdos1182.erdos_1182.variants.small_values.R2.H1.R1.lean#L1830-L1834)
  - The index marks `Erdos1182.erdos_1182.variants.small_values.R2.H1.R1.H2` solved. [#915387] [Indexed input](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/reductions/Erdos1182.erdos_1182.variants.small_values.R2.H1.R1.lean#L1836-L1840)
  - The index marks `Erdos1182.erdos_1182.variants.small_values.R2.H1.R1.H3` solved. [#915388] [Indexed input](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/reductions/Erdos1182.erdos_1182.variants.small_values.R2.H1.R1.lean#L1842-L1846)
- `Erdos1182.erdos_1182.variants.small_values.R2.H2.R1` derives `Erdos1182.erdos_1182.variants.small_values.R2.H2` from its inputs. [#915394] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/reductions/Erdos1182.erdos_1182.variants.small_values.R2.H2.R1.lean#L68-L92)
  - The index marks `Erdos1182.erdos_1182.variants.small_values.R2.H3` solved. [#915404] [Indexed input](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/reductions/Erdos1182.erdos_1182.variants.small_values.R2.lean#L5019-L5033)
  - The index marks `Erdos1182.erdos_1182.variants.small_values.R2.H4` solved. [#915405] [Indexed input](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/reductions/Erdos1182.erdos_1182.variants.small_values.R2.lean#L5035-L5041)

## Open hypotheses

[Current frontier](https://wiki.lefttosolve.com/api/frontier/Erdos1182.erdos_1182.variants.small_values)

- `Erdos1182.erdos_1182.variants.small_values.R2.H2.R1.H1` is indexed open. [#915390] [Exact Lean goal](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/reductions/Erdos1182.erdos_1182.variants.small_values.R2.H2.R1.lean#L15-L29) Orders 7-8 (four masks): universal containment of the template graph in the
complement of every triangle-free graph.
- `Erdos1182.erdos_1182.variants.small_values.R2.H2.R1.H2` is indexed open. [#915391] [Exact Lean goal](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/reductions/Erdos1182.erdos_1182.variants.small_values.R2.H2.R1.lean#L32-L46) Orders 9-10 (three masks): universal containment.
- `Erdos1182.erdos_1182.variants.small_values.R2.H2.R1.H3` is indexed open. [#915392] [Exact Lean goal](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/reductions/Erdos1182.erdos_1182.variants.small_values.R2.H2.R1.lean#L49-L56) Order 11 (two masks): universal containment.

```lean
∀ m ∈ ([158495020111019088292975255562, 9444734656926049394710] : List ℕ), ∀ C : SimpleGraph (Fin 21), C.CliqueFree 3 → let G : SimpleGraph (Fin 11) := { Adj := fun i j => i ≠ j ∧ m.testBit ((min i j).val*11+(max i j).val) = false symm := ⟨fun i j h => ⟨h.1.symm, by simpa [min_comm j i, max_comm j i] using h.2⟩⟩ loopless := ⟨by simp⟩ } G ⊑ Cᶜ
```
- `Erdos1182.erdos_1182.variants.small_values.R2.H2.R1.H4` is indexed open. [#915393] [Exact Lean goal](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/reductions/Erdos1182.erdos_1182.variants.small_values.R2.H2.R1.lean#L59-L66) Order 12 (four masks): universal containment.

```lean
∀ m ∈ ([14855280693082744087392632874, 4951760378943817067685560330, 604831853708092460023990, 40564825856395375891792278241302] : List ℕ), ∀ C : SimpleGraph (Fin 23), C.CliqueFree 3 → let G : SimpleGraph (Fin 12) := { Adj := fun i j => i ≠ j ∧ m.testBit ((min i j).val*12+(max i j).val) = false symm := ⟨fun i j h => ⟨h.1.symm, by simpa [min_comm j i, max_comm j i] using h.2⟩⟩ loopless := ⟨by simp⟩ } G ⊑ Cᶜ
```

## Useful lemmas

The linked reduction declarations give the exact interfaces for the proof route.

## Attempts and obstacles

The failure history returned no reports for this problem. [Failure history](https://wiki.lefttosolve.com/api/failures?target=Erdos1182.erdos_1182.variants.small_values)

### Proof lead

Decode the pinned masks with the exact false-bit adjacency convention. For each target graph size, formalize that triangle-free colorings whose complements avoid the required embedding satisfy the finite search constraints, then replay an exhaustive certificate in Lean. This is a proposed approach.

### Verification

Checked 2026-12-09 against wiki index `2833412018b05ee918168e6fb62de938663c18a3` and upstream main `b04b7a8b1b564f8146e6bd8e199099665e9dc611`. The root and displayed frontier proof paths were absent on that main revision: `proofs/Erdos1182.erdos_1182.variants.small_values.lean`, `proofs/Erdos1182.erdos_1182.variants.small_values.R2.H2.R1.H1.lean`, `proofs/Erdos1182.erdos_1182.variants.small_values.R2.H2.R1.H2.lean`, `proofs/Erdos1182.erdos_1182.variants.small_values.R2.H2.R1.H3.lean`, `proofs/Erdos1182.erdos_1182.variants.small_values.R2.H2.R1.H4.lean`. The exact goals were checked against their Lean declaration records. No new Lean proof or computation was run.
