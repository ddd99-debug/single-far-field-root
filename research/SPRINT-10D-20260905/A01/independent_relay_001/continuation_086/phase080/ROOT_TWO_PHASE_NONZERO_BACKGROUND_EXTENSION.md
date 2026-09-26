# Root extension: actual nonempty retained background and nonzero outgoing scatter

AUTHOR_RESEARCH, not independently accepted. This extends ROOT_TWO_PHASE_TORUS_DIAGNOSTIC.md, whose exact Bessel sign certificate and complete meridian proof are dependencies. It still changes incidence; NEVER an original unit-plane counterpair. It attacks an incidence-independent static exclusion even if that exclusion insists on two independent phases, actual nonempty retained background and a nonzero outgoing response.

Fix one finite eps in the torus construction interval, also eps<2/3. Let

 W(x)=exp(i phi)[-J_1(a rho)cos(bz)+eps J_1(k rho)]
      =(x+iy) f(rho,z),
 a=2k/3, b=sqrt(5)k/3,
 f= -J_1(a rho)cos(bz)/rho+eps J_1(k rho)/rho.

f is an entire real Cartesian analytic function of rho^2,z; f(0,0)=-c with c=k(1/3-eps/2)>0. Put spherical t=k r, Y(theta)=theta_1+i theta_2, and use spherical j_1,y_1,h_1=j_1+i y_1 (NOT cylindrical J_1). For a small positive parameter eta define

 U_eta(x)=W(x)-eta y_1(kr)Y(theta), x!=0.

Its meridian factor remains REAL: U_eta=exp(i phi)[F_eps(rho,z)-eta(rho/r)y_1(kr)]. It solves Helmholtz outside the origin. Since -eta y_1= i eta h_1-i eta j_1,

 incident v_eta=W-i eta j_1(kr)Y(theta) is ENTIRE,
 scattered s_eta=i eta h_1(kr)Y(theta) is outgoing and NONZERO.

The entire incident field is exactly specified before selecting the obstacles. W has the three singular latitude-circle measures described earlier; the added j_1Y has a smooth spherical-harmonic angular density. The singular circle measure is therefore not canceled. This is one fixed incidence for both diagnostic obstacles, with no independent wall loading or extra point source in actual fluid. The outgoing multipole singularity will be INSIDE their common material.

There cannot be a second L2 angular density representing the SAME entire incidence: equality of two Herglotz transforms on an open set extends to all space by analytic continuation, and their derivatives at0 give every polynomial moment of the difference finite measure as zero. Polynomials restricted to S2 are uniformly dense in continuous functions (or use complete spherical harmonics and uniform polynomial approximation). Thus the difference measure is zero. Since an L2 density gives an absolutely continuous finite measure and the displayed three nonzero circle measures are singular, equality is impossible. This proves a genuine failure of automatic angular regularity, not merely a choice of a singular representation for an otherwise smooth angular input.

## Inner complete physical wall enclosing the singularity

The scalar factor of x+iy is

 H_eta(x)=f(rho,z)-eta y_1(kr)/r.

The elementary exact formula y_1(t)=-cos(t)/t^2-sin(t)/t yields

 y_1(kr)/r=-1/(k^2 r^3)-1/(2r)+O(r)

with differentiated convergent expansions on positive small r. Parameterize eta=c k^2 R^3, R>0. On r=Rs, theta in S2, for s in a fixed compact neighborhood of1,

 H_eta(Rs theta)/c = -1+s^-3+O(R^2),

uniformly with every prescribed finite derivative in s,theta. This uses f(Rs theta)=-c+O(R^2), its even analytic Cartesian expansion, and eta/r=O(R^2). The rescaled expression extends real analytically to R=0 (after the displayed cancellation) and its s derivative at R=0,s=1 is -3. The compact-parameter implicit-function theorem supplies an analytic radial graph s_R(theta)=1+O(R^2), positive for all sufficiently small finite R. Set

 C_R={r<R s_R(theta)}.

This is a bounded open analytic star-shaped ball-like obstacle with complete smooth boundary, containing the origin, and U_eta=0 on its whole boundary. At axial poles x+iy=0 also; no nonvanishing-normal-derivative assumption is needed there. Its exterior is connected. The origin's auxiliary outgoing singularity lies strictly inside C_R, never in an evaluated fluid domain.

## Complete toroidal wall persists in the SAME actual field

The previously constructed torus has a compact regular analytic meridian boundary Gamma_eps, positive rho and positive distance from0. On a fixed tubular neighborhood of that curve, -eta(rho/r)y_1(kr) is a real analytic perturbation of size O(eta) in every fixed C^m norm. The original normal derivative of F_eps is bounded away from0 by compactness. Using the curve's signed normal coordinate n, the implicit-function theorem gives a single analytic normal displacement n_eta(s)=O(eta) on the entire compact curve; local charts agree by uniqueness. Its closed normal graph Gamma_(eps,eta) is embedded for small eta and bounds a disk Q_(eps,eta). The perturbed meridian factor is positive inside: it is strictly monotone across the entire thin collar with the old inward sign, while on a compact inner core the old positive minimum dominates the perturbation. This also rules out an unrecorded interior zero.

Rotate that meridian disk about the z axis to obtain T_(eps,eta). It is a finite smooth solid torus, separated from C_R for small finite R, with connected exterior. The total U_eta has complete zero trace on its boundary and two independent real phases inside (positive real meridian factor times exp(i phi)). A small ambient diffeomorphism supported in disjoint collars identifies the union C_R plus T_(eps,eta) with a small centered ball plus the original solid torus, whose complement is connected by the elementary meridian-plane picture. Hence the union also has connected exterior; no channel-closing limit is used.

## Exact actual two-obstacle scattering and one-active form

Take

 D_1=C_R,    D_2=C_R union T_(eps,eta).

These are distinct admissible smooth obstacles with all components and separation checked at fixed positive R,eps. On EACH entire actual exterior, U_eta=v_eta+s_eta solves Helmholtz, vanishes on every actual material wall and has outgoing scattered part s_eta. Ordinary exterior Dirichlet uniqueness therefore identifies it as the actual response for that obstacle to the SAME entire incidence v_eta. The full complex far fields agree exactly and are nonzero: since h_1(kr)=-exp(ikr)/(kr)+O(r^-2),

 f_1(theta)=f_2(theta)=-(i eta/k)Y(theta).

The retained common material C_R is nonempty and its actual response has NOT been removed. The active filled component is K=closure(T_(eps,eta)); A_1 is empty in K, A_2=T_(eps,eta). The true defect is int K for D_1. The restrictions U_eta and conjugate(U_eta) are independent full Dirichlet eigenfunctions there. The compact difference of the two own-solid zero extensions carries the actual full toroidal wall source; it is not a homogeneous source-free extension on all space. Outer Cauchy equality is the complete relation with forcing (partial_r-Lambda_out)v_eta, and every angular mode of that relation is retained.

More explicitly w=-U_eta 1_T after own-solid zero extension, so (Delta+k^2)w=(partial_nu_T U_eta)dS_(partial T), with nu_T pointing from T to its exterior. The common-wall sources cancel because both are the same actual U_eta near C_R. The toroidal source is not zero: rho is positive on T and the real meridian normal derivative never vanishes on its regular wall. Its automatic entire-Helmholtz moments vanish; this is no contradiction. By full rotation invariance, the real/imaginary Gram matrix in T is a positive scalar times the identity, so the two-phase independence is quantitative at each fixed finite parameter and not obtained by vanishing the smaller Gram eigenvalue.

There are no hidden common-fluid components in this diagnostic; that is an actual checked feature, not removal of such components from the general problem. q on each wall is the derivative of the displayed actual field; no free density choice is involved. This example refutes an INCIDENCE-INDEPENDENT assertion that these full static structural/physical conditions alone exclude a pair. It does not refute any proof using a property special to the original single plane.

## Exact original-return failure

Both W and Y vanish on the full far z axis, so U_eta does too. It cannot equal a coefficient-one plane plus an outgoing field there. If an actual original-plane total field on a connected exterior agreed with this complete germ on any open set, unique continuation on the shared connected exterior component leading to infinity would make it agree on the far axis and contradict |p|=1 and s=O(1/r). For the particular nested physical domains here that connectivity is established above. Thus this complete diagnostic is NOT a synthesizable original-plane germ, nor a near-root or exact counterpair for the Goal. Its static countertest effect is to demand genuinely incident-specific two-field information in the next argument.

No further original exclusion, exact multiplicity of the torus, uniform Newton inverse, or endpoint approximation is claimed. The geometric perturbations construct this auxiliary diagnostic at finite parameters; they are not an asserted deformation path for arbitrary original ambiguities.
