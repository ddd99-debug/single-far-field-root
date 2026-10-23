# Proof of the R48 physical-coupling screen

execution_backend: PHAROS. AUTHOR_UNVERIFIED. Symbols are defined in S.md.
All claims below are internal steps of this one consumer. No author
finding is a predecessor and no native submission is made in this round.
P1–P6 repeat the complete carrying R47 arguments internally, with their
actual source qualification. The frozen R47 source is preserved unchanged
in sources/. P7–P12 are the new physical-coupling analysis. The result is
partial for the full analytic outer class, as specified in S.md.

## P1. Fixed physical field and characteristic equation

The complete exterior uniqueness, source identity and smooth/analytic
regularity used here are those of native edce6d1507222d53, part 1 and
proof section 0. Native be009316fe50f7a8 supplies the particular B and
the matched inward analytic collar. Rotations about e3 preserve B,
the coefficient-one p, the complete zero boundary value and outgoing
condition. Uniqueness therefore makes U_B invariant under those rotations.
This is equality of the actual field, not an averaged observation.

For the reflection construction only, use dimensionless meridian
coordinates rho=k sqrt(x1²+x2²), Y=kx3 and X=rho-32. Let
u(rho,Y)=U_B((rho/k)e1+(Y/k)e3). In every exterior meridian chart,

 u_rhorho+rho^-1 u_rho+u_YY+u=0.

For v=sqrt(rho)u, differentiation gives

 v_XX+v_YY+[1+1/(4(32+X)²)]v=0.                         (P1.1)

Set zeta=X+iY, eta=X-iY, zeta=8exp(a), eta=8exp(b).
For the complexified local germ F the exact equation is

 F_ab+C(a,b)F=0,
 C(a,b)=64exp(a+b)[1/4+1/{4(64+8exp(a)+8exp(b))²}].      (P1.2)

On the real slice a=t+i theta, b=t-i theta, put
f(t,theta)=v(32+8exp(t)cos theta,8exp(t)sin theta).
Then f_tt+f_thetatheta+4C(t+i theta,t-i theta)f=0.
Its real coefficient is real analytic, there are no first-order terms,
and f(0,theta)=0. The original field defines f for every 0<=t<log 3:
the reflected physical meridian radius is below 24, so rho>8.
The native collar supplies its actual matching germ across t=0.

The exterior data f on any compact strip 0<=t<=T1<log 3 have a
common positive complex neighborhood and a finite supremum bound.
Indeed away from t=0 use the actual source representation

 U_B(x)=p(x)-integral_Sigma Phi_k(x-y)q_B(y)dS_y,
 Phi_k(z)=exp(ik sqrt(z·z))/(4pi sqrt(z·z)),               (P1.3)

only at exterior points, with its locally positive real square root.
On a compact set separated from Sigma the kernel and every fixed
derivative extend holomorphically with uniform bounds. Near t=0 use
the accepted matched collar, not the interior value of (P1.3).
Finite coverings and identity on real overlaps glue these extensions.
Periodicity comes from the unchanged exterior field. No source density
is chosen, and the real layer expression inside B is not used.

## P2. Both reflected kernels at a depth below the cavity radius

This section reconstructs the entire needed extension of the closuredeep
method. Its result at minor radius 237/(50k), accepted during this
round as native b0d83d237e1e7fff, is not extended by citation.
Every estimate needed at the new depth is proved in this section.
Set

 L=log 3, T=log(8/3)<L,
 D_c={a: |Re a|<L, |Im a-c|<1/4}, E_c=D_c x (-D_c),
 d0=2sqrt(L²+1/16), M=144(1+1/256), A=M d0².

For a,b in their respective rectangles,
|8exp(a)|,|8exp(b)|<24, so |64+8exp(a)+8exp(b)|>16 and
|C(a,b)|<=M. Both the coordinate bound and the potential term have
been recomputed for this larger chart. No small-potential estimate is
assumed. Every integration below is along a straight complex segment
inside its convex rectangle.

For a source P=(a_P,b_P) in E_c define

 (T_P g)(a,b)=integral_(a_P)^a ds integral_(b_P)^b d tau C(s,tau)g(s,tau),
 R_P=sum_(n>=0)(-T_P)^n 1.

Parameterizing both segments by [0,1] proves inductively

 |T_P^n g(a,b)|<=||g|| M^n |a-a_P|^n |b-b_P|^n/(n!)².   (P2.1)

At the induction step the two powers acquire independent factors
sigma^n and lambda^n, whose integrals each equal 1/(n+1). Thus the
series is uniformly bounded by exp(A) and converges locally normally
in all four source/field variables. Each finite integral is jointly
holomorphic by the same fixed-interval parameterization. Consequently
R_P is jointly holomorphic, solves R_ab+C R=0, and has values 1 on
a=a_P and b=b_P. Conversely those PDE/data integrate to R=1-T_P R.

Put a_c=-b_P, b_c=-a_P, h2(P;a)=R_P(a,-a), and
h1(P;b)=R_P(-b,b). The compatibility values h2(P;a_c)=h1(P;b_c)=1
follow from the characteristic values of R. Define separately

 (T2_P g)(a,b)=integral_(-a)^b d tau integral_(a_c)^a ds C(s,tau)g(s,tau),
 V2_P=sum_(n>=0)(-T2_P)^n h2(P;.),

 (T1_P g)(a,b)=integral_(-b)^a ds integral_(b_c)^b d tau C(s,tau)g(s,tau),
 V1_P=sum_(n>=0)(-T1_P)^n h1(P;.).

The following one-ordered-variable estimates pay the moving endpoints:

 |T2_P^n g(a,b)|<=||g||(M d0)^n |a-a_c|^n/n!,
 |T1_P^n g(a,b)|<=||g||(M d0)^n |b-b_c|^n/n!.             (P2.2)

For the first inequality, assuming order n, put
s=a_c+sigma(a-a_c). The inner value at (s,tau) contributes sigma^n;
the tau segment, including the next lower endpoint -s, has length at
most d0 and stays in -D_c. Integration in s contributes
|a-a_c|/(n+1). This proves order n+1. For the second inequality the
ordered variable is b and the moving a endpoint is bounded by d0.
There is no claim of ordering in both variables and no restriction A<1.

It follows that |V1_P|,|V2_P|<=exp(2A), jointly in all four variables.
Their series are jointly holomorphic by normal convergence. For V2,
the integral equation V2=h2-T2_P V2 gives the diagonal value R_P(a,-a)
and the value 1 on a=a_c. Differentiating first in b gives

 (V2)_b(a,b)=-integral_(a_c)^a C(s,b)V2(s,b)ds;

differentiating next in a proves its PDE. These two integrations also
recover the integral equation from its PDE and data. For V1 differentiate
first in a, then in b; it has the same diagonal value and value 1 on
b=b_c. Thus both exact Cauchy-Goursat problems are solved separately.

Uniqueness does not assume boundedness at the boundary of an open chart.
For any fixed source/evaluation choose D' with compact closure in D_c
containing a_P,-b_P,a,-b. The compact product closure(D') x closure(-D')
contains every ordinary and reflected segment and every later endpoint.
The difference of two solutions is bounded there, equals the n-fold
iterate of the corresponding integral operator applied to itself, and
tends to zero by (P2.1) or (P2.2). Exhausting the points proves uniqueness.
On a smaller four-variable product with distance eta to its boundary,
Cauchy's formula gives derivative bounds

 |partial^gamma R|<=gamma! eta^(-|gamma|) exp(A),
 |partial^gamma Vj|<=gamma! eta^(-|gamma|) exp(2A).        (P2.3)

All source derivatives are included. If angular rectangles overlap,
the common rectangle and its negative contain all relevant segments;
the series agree term by term. Simultaneous translation of source and
field by (a,b)->(a+2pi i,b-2pi i) preserves C, shifts every endpoint
correctly, and preserves the series. This proves deck covariance of
these kernels, without choosing a global branch of an auxiliary
logarithmic fundamental solution.

The one external assertion used is the following LOCAL specialization
of Tatiana Savina, *On non-local reflection for elliptic equations of
the second order in R² (the Dirichlet condition)*, arXiv:1009.1262v1
(2010), Theorem 3.1, equations (3.2)-(3.3), with definitions (2.6)-(2.8)
and Cauchy-Goursat problems (4.37). If a solution w of
w_xx+w_yy+c(x,y)w=0 with real-analytic real c vanishes on the line
x=0 in a genuine solution neighborhood, let z=x+iy, z'=x-iy,
C=c/4, R be the adjoint Riemann kernel with characteristic values 1,
and V1,V2 the adjoint kernels with common diagonal R and characteristic
values 1 on z'=-z_P and z=-z'_P respectively. For P sufficiently
near the line, Q=(-x_P,y_P), and E on the line, it states

 w(P)=-w(Q)+(1/(2i)) integral_E^Q
       [(w V_x-V w_x)dy-(w V_y-V w_y)dx], V=V1-V2.      (P2.4)

Derivatives in the integral are field derivatives with P fixed.
The complex solution case follows by applying the real equation to
real and imaginary parts. The paper's coefficients A,B are zero here,
so its adjoint equals the same operator and its prefactor c0 equals 1.
The reflecting line is algebraic and noncharacteristic, its Schwarz
maps are z'=-z and z=-z', and both derivatives are -1. Equations
(P1.1)-(P1.2) retain the exact gauge potential and conformal factor.
The accepted collar supplies the genuine local solution on both sides.
The kernel uniqueness just proved identifies our kernels with those
in the local formula. These checks supply every local hypothesis.
Neither the paper's global continuation assertion nor the singularity
sentence after (4.38) is used. Its proof and definitions were read in
the exact primary version; external_refs.json records the citation.

## P3. Exterior-only formula and global single-valued W_3

For -L<t<0 define P(t,theta)=(t+i theta,t-i theta),
Z_r(theta)=(r+i theta,r-i theta) and D_theta=i(partial_a-partial_b)
in the field variables. With V=V1-V2 define

 fminus(t,theta)=-f(-t,theta)
  -(1/(2i)) integral_0^(-t)
  [f(r,theta)D_theta V(P(t,theta);Z_r(theta))
                -V(P(t,theta);Z_r(theta))f_theta(r,theta)]dr.          (P3.1)

Every input f is evaluated in the original exterior or on its actual
matched boundary germ. In (P2.4) use the path (r,theta) from
(0,theta) to (-t,theta); dy=0, which gives exactly the minus sign
in (P3.1). No nonlocal term has been discarded.

For local holomorphy replace r by -lambda t, 0<=lambda<=1. The integral
becomes t/(2i) times the integral of the same bracket over [0,1].
At a fixed negative t the compact exterior path has the holomorphic
neighborhood from P1. Small complex perturbations of t,theta keep all
source/field arguments inside their kernel charts and all exterior
arguments inside that neighborhood. Differentiation under this fixed
finite interval proves holomorphy. Thus fminus is real analytic on
each connected rectangle (-L,0) x (c-1/4,c+1/4).

Near t=0, (P2.4) identifies it with the native matched solution.
Its analytic PDE residual therefore vanishes on a nonempty open part
of each rectangle. An analytic function whose full Taylor jet is zero
on an open set has zero jet throughout a connected domain: the zero-jet
set is closed by continuity and open by convergent Taylor series.
Hence the residual vanishes on the whole rectangle. This argument
is applied only AFTER (P3.1) has constructed a real-analytic expression
at every negative t; it assumes no continuation at the desired depth.

For explicit finite bounds on -T<=t<=0 take T1=(T+L)/2 and
nu=(1/8)min(L-T,1/8). Cover the angular circle by centers m pi/16
and subintervals |theta-m pi/16|<1/8. Every real kernel argument
is then at least 8nu from its chart boundary. Choose epsilon_e>0
and B_e<infinity bounding the actual f on the complex epsilon_e
neighborhood of [0,T1] x S¹, including the paid wall germ. Put

 epsilon=min(nu,epsilon_e/4,(T1-T)/4),
 K0ker=2exp(2A), K1ker=2K0ker/nu,
 Hker=B_e[1+(T1/2)(K1ker+2K0ker/epsilon_e)].              (P3.2)

Complex perturbations of radius epsilon in t,theta move each
characteristic coordinate by at most 2epsilon, leaving at least
6nu of margin. Cauchy bounds give |f_theta|<=2B_e/epsilon_e,
|V|<=K0ker and |D_theta V|<=K1ker. The fixed-interval expression
then gives |fminus|<=Hker, and

 |partial_t^j partial_theta^l fminus|
                     <=j! l! Hker epsilon^(-j-l).       (P3.3)

These finite constants include source and moving-endpoint derivatives.
No useful small physical response price is inferred from their size.

Overlap agreement and deck covariance in P2, together with exterior
periodicity, make fminus one 2pi-periodic real-analytic field. It joins
the old field across t=0 on the actual matched germ. For dimensionless
meridian radius s_mer=sqrt((rho-32)²+Y²) in (8/3,8) define

 u_new(rho,Y)=rho^-1/2 fminus(log(s_mer/8),arg((rho-32)+iY)).

Its angle is unambiguous modulo 2pi. Here rho>24, so the square root
is analytic and positive. Reversing P1 gives the physical Helmholtz
equation. Rotate around e3 and scale by k. Outside B retain the full
original field, including its entire rotation axis; this formula is
never used at rho=0. The collar equality glues the added layer with
the complete exterior into one solution on G_(8/(3k)), and restriction
gives W_3 on ALL G_(3/k). It preserves the full original wall Cauchy
data, original incident plane and complete far field.

The complement of each solid torus of minor radius below 32/k is
connected: the complementary meridian half-plane is connected to
infinity, and rotation joins its meridian copies. Analytic uniqueness
therefore gives uniqueness of W_3 and agreement with all of the old
native W domain. It also gives rotational invariance of W_3. Interior
analyticity and a finite compact cover give its stated fixed-order
Cartesian bounds. For any chosen compact subdomain, real-centered
Cartesian polydiscs can be used: their nonempty intersections contain
real boxes, on which the local extensions agree. Identity then glues
them on the connected complex intersections. This also gives a
single bounded holomorphic neighborhood when such a compact is used.

## P4. Actual access, infinitesimal symmetry, and core filling

Assume a homogeneous field H on all G_D agrees with U_B on G_B.
Use the actual K_* and access condition of S §1. Interior regularity and
analyticity make H smooth and real analytic on all G_D. Define the
physical rotation generator J=x1 partial_x2-x2 partial_x1. A direct
commutator calculation gives [Delta,J]=0: the two mixed derivative
terms from the derivatives of x1,x2 cancel. Thus JH solves Helmholtz
on G_D. It vanishes on G_(8/k), where H=U_B and U_B is rotationally
invariant. Connectedness of G_D and analytic uniqueness imply

                           JH=0 on ALL G_D.             (P4.1)

No rotation of D, global invariance of G_D, or equality on disconnected
rotated-domain intersections is asserted.

On the actual cavity ball K_* define, in physical meridian coordinates,

 h(rho,z)=H(rho e1+z e3),
       (rho-R0)²+z²<(4/k)².                             (P4.2)

This disk lies in rho>0. For any point of K_* at azimuth phi,
its squared distance to x0 is

 (rho-R0)²+z²+2rho R0(1-cos phi).

The ball condition forces the principal phi into one interval about
zero of length less than 2pi; moving along the shorter azimuthal arc
from phi to zero decreases that distance. The entire arc stays in
K_*. Equation (P4.1) makes H constant along the arc. Consequently
H=h(rho,z) throughout the actual ball. In particular h is analytic
and satisfies h_rhorho+rho^-1 h_rho+h_zz+k²h=0.

Define Hcore(x)=h(rho(x),x3) on the ENTIRE solid torus C_(4/k).
Here rho>28/k. This is a single-valued real-analytic Helmholtz field,
and it equals H on K_*. This proves the required rotational gluing
directly from an actual-field differential identity. It does not
average master X, assume global orbit paths in G_D, or select a new
continuation branch on the rotated balls.

Let Q_D be the actual exterior-connected component in S. Both H and
W_3 solve Helmholtz on Q_D and agree on G_(8/k); thus they agree
throughout Q_D. Under (ACC), Q_D intersect K_* is a nonempty open
set. It lies in the annular torus

                 A34={x:3/k<r(x)<4/k}.

There Hcore=H=W_3. The annular torus A34 is connected: coordinates
(r,theta,phi) identify it with (3/k,4/k) x S¹ x S¹, and rho>0.
Analytic uniqueness therefore gives Hcore=W_3 on ALL A34.

The two domains G_(3/k) and C_(4/k) cover R³, and their entire overlap
is A34. Gluing gives an entire Helmholtz field E equal to U_B in the
whole original exterior. Its scattered part s=E-p is entire and
outgoing. Interior Green's identity on every large ball gives
Im integral_(sphere R) conjugate(s) partial_R s=0. Because outside B
this is the actual original scattered field, the full FF4 asymptotic
and its derivative give the limit

                k/(16pi²) integral_S² |F_B|²=0.

Native edce6d1507222d53, proof section 0, gives zero-far-field
uniqueness; alternatively its convergent outgoing expansion has leading
coefficient F_B/(4pi) and recursion
2ik(n+1)a_(n+1)=[Delta_S²+n(n+1)]a_n, so every coefficient is zero.
It follows that s vanishes outside a sphere and then everywhere by
analytic uniqueness. Hence E=p. But the continuation preserves
E=0 on Sigma, whereas p is nowhere zero. This is the contradiction.

The contradiction identifies no exceptional point of W_3: it excludes
the entire accessible cavity extension assumed for H. In particular
no coefficient pole or coordinate branch was declared a physical
singularity.

## P5. The exact bare-target implication

Write A_s for the operator A of S restricted to H^s(Gamma;C).
The fixed complete exterior solver on H^s data is furnished by native
9c6765dbbdd8695f at its fixed inverse/regularity scope and by the
complete exterior uniqueness in native edce6d1507222d53. It includes
every cavity, channel, rounded mouth and all outgoing modes.

If T=A_s g, put H=U_D-E_D^+g on ALL G_D. It is a single-valued
locally H¹ Helmholtz solution and its trace on Sigma is zero. On G_B
it has incident plane p and an outgoing scattered part. The actual
exterior Dirichlet uniqueness identifies it with U_B on all G_B.
This contradicts P4 under the stated actual geometry conditions.
Thus T is outside Y_s. The space Y_s is complex linear, so -T is
outside it as well.

For completeness the converse equivalence has its full trace obligation:
if a continuation H on all G_D agreeing with U_B on G_B also has an
H^s trace on the complete Gamma and the usual locally H¹ up-to-wall
regularity, then U_D-H is outgoing, with trace -Tr_Gamma H. The
complete exterior solver gives U_D-H=E_D^+[-Tr_Gamma H]. Since H
has zero trace on Sigma, T=A_s[-Tr_Gamma H]. This is exactly R45's
bare-target equivalence, proved here without an author predecessor.
Our obstruction already rules out H without imposing any inner trace
regularity, so no unresolved wall-trace condition weakens (NR).

If full FF4_D=FF4_B, Rellich on G_B identifies U_D with U_B there.
Then H=U_D contradicts P4. This corollary is not used to prove the
stronger arbitrary-inner-trace range obstruction.

## P6. Qualification of an actual INITIAL finite design with radial access

This is an initial choice within the finite-row and literal-route
construction, not an operation on an already frozen instance. The
following argument specifies the additional choices and checks all
inputs of the accepted physical realization 428d11a65fe08077 on a
constant parameter path. Its thin-channel theorem is used at that
exact scope, with every mode, receiver, aperture and complement retained.

### P6.1. Original housing and linked continuum source

Retain the original delta=min(epsilon_B/4,1/(2k)) and housing
C=C_b, b=8/k-delta, from native be009316fe50f7a8. Retain its actual
old W on G_C, its trace g on Gamma_C, actual V=U_C and full physical-area
Poisson kernel P_y. This old W already suffices for the INITIAL source
construction; no new deep W source or altered outer target is used.

Let f1=Re g, f2=Im g, f3=cos phi=y1/sqrt(y1²+y2²),
H0_j=P_C f_j, F0_j=(H0_j)^infinity, G0=(F0)*F0 and
b0=4pi F0(-d). The superscript infinity is the ordinary far field,
FF4/(4pi). Here is the phase and full-Gram check. In the thin shell
B\closure C the toroidal volume-factor ratio is at least 21/40.
The one-dimensional Dirichlet inequality along inward normal segments
therefore gives

 integral |grad w|² >= (21/40)pi² delta^-2 integral |w|² > k² integral |w|²

for H_0¹ shell fields, with all tangential energies retained as
nonnegative terms. If Re g and Im g were dependent, a phase rotation
would make Im(e^-i chi W) zero on both shell walls. This inequality
makes it zero in the shell, then in all G_B by analytic uniqueness.
Along td the same quantity is sin(kt-chi)+O(t^-1), a contradiction.
The third profile has azimuthal frequencies ±1 whereas g is invariant;
the three real profiles are independent. Independence over C follows
by taking real and imaginary coefficients separately. Zero far field
of P_C applied to a linear combination would force that field, and
hence its complete trace, to vanish. Thus G0 is positive definite.

For real profiles, reciprocal exterior Green identities and the full
outgoing flux identity imply G0 is real symmetric. Explicitly, with
Lambda_C having material-to-fluid normal, bilinear reciprocity makes
integral f_i Lambda_C f_j symmetric, while its conjugated antisymmetric
part is 2ik integral conjugate(F0_i)F0_j. The left side is twice i
times a real number. This proves reality without deleting cross terms.
The same identities applied to V and P_C f give the linked original
load b(f)=4pi(P_C f)^infinity(-d)=integral f partial_nu V.

Set c0=(1,i,0)^t, E0=c0*G0c0>0. Since W=V+H0c0 and W vanishes
on the outer shell wall, its imaginary shell energy is zero. The
inner wall flux, with the stated normal, then gives

                  Im(c0*b0)+k c0*G0c0=0.                (P6.1)

This is the actual unit-plane optical compatibility. Neither b0 nor
G0 is prescribed independently of the fixed physical source.

For the approximation argument take the maximum N of the native
be009 full complex-collar/FF4 norm and the unchanged Y_plus norm.
This auxiliary maximum checks both original seed qualifications;
it does not replace master X. The separated physical kernel and
its first source derivative have finite N bounds K0src,K1src.
The native be009 complex-collar bounds supply that component. On the
external annulus the fixed complete solver and separation supply
every fixed Cartesian derivative. The full far-field kernel is smooth
in observation direction; differentiating its compact-surface Green
representation twice gives its H²(S²) bound. Thus all components of
N and the first source derivative are controlled before quadrature.

### P6.2. A small actual row at the radial mouth, with full passive margins

Partition Gamma_C into finitely many positive-area cells of diameter
at most tau, with distinct sample points y_p different from y_*.
Take v_p=integral_(cell p)(f1,f2,f3)^t dS. Then

 ||sum P_(y_p)v_p^t-H0||_(C³->N)
                 <=K1src tau integral_GammaC |f|.        (P6.2)

Perturb v_p to real nonzero a_p so the finite directions a_p/|a_p|
are distinct and avoid e1, e3 and -e3. The excluded finite rays/lines
do not fill any open ball; successively choose perturbations with
arbitrarily small sum of norms. Their total field error is at most
K0src sum |a_p-v_p|. Now ADD a_*=lambda_*e1 at the fixed y_* in S,
with lambda_*>0 chosen so small that K0src lambda_* is within the
remaining error allowance. This is a physical real row. It will
be realized by its own positive-radius channel, not a source inserted
into the eventual field independently of the geometry.

Consequently the augmented Hm=sum P_(y_p)a_p^t, including *, can
approach H0 in N as closely as desired. Define Fm=Hm^infinity,
Gm=(Fm)*Fm and bm=4pi Fm(-d) from this ENTIRE augmented source.
The matrix Gm is real symmetric as well: approximate each real point
trace a_pj delta_(y_p) by real smooth surface bumps. The full far-field
kernel is continuous in the source, so their far fields converge in
L²(S²) to the complete columns Fm. Their Gram matrices are real
symmetric by P6.1; their limits are Gm. This argument introduces no
unjustified pairing of two boundary delta distributions.
Let delta_b=|bm-b0| and delta_G=||Gm-G0||. Both tend to zero with
the chosen finite approximation. More explicitly

 delta_G <=(2||F0||+||Fm-F0||)||Fm-F0||,
 delta_b <=4pi sqrt(3) max_j ||(Fm-F0)_j||_C0.

The kernel regularity or the N norm bounds these complete far-field
quantities. Write g0=min spectrum(G0)>0. Require

 delta_G<min(g0/2,E0/4),
 sqrt(2)delta_b+2k delta_G<kE0/4.                       (P6.3)

Then Gm>=g0 I/2 and Em=c0*Gm c0>=E0/2. Put

 rho_m=-Im(c0*bm)/(kEm), cm=rho_m c0.

Equation (P6.1) gives |rho_m-1|<=
2(sqrt(2)delta_b+2kdelta_G)/(kE0)<1/2, so cm has rank-two
real/imaginary parts. Moreover
Im(cm*bm)+k cm*Gm cm=0 exactly, with the SAME full bm and Gm.

For clarity, the finite real symmetric target is explicitly constructed.
Write cm=x+iy, bm=u+iv, X2=[x,y], Y2=[u-kGm y,v+kGm x],
Q=X2(X2^t X2)^(-1/2), Z2=Y2(X2^t X2)^(-1/2). Optical compatibility
makes Q^t Z2 symmetric. Therefore

 Am=Z2 Q^t+Q Z2^t-Q(Q^t Z2)Q^t                        (P6.4)

is real symmetric and Am X2=Y2. Hence (Am-ikGm)cm=bm, including
the full third equation. The bound ||(Am-ikGm)^-1||<=1/(k g0/2)
follows by taking the imaginary part of its Hermitian pairing.
All these data are fixed BEFORE h. The full source bias satisfies

 ||Hm cm-P_C g||_N
 <=rho_m sqrt(2)||Hm-H0||_(C³->N)
                       +|rho_m-1| ||P_C g||_N ->0.       (P6.5)

Thus a prescribed seed tolerance leaves positive room both for the
sentinel row and the later physical transfer. No fixed three-column
image is asserted dense and no finite set of observation directions
is used.

### P6.3. Literal geometry, protected controls, and original inputs

The elementary formula j1(z)=(sin z-z cos z)/z² proves z1>4.
Indeed sin z-z cos z is positive on (0,pi], with derivative z sin z;
on (pi,3pi/2) it strictly decreases to -1. At z=4, put t=4-pi in
(0,1). Its value is 4cos t-sin t>2-1>0, using cos t>=1-t²/2.
There is one zero in that decreasing interval, so it lies above 4
and below 3pi/2<5. Thus closure K_* lies strictly inside K0, and
closure K0 lies in C with the original positive clearance b-z1/k>2/k.

Write R_cav=z1/k and let the three real L²(K0)-normalized cavity
modes be phi_j(x0+r omega)=N j1(kr)Y_j(omega), extended by zero,
with Y_j=sqrt(3/(4pi))omega_j and q0=Nk j1'(z1)<0. These are the
original three moment modes in native be009 and 428, not new modes.

The added inner point is x0+(z1/k)e1. The segment gamma_* in S
is embedded, lies in C\closure K0 except at its endpoints, and is
straight and normal to both physical walls. The selected finite
other inner points and outer samples are distinct from its endpoints.
Choose the protected doubled polar charts after the finite directions
are fixed; they avoid every mouth. Choose one nonempty open spherical
patch disjoint from those charts and all mouths, including e1, and
choose the original nonnegative cutoff chi supported there. The six
profiles are the original chi(omega)Y(omega)^t T_alpha Y(omega),
where T_alpha is a basis of real symmetric 3x3 matrices and
Y_j=sqrt(3/(4pi))omega_j. Their Gram is positive: a quadratic form
vanishing on an open spherical patch vanishes on the sphere by
analyticity, and evaluation on coordinate axes and their sums makes
all its coefficients zero. This is precisely the six-control input,
with one fixed positive Gram bound. No extra tuning variable is added.
Choose the radial cutoff in a collar of radius z1/k whose inner
edge is strictly greater than 4/k. The ambient T_u is therefore
identity on a neighborhood of closure K_* and near the whole radial
path. Explicitly its local radial formula is
T_u(x0+r omega)=x0+[r+R_cav chi_rad(r) f_u(omega)]omega,
f_u=chi sum_(alpha=1)^6 u_alpha Y^t T_alpha Y,
and it is identity elsewhere. These are choices of the INITIAL original controls, held fixed
after this point. They are not replacements for frozen H controls.

To route the other channels, use short disjoint normal end collars,
then connect their ends in C\closure K0 while avoiding gamma_* and
the protected neighborhoods. This open material region is connected:
a path hitting K0 can be moved to a small connected surrounding
spherical collar, which is still contained in C. Removing finitely
many prescribed arcs does not block such paths in three dimensions.
For an explicit finite construction take polygonal paths through
small vertex boxes. An intersection of two nonadjacent segments,
or a hit of a fixed arc, imposes a set with empty interior on the
vertex choices; a small local transverse perturbation removes a hit.
Choose finitely many such perturbations and then smooth corners in
disjoint small neighborhoods, leaving the normal end segments and
gamma_* unchanged. This gives embedded mutually disjoint routes with
finite lengths, positive nonlocal self-separation, mutual clearance,
wall/control clearance outside the declared end collars, and positive
tubular radii. Every fixed derivative bound is finite. All geometry
is fixed inside C, hence inside |x|<40/k<44/k.

Use the literal signed distance-tube functions and even smoothed min
of native be009, not transported elliptical tubes. In dimensionless
coordinates the cavity function is (|z-kx0|²-z1²)/(2z1), and tube p
has function (dist(z,k gamma_p)²-r_p(h)²)/(2r_p(h)), where gamma_p
denotes its physical route and k gamma_p its scaled route. Smooth min at
h²/100 is no greater than the ordinary min, so it enlarges fluid.
The straight normal ends supply the original independent wall/tube
gradients; rounding preserves the complete smooth one-sided wall.

Let mu² be the disk ground eigenvalue and gamma_cell>0 the complete
cell constant defined and proved in native 428d11a65fe08077. After
the physical routes and their dimensionless lengths ell_p are fixed,
set exactly

 beta_p=mu^-1 log(|a_p|/[gamma_cell sqrt(3/(4pi)) ell_p³]),
 r_p(h)=ell_p h(1+beta_p h), t_h=h³exp(-mu/h).             (P6.6)

Every beta_p, including that of the small added row, is finite.
The h restriction 1+beta_p h>=1/2 is imposed for every p; no row
is omitted because its radius is small.

Here are all inputs of native 428 on the CONSTANT path lambda in [0,1].
I1 is the fixed legal C containing closure K0 with fixed positive
clearance and the fixed protected control collar. I2 is the finite
real nonzero rows, distinct points and complete routes just supplied,
with all their positive margins. I3 is the literal tube/smoothed-min
construction just described. I4 consists of the finite fixed sealed
housing inverse, conormal and full kernel/source-derivative bounds
proved above and in native be009/9c; parameter derivatives are zero.
I5 is the full real Gram bound (P6.3), linked bm, and real Am of
(P6.4). I6 uses the original B, fixed gap delta. The original K0,
three moment modes and all six protected controls are kept for this
whole realization. No same-start equality to an affc or ac6 frozen
instance is claimed or needed: that additional consumer clause of
428 is not being invoked.

The accepted theorem now supplies, for every sufficiently small
positive h at these fixed data, the complete complementary inverse,
the same small real six-equation root u_h=O(h³), all three physical
coefficients, the full background, the aperture mass/TV control,
and a legal actual material D_h. Its complete wall has genus equal
to the finite number of channels; material and own fluid are connected.
All channels and rounded ends have the stated positive finite scales,
reach at least c h²/k and gap at least delta. These are precisely the
native conclusions; the construction does not pass through a zero-radius
physical state.

### P6.4. Original field and conormal qualification at one positive h

Write H_h=t_h^-1 w^phys for the three complete lift columns outside C.
The native aperture measures have uniformly bounded total variation
and masses tending to every row entry, including zeros. The fixed
N-kernel bounds therefore give

 ||H_h-Hm||_N <=sqrt(3)(K0src e_mass(h)+K1src d_ap(h) M_TV)->0.        (P6.7)

This follows by subtracting the point kernel on each aperture and
using its first source derivative; it is not TV convergence to atoms.
Native 428 gives the linked physical equations Z alpha_h=b_h,
Z=t_h²Am-ik F_h*F_h and b_h=4pi F_h(-d), for the ordinary far-field
columns F_h of w. Equation (P6.7) and Gm>0 imply

                         t_h alpha_h -> cm.              (P6.8)

No third coefficient or radiation cross term is discarded.

We also check that the protected conormal charts survive these
permitted initial choices. Work in the common pulled ambient H¹
space on a ball containing all geometry, as in the native complete
complementary problem. The zero-extended cavity modes phi_j have
the prescribed three moments. Their residual on the complementary
test space is the integral of their smooth normal derivative over
the inner aperture caps, plus an O(|u_h|) coefficient perturbation.
The total cap area is O(h²). The fixed-sphere H¹-to-L⁴ trace bound
and Holder give a dual bound O(h^(3/2))+O(h³). The uniformly bounded
COMPLEMENTARY inverse from 428 therefore yields

              ||w_j-phi_j||_H1<=C h^(3/2).               (P6.9)

The same argument for the fixed V extended by zero into C gives
||v_h^phys-V||_H1<=C h^(3/2): its residual consists of the smooth
outer conormal paired with the full outer aperture trace. Its aperture
L¹ trace is at most C h³ by the same cap-area and trace bound. Outside
C the difference equals the complete P_C applied to that trace.
Thus ||v_h^phys-V||_N<=C K0src h³. In particular v_h is uniformly
H¹ bounded; no full resonant inverse uniform in h is assumed here.

Combining (P6.7)-(P6.8), including the full background, gives

 ||U_Dh-[V+Hm cm]||_N ->0.                              (P6.10)

Together with (P6.5) this gives any prescribed seed error after the
finite design is first chosen. It includes the entire native complex
collar and FF4 and the entire fixed master observation norms.

Equations (P6.8)-(P6.9) and the bounded background give

 ||t_h U_Dh composed with T_(u_h)-sum cm_j phi_j||_H1 ->0.            (P6.11)

In the two fixed protected polar wall collars T_u is identity and
both compared fields solve the homogeneous Helmholtz equation with
zero trace on the same spherical wall. Local Dirichlet regularity
on nested fixed patches upgrades (P6.11) to every fixed Sobolev
order there: flatten the fixed wall, use its H² estimate with a
cutoff, differentiate tangentially, and use the PDE for the missing
normal derivatives. Sobolev embedding then gives C¹ convergence
of the actual conormal. With the native cavity q0<0 and cm=rho_m(1,i,0),

 t_h q_Dh(Psi_±(s)) -> a_m(s1+i s2) in C¹,
 a_m=-q0 rho_m sqrt(3/(4pi))>0.                         (P6.12)

The material normal on these cavity walls is -omega, giving this
sign. Choose r_m>0 with the doubled charts protected, and impose
the actual C¹ error <=a_m r_m/16. The map s->-error(s)/a_m
contracts the closed radius-r_m/4 disk into radius-r_m/16. It has
one zero, and the derivative on the larger radius-r_m disk has
smallest singular value at least a_m/2. Integrating the derivative
error along a segment gives uniqueness on that disk. On
r_m/2<=|s|<=r_m, |t_h q_Dh|>=a_m r_m/4. The angular derivative
formula Im(conjugate(q)partial_theta q)/|q|², with error value at
most a_m|s|/8 and derivative at most a_m|s|/16, is greater than
1/2. This proves the original actual polar chart qualifications
on the SAME D_h as the full seed approximation.

All finite thresholds can now be intersected at this one initial
design: the native realization/root threshold, geometric clearance
threshold, every radius-positivity condition in (P6.6), the bound
for a global smooth T_u diffeomorphism, (P6.10) against the remaining
seed tolerance, and the C¹ condition after (P6.12). All hold on a
common interval 0<h<h_initial because the errors tend to zero and
all geometric constants were fixed first. Select one h in that
interval and freeze it. No later shrink of h, extra channel, or
retuning to another target is used in the range argument.

### P6.5. Actual fluid access after rounding and tuning

Before tuning, K0 and the open tube interiors are fluid because
smooth min is at most min. Along the centerline at either end of
gamma_* the tube function is strictly negative; its extension
through the wall eliminates an artificial cap. Rounding cannot
remove this centerline. The control map is identity near gamma_*,
near K_* and outside the protected cavity collar. A global
diffeomorphism fixing K_* pointwise cannot map another point into
K_*, since each fixed point already has itself as its unique
preimage. Hence K_* remains entirely fluid at the actual root.

For t>=7/(2k), the point x0+t e1 is in K0 when t<z1/k, in
the radial channel from z1/k to b, and in the full exterior of C
when t>b. Endpoints belong to the fluid too by the preceding
strict-negative tube-function check. The tuning is identity on
this entire path. Along it r(x0+t e1)=t>3/k. It reaches G_B
when t>8/k. Therefore it is an actual path in G_D intersect
G_(3/k) from the point x0+(7/(2k))e1 in K_* to the original exterior.

At the selected positive h, the compact portion of this path has
a positive distance from the material: every tube radius is
positive, both rounded mouths have positive openings, and the
remaining pieces are compact inside open fluid. Finite balls along
the path give an explicit chain of actual fluid germs. The equality
in P4 uses precisely their exterior-connected component. This pays
(ACC) without assuming any crossing of unavailable material or
any complex continuation sheet chosen independently of the route.

## P7. Actual two-wall derivative, affine domain and complete divisors

Native 9c6765dbbdd8695f, proof I.0–I.1, constructs the full outgoing
inverse by truncating at a sphere with its ENTIRE outgoing DtN and
proves the actual Eulerian shape derivative
dot U_A[f]=-E_A^+(q_A f). Its load is the same fixed original plane.
Apply this separately to D and B. Since R=U_B-U_D, differentiation
gives L as in S. The two weak inverses are those of the complete
physical domains; neither is replaced by a cavity or finite-mode inverse.

Both L and -R are outgoing on G_B. Their traces coincide exactly when
A(q_D f_D)-q_B f_B=T. Exterior Dirichlet uniqueness proves that trace
equality is equivalent to equality of the whole outgoing fields on G_B.
Equality in the fixed master X also implies this equality: its annular
component gives a nonempty open set of equality, and analytic uniqueness
in the connected G_B completes it. Thus no observer has been weakened.

For injectivity, if A g=0, E_D^+g has zero trace on Sigma and is outgoing
on G_B, hence vanishes there. Connectedness of G_D and unique continuation
make it zero on G_D, and its complete trace g is zero. This holds for
H^s data with s>=4 by the fixed regularity of the same inverse.

Suppose b_f=-T-q_B f_B=A g. On all G_D put H=U_D+E_D^+g. Its trace
on Sigma is -q_B f_B; it has incident part p and an outgoing difference
from p. On G_B, H_f=U_B-E_B^+(q_B f_B) has those same properties and
the same trace. Their difference is outgoing with zero complete trace,
so they agree. Conversely, if H_f continues as specified in S, its
difference from U_D is outgoing on G_D and has trace g. The full solver
therefore gives H_f-U_D=E_D^+g, and restriction to Sigma gives A g=b_f.
The continuation is unique by the same connected-domain uniqueness.

Taking g=-q_D f_D establishes the exact equivalence, including its sign.
The module test is substantive. On the set q_D!=0 it says that -g/q_D
is real. At a zero, it additionally asks that this quotient extend
smoothly and that the identity hold there. For example at an actual
transverse zero, the q_D chart from P6 identifies q_D with z1+i z2.
The smooth g=1 cannot have the form -q_D f_D even with complex continuous
f_D. More generally the equality Im(conjugate(q_D)g)=0 and pointwise
vanishing at the zero are not substituted for smooth divisibility.
The criterion deliberately retains the full module, rather than a
finite list of formal jets. It applies at EVERY inner zero and, in the
equivalent outer formulation, at EVERY zero of q_B.

The independent analytic outer class is legitimate: differentiating
its absolutely convergent Fourier series shows, for every fixed j,

 ||f_B||_Cj(Sigma)<=C_(Sigma,j) j! rho_a^(-j)||f_B||_(rho_a,m),

after replacing the geometric constant by a finite larger one if needed.
Indeed t^j exp(-rho_a t)<=j! rho_a^(-j), and derivatives of the fixed
torus parametrization and its inverse account for the displayed constant.
No inverse of A occurs in this definition or estimate. The norms and
positive strip widths needed for a particular profile are not asserted
uniform over all ordinary analytic profiles.

## P8. The physical coupled flux test and what it can decide

On G_B the outgoing field E_B^+T is U_D-U_B. Differentiating its
complete trace gives exactly

 r_D=q_B+Lambda^+T.                                      (P8.1)

Apply native 3079f11ab880c409 only with its balanced imaginary profile
set to zero. Its ordinary-inner identity for K(f_D,0)=-A(q_D f_D) gives
ell_D(A(q_D f_D))=0 with lambda_D=i(r_D-Lambda^-T). The same accepted
identity gives ell_D(T)=-Pi_D. Its normal, area and full FF4 conventions
are exactly those in S. This does not use its enlarged-control cokernel
classification, weak density, or the different outer multiplier r_D.

For completeness the cancellation in the flux identity can also be
seen directly. Green's identity for U_D in B\closure D has no imaginary
inner boundary term because U_D=0 there. Hence
Im integral_Sigma conjugate(T) r_D=0. The adjoint relation
(Lambda^+)^*=Lambda^- and the complete outgoing flux give
Im integral conjugate(T) Lambda^-T=-Pi_D. Consequently

 ell_D(T)=Im integral T conjugate(r_D-Lambda^-T)=-Pi_D.

Here Pi_D=k||F_(E_B^+T)||²/(16pi²), not a truncated angular flux.
The inner identity is also the shell Green identity applied to U_D
and E_D^+[-q_D f_D]; its inner integrand is a real multiple of |q_D|²,
and the incoming DtN term cancels the outer outgoing boundary pairing.

The actual outer contribution is

 ell_D(q_B f_B)=integral f_B Re(q_B conjugate(lambda_D))
              =integral f_B Im(q_B conjugate(C_rad T)).    (P8.2)

Equations (P8.1)–(P8.2) prove every equality in (C3). P4–P5 show T!=0
for this actual geometry: T=0 would make U_D itself an excluded
continuation of U_B. The complete outgoing flux and exterior uniqueness
therefore give Pi_D>0.

If delta_B==0, ell_D annihilates both lanes in (C1) and ell_D(T)<0.
This is an actual continuous real functional on H^(1/2)(Sigma), with
smooth density. It also has a direct continuous master-X representation,
without converting an outer observation back to an inner trace. Set
gamma=k/(16pi²), beta=2gamma, and F_T=F_D-F_B. For an outgoing field w
on G_B with trace v, native edce part 1 applied to the ACTUAL B gives

 integral_Sigma v conjugate(q_B)
          =F_w(d)-i beta integral_S² F_w conjugate(F_B).

The same native skew Green identity and (Lambda^+)^*=Lambda^- give

 integral_Sigma v conjugate(C_rad T)
          =-i beta integral_S² F_w conjugate(F_T).

Taking imaginary parts and adding yields

 ell_D(v)=Im F_w(d)-beta Re integral_S² F_w conjugate(F_D). (P8.4)

Point evaluation is bounded on H²(S²), so (P8.4) is continuous in the
unchanged master X. It uses the full physical far field F_D, not only
F_B or a chosen finite list of outgoing modes. For the outer lane,
edce applied to B also gives ell_B(q_B f_B)=0, and hence

 integral_Sigma f_B delta_B
       =-beta Re integral_S² F_(E_B^+(q_B f_B)) conjugate(F_T). (P8.5)

Thus delta_B==0 is exactly orthogonality of the actual mismatch to
every real outer tangent far field. Neither small seed error nor the
R47 continuation obstruction proves this orthogonality. Formula (P8.4)
is an evaluated separator ONLY if that additional test holds; no such
full-lane evaluation is claimed in this round.

If delta_B is not identically zero, at least one real trigonometric
polynomial b(theta,phi) has I_b=integral_Sigma b delta_B!=0. To see this
without a density assertion on a changing surface, write the integral
in torus coordinates with the positive area factor a(R0+a cos theta).
If it vanished for every sine, cosine and constant, every Fourier
coefficient of that smooth weighted density would vanish. Convolution
with the elementary product Fejer kernels would then give zero while
converging uniformly to the density, a contradiction. Choose any such
mode and set

                 f_B=(Pi_D/I_b)b.                       (P8.3)

It is real, lies in every finite-width weighted analytic space, and
satisfies (C3) exactly. Its norm is (Pi_D/|I_b|)||b||_(rho_a,m). This
denominator is actual data, with no proved positive lower bound here.
Equation (P8.3) pays ONE scalar; it does not solve the domain/divisor
conditions of P7. The native record supplies no evaluation of delta_B
on the new R47 design. We have not found one in this round.

## P9. Finite azimuthal extraction on the actual connected fluid

We now test a real outer class rather than replacing it by free complex
data. Rotations about e3 preserve B and the original plane. Thus U_B and
q_B are invariant. The complete exterior inverse E_B^+ commutes with
these rotations: pull back a solution by a rotation, check its boundary
trace, unchanged PDE and outgoing condition, then use uniqueness.

For (F1), write v_l=E_B^+(q_B f_l(theta)exp(il phi)). On G_B it obeys
J v_l=il v_l, by this covariance, and the finite sum of all v_l is
E_B^+(q_B f_B). No angular component of the physical far field is
discarded by this identity. It is an exact decomposition of that field.

Assume for contradiction that H_f has a homogeneous continuation H on
all G_D, with NO restriction on its inner trace. Define on the same
G_D the finite differential expression H0=P_M(J)H. The commutator
[Delta,J]=0 follows by cancellation of the two mixed derivative terms;
therefore H0 solves Helmholtz on G_D. Interior analyticity justifies
all derivatives independently of any regularity at the inner wall.
On G_B the factors in P_M kill every nonzero mode present and preserve
the zero mode, giving

                H0=U_B-v_0 on G_B.                      (P9.1)

The operator JH0 also solves Helmholtz and vanishes on G_B. Connected
unique continuation yields JH0=0 on G_D. This is a differential identity
on a fixed domain. In particular it makes no assertion that rotations
preserve D or G_D.

Assume the actual zero-mode response v_0 has the deep continuation in
S §3. Its continuation, denoted v_0,deep, is rotationally invariant:
apply J and connected unique continuation on G_(3/k). Put
W0=W_3-v_0,deep there. It agrees with H0 on G_B and hence on Q_D.

Restrict H0 to K_* and define h0(rho,z)=H0(rho e1+z e3) on the
meridian disk (rho-R0)²+z²<(4/k)². The shorter azimuthal arcs in this
ball stay in the ball, since the distance formula is
(rho-R0)²+z²+2rho R0(1-cos phi). JH0=0 therefore proves that
H0=h0(rho,z) on K_*. Differentiating the Cartesian Helmholtz equation
in these coordinates gives h0_rhorho+rho^-1 h0_rho+h0_zz+k²h0=0.
Consequently h0(rho(x),x3) defines a homogeneous analytic field on ALL
C_(4/k), where rho>28/k, and agrees with H0 on the actual ball.

There is a nonempty open set Q_D intersect K_* by P6.5. On it the
core field equals W0. The full overlap of C_(4/k) and G_(3/k) is the
connected annular torus 3/k<r<4/k. Both fields are analytic homogeneous
there and agree on that open subset, so they agree on the whole overlap.
Their domains cover R³. They glue to an entire field E with
E=U_B-v_0 on G_B. Its scattered part E-p is entire and outgoing,
because v_0 is the actual full outgoing solver output on G_B.

The imaginary Green identity on a large ball and full FF4 flux imply
F_(E-p)=0; Rellich and analytic uniqueness imply E=p, just as in P4.
Taking the complete trace on Sigma now gives

                         p=-q_B f_0.                    (P9.2)

Section P10 proves that this is impossible for any real f_0. This
establishes the restricted coupled obstruction, even with arbitrary
complex inner trace. It does not derive (P9.1) by applying a nonlocal
mean to a field only known on the drilled domain.

For the unconditional family (F2), direct differentiation gives
w=c(partial_d U_B-ik U_B). The incident terms cancel exactly, so w is
outgoing. Since U_B=0 on Sigma, its tangential gradient is zero and
Tr_Sigma w=c q_B N·d. Complete uniqueness gives w=v_0. Differentiating
W_3 produces its single-valued homogeneous continuation on G_(3/k).
Thus every needed premise in this family is paid internally. All outer
translations are included because

 a_vec·N=a3 sin theta+cos theta(a1 cos phi+a2 sin phi).

There is no need to constrain the corresponding inner velocity to a
translation. The result allows every ordinary inner velocity, and even
every complex complete inner trace. For M=0,c=0 it includes the old
bare obstruction, but the other cases are new coupled tests.

## P10. Entire cancellation fails the physical outer phase

The total-field zero condition on Sigma gives
s_B=E_B^+(-p|Sigma). Therefore

 q_B=partial_N p-Lambda^+(p|Sigma).

The divergence theorem inside B gives
integral_Sigma conjugate(p)partial_N p
=integral_B(|grad p|²-k²|p|²)=0, since p is the unit plane.
The outgoing flux of E_B^+(p|Sigma)=-s_B is

 Im integral_Sigma conjugate(p)Lambda^+p
                  =k||F_B||_L2(S²)²/(16pi²).

Subtracting proves (E1). This number is strictly negative: otherwise
s_B has zero far field, hence is zero in G_B, whereas U_B=p cannot
have zero trace on a nonempty wall because p never vanishes.

If p=-q_B f with f real, the integrand conjugate(p)q_B=-f|q_B|²
is real everywhere, including zeros. Its imaginary integral is zero,
contradicting (E1). No assumption that q_B is nonvanishing is needed.
This proves the last step in P9.

It also independently tests the explicit affine cancellation proposed
by the original source identity U_D=p-E_D^+(p|Gamma). That identity
gives T=p|Sigma-A(p|Gamma). Choosing q_B f_B=-p would make
-T-q_B f_B=A(p|Gamma), so the combined affine datum WOULD be in Y_s.
But that proposed f_B is not real, by (E1). Even if one allowed such
a nonphysical outer trace, injectivity of A fixes g=p|Gamma. P6 gives
actual conormal zeros of D, where g!=0, so g=-q_D f_D also fails for
every continuous complex f_D. This refutes that explicit cancellation,
not all affine cancellations.

More generally any continuation H_f that is entire must equal p:
H_f-p is entire outgoing. Thus no real physical f_B can yield such
an entire continuation. A successful full coupled correction, if one
exists, would have to be defined on G_D without the entire extension
forced in P9. This is precisely where the restricted proof has force.

## P11. An actual range countertest to infinite azimuthal averaging

First locate a material point with an orbit entering K_*. Take a small
open ball Z about -x0 whose closure lies in C_(1/k). It is disjoint
from closure K0 and the control support. The finitely many fixed smooth
route arcs are compact and have empty three-dimensional interior; their
union cannot fill Z. Choose y in Z off every route. It has positive
distance from their union, from the housing boundary, from K0 and from
the controls. At this INITIAL finite design impose one additional
geometric threshold on h: the literal radii and rounding neighborhoods
are smaller than half these distances. This is an eventual positive-h
condition; no row, route, mode, source or later frozen parameter changes.
Then y lies in the actual material D. For any already frozen instance,
the assertion below only needs the directly checkable condition y in D
and its orbit meeting K_*; no retroactive h change is permitted.

Let rho_y=sqrt(y1²+y2²), z_y=y3. Its orbit is the circle
C_y={(rho_y cos alpha,rho_y sin alpha,z_y):alpha in R/2pi Z}.
Because r(y)<1/k, the point y0=rho_y e1+z_y e3 belongs to K_*.
The outgoing fundamental field

 phi_y(x)=exp(ik|x-y|)/(4pi|x-y|)

is smooth homogeneous on all G_D and up to Gamma, since y is interior
to D. It is E_D^+g_y for the complete smooth trace g_y=phi_y|Gamma.
Its trace on Sigma lies in every Y_s and is analytic there.

For an exterior point x, average phi_y over rotations of x about e3.
Changing the angular variable gives exactly the ring field

 V_y(x)=(1/(2pi)) integral_0^(2pi)
  exp(ik|x-(rho_y cos alpha,rho_y sin alpha,z_y)|)
  /(4pi|x-(rho_y cos alpha,rho_y sin alpha,z_y)|) d alpha.   (P11.1)

It is a homogeneous outgoing field off C_y; on G_B its trace is the
azimuthal mean of A g_y. This averaging is only a mathematical test
of a proposed operator, not averaging the physical observation or
replacing the original incident plane.

The real part of (P11.1) is unbounded near y0. To check this directly,
take x_epsilon=(rho_y+epsilon)e1+z_y e3, epsilon>0. For small alpha,
the distance squared is
epsilon²+2rho_y(rho_y+epsilon)(1-cos alpha).
Choose fixed alpha0>0 small enough that the distance on
|alpha|<=alpha0 is less than pi/(3k) for all sufficiently small
epsilon. There cos(k distance)>=1/2, and distance is at most
sqrt(epsilon²+C alpha²), with a finite positive C. Integrating over
epsilon<=|alpha|<=alpha0 yields a positive multiple of
log(alpha0/epsilon). The remaining part of the circle stays uniformly
away from x_epsilon, so its contribution is bounded. Hence
Re V_y(x_epsilon) tends to +infinity. Since y0 is inside K_*, the
points x_epsilon and a neighborhood of y0 lie in the actual fluid.

Suppose the mean trace nevertheless equaled A g for some H^s trace g.
Then E_D^+g and V_y agree on G_B by outgoing uniqueness. The open set
G_D\C_y is connected: join two of its points by a polygonal path in
the connected open G_D; compactness gives room for finitely many
small perturbations; a one-dimensional circle in three dimensions
can be avoided by choosing each segment/vertex off its two-dimensional
incidence set. Endpoints can be connected inside small balls missing
the circle. Thus analytic uniqueness gives E_D^+g=V_y on G_D\C_y.
The former is smooth near the fluid point y0, whereas the latter is
unbounded along x_epsilon. This is impossible. Therefore

                azimuthal_mean(A g_y) notin Y_s.         (P11.2)

The trace A g_y cannot have finitely many azimuthal modes, because
the finite differential projection P_M(J) would supply exactly such
a continuation of its mean. In fact its analyticity on Sigma follows
directly from its positive separation from y. This is an actual
analytic-data counterexample to preserving the propagation range by
azimuthal averaging, not merely a formal series with poor convergence.

Consequently a limit of the finite operators in P9 cannot be applied
to arbitrary actual-domain fields without an independently proved
domain and convergence theorem. Analyticity of an outer profile by
itself does not give such a theorem. This counterexample does NOT
assert that the trace of phi_y has the physical phase q_B f_B, or
that the full coupled equation is soluble. Its only job is to refute
the attempted infinite-mode projection step while keeping the complete
actual solver and domain.

## P12. Outcome of the direct attempts and the exact unpaid alternatives

The first attempt was to transport R47 by asserting JH_f=0. The full
equation shows JH_f=-E_B^+(q_B Jf_B) on G_B; this vanishes only for
axisymmetric f_B. Even then, the continuation of the new outer response
to G_(3/k) must be proved before annular gluing. It is not supplied by
the shallow boundary analyticity or by native b0 at radius 237/(50k).

The second attempt was to isolate the mean by Fourier averaging. The
finite differential extraction P9 succeeds and gives the proved
restricted obstruction. P11 refutes the claimed range invariance
needed for an unrestricted averaging extension. Taking larger M and
passing to a limit therefore has a concrete missing domain bound,
not a removable formal truncation error.

The third attempt was the explicit original-plane affine cancellation.
P10 checks it against the ACTUAL physical q_B and finds the strict
flux contradiction before the additional inner zero obstruction.

The fourth test is the physical coupled dual from P8. Its density is
explicit and tied to both complete inverses. The new finite design
does not come with a proof that delta_B vanishes identically, nor a
nonvanishing estimate or a paid divisor solution. At delta_B!=0 the
scalar can be met by (P8.3), which still leaves the complete domain
and phase problem. There may be further ordinary-control annihilators;
the enlarged-control count in native3079 cannot exclude them here.

For the full requested analytic class the current exact alternatives
remain: exhibit f_B passing P7 with an actual smooth real inner quotient,
or evaluate an actual separator that annihilates both full real lanes.
Neither has been completed. In particular this packet is not a proof
that real analytic outer motion removes the obstruction, and is not a
proof that the obstruction survives all such motion. It does exclude
the explicit finite-mode class in S §3 and the entire-field mechanism.
No general analytic hypothesis is smuggled into that restricted scope.

All old R47 and accepted first-H source packets remain unchanged. The
full master observer, one coefficient-one incident plane, positive h,
complete inverse and actual geometry are retained. There is no new
gate, actor, automatic continuation or original equal-FF4 pair.
