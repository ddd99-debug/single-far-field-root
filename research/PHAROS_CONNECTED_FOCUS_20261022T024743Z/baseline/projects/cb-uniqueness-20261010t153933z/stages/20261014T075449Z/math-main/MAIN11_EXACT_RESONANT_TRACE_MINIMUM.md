# MAIN11 — exact full leading cost after all resonant shifts

2026-10-14. Main AUTHOR_UNVERIFIED continuation of MAIN08--10, for the
same actual canonical source and whole shell. No fact, new assignment,
native call or general uniqueness assertion. The stronger conclusion
here evaluates the leading optimization, not merely its outer lower bound.

Keep the entire finite-dimensional complex eigenspace E, the actual
inner-zero response v in H¹(Omega), and F(E)=0. Let t=Tr_+v. Define
E_eps and sigma exactly as in MAIN08--09, and write

 sigma_R=2|a_R|H²|R,
 B(v)=int_Gamma+ |r||t|²,
 C_R(v)=int |Tr_R v|² d sigma_R.

All these traces are the continuous H¹ traces constructed in MAIN09,
not invented point values on an arbitrary nodal set. R may be empty.
The proposed exact limit is

 lim_(eps->0) eps min_(z in E) E_eps(v+z)
   =(pi/4)[B(v)+min_(z in E) int|Tr_R(v+z)|² d sigma_R].       (1)

The minimizers on the left may depend on eps and need not be bounded.
Every original resonant mode and every original wall remains. There is
no claim that this positive cost is zero or nonzero for the actual v.

## 1. Whole-form identities and the only a priori coefficient bound

MAIN08--09 prove for each fixed H¹ w,

 E_eps(w)-P_eps(w)=Q(w),
 eps E_eps(w) -> (pi/4)||Tr_sigma w||²,
 dm_eps=eps³|grad rho|²/(rho²+eps²)² dx,
 m_eps ->(pi/4)sigma,
 int|w|²dm_eps<=C||w||_H¹²,
 dm_eps <= eps V_eps dx.                             (2)

The first limit in(2) is initially for fixed w, not a varying unbounded
family. That distinction is the main issue addressed here.

By MAIN10's actual phase-independence and finite-dimensional argument,

 E_eps(z)=P_eps(z)>=int mu|z|²/(rho²+1)
                         >=c||z||_H¹², z in E, eps<=1.       (3)

For each fixed eps the quadratic energy on the affine space v+E is
strictly coercive, hence has a unique minimizer z_eps. The competitor
z=0 and(2) show eps E_eps(v+z_eps)=O(1). The gradient triangle and(3)
then give

                  ||z_eps||_H¹<=C eps^(-1/2).         (4)

Every norm on this full finite-dimensional E, including a fixed C¹
norm on the closed shell, has the same bound. In addition,
Q(v,z)=F(z)=0, Q(z)=0, so

                  Q(v+z)=Q(v) for EVERY z in E.      (5)

The nonradiating trace t is not assumed. Relation(5) only uses the
given resonant compatibility and the complete zero-wall mode traces.

## 2. Resonant modes invisible to sigma cannot cancel its local masses

Let K be the kernel of the nodal trace quadratic form on E:

 K={z in E: Tr_R z=0 in L²(sigma_R)}.

Every element of E has zero traces on both physical walls, so K is
also the kernel of Tr_sigma restricted to E. On every compact regular
nodal sheet patch, an element of K vanishes pointwise: it is smooth,
the density |a_R| is positive, and its trace vanishes almost everywhere.
It vanishes on every physical wall as well.

Near a compact regular sheet patch, use signed distance n; near a
compact noncritical wall patch, use one-sided n. In either case,

 c|n|<=rho<=C|n|, |grad rho|<=C,
 |z(y,n)|<=C_E||z||_H¹ |n| for z in K.

Thus for any bounded nonnegative cutoff chi in such a fixed patch,

 int chi |z|² dm_eps
 <=C||z||_H¹² eps³ int n²/(n²+eps²)² dn
 <=C' eps²||z||_H¹², z in K.                        (6)

The n integral is bounded by a constant/eps, as follows directly by
n=eps u and the finite integral u²/(1+u²)². No asymptotic sum over
uncontrolled nodal strata is used in this local estimate.

Split z_eps=h_eps+k_eps by a fixed Hilbert decomposition E=K^perp+K.
Bound(4) applies to both parts. Consequently the local m_eps norm of
k_eps on EVERY such fixed regular patch tends to0, by(6). This is
true despite possible growth of its coefficients like eps^(-1/2).

## 3. The trace-visible coefficients stay bounded

There exist finitely many compact regular nodal patches and a sum of
nonnegative cutoffs chi, supported in their tubular neighborhoods, for
which the limiting trace form on E has kernel exactly K. Indeed each
mode outside K has nonzero trace on some such patch. Starting with E,
choose patches that reduce the kernel whenever it is larger than K;
finite dimension makes the process stop after finitely many reductions.
Rescale the finite cutoffs to make 0<=chi<=1 if desired. If K=E,
there is nothing to prove in this step and h_eps=0.

On K^perp the finite Gram matrices int chi z_i conjugate(z_j)dm_eps
converge, by(2), to a positive definite matrix. They are therefore
uniformly positive definite for small eps. By positivity in(2), (5)
and the bounded scaled minimizing energy,

 int chi |v+z_eps|²dm_eps <= eps P_eps(v+z_eps)=O(1).

The fixed-v norm is bounded by(2). Thus the local m_eps norm of z_eps
is bounded. Its k_eps part tends to0 there by(6), so h_eps has bounded
local m_eps norm and hence bounded coefficients in K^perp. Pass to a
subsequence realizing a desired liminf, and then to a subsequence with
h_eps->h in the finite-dimensional smooth topology, h in K^perp.

No boundedness of k_eps has been concluded. The argument isolates its
actual invisible trace rather than discarding a resonant subspace.

## 4. Full lower and upper bounds

For ANY finite collection of compact regular sheet/wall patches and
nonnegative smooth weights with total at most1, equations(2),(6) and
the convergence of h_eps imply

 lim int chi |v+h_eps+k_eps|²dm_eps
                    =(pi/4)int chi |Tr_sigma(v+h)|²d sigma.   (7)

The mixed k_eps terms tend to0 by Cauchy--Schwarz; fixed-v convergence
is precisely the H¹ trace limit already proved, not a continuity claim
for v. The convergent finite-dimensional h_eps creates no new issue.
All the other terms of eps P_eps are nonnegative. By(5), eps Q(v)
tends to0. Therefore the liminf of the minimized energy is at least
the right side of(7).

Exhaust sigma by such regular patches. Accepted a47 puts no extra
singular mass on the remaining nodal or wall-critical sets. Its measure
is finite, and |Tr_sigma(v+h)|² is integrable by MAIN09. Monotone
approximation of that integral gives the full lower bound

 liminf eps min_E E_eps(v+z)
 >=(pi/4)||Tr_sigma(v+h)||²
 >=(pi/4)min_E||Tr_sigma(v+z)||².                    (8)

For the reverse inequality choose ONE fixed minimizer z0 of the
finite-dimensional trace distance. It exists because the trace image
of E is finite dimensional and closed. The fixed-v limit(2) gives

 limsup eps min_E E_eps(v+z)
 <=lim eps E_eps(v+z0)=(pi/4)min_E||Tr_sigma(v+z)||².  (9)

Equations(8)--(9) prove(1), including the empty-R case. All physical
wall traces of z vanish, and the inner trace of v is zero, so the
whole sigma distance is exactly the right side in(1).

## 5. Explicit full finite-dimensional source quantity

For any full real basis e_1,...,e_m of E set

 G_ij=int e_j e_i d sigma_R,
 b_i=int Tr_R v e_i d sigma_R,
 c_R=int|Tr_R v|²d sigma_R.

The matrix G is real symmetric nonnegative. Its kernel is kept; b is
orthogonal to it because a kernel vector has zero nodal trace. With
G^dagger the inverse on its range and zero on its kernel, ordinary
finite-dimensional square completion gives

 min_E int|Tr_R(v+z)|²d sigma_R=c_R-b^*G^dagger b.     (10)

Thus(1) computes the exact optimized leading cost as
(pi/4)[int_Gamma+|r||t|²+c_R-b^*G^dagger b]. Empty matrices mean zero.
The trace of the ACTUAL outgoing v is used throughout; arbitrary
outgoing boundary data or a freely prescribed density is not substituted.
This is invariant under replacing the shell representative by any full
resonant mode. It does not replace the unique outgoing response globally:
a compact mode extension carries its own conormal surface sources.

The missing physical arrow is still an independent o(1/eps) estimate or
an evaluation of this SAME source trace distance. The proven bound is
compatible with a positive outer trace cost. Positive leading quantities
and their exact finite difference do not yield an opposite return sign.
General N/X/CB/SC remain separately OPEN.
