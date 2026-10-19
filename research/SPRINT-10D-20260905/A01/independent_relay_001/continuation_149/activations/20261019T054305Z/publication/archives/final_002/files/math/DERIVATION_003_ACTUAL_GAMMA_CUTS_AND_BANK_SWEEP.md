# Original-gamma cut equations and the continuing full-bank sweep

AUTHOR_RESEARCH; outside the accepted scopes of frozen review_001 and review_002. These calculations support the
same carrying-cap transport problem. They neither replace it by a finite
contact count nor assert that a pure-T cycle carries p-U.

## 1. Exact whole-wall cut equations along the ORIGINAL path

Keep x(B)=u(B)+i w(B), zeta=u-r, T=sqrt(B^2+w^2), B in [b,b+2R_g],
with C!=0 and the original root. Use nu,t,l=nu cross t without rotating
the quartic coefficients. A real source is Z=A+h nu+xi t+eta l. The full
negative-real cut equations are exactly

 xi=w(zeta-h)/B,
 P(A+h nu+[w(zeta-h)/B]t+eta l)=-mu,
 (zeta-h)^2/B^2+eta^2/T^2<=1,                  mu=0,lambda. (G1)

This follows by setting Im q=2[(zeta-h)w-B xi]=0, then substituting in
Re q. No axial source substitution, root deletion or transverse assumption
is made. The incidence circle is parametrized by

 h=zeta+B cos theta, xi=-w cos theta, eta=T sin theta.      (G2)

In original Cartesian coordinates this is
(u+B cos theta, alpha-w t2 cos theta-T t3 sin theta,
 beta-w t3 cos theta+T t2 sin theta). In particular no orthogonal
invariance of P has been used.

Set z=tan(theta/2), c=(1-z^2)/(1+z^2), s=2z/(1+z^2). The ACTUAL polynomial

 F_mu(B,z)=(1+z^2)^4 [f(u+B c)
  +f(alpha-w t2 c-T t3 s)+f(beta-w t3 c+T t2 s)-1+mu]       (G3)

has degree at most eight. Its leading coefficient is
P(u-B,alpha+w t2,beta+w t3)+mu. At B=b this is P(A)+mu<0;
it is not an identically zero algebraic function. At its zeros the missing
theta=pi point is explicitly retained in the second projective coordinate
chart. The polynomial itself never vanishes identically at an actual B:
the completely checked circular-section argument forces a zero-center
diagonal circle, whose value at a Q target is positive, not -mu. The same
argument works for mu=0. Multiplicity remains part of F_mu, not suppressed.

## 2. Finite parameter subdivision without a generic-input assumption

The coefficients of (G3) are real analytic algebraic functions on a
neighborhood of this compact B interval. This follows directly from the
original root formula, which has no root singularity there, and T>0.
Consider their field K over R(B); it is a finite algebraic extension.
Factor F_mu over K into pairwise coprime square-free factors with their
integer multiplicities. This is polynomial factorization in characteristic
zero; permanent repeated factors are retained with their multiplicity.

Every nonzero algebraic coefficient function has only finitely many zeros
or poles on this interval. To see the zero assertion without invoking a
stratification theorem, take its minimal polynomial over R(B). For a
nonzero function its constant coefficient is a nonzero rational function,
since otherwise the polynomial has a factor equal to the unknown variable.
At an analytic zero, away from the finitely many denominator exceptions,
that nonzero constant coefficient must vanish. A rational function has
finitely many zeros. Apply the same argument to the reciprocal for poles.

The square-free factors have nonzero discriminants and pairwise nonzero
resultants in K. This fact can equally be expressed by the finite Euclidean
algorithm: a square-free factor and its derivative, and any two distinct
factors, have polynomial combinations equal to 1 over K. Clear their
finitely many denominators. Except at zeros of these nonzero algebraic
coefficients, the specialized factors remain coprime and have simple roots.
Also remove the finitely many leading-coefficient and denominator zeros.
The resulting exceptional parameter set is finite. On every complementary
interval ordinary implicit differentiation gives analytic simple roots of
each square-free factor; their original multiplicities remain attached.
Complex-conjugate roots cannot become real without meeting, which would
be one of the removed events. Projective infinity is covered by the second
chart, so a root escaping that affine coordinate is not discarded.

Thus the actual endpoint data admit a finite subdivision with all repeated
roots and all collision parameters retained. This is a finiteness argument,
not an evaluated list of numerical parameters for an unspecified D. It is
not the desired source-chain theorem.

For completeness, the real plane section in (G1) is empty, a tangent point,
or one smooth strictly convex analytic oval, because P is strictly convex.
Possible changes of this section are also finite here. For each unit
direction n(B)=Im Y(B)/T, the maximum and minimum of n.Z on either compact
strictly convex level occur at unique points. Their analytic dependence
follows from the equations P=-mu and grad P parallel n: the Hessian is
positive on the tangent plane, so their bordered Jacobian is invertible.
Here is an elementary algebraicity check for those support values. With
lambda_n>0, each coordinate solves the cubic
4Z_j^3+2Z_j=lambda_n n_j for the maximum (use -n for the minimum). Thus
Z_j is algebraic over K(lambda_n). On the real branch, P(Z(lambda_n))+mu
is strictly increasing from -1+mu to infinity: differentiating gives
lambda_n times a positive quadratic form of the inverse positive Hessian.
It is therefore not identically zero as an algebraic function. Its minimal
polynomial has a nonzero constant coefficient in K(lambda_n). At the
support point P+mu=0, clearing denominators gives a nonzero polynomial
equation for lambda_n over K; specialization exceptions are among finitely
many nonzero coefficient zeros. Consequently lambda_n, Z and n.Z are
algebraic over K on this analytic branch. No general stratification or
global contour theorem is being imported. At B=b the cutting plane contains
the interior point A, hence neither support margin is zero. Those analytic
algebraic margins have only finitely many zeros by the preceding argument.
Between these events the oval persists. The finitely many (G3) incidences
then divide it into the entire negative-cut arcs. A wholly negative oval
with NO endpoints is retained as a closed cut component. Tangent point
sections and isolated multiple-root contacts are retained separately.

## 3. Exact source clearance of the continuing half-turn sweep

The explicit bank sweep (E3) also has a formula for the ACTUAL Y(B), not
just the endpoint. In old null coordinates write

 A_t=x(B)-r+B, B_t=x(B)-r-B,
 q=(a-A_t)(b_N-B_t)+s^2.

On a real negative-cut source (G1), put L^2=-q>=e^2 and

 H=h+B-zeta,  J=xi-w=-w H/B,
 b_N=h+i xi, s=eta,
 r=L exp(i phi), a=A_t+(r^2-eta^2)/(b_N-B_t).              (G4)

Whenever H>0 this has no denominator zero. Its endpoints are the two
actual real-source banks. The full roots are the displayed r, so |q|>=e^2.
Since s is real, the exact minimum of its T inequality over the entire
half-turn is determined by

 min_phi Re a
   =h+L^2(H-|H+iJ|)/|H+iJ|^2
   =h-L^2 B(T-B)/(H T^2).                                (G5)

Indeed the minimum of Re[(1+exp(2i phi))/(H+iJ)] over a full q turn is
(H-|H+iJ|)/|H+iJ|^2. With J=-wH/B this gives the last expression. Therefore
the WHOLE tube and its three-chain lie in the ACTUAL paid T precisely when

 h>0 and h-L^2 B(T-B)/(H T^2)>0,                          (G6)

under H>0. At B=b, w=0 and this reduces to h>0, recovering (E4).
The adverse term in (G5) is quadratic in w near the endpoint; it is not
an e^-2 forcing penalty. Compactness gives a positive initial interval
where every required bank and tube has this actual T clearance. All inner,
outer, seam and closed-component boundary terms obey the same product
boundary identity (E5). Finite target windows follow from their actual
compact q and source margins. No assertion that (G6) holds through B_dagger
has been made: if the real cut reaches h<=0, T alone no longer pays it,
and the OTHER old charts must actually cover the relevant source faces.

This continues the computed zero-charge bank completion where its genuine
source test holds. It cannot replace the non-T Xi of (E8)-(E10), whose
full period is -U. The carrying task is still to move Xi or the equivalent
whole graph through the full original interval, preserving all chart and
root labels. The finite cuts and local wall retractions do not pay that
remaining non-T source face or establish target novelty.
