# Proof of the entire actual-cavity consumer

execution_backend: PHAROS. Worker stage11r2a, R34. Symbols and
quantifiers are defined in S.md. The complete R47 proof is retained
with definition/status clarifications recorded in CORRECTION_LEDGER.md.
All claims below are internal steps of this single proposition.
No author finding or independent advice is an accepted predecessor.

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
method. Its result at minor radius 237/(50k), accepted previously
as native b0d83d237e1e7fff, is not extended by citation.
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

Assume a field H as in S2 exists. Interior elliptic regularity and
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
with Y_j=sqrt(3/(4pi))omega_j and q0=Nk j1'(z1)<0.
In this cavity-mode formula N is the positive L² normalization constant;
the norm denoted by N in P6.1 is a different, explicitly defined norm. These are the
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

Here Psi_±(s)=x0+R_cav(s1,s2,±sqrt(1-|s|²)), and choose
0<r_m<1/4 so |s|<=2r_m stays in the protected spherical patches.
The C¹ norm is the maximum of the function supremum and the
supremum of its real derivative operator norm.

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

## P7. Why arbitrary older routes do not inherit this access certificate

This is a counterexample to a GEOMETRIC implication, not a field
nonextension certificate for a different design. Keep the same
housing, cavity, finite nonzero rows and separated endpoint data.
Do not require gamma_* to remain radial; this is another INITIAL
route choice, never a change of a frozen geometry.

In C\closure K0 choose finitely many distinct points on the opposite
side of the core circle, all with r=2/k and positive distance from
K0, the housing wall and the protected control region. For each
route require a short middle straight segment through its chosen
point, and prescribe a transverse middle disk. These finite
segments and disk neighborhoods can be chosen mutually separated.
Join their ends to the original normal end collars by the finite
polygonal general-position construction in P6.3. Embedded disjoint
arcs with positive nonlocal tubular radii result. Smoothing corners
away from the prescribed middle segments preserves them. The
original length-adjusted beta_p formulas remain finite and valid.

Choose positive h so small that each full transverse tube disk
at its prescribed middle point lies in a ball of radius 1/(4k)
there, and hence in {r<9/(4k)} subset {r<3/k}, using the
1-Lipschitz property of distance to the core circle. Keep all
these cuts away from junction rounding and all other fluid tubes.
The actual cavity and complete exterior of C are the two nodes
joined by these disjoint tubular handles. Cutting every handle
at its middle disk leaves disjoint inlet and outlet pieces: no
two handles meet away from their respective cavity/exterior ends,
and no cut lies in K0 or near a rounded junction. Every continuous
fluid path from K0 to the exterior of C must cross one of these
full transverse disks. This can also be read directly in each
embedded tube's arclength coordinate; a path between its two ends
passes the fixed middle coordinate, and no other escape across
its material side wall exists.

The entire middle disks are absent from G_(3/k). Thus in this
legal complete positive-h fluid, the component of G_D intersect
G_(3/k) containing G_B cannot meet K_*. Nevertheless G_D itself
is connected through all the positive tubes. Rounding only at the
ends and controls away from the tubes do not change this conclusion.
All finite source constraints can still be met with the same rows
and recomputed INITIAL lengths/beta values; the physical theorem
applies after an independent small-positive-h selection.

Consequently the native allowance of arbitrary disjoint routes,
or connectedness of the whole fluid, does not establish (ACC).
This example does NOT claim H exists there. It prevents extending
the present branch comparison to every older frozen route without
examining its actual access, or proving a further analytic theorem.

## P8. What has and has not been reduced

For any fixed older D, the two explicit sufficient tests are
K_* subset G_D and a path from G_B to K_* in G_D intersect G_(3/k).
If both are supplied, the whole P4-P5 obstruction applies without
changing any row, route, h or field. This is stronger than the
historical conditional singularity advice: no physical singularity
at a prescribed locus is required, the actual exterior continuation
is constructed, and the entire core-filling/gluing contradiction
is proved. For the initial radial design both tests are paid.

For an older unspecified or inward-dipping route network this
packet does not identify the component Q_D beyond its definition.
The unexamined access test cannot be replaced by connected G_D.
The existing deep radius 237/(50k) alone would not reach K0 at all:
r(x)<=|x-x0|<z1/k<237/(50k) on K0; here
z1<3pi/2<33/7<237/50, using pi<22/7. The new internal depth and
the actual overlap mechanism are both needed for this consumer.

The obstruction concerns the bare target T in the complex trace
range A_s H^s. A two-wall equation can instead ask whether
-T-r_out sigma lies in that range, and the physical residual
derivative uses the actual q_B. None of those targets is analyzed
by substituting T into P5. No global torus uniqueness result,
positive residual floor uniform in the initial design, failure of
the accepted first-H theorem, or impossibility of renewal follows.
This is the entire conclusion submitted for the one authorized whole
native review; correctness is determined by that review.
