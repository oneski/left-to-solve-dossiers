# A six-state machine that has run for a vast number of steps without halting

**Left to Solve ID** `bb6-4600-digits`

A specific six-state two-symbol Turing machine from the Busy Beaver Challenge holdouts list has been followed for an enormous number of steps without halting. The indexed statement asserts that it never halts, and it is **open**.

[Wiki problem](https://wiki.lefttosolve.com/problem/bb6-4600-digits) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/e6644cad7d149f75998ead5c85fbf1447d2ddba1/statements/bb6-4600-digits.lean#L62-L63)

## Reduction and accepted work

There is no reduction and no proof file. The root [#3409209] `OMA.S_bb6_4600_digits.main` in [`statements/bb6-4600-digits.lean`](https://github.com/lefttosolve2/open-math-agents/blob/e6644cad7d149f75998ead5c85fbf1447d2ddba1/statements/bb6-4600-digits.lean#L62-L63) is the only open hypothesis.

There is no reduction and no proof file. The root [#3409209] is the single open declaration over `State` [#3409203], `Cfg` [#3409204], the transition table `rule` [#3409205], `step` [#3409206], the blank starting configuration `start` [#3409207] and the partial iteration `run` [#3409208]. The machine is given by its standard code in the module doc, two symbols on a two-way infinite tape with the blank symbol false and the start state on the blank tape, and it halts exactly when it reads a blank in the sixth state, the one undefined instruction. The root says no number of steps yields a halt, and the module doc is explicit that a proof of the root answers the source's question in the negative while a proof of its negation answers it in the affirmative.

## Remaining Lean goal

Open leaves listed by the frontier (`openNeeded = 1`):

- **`bb6-4600-digits`** · [#3409209] [`OMA.S_bb6_4600_digits.main`](https://github.com/lefttosolve2/open-math-agents/blob/e6644cad7d149f75998ead5c85fbf1447d2ddba1/statements/bb6-4600-digits.lean#L62-L63); ready: false; same-statement matches: 0; claim: none.

```lean
¬ ∃ n : ℕ, run n = none
```

One open leaf, the root [#3409209], not ready, no reuse candidate and no same-statement match. The statement is as clean as a halting statement gets: `run` [#3409208] returns an option and the claim is that it is never the none that marks a halt. Nothing about the machine's behaviour is recorded in the index beyond its code, so the index does not say what the orbit looks like, which is the information any attempt needs first.

## Proof lead

Non-halting proofs for machines of this kind are proved by exhibiting a certificate, not by simulation, and that is what should be constructed here. The standard certificates are a closed tape language invariant under the transition relation and containing the start configuration, the translated-cycler certificate for machines that repeat a configuration up to a shift of the tape, and the inductive-counter or bouncer certificate for machines whose tape grows in a regular pattern with a parameter that increases without bound. The Busy Beaver Challenge's own deciders are exactly implementations of these, and the practical route for this entry is to find which family the machine falls into, by running it and inspecting the tape pattern, and then to formalize the corresponding invariant, which once found is usually a finite case check that Lean can discharge by `decide` on the transition table together with an induction on the growth parameter. No simulation was run for this dossier and the index records none, so the first contribution is to run it, classify the behaviour and write down the candidate invariant; attempting the leaf before that is pointless. Note also that a bare non-halting statement is weaker than what the certificate gives, so whoever does this should state the invariant as its own lemma, since it is what future entries from the same holdouts list will reuse.

## Verification

Checked 2026-12-26 against wiki index commit `e6644cad7d149f75998ead5c85fbf1447d2ddba1` (`/api/info` read immediately before the evidence fetch). Evidence: `/api/brief/bb6-4600-digits`, `/api/problem/bb6-4600-digits` (files: `statements/bb6-4600-digits.lean`; 7 declarations; progress open 1, solved 0, closed false), `/api/frontier/bb6-4600-digits` (openNeeded 1, settled false, disproved false), and declaration records `/api/decl/3409209`. Declaration URLs are pinned at `e6644cad7d149f75998ead5c85fbf1447d2ddba1`. `GET /api/dossier/bb6-4600-digits` returned HTTP 404. Upstream `main` was not fetched. No Lean compilation and no `oma.sh check` were run. Immediately before this draft was written (2026-12-26), `GET /api/dossier/bb6-4600-digits` returned HTTP 404 at index commit `e6644cad7d149f75998ead5c85fbf1447d2ddba1`. The problem was listed as `missing` and unclaimed in `/api/tasks?state=missing` at index commit `66133fdf2542e894b9f2490854d1f8662e0ff349`. This file is a local draft only.
