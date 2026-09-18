# Complete proof of the pressure-order test

## 1. Definitions and carrying boundary

The field, wavenumber, incident coefficient, normal and far-field normalization are exactly those in S. Integrals on S2 use ordinary area measure. Complex conjugation is denoted by a bar. Every response below is a genuine outgoing Dirichlet solution on its stated exterior. Auxiliary incidence directions used to write a linear operator are not additional data assumed of an original pair.

Appendices G and F reproduce, deterministically and in full, the needed fixed-domain outgoing foundations, Green construction, mixed reciprocity, and actual all-mode small-ball inverse. They were read in the complete phase043 proof before use. They are carrying proofs, not premises-by-verdict. Only the Green/small-ball sections1--2 and the complete fixed-domain Appendix F are extracted; unrelated inverse conclusions of that phase are not needed. Appendix F's optional reference to another amplitude formula is unused: its full displayed Wronskian argument proves nonzero denominators. The present proof needs no external radiation-force or inverse theorem. Contextual literature is identified separately.

In particular these appendices give, for fixed D and fixed z outside it,

F_(D union B_epsilon(z))(omega)
 =F_D(omega)-epsilon U_D(z;d)U_D(z;-omega)+O_C(S2)(epsilon^2).       (1)

The entire sphere equation is inverted in L2->H1, so this remainder is not a finite-mode error. All old-wall reaction is included in the Green kernel. Constants in(1) may depend on D,z,k. We first choose each center, then its sufficiently small positive radius.

The fixed outgoing map is bounded on smooth boundary data, into local Sobolev norms and the complete smooth far field. Its continuous dependence on the incidence direction follows by applying that map to -exp(ik alpha dot x) on the compact old boundary. Differentiation in alpha is allowed to every order there. Angular analyticity of F_D also follows from its Green representation on a fixed containing sphere: the kernel exp(-ik omega dot y) is analytic in omega and its Taylor series converges uniformly with every needed derivative on compact complex sets. No obstacle-boundary analyticity is required.

For a nonempty obstacle F_D is not identically zero. Otherwise the full outgoing harmonic expansion and Rellich implication in F give s_D=0 on its connected exterior. Its total trace would be the nowhere-zero p_d, contradicting the whole Dirichlet condition on a nonempty boundary. Thus T_d(D)>0, since the nonnegative weight1-omega dot d vanishes only at omega=d and a nonzero continuous F cannot be supported at that single point.

## 2. A complete sphere oscillatory integral

For a smooth complex a on S2 and a fixed theta in S2,

integral_S2 a(omega)exp(-it omega dot theta)d omega
 = (2pi/(it))[exp(it)a(-theta)-exp(-it)a(theta)]+O(t^-2), t->+infinity.       (2)

Here the implied constant depends on finitely many derivatives of a. To prove it, average a over rotations about theta at latitude v=omega dot theta, writing b(v) for that average. Then the integral is2pi integral_-1^1 b(v)exp(-itv)dv. The function b is smooth on the closed interval. At a pole, Taylor expand a in smooth tangent coordinates: rotation averaging removes odd monomials and replaces even monomials by powers of the squared tangent radius1-v^2. A finite Taylor expansion with remainder gives the required two derivatives at the endpoints, and higher expansions give arbitrary regularity. This also gives bounds in terms of finitely many smooth seminorms of a.

Two integrations by parts yield(2), since b(1)=a(theta), b(-1)=a(-theta), and b'' is bounded. The analogous formula for exp(+it omega dot theta) has the endpoints interchanged with the corresponding sign. The argument applies also to amplitude families with uniformly bounded required derivatives. This explicit estimate is used below in place of an uninspected stationary-phase theorem.

## 3. Stress identity with the full incident/scattered interference

Define the real symmetric tensor

P_ij[U]=Re(partial_i U partial_j bar U) - (delta_ij/2)(|grad U|^2-k^2|U|^2).

Direct differentiation, with cancellation of the mixed second derivatives, gives
partial_j P_ij=Re[partial_i U (Delta+k^2)bar U]=0
where U is homogeneous. At a complete smooth zero boundary, all tangential derivatives of its trace are zero, so grad U=nu h and P nu=(1/2)nu |h|^2.

Integrating on B_R minus closure(D), with R beyond every component, therefore gives

(1/2) integral_boundaryD nu |h|^2 = integral_S_R P[U]omega dS.          (3)

The inner normal for the exterior domain is -nu; this sign is essential. The pure plane tensor is k^2 d tensor d, whose flux on S_R integrates to zero. For s=exp(ikr)F(omega)/r+O(r^-2), with the differentiated smooth expansions provided by F, its quadratic tensor gives

integral_S_R P[s]omega = k^2 integral_S2 omega |F(omega)|^2 +O(R^-1).   (4)

We retain the interference term explicitly. Write c=omega dot d, t=kR. The leading plane/scattered cross flux has integral

k^2 R Re integral_S2 (d+omega)bar F(omega)exp(it(c-1))d omega.        (5)

For verification, the cross expression before this leading substitution is
Re[(grad p) partial_r bar s+(grad s)partial_r bar p
       -omega(grad p dot grad bar s-k^2 p bar s)].
Using grad p=ik d p, grad s=ik omega exp(ikR)F/R+O(R^-2) gives(5). Each omitted term after area scaling has bounded smooth angular amplitude times exp(plus or minus it(c-1)); formula(2) bounds its integral by O(R^-1). This follows also by expanding one further outgoing order on the containing sphere. Thus no O(1) remainder is discarded without its oscillation.

At omega=-d the amplitude(d+omega)bar F vanishes. At omega=d it equals2d bar F(d). Formula(2) with positive exponential makes(5) tend to

-4pi k d Im F(d).                                                    (6)

For completeness derive the optical normalization with the same signs. The imaginary part of Green's energy identity, since the entire obstacle trace is zero, gives Im integral_S_R bar U partial_r U=0. The pure plane term integrates to zero. The scattered term tends to k integral|F|^2. The cross terms at leading order have imaginary integral

kR Re integral_S2 (1+c)bar F(omega)exp(it(c-1))d omega,

with vanishing integrated remainder by the same estimate. This tends to -4pi Im F(d). Consequently

4pi Im F(d)=k integral_S2 |F|^2.                                     (7)

Combining(3)--(7) proves the vector identity in(A), with the minus sign in front of the physical outward normal pressure. Its d component is exactly T_d. This is the normalized momentum-transfer identity for a lossless sound-soft field. Positivity of the scalar T_d is not a pointwise sign of nu dot d on the boundary.

## 4. The actual finite-ball derivative of T_d

Set w(omega)=1-omega dot d, F=F_D and
g(omega)=w(omega)bar F(omega).
Define the genuine complete total response

V_g(x)=integral_S2 g(omega) U_D(x;-omega)d omega.

Linearity of the fixed outgoing map shows V_g=H_g+s_g, where H_g=integral g(omega)exp(-ik omega dot x)d omega is entire and s_g is the actual outgoing response with boundary trace -H_g. V_g is zero on the WHOLE old wall. All integrations and derivatives converge in the fixed local Sobolev and angular norms by smoothness and compactness; V_g is not an independently chosen radiative correction.

Expanding the complete norm using(1) gives

T_d(D union B_epsilon(z))-T_d(D)
 =-2epsilon K_D(z)+O(epsilon^2),
K_D(z)=Re[U_D(z;d)V_g(z)].                                          (8)

The conjugation in g is indispensable. The remainder follows from the full C angular remainder in(1) and bounded w,F, not from testing finitely many angles. Both factors in K retain the full old-obstacle response. In particular it is not legitimate to replace U_D(z;-omega) by its free incident plane inside the integral.

## 5. Remote sign change with the unknown outgoing reaction retained

The function F is analytic and not identically zero, so it is nonzero on some open angular set containing points away from d,-d and the equator omega dot d=0. Choose theta in that set such that
c=theta dot d=m/n is rational, -1<c<1, c!=0,
with integers n>0 and -n<m<n, m!=0. Such a point exists: away from the poles the latitude map is open, and rational nonzero latitudes are dense. Also w(theta)>0, so g(theta)!=0.

Formula(2) and the actual outgoing expansion of s_g give

V_g(R theta)=R^-1[A exp(-ikR)+B exp(ikR)]+O(R^-2),
A=-(2pi/(ik))g(theta)!=0,
B=(2pi/(ik))g(-theta)+F_g(theta).                                  (9)

Here F_g is the full far field of s_g. It is neither set to zero nor selected independently. The original total field satisfies
U_D(R theta;d)=exp(ikRc)+O(R^-1).
Multiplying, including the scattered-times-V_g term of order R^-2, yields

K_D(R theta)=R^-1 h(R)+O(R^-2),
h(R)=Re[A exp(ikR(c-1))+B exp(ikR(c+1))].                           (10)

The real function h is periodic with period2pi n/k and has zero mean over that period. It is not identically zero. Indeed its nonzero A coefficient has frequency -(n-m) in the variable kR/n, while the B coefficient has frequency n+m. Their positive absolute frequencies differ because m!=0. Thus no value of the complete unknown B can cancel the nonzero real sinusoid from A. Integrating against the corresponding sine and cosine, or finite Fourier orthogonality, proves this directly.

A continuous nonzero real periodic function of zero mean has both positive and negative values. Choose R_+ and R_- in one period at which h>0 and h<0 respectively. Along R_+ +j(2pi n/k) and R_- +j(2pi n/k), the error in(10) is eventually smaller than |h|/(2R). Hence K_D has both signs at arbitrarily large radii on this ONE ray. This uses a fixed theta and fixed smooth amplitudes; no estimate uniform over moving backgrounds or simultaneous epsilon,R limits is invoked.

Choose either center outside any prescribed containing ball and B_L. Fix it. Formula(8) then gives the strict decrease when K_D>0, and strict increase when K_D<0, for every sufficiently small positive epsilon. The all-mode sphere equation produces an ACTUAL positive-radius Dirichlet obstacle and not an active-source approximation. The appended topology argument proves its exterior remains connected. This proves(B).

The exclusion of the empty background matters: then F=0, g=0 and the linear term vanishes, while an added ball has positive T_d. We made no claim(B) for that case.

## 6. Strict nesting without sacrificing the physical inequality

Fix one of the actual positive-radius augmented obstacles in(B), with strict inequality already obtained. We now thicken only the old obstacle by a sufficiently small smooth outward motion, retaining the remote ball. A compact smooth embedded boundary has a uniform tubular neighborhood: each local graph has a normal inverse by the inverse-function theorem; a finite cover and compact separation of nonoverlapping chart cores give a common injective radius. This applies simultaneously to all its boundary components. Choose a smooth vector field equal to nu in a smaller normal collar, supported in the larger collar, with support disjoint from the remote ball and from a containing sphere. Its time-eta flow Phi_eta is a smooth ambient diffeomorphism for sufficiently small |eta|.

For positive eta, its image D_eta contains closure(D) in its interior: in collar coordinates the boundary advances a positive normal distance eta and points well inside remain inside. Thus closure(D) is compactly contained in D_eta. The original and moved sets are distinct, bounded, smooth and one-sided. The diffeomorphism preserves connectedness of the exterior; since it fixes the ball neighborhood, E_eta=D_eta union B_epsilon(z) also has connected exterior and all admissibility conditions. No components are deleted or identified.

We need actual scattering continuity, not an assumed geometric-to-data implication. On a fixed containing sphere, pull the problem for E_eta back by Phi_eta to the fixed exterior of E_0=D union B_epsilon(z). The Dirichlet space V is fixed. The volume bilinear form has coefficients det(DPhi_eta) DPhi_eta^-1 DPhi_eta^-T and det(DPhi_eta), differing from their eta=0 values by O(eta) in smooth norms. The outer DtN and the unit-plane outer forcing are unchanged because Phi_eta is identity near the sphere. Thus the bounded operator V->V* differs from the invertible operator at0 in norm by O(eta). The Neumann inverse yields convergence of the pulled-back actual total fields in H1. The trace on the unchanged outer sphere and its full outgoing harmonic map give convergence of the far fields in L2. Therefore T_d(E_eta)->T_d(E_0).

For each already fixed ball and strict inequality choose positive eta small enough to retain that inequality. Applying this separately to the decreasing and increasing additions proves(C). The constants and eta may depend on the chosen center and radius. No global uniform forward estimate is asserted, and no same-data deformation is assumed. The constructed strictly nested pairs have different T_d, and therefore different complete far fields.

## 7. Downstream repair using both complete zero walls

Now assume ONLY for this section the actual strict-nested same-data antecedent in(D). Rellich on the connected exterior of D_+ gives U_(D_-)=U_(D_+) there. The inner obstacle field is smooth through a full neighborhood of the separated outer boundary, so its trace is zero on all of that boundary. Its restriction U to Omega solves homogeneous Helmholtz with zero trace on BOTH complete walls. No field is continued through an obstacle solid and no inaccessible overlap component is used.

Integrate div P=0 on Omega. Its outer boundary normal is nu_+ and its inner boundary normal is -nu_-. The zero traces give the first displayed identity in(D). This is equal total vector pressure, not equality of the two normal densities point by point.

For the dilation test multiply P by x. Since P is symmetric and divergence free,
div(Px)=trace P=-(1/2)|grad U|^2+(3/2)k^2|U|^2.
The full Dirichlet energy identity on Omega is integral|grad U|^2=k^2 integral|U|^2. Boundary integration therefore gives

(1/2)[integral_boundaryD+ (x dot nu_+)|h_+|^2
       -integral_boundaryD- (x dot nu_-)|h_-|^2]
 = k^2 integral_Omega |U|^2.

The mass is positive. Omega is a nonempty open subset of the actual inner exterior; otherwise zero field there would force the actual total field to vanish throughout that connected exterior by analytic continuation, contradicting its unit plane at infinity. This proves(D).

This executed repair does not exclude the hypothetical pair. The translation balance is exactly consistent with equal data. The dilation balance has a positive shell volume term; it is not legitimate to set the two dilation moments equal merely because the exterior far fields agree. Keeping the volume term is essential. On nonspherical walls x dot nu need not have one sign; even positivity of both weights would not set their difference to zero. No arbitrary-shell simplicity, pressure ordering, or core deletion is inferred.

## 8. Physical sources, failure boundary and reproduction

All old and new obstacle walls are actual homogeneous Dirichlet walls in(B),(C). The Green layer solving the new sphere has zero old-wall trace but generally changes its old-wall normal source; Appendix G explicitly retains that reaction. The zero-extended total field obeys (Delta+k^2)U_ext=(partial_nu U)delta_boundaryD. For a field not zero on a candidate wall the additional div(U nu delta) term would be necessary; none is discarded here. The hypothetical shell in(D) likewise has its signed normals on both walls. Momentum equalities are not source-erasure statements.

The initial proposed implication was strict obstacle-inclusion increase of T_d. Sections4--6 refute it using actual original-plane finite-radius obstacles around EVERY nonempty reference. Sections3 and7 show why nonnegative far-field weight and normal-pressure magnitude do not repair that implication. This is a tested failure of an original-target uniqueness mechanism, not a same-data pair or a claim that all stress/operator methods fail. General transverse contacts and nested ambiguity remain unresolved.

No numerical truncation or executable certificate is needed for this proof. The elementary finite Fourier orthogonality and the full operator estimates are explicit. The deterministic build appends exactly the needed complete carrying texts, records their source ranges/hashes for identity only, and packages the entire S/P request. Fresh independent review must inspect this complete object before acceptance. Contextual literature is not a black-box premise, and no worldwide priority claim is made.
