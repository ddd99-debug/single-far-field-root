# W8 complete author derivation and finite failure analysis

Author-only; no independent verification has been called. Classification D.
This is a complete account of the finite author attempt, not a proof of the
unpaid response target. Definitions and hypotheses are in the accompanying
MATHEMATICAL_STATEMENT.md. All equations below retain the entire fluid.

## 1. Physical moments and the legal finite interval

The zero extension of phi_j is in H¹ because its Dirichlet trace on the
ball is zero. The untuned source material is outside K0; its image under
the fixed endpoint root map is outside T_(u1)K0. Consequently
e_j=phi_j composed T_(u1)^-1 has zero material trace and belongs to V.
The smooth real map has positive bounded Jacobian and inverse on the
compact set, so sigma_j is L² and m_j is continuous. Changing variables,

m_i(e_j)=integral_K0 (phi_i/det DT)(y)phi_j(y)det DT(y)dy
        =integral_K0 phi_i phi_j=delta_ij.                         (1.1)

This is a bilinear integral; reality of the original orthonormal basis
justifies the last equality. Using sigma_j itself as a right inverse
would generally be wrong.

The numerator sin z-z cos z is positive through pi and decreases from pi
to -1 between pi and 3pi/2. Thus pi<z1<3pi/2.
The protected angular root map is identity on rays outside its proper
patch; continuity fixes x0. The retained derivative bound gives
|T y-x0|<=3|y-x0|/2 for y in closure K0, hence <9pi/(4k).
The core-distance function dist(x,core B0) is 1-Lipschitz. On supp W it
is at least 8/k-3delta/2>29/(4k). Therefore

dist(T closure K0,supp W)>=(29-9pi)/(4k)>0.                         (1.2)

Xi is identity on an open neighborhood of the moment supports.
This proves fixed physical moments, not a complement inverse.

W is smooth and compactly supported; the ordinary differential equation
dot Xi=W(Xi) gives an orientation-preserving global diffeomorphism,
Xi^-1=Xi_(-lambda). Bounded W precludes finite-time escape, and the
linear variational equation supplies all finite derivatives.
Every point moves by at most lambda||f||infinity. W vanishes near
boundary B_a and outside radius40/k, so Xi fixes B_a as a set.
The complete transported material remains at distance at least
delta-2a||f||infinity>127delta/128 from boundary B_a.
Images preserve all stated connectedness properties, channels and walls.

Write K=a||DW||infinity. Singular values of DXi and its inverse are
bounded by exp K. The conservative bounds used later are

e^(-5K)I<=C_lambda<=e^(5K)I,
e^(-3K)<=j_lambda<=e^(3K), 0<=lambda<=a.                           (1.3)

They follow directly from C=j J^-1 J^-T.
No condition K/h small is imposed.

For completeness, if r0 is the inherited complete reach,
L_geo=e^K and M_geo=a||D²W||infinity e^(3K), the complete image reach is
at least r0 L_geo^-2/(L_geo+r0 M_geo).
Indeed the source tangent-ball inequality is
|nu(x)·(y-x)|<=|y-x|²/(2r0). Taylor expansion of Xi, followed by the
inverse Lipschitz bound, gives the same inequality on the image with
that reciprocal radius. For a point X+s nu(X), expanding its squared
distance to any other image point proves unique closest point when
|s| is below that radius. This also gives an injective normal tube.
Hence compactness and finite charts permit finite local subdivisions
on the entire interval, including the rounded wall.
Neither a lip plateau nor a planar physical mouth is assumed.

The full form Bcal_lambda is Fredholm of index zero. The gradient energy
minus the exterior Laplace DtN controls H¹; the mass and the difference
of Helmholtz and Laplace sphere DtN are compact. Positive imaginary
outgoing Hankel multipliers kill every sphere coefficient of a kernel
field. Its outgoing extension is zero outside the sphere, and unique
continuation on the connected complete fluid makes it zero everywhere.
These are the full-space arguments read in BE009 §4. They apply at each
transported smooth real body, without an artificial interior eigenvalue
exclusion. Local inverse Neumann series yield continuity and
differentiability in lambda and a finite cover of [0,a].
This proves existence and smooth dependence, not a favorable inverse
price, and says nothing about the restricted moment complement.

## 2. Actual housing forcing and every material derivative

The actual material is contained in C_lambda^H: this holds for the original
smoothed-min construction and is preserved by Xi. The zero extension
V_lambda^H is H¹, has zero material trace, and has zero moments.
Integration over the housing exterior, whose inner domain normal is
-nu_H, gives

Bcal_lambda(V_lambda^H,t)=L_p(t)-rcal_lambda(t),
Bcal_lambda(s_lambda,t)=rcal_lambda(t).                            (2.1)

The aperture is exactly Xi_lambda(A0), with its whole rounded fringe.
In reference coordinates rcal is the physical conormal times
J_S=|cof DXi nu_H0| integrated against the fixed test trace.

Let dot^bullet denote differentiation along W on the current surface,
and let dot U^mat=partial_lambda U^H+W·grad U^H.
With H=div_Gamma nu_H,

dot^bullet nu_H=-(I-nu_H nu_H^T)(DW)^T nu_H,
dot^bullet q_H=nu_H·grad dot U^mat
              -q_H nu_H·DW nu_H,
dot J_S=J_S (div_Gamma W) composed Xi.                            (2.2)

To derive the middle equality, differentiate q=nu·grad U, use
dot grad U=grad dot U^mat-(DW)^T grad U, and grad U=q nu on the
zero-Dirichlet housing. The dot nu term is orthogonal to grad U.
Equivalently, for the Eulerian derivative U',
dot^bullet q=partial_nu U'+W_T·grad_Gamma q-H W_n q.
Here partial_nu²U=-Hq on the housing follows from Helmholtz and zero
surface trace. Thus the density derivative can also be written
partial_nu U'+div_Gamma(q W_T). No tangential integration over an
aperture is performed without its edge term.

Put
beta_lambda=J_S[(dot^bullet q_H)+(div_Gamma W)q_H] composed Xi.
Then the exact fixed-test derivative and forcing are

dot rcal_lambda(t)=integral_A0 beta_lambda t,
hcal_lambda(t)=integral_A0 beta_lambda t
 -integral_Omega C'_lambda grad s_lambda·grad t
 +k² integral_Omega j'_lambda s_lambda t,
dot s_lambda=Bcal_lambda^-1 hcal_lambda.                           (2.3)

The term containing s_lambda is not aperture supported.
It contains the complete resonant field and has not been estimated by
the small background error.

Here is the virtual-cap term in the stress calculation. Work in the
current physical domain and orient the cap normal nu from housing
interior (-) to exterior (+). Both traces of s coincide, while

[partial_nu s]=partial_nu s^+-partial_nu s^-=-q_H.                 (2.4)

The observation transpose field z is smooth across an open cap and
homogeneous near it. For homogeneous pieces define the bilinear vector

P(s,z)=W(grad s·grad z-k²sz)
       -(W·grad s)grad z-(W·grad z)grad s.

Its divergence is the strain integrand for Bcal'.
Equation (2.4) gives [P]·nu=q_H W·grad z. Applying divergence on both
sides, with their opposite domain normals, therefore gives

Bcal'_lambda(s,z)
 =integral_(entire material wall)(W·nu_E)q_s q_z dS
  -integral_(actual cap) q_H W·grad z dS.                         (2.5)

All moved lip and channel walls occur in the first integral.
The second is essential. At edges this identity is interpreted by
local weak Green identities and density, not by discarding a cap edge.
Alternatively (2.3), which involves only H¹ pairings, defines it without
any edge regularity assumption. Combining (2.1) differentiated with the
housing variation cancels the cap contribution and recovers the full
actual-field formula in §7. Applying a homogeneous stress identity to s
across the cap alone would have the wrong residual.

## 3. First comparison and the actual norm failure

The simplest admissible comparison is tilde s_lambda^(0)=s0 in the
fixed pullback. It has zero material trace and ell0=0. Its exact residual
is

ell_lambda^(0)=(rcal_lambda-rcal_0)-D_lambda s0,
D_lambda=Bcal_lambda-Bcal_0.                                     (3.1)

Let K_W contain the coefficient-change support, let
epsilon_C=||C_lambda-I||infinity,
epsilon_j=||j_lambda-1||infinity,
d_H=J_S(q_H composed Xi)-q_H0 on A0.
For the ordinary H¹ norm on V, Hölder and the full smooth-housing
H¹-to-L4 trace bound give

||ell_lambda^(0)||V'
 <=K_tr |A0|^(3/4)||d_H||infinity
   +epsilon_C||grad s0||L2(K_W)
   +k²epsilon_j||s0||L2(K_W).                                   (3.2)

This is an actual forcing estimate, with physical area and the original
full endpoint field. It is not a numerical evaluation. Even using the
original source decomposition at lambda=0 only, its complete correction is
T0 rcal0+w0 Z0^-1 b0. With w0=O_H1(1), b0=O(t_h),
Z0^-1=O(t_h^-2), the available upper price for that component is O(t_h^-1).
This is an upper-bound mechanism, not a lower bound on the collar field.
Using it in (3.2), then a full inverse and observation, supplies no
S/48 calibration. A sharper local endpoint energy could improve this
test; no lower bound or physical no-go has been inferred.

The source's two aperture gains apply to the complement at the old
geometry, not to the last two terms of (3.2) on the full field.
The almost-critical weighted alternative charges the additional old
sufficient coefficient comparison C epsilon/h; its satisfaction at a
is not supplied by the retained selectors. We do not retry it as a
necessary condition. We instead change the comparison construction.

## 4. Complete matching by exact finite local solves

This section constructs a new admissible comparison, not the unknown
global s_lambda under a different name.

### 4.1 A pole-free auxiliary subdivision

Let Omega_i=Omega intersect B_(44/k). Partition this ENTIRE domain into
finitely many curvilinear Lipschitz cells K_i, using a finite atlas of
the actual smooth material and an ordinary interior subdivision.
Refine to make each cell contained in a cube of side d_i such that

d_i<=pi e^(-4K)/(2k).                                           (4.1)

The same finite partition is used on the reference domain throughout
[0,a]. Such a refinement exists at this one positive h by compactness;
it may be extremely large. This is an auxiliary analytic partition,
not a smaller h, changed physical geometry, new parameter choice, or
assertion of a cheap algorithm. Include every original channel, entrance,
exit and rounded region in the union. Original mouth cells can be
subdivided further. No geometric piece or residual on their new cuts
is dropped.

IMPORTANT: do not split the domain at a virtual cap and silently assume
the resulting fringe domains are Lipschitz. The actual cap functional
is retained INSIDE any K_i through which it passes. A cap can terminate
tangentially at a rounded material wall. Its trace is defined by zero
extension through the material and the smooth full housing surface.
Thus no unproved transversality of that artificial split is needed.

For v in H¹_0(K_i), zero extension to its containing cube gives
||v||2<=P_i||grad v||2 with P_i=d_i/pi.
Set |v|_(+,i)²=||grad v||2²+k²||v||2². By (1.3),(4.1),

Re B_(lambda,i)(v,bar v)
 >=(e^(-5K)-k²e^(3K)P_i²)||grad v||2²
 >=(1/2)e^(-5K)||grad v||2²
 >=beta_i |v|_(+,i)²,
beta_i=e^(-5K)/(2(1+k²P_i²))>0.                                  (4.2)

Here B_(lambda,i) is the volume part of Bcal on K_i.
Its norm for |.|+ is at most M=e^(5K).
The complex coercive problem follows by testing with conjugation.
No global complement inverse or large-cell Dirichlet inverse is used.

Let T_i be the full boundary trace space of H¹(K_i) with zero material
trace, with quotient norm inf |v|_(+,i) over extensions of that trace.
Only globally compatible traces will be assigned on shared cuts.
Let H_(lambda,i)g solve the homogeneous local equation with full cut
trace g and zero material trace. Choose a positive-energy minimizing
lifting and solve its zero-trace correction by (4.2). Then

|H_(lambda,i)g|_(+,i)<=(1+M/beta_i)||g||T_i.                       (4.3)

Let P_(lambda,i)r be the zero-boundary solution with source r.
Its bound is |P r|+<=beta_i^-1||r||_(H0¹,+)'.
These are genuine explicit LOCAL estimates, valid at the frozen a.
They are not a price for the coupled observation: their inputs include
actual traces/sources, and the full interface coupling is still present.

The source on K_i is r_(lambda,i)(t)=integral_(A0 intersect K_i)
J_S(q_H composed Xi)t. For zero-boundary tests this is unambiguously
bounded by the full housing trace estimate. For a general extension,
use the same cap integral. Interfaces can be chosen so no open cap
patch is an artificial face; their lower-dimensional intersections
have zero surface measure. Summing the local functionals returns
the complete rcal exactly.

### 4.2 First local matching attempt: keep all endpoint cut values

Put g_i=Tr_(partial K_i)s0. Define
v_(lambda,i)=H_(lambda,i)g_i+P_(lambda,i)r_(lambda,i).
On the exterior of sphere44 take the complete outgoing field s0.
These pieces agree on all cuts, including sphere44, and vanish on every
material wall. The gluing theorem for H¹ follows directly by integrating
distributional first derivatives: the surface terms cancel because
the values coincide. At lambda=0 each piece equals s0 by (2.1) and
local uniqueness. This construction uses exact complete local solutions,
not a single transverse mode.

Define the local outward conormal N_(lambda,i) weakly by

<N_(lambda,i),Tr t>
 = B_(lambda,i)(v_(lambda,i),t)-r_(lambda,i)(t).                   (4.4)

It is independent of the lifting of Tr t, since the local equation
holds for every zero-boundary test. Let Lambda_(lambda,i) be the full
local homogeneous Dirichlet-to-conormal map. Symmetry gives its explicit
source-coupled formula

<N_(lambda,i),phi>
 =<Lambda_(lambda,i)g_i,phi>
   -r_(lambda,i)(H_(lambda,i)phi).                               (4.5)

To check the minus sign, pair the zero-boundary particular solution
with H phi; the volume form is zero by symmetry and the homogeneous
equation. The remaining conormal is minus its applied source.
The sign does not come from a Hermitian adjoint.

Across an internal cut c shared by i,j put
J_(lambda,c)=N_(lambda,i)|c+N_(lambda,j)|c.
At sphere44 put J=N_inner-Lambda44^+ Tr s0, where Lambda44^+ is
the complete physical outgoing sphere map at radius44/k.
Summing (4.4) and Green's identity on the common exterior gives

ell_lambda=-sum_c J_(lambda,c) Tr_c,   ell0=0.                    (4.6)

There is no sphere45 defect: the chosen common exterior is outgoing.
Its observation stays O s0, so this attempt leaves the full
Gcal_lambda-Gcal0 as an additional comparison term. The source terms
in (4.5) and the common receiver have not supplied a calibrated
cancellation with it. This is a substantive matching attempt with a
specific failure, not an assumption that local matching solves flux.

As a check on that shortcut, two adjacent exact circular-tube pieces
with endpoint values (0,g,0) have a continuous middle value g. In mode j
their outward flux sum is
kappa_j[coth(kappa_j L_-)+coth(kappa_j L_+)]g_j.
It is nonzero for nonzero g_j and positive kappa_j.
This refutes only "matched values imply matched flux"; it is not a
counterexample to the actual W8 path.

### 4.3 Common-exterior matching of the paired change

All bodies under consideration lie inside radius41/k. In |x|>41/k define
the KNOWN outgoing field

d_lambda=(U_Blambda-U_lambda^H)-(U_B0-U_0^H).                     (4.7)

No continuation through B_lambda or C_lambda^H is used.
Choose once a smooth radial eta=0 for |x|<=41/k and eta=1 for
|x|>=43/k, and set e_lambda=eta d_lambda, extended by zero.
This is an auxiliary comparison lifting, not a new physical density,
incident field, control, or replacement for the original collar cutoff.
It belongs to V, has zero material trace, and e0=0.

Now assign every local cut the trace of b_lambda=s0+e_lambda and set

tilde s_lambda|K_i
 =H_(lambda,i)Tr b_lambda+P_(lambda,i)r_(lambda,i).                (4.8)

In |x|>=44/k take the single full outgoing field s0+d_lambda.
Value matching at sphere44 is exact. The H¹ gluing argument and (4.2)
prove existence throughout [0,a]. At zero it is exactly s0.
No unknown s_lambda is used in the imposed data or any local problem.

This yields the exact SOURCE-SPECIFIC exterior cancellation

O(tilde s_lambda-s0)=Obs d_lambda=Gcal_lambda-Gcal0.               (4.9)

The local correction c_i=tilde s|K_i-b|K_i, of zero trace, solves

B_(lambda,i)c_i
 =(r_(lambda,i)-r_(0,i))-D_(lambda,i)s0-B_(lambda,i)e_lambda.      (4.10)

The entire old endpoint field, the actual changed housing source, and
the outer change are present in the same equation.
The shell lifting has the complete strong residual

(-Delta-k²)e_lambda
 =-(Delta eta)d_lambda-2 grad eta·grad d_lambda                  (4.11)

on 41/k<|x|<43/k; there C_lambda=I and j_lambda=1.
There is no omitted DtN load change or artificial point source.
Its direct dual bound is
||Delta eta||infinity||d||L2(shell)+
2||grad eta||infinity||grad d||L2(shell), times the appropriate
test L² bound. Its physical cutoff derivatives have powers of k.
A bound on remote Y alone is not substituted for these shell norms.

For this construction (4.4)-(4.6) still hold, with g_i=Tr b_lambda
and receiver trace g44=Tr(s0+d_lambda). Every artificial face,
including extra subdivisions inside a full channel/cell, contributes.
The virtual-cap source is already paid EXACTLY in the local equations,
not discarded; (4.5) retains its effect on every local conormal.

There is a useful explicit formula for the increment of each conormal.
For every complete cut trace phi and t=H_(lambda,i)phi,

<N_(lambda,i)-N_(0,i),phi>
 =D_(lambda,i)(s0,t)+B_(lambda,i)(e_lambda,t)
       -(r_(lambda,i)-r_(0,i))(t).                              (4.12)

Indeed tilde s-b has zero trace, so its pairing with the homogeneous
t vanishes by symmetry. Express N0 using this SAME t as a lifting of
phi and subtract. This combines the endpoint field and housing source
before taking absolute values. The exterior receiver increment is
-Lambda44^+ Tr d_lambda. Thus (4.12), summed over incident faces with
their outward orientations and that one receiver contribution, is an
explicit calculation of every J_(lambda,c). At zero the sum is zero.

A usable local, but not globally calibrated, price follows from (4.3):

|<N_lambda-N0,phi>|
 <=(1+M/beta_i)||phi||T_i [
   epsilon_C||grad s0||L2(K_i)
  +epsilon_j||k s0||L2(K_i)
  +M|e_lambda|_(+,i)
  +||r_lambda-r0||_(H1,+)'(K_i)] .                             (4.13)

The mass factor follows from k²||s0||2||t||2<=||k s0||2|t|+.
This local finite price depends on the actual complete endpoint field,
all cut traces and the physical housing load. The finite partition
does not turn its sum into an S/48 price.

### 4.4 Full residual propagation and why cancellation is not payment

Let z_(lambda,zeta) be the full transpose from the statement. From
Bcal(s-tilde s)=ell and (4.9),

F_lambda-F0=-O Bcal_lambda^-1 ell_lambda
           =O Bcal_lambda^-1 sum_c J_(lambda,c)Tr_c,
zeta(F_lambda-F0)=sum_c <J_(lambda,c),Tr_c z_(lambda,zeta)>.       (4.14)

This propagation is through the actual entire current resonator.
All mouths interact there; no independent port impedance is inserted.
The exterior receiver in (4.5),(4.12) is likewise full spherical, with
all angular modes and FF4 normalization. The construction sets the
comparison observation, not the actual observation.

For ordinary dual norms, (4.14) is bounded by the sum of
||J_c||_(trace dual)||Tr_c z||_(trace). Neither (4.13), the limiting
cell inverse, nor the original source box bounds that sum at S/48.
Taking separate norms can again lose the relevant cancellations.
Interior zero-observation improvements cannot by themselves change
(4.14): replacing tilde s by tilde s+w changes ell by -Bcal w,
and its observed correction by -O w=0. They can improve a chosen
certificate norm but cannot establish physical smallness by definition.

The remaining question is now attached to a specified comparison and
specified computable local source/cut data, rather than to an unspecified
existence constant. Nevertheless it remains unpaid.

## 5. Actual cell functional and scaling

Details of the local and modal norms are expanded in
ACTUAL_FORCING_AND_MATCHING.md; the central estimates are recorded here.

For disk trace phi, the limiting energy is
||phi||E²=sum_j sqrt(lambda_j)|phi_j|²+
 integral_R² |xi||Fourier(E0 phi)|² dxi.
The Fourier transform has unitary two-dimensional factor (2pi)^-1.
The complete decaying tube and half-space extensions have exactly this
gradient energy. Testing the positive form of D0+Lambda_H with conjugation
therefore proves ||(D0+Lambda_H)^-1 l||E<=||l||E'.
All transverse modes and the complete half-space remain in that estimate.

In an actual local reference chart x=x_p+rho_p t, write
s_lambda=A_p S_lambda; tests are NOT amplitude scaled.
For a fixed admissible extension E_p phi to the finite cell and a
localizer eta_p, the normalized induced actual derivative functional is

l_p(phi)=
 -integral C'_lambda grad_t S_lambda·grad_t(eta_p E_p phi)
 +(k rho_p)² integral j'_lambda S_lambda eta_p E_p phi
 +(rho_p/A_p) integral_(scaled cap) beta_lambda eta_p E_p phi.     (5.1)

Actual surface chart factors are retained in the last integral.
Equation (5.1) is obtained by dividing the physical functional by
A_p rho_p. The gradient term has exactly this scale in three dimensions.
Changing A_p changes S and the cap factor and is reversed on output.

For a chosen extension with
||grad(eta_p E_p phi)||2<=c_grad,p||phi||E,
||eta_p E_p phi||2<=c_0,p||phi||E,
and full cap trace bound c_A,p, Cauchy-Schwarz gives

||l_p||E'
 <= c_grad,p||C'_lambda grad S_lambda||2
 +(k rho_p)² c_0,p||j'_lambda S_lambda||2
 +(rho_p/|A_p|)c_A,p||beta_lambda||L2(scaled cap).                  (5.2)

This actually estimates the induced functional in the required dual,
rather than just claiming it belongs there. Its right side is not
calibrated: it contains the complete local field energy and the material
housing derivative. The cut commutators and boundary data in the
companion file must be added when using it as a cell equation.
For a planar disk cap and the limiting extension, the cap constant is
at most mu^-1/2 since ||phi||2<=mu^-1/2||phi||E.

In the comparison construction use (4.10) in place of hcal: the scaled
gradient source contains (C_lambda-I)grad(s0/A_p); the mass source
contains (k rho_p)²(j_lambda-1)s0/A_p; the cap input is
(rho_p/A_p)[J_S q_H composed Xi-q_H0]; and the complete shell residual
(4.11) is retained wherever its support intersects the cell. These
are actual fixed-field/source quantities, not unknown s_lambda.
Their full cut reactions are (4.12).

For a finite rounded cell the pulled gradient tensor, Helmholtz mass,
finite cuts, actual cap and reflected/two-sided data differ from the
limiting cell. If a particular chart identifies the trace spaces,
write its exact form as A_lim+Delta A_p. The trace equation is

A_lim phi_p=l_p-Delta A_p phi_p+cut/background data.              (5.3)

No estimate making ||Delta A_p||<1 with a paid remainder at the frozen
h is supplied by BE009's subsequential limits. Where the chart does
not identify rounded and limiting edges, even that comparison must be
constructed; no fictitious small smooth-corner norm is used.
Our finite local construction uses (4.2), so it does not require this
limit migration. It still needs the full observed jump estimate.

## 6. What the complete Wronskian does and does not cancel

On a true circular straight segment of radius rho and length L, expand
both cut values in all disk eigenfunctions. With
kappa_j=sqrt(lambda_j/rho²-k²), the homogeneous two-end conormal block is

rho² kappa_j [[coth(kappa_j L),-csch(kappa_j L)],
             [-csch(kappa_j L),coth(kappa_j L)]].                 (6.1)

The factor rho² is physical area for the unscaled disk basis.
The equation and its limiting form when kappa_j=0 define the formula;
use the real positive branch only on source-subcritical straight pieces.
No circular formula is applied to a deformed or rounded segment.

For a normalized volume source g_j with equation
-v_j''+kappa_j² v_j=g_j, the additional outward conormals are

-rho² integral_0^L sinh(kappa_j(L-t))/sinh(kappa_j L) g_j(t)dt,
-rho² integral_0^L sinh(kappa_j t)/sinh(kappa_j L) g_j(t)dt.         (6.2)

For a divergence-form weak source, replace each integral by that source
acting on the corresponding homogeneous extension, with the same minus
sign, exactly as (4.5). This preserves gradient functionals and every
two-sided coefficient. Conormal/value pairings use the full
H^(-1/2)/H^(1/2) sequence norms, not an inlet value as a one-way amplitude.

If a curved-segment comparison V has residual R while the actual field
has source f, Green's identity contains BOTH <f,V> and -<R,u>, with
consistent outward flux signs. BE009 (6.7)-(6.8) bounded the latter
against its controlled homogeneous lift. It does not bound <f,V> for
the actual hcal or (4.10). Scaling V differently changes both endpoint
Wronskians and this new source term. No scalar exponential normalization
removes it for free.

These calculations explain why the full-mode local replacement is a
serious alternative to the first absolute coefficient test, but also
why exact value matching alone leaves a genuine cut-forcing price.

## 7. Direct complete transpose attempt after comparison

For every complex-linear zeta in Y* define
Bcal_lambda(t,z)=zeta(Ot) for all t in V.
This is the bilinear transpose, not a Hermitian pairing.
The actual u_lambda and z solve homogeneous Helmholtz on supp W and
have zero complete material trace. Applying the strain-divergence
identity to these fields gives

zeta(dot F_lambda)
 =integral_(entire partial E_lambda)(W·nu_E)q_u q_z dS
    -zeta(V_lambda),                                           (7.1)

where V_lambda=Obs E^+_(B_lambda)(q_Blambda f_Blambda) is the
complete original outer response at that parameter.
Alternatively differentiating (2.1) yields exactly

zeta(dot Gcal_lambda)-dot rcal_lambda(z)
                   +Bcal'_lambda(s_lambda,z).                  (7.2)

To see the cap cancellation without dubious edge integration,
differentiate Bcal V^H=L_p-rcal to get
dot rcal=-Bcal' V^H-Bcal dot V^H.
Substitute s=u-V^H into (7.2); the V^H terms cancel by the transpose
equation. Its observed derivative cancels the housing part of dot Gcal.
The result is (7.1), with the full actual u and same full transpose.

Retain the supremum OUTSIDE the integral:

||F_a-F0||Y =
sup_(||zeta||<=1) |integral_0^a [
 integral_(partial E_lambda)(W·nu)q_u q_z dS-zeta(V_lambda)]dlambda|. (7.3)

This maintains possible cancellation across parameter and across mouths.
A separate Cauchy-Schwarz wall estimate uses
|| |W·nu|^1/2 q_u||2 || |W·nu|^1/2 q_z||2
and ||V_lambda||Y; these finite factors are not bounded by v0/(48b)
by any source argument read here. Imaginary radiation energy controls
a different quadratic pairing and gives no sign to the raw bilinear
product in (7.3). Neither a large majorant nor an abstract resonant
matrix is used to infer failure of the actual path.
No actual counterexample to the S/48 target was found.

## 8. Finite result, limitations and reproduction

The repaired moments, (2.2)-(2.5), actual cell norms (5.1)-(5.2),
local coercivity and complete comparison (4.8), all conormal jumps
(4.5),(4.12), shell commutator (4.11), and full propagation (4.14) are
the author supporting deductions. They do not pay any positive
certified fraction of S/48. They use no complement continuation.
The local explicit constants in (4.2) are not class B transfer:
their input energy and global output coupling are not calibrated.

The unique first open carrying arrow is the estimate in
FIRST_UNPROVED_ARROW.md for the jumps of this specific construction
at the SAME frozen amplitude a (or an independently certified actual
earlier half-level). Additional hypothetical routes are not separate
open arrows of this package.

Reproduction is analytic: use the bound source bytes and reading ranges,
the fixed Xi, actual endpoint s0 and housing/outer fields; choose the
described auxiliary cutoff/partition; solve the complete specified
local boundary problems; form (4.5),(4.12); then test their residual
through the complete transpose. No floating computation of those
physical fields or certified numerical norm has been performed.
scripts/check_package.ps1 checks exact scalar arithmetic, source bytes
and delivery structure only. It is not a PDE certificate or review.

The finite author work stops with classification D. Root owns the sole
full nonauthor review after freeze. No automatic repair, publication,
fact promotion, Pharos job or W9 continuation follows from this file.

