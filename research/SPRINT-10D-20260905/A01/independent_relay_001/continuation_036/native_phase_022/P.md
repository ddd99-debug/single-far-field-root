# Actual two-wall derivative: physical annihilators and the closed-range test

## 0. Scope, hypotheses and spaces

Fix the original k>0. Let D_a,D_b be bounded open one-sided C-infinity obstacles in R3 with connected exteriors, with closure(D_a) contained in D_b. Set Gamma_i=boundary(D_i) and Omega=D_b minus closure(D_a). Multiple components are permitted. All walls are disjoint and compact, hence have positive separation. A whole-wall pair is an ACTUAL field U=q+s on the connected exterior of D_a: q is globally entire Helmholtz, s is outgoing, U is smooth to Gamma_a and zero on BOTH entire Gamma_a,Gamma_b. Assume U is nonzero. Put gamma_i=partial_(nu_i)U, where nu_i points out of D_i; thus the shell normal on Gamma_a is -nu_a.

Use Y=H^(1/2)(Gamma_b;C) as a REAL Hilbert space. The dual pairing is Re integral r conjugate(g), g in H^(-1/2)(Gamma_b;C), interpreted by distributional trace duality. Real wall velocities lie in H^(1/2)(Gamma_i;R); smooth real velocities are dense in these spaces. No rough velocity is claimed to itself define a physical nonlinear wall. The bounded extension of the derivative is used to test a proposed Fredholm mechanism.

Let E f be the value on Gamma_b of the ACTUAL outgoing exterior Dirichlet solution with value f on Gamma_a. Let
q_eta(x)=integral_(S2) exp(ik x dot omega) eta(omega)dOmega, eta in L2(S2;C),
and T eta=q_eta|Gamma_b-E(q_eta|Gamma_a). Thus T eta is the complete outer trace of the actual inner-obstacle total field for that entire incidence, not a free boundary load.

The bounded real derivative under real normal velocities and these incidence variations is
L(h_a,h_b,eta)= -E(gamma_a h_a)+gamma_b h_b+T eta.        (1)
All its terms are full fields/traces. Finite sums of regular solid Helmholtz harmonics are allowed incidence variations; their traces have the SAME closure as the Herglotz term in (1). This statement concerns auxiliary CONTROLS in a proposed continuation. It never changes the original prescribed plane when claiming an original result.

Let
V={psi in H1_0(Omega;C): (Delta+k^2)psi=0 in Omega}.
It is finite-dimensional, and its members are smooth to every boundary. Define the REAL finite-dimensional subspace
Z_U={psi in V: Re[conjugate(partial_(nu_i)psi) gamma_i]=0
                   pointwise on Gamma_i, i=a,b}.       (2)
The nu_a derivative here is in the chosen obstacle-outward direction, opposite the shell-outward direction. The zero condition is unaffected by that sign, but Green identities below retain it.

We will prove: the annihilator of closure Range(L) consists exactly of
r -> Re integral_Gamma_b r conjugate(partial_(nu_b)psi)dS, psi in Z_U.       (3)
The map psi to this functional is injective. Hence its real dimension is dim_R Z_U and closure Range(L) has that finite codimension. Always iU|Omega belongs to Z_U, supplying the actual flux functional.

We also prove two applications and the necessary downstream limitation. If dim_C V=2 and Re U, Im U are independent, then Z_U=R iU. This applies to the phase property of ANY original-plane pair having that shell multiplicity; it does not assume multiplicity2 for the original uniqueness target. At the explicit l0/l3 auxiliary base, V has dimension EXACTLY8 and still Z_U=R iU, including nonaxisymmetric tests. Nevertheless the range of (1), with its stated Sobolev/Herglotz norms, is NOT CLOSED. With ANY finitely many entire-incidence controls in place of eta, the actual derivative is not Fredholm in these same spaces. This is a test of that specific global-continuation architecture, not an assertion that its actual residual has no solution or that the analytic inverse from phase020 fails.

## 1. Complete outgoing and elliptic foundations used here

The outgoing radial functions are H_l=j_l+i y_l with j0(z)=sin(z)/z, y0(z)=-cos(z)/z and recurrence f_(l+1)=(2l+1)f_l/z-f_(l-1). Their Wronskian is j_l y_l'-j_l' y_l=z^-2: the radial ODE makes z^2 times the Wronskian constant and the leading small-z terms give1. Hence H_l(x) is nonzero for real x>0. The complete convergent expansions are
j_l(z)=z^l/(2l+1)!! sum_(m>=0)(-z^2/2)^m/[m! product_(h=1)^m(2l+2h+1)],
y_l(z)=-(2l-1)!! z^(-l-1) sum_(m>=0)(-z^2/2)^m/[m! product_(h=1)^m(-2l+2h-1)].
They follow by substitution in the radial ODE and the recurrence; (-1)!!=1. On fixed positive compact z intervals their tails give
H_l'(z)/H_l(z)=-(l+1)/z+O((l+1)^-1).                    (4)
Indeed the successive j-series ratios are O(1/l). In the y series, m|2l-2m+1|>=l for every integer m>=1,l>=1, so successive absolute ratios are at most Z^2/(2l), where z<=Z. Summing the geometric majorant and its differentiated series gives an O(1/l) relative error and logarithmic derivative error. The j/y ratio is superfactorially small. Finitely many remaining degrees use continuity and the nonzero Wronskian. No lower mode is omitted.

Choose a sphere S_R containing both obstacles strictly. Its actual outgoing Dirichlet-to-Neumann operator is
T_R Y_lm=t_l Y_lm, t_l=k H_l'(kR)/H_l(kR),
Im t_l=1/[k R^2 |H_l(kR)|^2]>0.                        (5)
The finite formula
H_l(z)=(-i)^(l+1)e^(iz)/z sum_(m=0)^l i^m(l+m)!/[m!(l-m)!(2z)^m]
proves radiation and the spherical expansion on r>R. All-mode convergence beyond any larger sphere follows from the factorial leading terms and the geometric factor (R/R1)^l, R1>R; differentiation costs fixed powers of l. The radial polynomial reversed from its m=l term has h-th absolute ratio at most z^h/h!, so the normalized full sum is bounded by e^z. These estimates justify the far-field expansions and limits below, including for H^(1/2) trace data by density.

On O_R=B_R minus closure(D_a), impose zero inner trace and the exact sphere operator T_R. The form
a(w,v)=integral_O_R (grad w dot grad bar v-k^2 w bar v)
                              -integral_S_R (T_R w)bar v
is invertible on the zero-inner-trace H1 space. Here are the required facts. The form with +|w|^2 in the volume and +(N+1)/R on S_R is positive coercive, where NY_lm=lY_lm. Its difference from a is compact: H1 into L2 is compact on a bounded smooth domain; the boundary difference T_R+(N+1)/R has diagonal O(1/l), and is a norm limit of finite-rank maps H^(1/2)->H^(-1/2). Trace and its bounded right inverse follow on flattened charts by tangential Fourier transform and the collar extension e^(-sqrt(1+|xi|^2)s); a finite partition patches them. Compactness follows using the same bounded chart extensions, a cutoff, Fourier high-frequency control and finite-frequency approximation. Thus the form is an isomorphism times identity plus compact.

The homogeneous kernel is zero: its imaginary part and (5) force the whole outer trace zero, and the natural condition gives zero radial derivative. The outgoing extension is zero outside S_R by its complete spherical expansion. Unique continuation for Helmholtz gives zero on the connected inner exterior. One direct justification of that continuation is local real analyticity: repeated cutoff interior Fourier estimates give C^(j+1)j! derivative bounds for homogeneous solutions; Taylor convergence and overlapping balls propagate a zero open set. Identity plus compact is invertible when injective: approximate the compact part by finite rank, factor its small-norm remainder, and reduce to linear algebra on the finite range. This proves the bounded actual outgoing inverse without any shell or obstacle nonresonance assumption.

Prescribed inner data f in H^(1/2) are handled by a bounded trace lifting and this inverse. At any fixed region separated from Gamma_a the solution has every Sobolev derivative, by the cutoff estimate
||w||_(H^(j+2)(K))<=C_j(||(Delta+k^2)w||_(H^j(K'))+||w||_(L2(K')))
for K compactly inside K'. This follows by Fourier inversion after a cutoff and absorption of cutoff first derivatives, then iteration. Consequently E:H^(1/2)(Gamma_a)->H^j(Gamma_b) is bounded for every fixed j and is COMPACT into H^(1/2)(Gamma_b). Herglotz integration maps L2(S2) boundedly into C^j of every fixed compact set, by Cauchy-Schwarz under all derivatives; the entire extension follows by dominated convergence on complex compacts. Therefore T:L2(S2)->H^j(Gamma_b) is also bounded for every j and compact into Y.

The shell Dirichlet eigenspace V is finite-dimensional by the compact embedding H1_0(Omega)->L2 and its positive shifted Dirichlet inverse. The same chart/interior estimates, with zero boundary trace and odd flattening/difference quotients, bootstrap every eigenfunction to smoothness on closure(Omega). These arguments work componentwise if Omega is disconnected. Every component of Omega touches Gamma_b: otherwise it would be a bounded component of the connected exterior of D_a. In particular a shell eigenfunction with both value and nu_b derivative zero on all Gamma_b must be zero, by extension by zero across those outer boundary patches and unique continuation in each component.

For clarity about boundary continuation used here and below, a smooth solution with zero Dirichlet AND normal trace on an open smooth patch may be extended by zero across that patch. Integration by parts shows no interface delta or derivative-of-delta term; the extension is a distributional homogeneous Helmholtz solution. Interior elliptic regularity and real analyticity then imply it vanishes in a neighborhood, and continuation propagates the vanishing. No convergence of a boundary Taylor series for an arbitrary smooth wall is assumed.

## 2. The exact source duality for the incident traces

We prove the complex annihilator identity
{g in H^(-1/2)(Gamma_b): integral_Gamma_b T eta g=0 for all eta}
                 ={partial_(nu_b)psi: psi in V}.       (6)
This display uses a BILINEAR pairing; coefficient conjugation will be restored in (3).

For any g in H^(-1/2)(Gamma_b), the preceding actual variational inverse gives the unique outgoing w on the inner exterior, zero on Gamma_a, satisfying
(Delta+k^2)w=-g delta_Gamma_b                           (7)
in the distributional sense. Its weak right side is the continuous trace functional on H1. It is H1 across Gamma_b. It solves homogeneous Helmholtz on each side, and its normal derivative jump (exterior minus shell, with nu_b fixed) is -g. These assertions follow directly from integration by parts in the weak formulation; they are not an assumed bound on a source. The adjoint test source g in (7) is an analytical tool for the proof, not a new physical source inserted into a counterpair.

For the physical total field V_omega of the inner obstacle with incidence exp(ik x dot omega), Green's BILINEAR identity on B_R minus closure(D_a), with (7), gives
integral_S_R [V_omega partial_r w-w partial_r V_omega]
                     =-integral_Gamma_b g V_omega.     (8)
The inner boundary term is zero because BOTH values there are zero; their normal derivatives are not set to zero or discarded elsewhere. The Wronskian of any two outgoing fields on S_R integrates to0: expand in spherical harmonics, using bilinear orthogonality or pairing conjugate-index harmonics, and identical radial logarithmic derivatives in each degree. For the incident plane exp(-ik x dot hat x), the remaining boundary integral is -4pi w^infinity(hat x). This normalization follows directly by expanding the plane in regular spherical harmonics and using j_l H_l'-j_l' H_l=i/(kR)^2. The l0 case gives 4pi i a0/k=-4pi(-i a0/k); the addition formula gives the same factor in every degree. All sums converge by the estimates in section1, or first at a larger R and then by density. Thus
w^infinity(hat x)=(1/(4pi)) integral_Gamma_b g V_(-hat x).      (9)

If g annihilates all T eta, Fubini and density of smooth eta show the smooth function omega -> integral g V_omega is identically zero. Smooth dependence follows by differentiating the entire plane data and the fixed outgoing inverse. Equation (9) and the full outgoing expansion give w=0 in the unbounded exterior of D_b; its exterior is connected by hypothesis. Hence its trace on Gamma_b is zero, and psi=w|Omega belongs to V. The jump equation gives g=partial_(nu_b)psi. This proves one inclusion in (6).

Conversely, let psi in V. Extend psi by zero outside D_b, keeping zero value on Gamma_a. Distributional differentiation gives
(Delta+k^2)psi_ext=-(partial_(nu_b)psi)delta_Gamma_b
within the inner exterior. It is an outgoing field, identically zero outside D_b, and it is the unique solution of (7) with that density. Then (9) gives its zero far field and hence annihilation. Equivalently Green's identity with any actual inner-zero total field gives the annihilation directly. The normal-source sign is thereby checked in both directions.

Finite spherical-harmonic eta are dense in L2(S2), and T is continuous, so exactly the same annihilator holds if only finite entire regular harmonics are allowed. Taking complex multiples of eta means that annihilation with a real pairing also forces the full complex pairing to vanish. Formula (6) therefore accounts for every continuous real annihilator of the incident-variation term.

## 3. Both real-wall constraints and the complete range closure

Let w_f be the outgoing inner Dirichlet solution with trace f, and psi in V. Green's identity on the ACTUAL shell gives
integral_Gamma_b E(f) partial_(nu_b)psi
                  =integral_Gamma_a f partial_(nu_a)psi.       (10)
Indeed psi has zero values on both walls; on Gamma_a the shell normal is -nu_a. This is why the two right/left normal-source signs in (10) agree. This identity does not assume that w_f has zero inner trace.

A real annihilator of (1), by (6) and complex conjugation of the real-coefficient eigenspace, has the form (3) for some psi in V. Pairing its inner shape term and using (10) gives
-Re integral_Gamma_a gamma_a h_a conjugate(partial_(nu_a)psi).
Pairing its outer shape term gives
Re integral_Gamma_b gamma_b h_b conjugate(partial_(nu_b)psi).
Smooth real test velocities are arbitrary on BOTH entire walls. Consequently these two pairings vanish exactly when (2) holds pointwise. There is no division by gamma_a or gamma_b; critical zero sets are fully retained.

This proves the claimed annihilator formula. Injectivity follows from the zero-Cauchy-data argument at the end of section1. The real Hilbert separation theorem gives closure Range(L) as the common kernel of these functionals: if a vector were outside the closed real subspace, its orthogonal projection onto that subspace would supply a nonzero separating functional. This is a closure theorem, not surjectivity.

Since U itself solves the shell Dirichlet problem, psi=iU belongs to V, and
Re[conjugate(i gamma_i)gamma_i]=0.
Its functional is
r -> Im integral_Gamma_b r conjugate(gamma_b),          (11)
up to an irrelevant overall sign convention. Differentiating the actual shell identity integral Im(bar U partial_nu U)=0 at a whole zero outer wall gives precisely this condition. Thus the persistent annihilator is the physical flux, with the actual normals and actual surface element.

## 4. Minimal multiplicity and the original plane phase

Suppose dim_C V=2 and u=Re U,v=Im U are linearly independent real functions. They form a real basis of the real eigenspace, and their complexifications span V. Write psi=A u+B v, A,B complex constants. On Gamma_b write a=partial_nu u,b=partial_nu v, real. Condition (2) there becomes
(Re A)a^2+(Im A+Re B)ab+(Im B)b^2=0.                   (12)

The normal pair (a,b) is not identically zero on any open patch, by boundary continuation. Choose an open patch where a+ib is nonzero. Its projective direction cannot be constant on ANY smaller open patch: that would give a nontrivial real combination of u,v with both Dirichlet and normal traces zero there, hence zero throughout the connected inner exterior and in Omega, contradicting independence. Therefore its continuous argument on a small patch takes infinitely many values. A nonzero real homogeneous quadratic in two variables has at most two projective zero directions. Equation (12) forces all its three coefficients to vanish:
Re A=0, Im B=0, Re B=-Im A.
Thus A=i c, B=-c with c real, and psi=i c U. The inner condition is then automatic. Hence Z_U=R iU and the closure is exactly the one real flux hyperplane.

For an ORIGINAL pair with incidence p=exp(ik x dot d), u,v are necessarily independent. If U had constant complex phase on any open set, a real combination of u,v would vanish there and hence throughout the connected exterior. But U(r d)=exp(ikr)+O(1/r) as r->infinity, uniformly on that ray. After any fixed phase rotation its imaginary part cannot tend identically to0: choose r_n->infinity with kr_n minus that phase equal pi/2 modulo2pi. This is a contradiction. The same argument applies to t p plus any fixed finite regular multipole incidence for t!=0, since each such regular radial mode is O(1/r) on rays and the scattered part is outgoing O(1/r).

This proves a physical phase fact in the original setting. It does NOT prove that an original pair has multiplicity2, nor assume that restriction for full-class uniqueness. At a higher multiplicity the exact finite-dimensional condition remains (2).

## 5. Executed actual-base test: full multiplicity8, still only flux

We verify (2) on the actual nonconstant-phase l0/l3 auxiliary base WITHOUT a finite spectral cutoff or an old certificate. Normalize k=1,d=e_z and put
T0=(-15+sqrt(160pi^2-375))/4,
a=-pi+sqrt(pi^2+T0), b=a+2pi,
phi_l(r)=j_l(r)y_l(a)-y_l(r)j_l(a).
These are positive radii, since T0>0. One also has 0<a<pi: the defining positive T0 is less than3pi^2, since 2T^2+15T+75-20pi^2 is increasing for T>=0, negative at0 using pi>3, and positive at3pi^2. Thus j0(a)>0.

The l0 common zero follows from b-a=2pi. For l3, the exact radial numerators are
r^4 j3=(15-6r^2)sin r+(r^3-15r)cos r,
r^4 y3=-(15-6r^2)cos r+(r^3-15r)sin r.
Their determinant at a,b vanishes when
15(a^2+b^2)-75ab-225-6a^2b^2=0.
Here ab=T0 and a^2+b^2=2T0+4pi^2, so this is exactly
2T0^2+15T0+75-20pi^2=0.
Consequently phi0 and phi3 vanish at BOTH full spheres.

For any real u, v!=0, zeta=u+iv and real chi take
U=e^(i chi)[phi0+zeta phi3 P3],
q=e^(i chi)[-i H0(a)j0-i zeta H3(a)j3 P3],
s=e^(i chi)[i j0(a)H0+i zeta j3(a)H3 P3].
The identity phi_l=-i H_l(a)j_l+i j_l(a)H_l gives U=q+s exactly. The finite q is globally entire; s is outgoing and nonzero since its l0 coefficient is nonzero. Both balls are admissible and both WHOLE traces are zero. At r=a the common radial Wronskian gives
partial_r U=e^(i chi)gamma(1+zeta P3), gamma=-1/a^2.     (13)
These are actual physical fields for an auxiliary incidence, not original-plane examples.

We now determine the COMPLETE shell spectrum at eigenvalue1. Separating spherical harmonics and setting z=r phi_l gives
-z''+l(l+1)r^-2 z=z, z(a)=z(b)=0.
For l>=1, a nodal interval of length L has
integral |z'|^2+integral l(l+1)r^-2 |z|^2=integral |z|^2.
The one-dimensional Dirichlet Poincare inequality, proved by the sine series, implies L>pi. Therefore a nonzero l>=1 solution on length b-a=2pi cannot have an interior zero. Any such resonance is the FIRST radial Dirichlet eigenvalue. To justify this last assertion, the first eigenfunction is a Rayleigh minimizer, can be taken nonnegative by absolute value, and is positive by ODE uniqueness at any zero of a nonnegative solution. Orthogonality then forbids another sign-definite eigenfunction at a different eigenvalue.
The l3 resonance already proved is thus its first radial eigenvalue. Strict comparison of the potentials shows that the first eigenvalue for l>3 is greater than1, whereas the first for l=1,2 is less than1 (test the l3 eigenfunction in their Rayleigh quotients). These degrees cannot have a higher eigenvalue1, since that would have an interior zero. For l0 the interval equation has exactly its n=2 eigenvalue1. It follows in ALL angular modes that
V=span_C{phi0} plus {phi3 H: H a degree3 spherical harmonic}.
Its dimension is EXACTLY1+7=8. No numerical eigenvalue enclosure is needed.

For any psi in this space, remove the common phase and write
psi=e^(i chi)[c0 phi0+phi3 H].
The inner condition (2), using (13), is
Re[(bar c0+bar H)(1+zeta P3)]=0 on S2.                (14)
Even and odd parity give
Re c0+P3 Re(zeta bar H)=0,
Re H+Re(zeta bar c0)P3=0.                             (15)
Put K=Re(zeta bar H), a real degree3 spherical harmonic. The degree6 harmonic component of P3 K must vanish. This forces K=0. Here is the needed algebra: identify P3,K with homogeneous harmonic cubics Z3,K3 in x,y,z. Vanishing of the highest spherical harmonic component means Z3 K3 is divisible by r^2=x^2+y^2+z^2. Harmonic decomposition of a homogeneous polynomial as H_m+r^2 Q_(m-2) follows by induction from Delta(r^2 Q_j)=(4j+6)Q_j+r^2 Delta Q_j. In C[x,y,z], r^2 is irreducible (a product of two linear forms would have quadratic rank at most2), hence prime. It cannot divide a nonzero harmonic homogeneous polynomial: applying the displayed identity and reducing modulo r^2 forces another factor r^2 in Q, iterating to zero. Thus K3=0, since Z3 is nonzero harmonic.

Equation (15) now gives c0=i c, c real. Since v!=0, K=0 is equivalent to H=i zeta L for a REAL degree3 harmonic L. The odd equation becomes -v L+c v P3=0, whence L=c P3. Therefore psi=i c U. This satisfies the outer condition automatically. Thus Z_U=R iU for the FULL eight-dimensional eigenspace, even allowing all nonaxisymmetric velocities and incident variations.

This is a new carrying test of the physical annihilator condition. It is not a new auxiliary base, a new plane counterexample, or a replay of the earlier all-mode plane-insertion certificate.

## 6. Executed closed-range counterattack on the actual derivative

Despite the finite-dimensional annihilator just proved, L in (1) has NONCLOSED range for every nonzero actual pair in section0. The following proof uses its actual separated-wall propagation, not an arbitrary prescribed load or a numerical matrix.

There is an open patch of Gamma_b on which gamma_b is nonzero; otherwise boundary continuation would force U=0. Choose a smaller compactly supported coordinate patch there. There exist real smooth eta_n supported there, bounded in H^(-1/2), weakly tending to0, with their norms bounded below by a positive constant. Explicitly use sqrt(n) beta(y)cos(n y1) with a fixed nonzero smooth compactly supported beta in a two-dimensional chart. Its Fourier transform consists of translates of hat beta; the weight (1+|xi|^2)^(-1/2) gives squared norm comparable to n^-1 before the factor n. Rapid decay handles the two translated cross terms. Pairing with smooth tests tends0 by integration by parts, and boundedness plus density gives weak convergence against H^(1/2). Smooth chart changes preserve equivalent Sobolev norms.

Let g_n=i gamma_b eta_n, viewed as real continuous functionals on Y, and normalize their H^(-1/2) norms to1. Multiplication and its local inverse are bounded in these trace spaces, so the normalization constants are bounded above and below. The functionals remain weakly zero. For every real h_b,
Re integral gamma_b h_b conjugate(g_n)=0               (16)
exactly. The inner shape map h_a -> E(gamma_a h_a) is compact into Y by section1. The Herglotz map T is also compact into Y. A compact adjoint sends the bounded weakly-zero sequence g_n to norm-zero. This follows directly by approximating the compact operator in norm by finite-rank operators; on each finite range weak convergence makes every coefficient tend0. Therefore
||L^* g_n|| ->0.                                      (17)

By sections2--3, ker L^* is finite-dimensional, isomorphic to Z_U. Orthogonal projections of g_n onto that kernel tend to0. If Range L were closed, the closed-range estimate would give
dist(g,ker L^*)<=C||L^*g||.
For completeness, restrict L to the orthogonal complement of its kernel, on which it is a bounded bijection onto its assumed closed range. Its inverse is bounded by the Hilbert open-mapping theorem, and dualizing yields the displayed estimate. Apply it to g_n and (17): the left side tends1, the right side tends0, contradiction. This proves nonclosedness of the actual Herglotz-plus-wall derivative range, although its closure has finite codimension.

Replace eta in (1) by ANY FINITELY MANY fixed globally entire incident fields with finite real or complex coefficient coordinates. Their actual trace responses are finite-rank, hence compact. Equations (16)--(17) still hold. If that derivative were Fredholm, its adjoint would have finite-dimensional kernel and closed range, producing the same contradiction. Thus no such finite augmentation is Fredholm in these equal Sobolev wall/trace norms.

This result does NOT place a particular physical residual outside the range. In particular it does not refute the actual analytic source-space inverse of phase020, which uses different exponential widths and a nontrivial normalized propagation. It refutes the proposed inference that identifying only finitely many physical annihilators makes an ordinary Sobolev finite-control Fredholm continuation available. That distinction is needed before using a global bifurcation theorem.

## 7. Dependencies, novelty boundary and reproduction

The argument proves its actual exterior inverse, source duality, full normal constraints, phase statement, all-mode base spectrum, algebraic annihilator calculation and closed-range test. No old PASS, finite certificate or opaque supporting theorem is used. It uses standard Hilbert/Sobolev facts with the local constructions given above; no model agreement is substituted for proof.

Primary grounding: Salo and Shahgholian, "Free boundary methods and non-scattering phenomena", paper_id Salo-Shahgholian2021, arXiv2106.15154, Proposition3.4. Its complete statement is: for 1<p<infinity, lambda>0 and a bounded C0 domain D with connected complement, every Helmholtz solution in H^(1,p)(D), defined by restriction from W^(1,p)(R^n) with the quotient norm, is approximated in that norm by globally defined Helmholtz solutions; real solutions can be approximated by real ones. Its proof uses Hahn-Banach, an actual outgoing source, far-field vanishing and unique continuation. The complete proof and definitions were read locally. We do not import its density conclusion for a shell: the shell has a hole, and the current field has the inner obstacle's outgoing response. Section2 instead performs the full source argument with the actual inner Dirichlet inverse. The paper's penetrable-obstacle free-boundary existence results and its curvature/positivity statements are NOT applied to sound-soft walls or the fixed plane.

Reproduction is symbolic from the full formulas: no new numerical computation, finite cutoff, installation or formalization. The first unproved original physical implication is still an actual continuation to a coefficient-free plane endpoint with admissible whole walls, or a different complete original solution. This theorem does not provide that continuation or its geometric estimates. It is a complete physical derivative bridge and a tested limitation of one proposed continuation mechanism.


# Main scoped theorem

# Exact physical compatibility space and a finite-control continuation test

Fix k>0. Let D_a,D_b be admissible smooth one-sided obstacles in R3 with connected exteriors and closure(D_a) contained in D_b; components are permitted. Suppose an ACTUAL nonzero total field U=q+s, with globally entire Helmholtz incidence q and outgoing s on the inner exterior, vanishes on BOTH whole boundaries. Use the actual normal factors gamma_i and actual outgoing propagation E.

For the complete real derivative
L(h_a,h_b,eta)=-E(gamma_a h_a)+gamma_b h_b+T eta,
where h_i are real H^(1/2) velocities and T eta is the actual outer trace for a globally entire Herglotz incident variation with eta in L2(S2;C), let V be the COMPLETE complex Dirichlet eigenspace at k^2 in the shell. Define
Z_U={psi in V: Re[conjugate(partial_(nu_i)psi) gamma_i]=0 on each WHOLE Gamma_i}.
Then ALL continuous real annihilators of Range L in H^(1/2)(Gamma_b;C) are exactly
r -> Re integral_Gamma_b r conjugate(partial_(nu_b)psi), psi in Z_U.
This parametrization is injective, and the range closure has finite real codimension dim_R Z_U. No individual normal derivative is divided out. Finite entire regular harmonics give the same range closure as the Herglotz variations.

Always iU belongs to Z_U, giving actual shell flux. If dim_C V=2 and Re U,Im U are independent, then Z_U=R iU. The independence is automatic for an ORIGINAL coefficient-one plane pair, and for nonzero plane amplitude plus finite regular auxiliary multipoles. No multiplicity assumption is imposed on the original uniqueness target.

At the explicit physical l0/l3 two-ball auxiliary base defined in the complete proof, with Im zeta!=0, V has dimension EXACTLY8 in all three-dimensional modes and nevertheless Z_U=R iU. This is an actual-base application; the base is not new and its incidence is auxiliary.

The actual operator L in these stated Sobolev/Herglotz norms has NONCLOSED range. Replacing its incidence variations by ANY finitely many globally entire fields does not yield a Fredholm derivative in these equal Sobolev wall/trace norms. This conclusion concerns the actual derivative operator, not an arbitrary-load countermodel. It does not assert that the actual plane-insertion residual lies outside its range and does not refute the different analytic source-space inverse from phase020.

The theorem neither constructs a physical sequence approaching the original plane endpoint nor proves full-class uniqueness. Nesting and any stated multiplicity condition describe this tested physical continuation route; they do not replace the complete original target. Original Goal remains UNRESOLVED, and no final nonauthor original-goal audit is supplied.

## Proof

Sections1--3 prove the exact physical annihilator theorem. Section4 proves its minimal-multiplicity and original-plane phase conclusions. Section5 supplies the complete actual-base construction and all-mode application. Section6 proves the stated actual closed-range and finite-control counterattack. No additional hypothesis or old verdict is used.
