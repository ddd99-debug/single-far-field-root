# A003 — Qualified comparison at every zero and rank case

Problem: `cb2d/CB2D-R001-20261016`. RH_MODE = RETHLAS_ONLY. Author A.
Terminal verdict: CHECKPOINT. Evidence: author algebraic correction, pending
independent review. This is a new addendum; no earlier file is replaced.

**Correction:** A002 (1.2)'s reverse-triangle inequality is unconditional.
Its quotient requires `|Q_q|+|Q_barq|>0`. At `Q_q=Q_barq=0`, use the
undivided inequality, which reads `0>=0`. Both determinant implications
retain `q!=0`. No zero or rank-degenerate arrival is removed.

**First open arrow, unchanged:** the complete original endpoint/holomorphic
graph system, with its actual two-wall source realization and every
rank-degenerate case, excludes the same-S witness carrying positive original
disk angular measure mu. This addendum supplies no such exclusion.

## 1. Setting and dependencies

The target is comparison (1.2) and its use with (3.1), (4.1) and (4.4) in
`A002_FULL_SOURCE_REFERENCE_TRANSPORT.md`. The frozen reviewed snapshot has
SHA256 `d72e1d8adeb4afcc3f6045e60867ac3c518784b658adddf7a1a15c122f5626cc`;
the later final author version has SHA256
`113a00defc0448d26a53adb886920ccb07e11fb729041dff775f4d5c92066a21`.
Both contain the same comparison requiring this qualification.

At an actual regular mixed collar write `b=gamma(t)`, `tau=b'`, `|tau|=1`,
and `w=g(t)`. For each original phase `f=q` or `f=bar(q)`, the source field is

\[
 F_f(t;z,w)=X_f(z,w)-\frac{i}{2}\mathcal A_f(t;z,w)
                      +\frac{in}{2}\mathcal B_f(z,w).
\]

Here `mathcal A_f` is A002's complete fixed-end J arc, `mathcal B_f` its
complete whole-wall period, `X_f` the specified full source reference, and
`n` the actual fixed-sheet integer on this collar. All regular E terms,
logarithmic terms, original plane terms, and endpoint data remain in these
objects. Define field derivatives before restriction by

\[
 P_f=\partial_z F_f,\quad Q_f=\partial_w F_f,
 \quad A=Q_q,\quad B=Q_{\bar q},
 \quad d=|B|^2-|A|^2,\quad \Delta=qB-\bar q A.
\]

The letter `A` here is a scalar derivative, not the arc `mathcal A_f`.
`Q_barq` denotes the second original phase derivative; it is not identified
with `overline(Q_q)` at a mixed point. The scalar conjugate of the actual
source density is `bar(q)`. The two walls retain their different actual
densities `q_-` and `q_+`; the comparison does not identify them.

R1's frozen `FIRST_REPORT_002.md`, especially section 8, identifies the
quotient issue. The proof below checks it directly. Its algebraic part uses
only complex absolute values. Its endpoint interpretation uses the existing
full two-phase equations, not the later Hartogs, density-reconstruction, or
reflection additions. No external theorem is imported.

## 2. Qualified algebraic statement and proof

**Statement.** For every `q,A,B in C`, put `s=|A|+|B|`. Then

\[
 |\Delta|\ge |q|\,\bigl||B|-|A|\bigr|.                 \tag{A003.1}
\]

This includes `q=0` and `A=B=0`. The division-free comparison

\[
 s|\Delta|\ge |q|\,|d|                               \tag{A003.2}
\]

also holds for every triple. On the domain `s>0`, and only there as a literal
quotient, (A003.1) can be written

\[
 |\Delta|\ge |q|\,\bigl||B|-|A|\bigr|
             =\frac{|q|\,|d|}{|A|+|B|}.              \tag{A003.3}
\]

At `s=0`, both `A` and `B` vanish, so `Delta=d=0`; (A003.1) and (A003.2)
are `0>=0`. No value for the quotient `0/0` is assigned. Even when `q=0`,
multiplication by its zero modulus does not make that undefined quotient
legal.

**Proof.** Apply the reverse-triangle inequality to `qB` and `bar(q)A`:

\[
 |qB-\bar q A|\ge\bigl||qB|-|\bar q A|\bigr|
                 =|q|\,\bigl||B|-|A|\bigr|.
\]

For nonnegative `|A|,|B|`, factor the difference of squares:

\[
 |d|=\bigl||B|-|A|\bigr|\,(|A|+|B|).
\]

Multiplying the first inequality by `s>=0` proves (A003.2) without division.
Dividing this factorization by `s>0` proves (A003.3). These calculations also
give the asserted zero case directly. This proves the qualified statement
at author level; this response is not its independent acceptance.

## 3. Exact determinant implications

For `q!=0`, the legitimate implications are

\[
 d\ne0\ \Longrightarrow\ \Delta\ne0,
 \qquad
 \Delta=0\ \Longrightarrow\ d=0.                    \tag{A003.4}
\]

Indeed `d!=0` already implies `s>0`, so the right side of (A003.3) is strictly
positive. Alternatively, when `q!=0`, `Delta=0` is exactly
`B=(bar(q)/q)A`, whose multiplier has modulus one. This proof includes
`A=B=0` without any quotient by `s`.

The qualifier `q!=0` is retained in both implications. At `q=0`, one has
`Delta=0` for every `A,B`, with no conclusion about `d`. For example,
`q=0,A=1,B=2` gives `Delta=0,d=3`. Conversely, `d=0` need not imply
`Delta=0`, even for nonzero `q`: `q=1,A=1,B=-1` gives `d=0,Delta=-2`.
These are exact scalar algebra tests, not realizations of a physical source.
They justify no claim that either triple occurs on an original wall.

For interpretation as a gradient determinant, retain BOTH complete endpoint
equations:

\[
 \tau P_q+A g'+\frac{iq}{2}=0,
 \qquad
 \tau P_{\bar q}+B g'+\frac{i\bar q}{2}=0.            \tag{A003.5}
\]

Multiplying the first by `B`, the second by `A`, and subtracting cancels the
velocity exactly and yields

\[
 P_q B-P_{\bar q}A=-\frac{i\Delta}{2\tau}.            \tag{A003.6}
\]

Here division by `tau` is legal because `|tau|=1`. Thus `q!=0,d!=0` implies
nonzero frozen-t complex gradient determinant. Neither (A003.6) nor this
implication asserts analytic dependence on the moving source parameter.
When `q=0`, (A003.6) vanishes even if the real velocity map below has full
rank. These are different determinants throughout.

## 4. Every real-rank case and the remaining equations

Set

\[
 C=-\tau P_{\bar q}-\bar\tau\,\overline{P_q},
 \qquad L(v)=Bv+\bar A\bar v.
\]

Adding the second equation of (A003.5) to the complex conjugate of the first
gives `L(g')=C`. Writing `v=x+iy`, its real matrix is

\[
 \begin{pmatrix}
  \Re B+\Re A&-\Im B-\Im A\\
  \Im B-\Im A&\Re B-\Re A
 \end{pmatrix},
 \qquad \det_{\mathbb R}L=d.                         \tag{A003.7}
\]

The cases are exhaustive, regardless of whether `q` vanishes:

1. **`d!=0`: rank two.** The unique solution of the conjugacy combination is
   \[
    v=\frac{\bar B C-\bar A\bar C}{d}.
   \]
   The first complex equation in (A003.5) must still be imposed. The
   combination and that residual together recover the second equation.

2. **`d=0` and `(A,B)!=(0,0)`: rank one.** Both `A` and `B` are then nonzero
   and have the same modulus. Consistency is equivalent to
   \[
    \bar B C-\bar A\bar C=0.
   \]
   Necessity follows by eliminating `bar(v)`. For sufficiency, divide
   `Bv+bar(A)bar(v)=C` by `B`; its conjugate coefficient has modulus one,
   so its image is a real line. The displayed condition says exactly that
   `C` lies on that line. Equivalently, the two rows of the complex system
   for `(v,bar(v))` are dependent with the same dependence on the right
   sides. The solution set of the real equation is an affine real line.
   This is one free real velocity for this equation alone; the remaining
   complex residual is still required and may further restrict it.

3. **`A=B=0`: rank zero.** The combination requires `C=0` and imposes no
   velocity condition. The original equations separately require
   \[
    \tau P_q=-iq/2,\qquad \tau P_{\bar q}=-i\bar q/2.
   \]
   Their combination does not replace them. For both `q=0` and `q!=0`,
   `Delta=d=0` and the quotient in old (1.2) is undefined.

These cases preserve precisely the zero block already retained in A002
section 4 and reconstructed by R1. They make no original-mu null-set claim
for `q=0`, `d=0`, `Delta=0`, or `A=B=0`. No part of the actual mixed witness
is discarded by this addendum.

## 5. Scope, first unpaid implication, and reproduction

The reviewer correctly diagnosed a literal domain error in the quotient;
it is not a failure of the unconditional inequality. The nondegenerate
determinant inference survives unchanged under its preceding `q!=0`
hypothesis. The displayed replacement supplies no missing analytic
regularity, source contact continuation, or source exclusion.

All original k,d,p, both walls and phases, full source kernels, actual sheet
transport, endpoints, resonance, and hidden-fluid obligations remain. R005 C
retains only its inherited scope concerning positive original-mu mixed mass
under hypothetical N2. No finite-degree, filling, analytic-wall, or
positive-measure-contains-arc assertion is made. The first open arrow is the
one stated at the beginning; M, general N2, X2 and CB2D remain open.

Reproduce the correction by applying reverse triangle, factoring `d`, and
separating `s=0` before division. Recompute (A003.7)'s determinant and keep
both equations (A003.5). The two scalar examples test the prohibited
implications without a physical construction. Check the binding and review
chronology in `A003_REVIEW_RESPONSE.md`. No whole-problem verifier or Lean
submission is appropriate for this local correction.
