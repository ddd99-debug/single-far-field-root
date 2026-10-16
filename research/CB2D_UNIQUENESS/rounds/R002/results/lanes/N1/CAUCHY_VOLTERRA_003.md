# N1: exact Cauchy integral and nonlocal reflected trace

RH_MODE=RETHLAS_ONLY. Author derivation. This is a local analytic identity retaining the actual boundary source. Its global continuation domain remains an explicit obligation.

## Statement and hypotheses

Let Gamma be a real-analytic regular arc lying in a full true-fluid neighborhood on which U solves (Delta+k^2)U=0 and U=0 on Gamma. In characteristic coordinates z=x+iy and w=x-iy, let w=S(z) be the arc's local Schwarz function, with local inverse T=S^(-1). Let u be the holomorphic complexification of U on a sufficiently small simply connected neighborhood, so u_zw+(k^2/4)u=0. Put g(z)=u_z(z,S(z)). All paths and inverse branches below remain in this one neighborhood.

Then

    u(z,w)=integral_(T(w))^z R(z,w;zeta,S(zeta)) g(zeta) d zeta,
    R(z,w;zeta,eta)=sum_(j>=0) [-(k^2/4)(z-zeta)(w-eta)]^j/(j!)^2.

The entire power series is also written J_0(k sqrt((z-zeta)(w-eta))); the power series is the definition, so it needs no square-root branch choice.

## Direct proof

Let a=T(w), C=k^2/4, and let I denote the proposed integral. The series R satisfies R_zw=-C R. Its endpoint values at zeta=z and zeta=a are both 1. Differentiating first in z gives

    I_z=g(z)+integral_a^z R_z g.

When this is differentiated in w, the lower endpoint term is -a'(w)R_z(z,w;a,S(a))g(a), which is zero: on w=S(a), the series for R_z has a factor w-S(a). Consequently I_zw=-C I. If w=S(z), the endpoints coincide and I=0. On that graph the formula for I_z gives I_z=g. Thus I and u have the same Dirichlet and noncharacteristic normal data; analytic Cauchy uniqueness yields I=u. Equivalently their convergent normal Taylor recurrences coincide.

For a counterclockwise physical parameter gamma(s), with unit tangent tau=gamma'(s) and material-outward normal nu=-i tau, the actual q=partial_nu U obeys

    g(gamma(s)) gamma'(s)=(i/2)q(s).

Hence the integrand is an explicit analytically continued actual source, not a newly chosen density.

## Exact reflected-trace identity

Let a=T(w), b=S(z). The complex Schwarz-reflected point is Q=(a,b). Applying the same formula with reversed endpoints gives

    u(z,w)+u(a,b)
      =integral_a^z [R(z,w;zeta,S(zeta))-R(a,b;zeta,S(zeta))]
                    g(zeta) d zeta.

This is the exact nonlocal remainder on the actual q. For the physical real slice w=bar(z), Q is the local Schwarz image of (x,y). For a straight wall, S is affine and the two kernels agree. For a curved wall they generally differ; the fourth-order coefficient is the one derived in REFLECTION_AND_JUMP_002.md.

## Two-wall use and the exact obstruction

If this chosen Schwarz branch and the analytically continued g and integration paths can be carried to a point P on the inner wall, the zero condition there gives the exact integral equation

    integral_(T(bar z))^z R(z,bar z;zeta,S(zeta))g(zeta)d zeta=0.

It also gives u(Q) equal to the displayed nonlocal remainder, not zero. Thus a second zero wall does not provide a second odd-reflection identity for free. To iterate a reflection one must establish its own analytic inner-wall chart and track this nonzero trace on every reflected curve.

The physical exterior source sequence remains the full b_m from PROOF_DRAFT_001.md. It determines the actual U and hence g; the two-wall integral has not been solved by treating g as free or by retaining only its nonvanishing.

## Attempted singularity argument

The local Cauchy formula suggests tracing singularities of T(w), S(zeta), and g(zeta) as P moves. A proof that an inner singularity is reflected to a forbidden physical exterior point requires all of: (1) the continued inverse branch and contour exist, (2) the chosen singularity is actual, not merely a possible kernel singularity, (3) no cancellation occurs between the endpoint and integral terms, and (4) the resulting branch agrees with the physical U in its claimed exterior neighborhood. None follows solely from the presence of two real zero walls.

The next executable calculation is the local singular expansion of the displayed integral at a specified Schwarz singularity, keeping g from the full fixed-source field. For a general analytic Jordan wall there need not be a finite algebraic singularity list, so a proof covering arbitrary walls must also treat nonalgebraic continuation barriers. No algebraicity assumption is added to N2.

## Conditional composition of two nonlocal reflections

If both wall Schwarz maps and both nonlocal formulae are independently valid on the required points, write

    U(P)+U(R_+ P)=I_+[U](P),
    U(Q)+U(R_- Q)=I_-[U](Q).

With T=R_- R_+, substitution yields the exact cocycle relation

    U(P)-U(TP)=I_+[U](P)-I_-[U](R_+P).

After n legitimate iterations, the right side is the sum of this same difference along T^j P, j=0,...,n-1. The full plane-wave source gives U(T^n P)=exp(ik d dot T^n P)+s(T^n P). Even if a physical orbit tending to infinity were proved, its scattered part would decay but the plane-wave term remains. A contradiction requires an independent estimate for the accumulated nonlocal terms. Dropping those terms recovers an invalid odd-reflection argument. In the original general N2 problem, analyticity of the inner wall and validity of these repeated maps are not yet established, so this identity is conditional only.

## Dependencies, scope and reproducibility

The proof uses only interior complexification, a local analytic inverse S^(-1), the displayed entire Riemann series and analytic Cauchy uniqueness. It was motivated by Savina arXiv:1009.1262, Sections 2--4, whose complete bearing proof was read, but does not invoke that paper's global algebraic-curve theorem. Differentiate the convergent integral as shown to reproduce the identity. There is no numerical claim and no full-problem verification.

Verdict: CHECKPOINT.
