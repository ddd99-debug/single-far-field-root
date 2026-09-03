# G-002--G-004 instantiation and dependency map

## Frozen hypothesis map

| Object or implication | Exact evidence and check | Status |
|---|---|---|
| Project variables, obstacle class, coefficient-one incident wave, complete complex data | `control/PROJECT_CHARTER.md` at BASE_COMMIT | BOUND |
| `\(u_1=u_2\)` only in `\(\Omega_\infty\)` | merged `rounds/R000/p0_g001/account_B_candidate/G001_EXACT_STATEMENT.md`, equations (3)--(13) | BOUND |
| Local analyticity and connected-domain UCP | merged `rounds/R000/p0_g001/account_B_candidate/G001_UCP_COMPONENT.md`, AN-SELF-001 and UCP-SELF-001 | BOUND |
| Physical side `\(A_i=K^\circ\setminus\overline D_i\)` and valid component typing | ROUND009 Theorem 7.1, lines 574--682; checked against Issue #75 | BOUND |
| Prior audit decision | Issue #74 comment `5519998608`; geometry and zero extension pass, capacity invocation is the first underived line | CONTEXT-BOUND |
| Historical ledger scope for G-002, G-003, G-004 | repaired `CLAIM_LEDGER.csv`, G-002--G-004 rows | CONTEXT-BOUND |

## Theorem card: H01-SELF-001

**Source.** `G002_H01_APPROXIMATION_LEMMA.md` in this candidate.

**Exact statement.** If `\(G\subset\mathbb R^3\)` is bounded and open and a
globally Lipschitz `\(W:\mathbb R^3\to\mathbb C\)` is zero on `\(G^c\)`,
then `\(W|_G\in H_0^1(G;\mathbb C)\)`.

**Hypotheses checked.** Boundedness and openness only; no condition on
`\(\partial G\)`.  Complex-valued functions are treated componentwise.

**Proof mechanism.** The estimate `\(|W|\le L\delta\)` cancels the derivative
of a smooth distance cutoff.  The strictly interior layers decrease to the
empty set, giving their measure limit without measuring the boundary.  Each
cutoff has positive support distance from `\(G^c\)`, so an approximate
identity stays in `\(G\)`.  A diagonal sequence closes the defining
`\(H_0^1\)` approximation.

**Application.** `\(W=E_G(u_i|_G)\)` after the accepted finite-cover/local
extension construction is rechecked in `G002_EIGENDOMAIN_CHAIN.md`.

**What must not be substituted.** A trace theorem, a capacity
characterization, direct convolution across `\(G^c\)`, or a Lipschitz
boundary assumption.

## Theorem card: UCP-SELF-001

**Source.** Exact merged Git blob
`rounds/R000/p0_g001/account_B_candidate/G001_UCP_COMPONENT.md` at
BASE_COMMIT.

**Exact statement used.** A complex `\(H^1_{\mathrm{loc}}\)` distributional
Helmholtz solution on an open connected subset of `\(\mathbb R^3\)` that
vanishes on a nonempty open subset vanishes throughout that connected set.

**Definitions and hypotheses.** Constant real coefficient `\(k^2\)`,
interior solution, and connected open ambient set.  The merged proof first
derives local analyticity and then uses an open-and-closed Taylor-zero set.

**Applications.** For G-002, the ambient set is the connected physical
exterior `\(X_i\)`.  For G-003, it is again `\(X_i\)` and the solution is
`\(a\Re u_i+b\Im u_i\)`.  Neither application uses the possibly disconnected
full common exterior or crosses `\(D_i\)`.

## Lemma-obligation map

| ID | Obligation | Exact closure |
|---|---|---|
| H01-1 | `\(|W(x)|\le\operatorname{Lip}(W)\delta(x)\)` | nearest point in closed `\(G^c\)` and pointwise `\(W=0\)` there; (H3) |
| H01-2 | valid smooth distance cutoff and a.e. gradient | explicit `\(\eta\)` in (H5), Lipschitz chain rule, `\(|\nabla\delta|\le1\)`; (H8) |
| H01-3 | boundary-layer measure tends to zero for arbitrary boundary | bounded decreasing strictly interior layers with empty intersection; (H9)--(H11) |
| H01-4 | cutoff-gradient control | `\(|W|\le L\delta\)` cancels `\(1/\varepsilon\)`; (H13)--(H14) |
| H01-5 | compact containment | support lies in compact `\(\{\delta\ge\varepsilon\}\cap\operatorname{supp}W\)`; (H16)--(H17) |
| H01-6 | noncircular interior mollification | translation continuity is justified from box-simple functions, then applied to the function and weak derivatives; (H18)--(H22) |
| H01-7 | one approximating sequence | `\(\varepsilon_n=1/n\)`, `\(r_n<\varepsilon_n/2\)`, error `<1/n`; (H23)--(H24) |
| G002-1 | valid geometry and zero boundary value | `G002_EIGENDOMAIN_CHAIN.md`, (G2.1)--(G2.4) and two boundary cases |
| G002-2 | globally Lipschitz compactly supported zero extension | finite local cover, Lebesgue number, far-pair bound, and nearest-boundary cross estimate; (G2.5)--(G2.7) |
| G002-3 | form-domain membership | instantiate H01-SELF-001; (G2.8) |
| G002-4 | weak eigen-equation | distributional Helmholtz identity on compactly supported tests and defining-density limit; (G2.9)--(G2.12) |
| G002-5 | nonzeroity | merged UCP only in connected `\(X_i\)` and `\(0=1+O(t^{-1})\)` contradiction; (G2.13)--(G2.15) |
| G003-1 | real form-domain typing | real and imaginary parts of explicit complex approximants; (M1)--(M3) |
| G003-2 | real independence | UCP in `\(X_i\)` plus exact sequences `\(t_j\)` and `\(s_j\)`; (M5)--(M13) |
| G004-1 | real dimension at least two | membership plus real independence; (M14) |
| G004-2 | complex dimension at least two | real and imaginary parts of a putative complex relation; (M15)--(M17) |

## Elementary analytic facts used with exact scope

1. A Lipschitz scalar function is weakly differentiable with essentially
   bounded derivatives, and the a.e. chain and product rules apply.  Issue
   #75 expressly requires this fact; it is applied componentwise, not as a
   boundary theorem.
2. Lebesgue measure is continuous from above for a decreasing family once
   one member has finite measure.  Boundedness of `\(G\)` supplies finiteness,
   and the intersection is proved empty.
3. Translations are continuous in `\(L^2(\mathbb R^3)\)`.  The candidate
   includes a box-simple-function proof, so mollification does not invoke the
   target density conclusion.
4. Distributional differentiation commutes with convolution by a smooth
   compactly supported kernel.  This is applied to each already existing
   weak derivative of `\(V_\varepsilon\)`.
5. The smooth sound-soft direct problem has the local `\(C^1\)`
   up-to-boundary representative/extension used in the finite cover.  This
   precise application was accepted by Issue #74 and is not generalized to
   `\(\partial G\)`.

No retrieved external theorem, capacity result, or trace theorem is used.

## Dependency-ordered stop scan

All obligations through G-004 close.  The first unproved or false line is
`NONE`, and the first gap class is `NONE`.  The proof stops immediately after
the complex dimension conclusion.  It makes no assertion at G-005,
UA-GLOBAL-001, OPEN-18.2, or any downstream arrow.
