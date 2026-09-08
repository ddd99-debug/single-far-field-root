# Scope and dependencies

RH_MODE = RETHLAS_ONLY. History visibility: the immutable original problem, main and continuation_007 packets, the allowed continuation_006 proof of circulation, and native memory. This is a newly derived auxiliary-incidence countertest. It is not a counterexample to the fixed coefficient-one plane-wave problem. No verification service was called by this helper.

The proof uses explicit elementary functions, differentiation, the divergence theorem, and the real-analytic implicit-function theorem. It imports no research theorem. P. A. Martin, *Quadratic quantities in acoustics: Scattering cross-section and radiation force*, Wave Motion 86 (2019), 63–78, DOI 10.1016/j.wavemoti.2018.12.009, §§2.2 and 3.2, suggested checking the entire stress flux rather than only its scattered part. The tensor and all identities used below are derived here. Martin's physical radiation-stress tensor has an overall negative positive-constant multiple relative to the mathematical tensor used here; we consistently report the latter's flux.

# lemma lem:explicit-wave

## statement

For r>0 define

    j0(r)=sin(r)/r,
    j1(r)=sin(r)/r²−cos(r)/r,
    j2(r)=(3/r³−1/r)sin(r)−3cos(r)/r²,
    y0(r)=−cos(r)/r,
    y1(r)=−cos(r)/r²−sin(r)/r,
    h1(r)=j1(r)+i y1(r).

For X=(X1,X2,X3)≠0 put r=|X|, t=X3/r,
P1(X/r)=(X1+iX2)/r and P2(X/r)=P1(X/r)t. For real ε set

    Wε(X)=y1(r)P1(X/r)+ε j2(r)P2(X/r).

Then (Δ+1)Wε=0 away from the origin and

    Wε=Hε+s,
    Hε=i j1(r)P1+ε j2(r)P2,
    s=−i h1(r)P1.

Hε is an entire Helmholtz solution with the explicit smooth Herglotz representation

    Hε(X)=(1/(4π))∫S² [P1(ω)−εP2(ω)] exp(iX·ω) dω.

s is outgoing and has far field iP1 in the normalization s=e^{ir}F/r+O(r^{-2}).

## proof

Direct differentiation gives

    j0'=−j1,  j1'=j0−2j1/r,
    j2=3j1/r−j0,  j2'=j1−3j2/r,
    y1'=y0−2y1/r,
    f_l''+(2/r)f_l'+[1−l(l+1)/r²]f_l=0

for the functions of degree l appearing here. To check the last implication without spherical-harmonic conventions, X1+iX2 and (X1+iX2)X3 are homogeneous harmonic polynomials of degrees 1 and 2. For a homogeneous harmonic polynomial P of degree l, product differentiation gives

    Δ[P(X)f(r)/r^l]
       =P(X)/r^l [f''+(2/r)f'−l(l+1)f/r²].

This proves the claimed Helmholtz equations on r>0. The regular j-functions extend analytically through r=0, either from their sine/cosine series or the displayed integral representation.

The identity y1=i j1−i h1 proves the decomposition. Also

    h1(r)=−exp(ir)(1+i/r)/r,

so s=i exp(ir)(1+i/r)P1/r, which is explicitly outgoing with far field iP1.

For completeness, elementary integration in polar coordinates gives
∫S² exp(iX·ω)dω=4πj0(r). Differentiation under this finite integral, using
∂1+i∂2 and then (∂1+i∂2)∂3, gives

    ∫S² P1(ω)exp(iX·ω)dω=4π i j1(r)P1(X/r),
    ∫S² P2(ω)exp(iX·ω)dω=−4π j2(r)P2(X/r).

In the second identity one uses j0''−j0'/r=j2. Their stated linear combination gives Hε. QED.

# lemma lem:analytic-zero-surfaces

## statement

Let α1 and α2 be the consecutive roots of cos r+r sin r=0 in (π/2,π) and (3π/2,2π), respectively. There exists ε0>0 such that for every |ε|<ε0 there are real-analytic functions R1,ε(t), R2,ε(t), defined on a neighborhood of [-1,1], with

    y1(Rn,ε(t))+ε t j2(Rn,ε(t))=0,
    R1,ε(t)<R2,ε(t),
    Rn,0(t)=αn.

The radial-graph domains

    Dn,ε={0}∪{X≠0: |X|<Rn,ε(X3/|X|)}

are distinct bounded open sets with real-analytic smooth boundaries, are star-shaped about 0, and have connected exteriors. Wε is zero on each entire boundary. If ε≠0 is sufficiently small, Rn,ε is nonconstant.

Inside the shell between these boundaries, Wε is nonzero exactly off the X3-axis. That nonzero set Ωε is one bounded connected component of {Wε≠0} in the exterior of D1,ε.

## proof

On each interval ((n−1/2)π,nπ), n=1,2, the function cos r+r sin r changes sign. Its derivative is r cos r, which has one strict sign inside that interval, so there is exactly one root there. On the gap between these intervals cos r and sin r have the same sign and there is no root. The roots are therefore consecutive positive roots of y1. They are simple: at a root,

    cos α=−α sin α,
    y1'(α)=y0(α)=sin α≠0,
    j2(α)=(3/α³+2/α)sin α≠0.

Apply the analytic implicit-function theorem to y1(R)+ε t j2(R)=0 near each (αn,0,t), uniformly for t in a compact neighborhood of [-1,1]. Equivalently, first solve analytically for R as a function of the single parameter εt. Shrinking ε0 gives two disjoint root neighborhoods, a positive lower bound for each radius, and the strict ordering R1,ε<R2,ε.

The radial derivative of y1(r)+εt j2(r) stays nonzero in each root neighborhood. On the compact interval remaining between those neighborhoods, y1 is bounded away from zero; shrink ε0 again so that the perturbation cannot create another zero. It follows that y1(r)+εt j2(r) has no zero between the two chosen roots for any t∈[-1,1]. This also supplies the no-extra-zero assertion used below.

The boundary can be written, on r>0, as the analytic level set
y1(r)+ε(X3/r)j2(r)=0 with nonzero radial derivative. It is thus a smooth embedded analytic sphere, including its two poles; spherical coordinate singularities do not alter this Cartesian level-set argument. The radial graph is positive and compact. The domain contains a ball about 0 and is open, bounded, and star-shaped. Every exterior point connects along its outward radial ray to a common large sphere, proving connected exterior. The ordering gives closure(D1,ε)⊂D2,ε.

The factorization Wε=P1[y1+εt j2] gives zero on the whole boundary, including the poles. Since Rn,ε(0)=αn, implicit differentiation at t=0 yields

    ∂t Rn,ε(0)=−εj2(αn)/y1'(αn)≠0

when ε≠0. Thus its radial graph is nonconstant.

Between the surfaces, the bracket never vanishes, so the only zeros there are the axis, where P1=0. The shell minus the axis is homeomorphic to
(0,1)×(S²\{north pole,south pole}), using radial interpolation between the two graphs. It is connected. Its entire boundary in the exterior of D1,ε lies either on a zero surface or on the axis. A path in the nonzero set cannot leave it, proving that it is a bounded nonzero component. QED.

# lemma lem:phase-and-current

## statement

Ωε has a phase period 2π. Its current j=Im(conjugate(Wε)∇Wε) is azimuthal. For every unit vector d not parallel to the X3-axis, j·d takes both signs on Ωε.

## proof

Write Wε=exp(iφ) sinθ [y1(r)+ε j2(r)cosθ] on the shell off its axis. The real bracket has a fixed nonzero sign by continuity and connectedness. Thus locally

    Im(dWε/Wε)=dφ,
    j=|Wε|²∇φ.

On the equatorial circle r=(α1+α2)/2, θ=π/2, the field is y1(r)exp(iφ) with y1(r)≠0. Its phase period is exactly 2π. On this same circle ∇φ=(-sinφ,cosφ,0)/r. Its scalar product with any d having a nonzero transverse component takes both signs. QED.

# lemma lem:nonzero-stress-resultant

## statement

For a complex solution of (Δ+1)W=0 put

    Tij(W)=Re(∂iW conjugate(∂jW))
             −δij(|∇W|²−|W|²)/2.

For Wε above and every r>0,

    ∫S_r T(Wε)ν dS=(8πε/15)e3.

Consequently, writing νn for the outward obstacle normal,

    (1/2)∫∂Dn,ε |∂νnWε|²νn dS=(8πε/15)e3,
       n=1,2.

In particular both individual forces are equal and nonzero for ε≠0.

## proof

Differentiating the tensor and using ΔW=−W gives div T=0. On a smooth zero surface tangential derivatives vanish, ∇W=(∂νW)ν, and therefore Tν=|∂νW|²ν/2.

Rotational symmetry of |Wε| and its quadratic stress about e3 makes the integrated vector parallel to e3. Let t=cosθ, A=y1(r), B=j2(r). Then

    W=exp(iφ)sqrt(1−t²)(A+εBt),
    Wr=exp(iφ)sqrt(1−t²)(A'+εB't),
    Wθ=exp(iφ)[At+εB(2t²−1)],   Wφ=iW.

Since ∂3=cosθ∂r−(sinθ/r)∂θ,

    (Tν)·e3
      =(t/2)[|Wr|²+|W|²−r^{-2}(|Wθ|²+|Wφ|²/(1−t²))]
         −sqrt(1−t²) Re(Wθ conjugate(Wr))/r.

The pure A² and ε²B² terms integrate to zero by oddness in t. The coefficient of ε in the remaining integrand is

    t²(1−t²)(A'B'+AB)−2ABt⁴/r²
       −(1−t²)[AB't²+BA'(2t²−1)]/r.

Use ∫_{-1}^1 t²(1−t²)dt=4/15,
∫t⁴dt=2/5, and ∫(1−t²)(2t²−1)dt=−4/5, and multiply by 2πr². This gives

    ∫S_r(Tν)·e3 dS
       =(8πε/15)[r²(A'B'+AB)−3AB−rAB'+3rBA'].

The elementary recurrences in the first lemma reduce the bracket to

    r²(y0 j1−y1 j0)=1.

Indeed substitution cancels every other term, and the explicit sine/cosine formulas give y0j1−y1j0=1/r². This proves the sphere formula.

For either analytic radial graph, choose a small centered sphere contained inside its domain. The region between that sphere and the graph avoids the origin. Divergence zero equates its two fluxes, with the orientations of outward obstacle boundaries. The zero-surface traction formula gives the displayed boundary integrals. No claim of regularity of W at the singular origin is needed. QED.

# theorem thm:curved-circulating-force-countertest

## statement

For every fixed k>0 and every fixed unit d in R³, there exist two distinct bounded real-analytic sound-soft obstacles D1,D2 with closure(D1)⊂D2, connected individual exteriors, one common entire incident Helmholtz field H, and one common outgoing scattered field s, with the following properties. H+s is zero on the whole boundary of each obstacle, so the two obstacles have exactly equal full complex far fields for that same auxiliary H. The larger obstacle contains a bounded connected nonzero component Ω of the smaller obstacle's total field. Ω has a nonzero phase period, and its current has both signs along the prescribed direction d. Both obstacle boundary stress resultants are the same nonzero vector P, and P·d<0. The boundaries are analytic curved radial graphs whose radii are nonconstant. Nevertheless H is not exp(ikx·d), and this construction is not an original-class same-plane-wave counterexample.

## proof

Choose a positively oriented orthonormal frame (b,c,a) with 0<a·d<1. Take ε<0 sufficiently small to satisfy the zero-surface lemma. Let Q have columns b,c,a and set

    X=k Q^T x,
    Dn={x:kQ^T x∈Dn,ε},
    H(x)=Hε(kQ^T x),
    s(x)=s(kQ^T x),
    U(x)=Wε(kQ^T x).

The Helmholtz operator transforms to k²(Δ_X+1), so U,H,s solve the required wave equation in their stated domains. Linear scaling and rotation preserve the exact inclusion, analytic smoothness, boundedness, radial-graph property, and exterior connectedness. The singularity of s is at 0, inside both obstacles. The entire trace of U vanishes on both boundaries. Its scattered part is explicitly outgoing with common far field

    F(ω)=(i/k)[(Q^Tω)1+i(Q^Tω)2].

Thus this is an exact sound-soft scattering pair for the same H, not a finite-residual match. If uniqueness of the direct scattering solution is desired explicitly, the difference of two possible outgoing solutions has homogeneous Dirichlet trace. Green's identity makes the imaginary part of its sphere flux zero; the outgoing expansion makes that limit k times its squared far-field norm. The far field is zero. Expansion outside a sphere in complete spherical harmonics makes each outgoing Hankel coefficient zero, and analytic continuation in the connected exterior gives zero everywhere. Hence the exhibited solutions are the physical solutions for this auxiliary incident field.

The bounded component and the 2π phase loop transform by the same invertible map. Because d is not parallel to a, the current sign assertion follows from the phase-and-current lemma. Under this scaling T_k(U)=k²Q T_1(Wε)Q^T while surface area scales by k^{-2}. The resultant is consequently

    P=(8πε/15)a,

which is nonzero and has P·d<0. All asserted local stress, zero-surface, and circulation properties therefore hold simultaneously.

The incident wave remains auxiliary. Its Herglotz density is smooth and explicitly finite-degree. More decisively, both H(x) and U(x) are O(1/|x|) at infinity, whereas the prescribed coefficient-one plane-wave total field has modulus tending to 1 uniformly. H also vanishes along the entire axis Ra. No rotation or scaling can change these facts into the fixed plane incidence. No step claims such a recovery. QED.

# Failure interpretation and first open arrow

The false bridge is: bounded curved zero shell + phase circulation + a nonzero stress resultant of the physical sign implies impossibility. Every listed feature is present here, including exact whole-boundary realizability and an outgoing scattered part. The additional hypothesis which is absent is exactly the prescribed coefficient-one plane wave. The single first open arrow is whether that exact incoming plane-wave normalization excludes an analogous bounded circulating component for an actual physical obstacle.

There is also an exact diagnostic identifying what is lost when only the force's sign is retained. The independently proved original-class identity in `PHYSICAL_STRESS_IDENTITIES_v1.md` is

    ∫∂D Tν=k²∫S²(ω−d)|F(ω)|²dω.

For this auxiliary family F=(i/k)P1(Q^Tω). Since ∫S²|P1|²=8π/3 and ∫S²ω|P1|²=0, the right side is −(8π/3)d. The actual left side is (8πε/15)a. Equality would require εa=−5d. We may and do choose ε0≤1, so it is impossible for every unit a,d in this small-parameter construction. A common nonzero amplitude multiplies both sides by its squared modulus and cannot repair the mismatch. Thus the complete plane-wave momentum balance itself rejects this family; the countertest refutes the weaker local/sign bridge only. This diagnostic uses the complete locally derived plane identity, not a claim that the auxiliary incident wave is physical.

# Reproducibility

All functions, root intervals, graph equations, and transformations are explicit above. No approximate root or floating-point field evaluation is a premise. The existence of a common ε0 is an exact compact implicit-function argument. `exact_stress_algebra.py` checks the rational angular integrals and recurrence cancellation using only Python's standard library; its JSON is an auxiliary algebra audit, not a numerical certificate or a substitute for the proof. A fresh verifier must receive this entire candidate if the parent elects to submit it. No claim of service verification is made here.
