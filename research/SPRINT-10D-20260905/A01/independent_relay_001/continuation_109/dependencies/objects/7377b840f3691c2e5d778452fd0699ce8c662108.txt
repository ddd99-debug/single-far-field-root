# Actual-source phase-rank estimate and the failed fixed-phase continuation

AUTHOR_RESEARCH. This document is an author derivation, not a verifier or nonauthor report.
It creates no new exact state, source interval, tail solver, or original-plane pair.
The final lane verdict is in RESULT.md.

## 1. Exact physical conventions and source density

Use y=k O^T x, O e3=d. Throughout the calculation k=1 and p(y)=exp(i y3);
the original geometry is O A/k, O B/k. Frequency and amplitude are not controls.

Let A be strictly contained in B, with smooth complete boundaries and connected
exteriors, and let w be the actual outgoing inner-obstacle scattered field for
g=(1-t)qhat+t p. Set U=g+w. It is zero on all of boundary A and, at an exact
state, on all of boundary B. The restriction of the same w to the exterior of
B is its physical scattered solution. The material outer normal on B is nu_B;
b=partial_nuB U, computed from this same field. Only w is outgoing.

The task's entire sources have the Herglotz form
qhat(x)=integral_S2 a_(z,c,lambda)(omega) exp(i x.dot(omega)) dOmega,
with
a_(z,c,lambda)(omega)
 =exp(i z(omega3-1)) exp(i chi)/(4pi) [
 -i H_0(a_seed)+zeta H_3(a_seed)P3(omega3)
 +sum_(j=1,2) c_j gamma zeta/(alpha v Delta_j i^j) P_j(omega3)],
Delta_j=j_j(b_seed)-E_j j_j(a_seed), zeta=u+iv, v=1/10.
Here a_seed,b_seed,alpha,gamma,E_j and Q_j are exactly those of C095.
The equality follows coefficient by coefficient from
integral_S2 P_l(omega3) exp(i x.dot(omega)) dOmega
=4pi i^l j_l(r)P_l(x3/r).
The nonzero Delta_1,Delta_2 follow from the explicit radial identities in
infinite_inverse.tex, an:controls (no resonance hypothesis on a new shell).

For real z, multiplication by exp(i z(omega3-1)) has modulus one. Thus
||a_(z,c,lambda)||_2^2
=1/(4pi) [ |H_0(a_seed)|^2 + |zeta H_3(a_seed)|^2/7
 +sum_(j=1,2) c_j^2 |gamma zeta/(alpha v Delta_j)|^2/(2j+1)].
In particular a bound A0 on this density is independent of ALL real source
centers z. This density formula is a source identity, not an added free control.
The plane term is the point mass t delta_e3 and is kept separately.

## 2. Complete single-layer identity, including resonant interiors

Claim. Let g be any entire Helmholtz field and U=g+w the actual sound-soft
total field outside a smooth bounded B with connected exterior. With
G(x,y)=exp(i|x-y|)/(4pi|x-y|) and b=partial_nuB U,
g(x)=integral_boundaryB G(x,y)b(y)dS_y for every x inside B.

Proof. For x inside B, exterior Green's identity applied to w and G(x,.)
gives
0=integral_boundaryB [w partial_nu G-G partial_nu w]dS.
The large-sphere term vanishes because BOTH w and G(x,.) are outgoing.
Use w=-g on boundary B to obtain
integral G partial_nu w=-integral g partial_nu G.
Interior Green's representation for the ENTIRE g gives
g(x)=integral_boundaryB [G partial_nu g-g partial_nu G]dS.
Adding the preceding identity proves the claim. This argument neither inverts
an interior Dirichlet problem nor assumes k^2 avoids its spectrum. It retains
the actual exterior normal and all boundary components. In this lane B is
ball-like and the origin lies in its interior. QED.

Assume B contains the closed ball of radius r_minus>0 and its boundary lies
at radii <=r_plus. For |x|<r_minus the exact all-mode addition theorem is
G(x,y)=i sum_(l>=0, -l<=m<=l) j_l(|x|)H_l(|y|)
 Y_lm(xhat) conjugate(Y_lm(yhat)).
It follows by separation of the radial equation, regularity at the interior
origin, outgoingness outside the source radius, and the radial Wronskian jump.
On a strictly smaller ball the series converges normally; no angular cutoff
is made. It is the same kernel expansion used in C095 an:cfie.

Expand g=sum G_lm j_l(r)Y_lm. Comparing the full regular coefficients gives
G_lm=i integral_boundaryB H_l(|y|) conjugate(Y_lm(yhat)) b(y)dS_y.       (2.1)
This comparison can also be made by differentiation at the origin; it does
not divide by j_l at any real zero.

Take the real normalized zonal harmonic
Y_l0=sqrt((2l+1)/(4pi))P_l relative to the FIXED plane direction e3.
For any real theta, put beta_theta=Im(exp(-i theta)b) and
alpha_theta=Re(exp(-i theta)b). As iH_l=-y_l+i j_l, (2.1) implies
Im(exp(-i theta)G_l0)
 =-integral y_l(|y|)Y_l0(yhat) beta_theta(y)dS_y
  +integral j_l(|y|)Y_l0(yhat) alpha_theta(y)dS_y.                    (2.2)
This is an exact identity for an actual normal density, not an abstract
adjoint selected to produce a favorable source pairing.

## 3. Explicit uniform physical phase-rank bound

Statement. Fix t0>0, A0>=0, M0<infinity, S0>0 and 0<r_minus<=r_plus.
Suppose an ACTUAL exact state as in section 1 has t in [t0,1],
||a_(z,c,lambda)||_2<=A0, area(boundary B)<=S0,
||b||_L2(boundaryB)<=M0, and the radial envelope of section 2.
Then there is the following explicit delta>0 such that
  inf_(theta real) ||Im(exp(-i theta)b)||_L2(boundaryB) >= delta.     (3.1)
Equivalently the smaller eigenvalue of the real 2x2 Gram matrix of Re b, Im b
is at least delta^2. No axial symmetry of B is required for this necessary
estimate. This does not establish a nonaxisymmetric real-wall inverse.

Define, for l>=0,
 c_l=sqrt((2l+1)/(4pi)),
 J_l= r_plus^l/(2l+1)!! * exp(r_plus^2/[2(2l+3)]),
 Y_l= (1/r_minus) sum_(m=0)^l
          (l+m)!/[m!(l-m)!(2r_minus)^m].
Choose any finite n sufficiently large that
 A0/c_n <= t0/(4 sqrt(2)),
 M0 sqrt(S0) max(J_n,J_(n+1)) <= pi t0/sqrt(2).                     (3.2)
Such n exists: c_n tends to infinity and J_n tends to zero.
Set
 delta=sqrt(2) pi t0/[sqrt(S0) max(Y_n,Y_(n+1))].                   (3.3)

Proof. The complete regular Bessel series bounds |j_l(r)| by J_l for
0<=r<=r_plus. Indeed each denominator in its m-th product is at least
2l+3, leaving the exponential majorant displayed above. The exact finite
Hankel polynomial bounds |y_l(r)|<=|H_l(r)|<=Y_l for r>=r_minus:
H_l(r)=(-i)^(l+1) exp(ir)/r sum_(m=0)^l
        (l+m)!/[m!(l-m)!] i^m/(2r)^m.
These are all-degree identities, not sampled radial estimates.

Let a_l0=integral a_(z,c,lambda) Y_l0 dOmega. Since ||Y_l0||_2=1,
|a_l0|<=A0. The true coefficient of g is
 G_l0=4pi i^l[t c_l+(1-t)a_l0].
For every theta, one of l=n,n+1 has
 |sin(l pi/2-theta)|>=1/sqrt(2).
For that l, using |P_l(mu)|<=1 on the real sphere and Cauchy-Schwarz in (2.2),
 4pi t c_l/sqrt(2)-4pi(1-t)A0
 <= c_l sqrt(S0)Y_l ||beta_theta||_2
       +c_l sqrt(S0)J_l M0.
Divide by c_l, use t>=t0, c_l>=c_n and (3.2). Each of the two subtracted
terms is at most pi t0/sqrt(2); hence
 c_l-free left remainder >= sqrt(2)pi t0.
This yields (3.1)-(3.3). Every plane phase is covered by the adjacent degrees.
All other coefficients remain present in the actual field; testing two exact
coefficient identities is an inequality, not a finite-mode physical model. QED.

Scope and first limitation. The estimate controls GLOBAL L2 common-phase
collapse of an actual boundary normal. It controls neither a pointwise
real-projection denominator, its complex zeros, the normalized high-row
operator, the finite compatibility map, nor a continuous lambda selection.
It supplies no new t interval. It stays meaningful at t=1 if its physical
bounds hold, and deteriorates as t0 tends to zero. It does not certify those
bounds along an unknown continuation.

## 4. An explicit source-dependent upper bound for M0

This paragraph gives a physical way to discharge the norm hypothesis, with
its forward inverse retained explicitly. It is not a new real-wall inverse.

Suppose area(boundary A)<=S_A, area(boundary B)<=S_B, gap>=d0>0,
and the COMPLETE physical combined-field trace operator
T_A=1/2 I+K_A-i S_A has ||T_A^(-1)||_(L2->L2)<=K_A0 in physical surface measure.
Let A0 bound the Herglotz density as above, and put
 G0=1+sqrt(4pi)A0,
 C_d=(2/d0+4/d0^2+3/d0^3)/(4pi).
The source and every directional first derivative have modulus <=G0 on
real space, uniformly in all real z and t in [0,1].
The actual density phi=-T_A^(-1)g|A has
||phi||_2<=K_A0 sqrt(S_A)G0.
For x on B, differentiating the genuine combined potential gives
 |partial_nuB w(x)|<=C_d sqrt(S_A)||phi||_2.
To check the kernel bound, for f(r)=exp(ir)/r,
|f'|<=1/r+1/r^2 and |f''|<=1/r+2/r^2+2/r^3.
The bilinear Hessian norm is bounded by |f''|+|f'|/r. Add the
single-layer gradient and divide by 4pi to obtain C_d.
Consequently
 ||b||_L2(B)<=sqrt(S_B)G0[1+C_d S_A K_A0].                         (4.1)
The normals are unit real physical normals, so no angular parametrization
factor is omitted. This bound uses the inner obstacle's actual outgoing
solver and the entire common fluid gap. K_A0 must be supplied for the
chosen physical geometry family; the old C095 forward construction supplies
it locally. Nothing here asserts its global uniformity from source norms.

## 5. Actual positive-t countertest to fixed reflected-phase normalization

This is a failure of the proposed chart protection, NOT a physical
unreachability theorem. It also explains why (3.1) is insufficient.

Take any sufficiently small positive t for which C095's complete local
zero-control set is nonempty, and take one of its actual states
(A,B,U,lambda) with g=(1-t)q0(lambda)+t p. There is no assumption of a
simple or continuous lambda root. The local theorem gives analytic
ball-like nested walls and a true outgoing remainder. They need not be spheres.

For real s define
 A_s=A-s e3, B_s=B-s e3,
 U_s(x)=exp(-is)U(x+s e3), w_s(x)=exp(-is)w(x+s e3).
Then
 g_s=(1-t)q_s(lambda)+t p
because exp(-is)p(x+s e3)=p(x). Thus this is an exact family in the
TASK'S source family, with real source-center s, zero controls, fixed t,
unchanged original plane amplitude, same k, and all walls zero.
It is a gauge/translation orbit, not a new source interval or return bridge.
With transported material coordinates, normals and area are unchanged.
The barycenter changes by -s e3. Thus this orbit is OUTSIDE a fixed
zero-barycenter gauge unless s=0 (or the gauge is changed with it). It is
not a counterexample inside the centered continuation problem. The genuinely
changed centered-germ test is recorded separately in CENTERED_TAIL_TEST.md.

For the common meridian map Phi_s=Phi-s, the modulus Q, divided-difference
factor M, derivative factor J, and removed gauge potential are unchanged.
The pulled-back actual outgoing transfer E and its normalized K are IDENTICAL.
This is exact covariance, not extrapolation of a perturbative constant.
If an absolute annular-map displacement norm is imposed, the orbit may leave
the old small norm ball; it never loses gap, embedding, widths or topology.
All changes are recorded as actual translation/source-center cost.

Write c_b=exp(-i chi)b and F_p=exp(-i chi)M_(A,B)p in the material pullback.
Then
 c_(b,s)=exp(-is)c_b, F_(p,s)=exp(-is)F_p,
 D=Im(c_b# F_p)=Im(c_(b,s)# F_(p,s))                              (5.1)
on the real wall. The complete true t-forcing at a full zero is
M(p-q_s)=Mp/(1-t). No source column or inner normal term was suppressed.

There exists a choice of the above actual small-t state and a real wall point
x0 where D(x0)!=0. Here is the nonvanishing justification, without a fabricated
off-chart state. At the seed the plane mismatch has complete coefficients
 f_l=i^l b_seed^l/(2l-1)!! [1+O(1/l)].
The factor c_b is B=alpha+beta zeta P3. Multiplication by P3 at output degree l
has leading contribution d_l f_(l-3), with d_l->5/16; the other shifts and
alpha f_l are lower by powers of l. Therefore the l-th coefficient of
Im(B# exp(-i chi)f) is
 d_l b_seed^(l-3)/(2l-7)!! *
 Im[beta conjugate(zeta) exp(-i chi) i^(l-3)] +o(b_seed^(l-3)/(2l-7)!!).
At least one of four residue classes has a nonzero leading factor, since
beta zeta!=0. The radial asymptotics follow from the complete Bessel series,
with E_l j_l(a_seed)/j_l(b_seed)=O((a_seed/b_seed)^(2l+1)).
Thus D_seed is not identically zero for every lambda. Its continuous L2 norm
on the compact parameter cylinder has a positive minimum. The old local
section converges uniformly to its seed in smaller real norms, and the
physical response to p is continuous by the same forward exterior inverse.
Hence all sufficiently small chosen zero-control states retain D not
identically zero. This uses only the old nonvanishing calculation, not the
C101 finite-inner exclusion as a premise. Pick x0 with D(x0)!=0; then
c_b(x0)!=0 automatically.

For the old fixed zeta real projection
 R_zeta f=Re f-(u/v)Im f,
 b_(R,s)(x0)=R_zeta(exp(-is)c_b(x0)).
Writing c_b(x0)=x+iy,
 b_(R,s)(x0)=(x-u y/v)cos s+(y+u x/v)sin s.
Its coefficient vector has squared norm
 (1+(u/v)^2)|c_b(x0)|^2>0.
It therefore has a root s0 with |s0|<=pi/2 and a nonzero derivative there,
although the actual complex normal at x0 stays nonzero.
At this exact positive-t state the old J_b projection is not defined:
 J_(b,s) F_(p,s)=D/[v b_(R,s)].
The numerator in (5.1) is NONZERO at x0, so this is no removable cancellation
of the actual plane forcing. Pointwise it has a simple pole in s at s0.
The full analytic chart may fail earlier through a complex zero of b_R;
we do not assert existence of a valid fixed-ellipse J_b chart all the way to s0.
Either way, a uniform protected old chart on this actual orbit fails.
Changing D_n(Q) cannot fix this: Q and K were unchanged.

Meanwhile the L2 phase Gram eigenvalues of b_s are identical to those of b,
so (3.1) does not prevent this event. A transported phase normalization
exp(i(s+chi))U_s restores exactly the original normals, forcing and inverse
on this orbit. Therefore this example is an explicitly repairable coordinate
failure, NOT evidence that the physical t continuation is impossible.
It should not be counted as an independent terminal mechanism.

## 6. First unproved arrow and reproducibility

First open arrow:
obtain a uniform source-specific solution/cost estimate for the complete,
properly rephased and shifted infinite tail-plus-core system on genuinely
changed ACTUAL geometry, strong enough to extend the old exact-state set.

The L2 phase estimate and the exact countertest do not discharge that arrow.
No new t interval, protected complex phase tube, or nonlinear tail Psi beyond
the old section has been proved. No external theorem is imported for the
new estimate: the source expansion, Green representation, Bessel majorants
and every bound are given here. Reproduce them algebraically in sections 1-5;
no floating scattering, scans, optimization, numerical root, or certificate
rerun is needed. Source byte hashes and reads are in the lane's records.
