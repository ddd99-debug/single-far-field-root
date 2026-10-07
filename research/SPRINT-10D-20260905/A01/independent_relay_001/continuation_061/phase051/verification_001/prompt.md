Run_id: 20260918T052042Z_bf9d5320d258. Statement: # Actual pressure-order test for the original unit-plane problem

Fix the SAME k>0,d in S2 and incident plane p_d(x)=exp(ik x dot d), with coefficient one. All obstacles are bounded open one-sided C-infinity sets in R3 with connected exteriors; components are permitted. Write U_D=p_d+s_D and s_D(r omega)=exp(ikr)F_D(omega)/r+O(r^-2). Let nu point from the obstacle into its exterior, and set

T_d(D)=integral_S2 (1-omega dot d)|F_D(omega)|^2 d omega.

(A) For every such D the exact normalized momentum identity is

-(1/(2k^2)) integral_boundaryD nu |partial_nu U_D|^2 dS
 = integral_S2 (d-omega)|F_D(omega)|^2 d omega.

In particular its d component is T_d(D), strictly positive for every NONEMPTY D. This classical stress/optical identity is supplied as a complete foundation, not claimed as a new inverse theorem.

(B) For every fixed NONEMPTY D and every prescribed L>0, there exist centers z_dec,z_inc outside B_L and outside a ball containing D such that, for all sufficiently small positive radii epsilon (with center-dependent thresholds), the ACTUAL original-admissible obstacles D union B_epsilon(z_dec) and D union B_epsilon(z_inc) obey respectively

T_d(D union B_epsilon(z_dec))<T_d(D),
T_d(D union B_epsilon(z_inc))>T_d(D).

The same unit incident plane is retained. These are exact finite-radius inequalities, not Born replacements or arbitrary active sources. The proof retains the full outgoing background reaction. There is no uniform radius threshold as the centers go to infinity.

(C) Consequently for every such NONEMPTY D there exist original-admissible E_dec and E_inc with closure(D) compactly contained in each, and T_d(E_dec)<T_d(D)<T_d(E_inc). They may have additional components. Thus the proposed strict-inclusion monotonicity of T_d is FALSE in the original class, even for strictly nested pairs. These pairs have DIFFERENT full far fields; they are not counterexamples to original uniqueness.

(D) If, conditionally, D_-,D_+ are an actual original same-data pair with closure(D_-) compactly contained in D_+, put Omega=D_+ minus closure(D_-), U=U_(D_-)|Omega and h_j=partial_nu_j U on its two walls. Then both WHOLE wall conditions and all sources give

integral_boundaryD+ nu_+ |h_+|^2 = integral_boundaryD- nu_- |h_-|^2,

integral_boundaryD+ (x dot nu_+)|h_+|^2 - integral_boundaryD- (x dot nu_-)|h_-|^2
 = 2k^2 integral_Omega |U|^2 >0.

No actual same-data pair is asserted to exist. These identities do not make either pressure distribution positive as a VECTOR, order the two walls, or identify the two dilation moments from one datum. They are the executed full-shell test of the proposed repair, not a contradiction or a reduction of arbitrary competitors to strict nesting.

Scope: this complete object refutes a proposed physical order mechanism using actual admissible fixed-plane scattering and gives its exact two-wall stress accounting. It does NOT prove full original uniqueness, construct an original same-data pair, give an attained zero or a physical continuation. Original Goal remains unresolved; no formalization or final original audit is claimed.
. Proof:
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


# Appendix G: complete carrying Green and small-ball proof

## 1. Fixed exterior foundations and Green function

Appendix F is the complete fixed-domain outgoing variational, all-harmonic, analyticity and Rellich proof from phase042/F. It is supplied in full, rather than using its old verdict. Only its fixed smooth-domain statements are used; its optional reference to a section5 amplitude formula is unnecessary because its displayed Wronskian proof supplies the nonvanishing denominators. Smooth Dirichlet data have a bounded outgoing solution map: take a smooth boundary lift supported in a fixed collar, subtract it, and apply the invertible form in F to the resulting bounded functional. General H^(1/2) lifts follow in flattened charts by Fourier extension exp(-t sqrt(1+|xi|^2)); its energy is equivalent to the H^(1/2) norm. Here all boundary data used are smooth. Fixed-chart elliptic estimates from F give every needed local derivative and far-field bound.

For z in the exterior, define H_D(.,z) by that map with trace -Phi_k(.-z). It is outgoing and homogeneous throughout the exterior, including x=z, where the source is separated from the boundary. On compact subsets in both variables away from the boundary its derivatives are bounded. Analytic dependence of the smooth trace on z and the fixed bounded inverse give analyticity in z, including in local Sobolev norms of x. Interior elliptic estimates give joint local analyticity of H_D; separate power series converge uniformly on smaller polydisks. Consequently its value H_D(z,z) is well-defined and smooth analytic locally. G_D has precisely its stated fundamental singularity and zero trace on the WHOLE old wall. Empty D has H_D=0.

The kernel is symmetric, G_D(x,z)=G_D(z,x), WITHOUT complex conjugation. Apply Green's second identity to the two outgoing Green fields on a large truncated exterior with small spheres around their distinct poles removed. The inner obstacle term is zero because both traces vanish. The two small-sphere terms are, with opposite signs, the two regular evaluations; Phi has coefficient1/(4pi r). The outer term tends to zero: each field is exp(ikr)a(hat x)/r+O(r^-2), with differentiated remainder, so the leading ik products cancel and the remaining integrated difference is O(1/r). Letting the small radii tend to zero proves symmetry. This argument uses no interior of the obstacle.

For y=R omega tending to infinity, the source expansion on any fixed compact set and on the whole fixed boundary is

 Phi_k(x-y)=exp(ikR)/(4pi R)[exp(-ik omega dot x)+O(R^-1)],

with every fixed derivative. Apply the fixed outgoing map to the boundary remainder. It follows locally that

 G_D(x,R omega)=exp(ikR)/(4pi R)[U_D(x;-omega)+O(R^-1)].

Symmetry therefore gives the complete mixed relation

 G_D^infinity(omega,z)=U_D(z;-omega)/(4pi).                 (1)

This is an operator identity, not recovery of its right side from the one original incident direction. All angular derivatives needed below follow from the smooth far-field map in F. No directional Rellich inference is made.

## 2. Exact all-mode small-ball equation

Fix z in a compact set strictly separated from D. Small balls have a surrounding annulus in the exterior. Removing such a closed ball leaves that exterior connected: any path segment entering it can be detoured in its surrounding connected spherical annulus. Thus the augmented obstacle is admissible, including if D was empty or had several components.

Use a layer on the added sphere with the ACTUAL background kernel:

 w_epsilon(x)=integral_(partial B_epsilon(z)) G_D(x,y) rho_epsilon(y)dS_y.

It is outgoing and has zero trace on the whole old wall. Set mu(t)=epsilon rho_epsilon(z+epsilon t), t in S2. The exact new-wall equation for U_D+w_epsilon is

 S_epsilon mu(s)=-U_D(z+epsilon s;d),
 S_epsilon mu(s)=integral_S2 epsilon G_D(z+epsilon s,z+epsilon t)mu(t)dS_t.       (2)

Work with S_epsilon:L2(S2)->H1(S2), using the full Sobolev spaces, not a cutoff. The Laplace operator S_0 with kernel1/(4pi|s-t|) has eigenvalues1/(2l+1) on ALL degree-l spherical harmonics. To see this directly, expand the Newton kernel for |x|<1 as sum r^l P_l(hat x dot t)/(4pi), use the addition theorem, and take its continuous layer trace at r=1. Thus the H1 norm, whose squared harmonic weights are1+l(l+1), makes S_0 an isomorphism; S_0(1)=1 and S_0(s_i)=s_i/3.

Put c_D(z)=ik/(4pi)+H_D(z,z), and J mu=integral_S2 mu, interpreted as a constant function. Taylor expansion gives the OPERATOR estimate

 S_epsilon=S_0+epsilon c_D(z)J+O_(L2->H1)(epsilon^2).       (3)

Here is an all-mode bound for that remainder. In the free kernel subtract1/(4pi r)+ik epsilon/(4pi), where r=|s-t|. The remainder is epsilon^2 r times a smooth bounded function of epsilon r. It and its first tangential s derivatives are O(epsilon^2), including their bounded weak derivatives at s=t. In the background part subtract epsilon H_D(z,z); the remainder is O(epsilon^2), as are its first tangential derivatives, since H_D is smooth on a fixed neighborhood of the diagonal in the physical exterior. Cauchy-Schwarz in t and integration in s bound both the L2 norm and the tangential gradient by C epsilon^2 ||mu||_L2. Constants are locally uniform in z. This proves(3) as an operator estimate, not just on finitely many harmonics.

S_0^-1 S_epsilon is within O(epsilon) of identity on L2. Its Neumann inverse is therefore bounded for small epsilon. Let U0=U_D(z;d) and a=grad U_D(z;d). Expansion of the complete right side in H1 gives

 mu=mu0+epsilon mu1+O_L2(epsilon^2),
 mu0=-U0,
 mu1=-3 a dot s+4pi c_D(z)U0.                            (4)

Indeed S_0 mu0=-U0; S_0 mu1+c_D Jmu0=-a dot s. The uniform inverse bounds the residual error in(4). In particular integral mu0=-4pi U0, integral mu1=16pi^2 c_D U0, and integral s mu0=0. The exact layer with this solved density supplies a physical solution of the WHOLE new and old Dirichlet problem. Exterior uniqueness in F identifies it with U_(D_epsilon)-U_D. There is no prescribed source substituted for an obstacle; rho is obtained from the exact sphere equation.

Taking the far field of the exact layer yields

 w_epsilon^infinity(hat x)=epsilon integral_S2 G_D^infinity(hat x,z+epsilon t)mu(t)dS_t
 =-4pi epsilon U0 G_D^infinity(hat x,z)
   +16pi^2 epsilon^2 c_D(z)U0 G_D^infinity(hat x,z)+O_C^m(epsilon^3).             (5)

The term from the first derivative of G_D^infinity and mu0 vanishes by integral t=0. The O(epsilon^2) density remainder and second Taylor remainders give O(epsilon^3) after the outer epsilon. They are uniform in every fixed angular C^m norm on compact center sets. Substitute(1) into(5) to prove(A), including beta=4pi c_D. All multiple scattering between D and the new ball is in G_D and the inverse(2).



# Appendix F: complete fixed-domain carrying proof

## 2. Actual analytic dependence for a fixed smooth obstacle

Here are the outgoing and variational foundations needed for differentiating the ACTUAL fields. Let R enclose the closure of a fixed obstacle D with positive distance, set X=B_R minus closure(D), and let V be the H1(X) functions with zero trace on the whole inner boundary. For the empty obstacle use V=H1(B_R). Smooth boundary charts and the one-dimensional trace inequality give the bounded trace V->H^(1/2)(S_R). Compactness H1(X)->L2(X) follows by a finite smooth-chart extension to a fixed cube and truncating the cube Fourier modes: the squared high-frequency L2 norm is bounded by M^-2 times the H1 norm squared. The same Fourier construction on the sphere gives its trace spaces. A local extension is obtained by flattening a boundary graph, reflecting across the flat face and multiplying by a finite partition of unity; bounded first chart derivatives preserve H1. Thus these compactness assertions do not assume compactness of a family of moving geometries.

The nonnegative reference form
 a_0(v,v)=integral_X |grad v|^2+sum_lm (l+1)/R |gamma v_lm|^2
is equivalent to the H1(X) norm. For its lower bound, otherwise normalized v_n would have gradients and outer traces tending0. Compactness gives an L2 limit constant on X and with zero outer trace, hence zero, a contradiction. X is connected: a path in the connected full exterior can have its excursions outside B_R replaced by arcs in the obstacle-free spherical collar. The usual upper trace bound gives the other inequality. This also covers the empty obstacle.

For completeness the full radial outgoing operator, including low modes, is as follows. For l>=0,
 h_l(z)=exp(iz) sum_{j=0}^l i^(j-l-1)(l+j)!/[2^j j!(l-j)!] z^(-j-1).
It is obtained by substituting an outgoing finite inverse-power ansatz into
 h''+2h'/z+[1-l(l+1)/z^2]h=0;
the leading coefficient is (-i)^(l+1), and the recursion fixes every coefficient. Equivalently
 h_l(z)=-i(2l-1)!! z^(-l-1)exp(iz) B_l(z),
 B_l(z)=sum_{m=0}^l (-iz)^m/m! product_{h=0}^{m-1} 2(l-h)/(2l-h),
where (-1)!!=1 and B_0=1. For a fixed complex disk |z|<=M the products are in[0,1]. Their difference from1 is at most m(m-1)/(2l) for m<=l, by 1-product(1-a_h)<=sum a_h and 2l-h>=l. For m>l the missing coefficient is bounded by m^2/l. Summing m^2 M^m/m! shows
 B_l(z)=exp(-iz)+O_M(1/l).
Cauchy's integral formula on the disk of radius M+1 gives this estimate for every fixed number of derivatives on |z|<=M as well. In particular B_l'/B_l=-i+O_M(1/l) for all sufficiently large l.

For positive real lambda the outgoing h_l(lambda R) never vanishes. One can either use the positive amplitude identity proved in section5 or the following Wronskian: the real and imaginary parts j_l,y_l have j_l y_l'-j_l' y_l=1/z^2, fixed from l=0 and preserved by the radial recursion. Consequently they cannot vanish together. Near any fixed k>0, finitely many low denominators therefore remain nonzero on a common complex neighborhood, while the preceding B_l estimate handles every higher mode. The exterior outgoing DtN is the analytic diagonal operator
 T_lambda,l=lambda h_l'(lambda R)/h_l(lambda R)
     =-(l+1)/R+lambda[i+B_l'(lambda R)/B_l(lambda R)].
It is bounded H^(1/2)->H^(-1/2), analytic in that operator norm near k, and T_lambda-T_0 has entries O(1/l) at large l. It is compact between these trace spaces, because its tail operator norm is bounded by a constant times (l+1)^-2. No small-frequency assumption is made.

The form on V
 a_lambda(v,w)=integral_X(grad v dot grad conjugate(w)-lambda^2 v conjugate(w))
                  -<T_lambda gamma v,gamma w>
is an analytic compact perturbation of the coercive form a_0. Identifying V with its dual by a_0, this is I plus a compact operator. The elementary Fredholm alternative for such an operator follows, for example, by contradiction on the orthogonal complement of its finite-dimensional kernel: an approximate null sequence has a convergent subsequence because its compact image converges; its range is closed, and applying the same fact to its adjoint gives the range orthogonal complement. Finite-rank approximation gives index zero, stable under norm-small changes from I plus finite-rank operators.

At real k the kernel is zero. Extend a homogeneous solution by its full outgoing harmonic series outside S_R. Its imaginary Green identity on X gives Im<T_k gamma v,gamma v>=0, whereas
 Im T_k,l=1/[k R^2 |h_l(kR)|^2]>0.
Every outer trace coefficient is therefore zero; the solution is zero in the collar and then in the connected exterior. Unique continuation here follows from interior analyticity of the constant-coefficient Helmholtz equation: exp(kt)v(x) is harmonic in one extra real variable, and harmonic mean-value derivative estimates imply analyticity. Thus a_k is invertible. The inverse near k is analytic by the ordinary Neumann series for a_k^-1(a_lambda-a_k), not by a hypothetical uniform global resolvent bound.

The total solution is precisely the solution in V to
 a_lambda(U_lambda,w)=<partial_r p_lambda-T_lambda p_lambda,gamma w>.
It is analytic in H1(X), has zero whole inner trace, and U_lambda-p_lambda satisfies the exact outgoing boundary relation on S_R. Smoothness up to the fixed inner boundary, and analytic dependence in each fixed Sobolev order locally there, follow by local elliptic estimates. To spell out the needed mechanism: in flattened smooth charts the Dirichlet trace is homogeneous; testing tangential difference quotients of a cutoff solution gives one extra tangential derivative and the elliptic equation gives the second normal derivative. Iteration, with the fixed chart coefficients and parameter in a compact neighborhood, bounds H^(m+2) on smaller charts by the H^m forcing and H1 solution. Interior charts use the same cutoff Fourier estimate. Apply these estimates also to each parameter-difference equation, or to the analytic H1 Cauchy integral, to obtain the asserted derivative convergence. No chart degeneration or moving-boundary estimate is being claimed.

All harmonic series used here are the genuine outgoing fields. The reciprocal of h_l(lambda R) decays factorially at fixed R, uniformly near real k, by the B_l bound. Hence a trace in H^(1/2) gives an absolutely convergent far-field series with every angular derivative; the finite outgoing radial polynomials give the asymptotic expansion and its derivatives. Equivalently the same expansion follows by Green representation with smooth Cauchy data on a larger sphere. This proves that F_D(lambda) is analytic into C^m(S^2) for every fixed m, and in particular L2. It also proves the Rellich implication used below: an outgoing field with zero full far field has all its harmonic coefficients zero outside a sphere, and then is zero in its connected domain.




Use AGENTS.md to verify the above proof for the statement.