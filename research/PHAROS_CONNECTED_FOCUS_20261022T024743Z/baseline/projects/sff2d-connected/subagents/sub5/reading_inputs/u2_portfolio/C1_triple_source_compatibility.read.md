# C1: complete-source compatibility at the triple annulus

Author research, UNVERIFIED. No native gate was authorized this round.
This is a construction-screening result and a conditional operator reduction,
not an original counterexample or a general uniqueness theorem.

The C3 annulus is useful because its complete resonant cluster is explicit.
It is not a useful *small perturbation* seed for the original plane. The
finite obstruction below uses all three cluster states, allows arbitrary
complex coefficients, and persists when one state is split off. It is
therefore stronger than observing that the particular auxiliary field q0 is
different from p. A redesigned pair of genuine wall directions can move
both real components of this obstruction, but its single bounded linear
prediction fails the remaining source tests and is not a near-root.

## 1. Fixed input, whole source, and finite moments

Normalize k=1 and d=e1. The incident field is always p(x)=exp(ix1), with
coefficient exactly one. Physical coordinates are x=k^{-1}O y, Oe1=d;
the far field changes by k^{-1/2}F_norm(O^T theta). No incident parameter
is introduced in the arguments below.

Let D be the bounded interior of a smooth Jordan curve Gamma, and let
Omega contain closure(D), with outer boundary Sigma. Both complete
exteriors are connected. The material-to-fluid normals are nu_D,nu_Omega.
Set Phi(Gamma,Sigma)=U_D|Sigma, where U_D=p+s_D is the complete physical
sound-soft field. For q_D=partial_nu_D U_D and

    S_Gamma q(x)=(i/4) integral_Gamma H_0^(1)(|x-y|)q(y) ds_y,

the exact full-source formula is U_D=p-S_Gamma q_D outside D and

                       S_Gamma q_D=p inside D.              (1)

One way to check the signs is to extend U_D by zero through Gamma. Its
distributional (Delta+1) is q_D delta_Gamma, whereas the single layer has
distributional (Delta+1) equal to -q_D delta_Gamma. Their sum is regular
and has incident field p with outgoing remainder; outgoing uniqueness
identifies it with p. This derivation retains the complete source, including
its imaginary regular kernel part. It makes no interior nonresonance assumption.

Fix an origin with B_R(0) compactly contained in D. For any smooth complex
density q on Gamma define the following COMPLEX, linear source moments:

    I_0(q)=(i/4) integral_Gamma H_0(|y|)q(y) ds_y,
    I_nc(q)=(i/2) integral_Gamma H_n(|y|)cos(n arg y)q(y) ds_y,
    I_ns(q)=(i/2) integral_Gamma H_n(|y|)sin(n arg y)q(y) ds_y, n>=1.
                                                               (2)

Here and below H_n=H_n^(1). Graf's addition formula gives the convergent
regular expansion, for |x|<dist(0,Gamma),

    S_Gamma q=I_0(q)J_0(r)
       +sum_(n>=1) J_n(r)[I_nc(q)cos(n theta)+I_ns(q)sin(n theta)]. (3)

These are full source integrals, not coefficients of a truncated density.
For the original plane (1) forces

             I_0(q_D)=1, I_nc(q_D)=2i^n, I_ns(q_D)=0.          (4)

The expansion of p follows either from its Fourier integral or the Bessel
generating function. Since every J_n has a nonzero leading Taylor term,
the moments characterize equality of the regular fields on a disk.

For completeness, the necessary condition used below has an exact converse.
Let V be a complex Dirichlet eigenfield with eigenvalue one on
A=Omega\closure(D), and put q=partial_nu_D V on the inner wall. If all
moments (4) hold, then S_Gamma q=p on a disk inside D. Extending V by zero
only through the inner wall, V+S_Gamma q is regular throughout Omega and
equals p on that disk. Unique continuation gives V=p-S_Gamma q on A.
The latter formula extends as an outgoing correction of p to the entire
exterior of D, vanishes on both complete walls, and is its physical field.
Thus the full spectral/source system is equivalent to Phi=0. The FOUR
moments retained below are only necessary equations in that exact system.

## 2. The exact circular cluster and its normalization

For a>0 set

    phi_m(r;a)=J_m(r)Y_m(a)-Y_m(r)J_m(a),
    b_(m,j)(a)=the j-th zero of phi_m to the right of a.

Choose a=a_* at the intersection b_(0,2)(a)=b_(3,1)(a), and put b equal
to that common radius. The following justification also removes ambiguity
about which intersection the diagnostic is approximating.

As a decreases to zero the two radii tend to j_(0,2) and j_(3,1), and the
first is smaller. One verification of this strict ordering uses the Bessel
recurrence at x=j_(0,2): J_3(x)=(8/x^2-1)J_1(x)>0. Here
j_(1,1)<j_(0,2)<j_(1,2), J_1(x)<0, and x>pi>sqrt(8).
Also j_(3,2)>j_(0,2); hence J_3 has not yet crossed its first zero.
The zero ordering and strict simplicity are the positive-real Bessel
properties in DLMF 10.21, in precisely these integer orders.
The bound j_(1,1)>pi also follows directly: v=sqrt(r)J1(r) on
(0,j_(1,1)) has zero endpoint values and solves
-v''+3v/(4r^2)=v. Its positive potential and the Dirichlet Poincare
inequality imply 1>pi^2/j_(1,1)^2.
After v=sqrt(r)phi_m, the radial equation has potential
(m^2-1/4)/r^2. Comparison on fixed-length intervals gives
b_(m,j)(a)-a -> j*pi as a tends to infinity. The difference of the two
radii therefore changes from negative to positive, so an intersection exists.

At a zero b, set E_m=H_m(b)/H_m(a). It is real and nonzero: the real
vectors (J_m,Y_m) at a and b are proportional, and their Wronskian prevents
either vector from vanishing. The endpoint differentiation identity is

          b_(m,j)'(a)= a phi_m'(a)^2/[b phi_m'(b)^2]
                     = b |E_m|^2/a.                         (5)

The first equality follows by differentiating the zero-endpoint radial
equation and integrating its Wronskian; the second uses
phi_m'(a)=-2/(pi a), phi_m'(b)=-2/(pi b E_m).

For fixed 0<a<b, |H_n(b)/H_n(a)| strictly decreases as n>=0 increases.
Here is the needed proof rather than an appeal to a numerical table.
Nicholson's formula writes its square as the average of
R(t)=K_0(2b sinh t)/K_0(2a sinh t), with positive weight
K_0(2a sinh t)cosh(2nt)dt. The modified-Bessel integral gives K_1>K_0>0.
For f(x)=x K_1(x)/K_0(x), its differential equation gives
f'(x)=x[(K_1/K_0)^2-1]>0. Consequently R is strictly decreasing.
For n2>n1>=0, cosh(2n2 t)/cosh(2n1 t) is strictly increasing on t>0
(differentiate its logarithm and use the increase of n tanh(2nt)).
The covariance identity obtained by integrating
[R(t)-R(s)][w(t)-w(s)] against two copies of the n1 probability weight
then makes the average strictly smaller at n2. All integrals converge.

At every intersection, (5) gives

      (b_(0,2)-b_(3,1))'=b(E_0^2-E_3^2)/a>0.               (6)

There can be at most one zero: after an upward simple crossing, returning
to the negative side would require a zero that is not an upward simple
crossing. Thus the selected intersection is unique. This is an author
derivation; the floating root below is not an interval certificate for it.

Separation of variables exhausts the real eigenvalue-one kernel of the
annulus A0={a<r<b}:

        K0=span_R{phi_0, phi_3 cos3theta, phi_3 sin3theta}.    (7)

Indeed lambda_(0,2)=lambda_(3,1)=1; for m=1,2 the first eigenvalue is
below one and the second is above one, by strict comparison in m^2/r^2.
For m>=4 the first is above one, and higher radial states are above their
first. The remaining m=0,3 states are excluded by radial simplicity.
The bound (m^2-9)/b^2 for the high-order separation and discreteness of
the finitely many low states give a positive gap from the rest of the
COMPLETE spectrum. This is a three-dimensional kernel, not a chosen doublet.

Use the following complex basis of its complexification:

    v_0=phi_0/[-iH_0(a)],
    v_c=phi_3 cos3theta/[-iH_3(a)],
    v_s=phi_3 sin3theta/[-iH_3(a)].                           (8)

All three inner radial derivatives are the corresponding multiple of
gamma=-2/(pi a). Formula (2) gives

    (I_0,I_3c,I_3s)(partial_nu v_j)=the j-th coordinate vector,
    I_1c(partial_nu v_j)=0.                                 (9)

Thus every possible matching field at the circular point would have
coefficients c=(1,-2i,0), from the three indicated ORIGINAL-plane moments,
but would have dipole zero instead of 2i. The free auxiliary zeta and chi
from the C3 seed have not been frozen or used as incident parameters.

## 3. Whole-cluster continuation and a finite signed incompatibility

Fix sigma>0 and s>=6. For real periodic h let

    ||h||_(A_sigma^s)^2=sum_n e^(2sigma|n|)(1+|n|)^(2s)|h_n|^2,
    X=A_sigma^s(R) x A_sigma^s(R).

Consider radial walls r=a+h_a(theta), r=b+h_b(theta) for h in a sufficiently
small ball of X. Explicit smallness conditions include
||h_a||inf<a/4 and ||h_a||inf+||h_b||inf<(b-a)/2. They ensure positive
radii, strict containment, positive separation, analytic embedded Jordan
walls and connected complete exteriors. Choose a fixed smooth radial
interpolation T_h from A0 to the deformed annulus Ah, whose radial
derivative stays positive. T_h extends to both walls and depends smoothly
on h in C^4; its interior Jacobian is denoted J_h.

Use the unitary pullback w -> J_h^(1/2) w composed with T_h. It transports
the complete Dirichlet Laplacian to a real self-adjoint operator L_h on
L2(A0), with the common domain D=H2(A0) intersect H1_0(A0). Its explicit
change-of-variables coefficients give

        ||L_h-L_0||_(D->L2)<=C_T ||h||_(C4 x C4),            (10)

where D uses its H2 norm. Choosing C4 avoids an unaccounted derivative
of the Jacobian multiplier. All constants here are fixed at A0.

Let r0>0 be smaller than half the distance from 1 to the other spectrum.
On the circle |z-1|=r0 define

    R0(z)=(z-L0)^(-1), C_R=sup ||R0(z)||_(L2->D),
    e=||L_h-L0||_(D->L2) C_R < 1/2.

The inverse exists on this ENTIRE contour by the norm-convergent series

    (z-L_h)^(-1)=R0(z)[I-(L_h-L0)R0(z)]^(-1).

Consequently the exact spectral projection

    P_h=(2pi i)^(-1) integral_(|z-1|=r0) (z-L_h)^(-1) dz

satisfies

          ||P_h-P_0||_(L2->D)<=r0 C_R e/(1-e).              (11)

Shrinking the ball so that the L2 norm difference is below one makes its
rank three: the restriction of one projection to the range of the other
is injective, in both directions. Every eigenfunction at eigenvalue one
belongs to range(P_h). We have never inverted the third split eigenvalue.

Define v_j(h) on Ah by pushing P_h v_j back to the physical annulus,
and q_j(h)=partial_nu_Dh v_j(h)|Gamma_h. These are a basis of the whole
three-dimensional cluster; they need not individually have eigenvalue one.
Their complete single-layer moments are well defined. Set

    M(h)_ij=I_i(q_j(h)), i in {0,3c,3s}, j in {0,c,s},
    d(h)_j=I_1c(q_j(h)), v=(1,-2i,0)^T.                    (12)

The trace H2->H^(1/2) for the normal derivative and the smooth moment
kernels on the source wall imply continuity of M,d. More explicitly,
the pullback of (2) is a bounded linear functional of the fixed-domain
H2 field, with coefficients depending continuously on h in C4. Combining
this observation with (10)-(11) yields finite fixed constants C_M,C_d
such that

    ||M(h)-I|| <= C_M [||h||C4+r0 C_R e/(1-e)],
    ||d(h)||   <= C_d [||h||C4+r0 C_R e/(1-e)].             (13)

These are bounds on full continuous operators, not sums over three
unperturbed modes. The normal derivative of P_h v_j includes every
complementary spectral state. The constants have not been evaluated
numerically in this round; a named numerical parameter radius is not claimed.

For every h with ||M-I||<=eta<1, define the exact finite residual

          R_1(h)=2i-d(h)M(h)^(-1)v.                         (14)

If Phi(h)=0, the actual annular field lies in range(P_h); (4) and the
three normalization rows force its coefficients to be M^(-1)v. Its dipole
therefore forces R_1(h)=0. This is an exact finite necessary equation of
the COMPLETE ORIGINAL source problem. It is not the derivative of a
different illumination and not a replacement for all the source equations.

Since |v|=sqrt(5),

       Im R_1(h) >= 2-||d(h)||sqrt(5)/(1-eta).              (15)

In particular the explicit operator box

     ||M-I||<=1/2,       ||d||<=1/(2sqrt(5))                (16)

has Im R_1>=1 and contains an open shape neighborhood of the circular
point by (13). There is no original matching root in this box.
Equivalently, the four-row augmented determinant is

    det [[M,v],[d,2i]]=det(M)R_1,

and its normalized imaginary part has the stated strict margin. This is
a finite source separation test; it is NOT an assertion that d defines
the whole cokernel of D Phi.

An exact finite spectral residual can also be retained. If V_h maps
c in C3 to sum c_j v_j(h), define the Gram matrix G_h=V_h^*V_h and
T_h=G_h^(-1)V_h^*(L_h-1)V_h in pulled-back coordinates. Invariance of
range(P_h) makes (L_h-1)V_h=V_h T_h. Every matching pair must obey

            T_h M(h)^(-1)v=0,          R_1(h)=0,            (17)

as well as every remaining moment from (4). Conversely these equations
with ALL the remaining moments give the full source equivalence in §1.

The C3 path with a split third state and outer epsilon=t^2 tends to h=0.
It therefore enters (16) for all sufficiently small t, regardless of
whether the complete kernel is two or three dimensional. Coefficients
cannot blow up as 1/t to repair the dipole: the exact moment equations
give |c|<=2sqrt(5) in this box. This conclusion is uniform through the
triple point. No numerical upper bound on the permissible t is asserted.

This proves the chosen small-family failure without borrowing C3's
unverified nonlinear SECTION. It does not refute that SECTION or its
free-input inverse. It also does not exclude a finite deformation that
leaves (16), a different spectral cluster, or a nonspectral construction.

## 4. A changed geometrical mechanism: two outer harmonics

The obstruction suggests changing the family, not increasing a finite
least-squares matrix. One can keep the entire triple kernel at eigenvalue
one while allowing independent outer cos(theta),cos(2theta) directions.
These are actual shapes, not additional incident coefficients.

Here is the local spectrum-locking calculation. In the unnormalized real
basis (phi0,phi3 cos3theta,phi3 sin3theta), the inner and outer normal
vectors are

    gamma(1,cos3theta,sin3theta),
    (alpha,beta cos3theta,beta sin3theta),
    alpha=-2/(pi b E0), beta=-2/(pi b E3).

The Hadamard matrix is a integral h_a j_a j_a^T minus b integral h_b
j_b j_b^T. Inner frequencies 0,3,6 span five dimensions of Sym3; their
one relation is -j_a0^2+j_ac^2+j_as^2=0. Adding the outer constant gives
the sixth direction, because |E3|<E0 implies beta^2>alpha^2.
Thus the controls

    h_a=s0+s3c cos3theta+s3s sin3theta+s6c cos6theta+s6s sin6theta,
    h_b=sb+B1 cos(theta)+B2 cos(2theta)                     (18)

have an invertible derivative in the six s variables for the full
symmetric spectral Schur matrix

     K=P T P-P T Q(Q T Q)^(-1)Q T P, T=L_h-1, P=P0,Q=I-P.

The inverse in this formula is the complete complement inverse.
The gap in §2 supplies it for small h. Its kernel reconstruction gives
ker T from ker K. The finite-dimensional implicit function theorem
therefore chooses s=s(B1,B2) with K=0; the complete kernel then has
dimension three. In a fixed nonorthogonal real basis the matrices are
related by an invertible congruence, which does not change this assertion.
Since cos1 and cos2 are orthogonal to 1,cos3,sin3,cos6,sin6,
s(0)=0 and Ds(0)=0. No quantitative radius of this IFT is asserted.

We now compute the exact first variation of the finite SOURCE map (14)
on this family. This is not D Phi[p] at a nonroot: the maps are different.
Their zero sets have the source/spectral relation proved in §1, and the
source map is a necessary original-input test with fixed target (4).

At the base, the three normalization rows select the field whose regular
part is G0=J0(r)-2i J3(r)cos3theta. Define

    E_n=H_n(b)/H_n(a), Delta_n=J_n(b)-E_n J_n(a),
    q_(r,0)=-2i/[pi r H0(r)], q_(r,3)=-4/[pi r H3(r)].

These q_(r,n) are the boundary coefficients of this normalized cluster
field, NOT the full original plane current. For n=1,2,4,5, Delta_n!=0
by the complete spectral classification. If U' has boundary data f_a,f_b
in one such cosine mode, its regular incoming coefficient is exactly

                       (f_b-E_n f_a)/Delta_n.               (19)

This follows by solving the two equations for the coefficients of J_n
and H_n; the H coefficient is outgoing. All the other angular modes of
the variation are retained below, rather than discarding their load.

For general first-order inner amplitudes A1,A2 and outer amplitudes B1,B2,
the nonresonant regular coefficients are

  G'_1=[E1(q_(a,0)A1+q_(a,3)A2/2)
                    -q_(b,0)B1-q_(b,3)B2/2]/Delta1,
  G'_2=[E2(q_(a,0)A2+q_(a,3)A1/2)
                    -q_(b,0)B2-q_(b,3)B1/2]/Delta2,
  G'_4=[E4 q_(a,3)A1-q_(b,3)B1]/(2Delta4),
  G'_5=[E5 q_(a,3)A2-q_(b,3)B2]/(2Delta5).                 (20)

There are no other nonresonant first-order modes. Differentiating the
zero boundary condition gives these data. The first spectral matrix
variation vanishes in these directions, so the differentiated field
solves the homogeneous Helmholtz equation; any added resonant components
are removed by the three normalization equations. This also shows that
(20) is independent of the cluster basis/transport convention.

For the changed outer-only family (18), A1=A2=0. Its dipole columns are

      d1=2i/[pi b H0(b) Delta1],
      d2=2/[pi b H3(b) Delta1],
      G'_1=d1 B1+d2 B2.                                   (21)

They are linearly independent over R. Indeed

  det_R(d1,d2)=Im(conjugate(d1)d2)
             =-|d1|^2 Re(H0(b)/H3(b)) > 0.                (22)

To verify the sign, the recurrence gives
H3/H0=(8/b^2-1)H1/H0-4/b. Here b>j_(0,2)>sqrt(8).
Nicholson's positive integral makes |H0(x)|^2 strictly decreasing, so
Re(H1/H0)=-(log|H0|^2)'/2>0. Thus Re(H3/H0)<0 and also
Re(H0/H3)<0. This is a genuine two-real-component *geometrical*
response at the spectral seed. It does not establish a full shape-range
surjection, a small applied inverse, or satisfaction of the other moments.

Translations have not been counted as extra cokernel controls. If both
walls are translated, the actual original field obeys
U_(D+t)(x+t)=exp(i t1)U_D(x), so both joint translations belong to
the actual trace kernel at a root. In fixed-origin moment coordinates,
translations also translate every moment functional and the target plane
phase. The fixed-origin dipole variation alone cannot be counted as a
new independent physical compatibility parameter. The family (18) fixes
the center of the inner threefold-symmetric wall and moves its outer wall
relative to it. These two B parameters are distinct from the six parameters
already spent locking the spectrum. They would still be included in the
domain of any eventual COMPLETE D Phi; they cannot then be added again
to pay its cokernel.

For small B1!=0, these shapes remove the reverse-isometry defect. The
inner wall has threefold rotation and centroid zero. The outer radial
wall b+sb+B1 cos1+B2 cos2 has nonzero x centroid for sufficiently small
B and B1!=0. Any common isometry fixes both centroids, so its linear part
fixes e1. This explains why this is a changed nonsymmetric mechanism.
It does not remove the finite source obstruction (15) near the base.

## 5. The one bounded probe and its failure

Exactly one DEFAULT pharos compute invocation was used:

    computation/max_C1_triple_moment_probe.py
    computation/max_C1_triple_moment_probe.json

It solves only the specified pair phi0(b;a)=phi3(b;a)=0 near (.3,6.38),
then the specified real 2 by 2 system d1 B1+d2 B2=2i. It makes no radius
or shape sweep, and solves no enlarged least-squares system. The numbers
are floating discovery evidence, not interval statements or proof inputs.

    a approximately 0.2867958565794700,
    b approximately 6.3801644096761931,
    E0 approximately .2446595687582667,
    E3 approximately -.0015335331296400,
    crossing slope difference approximately 1.3315771877128284.

    d1 approximately 1.087638620976984-1.128070838126667 i,
    d2 approximately -.087669582030070+1.474862162539843 i,
    det_R approximately 1.505219549717091.

The unique linear dipole prediction is

             B1 approximately .116487434735415,
             B2 approximately 1.445156118496345.             (23)

The second amplitude is not infinitesimal. Even before the uncomputed
nonlinear spectrum-locking corrections s(B), its other ORIGINAL-plane
source residuals are

    target order2 - G'_2 approximately -2.997449+1.047738 i,
    target order4 - G'_4 approximately  2.000000+.116488 i,
    target order5 - G'_5 approximately  .000003+3.152541 i.   (24)

All orders >=6 also remain required; they have not been dropped because
the present derivative is supported in four nonresonant modes. A full
partial-wave calculation of the ORIGINAL field is separately performed
on the one uncorrected radial trial r=b+B1cos1+B2cos2, with inner radius a.
The safe coefficient-sum separation estimate for that trial is about
4.531725. No spectrum locking is claimed there. The actual trace norms,
in L2(dtheta), are

                 circle seed             trial
    48/512       2.448353844710806        2.564120568744809
    72/1024      2.448353844710806        2.564120568744809

The row labels are retained partial waves/angular nodes. The exact plane
is evaluated directly, and the scattered partial-wave sum uses the actual
disk scattering coefficient -i^n J_n(a)/H_n(a). Resolution agreement is
not a complete error enclosure. This is a full-source diagnostic of one
specified trial, not a certified solution of the spectral or trace map.

Conclusion of the probe: (22) is a positive geometric input, but (23) is
not a viable root candidate. There is no reason to certify its inverse
or to enlarge the table. The exact operator box (16) is excluded; the
finite escape prediction leaves large independent source loads and makes
the original trace larger.

## 6. The actual trace derivative and its positive-width obligations

The separate actual-plane map still has to be reduced at a viable geometry.
For actual q=q_D, complete outgoing Dirichlet transfer E_(Gamma,Sigma),
and g=partial_nu_Omega U_D|Sigma, its normal-graph derivative is

                 D Phi[h,k]=-E(qh)+g k.                    (25)

In a radial chart the outer term is instead
k[(e_r.nu)g+(e_r.tau)partial_s Phi]; its tangential part is retained off a
root. The off-root difference g-q_Omega=Lambda_Omega^+ Phi is also retained.
These are derivatives of the complete fixed-plane solution, not of G0.
They follow by differentiating the zero inner-wall condition: the Euler
derivative is outgoing with boundary value -hq. An implementable complete
source solve is

      [(1/2)I+K'-iS]q=(partial_nu-i)p,

and its derivative includes operator, geometry and right-side variations.
The interior impedance identity proves injectivity without discarding
interior eigenvalues. Exterior Fredholm uniqueness gives the source inverse.

At concentric circles put ell=log(b/a), P_n=exp(-ell|n|),
t_n=H_|n|(b)/H_|n|(a), m_n=t_n/P_n. With the FULL actual coefficients

    f_n=-2i i^|n|/[pi a H_|n|(a)],
    g_n=i^|n|[J_|n|'(b)-J_|n|(a)H_|n|'(b)/H_|n|(a)],

the phase operator is

  L=P^(-1) Im(conjugate(g) E(fh))
   =(2i)^(-1)P^(-1)[M_(g#)E M_f-M_g Ebar M_(f#)],            (26)

where u#(theta)=conjugate(u(conjugate(theta))) in the complex angle.
In Laurent coordinates this conjugates coefficients AND reverses their
indices. Both Fourier signs and function-level conjugation are used.

The appropriate complete circular trace target can be chosen with mixed
widths, instead of asking an outer shape to inherit the annular gain.
Assume g has no real zeros, and choose a small sigma>0 so g#g has no
zeros on a slightly wider closed strip than sigma. This is only a thin
strip condition; real nonvanishing does NOT imply nonvanishing on width
sigma+ell. Define the REAL Banach space

    Y_g={y in A_sigma^s(C): Im(g# y) in A_(sigma+ell)^s(R)},
    ||y||Y_g=||Re(g# y)||_(A_sigma^s)
                   +||Im(g# y)||_(A_(sigma+ell)^s).

Real and imaginary parts here use analytic reflection, not pointwise
complex-angle conjugation. The map y -> (Re(g# y),Im(g# y)) identifies
Y_g with A_sigma^s(R) x A_(sigma+ell)^s(R): reconstruct y=(r+i t)/g#
on the thin strip. Completeness and its norm follow from this isomorphism.
The derivative spaces are

    h,k in A_sigma^s(R),            y=D Phi[h,k] in Y_g.

Here E is an isomorphism A_sigma^s -> A_(sigma+ell)^s. All the displayed
circular f,g and the actual circular residual have factorial Fourier
decay. The real parallel component of gk has thin width sigma, while its
phase component Im(g# gk) is zero. The phase component of E(fh) has the
full width sigma+ell, even after multiplication by the entire g#.
This proves the displayed derivative mapping property. The circular
actual residual lies in Y_g. These are statements at the circles; they
do not supply a nonlinear moving-modulus estimate on a nonsymmetric family.

Under the stated thin-strip nonvanishing, solving (25) for y in Y_g is
exactly equivalent to

      Lh=-P^(-1)Im(conjugate(g)y),
      k=Re[conjugate(g)(y+E(fh))]/(g#g).                    (27)

The reconstructed k has width sigma; no division is asserted on the
wider strip sigma+ell. Without the real nonvanishing condition the phase
equation is only necessary; the original complex equation and its
zero/divisibility conditions must be retained. No such nonvanishing
certificate is claimed here for the new nonsymmetric candidate.

## 7. Full Laurent removal, true finite Schur equations, and the missing data

This section reconstructs the R014 positive mechanism with the CHANGED
actual moving-trace coefficient. It states precisely what a genuine
finite compatibility calculation must evaluate. It is conditional on
ellipticity and on the nonlinear mapping properties specified below;
it does not assert those certificates at the new family.

The complete limiting symbols of (26) are

  a_+(theta)=[g#(theta-iell)f(theta)-g(theta-iell)f#(theta)]/(2i),
  a_-(theta)=a_+^#(theta).

Let H=M_(a_+)Pi_+ + M_(a_-)Pi_-, with strictly positive/negative projections;
the actual mean column remains in the finite block. Suppose a_+ has no
zeros on a strip wider than sigma. Put w=wind(a_+) and choose the periodic
analytic logarithm

         log(z^(-w)a_+)=l0+l_+(z)+l_-(z), z=exp(i theta),

where l_+ has strictly positive Fourier powers and l_- strictly negative
powers. Define

    r(z)=exp(l_-(z)+l_-#(z)),
    b_+(z)=exp(l0+l_+(z)-l_-#(z)).

The multiplier r is real positive on the real circle, and both r,r^(-1)
are bounded on a smaller fixed strip. b_+ and b_+^(-1) have only
nonnegative Fourier powers. The real isomorphism

    W h=h_0+b_+ Pi_+ h+b_+^# Pi_- h

therefore satisfies, on mean-zero inputs,

       r^(-1) H W^(-1)u=J_w u
           =z^w Pi_+u+z^(-w)Pi_-u.                         (28)

Thus the entire Laurent symbol is removed without deleting its winding.
Multiplying by a reciprocal and discarding the missing low output rows
would lose exactly the finite compatibility that matters.

Keep the slowly varying REAL transfer as well. Set R_n=Re(m_n) for all
large |n| and R_n=1 for the finitely many remaining modes; this is a
bounded invertible real diagonal operator, since m_n ->1. From the full
Bessel series and normalized recurrence

  Htilde_n(x)=pi(x/2)^n H_n(x)/(n-1)!,
  Htilde_(n+1)=Htilde_n-[x^2/(4n(n-1))]Htilde_(n-1),

one obtains |m_(n+1)-m_n|<=C/n^2 for large n and superfactorial decay of
Im(m_n). The derivation uses Htilde_n ->-i with uniform boundedness
above and away from zero, and then subtracts the two ratios at a,b.
This is the general fixed-radius version of R014 C004 (4.18).

The identity L=H R+K has a remainder whose positive-frequency coefficient
contains the differences (Re m_(n+beta)-Re m_n)f_beta, rather than the
unfactored difference m_n-1. Terms where a convolution crosses a frequency
sign are paid by the analytic source tails. After (28),

      A=r^(-1) L R^(-1) W^(-1)=J_w+Khat,                  (29)

with its complete mean column included in Khat. For fixed sigma and
a positive reserve strip, the column tail has the form

  ||Khat Q_N|| <= C1/N^2 + C2 exp(-cN)
                     +C3 sup_(n>N/2)|Im m_n| ->0.          (30)

To see the operator bound, split both source convolution indices at N/4.
Where they are smaller, the frequency sign stays fixed and telescoping
the preceding difference estimate gives C|beta|/N^2. Weighted Young
inequality sums |beta| times the analytic coefficients. The other terms
are weighted coefficient tails; taking the norm on a strictly smaller
strip makes them exponentially small, including polynomial weights.
Conjugate negative frequencies obey the same estimate. R^(-1) and W^(-1)
are bounded; W^(-1) preserves each strict frequency half and cannot move
a high input down to low frequencies. This proves the stated tail form.
The constants can be large and have NOT been enclosed here. In particular
the old unfactored >25000 bound has not been reused as a small error.

Choose N>|w| sufficiently large that the high block from |n|>N to
|m|>N+w is invertible by the norm series around J_w. Denote the exact
inverse by B_H. Keep ALL low rows and columns, and define

       S=A_LL-A_LH B_H A_HL,
       b(y)=y_L-A_LH B_H y_H.                              (31)

These are finite matrices/vectors with infinite, convergent corrections;
S is not a finite section of A. The exact statements are

  ker A={ (v,-B_H A_HL v): v in ker S },
  y in range A iff lambda dot b(y)=0 for every lambda in ker S^T,
  Lambda_lambda(y)=lambda dot[y_L-A_LH B_H y_H].             (32)

All vector spaces here are REAL, with conjugate Fourier pairs represented
by cosine/sine coordinates. These Lambda_lambda comprise the entire real
cokernel, not a selected near-null vector. An injective slice is v_low
orthogonal to ker S, together with the corresponding high reconstruction;
no actual kernel direction may be deleted on the basis of a finite rank
guess. Before flux completion, the low row count minus the low column
count is 2w, so dim coker A-dim ker A=2w in this circular elliptic model.
This conditional count is not a certificate of w for the present actual
source, and is not a universal classification at hypothetical roots.

Compose (32) with y -> -P^(-1)Im(conjugate(g)y), r^(-1), and the domain
changes in (27)-(29) to obtain the actual trace-range functionals and
kernel whenever their displayed hypotheses hold. The reconstructed outer
velocity is the second formula of (27). Joint translations of a root
must occur in this kernel; they are real geometric freedoms.

For the nonlinear map there is one exactly completed flux equation.
With b_h=|X_Sigma'|partial_nu U_D, annular Green identity gives
Im integral conjugate(Phi)b_h=0. A fixed projection with kernel i b_0
makes a projected zero a true zero when Re integral conjugate(b_0)b_h>0.
That removes one scalar at most. All the other (32) equations remain.

Only AFTER proving that the same modulus-normalized projected nonlinear
map F takes the chosen positive-width shape ball to its fixed target,
that its complete high block has a uniformly bounded inverse, and that
its actual residual is small enough in that target, may one solve its
high equations for x_H=H(x_L). The exact remaining finite nonlinear map
is G(x_L)=F_L(x_L,H(x_L)), whose derivative at the base is (31).
Splitting low inputs into ker S and its complement, and low outputs into
range S and ker S^T, gives the genuine residual equations

       C(xi)=Pi_(ker S^T) G(xi+z(xi))=0, xi in ker S,      (33)

after the range equation has been solved for z. Existence of H,z requires
actual smallness bounds; it is not inferred from a nonzero finite singular
value at a large residual. Every low shape direction is already counted
in S. An added incident Q control is forbidden; adding a shape column
already in the full domain cannot pay its cokernel again.

The signed source equation (14) is an independent necessary test of this
same root problem. It shows that any proposed (33) construction entirely
inside (16) fails before a costly phase-parametrix certificate is useful.
It does not identify (14) with one of the Lambda_lambda away from a root.

For the new nonsymmetric shapes this round did NOT supply: a nonvanishing
actual symbol on a positive strip; its integer winding; the actual exact
matrix S and its rank; the moving-modulus map/range and residual estimates;
a zero of (33); or a full nonlinear inverse/error certificate. These are
explicit outstanding obligations, not results hidden in the finite moment
test or in C3's free-input theorem.

## 8. Source ledger, status, and next construction decision

The complete C3 note original_local_seed_control_construction.md was read.
Its spectral-family suggestion is advisory; §§1-4 above rebuild the parts
used in this single author argument. Its finite incident Q controls and
claimed positive-width free-input inverse were not imported as physical
degrees of freedom. The C2 reflector/arm task and U2 general actual-root
index task were not duplicated.

The fixed-tree R014 C004 full proof was read, with its equations (4.11)-
(4.29), complete commutator and exact cokernel correction reread separately.
Its original 2/6 actual-outer-current certificate and P006 replay remain
high-confidence history, not a new fact or a certificate for g in (26).
The complete historical scope/interface notes were consulted. C093-C095
provides the real full-inverse/joint-control architecture; none of its
three-dimensional facts or remote disconnected geometry is used here.

Primary special-function sources checked this round were NIST DLMF,
version 1.2.8 (2026-09-15):

* https://dlmf.nist.gov/10.9.E30 : Nicholson's product integral, real x>0.
* https://dlmf.nist.gov/10.32.E9 : K_nu(x)=integral_0^infinity
  exp(-x cosh t)cosh(nu t)dt, real x>0, used for positivity and K1>K0.
* https://dlmf.nist.gov/10.23.E7 : Graf addition, here source radius exceeds
  the field radius, with the branch continuous from field radius zero.
* https://dlmf.nist.gov/10.6 : exact recurrences and H0'=-H1.
* https://dlmf.nist.gov/10.21 : simple positive zeros and integer-order
  interlacing/monotonicity, used only in the explicit circular screening.

Matlas was queried for the exact Nicholson identity; its returned papers
were irrelevant, so no result from those papers is used. There was no
new external inverse-scattering theorem, no external account use, and no
claim that a search result supplies the missing full analytic inverse.

The exact constructive decision is to DROP the small split-C3 path as an
original-p near-root, and NOT to certify the failed two-control prediction.
Retain the full-cluster source moments as inexpensive continuous necessary
tests, the nonzero determinant (22) as a real geometric response mechanism,
and the full Laurent/Schur architecture (28)-(33). A future continuation
must transport the complete actual source and all compatibility rows to
a finite nonsymmetric geometry outside the excluded box, or choose a
different physical construction. The current probe gives no reason to
prefer a larger uncontrolled finite least-squares solve.

Route worth continuing: uncertain for this spectral family; yes for the
assigned broader C1 actual-source problem. The first new quantitative
missing result is a finite geometry where the COMPLETE reduced original
source equations are small together, with a positive analytic-width and
legal-geometry budget. No native fact, original root, or full far-field
counterexample has been produced.
