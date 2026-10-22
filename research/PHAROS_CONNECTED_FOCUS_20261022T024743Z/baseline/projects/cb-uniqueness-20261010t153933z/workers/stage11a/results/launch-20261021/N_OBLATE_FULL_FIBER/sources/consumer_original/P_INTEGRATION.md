# Integration: fixed-height exit and all-competitor localization

All statements in this section are internal to the single conditional
theorem. Z and O refer to the complete proofs just reproduced, not to
unverified GM facts. Native fact f0504a2b98a31670 is cited only at its
accepted statement scope. Historical C142 inputs are specified below,
with exact original review and source identities in SOURCE_SCOPE.md.

## I. Physical oblate coordinates and the order of fixed choices

Use the final statement's k,d,c,a,s. Set q=ka and theta0=kd·c.
For y=x-c write v=(y·d)/a and R=(y·y)/a². For real x outside K put

    D=(R-1)²+4v²,
    t=(R-1+sqrt(D))/2,
    xi=sqrt(t),
    omega=y_perp/[a sqrt(1+xi²)]+v d/xi.               (I.1)

The roots in this real formula are positive. Indeed t is the unique
positive solution of

    |y_perp|²/[a²(1+t)]+v²/t=1.                       (I.2)

For v!=0 the left side decreases strictly from infinity to zero.
For v=0 outside K, |y_perp|>a and t=|y_perp|²/a²-1>0.
Multiplication by t(1+t) yields t²+(1-R)t-v²=0, giving (I.1).
The inverse angular vector has norm one by (I.2), and substitution
recovers X exactly. The derivative in t of (I.2) is strictly negative,
so the inverse is real analytic, including on the axis. Conversely
X has this inverse on (0,infinity)×S² and is a real analytic
diffeomorphism. In particular dxi never vanishes off K.

At a physical point X(xi,omega), eta=d·omega, algebra gives

    R=1+xi²-eta²,  v=xi eta,  D=(xi²+eta²)².           (I.3)

As xi decreases to zero these points approach K. Formula (I.1)
extends xi continuously by zero on K; the expression for t is
continuous and vanishes at every point of K. Thus xi has a maximum
on the closure of every bounded obstacle, including ones meeting K.

The complete closed sublevel K_b is exactly the closed ellipsoid in
the statement. For every point in it,

    dist(x,K)<=a b+a(sqrt(1+b²)-1)<=3ab/2   (0<b<=1), (I.4)
    |x-c|<=a sqrt(1+b²),      |(x-c)·d|<=ab.

For (I.4), project first to the disk plane and then radially onto the
closed radius-a disk. The two displacement lengths are bounded by
ab and a(sqrt(1+b²)-1); sqrt(1+b²)-1<=b²/2<=b/2.
This also covers interior points, by their smaller xi values.

The disk K has zero three-dimensional volume. Its complement is
connected because it is the image of the connected product
(0,infinity)×S² under X. These pay the two DIFFERENT hypotheses of Z.
Choose ell,r,L as in S.md and then use the whole proof Z to obtain
epsilon_0 and M_res, shrinking epsilon_0 if necessary as Z allows.
Its full original-plane equation gives the uniform bound

    ||u_B||_H1(B_L)<=C_B=M_res ||ell_p||                (I.5)

for every admissible B confined in N_epsilon_0(K). This estimate is
fixed before B, before a matched-data condition, and before any
choice of the smaller confocal core. The full source bound of Z is

    ||(Delta+k²)u_B||_H^-1(R3)
        <=(1+k²)C_chi C_B,                             (I.6)

with precisely the whole-wall positive source
(partial_nu_B U_B)dS. We do not replace (I.5) by (I.6) in the
slice argument, nor require this finite bound to tend to zero.

The complete O proof supplies P,j_*, and the actual two physical
face charts for H0. Call its angular majorant M_J. Pick delta as
in (C.2); the two face errors are at most j_*/8. Then pick b_c as
in that equation. By (I.4),

    K_b_c subset N_epsilon_0(K),      a b_c<delta/4.    (I.7)

The reference cylinder closure(P)+[-delta,delta]d is inside B_r:
its distance to c is at most a+1, whereas the chosen r has a
strict margin beyond |c|+a+1. This fixes the domain in which the
later H1 contradiction will be measured.

For x=y±delta d on either observation sheet, y in closure(P),

    xi(x)>=delta/a>4b_c,
    xi(x)²<=R(x)<=1+delta²/a²,
    xi(x)<=1+delta/a<1+1/a<ell-1/2.                    (I.8)

The middle inequality follows from R=1+xi²-eta²>=xi².
Both compact sheets therefore lie strictly inside
X((b_c,ell)×S²) and inside
X((b_c/2,ell-1/2)×S²). In particular they have neighborhoods
there; there is no trace on a boundary of the continuation region.

Here are exact path statements for the disk and this core. For any
two points X(xi_1,omega_1), X(xi_2,omega_2) with b_c<xi_i<ell,
choose h with max(xi_1,xi_2)<h<ell. Move radially at fixed omega_i
to h, then along any sphere path on the entire level xi=h, then
radially back. All segments stay in Omega_c, and hence outside
K_b_c. The same construction connects each sheet to Q_ext.
One can choose h also greater than s+3/2 when needed. Thus Omega_c
is connected and reaches an actual exterior seed around the rim
of the disk. This proves precisely the required connectivity;
we make no assertion about an arbitrary N_epsilon(K) or about
G_B with K deleted. After B is proved contained in K_b_c,
all these paths and neighborhoods are actual own fluid for B.

## II. The exact reference C142 inputs, with oblate signs and branches

This section pays C0–C4 for A0 before using the native reference
reduction. Write z_s=sqrt(1+s²), Omega=C\[-1,1]. In C142's
principal frame (e1,e2,d), the oblate endpoint has alpha=0, f=a,

    X_C(z,omega)=c+a(z omega_perp+sqrt(z²-1) eta d),
    Phi(z,omega)=q sqrt(z²-1) eta.                     (II.1)

The square root is the single-valued branch on Omega with quotient
by z tending to one at infinity. It is positive for real z>1
and is fixed by coefficient conjugation. The variables relate
by z=sqrt(1+xi²) for real xi>0. Their complex branch points differ:
the C142 radial cut is [-1,1] in z, while the regular xi equation
has singularities ±i. No prolate sqrt(xi²-1) is used.

The exact reviewed C142 result used here is PROOF.md §§1–6 and
Lemma 8.1, with the direct alpha=0 endpoint in §9.1, at commit
f4788f132341cad3e94de5e98ab789add29b72bb; proof SHA-256
f2bd1f7e81ae8fb9d6f92874ff57483c7970b658954c1bc376c48452fe281353.
Its actual original run 20261015T174455Z_bf98fee39a42 returned
correct with no critical errors and no gaps. This is historical
credit, not a verdict on this new integration.

Here is its complete used continuation/growth assertion. There is
a real complete joint orthonormal basis Y_j of the WHOLE sphere
for A=-Delta_S²+q²(1-eta²), B=-L_12², with joint eigenvalues
0<=beta_j<=lambda_j. At every index the actual outgoing radial
mode r_j=R_j^+/R_j^+(z_s) is nonzero in its normalization, and

    z²(z²-1)r_j''+(2z³-z)r_j'
          +(q²z⁴-lambda_j z²+beta_j)r_j=0.             (II.2)

The actual wall-plane coefficients are
a_j=integral_S² exp(iqs eta)Y_j dOmega. The full sums

    S0(z,omega)=sum_j a_j r_j(z)Y_j(omega),
    W(z,omega)=exp(iPhi(z,omega))-S0(z,omega)            (II.3)

and every fixed derivative converge normally on compact subsets of
Omega×Q, with all multiplicities retained. They are single-valued.
The physical field e^(i theta0)W(z(x),omega(x)) is Helmholtz on
ALL R3\K and equals U_A0 on its complete exterior.

With F^sharp(z,omega)=overline(F(bar z,bar omega)), the two amplitudes
defined BEFORE any restriction satisfy

    max(|e^(-iqz)S0|,|e^(iqz)S0^sharp|)
         <=C_A exp(B_A(1+||omega||))/|z|,
         |z|>=R_*, omega in Q.                        (II.4)

C142 pays these constants from actual fixed exterior data and full
modal estimates, not from an unknown norm of a continued field.
Its choices, in its locally defined notation, are
R_*=16(1+z_s), gamma=2+sqrt(2)q,
C_A=max(1,2 C_I C_G gamma C_S), B_A=2(a_S+8B0),
B0=exp(qs+q²), N=max(2,ceil(q²)+2),
C_S=6(N+2), a_S=N+2+2q, and
C_I=sqrt(4pi)e^(qs)[1+e^(qs)max(1,qs)]+sqrt(4pi)N!.
The constant C_G=sqrt(4pi)C_ker C_src is paid there by the actual
two Green layers with the fixed physical trace and conormal norms
and explicit kernel disk |1/z|<=1/[16(1+z_s)].
The preceding full reference module O uses that same fixed inverse
only for the initial derivative estimate, and proves its disk
limit separately. This new packet does not derive any perturbed
forward inverse or replace stage11a26's task.

For the exact C0 criterion set sigma=1, b0=z_s, Sigma=K.
Formula (I.1) together with z=sqrt(1+xi²) proves the required real
diffeomorphism and nonsingular Jacobian for all z>1, including the
axes. K is planar, compactly inside A0, at positive distance from
its wall. The reference ellipsoid has connected material, boundary
and own exterior and is legal CB. This pays C0.

Equation (II.3), its actual identification, homogeneous equation,
full derivative convergence and whole z_s-layer zero trace pay C1.
They specify the field throughout R3\K, not a formal separated germ.

For C2 use q>0, v=d, theta0=kd·c and exactly (II.1).
Both phases are retained: Phi^sharp=Phi and

    Phi-qz(d·omega)=q(sqrt(z²-1)-z)eta,
    |Phi-qz(d·omega)|<=q||omega||.                    (II.5)

The last inequality follows from the infinity-normalized root identity
sqrt(z²-1)-z=-1/[z+sqrt(z²-1)], whose modulus is less than one
on Omega (the exterior-disk Joukowski parametrization).
Thus C_Phi=q is valid; it is not zero in the oblate case.
Equation (II.4) pays C2a with C=C_A,B=B_A,Z=R_* on ALL Q.

For C3 choose real omega0!=±d and a real orthonormal tangent pair
u1,u2. The complete two rulings are

    e_±=u1±i u2,
    omega_±(mu)=omega0+e_±(mu-d·omega0)/(d·e_±).        (II.6)

Because omega0·e_±=e_±·e_±=0, both full lines lie in Q.
If d·e_±=0, reality gives d·u1=d·u2=0, forcing omega0=±d.
Their denominators are consequently nonzero, and
||omega_±(mu)||<=1+sqrt(2)(|mu|+|d·omega0|)/|d·e_±|.
The Jacobian near every real point was paid above. Both complete
functions W and W^sharp are restricted to the SAME line. This
pays C3 without inferring reflected data from a different incidence.

For C4 the exact C142 Lemma 8.1 applies at alpha=0. We reproduce
its whole-layer mechanism to fix its range. If W(u,.)=W(v,.)=0
on S² for 1<u<v, the complete joint coefficients rho_j of W obey

    (T rho_j')'+(q²z⁴-lambda_j z²+beta_j)rho_j/T=0,
    T=z sqrt(z²-1),   rho_j(u)=rho_j(v)=0.

Multiplication by conjugate(rho_j) and integration give

    integral_u^v T|rho_j'|²
      +integral_u^v (lambda_j z²-beta_j)|rho_j|²/T
       =q² integral_u^v z⁴|rho_j|²/T.                 (II.7)

Since 0<=beta_j<=lambda_j, every mode with
lambda_j>q²v⁴/(u²-1) vanishes exactly. Compact resolvent leaves
finitely many modes, with every multiplicity included. Their
nonsingular real ODEs continue to z>1. With
V_j=(z²(z²-1))^(1/4)rho_j, the equation is
V_j''+(q²+potential_j)V_j=0, where potential_j is real and
O_j(z^-2). The energy |V_j'|²+q²|V_j|² has derivative bounded
in modulus by |potential_j| times that energy divided by q.
Gronwall bounds it at infinity, hence rho_j=O_j(1/z).
The resulting FINITE exact sum is a smooth Helmholtz field off K
and O(1/|x|). It equals the full actual continuation on the open
shell. Unique continuation in the connected exterior of the
smaller whole confocal ellipsoid carries this equality to infinity,
where the actual field is p+O(1/|x|), |p|=1: a contradiction.
Thus a second whole layer cannot vanish. This is exactly the
current-coordinate C142 certificate, not an extension of C048's
prolate-only whole-layer statement. It gives C4 on either side
of z_s, since the z_s-layer already vanishes.

The remaining reviewed analytic input in f0504 part 4 is also
available at exactly its stated scope: a closed connected pure
analytic curve in C_mu×(C_z\[-1,1]), radially bounded over bounded
mu disks and satisfying
|Im(q_*(mu-1)z)|<=L_*(1+|mu|), q_*>0, r_*>=4,
L_*>=q_*r_*, has constant z if it contains a point with real z>1.
Its accompanying local-branch statement includes the closed pure
curve part, all ramified branches and closed connected curve
components. This is C142 Lemma 6.1's full reconstruction of C140
Lemmas 5.1–5.2 and C139 §2.2. Its compact-cut maximum comparison
retains nonzero costs at all added segment ends; it assumes no
global proper projection or finite sheet count. The exact original
carrying proof and original review were read.

All C0–C4 and declared analytic inputs of native fact
f0504a2b98a31670 part 4 have now been certified. That accepted
part gives that the actual exterior nonzero set
G_A0\{U_A0=0} is polygonally path connected and contains a full
far exterior. In particular every complete component is unbounded.
This is exactly condition (W) needed by its part 2. Bare
ellipsoid identifiability was not substituted for (W).

## III. One reference physical complex tube, including both axes

Work on the fixed compact Acal of (C.3). On its real points,
the discriminant D of (I.1) is strictly positive and the positive
root t is strictly positive. Compactness gives positive minima.
The polynomials R,v,D are now evaluated using the complex bilinear
dot. By uniform continuity, choose tau_geom>0 so that on a
neighborhood of closure(T_(2tau_geom)(Acal)) the principal square
root of D is defined by Re D>0, t has positive real part, xi=sqrt(t)
has positive real part, and sqrt(1+xi²) is the branch positive on
the real shell. Decrease this width to make z=sqrt(1+xi²) have
Re z>1 throughout. All operations in (I.1) are holomorphic there
and commute with conjugation. The angular inverse lies in Q by
the same algebra as (I.2); the real inverse identities extend
holomorphically.

Define H0 there by the actual C142 composition (II.3). It is
holomorphic. Its holomorphic Helmholtz expression vanishes on the
real open shell, so successive one-variable identity theorems
give zero on a complex neighborhood; then identity on the connected
tube gives zero throughout. The tube is connected because it is
the union of intersecting balls centered along the connected shell
Acal. This supplies the reference realization requested in C.3.

For every holomorphic physical field F on one of these conjugation-
invariant domains define F^sharp(zeta)=overline(F(bar(zeta))),
where zeta is the physical point in C3. This is holomorphic on the
same domain. This physical reflection agrees with coefficient
reflection after composition with the inverse coordinates, which
commute with conjugation. It is distinct from an extra incident field.

Now fix the S,tau of F1. Set
b_-=b_c/2, b_+=ell-1/2, I=[b_-,b_+] and
K_w=X(I×S²). Let R_h={xi in C:dist(xi,I)<h}.
Choose h,tau_ang>0 so small that

    closure(R_4h) is in Re xi>0 and |Im xi|<1/2,
    4h<b_-/4, 4tau_ang<min(S,b_-/4),
    a[(M_r+1)4h sqrt(1+32tau_ang²)
       +sqrt(1+b_+²)(4tau_ang+8tau_ang²)]<tau/2.       (III.1)

Here M_r is a fixed bound on the derivative of sqrt(1+xi²)
on a preliminary closed convex neighborhood of I avoiding ±i.
All these choices exist by decreasing h,tau_ang. For j=2,3,4 let

    U_j=R_(jh)×Q_(j tau_ang),       Omega_j=X(U_j).     (III.2)

For omega=u+iv in Q_4tau_ang, u·v=0, |u|²=1+|v|².
With e=u/|u|, one has
||omega||<=sqrt(1+32tau_ang²),
||omega-e||<=4tau_ang+8tau_ang².
Comparison to X(xi_r,e), xi_r in I with |xi-xi_r|<=4h,
then gives exactly the upper displacement in (III.1).
Thus closure(Omega_4) is compactly contained in T_tau(Acal).

We verify that these are physical biholomorphic domains, not only
parametrized images. On U_4, using eta=d·omega,

    Re(xi²+eta²)
       >=(b_--4h)²-(4h)²-(4tau_ang)²>0.

Equations (I.3) hold algebraically. The physical principal root
sqrt(D) equals xi²+eta², because this root has positive real part.
Formula (I.1) therefore yields t=xi² and then the same xi, as
Re xi>0. Its angular formula recovers exactly omega. Hence X
has a holomorphic inverse and full rank on U_4, including the two
real axes. Its derivative obstruction xi²+eta²=0 is excluded
explicitly. Consequently Omega_j are open, conjugation invariant,

    K_w subset Omega_2,
    closure(Omega_2) compactly inside Omega_3,
    closure(Omega_3) compactly inside Omega_4.          (III.3)

The sets Q_t are connected: for u+iv as above the path
lambda ->sqrt(1+lambda²|v|²)e+i lambda v joins it to e in Q_t,
and S² is connected. All products are bounded. Their definition
uses the SAME supplied H_g on the one tube, by restriction; no
new germ or new inner depth is requested.

## IV. The reference quotient: meridional carriers and axial fibers

Axial symmetry of the reference and the ORIGINAL plane puts the
full reference field in the B=0 sector. The detailed proof and
normalizations are internal module O, §1. In C142 variables this
means

    W(z,omega)=w(z,eta),    eta=d·omega,                (IV.1)

where w is single-valued holomorphic on Omega×C; normal convergence
follows either from O's entire angular bounds on each compact
and C142's radial compact bounds, or directly by restriction of
the full field to the fixed ruling

    omega(mu)=e1-i mu e2+mu d.                         (IV.2)

It lies in Q, satisfies d·omega(mu)=mu, and is exactly (II.6)
with omega0=e1, u1=e2, u2=d and the plus sign. The B=0 expansion
is a sum of entire functions of eta, so (IV.1) holds on all Q.
The reflected field likewise equals w^sharp(z,eta).
In particular restricting W^sharp to (IV.2) is the SAME meridional
w^sharp; one is not reflecting the line in place of the full field.

Every nonconstant common curve germ of w,w^sharp through any
(z,eta) with real z>1 has constant z. To see the exact premises,
(II.4) on (IV.2) gives the two amplitudes and local radial
boundedness, and (II.5) retains the oblate phase correction.
At common zeros,

    exp(i(Phi-qz))=e^(-iqz)S0,
    exp(-i(Phi-qz))=e^(iqz)S0^sharp.

The larger modulus, followed by logarithms and the bound (II.5),
gives |Im(qz(mu-1))|<=L_line(1+|mu|) with finite fixed L_line,
including bounded z by direct estimation. The common set is
proper, since at mu=0 and large positive real z the incident
value has modulus one and S0=O(1/z).
The local analytic branch statement produces a closed connected
pure curve carrier for any common curve germ. The compact-cut
law in II makes z constant on that carrier. This argument is the
exact same-line C142 Lemma 6.2, with no reality condition on mu.

Since w(z_s,eta)=0 on the real interval and is entire in eta, it
vanishes identically there. Define the holomorphic quotients on
Omega×C, removing the apparent wall pole,

    r0(z,eta)=w(z,eta)/(z-z_s),
    r0^sharp(z,eta)=w^sharp(z,eta)/(z-z_s).             (IV.3)

The radial integral of the derivative defines them jointly across
z=z_s. Moreover r0(z_s,.) is not identically zero. Otherwise the
reference field and its full gradient would vanish on its entire
wall: the angular derivatives of the zero wall trace vanish, and
the radial derivative would vanish as well. The real coordinate
map has full rank, so both physical Cauchy traces would be zero.
Extending the actual field by zero through a small wall patch
would produce a distributional Helmholtz solution (both interface
terms vanish). Its harmonic lift exp(kt)U(x) in one extra real
variable is weakly harmonic, hence real analytic; zero on the
material side would continue to the whole connected own exterior.
This contradicts U=p+O(1/|x|), |p|=1.
This proves generic wall multiplicity one while permitting arbitrary
individual higher-multiplicity or critical angular zeros.

At every (b,eta_*) with real b>1 the common-zero germ of
r0,r0^sharp is empty or zero dimensional. A nonisolated common
zero would contain a nonconstant local analytic curve branch,
also common to w,w^sharp. The previous carrier argument forces
z=b constant. If b!=z_s its nonconstant angular projection makes
w(b,.) identically zero, contrary to C4. If b=z_s it instead
makes r0(z_s,.) identically zero, contrary to the Cauchy argument.
This handles singular and ramified branches as well as smooth ones.

On Omega_4 let h0=H0∘X and define the actual reference quotients

    P0=H0/(xi-s),       Q0=H0^sharp/(xi-s).

They extend holomorphically across the known wall. On product
coordinates their relation to (IV.3) is

    P0∘X=e^(i theta0) [(xi+s)/(z+z_s)] r0(z,eta),
    Q0∘X=e^(-i theta0)[(xi+s)/(z+z_s)] r0^sharp(z,eta),
    z=sqrt(1+xi²).                                   (IV.4)

The multiplier is a holomorphic unit near the whole real shell.
The derivative dz/dxi=xi/z is nonzero there. Thus at a real
common zero the meridional common-zero germ is isolated also in
(xi,eta). Locally the full common-zero set is contained in one
fiber of (xi,omega)->(xi,d·omega). In the frame e1,e2,d that fiber is

    xi=b, omega3=eta_*, omega1²+omega2²=1-eta_*².      (IV.5)

It has complex dimension one. At eta_*=±1 it is the union of
the two lines omega1+i omega2=0 and omega1-i omega2=0; their
intersection and projection criticality are retained. At other
values it is a complex curve. Biholomorphy from III therefore gives

    dim_C({P0=Q0=0},x)<=1 for EVERY x in K_w.           (IV.6)

This is the required three-variable assertion. It follows from
the exact oblate full field and its wall quotient, not from the
bare exact-ellipsoid uniqueness conclusion and not from a claim
that all reference zeros are regular.

## V. Fixed proper projections and stability for the full complex pair

We give the local dimension argument for changing functions, rather
than interpreting a fixed-map semicontinuity theorem as a theorem
about arbitrary shape parameters.

The exact complex-analysis inputs are the following. In a complex
space whose global holomorphic functions separate points, every
compact analytic subset is finite. A proper holomorphic map with
finite fibers has source dimension at most target dimension.
These are Jean-Pierre Demailly, Complex Analytic and Differential
Geometry, version 2012-06-21, Chapter II Theorem 5.9 and Lemma 8.1(a),
printed pp.104,116; the side-boundary method is in the full proof of
Proposition 8.2, pp.116–117. Here the fibers lie in an open ball in C²,
whose two coordinate functions separate points, and “finite map”
means precisely proper with finite fibers. All source spaces are
analytic subsets of finite-dimensional complex manifolds.
The exact statements, definitions and these proofs were read from
the fixed primary text; no infinite-dimensional parameter theorem
or smooth-transversality assumption is being invoked.

At x in K_w with (P0,Q0)(x) nonzero, choose a small ball with compact
closure in Omega_2 on which the norm of the pair has a positive
minimum. Small uniform pair perturbations are zero-free there.

At a common zero x, (IV.6) gives finitely many local positive-dimensional
irreducible components, each a complex curve. Choose a complex
linear coordinate w, centered at x, which is not identically zero
on any of these finitely many germs. Forbidden linear forms constitute
a finite union of proper linear subspaces, so such a coordinate
exists. Complete it to coordinates (w,zeta), zeta in C².
The intersection of the reference analytic set with w=0 is isolated
at x. Choose a sufficiently small closed fiber ball Bbar_beta in
that plane containing no other zero. Its boundary has a positive
joint margin. Continuity then gives alpha>0 such that

    closure(Delta_alpha)×closure(B_beta) compactly inside Omega_2,
    m_x=min_(closure(Delta_alpha)×partial B_beta)
                       (|P0|²+|Q0|²)^(1/2)>0.        (V.1)

A zero-dimensional reference germ has the same construction.
No differential of the pair is required to be nonzero.

For any holomorphic P,Q on Omega_2 with
sup_Omega_2(|P-P0|+|Q-Q0|)<m_x/2, the common zero set misses the
entire side boundary in (V.1). Its projection from
Delta_alpha×B_beta to Delta_alpha is proper: the preimage of a
compact base set is closed in its product with the closed fiber
ball and cannot meet the fiber boundary. Each fiber is consequently
a compact analytic subset of the open ball B_beta. The stated
compact-analytic-set result makes it finite. The finite-map dimension
bound gives complex dimension at most one. Equivalently a hypothetical
component of dimension at least two has, on its regular maximum-rank
stratum, positive-dimensional fibers over a one-dimensional base,
contradicting finiteness. This argument includes all singular points
and all components.

Take smaller neighborhoods compactly inside these products or
zero-free balls. A finite collection covers the compact K_w.
The minimum of their positive margins gives eta_*>0, and their
union gives an open V, K_w subset V compactly inside Omega_2, such that

    sup_Omega_2(|P-P0|+|Q-Q0|)<eta_*
       implies dim_C({P=Q=0},z)<=1 for every z in V.   (V.2)

Every chart, projection, side boundary, and positive tolerance has
now been fixed from the reference and the supplied positive tube
width, before g,H_g or B.

## VI. The actual moving-wall division and both conjugate equations

Let e=||g||_S. Initially require

    e<min(epsilon_F,s/4,1/4,h/2).                     (VI.1)

The known material (C.1) is legal. Its wall is the embedded smooth
graph of S² under the real diffeomorphism X. Since s+g>=3s/4>0,
the complete material includes N_(s/2), so it is open at K.
Decreasing xi at fixed omega reaches this connected open ellipsoid,
proving material path connectedness. The full wall is connected,
and increasing xi reaches one outer level from every exterior
point, proving its complete exterior connected. These facts
also identify the entire boundary, with the stipulated one-sided
property. In particular K_b_c is compactly inside D_g.

For the wall identity we must use the actual field, not merely the
formal graph equation. The real region

    E_g={X(xi,omega):s+g(omega)<xi<ell, omega in S²}

is connected: increase xi to a fixed level above s+1/4, connect on
that sphere, then decrease. It lies in the true G_D_g and in the
supplied tube, and contains Q_ext. F3 and F4 give H_g=U_D_g on
E_g by unique continuation. Smooth actual Dirichlet traces and
holomorphic continuity to the wall give

    H_g(X(s+g(omega),omega))=0 for all real omega.     (VI.2)

Write h_g=H_g∘X on U_4. Since e<h/2, the complex graph s+g
lies in R_h. The function h_g(s+g(omega),omega) is holomorphic
on Q_(4tau_ang). A holomorphic function vanishing on the real
sphere vanishes on that connected quadric neighborhood: in local
charts omega=(u1,u2,sqrt(1-u1²-u2²)) after a real rotation,
apply the one-variable identity theorem in u1 and then u2, and
then continue over the connected Q_(4tau_ang). The same argument
on Q_S gives g^sharp=g. Therefore (VI.2) holds for every complex
omega in Q_(4tau_ang), for h_g and h_g^sharp.

Define the actual known-wall factor in the physical coordinates by

    f_g(z)=xi(z)-s-g(omega(z)).                        (VI.3)

It is holomorphic on Omega_4 and fixed by sharp. On U_2 set

    P_g∘X(xi,omega)
       =integral_0^1 partial_xi h_g
          (s+g(omega)+u[xi-s-g(omega)],omega)du,
    Q_g∘X(xi,omega)
       =integral_0^1 partial_xi h_g^sharp
          (s+g(omega)+u[xi-s-g(omega)],omega)du.        (VI.4)

The radial stadium R_2h is convex and contains both endpoints
of each segment. Holomorphic parameter integration therefore
defines holomorphic quotients, and the fundamental theorem of
calculus and the exact complex wall identity give

    H_g=f_g P_g,      H_g^sharp=f_g Q_g on Omega_2.    (VI.5)

Thus division is paid jointly THROUGH the known wall, even at its
critical field zeros. No positive lower bound on |f_g| or on the
known conormal is used.

Put d_H=sup_T_tau(Acal)|H_g-H0|<=m(e), and let

    M2=sup_(closure(R_3h)×closure(Q_2tau_ang))
                                  |partial_xi² h0|<infinity.

For every xi in R_2h the radial disk of radius h is contained in
R_3h. The same full-tube error and Cauchy's estimate give
|partial_xi(h_g-h0)|<=d_H/h on R_2h×Q_2tau_ang.
In the baseline integral with g=0, the reference arguments in
(VI.4) differ by (1-u)g(omega). Their joining segment remains in
R_2h. Integrating its derivative bound gives

    sup_Omega_2 |P_g-P0| <=d_H/h+(M2/2)e,
    sup_Omega_2 |Q_g-Q0| <=d_H/h+(M2/2)e.               (VI.6)

Conjugation invariance makes the reflected bound identical. The
integral formula is proved here directly; it is not a black-box
division assertion for an unspecified parameter topology.

If

    e<eta_*/[4(1+M2)],       m(e)<h eta_*/8,            (VI.7)

the sum of the bounds in (VI.6) is less than eta_*. By (V.2),

    dim_C({P_g=Q_g=0},z)<=1 for every z in V.           (VI.8)

This is the entire perturbed off-core common-zero estimate,
including the axial and critical strata identified in IV.

## VII. Full ambient C1 realization and the native all-competitor entry

Choose a fixed real smooth chi with compact support in
(s/2,s+1/2), values in [0,1], equal to one near s. For real
xi>0, omega in S² set

    t_g(xi,omega)=xi+chi(xi)g(omega),
    Psi_g(X(xi,omega))=X(t_g(xi,omega),omega).          (VII.1)

Set Psi_g to the identity near K. The definitions agree, because
chi vanishes on a full neighborhood of the lower radial end.
If e<[2(1+||chi'||_infinity)]^-1, then partial_xi t_g>1/2.
At each fixed angle t_g is a smooth increasing diffeomorphism of
(0,infinity) onto itself, equal to the identity near both ends;
its inverse is smooth in the angle by that strict derivative.
Formula (I.1) consequently makes Psi_g a global smooth ambient
diffeomorphism, identity off the fixed compact support shell.
No coordinate singularity at K is differentiated.

Since chi(s)=1, monotonicity sends (0,s) exactly onto
(0,s+g(omega)); it fixes K. Thus

    Psi_g(A0)=D_g                                    (VII.2)

for the entire material, not only the boundary.

For every fixed S>0, finitely many sphere charts with complex
polydisk closures in Q_S give by Cauchy's estimate a fixed
C'_S bounding the first real angular chart derivatives of g
by C'_S e. Each g is smooth, with no uniform higher derivative
bound needed. On the support shell enlarge the xi interval to
[s/4,s+1] and require e<min(s/4,1/4). In each of a fixed finite
atlas write Y=X^-1 and F_g(xi,u)=(xi+chi(xi)g(u),u).
Let M_X,M_Y>=1 bound DX,D²X and DY on these fixed enlarged
chart domains, including all chart metric constants. Then

    |F_g-id|<=e,
    ||DF_g-I||<=(||chi'||+||chi|| C'_S)e,
    D Psi_g-I
       =[DX(F_g)-DX]DY+DX(F_g)(DF_g-I)DY.             (VII.3)

Integration of D²X along the radial segment bounds the first
difference by M_X e, and |Psi_g-id|<=M_X e.
Taking the finite maximum and using identity outside the support
gives the FULL ambient norm bound

    sup_R3 |Psi_g-id|+sup_R3 ||D Psi_g-I||<=C_map e,
    C_map=M_X[1+M_Y(1+||chi'||+||chi|| C'_S)].          (VII.4)

All these constants are fixed before g. The support and
closure(D_g) lie inside B_r(0), by the explicit level ell and
r choices in S.md. Take the three distinct origin-centered radii
for the native theorem to be R_native=r, S_native=r+1,
L_native=L=r+3. Psi_g is the identity outside B_(r+1).

Section II established the EXACT condition (W) for A0 using
native f0504a2b98a31670 part 4 only after all C0–C4 inputs.
Its accepted part 2, with these radii, now supplies a fixed
delta_amb>0 such that

    sup|Psi-id|+sup||D Psi-I||<delta_amb

for a smooth map identity outside B_(r+1) gives, for every legal
matching B of D=Psi(A0),

    O_D=empty,
    B!=D implies closure(B) compactly contained in D. (VII.5)

Here E(D,B) is the unbounded component of G_D intersection G_B,
and O_D=G_D\closure(E(D,B)) is the COMPLETE known-side filled
open region, including all hidden common-fluid components.
That accepted theorem has no initial B size, norm, topology,
analytical regularity, focal-containment or nesting premise.
Its part 0 pays the actual zero-extension H1 and material-volume
continuity used in part 2. We do not infer a small closed-defect
capacity from the C1 bound.

Imposing e<delta_amb/[2(1+C_map)] pays the native hypothesis
by (VII.4). We have now earned strict nesting for every distinct
matching B without presuming any unknown response bound.

## VIII. Every distinct matching competitor is forced into the fixed core

Suppose B is a legal competitor with the same full FF4 data as D_g,
and B!=D_g. Section VII gives closure(B) compactly inside D_g.
The outgoing difference has zero full far field, so Z §2's
complete harmonic Rellich implication gives equality outside a
large sphere. Since G_D_g is connected and contained in G_B,
unique continuation gives

    U_B=U_D_g on ALL G_D_g.                           (VIII.1)

Only this paid actual domain is compared at this stage.

Let b_B=max_closure(B) xi, using the continuous extension of xi.
Since D_g has xi<s+g off K, compact strict nesting gives
b_B<s+e<ell-1/2. Also b_B>0 because a nonempty open material
cannot be contained in the zero-volume K.

If b_B>b_c, let x_* be a maximizing point. It lies off K.
It lies on partial B: if it were interior material, increasing
the nonsingular xi coordinate a little would contradict the
maximum. The entire open confocal shell

    S_B={x:b_B<xi(x)<ell}                             (VIII.2)

is actual own fluid for B, lies in the supplied real tube and
is connected by the explicit paths of I. It contains Q_ext,
because b_B<s+1/4. On that seed, F4 and (VIII.1) identify
H_g with U_B. Both solve Helmholtz on all S_B, so they agree
there by unique continuation.

Write x_*=X(b_B,omega_*). Its increasing radial path
X(b_B+t,omega_*), t>0, stays outside the WHOLE closure(B)
by maximality. Its initial part is in S_B and it reaches
the actual known exterior. Choose a sufficiently small actual
one-sided wall box at x_*, with compact closure in

    D_g intersection V intersection {b_c/2<xi<ell-1/2}.

Its exterior half-box is connected. The initial radial path
lies in it for small positive t and intersects S_B in an open
set. Unique continuation from that intersection gives H_g=U_B
throughout that actual fluid half-box. On its open wall patch M,

    H_g=0,       grad H_g=q_B nu_B,
    q_B=partial_nu_B U_B,                             (VIII.3)

with the original unnormalized field and material-to-fluid normal.

The actual q_B cannot vanish on all M. Otherwise the same
zero-extension Cauchy argument proved in IV, now for the actual
connected own exterior G_B, would give U_B=0 everywhere there,
contrary to its coefficient-one incident plane at infinity.
Choose y in M with q_B(y)!=0. Pick a constant unit phase alpha
so Re(alpha q_B(y))!=0. The real analytic function
Re(alpha H_g) has nonzero gradient there and a real analytic
zero surface. The smooth wall contained in that surface has
the same tangent dimension and projects diffeomorphically to
the common tangent plane; uniqueness of the implicit graph
makes them equal locally. This DERIVES a real analytic actual
wall patch. No analyticity hypothesis on B was used.

The holomorphic function

    A_h=(alpha H_g+bar(alpha) H_g^sharp)/2

has nonzero differential at y and is fixed by sharp. Its
complex zero graph is a smooth complex hypersurface of
dimension two. Its real graph is the wall just obtained.
Restrict H_g and H_g^sharp to this graph. They vanish for both
real graph parameters, so two successive identity theorems
make them vanish on the whole complex hypersurface germ.
Both equations, and both wall parameters, have been retained.

Because y is strictly inside D_g and off K, f_g(y)<0 in
(VI.3). It is a holomorphic unit on a small neighborhood.
Equation (VI.5) therefore puts this complex hypersurface in
{P_g=Q_g=0}, contradicting (VI.8) at y in V.

This rules out b_B>b_c. Hence every such distinct matching
competitor would have

    closure(B) subset K_b_c.                         (VIII.4)

The maximum was taken over the ENTIRE compact obstacle.
No radial representation of B, second whole confocal wall,
regularity of every zero, removal of hidden material, or
containment of the focal disk has been assumed. Its small
wall box and nonzero-conormal point may depend on B; no
constant or threshold in the proof depends on those choices.

## IX. Fixed-height energy excludes the whole core-contained competitor

By (VIII.4) and (I.7), the uniform inverse applies to this actual
B and gives (I.5). The fixed domain Omega_c of (C.4) lies wholly
in its actual G_B. It is connected and contains Q_ext and
neighborhoods of both observation sheets, by the explicit
radial/sphere paths in I. On Q_ext, (VIII.1) and F4 give equality.
Unique continuation of the SAME H_g and actual U_B on Omega_c gives

    U_B(y±delta d)=H_g(y±delta d) for y in closure(P), (IX.1)

including neighborhood traces. This argument does not claim
G_B\K is connected and does not assign values in a hidden
component by analytic continuation without a path.

If also m(e)<j_*/8, reference face approximation (C.2) and F5
give, for every y in P,

    |H_g(y+delta d)-H_g(y-delta d)|
      >= |H0^+(y)-H0^-(y)|
         -|H0(y+delta d)-H0^+(y)|
         -|H0(y-delta d)-H0^-(y)|
         -|H_g(y+delta d)-H0(y+delta d)|
         -|H_g(y-delta d)-H0(y-delta d)|
      >= j_*/2.                                     (IX.2)

There are four separate errors, each at most j_*/8.
The finite height delta was fixed before core, tube and g.

The actual material-zero extension u_B is in H1 on the ENTIRE
normal cylinder C=P+(-delta,delta)d by Z §1. It fills any
material pieces by zero and retains the actual field on every
fluid piece. No homogeneous equation through a material wall
is asserted. Its upper and lower traces equal (IX.1), since
the sheets have neighborhoods in actual fluid. For almost every
y in P its normal slice is a one-dimensional H1 function and

    |u_B(y+delta d)-u_B(y-delta d)|²
         <=2delta integral_(-delta)^delta
                             |partial_d u_B(y+td)|²dt.

This is the one-dimensional fundamental theorem and
Cauchy–Schwarz; Sobolev slicing follows by H1 approximation
on this fixed Lipschitz annular cylinder and Fubini.
Integrating and using (IX.2), the inclusion C subset B_L,
and (I.5) gives the impossible chain

    C_B² >= ||u_B||_H1(B_L)²
          >= integral_C |partial_d u_B|²
          >= |P|j_*²/(8delta)
          > C_B².                                   (IX.3)

Thus no distinct core-contained matching B exists.
Together with VIII and the native reduction this proves (C.6).

The entire source accounting is preserved. For each such
hypothetical strict pair,

    T_B=(Delta+k²)u_B=(partial_nu_B U_B)dS_partial B,
    T_D=(Delta+k²)u_D=(partial_nu_D U_D)dS_partial D,
    T_B-T_D=(Delta+k²)(u_B-u_D).

Equality on G_D and the zero materials give
u_B-u_D=1_(D_g\closure(B))U_B almost everywhere on R3.
This retains the WHOLE shell and all original source walls.
Estimate (I.6) is still valid for the entire T_B, but the
contradiction uses the actual H1 budget, not a source norm
substituted for a slice energy. No limiting screen, vanishing
source on K or Mosco convergence has been selected.

## X. Final thresholds, quantifiers and precise remaining input

Here is the complete admissible order, including every shrinking step.

1. Fix k,d,c,a,s, then ell,r,L, the disk K and the original plane.
   Use the internal Z proof to choose epsilon_0,M_res and C_B.
2. Use the internal O proof to choose P,j_*,M_J. Choose one
   reference approximation height delta as (C.2), with
   |P|j_*²/(8delta)>C_B².
3. Choose b_c satisfying (C.2), and fix Acal, Omega_c,
   Sigma_±, Q_ext, I,K_w. Establish their exact containment and
   paths as I. Choose tau_geom by III. All of these precede g.
4. Obtain S,tau,epsilon_F,m and the actual field supply F1–F5
   from the independent forward task. A smaller positive tau
   may be obtained by restriction; all errors concern the same
   actual H_g. There is no requirement to shrink b_c or delta
   after this supply.
5. For that fixed tau and S choose h,tau_ang and Omega_2,3,4
   by III. Fix the baseline zero-set products, V,eta_* in V
   and M2 in VI. Certify C0–C4/W as II; choose chi,C_map and
   delta_amb for the actual global ambient map as VII.

Let

    epsilon_geom=min(s/4,1/4,h/2,
                         [2(1+||chi'||)]^-1),
    epsilon_pair=eta_*/[4(1+M2)],
    epsilon_map=delta_amb/[2(1+C_map)],
    theta_H=min(j_*/8,h eta_*/8).

Because m(e)->0, choose epsilon_error>0 with
m(e)<theta_H for every 0<=e<epsilon_error.
Finally choose any positive

    epsilon<min(epsilon_F,epsilon_geom,epsilon_pair,
                                        epsilon_map,epsilon_error). (X.1)

All inequalities in VI–IX are then strict as needed for all
||g||_S<epsilon. The only dependence on the forward quantitative
constant is through this last size choice. For m(e)=C_F e one
may take epsilon_error<=theta_H/[2(1+C_F)].
No radius, height, core or complex domain is chosen from B.
Constants may deteriorate at a fixed small positive core or
height; the proof never sends delta to zero after selecting g.

This completes the author proof of the conditional consumer
for EVERY fixed genuine axial oblate reference. The only
independent mathematical interface remaining in this result is
F1–F5 for the actual perturbed original-plane field. The off-core
quotient, both conjugate equations, finite projection stability,
critical and axial fibers, actual accessible nonzero conormal
patch, all-competitor reduction and positive-capacity exit have
all been supplied internally or through the exact accepted
native theorem with its hypotheses paid.

This last completeness assessment is author judgment, not a
verifier verdict. The modules and this integration are still
unverified; no native fact has been written. The exact C142
ellipsoid theorem, C048 fixed-domain foundation and C043phase032
mass/mask/two-source result keep their original scopes. The
accepted prolate theorem 536348d713ad1b11 supplies architectural
comparison only; its small-capacity exit is not used. General
CB uniqueness and nonaxial known-reference perturbations remain
outside this conditional theorem.
