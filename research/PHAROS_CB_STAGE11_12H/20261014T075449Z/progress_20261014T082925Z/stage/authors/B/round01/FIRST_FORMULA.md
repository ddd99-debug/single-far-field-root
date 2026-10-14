# Zero-twist open arc: first complete successor

2026-10-14, stage11r2b. AUTHOR_UNVERIFIED; no native submission authorized.
All symbols below are local to this document. This is an author derivation,
not a new fact or a claim of general CB uniqueness.

Use the actual exposed orthogonal tube and gauge of facts
e134fee5ad2d6fa8, 352e15c5acb74e86 and 5c672a0e2a039ba2:
T'=x e1+y e2, e1'=-x T+tau e2, e2'=-y T-tau e1,
Gamma1=(t,f1(s,t)), Gamma2=(-f2(s,t),t),
f1=a t^2+b t^3+c t^4+d1 t^5+O(t^6),
f2=e t^2+f t^3+g t^4+d2 t^5+O(t^6).
The symbols d1,d2 here denote wall coefficients. Fix a nonempty open arc
I on which tau=0. Equality of the actual complete far fields forces
delta=b+f=0 by e134fee5ad2d6fa8, so f=-b throughout I.

For an actual least section W_n=A(s) Im(X+iY)^n, n positive even,
define K=x^2+y^2 and

    C=-2ae-b-ax+ey+xy/2,
    D=2(ae)'+b'+x a'-y e',
    B=d1-d2+2(ag+ec)-(2ae+3b)(a^2+e^2)-a'e',
    V=(K/4)C-(2ae+b)k^2+(-a x''+e y'')/4
                        +(x y''+y x'')/8+5x'y'/24.

The complete raw degree n+4 residual, after the full odd wall response,
is n(n+4)/[(n+1)(n+3)] times

    L_n A = C A''+[C'+(n+2)D]A'
          +[(n+1)(n+3)B+(n+1)D'/2+V]A.                 (F1)

This expression has been derived from the finite PDE and BOTH wall
substitutions, with arbitrary A, without dividing by A or tau. Its
carrying derivation is being written in WHOLE_ZERO_ARC.md.
The arbitrary degree n+2 harmonic Z H_(n+2), together with its ENTIRE
degree n+3 response -(n+2)Z[a C_(n+3)+e H_(n+3)], contributes exactly
K_(n+2) T_(n+2)Z=0, where K_j=j(j+2)/(j+1).
The degree n+4 harmonic remains free and is absent from this row.
This cancellation does not make Z zero or remove it from later rows.

Immediate candidate phase consequence on every interval where C!=0:

    w=Im(conjugate(A)A'),
    (Cw)'+(n+2)D w=0.                                (F2)

The weighted current Cw exp((n+2) integral D/C) is constant. Zero versus
nonzero w is preserved on such an interval. This does NOT force w=0;
a second-order real equation can carry both physical phases at one n.

If C=D=0 identically on a subarc and one fixed sign epsilon satisfies
epsilon B>=0 and epsilon(15B+V)>0 there, then (F1) annihilates every
possible positive even origin. A full actual-own-fluid least-section
consumer is required and will be included in the whole manuscript.

## Paid and unpaid arrows

- PAID: equal complete far fields -> equality only in unbounded E ->
  common one-sided jets and both original wall substitutions
  (e134fee5ad2d6fa8; 2c98210dc59fde04).
- PAID: every actual nonzero real projection has finite full boundary
  order at every original wall point (2c98210dc59fde04).
- PAID: tau=0 on I -> delta=0 on I (e134fee5ad2d6fa8).
- AUTHOR DERIVATION: full zero-arc raw successor (F1), its exact Z
  cancellation, and current law (F2). Not submitted or accepted.
- UNPAID in general: forcing the weighted current to vanish, eliminating
  the later physical phase, controlling all later forced rows, or showing
  a given zero arc satisfies the displayed sufficient exclusion condition.
- General N/X/CB/SC remain independently OPEN.
