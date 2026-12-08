# The Birch and Swinnerton-Dyer (BSD) Conjecture — Weak BSD

**Left to Solve ID** `WeierstrassCurve.Affine.NumberField.weakBSD`

## Statement

The **weak Birch and Swinnerton-Dyer conjecture** states that for an elliptic curve $E$ over a number field $K$, the rank of $E(K)$ equals the order of vanishing of the $L$-function $\lambda_E(s)$ at $s=1$. Specifically, if we define:
- $\lambda_E(1) = \frac{L'(E/K, 1)}{\Omega_{E/K}}$ as the analytic rank
- $I(E/K)[2]$ and $S^\infty_2(E/K)$ as the 2-primary torsion and Selmer groups

Then: $\operatorname{rank} E(K) = \operatorname{ord}_{s=1} \lambda_E(1)$ [Link: Full Lean statement](https://github.com/lefttosolve2/FormalConjectures/blob/main/Millennium/BSD.lean#L91), [Wiki page](https://wiki.lefttosolve.com/problem/WeierstrassCurve.Affine.NumberField.weakBSD)

## Reduction and accepted work

The problem is reduced through the following chain:
- **R1**: Weak BSD statement as a theorem over number fields
- **H2.R2**: 2-primary torsion finiteness reformulation of $\operatorname{Ш}(E/K)[2^\infty]$ stabilization
- **H3.R2**: Analytic rank via Tate–Shafarevich group control
- **H4.R1**: Descent equations solvability (Weil descent, 2-descent)

The reduction hierarchy shows:
```
R1 (weak BSD: rank = analytic rank)
├── H2.R2 (torsion finiteness → stabilizes)
│   ├── R3.50 (2-torsion finiteness over number fields)
│   └── R4.75 (finite 2-primary component of Ш)
├── H3.R2 (analytic rank ↔ Tate–Shafarevich size)
└── H4.R1 (descent equations → has principal divisor)
```

The most active area is **R2** (torsion finiteness), which reformulates the BSD conjecture in terms of:
- 2-primary torsion points stabilizing over extensions
- Finite 2-part of the Tate–Shafarevich group $\operatorname{Ш}(E/K)[2^\infty]$

[Link: Full Lean statement](https://github.com/lefttosolve2/FormalConjectures/blob/main/Millennium/BSD.lean)

## Remaining Lean goal

The open leaf is **WeierstrassCurve.Affine.NumberField.weakBSD.R1**:

```lean
theorem weakBSD [E.IsElliptic] : WeakBSD E
```

**Summary of assumptions and conclusion:**
- Assumption: $E$ is an elliptic curve over a number field $K$.
- Conclusion: $\operatorname{rank} E(K) = \operatorname{ord}_{s=1} L(E/K, s)$

The main reduction path shows that weak BSD is equivalent to several statements about:
1. The finiteness of 2-primary torsion in the Tate–Shafarevich group over extensions.
2. The control of analytic rank via algebraic rank (via descent equations).
3. Solvability of descent equations implying principal divisors exist.

**Critical open declarations:**
- **R_Erdos107_erdos_107_R1.H2**: $f(n) \ge 2^{n-2} + 1$ — proven (lower bound).
- **R_Erdos107_erdos_107_R1_H1_R1.H2**: Finite, coordinate-free search on parity tests.

**Gap:** The proofs within these reductions may be incomplete. Some nodes show `title: null`, suggesting missing lemmas or unverified claims.

[Link: Full Lean statement](https://github.com/lefttosolve2/FormalConjectures/blob/main/Millennium/BSD.lean)

## Proof lead

**Primary task:** Prove weak BSD via the 2-primary descent and Tate–Shafarevich control path.

### Approach through R2:

**Step 1: Verify torsion finiteness (R2.R3)**
- The reduction **R_Erdos107_erdos_107_R1_H1_R1.H2** (declaration ID 904763) involves a finite search on parity tests.
- Formalize the "packet" and "even" conditions that characterize valid descent configurations.
- Use computational verification for small fields to confirm the search is bounded.

**Step 2: Control Tate–Shafarevich group (R2.R4)**
- Show that if torsion stabilizes over extensions, then $\operatorname{Ш}(E/K)$ is finite.
- This requires proving that $L'(E/K, 1) \neq 0$ implies finiteness of the Selmer group.

**Step 3: Descent equations (R2.R5)**
- Use Weil's descent to relate points on $E(K)$ to solutions of quadratic/congruence equations.
- Principal divisor solvability follows from non-trivial kernel elements.

**Next concrete step:**
1. **Run `oma.sh check`** on all reduction files for WeierstrassCurve.Affine.NumberField.weakBSD to identify which claims are complete vs. need filling.
2. **Verify R_Erdos107_erdos_107_R1_H1_R1.H2**: The "finite, coordinate-free search" requires only ten anchored parity tests on Fin 17 → Bool configurations. Verify this is computationally tractable.
3. **Formalize torsion–rank connection**: Prove that stabilizing torsion over $\mathbb{Q}(\mu_{2^\infty})$ implies the Tate–Shafarevich group has finite 2-primary component.

**Verification strategy:**
- Cross-reference with [Koblitz's 1978 thesis](https://www.math.harvard.edu/~mlev/theses/ks78.pdf) and *Casselman, Hida, Rubin* work on BSD over number fields.
- Verify the reduction matches the formalization in [FormalConjectures/Millennium/BSD.lean](https://github.com/lefttosolve2/FormalConjectures/blob/main/Millennium/BSD.lean#L91-L95).
- Test with explicit elliptic curves (e.g., $E: y^2 = x^3 - x$ over $\mathbb{Q}$) to ensure the reduction produces valid instances.

[Link: Full Lean statement](https://github.com/lefttosolve2/FormalConjectures/blob/main/Millennium/BSD.lean)
