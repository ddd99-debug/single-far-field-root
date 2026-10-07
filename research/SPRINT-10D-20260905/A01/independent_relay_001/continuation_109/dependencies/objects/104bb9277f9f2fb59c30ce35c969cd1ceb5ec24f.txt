# Actual reflected multipliers: high-row test and source loading

AUTHOR_RESEARCH. This is the tail calculation requested by the lead, after
EARLY_CHECKPOINT.md. It does not claim global ellipticity or a new source interval.
The lead's two preparation notes are exposure, not proof premises.

## 1. Undivided real-wall operator at an ACTUAL full zero

Use the spaces and physical conventions of TAIL_AND_CORE.md. Phase-normalize
c_a=exp(-i chi)partial_nuA U, c_b=exp(-i chi)partial_nuB U.
The undivided real inner operator is
  T h=Im(c_b# E(c_a h)),             h real.                       (1.1)
The true source load is
  e=Im(c_b# exp(-i chi) M delta_g).                                (1.2)
The outer real velocity disappears from this equality because
Im(c_b# c_b h_B)=0. Equations (1.1)-(1.2) are NECESSARY; recovering h_B and
the omitted physical flux row needs the complete real equation. In the old
chart the operator is multiplied by alpha/(gamma b_R), and then projected.
This multiplication is neither part of E nor variable-Q radial normalization.

Let multiplication by f be M_f, let M_1,M_Q be the real geometric gauge
factors of the actual common meridian map, and put
  C_Q(f)=Q^(-N) M_f Q^N,
  K=Q^(-N) M_1^(1/2) E Q^(-1/2) M_Q^(-1/2).
N is the angular degree operator, not a finite cutoff. On an actual chart
where these maps act between the stated exact-width spaces,
 Q^(-N) T =
 Q^(1/2)/(2i) [
 C_Q(c_b# M_1^(-1/2)) K M_(M_Q^(1/2)c_a)
 -C_Q(c_b M_1^(-1/2)) K# M_(M_Q^(1/2)c_a#) ].                     (1.3)
Here K# means coefficient reflection of its FULL kernel/matrix.
Proof: insert E=M_1^(-1/2)Q^N K Q^(1/2)M_Q^(1/2) into (1.1),
write Im f=(f-f#)/(2i), and use reflection of real h and real geometric
factors. Reflection commutes with Q^N. Every factor's order is retained.

Thus norm-invertibility of K alone says nothing about the DIFFERENCE of
the two reflected products in (1.3). This is the actual term requiring a
source-specific lower estimate. Replacing K by a scalar or c_a,c_b by their
seed polynomials drops genuine terms. Treating C_Q(f) as unweighted M_f
also drops the output-to-input width transport.

At a full zero there is a useful exact physical evaluation of these factors:
  D_C f=partial_nuC f-T_C(f|boundaryC),
  c_a=exp(-i chi) D_A g, c_b=exp(-i chi) D_B g,                    (1.4)
where T_C is the COMPLETE outgoing exterior DtN. The equality at B is
legal because the SAME scattered w restricts to its exterior and w|B=-g|B.
It does not assume continuation inside A or discard shell eigenmodes.

In particular, with epsilon=1-t,
 c_a=epsilon c_a^q+t c_a^p, c_b=epsilon c_b^q+t c_b^p,
 c_C^f=exp(-i chi)D_C f.
At a fixed actual geometry the two products in (1.3) therefore contain
epsilon^2 (q,q), epsilon t (q,p) and (p,q), and t^2 (p,p) terms.
Changing geometry changes EACH D_C, K, M_1, M_Q and Q. Their phases are
responses to this exact source; none is a freely chosen two-phase field.

The actual source column, including every real parameter, is
 delta_g=(p-qhat)delta_t+epsilon[
 partial_z qhat delta_z+partial_u qhat delta_u+i qhat delta_chi
 +Q1,z delta_c1+Q2,z delta_c2].
Partial_z and partial_u differentiate the controlled source terms as well.
At full zero,
 M(p-qhat)=Mp/epsilon=-Mqhat/t
on their respective nonzero-denominator domains. One must not infer a
physical blowup solely from either fractional rewriting. The direction
actually tested in (1.2) remains M(p-qhat), and all finite-column and
centering feedback remains.

## 2. What the exact actual translation test does AND does not change

PROOF.md section 5 constructs this orbit from the old ACTUAL small-positive-t
zero-control set, without choosing a lambda branch:
Phi_s=Phi-s, Q_s=Q, U_s(x)=exp(-is)U(x+s e3).
The task's source center becomes s, while the unit-plane term is unchanged.

In transported coordinates E_s=E, K_s=K, and both normals acquire exp(-is).
It follows directly that
  T_s=T,    e_s=e                                                 (2.1)
for the UNDIVIDED plane-loading equation (1.1)-(1.2).
Thus high-row ellipticity of the undivided operator CANNOT be lost on this
orbit. A real zero of old b_R is a coordinate-chart failure. The quotient
actual plane source can have a nonremovable pole in that chart, but a
transported phase restores all old estimates exactly. Variable Q has no
role in this countertest. This explicitly REJECTS it as a physical
tail-unreachability mechanism.

The new quantitative L2 phase-rank estimate in PROOF.md likewise does not
supply either a complex b_R reciprocal or a lower bound for (1.3). It
bounds the global Gram matrix of Re b and Im b, not their transported
cross product with the INNER normal. The lead's local mu=conj(b0) repair
is consistent with (2.1); neither a real pointwise lower bound nor a
nonzero scalar flux establishes the two finite compatibility conditions.
At seed u=.08 the full interval source/output already gives nonzero
det C despite a perfectly regular scalar chart and full high-row inverse.
No stronger inference is made here.

## 3. Concrete plane-driven change of the normal multiplier on an actual germ

There is a second, source-specific calculation which does change the
multipliers. It is a LOCAL test, not a beyond-section state.

Take one fixed compatible seed (u_*,chi_*), supplied by the full old
compatibility determinant and kernel vector. Use C095's prescribed-first-field
construction: its compatible complete Laurent trial followed by the actual
iteration yields exact augmented double-zero states for small t, with
incident (1-t)q0+t p+O(t^2) real Q controls and with the complete first
normal velocities preserved. In the task's parameterization these controls
are epsilon c(t), with c(t)=O(t^2) for small t. We need only the derivative
at zero furnished by the O(t^2) remainder, not a differentiable moving
lambda root. This is one of the exact old germs, not a new state origin.

Write a,b,Q=a/b for the seed constants and R=b/Q=b^2/a.
Let h_n be the REAL Legendre coefficients of the complete inner velocity h,
and w_n=R^n/(2n-1)!!. The following refinement is only a seed calculation:
  h_n=C w_n Im(conj(zeta) exp(-i chi) i^n)+O(w_n/n),
  C=beta/[gamma v Q (alpha Q^3-beta)] !=0.                       (3.1)
In particular one residue class modulo four has |h_n|>=c w_n at all
sufficiently large n. This sharpens the old coarse 70 bound; it is NOT
offered as the new stage result or transferred to a changed state.

Here is its complete tail proof. The exact radial expansions give
 E_n=Q^(n+1)(1+O(1/n)), Im E_n/Re E_n superfactorially small,
 f_n=exp(-i chi)i^n b^n/(2n-1)!!(1+O(1/n)).
In this paragraph f includes the phase factor. The diagonal normalizer is
 D_n=v(alpha Q^3-beta) M_(n+3,n) Q^(n+1)(1+O(1/n)).
The leading right side of physical row n+3 is
 (beta/gamma) M_(n+3,n)
 Im(conj(zeta) exp(-i chi)i^n) b^n/(2n-1)!!.
The other forcing shifts begin at n+2 and are lower by n^(-2);
the direct alpha f_(n+3) term is lower by n^(-3).
Consequently its normalized row forcing divided by w_n has the limit
and O(1/n) error in (3.1).

To justify using this asymptotic on the ACTUAL infinite solution, work in
the late-tail norm sup |h_n|/w_n. The finite bandwidth is exactly
n-3,...,n+9. Forward real one-M shifts are bounded and
w_(n+k)/w_n=O(n^(-k)) for each k>0; their nearest one is k=2.
The remaining positive odd shifts, including k=1 from the two-M term,
have superfactorially small normalized imaginary-radial coefficients.
Backward coefficients are bounded by the complete seed 20 rho_n estimate,
and multiplication by w_(n-k)/w_n=O(n^k) still tends to zero.
Thus the full off-diagonal norm in this weighted tail tends to zero.
The normalized forcing is bounded in this norm. Fix the finite head of
the old bounded solution; its contribution is supported in only finitely
many first tail rows. A weighted-tail Neumann solution exists, is bounded
unweighted, and equals the actual bounded tail by the OLD full unweighted
tail uniqueness with that same head. Hence h_n=O(w_n). Substitution now
bounds the forward remainder by O(w_n/n^2), the backward remainder by
o(w_n/n^2), and proves (3.1). Both directions of the infinite coupling
were used. Only the seed constants and finite certificate are involved.

Now compute the actual INNER normal derivative along this germ, first in
radial-graph coordinates at the seed. Let a0=gamma(1+zeta P3), and Ta be the
complete spherical outgoing DtN at a. Phase-normalizing by exp(-i chi),
the Eulerian first field is
 W=U_(A,p)-U0-P_A[(partial_r U0)h].
Since U0=0 on the whole sphere, its radial second derivative there is
-2(partial_r U0)/a and its tangential gradient is zero. Therefore the
derivative of the actual normal multiplier is exactly
 ca_dot=exp(-i chi) D_a p-a0-(Ta+2/a)M_(a0)h.                      (3.2)
All the source, outgoing correction and moving-wall terms are present.
The incident coefficient in degree n is
 [D_a p]_n=-(2n+1)i^(n+1)/(a^2 H_n(a)),
by the radial Wronskian. It has factorial type a, while h has type R>a.

The coefficient of a0 h at degree n is dominated by
gamma zeta M_(n,n-3)h_(n-3). The other terms are lower by powers of n.
Since Ta has multiplier -(n+1)/a+O(1/n), (3.1)-(3.2) yield, along a
nonzero residue class of n-3,
 [ca_dot]_n =
 (gamma zeta/a) n M_(n,n-3) C w_(n-3)
 Im(conj(zeta)exp(-i chi)i^(n-3)) +O(w_(n-3)).                     (3.3)
Thus the ACTUAL source loading creates an infinite normal-multiplier
variation. It is not a mere scalar modulus factor. The control additions
are O(t^2) and do not alter this first derivative.

For the OUTER radial-graph normal, writing hB for the true first velocity
and Tb for the spherical exterior DtN, the same calculation gives
 cb_dot=exp(-i chi) D_b p-b0-(Tb+2/b)M_(b0)hB,
 b0=alpha+beta zeta P3.                                         (3.4)
Here the full trace relation E(a0h)=exp(-i chi)Mp+b0 hB was used; no
outer response was independently assigned. D_b p is the complete Robin
plane load, not a finite incident surrogate.

Coordinate obligation. Equations (3.2)-(3.4) are in physical radial graph
coordinates. In the common conformal pullback one MUST add
tau_A partial_theta a0 and tau_B partial_theta b0, using the actual
tangential velocities from the complete Laurent realization, as well
as the variations of M_Q,M_1,K and Q in (1.3).
We do NOT assert that (3.3) is by itself an uncancelled high-row symbol
variation after these additional terms. Those terms are part of the
missing estimate. The normal variation is a concrete actual term, not
evidence for an invented positive-t spherical state.

## 4. Researched boundary

Within the old complex neighborhood the complete C095 estimates do bound
ALL terms in (1.3), with summable width loss and real two-control recovery.
This already guarantees the local tail calculation; it is not new.

Beyond it, the missing estimate is an all-mode same-width lower bound
for the difference (1.3), or a true-source solver for (1.2), together with
the ACTUAL multiplier, conformal-transport and K variations forced by
(1.4) and (3.2)-(3.4). The L2 phase lower bound controls none of these
complex products. The exact translation test only diagnoses an old-chart
failure and has been rejected as an ellipticity-loss argument.

We have not established a genuine high-row ellipticity failure on an
actual new state, nor a protected new tail tube. No generic tail IFT is
used to fill this gap. The first open arrow remains the one in PROOF.md.
