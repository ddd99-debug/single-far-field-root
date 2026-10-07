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
