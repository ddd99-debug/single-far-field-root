# F1 derivation 007 — symmetric-stress comparison and complete incident corrections

## Target kept exactly the same as C1

For the actual pair, let W_j be its own-material zero extension, and set

    rho=|W_1|^2-|W_2|^2,
    A=Re(grad W_1 tensor grad conjugate(W_1)
           -grad W_2 tensor grad conjugate(W_2)),
    G=integral_R3 A,
    dm=|q_1|^2 nu_1 dS_Gamma1-|q_2|^2 nu_2 dS_Gamma2.

These are the same objects in C1, not new fields or prescribed sources.
The missing symmetric pressure moment is

    M_il=integral x_l dm_i=-2 G_il.                         (7.1)

The full nonlinear pressure remains
B_C1(y)=-4pi rho(y)-2 integral A(x):K(x-y)dx.
We do not replace this quantity by the mixed phase moment Xi in record 006.

## What the mixed Euclidean word actually determines

With the notation of record 006, both whole-wall quantities

    Pi_c=integral (c.nu)|q|^2,
    Xi=integral [(a.nu)b_T+(b.nu)a_T]
                            .Im(conjugate(q)grad_Gamma q)

are fixed by the original full F. The second quantity is a FIRST spatial
moment of a tangential PHASE current; it is not a moment of |q|^2 nu.

The complete second-order identities separate into

    H_Gamma(U,(TR-RT)U)= i Pi_c/2,
    H_Gamma(U,(TR+RT)U)= -Xi.                              (7.2)

All curvature and real amplitude-derivative terms in the second identity
cancel by closed-wall integration, leaving Xi, not M. The first identity
is precisely [T,R]=T_c, hence ordinary transverse force.

In symbols,
TR+RT=2 a_i b_l partial_i partial_l+(d cross a).grad.
The first term is still second order. Replacing it with a first-order
symmetric affine deformation would delete its Hessian action on the
actual field. It is not an identity modulo the scalar Helmholtz equation.

Thus the attempted moment recovery at this order ends with EXACTLY Xi
and Pi_c. Equality of these two measured radiation functionals is valid
on the pair, but (7.1) has not been determined.

## An additional bilinear check, without hiding conjugation

Use the unconjugated flux
L_Gamma(v,w)=integral(f_v g_w-g_v f_w).
For two outgoing homogeneous Helmholtz fields its outer flux is zero:
the leading outgoing terms cancel and the remaining full tails vanish.
For v=TU,w=RU the exact boundary expression is

    L_Gamma(TU,RU)
       = integral (alpha r-beta t).q grad_Gamma q
       = (1/2) integral gamma q^2.

Consequently integral (c.nu)q^2=0.
This is an actual complex square-source moment, not a positive pressure
moment. It follows already from the first-order pairing (U,T_c U):
the original-plane outer term is -F_{T_c}(-d)=0 because c.d=0.
It therefore does not add a two-wall constraint. In particular q^2 must
not be replaced by |q|^2; their phase dependence is essential.

## Exact incident corrections for generators which do not annihilate p

For any real Euclidean Killing field X=A_X x+a_X, A_X skew, define

    h_X=Xp=i k(X.d)p,
    eta_X=partial_nu h_X
          =[i k(A_X nu).d-k^2(X.d)(nu.d)]p.

Although Xs is outgoing and homogeneous, XU may contain this entire
incident term. Let xi_X=X.nu and x_T=X-xi_X nu, and put

    f_X^0=xi_X q,
    g_X^0=x_T.grad_Gamma q-H xi_X q.

The ACTUAL outgoing derivative Xs has the complete Cauchy data

    f_X=f_X^0-h_X,     g_X=g_X^0-eta_X.                    (7.3)

For a word K, the same rule is
(f_{Ks},g_{Ks})=(f_{KU}-Kp,g_{KU}-partial_nu Kp), with the full jet
recurrence (6.3). One must compute Kp in the actual order of the word.

For clarity, the full incident correction to a mixed Green form is

    H_Gamma(Xs,Ys)=H_Gamma(XU,YU)+C_XY,

    2i C_XY=integral[
       -conjugate(f_X^0) eta_Y-conjugate(h_X) g_Y^0
       +conjugate(h_X) eta_Y+conjugate(g_X^0) h_Y
       +conjugate(eta_X) f_Y^0-conjugate(eta_X) h_Y].       (7.4)

Every original p, q and tangential derivative is retained in (7.4).
No new incidence response has been measured or substituted.

For the selected transverse T and axial R, h_T=h_R=0, so (7.4) vanishes
for a checked reason. A rotation about an axis not parallel to d generally
has h_R nonzero and cannot inherit the simplified formula.
Even for axial R, a nontransverse ordinary translation has Tp=i k(a.d)p;
if it is used as a first-order partner, that term must be kept.
The mixed words TR and RT still annihilate p in this last special case,
but this does not make TU outgoing. Its mixed plane flux with RU happens
to vanish because R_SF(d)=0, which must be explicitly checked.

This identifies precisely where an apparent extra source moment could
otherwise be manufactured by deleting Kp.

## Direct stress test: a symmetric affine generator pays the missing G

Let C be a fixed real SYMMETRIC matrix and Y(x)=Cx.
This is a mathematical multiplier on the same fields, not a shape change.
It is not a Euclidean Killing generator unless C=0. Its commutator is

    [Delta+k^2,Y.grad]U=2 C:Hess(U).                      (7.5)

Choose one enclosing sphere S_R containing both materials. On each own
truncated exterior, Green's identity for U and Y.grad U gives

    outer_j + integral_Gamma_j (Y.nu_j)|q_j|^2
       = 2 Re integral_{G_j intersect B_R}
                              conjugate(U_j) C:Hess(U_j).

This uses the REAL part of the unnormalized Wronskian.
The own-wall sign is positive because the inner fluid normal is -nu.
Integrating the Hessian on the right by parts gives an outer boundary
term minus 2 integral C:A(U_j); the own-wall integration term vanishes
because U_j=0 there.

Subtract the two identities. The actual total fields, all their
derivatives and the multiplier coincide on S_R, so BOTH outer terms
cancel exactly, before a limit. The result is

    integral (Cx).dm=-2 C:G.                             (7.6)

This is exactly (7.1) contracted with C. It does not set either side to
zero. All original incident terms in YU were kept; they canceled only in
the legitimate common-sphere subtraction. No unknown field was evaluated
through an opponent's material.

Even choosing C d=0, so that (Y.grad)p=0, does not rescue a source-free
radiation argument. The bulk commutator (7.5) remains. In fact

    (Y.grad)s(r omega)
       = exp(i k r) i k(omega.C omega)F(omega)/(4pi)+O(r^-1),

so it is not a homogeneous outgoing field with the ordinary 1/r
farfield. Applying the positive homogeneous radiation Gram formula to it
would discard precisely the nonzero bulk term (7.5).

Conversely, all Lie BRACKETS of the allowed translations and axial
rotation remain Euclidean Killing fields: [T_a,R]=T_{d cross a} and
[T_a,T_b]=0. Their affine derivatives have zero symmetric strain.
The examined second-order anticommutator stays a higher-order symmetry;
(7.2) computes what it costs on the actual wall. It does not evade (7.5)
by pretending to be Y.grad.

## Pair-specific conclusion and first open arrow

At the tested mixed second order, the source jets cancel down to force
and phase-current moments, both fixed by the SAME original F for each
individual obstacle. The direct route to C1's symmetric stress moment
instead gives (7.6), retaining G as an unpaid bulk quantity.

First open arrow:
    the actual two-wall correlation must supply an independent relation
    recovering or constraining the SAME G (and ultimately the nonlinear
    C1 pressure), beyond (6.8), (7.2), and the tautological (7.6).

This arrow is unproved. We have not disproved that higher-order
combinations or a new geometric input could yield it. No further abstract
unitary examples, physical counterexamples, geometry changes, new
measurements or truncated-mode substitutions were used.

## Dependencies and reproduction

Uses the full C1 intensity/stress definitions and rederives the affine
moment formula here. Uses record 006 for the surface recurrence and full
mixed Green form. No B29 acceptance is imported.
Check (7.2) directly from (6.7), (7.4) by expanding the two complete Cauchy
pairs, (7.5) by differentiating the affine vector field, and (7.6) on each
smooth own exterior with the same outer sphere.
The distributional extension and all hidden-fluid terms remain those of
J-U001/C1, with no hidden equality.
FRESH_NOT_SUBMITTED; NOT_FORMALIZED. N/X/CB/SC remain OPEN.

