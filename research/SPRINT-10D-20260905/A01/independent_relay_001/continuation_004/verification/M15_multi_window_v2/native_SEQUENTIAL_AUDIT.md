# Sequential proof audit

Read in original markdown order. Forward certificate and reference dependencies identified below were all discharged by the final checks in statement_checks.json.

## Statement and section 1: hypotheses and model

1. k>0; R>0; j_l(kR) is nonzero for every integer l>=0; finitely many distinct q_j on S_R; complex coefficients not all zero. These are used for a real, analytic interior Helmholtz field with atomic boundary trace.
2. Fixed-argument large-degree Bessel behavior gives a geometric bound on each strictly interior compact set. Derivatives introduce polynomial factors in degree, still summable. At r=0 the solid harmonic power-series representation removes polar coordinate artifacts.
3. For smooth tests on S_R, spherical harmonic coefficients decay faster than all powers. The collar ratio bound and addition formula permit dominated radial limiting. Normalization 1/(4*pi*R^2) gives a unit surface delta at q_j.
4. Distinct delta distributions are independent. The real and imaginary parts of F are real-linearly dependent iff the real and imaginary coefficient vectors are dependent, equivalently all coefficients lie on one real line through zero. Non-co-phase is interpreted by the explicitly stated real-line condition.

Critical errors: none. Gaps: none.

## Section 2: four-point planar disk

1. a,b>0 ensure four distinct boundary points. The displayed coefficients are not contained in one real line.
2. Reflection fixes radius and dot products under simultaneous reflection, so it preserves the exact kernel. Swapping each signed pair gives F(Sx)=-F(x).
3. Every interior point with z=0 is fixed by S and hence has F=0. Atomic independence proves F is nonzero. Analyticity rules out F vanishing on either entire open half-ball, so the complement has nonempty disjoint upper/lower pieces and is disconnected.
4. The positive two-dimensional measure claim follows from the included disk. No compact closed surface, physical window coefficients, or equal-far-field pair is constructed.

Critical errors: none. Gaps: none.

## Section 3: whole-zero sphere about any center

1. A regular Helmholtz solution on a neighborhood of the closed inner ball has a centered spherical-harmonic expansion. Orthogonality at the zero boundary kills every coefficient with j_l(kb) nonzero.
2. For a nonzero radial mode u(r)=j_l(kr) with u(b)=0, integration of its radial ODE gives k^2 integral_0^b r^2|u|^2 = integral_0^b r^2|u'|^2 + l(l+1) integral_0^b |u|^2. Thus l(l+1)>(kb)^2 is impossible, leaving finitely many degrees.
3. Each regular mode equals a homogeneous harmonic polynomial times an everywhere-convergent series in |x-p|^2. The finite expansion is an entire Helmholtz solution E.
4. Unique continuation on connected B_R gives F=E. The radial distributional trace would identify a nonzero finite atomic distribution with the smooth surface density E|S_R. A bounded bump equal to one at an isolated active atom with shrinking support contradicts this identification.

Critical errors: none. Gaps: none.

## Section 4: rough rotation-invariant zero-boundary domains

1. For x in Ω a nearest boundary point and the bounded ambient gradient yield |F(x)|<=L dist(x,Ω^c). A Lipschitz cutoff at h and 2h has an extra derivative bounded by 2L on an inner strip. These strips decrease to the empty set inside Ω, so their volumes tend to zero without any boundary measure hypothesis.
2. The cutoff functions lie in H1 and have compact support in Ω; mollification puts their H1 limits in H1_0(Ω). Restricting the global Helmholtz equation gives the weak Dirichlet equation; testing by the complex conjugate yields the stated energy identity. Nonzero F cannot vanish on the nonempty open Ω.
3. Rotations preserve Ω, H1_0, the weak equation and energy. Their Fourier projections have L F_m=im F_m. Since |L F_m|<=rho|grad F_m| and rho<=R, the energy identity excludes |m|>kR.
4. Fourier reconstruction gives only modes -floor(kR),...,floor(kR). Smoothness and commutation of L with Δ imply P(L)F=0 on Ω and then on all B_R by unique continuation.
5. The centered rotation generator is tangential to every sphere and divergence-free for spherical surface measure. It commutes with radial distributional trace, so P(L)mu=0.
6. At an off-axis atom a flow chart straightens L to partial_s. The nonzero principal delta derivative has order deg P; a cutoff times s^(deg P) vanishes to every lower order at the atom and isolates its coefficient. Therefore every active atom is on the axis and at most two are possible.

Critical errors: none. Gaps: none.

## Section 5 and 5.1: triangle family and transverse coefficients

1. Under y=kx, the kernel gains only a nonzero factor k^2. Thus all radii and compact-segment statements in sections 5–6 use dimensionless k=1 coordinates.
2. For phi_j=2*pi*j/3, the equatorial triangle has zero sum of coefficients, vanishes on the entire z-axis and is even in z.
3. Expanding at fixed z>0 gives the stated sums: the linear angular sum is (3/2)e^(i phi); the quadratic sum is (3/4)e^(-2i phi). The 1/2 Taylor coefficient yields B prefactor 3/(32*pi*R^2*z^2). Radial terms independent of source cancel, and other radial variations begin at the required higher order.
4. Only odd l contribute P_l'(0), so j_l(z)/z extends evenly through z=0. Only even l>=2 contribute P_l''(0), so j_l(z)/z^2 also extends evenly analytically. No degree-one quotient is used at the removed pole in the corrected B sum.
5. The l=1 term in j_1(R)A_R gives 9/(8*pi*R_*^2) j_1(z)/z. Uniform derivative convergence of the pole-free remainder follows by low-degree nonzero separation and the geometric high-degree estimate, uniformly for R near R_* and |z|<=s<R_*.
6. Root brackets, l<=7 separation and R_*^2<72 are to be certified by the appended computation; the radial energy bound from section 3 handles every l>=8 and a small radius neighborhood.

Critical errors: none. Gaps: none.

## Section 5.2: nonzero B and zero localization of A

1. Subject to the reproduced certificate, B_(R_*)(a) is strictly negative and evenness gives the same value at -a. Its even-degree series has no l=1 pole, so it is jointly continuous near those points and R_*.
2. The scaled limit j_1(z)/z has nonzero value 1/3 at zero and only simple zeros +/-a in (-R_*,R_*). On the complement of small neighborhoods of these zeros in a fixed compact segment it is bounded away from zero.
3. C1 convergence of j_1(R)A_R gives nonzero derivative throughout the small root neighborhoods for nearby nonresonant R; thus every possible zero of A_R in the segment is simple. Continuity makes B_R nonzero at each such zero. Existence of a zero of A_R is not assumed or needed.

Critical errors: none. Gaps: none.

## Section 5.3: arbitrary C2 surface and bounded-domain consequence

1. When A_R(z0) is nonzero, the differential in x,y has real rank two. A two-dimensional embedded surface tangent cannot lie in its one-dimensional kernel.
2. When A_R(z0)=0, all first derivatives vanish and the real quadratic terms are exactly P=A'tx+B(x^2-y^2) and Q=y(A't-2Bx), with A',B real nonzero.
3. Every real linear plane on which Q vanishes must have defining factor y or A't-2Bx. P(x,0,t)=x(A't+Bx) is not identically zero, and substitution t=2Bx/A' gives B(3x^2-y^2), also nonzero. Therefore no plane annihilates both quadratics.
4. For a C2 embedded surface, a curve with any tangent vector v has displacement hv+O(h^2). Since the constant and linear terms of F vanish, the h^2 coefficient forces P(v)=Q(v)=0. Thus the tangent-plane contradiction applies to every surface orientation and does not assume C3 or rotational symmetry.
5. For Ω compactly contained in B_s and meeting the axis, a component interval of its open axis intersection has a finite endpoint in ∂Ω with |z|<s. A smooth boundary there supplies the forbidden local surface patch. A radial graph sufficiently close to S_a lies in B_s for a<s and encloses an axis interval.
6. Exact quantifier order is: for each fixed 0<s<R_*, there exists epsilon(s)>0, with R>s and 0<|R-R_*|<epsilon(s), for which the axis-segment and Ω⊂⊂B_s exclusions hold. It does not assert a single epsilon uniform over all compact subsets of B_R, off-axis domains, or arbitrary coefficient families.

Critical errors: none. Gaps: none.

## Section 6: analytic certificate and code inspection

1. The derivative of f(z)=sin z-z cos z is z sin z. Opposite endpoint signs and the fixed derivative sign give one root in each initial interval; exact rational midpoint bisection plus Arb sign assertions preserves containment. The tan z=z intervals identify the first and second positive j1 zeros.
2. The conversion j_l(z)=sqrt(pi/(2z)) J_(l+1/2)(z) uses positive real z, so no square-root branch issue arises. All finite denominators used are checked to exclude zero. Low-degree nonresonance plus 72>R_*^2 handles all degrees.
3. For l>=101, the alternating normalized j_l series has term magnitude ratio z^2/[2(n+1)(2l+2n+3)]<1, decreasing in n, at all bracketed z. Hence 1-z^2/[2(2l+3)]<=S_l(z)<=1 with strictly positive lower bound.
4. Rational endpoint bounds give 0<j_l(a)/j_l(R_*)<=C q^l, q=a_+/R_-<1 and C=1/[1-R_+^2/(2(2M+3))]. The exact Legendre formula gives |P_l''(0)|<=l(l+1). Bounding all l>=101 also bounds the even-degree tail, whose first included term is l=102.
5. The expansion (2l+1)l(l+1)=2l^3+3l^2+l under l=M+t has coefficients 2M^3+3M^2+M, 6M^2+6M+1, 6M+3, 2, matching the source and the geometric moments s0,...,s3.
6. The tail formula is algebraically an exact rational expression in rational endpoints. The submitted source evaluates it with outward-rounded Arb operations, rather than retaining a Fraction for the final value. Using tail.upper() to form the symmetric error ball is rigorous; this implementation wording does not affect validity.
7. Source rerun and saved-output comparison are being independently completed in this run; no package or runtime modification is permitted.

Critical errors: none. Gaps: none.

## Sections 7–8, V2 correction and appended certificate scope

1. The conclusions concern free complex coefficients in the exact finite Poisson model. No construction of a physical scattering solution or equal-far-field pair is claimed. The coefficient-realizability discussion is a scope boundary and is not used as a premise in the four auxiliary conclusions.
2. Section 4 applies conditionally to any coefficient selection satisfying the model, including a physical one if available, but only for the stated centered-axis geometry.
3. The explicit exclusions of off-axis nonsymmetric closed domains, unrestricted finite-N conclusions, and simultaneous parameter limits are retained.
4. The V2 edit excludes l=1 from the even B and S2 sums at R_*; the source already computes only l=2,4,...,100. It leaves no undefined 0/0 in those expressions.
5. The source names DLMF definitions, recurrences and asymptotics; Hunter harmonic analyticity/continuation; and Arb software enclosure documentation. These will now be checked with the required reference workflow. Unspecified prior literature-search history and previously read two-kernel statements are not used as mathematical dependencies.

Critical errors: none. Gaps: none.
