# Complete scoped SC finite-cap proof plus separate limit L

The first theorem is a finite physical obstruction. The second is a separately derived full-response estimate for a precisely specified limit. Neither is the full original SC/CB target.

# SC author proof: true cap walls obstruct exact capped-ring matching

This is a complete candidate proof of the finite-cap theorem (items 1--4)
in STATEMENT.md. It is self-contained as a cap candidate and does NOT depend
on SLIT_LIMIT.md. The separate shrinking-slot convergence addendum is proved
in that file and can be reviewed or omitted independently.
It has not been submitted by this author to a verifier; the lead owns that gate.
It does not assert a solution of the full T001 targets.

## 1. Geometric definitions

Work in an orthonormal frame (e1,e2,d); write cylindrical coordinates
(rho,phi,z) about the fixed d-axis. Then the ORIGINAL incident field is
p=exp(ikz), with coefficient one. Fix

    A>h>h0>0, sigma>0, sigma<ell<pi A,
    E(t)=0 (t<=0), E(t)=exp(-1/t) (t>0),
    psi_ell(s)=E((|s|-ell+sigma)/sigma)/E(1),
    chi(q)=E((q-h0²)/(h²-h0²))/E(1),
    F_ell(s,u,v)=psi_ell(s)+chi(u²+v²).

Set K_ell={F_ell<1} and
X(s,u,v)=((A+u)cos(s/A),(A+u)sin(s/A),v).
The physical material is D_ell=X(K_ell).

All coordinates and lengths here are physical. In particular k has not been
changed after choosing a material. A final rotation of this coordinate frame
merely expresses exp(ikz)=exp(ik d.x).

### Lemma 1 (smooth positive geometry, full walls, and topology)

D_ell is a bounded C∞ one-sided domain, diffeomorphic to an open 3-ball,
and its whole boundary is connected. Its exterior is connected. If
sigma<ell2<ell1<pi A, then D_ell2 is contained in D_ell1 and the two are distinct.

#### Proof

E is C∞ on R and strictly increasing where positive. Because ell-sigma>0,
psi is identically zero near s=0, so the apparent absolute-value issue is absent.

F<1 implies |s|<ell and u²+v²<h². At a point of F=1 at least one of psi,chi
is positive. Its derivative in |s| or u²+v² is then strictly positive.
Consequently grad F is nonzero on F=1. This proves smoothness and the
one-sided condition for K_ell. It contains
[-ell+sigma,ell-sigma] x {u²+v²<h0²} in its interior except for the immaterial
choice of closed endpoints in the first factor.

Every ray from the origin meets F=1 exactly once: F is nondecreasing along a
ray, strictly increasing whenever positive, and eventually exceeds one.
Moreover

    (s,u,v).grad F = s psi'_ell(s)+2(u²+v²)chi'(u²+v²)>0

on F=1. The radius of this intersection is therefore a positive smooth
function of the ray direction. Thus K_ell has a smooth radial sphere boundary.

For completeness this gives an actual ball diffeomorphism, not merely H1=0.
Let R(omega) be that radius and take c<min R. Choose a smooth nondecreasing
eta:[0,1]->[0,1] equal to zero near zero and one near one. The map

    t omega -> t[c+eta(t)(R(omega)-c)] omega

is smooth at zero (linear there), has strictly positive radial derivative,
and is a diffeomorphism from the closed unit ball onto closure(K_ell).
Its interior map and radial contraction prove pi1(K_ell)=0.

The bending map X has nonzero Jacobian because its orthogonal coordinate
scale factors are ((A+u)/A,1,1), and A+u>A-h>0. It is injective on a
neighborhood of closure(K_ell): the angular interval (-ell/A,ell/A) has
length less than 2pi and is strictly inside (-pi,pi).
It follows that D_ell is a smooth embedded ball. This directly proves
pi1(D_ell)=0 without inferring it from homology or from its picture.

Here is also a direct exterior-connectivity check. At a fixed phi with
|A phi|<ell, the material cross-section in the meridian half-plane is a disk
centered at (rho,z)=(A,0), of a radius between h0 and h; at the endpoint it is
the cap disk. Outside that disk one can increase distance from (A,0) along a
meridian ray until either reaching the axis or reaching distance >h. Both
routes stay outside the material. The axis and the region sufficiently high
above |z|=h connect to infinity. In the open angular gap the entire meridian
half-plane is empty of material, so one can go vertically to infinity.
These paths also treat points outside the cap disk in an endpoint plane.
Thus every exterior point reaches the same unbounded region.

For ell1>ell2, psi_ell1<=psi_ell2 pointwise, hence K_ell2 subset K_ell1.
The same injective X gives nesting of materials. At u=v=0, every
|s|<ell1 is material for ell1, whereas |s|>ell2 is outside the shorter closure,
so they are distinct. No limiting length was used. QED.

### The complete wall partition

Write ell0=ell-sigma and r_perp=sqrt(u²+v²). Apart from common boundary curves
of surface measure zero, the entire wall consists of:

- Side S: |s|<ell0, r_perp=h.
- Two genuine cap disks C_+ and C_-: s=+ell or -ell, r_perp<h0.
- Two rounded rims R_+, R_-: ell0<|s|<ell and h0<r_perp<h,
  with psi_ell(s)+chi(r_perp²)=1.

There is no corner at their meeting circles: E is flat to every order at zero,
and the implicit gradient remains nonzero. These are flat-centered caps with
smooth rounded rims, not a polyhedral or zero-thickness construction.

An unnormalized physical outward normal on the wall is

    N = [A/(A+u)] psi'_ell(s) e_phi
        +2 chi'(u²+v²)(u e_rho+v e_z),

and n=N/|N|. On C_+ it is +e_phi; on C_- it is -e_phi.
In particular p has zero normal derivative on those disks, while its
Dirichlet trace is the nonzero function exp(ikv).

The meridional cap planes contain the d-axis, but the cap disks themselves
lie at rho>=A-h0>0. No polar-coordinate singularity occurs on a cap.

## 2. The complete original-plane response

This section gives an exact operator definition of the entire response.
It does not assert that an unevaluated inverse supplies a matching root.
The strict obstruction is proved below from this genuine physical solution.

Let Gamma=boundary(D_ell), Phi_k(x,y)=exp(ik|x-y|)/(4pi|x-y|), and choose
eta=k>0. For a surface density mu define

    S mu(x)=integral_Gamma Phi_k(x,y) mu(y) dS_y,
    D mu(x)=integral_Gamma partial_{n_y}Phi_k(x,y) mu(y) dS_y.

With the outward MATERIAL normal, the exterior trace of D is (1/2 I+K).
Let V denote the boundary single-layer operator. Solve on the entire surface

    A_ell mu := (1/2 I+K-i eta V)mu = -exp(ikz).                 (2.1)

Then

    s_ell(x)=(D-i eta S)mu(x),  U_ell=p+s_ell, x in G_ell,       (2.2)
    f_ell(theta)=integral_Gamma
      [-ik theta.n_y-i eta] exp(-ik theta.y)mu(y)dS_y.           (2.3)

The normalization in (2.3) is exactly the project's 1/(4pi r) convention.

Equation (2.1) can equivalently be written as the five-by-five WALL BLOCK
system indexed by S,C_+,C_-,R_+,R_-:

    (1/2)mu_b(x)
      +sum_c integral_{Gamma_c}
          [partial_{n_y}Phi_k(x,y)-i eta Phi_k(x,y)]mu_c(y)dS_y
      =-exp(ikz_x), x in Gamma_b,                              (2.4)

with the usual principal-value interpretation of the self double-layer term.
There is a function on each wall, not a single assigned phase or density.
The same original plane forces every block. In particular neither cap block
nor either rounded-rim block can be dropped.

### Lemma 2 (the inverse in (2.1) is the physical inverse)

For this fixed smooth bounded material, (2.1) has a unique solution in the
usual smooth-surface Hölder/Sobolev setting, and (2.2) is the whole-exterior
outgoing Dirichlet solution for the coefficient-one p. There is no restriction
excluding an interior Dirichlet eigenfrequency.

#### Proof and dependencies

The standard jump formulas for the above explicitly signed potentials are

    gamma^+D-gamma^-D=I,
    partial_n^+S-partial_n^-S=-I,

with continuous trace of S and continuous normal trace of D. They follow by
isolating the Laplace singular kernel near a smooth surface; the remaining
Helmholtz kernel is less singular. On a C∞ compact surface the operators K,V
have order -1, so A is Fredholm of index zero as a compact perturbation of
(1/2)I, for example on C^{0,alpha}, 0<alpha<1.

If A mu=0, w=(D-i eta S)mu has zero exterior Dirichlet trace. Exterior
uniqueness gives w=0 outside. Its interior trace is -mu and its interior
normal derivative is -i eta mu=i eta w^-. Green's identity in the bounded
interior gives

    Im integral_Gamma conjugate(w^-) partial_n w^- dS
       =eta integral_Gamma |w^-|²dS=0.

Thus both interior Cauchy traces are zero. Extension by zero across a smooth
boundary, locally in distributions, and unique continuation imply w^-=0,
so mu=0. Index zero gives invertibility. This proof uses an interior
impedance relation, not an interior Dirichlet inverse at resonance.

For reference, exterior uniqueness itself follows by Green's imaginary-flux
identity and the outgoing spherical expansion outside a containing sphere:
zero boundary data imply zero far-field norm; orthogonality of all spherical
harmonics gives zero outgoing coefficients, hence zero outside that sphere;
unique continuation on the connected exterior gives zero throughout.
The same expansion proves Rellich's implication used later.

The unique density for the smooth forcing is smooth by the regularity of
the second-kind equation. The potentials solve Helmholtz away from the
entire surface and are outgoing. Their exterior trace equals -p by (2.1),
on every side, rim and cap. Therefore (2.2) is the physical solution. QED.

### Every angular order, explicitly

Let t=cos(theta_polar), q=sqrt(1-t²), and expand the observation azimuth:

    f_ell(t,varphi)=sum_{m in Z} F_m(t) exp(im varphi),
    F_m(t)=(1/(2pi)) integral_0^{2pi}
                    f_ell(t,varphi)exp(-im varphi)dvarphi.

For a source point y=(rho,phi,z), set

    B_m(y,t)=(-i)^m exp(-im phi-iktz) J_m(k rho q).

Fourier integration of exp(-ik theta.y) gives B_m (the Jacobi–Anger identity,
equivalently the defining Fourier integral for integer-order J_m). Therefore

    F_m(t)=integral_Gamma [partial_n B_m(y,t)-i eta B_m(y,t)]
                                      mu(y)dS_y,  m in Z.      (2.5)

Writing n=n_rho e_rho+n_phi e_phi+n_z e_z makes this completely explicit:

    F_m(t)=integral_Gamma (-i)^m exp(-im phi-iktz)
      {kq n_rho J'_m(k rho q)
        -i[m n_phi/rho+kt n_z+eta]J_m(k rho q)}
      mu(y)dS_y.                                              (2.6)

All five wall pieces occur in this integral. On C_+ and C_- the cap factor
is respectively -i[m/rho+eta]J_m and -i[-m/rho+eta]J_m, multiplied by
the corresponding phase and actual coupled density. Formula (2.1), not an
assigned cap amplitude, fixes that density. The boundary geometry is not
rotation invariant, so its full boundary operator is not a diagonal m-block
operator.

No finite angular projection has entered (2.1)--(2.6). At a containing sphere
the usual spherical expansion also retains all degrees l>=|m|. Far-field
smoothness permits any fixed number of angular derivatives and Parseval
identities below.

## 3. Local Cauchy and reflection facts with their exact domains

We use the following elementary Cauchy uniqueness fact. A Helmholtz solution
with zero Dirichlet and normal traces on an open flat patch is zero locally
on its fluid side. To see this, extend it by zero through that patch in a
small ball. The two zero traces eliminate both possible surface-distribution
terms in (Delta+k²) of the extension. Elliptic regularity makes the extension
a classical solution, and the constant-coefficient Helmholtz equation has
real-analytic interior solutions. The extension vanishes on an open half-ball,
so is zero in the ball. Analytic continuation along a connected fluid domain
then gives zero everywhere in that domain.

Similarly a smooth Dirichlet solution admits a smooth local odd reflection
through a flat boundary patch: its value is zero and its reflected normal
derivative agrees, so the odd extension is a distributional Helmholtz solution
without a surface term and hence is analytic. This justifies all arbitrarily
high cap derivatives used in the next section.

Relevant checked public background:
paper_id=Hu_Liu_WIAS_1952_2014,
title="Unique determination of balls and polyhedral scatterers with a single
point source wave", Guanghui Hu and Xiaodong Liu, WIAS preprint 1952 (2014),
theorem_id=Lemma 3.1, arXiv id=not identified/not used.
The complete cited lemma is: if Omega is a connected domain symmetric about
a hyperplane Pi, Lambda=Omega intersect Pi is nonempty, and its two sides
Omega_+,Omega_- are connected, then a solution of
Delta u+k²u=0 in Omega_+ with u=0 on Lambda extends analytically into Omega_-
by u(x)=-u(R_Pi x). The source is downloaded locally and the statement and
surrounding reflection proof mechanism were read. The elementary distribution
argument above proves precisely the local instance we need; no point-source
uniqueness conclusion from that paper is used for the present plane wave.

Local files:
downloads/point_source_reflection.pdf and .txt.
Public source:
https://oa.tib.eu/renate/server/api/core/bitstreams/eebf9a8a-ee3d-4b39-b75a-f91c28124e2a/content

### Lemma 3 (a clear meridional plane cannot carry an interior zero patch)

Let D be any bounded smooth obstacle with connected exterior G, and let
U=exp(ikz)+s be its physical field. Let J be reflection in a plane Pi
containing the z-axis. Suppose an open planar disk C lies INSIDE G and
lies in the unbounded connected component H_infty of G intersect J(G).
Then U cannot vanish identically on C.

#### Proof

Assume U=0 on C. On H_infty define W(x)=U(x)+U(Jx).
Both summands are defined there and solve the same Helmholtz equation.
Because J fixes C, W=0 on C. For a fixed unit normal n of Pi, Jn=-n, so

    partial_n W(x)=partial_n U(x)+grad U(Jx).Jn=0, x in C.

Local Cauchy uniqueness followed by continuation gives W=0 in H_infty.
But J fixes the z coordinate, so at infinity

    W(x)=2 exp(ikz)+s(x)+s(Jx)=2 exp(ikz)+O(1/|x|).

Outside a sufficiently large ball this cannot vanish. This contradiction
proves the lemma. Notice that U itself was NOT assumed axisymmetric. QED.

The hypothesis that the disk lies in H_infty is essential. It is proved
geometrically for the actual pair below; it is not inferred merely from
SC topology or from connectivity of the two individual exteriors.

## 4. True cap walls force infinitely many azimuthal orders

Define the globally smooth rotation generator
L=x1 partial_{x2}-x2 partial_{x1}. Away from the axis it is partial_phi.
It commutes with Delta+k², and Lp=0 for the original plane.

For M>=0 put

    A_M(L)=product_{n=1}^M (I+L²/n²), A_0=I,
    V_M=A_M(L)U, W_M=L V_M.

V_M and W_M are well-defined local differential expressions on G_ell.
No projection of a field through material is used.

### Lemma 4 (cap trace identities)

On each open flat cap disk, V_M=0 for every M. Also
partial_n V_M=+W_M/rho on C_+ and -W_M/rho on C_-.

#### Proof

Near a cap rho>0. Cylindrical Helmholtz reads

    L²U=-T U,
    T=rho²(partial_rho²+rho^{-1}partial_rho+partial_z²+k²).

T differentiates tangentially to the cap plane and commutes with L.
Consequently L^{2j}U=(-T)^jU. Since U restricts identically to zero on
the open cap and T is a tangential differential operator there, every
L^{2j}U has zero cap trace. The local odd reflection discussed above
ensures the necessary smooth derivatives. A_M is a polynomial in L²,
so its trace is zero. Finally n=+e_phi or -e_phi on the two caps, giving
the asserted normal derivative formulas. QED.

### Lemma 5 (strict nonzero tail for every finite M)

For the actual field U_ell, ||L A_M(L)f_ell||_{L²(S²)}>0 for every M>=0.

#### Proof

W_M is outgoing: applying the rotation generator and its polynomials to an
outgoing solution preserves outgoingness, while L kills the only incident
term in V_M. Its far field is exactly L A_M(L)f_ell, since on large spheres
L is just observation-angle differentiation.

If that far field vanished, Rellich's lemma gives W_M=0 outside a containing
sphere and unique continuation gives W_M=0 on the whole connected G_ell.
Lemma 4 now gives both zero Cauchy traces of V_M on either cap. Therefore
V_M=0 in G_ell. On the other hand,

    V_M=exp(ikz)+A_M(L)s_ell=exp(ikz)+O(1/|x|)

at infinity. The coefficient of the original plane is still exactly one
because A_M(0)=1. This is impossible. QED.

Parseval converts this to the exact all-mode identity and strict inequality

    ||L A_M(L)f_ell||²
      =2pi sum_{|m|>M}
          m² [product_{n=1}^M (1-m²/n²)]²
          integral_{-1}^1 |F_m(t)|² dt
      >0.                                                     (4.1)

Thus for every M at least one |m|>M is physically present. This is stronger
than simply saying "there may be nonaxisymmetric error," and makes no
smallness or approximation premise. It is NOT a computed uniform numerical
lower bound on that tail.

### Consequence for central illumination

The ball B_{A-h}(0) is disjoint from D_ell. If the local regular field
s_ell on ANY nonempty rotationally invariant open ball about the axis had
only finitely many azimuthal orders |m|<=M, then
L A_M(L)s_ell=0 on an open set. That expression is an outgoing Helmholtz
solution on the whole exterior; unique continuation would make it zero
everywhere, contradicting Lemma 5. The same conclusion holds for U_ell
because its original p has m=0.

Adding any finite collection of regular or outgoing AXISYMMETRIC fields
cannot cancel this tail: L A_M kills those fields identically wherever
they are defined. This does not analyze a fully nonaxisymmetric central
response, which remains the new matching obligation.

## 5. Main scoped theorem: the finite capped-ring family cannot self-match

### Statement

For the exactly defined positive-parameter family D_ell of Section 1, under
the original fixed coefficient-one plane exp(ik d.x), every member is an SC
material with connected exterior. Its physical response is (2.1)--(2.6);
it has the strict infinite-azimuth property (4.1). Moreover,

    f_ell1(theta)=f_ell2(theta) for every theta in S²
          implies ell1=ell2.

There is no assumption that kA, kh, or |ell1-ell2| is small. In particular,
the two finite materials

    A=10/k, h=sigma=1/(10k), h0=1/(20k),
    ell1=5pi A/6, ell2=2pi A/3

are distinct legitimate SC materials and have different full complex far
fields for the same original unit plane.

### Proof

The topology and entire-response assertions are Lemmas 1--2, and the
infinite-mode assertion is Lemma 5. It remains to prove the injectivity.

Suppose ell1>ell2 and the two complete far fields agree. The materials are
nested by Lemma 1. Equality of the far fields and Rellich's lemma imply
U_ell1=U_ell2 on G_ell1, first outside a containing sphere and then throughout
that connected exterior. Let

    beta_j=ell_j/A,
    C={X(ell1,u,v): u²+v²<h0²}

be the positive flat cap disk of the longer material. Since beta1>beta2,
the ENTIRE meridional half-plane

    P_+={rho(cos beta1 e1+sin beta1 e2)+z d:
          rho>0, z in R}

is free of the shorter material and its closure. Thus U_ell2 is smooth in a
neighborhood of C. Approaching C from G_ell1 and using its true Dirichlet cap
condition gives U_ell2=0 on C.

Let Pi be the full meridional plane containing P_+, and J its reflection.
Every point of P_+ is fixed by J and belongs to G_ell2, hence also to
J(G_ell2). From each point of C, the vertical ray x+t d stays in P_+ and
in this common exterior, and for large t reaches the exterior of a containing
ball. Therefore C lies in its UNBOUNDED component. Lemma 3 forbids
U_ell2 from vanishing on C. This is the required contradiction.

For the explicit finite pair, the core point of azimuth 3pi/4 is strictly
inside the longer arc and strictly outside the shorter closure, so the
non-diagonal witness is not a vanishing limit. All walls, including both
rounded rims, were present in the physical solutions used in the argument.
The proof never assumed their responses were axisymmetric, discarded an
angular order, changed p, or used an interior DtN inverse. QED.

## Scope, remaining unsupported implication, and reproduction

The first unsupported implication in an attempted continuation to the full
SC target would be: "the new infinite-azimuth cap response can be absorbed by
the old axisymmetric local section and its two real controls."
Lemma 5 shows the finite-azimuth version of that assertion is false.
A complete nonaxisymmetric simultaneous matching theorem is not established.

There is no hidden numerical claim. Reproduce the argument by substituting
the explicit E,psi,chi,X formulas; checking grad F and cap normals; using
the complete combined-potential trace equation; and following the reflection
and angular-filter identities above. No scattering computation is needed.

The public reflection lemma supports the standard local argument, not the
whole-target conclusion. The earlier downloaded Stefanov–Uhlmann and Kirsch
papers concern the now-demoted near-sphere calibration and are not dependencies
of this cut-ring theorem. No C095 appendix is invoked. The three C095 section
files were read only to identify the old axisymmetric input-space interface.


---

# Removed-slot limit: full cap accounting, strong H1, and central holomorphic tails

This is part of the SC author's cut-ring candidate, not an independent review.
All notation and the complete physical operator are as in PROOF.md.

## 1. The changing geometry and the exact cap estimate

Keep A>h>h0>0 fixed. Let 0<epsilon<pi A/2 and now choose BOTH

    ell_epsilon=pi A-epsilon, sigma_epsilon=epsilon.

Write D_epsilon for the same rounded-rim, flat-cap material. It is a smooth
ball at every positive epsilon. Its full reference torus is

    T={ (rho,phi,z): (rho-A)²+z²<h² }.

The two flat cap disks keep the positive radius h0. The rounded transition
length shrinks with epsilon. This last requirement is necessary: sending the
gap to zero while keeping sigma fixed leaves a finite indentation and is not
the limit proved here.

In the straight coordinates of PROOF.md,

    psi_epsilon(s)=E(2-(pi A-|s|)/epsilon)/E(1).

For fixed |s|<pi A it decreases to zero as epsilon decreases. Therefore
D_epsilon increases as epsilon decreases, and its union is T minus the
meridional disk at azimuth pi. This disk has zero 3D Lebesgue measure.
It has positive capacity, but it is situated INSIDE the limiting material,
not added across an old fluid region.

For q=u²+v²<h² let
tau(q)=E^{-1}(E(1)[1-chi(q)]). Here 0<tau<=1, and tau=1 for q<=h0².
The material endpoint on that circular fiber is

    s_*(q)=pi A-epsilon[2-tau(q)].

Thus the fluid slit in T has angular length
2epsilon[2-tau(q)]/A, between 2epsilon/A and 4epsilon/A.
Its physical arc length is at most

    L_epsilon=4epsilon(A+h)/A.

Let U_epsilon be the ACTUAL total field for p=exp(ikz), zero-extended into
D_epsilon. On each such fluid interval its endpoint traces vanish, including
where the endpoints are on a rounded rim rather than the flat cap disk.
The one-dimensional Dirichlet Poincare inequality in physical arc length,
followed by integration over (u,v), gives the exact estimate

    ||U_epsilon||_{L²(T\D_epsilon)}
       <= [4epsilon(A+h)/(pi A)]
             ||grad U_epsilon||_{L²(T\D_epsilon)}.             (1.1)

The cylindrical volume factor rho is constant along each fiber, so it does
not change the inequality. The angular derivative term used in the right
side is |rho^{-1}partial_phi U|² and is at most the full gradient norm.
This is an all-mode estimate for the actual fluid slit. It uses both true
zero walls and does not replace them by a screen or ignore cap densities.

## 2. A fixed-domain variational formulation with the exact outgoing boundary

Choose B>A+h+1/k, and put H=H¹(B_B). Total fields are zero-extended into their
own material. Define the closed subspaces

    V_epsilon={v in H: v=0 a.e. on D_epsilon},
    V_T={v in H: v=0 a.e. on T}.

For the smooth domains these are exactly the zero-trace energy spaces on
the material boundary, with no condition imposed on the outer sphere.

Let Lambda_k be the outgoing Dirichlet-to-Neumann map at |x|=B, using the
radial outward normal. In an orthonormal spherical-harmonic basis it is

    Lambda_k Y_lm =
       k h_l^(1)'(kB)/h_l^(1)(kB) Y_lm, all l>=0, |m|<=l.
    Lambda_0 Y_lm=-(l+1)/B Y_lm.                               (2.1)

All positive real k are allowed: h_l^(1)=j_l+i y_l has no positive real
zero, by the Wronskian of j_l,y_l. The fixed-argument large-l formula is

    k h_l^(1)'(kB)/h_l^(1)(kB)
       =-(l+1)/B+O(1/(l+1)).

For example it follows by differentiating the dominant fixed-argument
expansion
h_l^(1)(z)=-i(2l-1)!! z^{-l-1}
[1+z²/(2(2l-1))+O(l^-2)], with the exponentially smaller j_l term included
in the error for fixed positive z. Thus Lambda_k-Lambda_0 is compact from
H^{1/2}(S_B) to H^{-1/2}(S_B): truncating its harmonic multiplier has operator
norm tending to zero. This exact spherical DtN formula and its compactness
argument are also in the proof of Kirsch 1993, Theorem 2.1, equation (2.7)
and its following paragraph (paper_id=Kirsch_1993_domain_derivative;
arXiv id not used). The paper was downloaded and the full proof read.
No shape-derivative conclusion is required here.

On the FIXED H define

    a(u,v)=integral_{B_B}(grad u.grad conjugate(v)-k²u conjugate(v))
                 -<Lambda_k gamma u,gamma v>,
    g(v)=<partial_n p-Lambda_k gamma p,gamma v>.                (2.2)

For every epsilon, and for T, the actual total field satisfies

    a(U_epsilon,v)=g(v) for every v in V_epsilon.               (2.3)

There is no artificial port across material. The outer sphere is wholly fluid
and its exact outgoing map is available at every k. The original plane appears
in g, rather than being replaced by zero. Equation (2.3) is equivalent to the
full PDE and radiation condition by exterior spherical continuation.

## 3. Exact convergence of the energy spaces

If epsilon_n->0 and v_n in V_epsilon_n converges weakly in H to v, then for
each delta>0, eventually D_epsilon_n contains D_delta. Hence v=0 a.e. in every
D_delta, and therefore v=0 a.e. in their union. The missing disk is null in
volume, so v=0 a.e. in all of T. Thus v belongs to V_T.

Conversely every v in V_T belongs to every V_epsilon, so the constant
sequence is an exact strong recovery sequence.

These two statements prove the required Mosco convergence directly in the
zero-extended Dirichlet energy space. No result about varying Neumann spaces
is substituted for it. In particular the omitted meridional disk cannot
support a surviving H¹ fluid mode: an H¹ function that is zero a.e. throughout
the open torus is the zero H¹ class there, including its interior traces.

## 4. Uniform solvability and STRONG H1 convergence

Decompose a=a_0+b where

    a_0(u,v)=integral(grad u.grad conjugate(v)+u conjugate(v))
                   -<Lambda_0 gamma u,gamma v>,
    b(u,v)=-(k²+1)integral u conjugate(v)
                   -<(Lambda_k-Lambda_0)gamma u,gamma v>.

a_0 is Hermitian and coercive on H, with a_0(u,u)>=||u||_{H¹}².
b defines a compact operator H->H*: the volume term uses Rellich compact
embedding on the fixed ball, and the boundary term uses the compact
multiplier just established. These constants do NOT use uniform curvature
or uniform Lipschitz charts at the shrinking cap rims.

The restricted form on V_T has zero kernel: its homogeneous solution extends
by Lambda_k to an outgoing exterior solution with zero torus trace; exterior
Dirichlet uniqueness makes it zero. The same holds at every positive epsilon.
Each restriction is coercive plus compact, hence Fredholm of index zero.

We prove uniform inverse bounds as epsilon->0. Otherwise there would be
epsilon_n->0 and v_n in V_epsilon_n with ||v_n||_H=1 but

    sup_{w in V_epsilon_n, ||w||_H=1}|a(v_n,w)| -> 0.

Take a weakly convergent subsequence v_n->v. Section 3 gives v in V_T.
Every w in V_T belongs to V_epsilon_n, so a(v,w)=0 for every such w.
Torus uniqueness yields v=0. Compactness of b gives b(v_n,v_n)->0, and the
displayed small residual gives a(v_n,v_n)->0. Consequently a_0(v_n,v_n)->0,
contradicting ||v_n||=1. This proves the uniform bound.

Therefore the physical U_epsilon in (2.3) are uniformly bounded in H.
Every weak limit is U_T by Section 3, testing with V_T, and uniqueness.
For strong convergence put w_epsilon=U_epsilon-U_T. Since V_T is contained
in V_epsilon, w_epsilon belongs to V_epsilon. It converges weakly to zero, and

    a(w_epsilon,w_epsilon)
       =g(w_epsilon)-a(U_T,w_epsilon) -> 0.

Also b(w_epsilon,w_epsilon)->0 by compactness. Coercivity of a_0 then proves

    || zero_extension(U_epsilon)-zero_extension(U_T) ||
                                     _{H¹(B_B)} -> 0.         (4.1)

This includes the slit-gradient energy: the zero extension of U_T vanishes
inside T, so the energy of U_epsilon in the entire slit tends to zero.
Equation (1.1) additionally gives an O(epsilon) bound for its L² norm from
the uniform H¹ bound. No quantitative H¹ convergence rate is asserted.

The proof works on any larger containing ball; outgoing continuation outside
it gives the usual H¹_local convergence on all bounded regions.
On a fixed exterior sphere, the scattered-field difference has Dirichlet
coefficients g_lm tending to zero in H^{1/2}. Its far-field coefficients are

    (f_epsilon-f_T)_lm =
       (4pi/k)(-i)^{l+1} g_lm/h_l^(1)(kB).

The factorial fixed-argument decay of 1/h_l^(1)(kB) shows convergence of the
complete far fields in every fixed C^j(S²) norm. All l,m are included.

## 5. Central holomorphic convergence and complete Taylor tails

Fix b<A-h and take a thin fixed annulus around the real sphere S_b that is
still disjoint from T. Let v_epsilon=s_epsilon-s_T. Equation (4.1) and
interior elliptic estimates give convergence to zero of both Cauchy traces
of v_epsilon on S_b, in particular in L².

For a complex vector z with Hermitian norm |z|<=L<b/4 and real |y|=b,

    |(z-y).(z-y)-b²| <= 2bL+L² < b².

The dot product here is BILINEAR. Thus one common square-root branch,
positive on the real sphere-center value, defines the holomorphic kernels
Phi_k(z,y) and partial_{n_y}Phi_k(z,y) throughout this complex ball,
uniformly in y. Green's formula gives

    v_epsilon(z)=integral_{S_b}
       [Phi_k(z,y) partial_n v_epsilon(y)
          -partial_{n_y}Phi_k(z,y) v_epsilon(y)]dS_y.

Consequently, with a fixed constant independent of epsilon,

    sup_{|z|<=L}|v_epsilon(z)|
       <= C_{k,b,L}(||v_epsilon||_{L²(S_b)}
                       +||partial_n v_epsilon||_{L²(S_b)})
       ->0.                                                   (5.1)

Cauchy estimates give every fixed derivative on a smaller complex compact.
This is actual holomorphic central control, not only real-axis or finite-mode
agreement.

For a fully explicit coefficient norm, choose 0<r1<r2 with sqrt(3)r2<L,
and write v_epsilon(z)=sum_{alpha in N³} c_{alpha,epsilon} z^alpha.
Put M_epsilon=sup_{|z_j|<=r2}|v_epsilon(z)| and q=r1/r2. Then

    |c_{alpha,epsilon}| <= M_epsilon r2^{-|alpha|},
    sum_alpha |c_{alpha,epsilon}| r1^{|alpha|}
                    <= M_epsilon/(1-q)^3 ->0.                 (5.2)

For any q<q'<1, the COMPLETE tail obeys

    sum_{|alpha|>N}|c_{alpha,epsilon}|r1^{|alpha|}
       <= M_epsilon (q/q')^{N+1}/(1-q')^3.                    (5.3)

The multinomial count at total degree n is binomial(n+2,2); summing its
generating series proves these inequalities. Cartesian coefficients include
every azimuthal and polar mode; no m=0 restriction is hidden in this norm.

Because the full torus is axisymmetric and the incidence is axial, its
physical field is axisymmetric by exterior uniqueness. Thus (5.1)--(5.3)
also show that all nonaxisymmetric response tends to zero in these norms.
They do NOT make it exactly zero at any finite epsilon, as PROOF.md proves.

## 6. Fixed finite devices and genuine local-load feedback

The space proof applies unchanged to any fixed finite disjoint union of
such tori with simultaneous cuts, because the cut materials increase to the
torus union except for finitely many null-volume meridional disks.
All multiple scattering interactions remain in the one physical variational
problem. Each cut component is a ball; their disjoint union is NOT claimed
to be a connected SC material. Adding connections is a separate obligation.

There is also a useful fixed-geometry load extension. Let q solve Helmholtz
in a fixed open neighborhood of the reference torus (or the torus union).
Choose a smooth compactly supported cutoff chi_0 equal to one near that
material and supported inside that neighborhood. If s_epsilon[q] is the
outgoing correction with trace -q on all cut walls, then

    Z_epsilon=s_epsilon[q]+chi_0 q

has zero trace on all walls and satisfies on the fixed ball

    (Delta+k²)Z_epsilon=(Delta+k²)(chi_0 q),

with exact homogeneous outgoing condition at the outer sphere. The volume
forcing is supported away from all materials and is fixed for each q.
The same variational proof therefore yields strong H¹ and central holomorphic
convergence of s_epsilon[q] to s_T[q].

The inverse operators are uniformly bounded and converge strongly for every
fixed forcing in H*. Hence convergence is uniform on COMPACT subsets of H*
(by a finite-net argument). For example, a bounded set of actual outgoing
Cauchy data on a fixed central sphere, strictly separated from the remote
tori, maps by its smooth Green kernels to a relatively compact set of local
q and cutoff forcings near the tori. This supplies uniform cut-versus-torus
feedback convergence for that explicitly bounded fixed-sphere data class,
including all its nonaxisymmetric modes. It is a comparison with the actual
torus feedback, not a claim that feedback is small in absolute size.

No uniformity over changing obstacle geometry is inferred from this
fixed-geometry result. Parameter-dependent torus positions or junctions
would need an additional uniform argument.

## 7. Scoped limit theorem and what it does not deliver

For the actual D_epsilon above, under the original coefficient-one plane:

- both cap disks and both shrinking rounded rims are present at every
  positive epsilon, and (1.1) holds;
- the zero-extended total fields converge strongly in H¹ on every fixed
  containing ball to the actual full-torus solution;
- the entire far fields converge in every fixed smooth norm;
- on a fixed central complex ball satisfying the stated separation, the
  holomorphic fields, fixed derivatives, and all Taylor tails converge;
- every positive epsilon still has infinitely many nonzero azimuthal orders.

This removes a proposed "persistent added screen" obstruction for this
REMOVED FLUID SLOT geometry. It does not remove the true cap conditions at
finite width. It also does not construct an exact same-data pair or connect
the illumination components to a central material.

First open arrow remains the finite-positive-geometry full nonaxisymmetric
matching/return construction. Convergence alone cannot supply that arrow.



# Final scoped theorem

## statement
# SC author statement: a finite capped cut-ring obstruction

Author branch: author_SC_near_ball (retained native branch ID after the user's redirect).
RH_MODE=RETHLAS_ONLY. Requested/configured gpt-6-astra / ultra; fork none.
CB=UNRESOLVED. SC=UNRESOLVED. This is a scoped author candidate, not independent acceptance.

## The actual finite material

Fix the original k>0 and d in S². Choose orthonormal e1,e2,d and use coordinates
x=x1 e1+x2 e2+z d. The incident field is exactly p(x)=exp(ikz), coefficient one.

Put E(t)=0 for t<=0 and E(t)=exp(-1/t) for t>0. Choose
A>h>h0>0, sigma>0, and sigma<ell<pi A. Define

    psi_ell(s)=E((|s|-ell+sigma)/sigma)/E(1),
    chi(q)=E((q-h0²)/(h²-h0²))/E(1),
    K_ell={(s,u,v): psi_ell(s)+chi(u²+v²)<1},
    X(s,u,v)=(A+u)[cos(s/A)e1+sin(s/A)e2]+v d,
    D_ell=X(K_ell).

The absolute value in psi causes no loss of smoothness because psi vanishes in
a neighborhood of s=0. This is a C-shaped solid ring with two actual flat cap
disks, smoothly rounded cap rims, and a retained circular tube side wall.
Its whole boundary is C∞ and one-sided; no zero-thickness part is included.
The cap disks have radius h0; the tube radius is h.

One completely specified pair is

    A=10/k, h=sigma=1/(10k), h0=1/(20k),
    ell_long=5 pi A/6, ell_short=2 pi A/3.

Every length is finite and strictly positive. The materials are different:
A[cos(3pi/4)e1+sin(3pi/4)e2] belongs to the long one and not the closure
of the short one. Both are diffeomorphic to a ball and have connected exterior.

## Carrying theorem

For every fixed k,d and every fixed A,h,h0,sigma as above:

1. Each D_ell is a legitimate SC material (indeed a smooth embedded 3-ball),
   has connected whole boundary and connected exterior.

2. For the exact coefficient-one incident plane, let U_ell=p+s_ell be its
   unique sound-soft total field, with s_ell outgoing on its entire exterior,
   and normalize
   s_ell(r theta)=exp(ikr) f_ell(theta)/(4pi r)+O(r^-2).
   Then ell -> f_ell is injective on (sigma,pi A).
   This is an exact statement about the complete complex far field, with
   no smallness restriction on kA or on |ell1-ell2|.

3. For every such ell the far field has infinitely many nonzero azimuthal
   orders about d. More exactly, for every integer M>=0,

       || L A_M(L) f_ell ||_{L²(S²)} > 0,

   where L=partial_phi and
   A_M(L)=product_{n=1}^M (I+L²/n²), with A_0=I.
   Thus neither exact axisymmetric local illumination nor any exact finite
   azimuthal enlargement can represent this physical device.

4. The full response is the unprojected combined-layer inverse in PROOF.md,
   with the same prescribed p on the side wall, both cap disks, and both
   rounded rims. The formula there specifies every azimuthal coefficient and
   all interactions. No density, phase load, finite-mode truncation, interior
   nonresonance condition, or ordinary interior DtN inverse is prescribed.

## Separate completed limit addendum (not a cap-theorem dependency)

In the separate shrinking-slot family ell_epsilon=pi A-epsilon,
   sigma_epsilon=epsilon, with A,h,h0 fixed, the zero-extended total fields
   converge strongly in H1 on every fixed containing ball to the physical
   full-torus total field. The complete far fields converge in every fixed
   smooth norm. Central holomorphic fields and complete Cartesian Taylor
   tails converge under the explicit separation in SLIT_LIMIT.md. In the
   actual fluid slit,

       ||U_epsilon||_L2 <= [4epsilon(A+h)/(pi A)] ||grad U_epsilon||_L2.

   Every positive epsilon retains both genuine caps and all its nonzero
   angular tails. The complete proof, including the original-plane forcing,
   uniform fixed-domain inverse, and compact-load feedback extension, is in
   SLIT_LIMIT.md. This is not an exact finite-width same-data construction.
   The finite-cap theorem in items 1--4 and PROOF.md is independent of this
   addendum; it may be submitted for fresh verification without the addendum.

## Precise scope

The first two assertions constitute a strict physical obstruction for this
named finite genus-zero family. The third is a strict obstruction to migrating
an axisymmetric or finite-azimuth illumination/return mechanism to this device
without a new infinite-mode construction.

These statements are NOT uniqueness for all SC or CB materials. They do NOT
exclude two differently retuned devices with curved caps, additional shielding
material, different orientations or complete nonaxisymmetric common fields.
They give no uniform positive lower bound on far-field tails as a gap shrinks.
A small numerical tail is compatible with every exact assertion above.

## Dependencies and first open arrow

The argument uses elementary geometry, smooth boundary trace regularity,
the standard combined-potential jump identities, exterior Dirichlet
uniqueness, Rellich's lemma, and constant-coefficient Cauchy uniqueness.
The PDE implications used in the proof are spelled out, including their domains.

The reflection background is Hu–Liu, WIAS preprint 1952 (2014), Lemma 3.1;
the full relevant statement and the actual locally used proof are recorded
in PROOF.md. Its point-source uniqueness theorem is not imported.
No C095 theorem, verdict or degree calculation is a premise.

First open arrow for continuing the proposed SC matching route:
**construct a full infinite-azimuth central matching/return mechanism for the
actual capped device and the original unit plane.**

The original complete SC/CB targets remain unresolved.


# Additional complete scoped limit statement L

For the same explicit family, fix A>h>h0>0, choose 0<ε<πA/2, and set ℓε=πA−ε, σε=ε. Let T={(ρ−A)²+z²<h²} be the full solid torus. Under the same original coefficient-one axial plane, the actual zero-extended total fields converge strongly in H¹ on every fixed containing ball to the actual torus field as ε↓0. The entire far fields converge in every fixed C^j norm. In the physical fluid slot inside T, ||Uε||L²≤4ε(A+h)/(πA)||∇Uε||L². On a fixed central complex ball |z|≤L<b/4 with b<A−h, the holomorphic field difference tends uniformly to zero. For polydisc radii 0<r1<r2, sqrt(3)r2<L, writing q=r1/r2 and Mε=sup|zj|≤r2 |sε−sT|, its Cartesian Taylor coefficients satisfy Σα|cα,ε|r1^|α|≤Mε/(1−q)^3 and Σ|α|>N|cα,ε|r1^|α|≤Mε(q/q′)^(N+1)/(1−q′)^3 for q<q′<1. The full positive-width fields nevertheless have the strict infinite-azimuth property in the finite-cap theorem. The fixed-domain uniform-inverse proof also gives uniform convergence on compact sets of fixed load functionals and on the separated fixed-central-sphere bounded-data class described in the proof; it does not give uniformity over moving geometries or any connected multi-device material. No exact same-data pair or central matching theorem is asserted.


## proof
The finite-cap proof establishes items1–4 from the exact smooth geometry, full all-wall combined-field response, cap reflection, and angular-polynomial filter. The separate SLIT_LIMIT proof establishes L from the explicit two-cap Poincare inequality, monotone zero-extended energy-space convergence, a compact-form uniform-inverse argument, and exact outgoing/holomorphic continuation. All original target limitations stated above remain in force.
