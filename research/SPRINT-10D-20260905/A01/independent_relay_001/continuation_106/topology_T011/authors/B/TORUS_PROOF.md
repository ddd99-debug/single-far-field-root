# B full actual-response test for a native connected torus pair

AUTHOR_RESEARCH, not independently reviewed or service-verified. Terminal contribution remains NO_NEW_TERMINAL_BRIDGE. The confocal derivation is preserved separately as prior calibration identified by the lead, not as a new result.

## 1. Actual finite geometry, topology, fluid, and source

Keep the original k>0,d and p_d(x)=exp(ik d·x), coefficient one. Normalize only x=Oy/k, Oe3=d. Write the normalized point as (rho cos phi,rho sin phi,z), and p=exp(iz).

For R>2 and h in {1,2}, the WHOLE material is

    D_R,h={(rho-R)²+z²<h²}.

Its global wall parametrization is

    X_R,h(theta,phi)=((R+h cos theta)cos phi,
                      (R+h cos theta)sin phi,h sin theta),
    theta,phi modulo 2pi.

The map from S1 times the open disk {u²+v²<h²} to ((R+u)cos phi,(R+u)sin phi,v) is a diffeomorphism, since R>h. Thus the material is connected and its entire boundary is a connected analytic torus. Its fundamental group is Z, so this construction is CB and is not SC. In the meridian half-plane rho>=0, the removed disk centered at (R,0) has positive distance from the axis. Every point outside that disk can be joined to the axis and then to infinity by a path avoiding the disk; rotating these paths proves the whole three-dimensional exterior is connected. The central hole remains physical fluid.

closure(D_R,1) is a compact subset of D_R,2. Their boundaries have no common point. E=G_R,2 is the connected common unbounded exterior. The toroidal shell between tube radii1 and2 is actual fluid for D_R,1 and solid for D_R,2. Only the smaller material's field is evaluated there and on the larger wall. There are no connectors, detached components, artificial ports, omitted caps, or hidden fluid cavities. Both inner-hole and outer-facing wall portions are imposed.

The unit normal and the exact source area on the h wall are

    n=(cos theta cos phi,cos theta sin phi,sin theta),
    dS=h(R+h cos theta)d theta d phi=(R+u)ds d phi.

The actual incident trace is exp(iv), exactly, at all R. No R-dependent phase or amplitude adjustment is made.

Uniqueness of exterior sound-soft scattering follows from imaginary Green flux, the entire outgoing spherical-harmonic expansion, and continuation on the connected exterior. Since both this geometry and the original p are invariant under axial rotations, the unique actual solution is invariant. Consequently all nonaxisymmetric azimuthal m coefficients vanish exactly; this does not average away a residual. All meridian Fourier modes remain and, at finite R, are coupled.

## 2. Exact complete operator and precisely imported C095 estimate

Fix the combined-field representation parameter eta_cf=1. It is not a physical impedance or real shape control. With Phi3(x,y)=exp(i|x-y|)/(4pi|x-y|), define the ordinary physical single and source-normal double layers using the COMPLETE area dS. Their exterior trace equation is

    A_R sigma_R = -exp(iv),
    A_R=1/2 I+K_R-i S_R.                             (2.1)

Here the invariant density space is Y=C(Gamma1), Gamma1={(u,v):u²+v²=1}, with all continuous meridian densities. No Fourier truncation occurs. The resulting combined potential solves the actual three-dimensional whole-wall Dirichlet problem; uniqueness identifies it with the physical scattered field.

The exact used internal source is

    inputs/c106/C095_v003/manuscript/appendices/torus_operator.tex
    SHA256 86aefcd4b15e4bae957fe0d438740f36c02562945307febfdb8135f6a7ec5565.

Its complete bytes are reproduced as evidence/C095_TORUS_OPERATOR_EXACT.tex. The full source module was read, not merely its historical conclusion. The following exact imported statements, with their proof mechanisms, are the only carrying C095 assertions.

**Ring kernel and uniform first derivatives** (ph:ring-kernel, ph:kernel-estimate). For fixed k>0 and fixed D<infinity, put

    J_B(delta)=integral_0^(2B) exp(ik sqrt(delta²+t²))
           /[sqrt(delta²+t²) sqrt(1-t²/(4B²))] dt,
    J_infinity(delta)=(pi i/2)H_0^(1)(k delta).

For all sufficiently large B, uniformly for 0<=delta<=D, J_B-J_infinity and its first delta derivative, and partial_B J_B, have magnitude <=C B^-1/2. At delta=0 the first difference is between logarithmic finite parts and the stated first-derivative limits are retained. No unlimited diagonal regularity is asserted.

The source proof changes the azimuthal integral to t=2B sin(phi/2), retaining both the near arc and the opposite stationary point. It splits at sqrt(B). On the local segment the weight difference is O(t²/B²). On the intermediate oscillatory segment, integration by parts uses a nonzero phase derivative. Near the opposite stationary point, a B^-1/2 interval is bounded absolutely; its complement is integrated by parts. The partial_B derivative is taken on a fixed theta interval and its diagonal concentration term 1/B is retained. The full estimates and all finite-part details are in the reproduced source; their assumptions hold with k=1 and D=3 below.

**Source-area identity and same-wall estimate** (ph:source-area). Write rho=R+u, rho'=R+u', B=sqrt(rho rho'), delta=|(u,v)-(u',v')|. The azimuthally integrated kernels relative to ds' satisfy

    K_R^S=(rho'/(2pi B))J_B(delta),
    K_R^D=partial_n' K_R^S-(n'_u/rho')K_R^S.          (2.2)

For fixed positive source/target meridian radius h on the same circle,

    ||S_R-S_disk||_(C->C)+||K_R-K_disk||_(C->C)
            <=C_A R^-1/2.                           (2.3)

The disk kernels are Phi2=(i/4)H_0^(1)(delta) and its source-normal derivative. Differentiating rho' in the integrated single layer produces an extra term; the subtraction in (2.2) removes precisely that area derivative. For the same circle, the contact identity partial_n' delta=delta/(2h) handles the diagonal. The error has majorant C[R^-1/2+R^-1(1+|log delta|)], integrable on the fixed circle. The exterior jump remains 1/2 I.

**Positive disk inverse** (ph:disk-inverse). For every fixed k,h,eta_cf>0, A_disk=1/2 I+K_disk-i eta_cf S_disk is a bounded automorphism of C(Gamma_h), including at every interior Dirichlet resonance. The integral operators are compact by removing their uniformly integrable diagonal strips. For a null density, the exact nth Fourier multiplier is

    tau_n=(i pi h/2)H_n^(1)(kh)
                  [kJ_n'(kh)-i eta_cf J_n(kh)], n in Z.

The Wronskian excludes a positive-real zero of H_n, and real J_n,J_n' cannot vanish together. Thus every Fourier coefficient of a null density is zero, and index-zero Fredholm theory yields the bounded inverse. This proves the complete inverse without a finite cutoff or a nonresonance assumption.

These imported statements are applied only to one torus of fixed positive tube radius1. No central inverse, certificate, degree calculation, small-h beam coefficient, scalar resonator, or freely chosen density is used. No uniform estimate for arbitrary nonaxisymmetric loads is imported; exact physical symmetry already identifies the required source sector.

## 3. Actual density under the original unit-plane load

Let A0 be the complete unit-disk operator at k=eta_cf=1, and M=||A0^-1||<infinity. Let C_A,R0 be finite constants in

    ||A_R-A0|| <= C_A R^-1/2, R>=R0.

Increase R0 to exceed4 and ensure M C_A R^-1/2<=1/2. The complete Neumann series, on Y itself, yields

    ||A_R^-1||<=2M,
    ||A_R^-1-A0^-1||<=2M² C_A R^-1/2.               (3.1)

Define ACTUAL densities

    sigma_R=-A_R^-1 exp(iv),
    sigma0=-A0^-1 exp(iv).

Since ||exp(iv)||_C=1 on the real source circle,

    ||sigma_R||<=2M,
    ||sigma_R-sigma0||<=2M² C_A R^-1/2.              (3.2)

These include all meridian degrees and all repeated self-interaction around the ring. Curvature at finite R mixes meridian degrees; (3.2) controls that entire interaction rather than treating A_R as diagonal.

## 4. New separated-target estimate at the actual larger wall

The target meridian is Gamma2={(u,v):u²+v²=4}. Its three-dimensional points are X_R,2. The source remains Gamma1. Therefore

    1<=delta<=3, rho in [R-2,R+2], rho' in [R-1,R+1],
    B=sqrt(rho rho') comparable to R.

Let B_R:Y->C(Gamma2) evaluate the complete physical combined potential at these targets, using (2.2) and the same physical source normal. Let B0 be the corresponding complete disk combined potential from Gamma1 to Gamma2. Then

    ||B_R-B0||<=C_B R^-1/2, R>=R0,                  (4.1)

for a finite constant C_B. This is NOT the same-circle contact formula applied off the circle; here is the correct derivation.

Write E_B=J_B-J_infinity. Since rho'/B=1+O(R^-1),

    K_R^S=(rho'/B)Phi2(delta)+(rho'/(2pi B))E_B(delta).

On the separated compact delta in[1,3], Phi2 and its first derivative are bounded. The imported first-derivative estimate gives a uniform O(R^-1/2) single-layer kernel error. In the physical double layer use

    partial_n' delta=((u'-u,v'-v)·n')/delta, |partial_n' delta|<=1,
    partial_n' B=B n'_u/(2rho')=O(1),
    partial_n'(rho'/B)=(rho'/B)n'_u/(2rho')=O(R^-1).

Thus every differentiated error term is O(R^-1/2): partial_delta E_B and partial_B E_B use the complete first-derivative estimate; the prefactor derivatives are smaller. The subtraction -(n'_u/rho')K_R^S is O(R^-1) here and is retained. The leading term is exactly partial_n'Phi2, with the source normal of the radius1 disk. Integration over the entire fixed source circle of length2pi proves (4.1). There is no target jump because the two meridian circles are positively separated.

The true total trace on the WHOLE outer torus, pulled back in theta, is

    V_R(theta)=exp(i 2 sin theta)+(B_R sigma_R)(theta).

The disk total trace there is

    V0(theta)=exp(i 2 sin theta)+(B0 sigma0)(theta).

Combining (3.2),(4.1) gives the COMPLETE uniform estimate

    ||V_R-V0||_C(S1)<=K R^-1/2,
    K=2M C_B+2||B0|| M² C_A <infinity.              (4.2)

All geometry has been fixed before any Fourier functional is taken. The source area and normal enter (2.2), and no angular tail is discarded in (4.2). This is source-specific to the actual coefficient-one plane, not merely a formal Cauchy relation.

## 5. Exact full disk field and a strict physical coefficient

In meridian polar coordinates (u,v)=(r cos theta,r sin theta), the exact incident expansion is

    exp(i r sin theta)=sum_(n in Z) J_n(r)exp(i n theta).

The outgoing sound-soft disk response imposes its complete zero wall at r=1 and gives

    U_disk(r,theta)=sum_(n in Z)
        [J_n(r)-J_n(1)H_n^(1)(r)/H_n^(1)(1)]exp(i n theta), r>=1.  (5.1)

This is the full Fourier solution; no angular truncation is used. It also follows by taking Fourier coefficients of the actual disk solution and solving each radial ODE. Smoothness of the actual field at r=2 makes its Fourier expansion convergent there in all finite smooth norms. The Hankel denominators are nonzero by J_nY_n'-J_n'Y_n=2/(pi r), including all interior resonances.

Consider degree n=3, which is actually excited by the original plane. Set

    phi(r)=Y_3(1)J_3(r)-J_3(1)Y_3(r), zeta(r)=-phi(r).

Then zeta(1)=0 and zeta'(1)=2/pi, and on [1,2]

    (r zeta')'=(9/r-r)zeta.                          (5.2)

The coefficient 9/r-r is positive on [1,2]. Just to the right of1, zeta is positive. While it is positive, (5.2) implies r zeta'>=2/pi, so it cannot have a first later zero. Hence throughout this interval

    zeta'(r)>=2/(pi r),
    zeta(2)>=2 log2/pi.                              (5.3)

The actual disk Fourier coefficient is exactly

    a3=J_3(2)-J_3(1)H_3^(1)(2)/H_3^(1)(1)
       =i phi(2)/H_3^(1)(1).

Consequently

    |a3|>=delta0:=2 log2/(pi |H_3^(1)(1)|)>0.        (5.4)

No floating Bessel evaluation is needed. The denominator is a finite nonzero exact special-function value, so delta0 is a rigorously positive fixed constant. This lower bound is for an actual full-field boundary coefficient. It is neither a freely forced mode nor a small-residual criterion.

At finite R the actual torus meridian Fourier coefficients are not diagonal scattering modes. We use only the bounded test functional

    L3(F)=(1/(2pi))integral_0^(2pi) F(theta)exp(-3i theta)d theta,
    |L3(F)|<=||F||_C.

This parameter-space functional is a test of the complete trace, not an assertion that the physical area is d theta. The correct area was already retained in the exact operator. By (4.2)-(5.4),

    |L3(V_R)|>=delta0-K R^-1/2.                     (5.5)

## 6. A genuinely finite no-root range and the same-plane conclusion

Choose finite constants R0,C_A,C_B supplied above. For example choose any finite integer R_* greater than

    max(4,R0,(2M C_A)²,(2K/delta0)²).

For every fixed finite R>=R_*, both exact finite materials are legal and

    |L3(V_R)|>=delta0/2>0.                           (6.1)

No infinite-radius obstacle is used as an endpoint. Tube radii are exactly1 and2, never tend to zero, and no thin connector or screen convergence is invoked. The threshold is existential in proved full-operator constants; it is not a claimed numerical certificate or near-root computation.

Suppose the full complex far fields of the two actual original-plane problems were equal. Their scattered-field difference is outgoing with zero full far field, hence zero on E=G_R,2 by the complete spherical expansion and continuation. Their incident is exactly the same p, so total fields agree there as well. Taking the true exterior trace at the ENTIRE outer torus gives U_R,1=0 there, because U_R,2 has its sound-soft zero trace. The smaller field is regular up to that outer torus from both local sides, since it is inside G_R,1. Thus V_R=0, contradicting (6.1). No value of U_R,2 was assigned inside its material.

Restoring x=Oy/k changes neither this contradiction nor topology. The incident remains exp(ik d·x), amplitude one. The normalized radii become1/k,2/k and R/k, all positive and finite. Equality of original full far fields is equivalent to equality after this fixed real scaling/rotation.

## 7. Countertests, dependencies, and first unsupported extension

The construction is entirely different from the lead/A Gaussian conical-screen family. It uses native connected genus-one materials and an actual large-major-radius operator estimate. It gives only a scoped diagnostic exclusion, not a positive P1 control bridge, an SC result, or general CB uniqueness.

The C095 module is reused at its precise proved whole-operator scope. Its actual count is one torus; there is no central obstacle left disconnected. The positive disk radius does not need the small-h beam coefficient result. Its central illumination quadrature, two real controls, inverse, degree and arithmetic certificate are not carrying dependencies. The whole module was read; only the four stated blocks are used. The separated-target proof in Section4 is supplied here because the source's same-circle contact identity cannot simply be reused on Gamma2.

The proof does not give an R-independent positive FAR-FIELD NORM separation. It gives nonzero exact far-field difference by contradiction from a nonzero whole-wall test. Inferring a quantitative far-field lower bound from (6.1) would require a quantitative continuation estimate and is unsupported. The growing-ring target moves with R, so (4.2) also does not give a bound on a fixed central observation compact.

The first unsupported extension is to arbitrary tube radii/gaps and moderate R uniformly, or to noncircular/full connected-device control families: the present positive mismatch margin and inverse/evaluation constants would have to be established for the actual complete changed geometry. One cannot hold the disk coefficient fixed after changing the cross-section, incident or wall map. In particular, (6.1) proves neither that every connected device fails nor that any surviving device has an attainable return control.

A useful countertest is to replace the actual plane by a prescribed regular single disk mode J0(r), and choose two distinct zeros of J0. That auxiliary field has two zero circles with zero outgoing part. It shows why a generic shell eigenvalue obstruction is insufficient. Here the actual plane fixes a nonzero degree3 incoming channel and yields (5.4); neither the source nor the complete boundary data can be replaced by that auxiliary example.

The exact whole-device cancellation S_D[w]=-w remains valid whenever w is outgoing and source-free on the whole true exterior of D. It is proved in CALIBRATION_CONFOCAL_PROOF_001.md Section7 by exterior uniqueness and is not special to spheroids. It explains why the present test starts from U_D[p] itself instead of counting a canceled central w as an independent control. It does not exclude legitimate partial-boundary feedback mechanisms.

## 8. Reproducibility and main scoped statement

Read the exact source blocks named in Section2, reconstruct (2.2) with physical source area, prove (4.1) on delta in[1,3], and apply (3.2) to the actual trace exp(iv). Independently verify the Wronskian sign in (5.2) and the positive radial differential inequality. No numerical scattering, scan, optimization, continuation, interval sweep, installation, external theorem, verification service, or Lean build is needed for these deductions. No public theorem from the literature search is a premise; generic search results were off-topic and are logged.

### statement

For every fixed original k>0,d and coefficient-one p_d=exp(ik d·x), there is a finite R_*>2 such that for all fixed finite R>=R_*, the whole sound-soft solid tori obtained from {(rho-R)²+z²<1} and {(rho-R)²+z²<4} by x=Oy/k, Oe3=d, have distinct full complex far-field patterns. Both whole materials, both entire boundaries, and both own exteriors are connected; they are CB and not SC. They are strictly nested with disjoint boundaries. Their actual source-dependent response satisfies the complete uniform meridian comparison (4.2), and its test coefficient satisfies (6.1). The result retains every physical wall, actual source, area, normal, angular degree and resonance.

### proof

Sections1-6 provide the topology, exact unit-plane operator, complete inverse and target error estimates, strict disk coefficient and finite-R contradiction. Section7 records all unsupported extensions. This statement remains AUTHOR_RESEARCH pending independent reconstruction; no terminal result is claimed.
