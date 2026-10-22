# R008 B002 — Actual singular-neighborhood attack with the second-order matrix

RH_MODE=RETHLAS_ONLY. Same native author B. AUTHOR_RESEARCH, not independent
acceptance. Original problem `cb2d/CB2D-R001-20261016` and all fixed-source
quantifiers are unchanged. This is the second, distinct actual calculation
of this subround, after proving the OPEN P=0 local theorem.

## 1. Aim, hypotheses and exact relation to the preceding work

The new question is whether the now regular C_1/C_{1,1} matrix, together
with BOTH reflected value constraints, controls an actual singular arrival
without an open P=0 interval. All symbols and complete histories are those
in OPEN_P_ZERO_THEOREM_002.md, sections 1-3. We retain the same fixed
bidisks, original histories, phases, graph, density, cut and integer.

Take an actual collar point t0 with q,A,v,rho nonzero and

    P(t0)=0,  dot P(t0)=0.                                      (1.1)

The derivative condition holds at a nonisolated zero of the smooth P
trace, and in particular at the relevant good cubic points of the exact
A004 result. It is stated explicitly; it is not inferred from a single
zero. Equation (3.1) of the open-arc paper, used only at this point, gives

    F_{1,11}(X(t0))=-kappa rho(t0)L_1(t0) !=0.

Thus the same matrix M is invertible on a FULL SMALL NEIGHBORHOOD of this
point in actual t and in the Banach state space. This is a useful paid
local property even when P is not identically zero nearby.

We now use the whole actual neighborhood, with P and Delta allowed to
vary. The purpose is not to extend a measurable set to an interval. No
old fold/cubic substitute example is repeated. The equations below use
the actual full history and actual two-phase constraints. The finite-type
calculation in section 4 is explicitly identified as a coordinate form of
the OLD fixed-root theorem, not new source regularity.

## 2. The EXACT omitted forcing on a general actual neighborhood

On the actual trace define, at the reflected point Y,

    p_c=C_{1,1}(Y)=bar P,
    a=C_{1,2}(Y)=bar A,
    s=C_{1,11}(Y)=overline(F_{1,11}(X)),
    j=C_{2,2}(Y)/a,
    delta=C_{2,1}(Y)-j p_c,
    N=j L_2-L_1,
    Q=bar tau/tau,
    d_y=Y_2-z=bar rho.                                        (2.1)

The name p_c denotes a derivative trace; it is NOT the incident plane p.
On a smaller neighborhood a and s are nonzero. The field PDE and the
first value constraint give C_{1,12}(Y)=-kappa C_1(Y)=0, even where
p_c!=0. Consequently the full matrix, when evaluated on the actual trace,
is

    M=[[p_c,a],[s,0]],  det M=-a s.                            (2.2)

Its off-constraint definition still includes C_{1,12}, as before.

Differentiate the two identities C_1(Y)=0 and C_{1,1}(Y)=p_c, using the
complete endpoint derivative (3.5) of the other paper. The result is

    M dot Y = r + (0,dot p_c)^T,
    r=(-L_2,kappa d_y L_2)^T.                                (2.3)

Set u=M^{-1}r and H=M^{-1}(0,1)^T. On the actual trace this reads

    u_1=kappa d_y L_2/s,
    u_2=(-L_2-p_c u_1)/a,
    H=(1/s,-p_c/(a s))^T,
    dot Y=u+H dot p_c.                                      (2.4)

This is an exact identity on the whole actual neighborhood. The FIRST
incorrect shortcut would be (2.3) with its last term deleted merely
because p_c vanishes on a nonisolated or positive-measure set.

There is an independent sign/conjugacy check. Since
dot bar P=Q overline(dot P), dot P=F_{1,11}+kappa rho L_1 and
bar L_1=-L_2/Q, one obtains

    dot p_c=s Q-kappa d_y L_2=s(Q-u_1).                       (2.5)

Hence the first coordinate of (2.4) is Q, exactly the actual
derivative of bar b with respect to b. Both rho and its conjugate have
the correct occurrence; no reflected phase or endpoint term is missing.

## 3. Add the FULL second phase: the coefficient of the missing derivative

The actual second value constraint has derivative

    0=L_1+DC_2(Y) dot Y.                                     (3.1)

Define its residual under the proposed regular matrix flow by

    R_2=L_1+DC_2(Y)u.                                       (3.2)

From (2.4), without division by delta,

    DC_2(Y)H
      =C_{2,1}/s-C_{2,2}p_c/(a s)=delta/s.

Therefore the EXACT combined equation is

    0=R_2+(delta/s) dot p_c.                                 (3.3)

Computing the residual itself gives the same answer:

    R_2=L_1-jL_2+delta u_1=-N+delta u_1.                     (3.4)

The full two-phase value identities on the actual trace give N=delta Q,
so (2.5) verifies

    R_2=delta(u_1-Q)=-(delta/s) dot p_c.                     (3.5)

This use of N=delta Q is only a check of the actual-trace residual. It
is NOT promoted to a holomorphic state identity or a difference estimate.

In particular, at delta=0 the second phase gives R_2=0 but does not
determine dot p_c. At delta!=0, solving (3.3) divides by delta and loses
a uniform bound near the singular set. No estimate |R_2|<=C|delta| with
a Lipschitz quotient on neighboring full states has been established.
On the actual trace (3.5) just rewrites the original unknown derivative.
The modulus-one fact |Q|=1 cannot repair this defect.

For orientation relative to the original notation,

    delta=overline(V),
    V=F_{2,1}-(B/A)F_{1,1}=i Delta/(2 tau A),
    Delta=qB-bar q A.

Thus delta and Delta vanish on the same actual portion; the matrix is
regular there while the additional value constraint still loses the
derivative that would identify the real reflected trace.

## 4. What the OLD full cubic type says in these NEW matrix coordinates

This section checks that the residual calculation has not discarded the
full finite type. Assume additionally the exact good-cubic hypotheses of
A004 at t0: q,A,B,v,h' are nonzero,

    Delta=Delta_t=Delta_tt=0,  P=P_t=0.

At the FIXED actual history C_{t0}, solve C_1(eta)=0 as eta_2=psi(eta_1).
Along this curve p_c=C_{1,1}(eta) is a holomorphic local coordinate because

    d p_c/d eta_1=C_{1,11}+C_{1,12}psi'=s !=0

at the base (indeed C_{1,12}=-kappa C_1=0 on this curve). Parametrize it by
eta=Y(p_c). Its derivative is exactly H from (2.4). If
R(eta_1)=C_2(eta_1,psi(eta_1)), then

    d(C_2(Y(p_c)))/d p_c=delta/s.                            (4.1)

The old cubic theorem, with coefficient reflection applied to its fixed
constant-h combination, gives R=R'=R''=0 and

    R'''=overline(h' F_{1,11})=overline(h') s !=0.

Consequently, at p_c=0 in this fixed-state coordinate,

    C_2(Y(p_c))=overline(h') p_c^3/(6 s^2)+O(p_c^4).          (4.2)

The derivative of this constraint, (4.1), loses two orders in p_c at the
base. This is fully consistent with (3.3), not a new first-order row for
the moving problem. The coefficients and the center of the frozen cubic
change with the full histories. Freezing them throughout the interval
would delete the actual J evolution. No such freezing is made.

Equation (4.2) merely re-expresses the exact old finite-type theorem in the
new constraint coordinate. It is not a new original-source estimate and
does not prove an analytic selector for the evolving actual histories.

## 5. An actual comparison estimate: integrate the missing derivative

The matrix vector field G of the open-arc paper exists near t0 under (1.1),
irrespective of an open P=0 premise. Let Z_a(t) be the actual full state.
Let Z_hat(z) be the analytic cap solution of Z'=G(z,Z) with EXACTLY the
same full initial state; its boundary trace solves dZ_hat/dt=tau G.
It preserves C_1(Y)=C_{1,1}(Y)=0. We do NOT assert that it preserves C_2
or matches the actual trace on the whole interval.

Embed H into the state as Hcal=(0,0,H), so that it acts only on Y. Formula
(2.3) gives the exact forced comparison equation

    d Z_a/dt = tau G(b(t),Z_a(t))+Hcal(Z_a(t)) (p_c)_t,
    d Z_hat(b(t))/dt = tau G(b(t),Z_hat(b(t))).                (5.1)

Set E(t)=Z_a(t)-Z_hat(b(t)), with E(t0)=0. Smoothness of the actual
histories and the nonzero determinant on the fixed neighborhood bound
Hcal and dHcal(Z_a(t))/dt by finite constants. These constants depend on
the actual smooth solution; no uniform analytic-source bound is asserted.
Integrating by parts, since p_c(t0)=0, gives

    E(t)=Hcal(Z_a(t))p_c(t)
       +integral_t0^t [tau(G(Z_a)-G(Z_hat))
                       -(dHcal(Z_a)/ds)p_c(s)] ds.           (5.2)

On either side of t0 (reverse the integration orientation if necessary),
local Lipschitz bounds and Gronwall therefore yield

    ||E(t)|| <= C [ |p_c(t)|+integral_between(t0,t)|p_c(s)| ds ], (5.3)
    ||F_a-F_hat||+||C_a-C_hat||
       <= C integral_between(t0,t)|p_c(s)| ds,               (5.4)
    |Y_a-Y_hat-H(Z_a(t))p_c(t)|
       <= C integral_between(t0,t)|p_c(s)| ds.               (5.5)

For (5.4), use the first two components of (5.1), which have no direct
(p_c)_t forcing, and integrate (5.3). Formula (5.5) follows from (5.2)
by the same bound. All norms are on the SAME fixed field bidisks.

These are paid INHOMOGENEOUS comparison bounds for the actual original
histories versus the constrained cap flow. They are standard consequences
of the exact new defect (2.3); they are not registered as global source
control. In particular they do not bound p_c itself. If p_c vanishes on
a set with gaps, (5.3) at another zero still contains the history integral
over those gaps. Zero value or flat jets at endpoints do not remove it.

## 6. Why the immediate absorption attempt fails EXACTLY

Let chi(Z)=C_{1,1}(Y). At any nearby state where the full M is invertible,
the derivative of this evaluation in the Hcal direction is

    Dchi(Z)[Hcal(Z)]
      =[C_{1,11}(Y),C_{1,12}(Y)] M^{-1}(0,1)^T=1.            (6.1)

Thus the instantaneous boundary term in (5.2) has coefficient exactly
ONE in the constraint coordinate. Using |p_c|<=C||E||, obtained from
chi(Z_hat)=0, in (5.3) does not give a small coefficient that can be
absorbed by shortening the interval. At the linear level it returns
p_c=p_c plus history terms. Indeed ||Dchi|| ||Hcal||>=1 by (6.1).

This is a diagnosis of the proposed absorption proof, not a counterexample
to an unknown stronger estimate on original scattering sources. It needs
no nonphysical fold/cubic construction and no fitted geometry or density.

There is an equivalent way to isolate the remaining source correlation.
Define on the auxiliary solution

    P_hat(z)=F_hat_{1,1}^z(X(z)).

The actual relation p_c=bar P and (5.4) give

    |P(t)-P_hat(b(t))| <= C integral_between(t0,t)|p_c(s)| ds. (6.2)

If one could establish P_hat=0 throughout the interval, (6.2) would close
Gronwall and recover the open-arc theorem. But the auxiliary constraint
C_hat_{1,1}(Y_hat)=0 does NOT imply P_hat=0: coefficient conjugacy of
F_hat,C_hat and Y_hat=bar X have not been obtained on that interval.
They are precisely what the missing boundary matching would provide.

The explicit surviving derivative in that proposed implication is

    P_hat' = F_hat_{1,11}^z(X)
               +kappa(phi(z)-Y_hat,1(z)) L_hat,1(z).         (6.3)

Here F_hat(X)=0 removes the mixed field derivative. Equation (6.3) is zero
initially under (1.1). It has not been proved zero nearby. The histories
in (6.3) contain all full reference/source terms. Replacing them by the
initial relation (3.2), or by conjugacy that is known only for the actual
trace, would be circular. No successive H_m constraints are added.

## 7. First unpaid estimate, coverage and four-layer status

The attempted extension would need a homogeneous bound, on a WHOLE
actual interval about the selected good singular point, sufficient for
uniqueness of p_c. A concrete first unpaid form is

    |p_c(t)| <= C integral_between(t0,t)|p_c(s)| ds.           (7.1)

Equations (3.3), (5.3)-(5.5) and (6.2) do not imply (7.1). Equivalently,
there is no proved bound controlling the P_hat contribution in (6.2).
This is a missing implication, not a declaration that (7.1) or a different
source-specific closure is impossible. A positive-measure P-zero set
alone supplies neither this estimate nor the required open arc.

The new open-P=0 theorem is therefore a mature AUTHOR local proposition
for external review. It covers that specified open-arc class. The second
attack establishes a regular matrix neighborhood at stationary P-zero
points and computes the exact missing forcing and its two-phase projection;
it does not cover the general measurable singular arrival class.

M: no original-mu class has been shown null or contradictory.
N2: open-P=0 actual local continuation is available at author level; the
same-S positive-original-mu mixed witness is not excluded.
X2: no new comparison across hidden fluid or nonnested geometry.
Original CB2D: unchanged and unproved; fixed k,d, coefficient-one plane,
full walls, both phases, E/Ec/J/log, q, layers, resonances and end terms
are retained. In particular no ph volume forcing is deleted.

## 8. Reproduction and evidence boundary

Recompute the full chain rule in (2.3), invert (2.2), and check (2.5) by
conjugating the actual dot P formula. Insert that velocity in BOTH value
constraints to obtain (3.3)-(3.5) without dividing by delta. In the optional
good-cubic case keep the fixed-history meaning in (4.2). Subtract the two
full Banach-state equations, integrate Hcal (p_c)_t by parts, and verify
the exact coefficient-one identity (6.1). These steps are analytic; no
numerical certificate is asserted. The external search results supplied
no theorem used as a black box. No complete original blueprint exists and
no whole-problem verification was submitted.

Terminal verdict: CHECKPOINT.
