# W8 packet001 complete proof and scope

The two component proofs below are preserved without mathematical edits. Read their separate notation with the corresponding statements. Their original author-only labels remain provenance, not a later review result. The explicitly open budget is not a claimed theorem. All supporting claims, including the exact cut/forcing accounting and old-source majorants, are within the requested review.


# Part I: full local solves and common-exterior matching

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



# Part II: actual finite-cell norms and old-interior/moved-exterior matching

# W8 actual forcing, complete matching, and the unsuccessful norm attempt

Author_002. Read with MATHEMATICAL_STATEMENT.md. All calculations below are
author work awaiting root's sole nonauthor review. No verification service
was called. This file proves only its stated component conclusions, within
the inherited source-existence boundary; it does not prove the response
target. W7 is wrong/unaccepted, including its favorable review prose.

Reproduction: read the exact source ranges in SOURCE_READ_LEDGER.json;
the calculations below use change of variables, complete modal energy,
product rules and Green identities. The source/read transcripts are in
logs/source_reads. Running scripts/finalize_w8.ps1 from this workspace
recreates the binding/coverage ledger, integer budget checks and file
manifest; it is not a proof checker or a numerical scattering solver.

## 1. Fixed supports, moments, and admissible geometry

For \(0<z\le\pi\), \(\sin z-z\cos z>0\), since its derivative is
\(z\sin z>0\). At \(3\pi/2\) the numerator is \(-1\); on
\((\pi,3\pi/2)\) it decreases strictly. Consequently
\(\pi<z_1<3\pi/2\). The protected radial source map fixes its centre:
along any angular ray outside the proper protected patch it is the
identity, and continuity at the centre forces \(T_*(x_0)=x_0\).
Integration of \(DT_*\) along a radial segment gives
\[
|T_*x-x_0|\le \tfrac32|x-x_0|\le 3z_1/(2k)<9\pi/(4k),
\qquad x\in\overline K_0.
\]
If \(\varrho_{\mathcal C}\) is distance from the torus core circle,
\(\varrho_{\mathcal C}(T_*x)\le |T_*x-x_0|\). On the support of \(W\),
\[
\varrho_{\mathcal C}=8/k+r>8/k-3\delta/2>29/(4k).
\]
The distance-to-a-set function is 1-Lipschitz, giving precisely the
separation in the statement. A point outside the support is a stationary
trajectory. An open neighbourhood of \(T_*\overline K_0\) is therefore
fixed for every \(\lambda\in[0,a]\), not just to first order.

The radial normalization and
\(\int_{S^2}(3/(4\pi))\omega_i\omega_j\,d\omega=\delta_{ij}\)
give \(\int_{K_0}\phi_i\phi_j=\delta_{ij}\).
Since \(j_1(z_1)=0\), \(\phi_j\in H_0^1(K_0)\), and zero extension is
\(H^1\). The original rounded material is outside \(K_0\); its image
under \(T_*\) is outside \(T_*K_0\). Thus \(R_j\in\mathcal V\).
Change variables \(x=T_*y\) to obtain
\[
m_i(R_j)=
\int_{K_0}\frac{\phi_i(y)}{\det DT_*(y)}\phi_j(y)
                  \det DT_*(y)\,dy=\delta_{ij}.                 \tag{1.1}
\]
This is complex-linear integration against a real density. There is no
conjugation or new normalization. The moment maps and these right
inverses stay fixed. In particular no global complement-inverse claim
has entered this argument.

The geometry needed for the calculations has a direct elementary check.
The smooth compactly supported \(W\) is globally Lipschitz and has a
global smooth flow. Its displacement is at most
\(\lambda\|f\|_\infty\), and its Jacobian is
\(\exp\int_0^\lambda\operatorname{div}W(\Xi_t x)\,dt>0\).
Its support is inside radius \(40/k\), away from \(\partial B_a\);
\(B_a\) is preserved as a set. Transport preserves the complete
material, wall and fluid topology and all positive openings. The old
gap \(\delta-a\|f\|_\infty\) becomes at least
\(\delta-2a\|f\|_\infty>127\delta/128\).
At housing points \(r=-\delta\), the flow stays in the plateau and is
\(r=-\delta+\lambda f(y)\). Elsewhere the exact equation is
\[
\partial_\lambda R_\lambda(y,r)=\chi(R_\lambda(y,r))f(y).
                                                               \tag{1.2}
\]
In particular (1.2), not translation, transports every rounded lip and
terminal channel. Fixed smooth \(h>0\) and compact \([0,a]\) give finite
atlases and positive geometric clearances. No claim of a cheap inverse
or small field follows from these geometric statements.

## 2. Full weak derivative and the actual conormal density

The complete exterior inverse exists for each transported body. The
argument used here is the full-space argument read in BE009 §4, not the
complement argument. Gradient energy minus the exterior Laplace sphere
DtN controls \(H^1\) on the zero-material space: otherwise a normalized
sequence with vanishing gradient and sphere trace would converge in
\(L^2\) to a constant with zero trace. The mass term and the
Helmholtz-minus-Laplace sphere DtN are compact perturbations. All outgoing
Hankel multipliers have positive imaginary part. A kernel element
therefore has zero radiating sphere coefficients, vanishes outside the
sphere, and then vanishes in the connected fluid by unique continuation.
Fredholm index zero gives invertibility. This argument gives no
numerical bound, nor an inverse on the moment nullspace.

For \(A_1=\|DW\|_\infty\), put \(K_\lambda=\lambda A_1\).
Singular values of \(M_\lambda\) lie in
\([e^{-K_\lambda},e^{K_\lambda}]\). Differentiating the exact coefficients,
with \(D W\) evaluated at \(\Xi_\lambda x\), gives
\[
j'_\lambda=j_\lambda(\operatorname{div}W)\circ\Xi_\lambda,\qquad
C'_\lambda=j_\lambda M_\lambda^{-1}
[(\operatorname{div}W)I_3-DW-DW^T]\circ\Xi_\lambda
M_\lambda^{-T}.                                                \tag{2.1}
\]
For example,
\[
e^{-5K_\lambda}I_3\le C_\lambda\le e^{5K_\lambda}I_3,\quad
\|C'_\lambda\|_\infty\le5A_1e^{5K_\lambda},\quad
\|j'_\lambda\|_\infty\le3A_1e^{3K_\lambda}.                      \tag{2.2}
\]
These conservative geometric bounds include the derivatives of the
fixed \(f\) and \(\delta^{-1}\widehat\chi'\) in \(A_1\); they are not
smallness assertions involving \(h\).

The original smoothed-min construction lies inside \(C\), and the root
map fixes the housing. Transport gives \(E_\lambda\subset C_\lambda^H\)
and \(A_\lambda^H=\Xi_\lambda(A_0^H)\), including the entire rounded
fringe. The zero extension \(V_\lambda^H\) is \(H^1\), since its housing
trace is zero. It has zero material trace. Exterior integration by parts,
whose inner domain normal is \(-\nu_H\), gives
\[
\mathcal B_\lambda V_\lambda^H=L_p-\mathfrak r_\lambda,\qquad
\mathcal B_\lambda s_\lambda=\mathfrak r_\lambda.                \tag{2.3}
\]
This also proves that \(s_\lambda\) is the complete correction, including
its cavity resonance and exterior receiver, rather than three columns.

On a fixed pullback, local inverse differentiation and smooth housing
regularity justify the following derivative. Define
\[
\beta_\lambda=
J_\lambda^H\left[\partial^\bullet q_\lambda^H+
q_\lambda^H\operatorname{div}_{\Gamma_\lambda^H}W\right]
\circ\Xi_\lambda .
\]
For every \(t\in\mathcal V\),
\[
\mathfrak h_\lambda(t)=
\int_{A_0^H}\beta_\lambda t\,dS
-\int_\Omega C'_\lambda\nabla s_\lambda\cdot\nabla t\,dx
+k^2\int_\Omega j'_\lambda s_\lambda t\,dx,\qquad
\dot s_\lambda=\mathcal B_\lambda^{-1}\mathfrak h_\lambda.       \tag{2.4}
\]
The aperture domain is fixed only after pullback; its area derivative
has not been omitted.

Here is the normal variation explicitly. Write \(H_\lambda=U_{C_\lambda^H}\)
in current coordinates and \(\dot H_\lambda\) for its material derivative.
On the smooth housing,
\[
\partial^\bullet\nu_H=-(I_3-\nu_H\nu_H^T)DW^T\nu_H,\quad
\partial^\bullet q_H=
(\partial^\bullet\nu_H)\cdot\nabla H_\lambda+
\nu_H\cdot(\nabla\dot H_\lambda-DW^T\nabla H_\lambda).            \tag{2.5}
\]
Because \(\nabla H_\lambda=q_H\nu_H\) on this Dirichlet wall, the first
term vanishes and (2.5) becomes
\(\partial_{\nu_H}\dot H_\lambda-q_H\,\nu_H\cdot DW^T\nu_H\).
This simplification follows from the actual boundary condition; it does
not replace the new conormal by a transported old density.

A useful consistency identity follows without a norm:
\[
\mathfrak h_\lambda=-\mathcal B'_\lambda u_\lambda
                         -\mathcal B_\lambda\dot V_\lambda^H.  \tag{2.6}
\]
It is obtained by differentiating (2.3) and using \(s=u-V^H\).
The last term contains the virtual-cap source. Omitting it invalidates
the housing cancellation.

## 3. Complete limiting disk/tube and half-space energy

This section reconstructs, rather than assumes from its title, the
input of BE009 §7. Let \(D\) be the unit disk and
\((\lambda_j,\psi_j)\) its entire real orthonormal Dirichlet basis.
Use the unitary two-dimensional Fourier transform with factor
\((2\pi)^{-1}\). For a smooth compactly supported disk trace \(\varphi\),
the decaying tube extension is
\[
T\varphi(t,z)=\sum_{j\ge1}\varphi_j e^{-\sqrt{\lambda_j}z}\psi_j(t),
\quad z>0.
\]
Direct integration of both the axial and transverse energies gives
\[
\int_{D\times(0,\infty)}|\nabla T\varphi|^2
=\sum_{j\ge1}\sqrt{\lambda_j}|\varphi_j|^2.
\]
The half-space extension of \(E_0\varphi\), its zero extension to
\(\mathbb R^2\), has Fourier transform
\(e^{-|\xi|z}\widehat{E_0\varphi}(\xi)\). Its complete energy is
\(\int|\xi||\widehat{E_0\varphi}|^2\,d\xi\).
Therefore the energy completion \(\mathcal E\) has
\[
\|\varphi\|_{\mathcal E}^2
=\sum_j\sqrt{\lambda_j}|\varphi_j|^2+
\int_{\mathbb R^2}|\xi||\widehat{E_0\varphi}(\xi)|^2\,d\xi.       \tag{3.1}
\]
The real symmetric bilinear form of \(D_0+\Lambda_H\), complexified,
has \(\mathfrak a(\varphi,\bar\varphi)=\|\varphi\|_{\mathcal E}^2\).
Riesz representation, or minimization of the real quadratic energy
followed by complexification, gives for every complex-linear
\(\ell\in\mathcal E'\) a unique solution
\(\mathfrak a(\varphi,t)=\ell(t)\) and
\[
\|\varphi\|_{\mathcal E}=\|\ell\|_{\mathcal E'}.                 \tag{3.2}
\]
In particular \(\|\varphi\|_{L^2(D)}\le
\lambda_1^{-1/4}\|\varphi\|_{\mathcal E}\), so an \(L^2\) cap density
\(b\) has dual norm at most \(\lambda_1^{-1/4}\|b\|_2\).
The entrance load \(1\) and exit load \(2\sqrt{\lambda_1}\psi_1\)
from the source both belong to this dual. Every transverse and
half-space Fourier mode is present.

For physical scaling \(x=x_p+\rho_p t\), field \(v=A_p V\), and a test
whose value is not rescaled,
\[
\int\nabla v\cdot\nabla t_{\rm test}\,dx
=A_p\rho_p\int\nabla V\cdot\nabla\widehat t_{\rm test}\,dt.
                                                               \tag{3.3}
\]
The mass factor is \(A_p k^2\rho_p^3\). A physical surface density \(b\)
on a flat cap induces the normalized load
\((\rho_p/A_p)b(x_p+\rho_p t)\), not \(b\) itself.
For constant \(b\) on a full flat unit-disk chart its dual bound is
\(\sqrt{\pi}\lambda_1^{-1/4}\rho_p|b|/|A_p|\).
This flat calculation is a scaling check, not an assertion that any
actual rounded cap is a flat disk.

## 4. Apply the energy to the actual forcing; first norm attempt

We now use (2.4), not an arbitrary right-hand side. On the fixed reference
fluid write
\[
P_\lambda=-C'_\lambda\nabla s_\lambda,\qquad
q_\lambda=k^2j'_\lambda s_\lambda .
\]
Thus \(\mathfrak h_\lambda(t)=\int P_\lambda\cdot\nabla t+
q_\lambda t+\int_{A_0^H}\beta_\lambda t\).

To avoid pretending that an actual rounded cell is its limit, fix a
bounded reference patch \(D_p\subset\Omega\) containing a complete
entrance or exit neighbourhood. Its artificial boundaries are retained;
its nonempty material-wall part has zero trace. Such patches are
constructed in the existing finite smooth atlas, using the original
straight cuts when they are available. If a nominal \(M\rho_p\) cut is
not known to fit a straight end, one uses the actual atlas cut instead
and retains its constants. The physical reference scale
\(\rho_p=r_p(h,1)/k>0\) is fixed. Transport uses
\(\Xi_\lambda(D_p)\); it makes no new physical geometry.

On \(\widehat D_p=(D_p-x_p)/\rho_p\) use the positive Laplace energy.
Its trace space \(\mathcal E_p^{\rm fin}\) consists of the full compatible
traces on ALL artificial boundaries, with norm
\[
\|\tau\|_{\mathcal E_p^{\rm fin}}^2
=\inf\{\int_{\widehat D_p}|\nabla v|^2:
v|_{\rm art}=\tau,\ v|_{\rm material}=0\}.
                                                               \tag{4.1}
\]
The minimizer \(H_p\tau\) is the harmonic energy extension; this is a
geometric energy norm, independent of observation and of the desired
response. Poincare with the nonempty fixed Dirichlet wall gives a
finite constant \(c_p\) such that \(\|v\|_2\le c_p\|\nabla v\|_2\);
the usual trace inequality on the fixed patch gives
\(\|H_p\tau\|_{L^2(\widehat A_p)}\le d_p\|\tau\|_{\mathcal E_p^{\rm fin}}\)
for its entire cap intersection. Neither \(c_p,d_p\) is declared
uniform in rounding or paid numerically.

Use \(E_p\tau(x)=H_p\tau((x-x_p)/\rho_p)\). Restriction of the ACTUAL
functional to this patch, evaluated on this extension, is
\[
\mathfrak f_{p,\lambda}(\tau)=\frac1{A_p\rho_p}
\left\{\int_{D_p}P_\lambda\cdot\nabla E_p\tau+
q_\lambda E_p\tau+
\int_{A_0^H\cap D_p}\beta_\lambda E_p\tau\right\}.               \tag{4.2}
\]
It satisfies the direct, finite-\(h\) bound
\[
\boxed{\ 
\|\mathfrak f_{p,\lambda}\|_{(\mathcal E_p^{\rm fin})'}
\le\frac1{|A_p|}
\left[
\rho_p^{-1/2}\|C'_\lambda\nabla s_\lambda\|_{L^2(D_p)}
+k^2c_p\rho_p^{1/2}\|j'_\lambda s_\lambda\|_{L^2(D_p)}
+d_p\|\beta_\lambda\|_{L^2(A_0^H\cap D_p)}
\right].\ }                                                   \tag{4.3}
\]
Proof: the gradient, volume and cap \(L^2\) norms of \(E_p\tau\)
scale respectively as \(\rho_p^{1/2},c_p\rho_p^{3/2},d_p\rho_p\);
apply Cauchy–Schwarz separately and divide by \(|A_p|\rho_p\).
All quantities in (4.3) belong to the same actual \(s_\lambda\).
The last density includes the material derivative, normal and area
terms from (2.5). No independent port density is inserted.

For a cutoff extension \(\eta E_p\tau\), the gradient constant is at most
\(\|\eta\|_\infty+\rho_p c_p\|\nabla\eta\|_\infty\).
The volume and trace constants acquire \(\|\eta\|_\infty\).
Thus localization does not silently cost zero. If caps are subdivided
by a partition, the partition is also retained in \(\beta_\lambda\).

The finite energy (4.1) is not identified with (3.1).
The changed gradient form on the SAME finite cell is bounded above
and below by \(e^{\pm5K_\lambda}\) times (4.1). Its dimensionless
Helmholtz term is exactly \(-(k\rho_p)^2j_\lambda\).
An absorption of that term in a positive local problem would require,
for example,
\[
(k\rho_p)^2 e^{3K_\lambda}c_p^2<e^{-5K_\lambda}.                \tag{4.4}
\]
We neither impose (4.4) nor assert it fails. One may simply keep the
mass term. The passage from the old rounded cell to the disk/half-space
limit in BE009 uses vanishing rescaled rounding, compact traces, vanishing
lift forcing and a vanishing incoming high tail. It gives convergence
for that source family, not a calibrated operator-norm comparison for
(4.2). Subtracting the two operators without a trace identification and
the rounded-fringe contribution would not even define a valid estimate.

There is also a zero-artificial-trace volume component. For the positive
gradient problem it solves the Dirichlet energy equation with the
restricted volume forcing. Its boundary-eliminated forcing is (4.2)
because its energy pairing with \(H_p\tau\) vanishes. For the actual
Helmholtz problem, the mass term couples this component to the boundary
trace and must be retained or absorbed with a proved estimate such as
(4.4). The limiting trace inverse alone does not solve away interior
forced modes.

The failure of this first attempt is precise. Equation (4.3) gives no
calibrated price through \(a\) for
\(\rho_p^{-1/2}C'_\lambda\nabla s_\lambda/A_p\), and no bound for the
linked solution cut data. The old \(C^0\) observation error does not
control this local energy. This is not a claim that its actual value is
large. Section 7 makes a different comparison to avoid estimating the
unknown current field by a naked full inverse.

## 5. Complete two-sided cuts, localization, and the common receiver

Let \(v=\dot s_\lambda\). On a reference subdomain away from a cap,
\[
-\operatorname{div}(C_\lambda\nabla v)-k^2j_\lambda v
=-\operatorname{div}P_\lambda+q_\lambda.
\]
Its local weak equation, for a test with arbitrary compatible artificial
trace, is
\[
\mathcal B_{\lambda,D}(v,t)
=\int_D(P_\lambda\cdot\nabla t+q_\lambda t)
+\int_{A_0^H\cap D}\beta_\lambda t+
\langle c_D,\operatorname{Tr}_{\rm art}t\rangle,\quad
c_D=n_D\cdot(C_\lambda\nabla v-P_\lambda).                     \tag{5.1}
\]
The outer sphere term is included in \(\mathcal B_{\lambda,D}\) if
the domain contains that sphere. Conormals are weak boundary
functionals; the classical expression applies wherever regularity
permits. The corrected flux is
\[
c_D=n_D\cdot(C_\lambda\nabla\dot s_\lambda+
                                      C'_\lambda\nabla s_\lambda).
\]
Across an artificial cut not containing a source, both values agree
and \(c_-+c_+=0\). If the cap itself is made a partition interface,
the correct law is \(c_-+c_+=\beta_\lambda\), and that cap load must
then be removed from the two interior integrals in (5.1). These are
two equivalent bookkeeping choices, not two copies of a cap source.

For a scalar cutoff \(\eta\), the exact commutator identity is
\[
\mathcal B_\lambda(\eta v,t)=\mathfrak h_\lambda(\eta t)
+\int_\Omega v C_\lambda\nabla\eta\cdot\nabla t
-\int_\Omega t C_\lambda\nabla v\cdot\nabla\eta,                \tag{5.2}
\]
when the cutoff is constant near the sphere (or its full boundary
commutator is retained). Both terms are necessary. Summing a full
partition of unity cancels them only after reconstruction of a single
common field; taking separate absolute norms loses that cancellation.

At an old straight circular cut, use the entire pulled disk basis.
If \(\tau=\sum\tau_j\psi_j\) and \(c=\sum c_j\psi_j\), the natural
homogeneous value and dual-flux sequence norms are
\[
\|\tau\|_{1/2,D}^2=\sum_j\sqrt{\lambda_j}|\tau_j|^2,\quad
\|c\|_{-1/2,D}^2=\sum_j|c_j|^2/\sqrt{\lambda_j}.                \tag{5.3}
\]
They are the Dirichlet-side-wall trace norms, including edge
compatibility. The bilinear sequence pairing is bounded by their
product. On a deformed cut the exact pulled conormal is used and
generally mixes the old modes; (5.3) is not a diagonal propagation law
for the new tube.

If \(v=A_pV\), the scaled corrected conormal is
\(\widehat c=(\rho_p/A_p)c\).
Thus
\(\int_{\rm cut}c\,t\,dS=A_p\rho_p
\int_{\widehat{\rm cut}}\widehat c\,\widehat t\,d\widehat S\),
with the exact chart Jacobian included for a nonplanar cut.
The raw physical value/conormal pairing has area \(\rho_p^2\);
the flux contributes one inverse length. No factor is lost.

Let the receiver be the union of ALL outer stubs and rounded exits
and the complete exterior to sphere \(45/k\), as in BE009. It remains
one domain. For a real continuous weight \(\psi\), constant at the
sphere, \(z=e^\psi v\) gives
\[
\operatorname{Re}\mathcal B_\lambda(v,e^{2\psi}\bar v)
=\int[C_\lambda\nabla z\cdot\nabla\bar z
-(k^2j_\lambda+\nabla\psi\cdot C_\lambda\nabla\psi)|z|^2]
-\operatorname{Re}\langle\Lambda_{45}^+\operatorname{Tr}z,
                                      \overline{\operatorname{Tr}z}\rangle.
                                                               \tag{5.4}
\]
Its right-hand forcing is \(\operatorname{Re}\mathfrak h_\lambda
(e^{2\psi}\bar v)\), together with the inlet cut pairings if the cavity
is excluded. When assembled, internal corrected conormals cancel by
(5.1). The cap contribution remains once. This is the actual forced
version of the old energy calculation.

The old receiver inequality BE009 (6.2) is proved on homogeneous
outgoing zero-material-wall receiver solutions. Its compactness step
uses homogeneity to make the limiting exterior field zero.
Here a normalized nonvanishing functional in (5.4) leaves a forced
limiting equation. Likewise the Eulerian derivative has boundary
trace \(-(W\cdot\nu_E)q_E\), so declaring it homogeneous does not put
it in the old zero-wall class. A boundary lifting restores zero trace
only with its full new forcing and lifting cost. No homogeneous
receiver estimate has been applied to these forced fields.

For another check, let \(V_+\) be a full comparison field vanishing
on the material side walls of a tube segment and
\(\mathscr L_\lambda=-\operatorname{div}C_\lambda\nabla-k^2j_\lambda\).
Green's identity with the corrected flux gives
\[
\sum_{\rm end\ cuts}\int
[v\,n\cdot C_\lambda\nabla V_+-V_+c_D]
=\mathfrak h_{\lambda,D}(V_+)-\int_Dv\,\mathscr L_\lambda V_+.
                                                               \tag{5.5}
\]
Any cap sources inside the segment are included once in
\(\mathfrak h_{\lambda,D}\).
The BE009 curved comparison cancels its order-\(r^{-1}\) residual
using the entire transverse complement and bounds the second term
at its original homogeneous field. It does not bound the first term
in (5.5) for the present forced field. Its two-end hyperbolic blocks
and vanishing high-tail estimate also need BOTH cut data in (5.3).
Discarding reflected or high modes to close (5.5) would change the task.

## 6. A source-specific cap Wronskian cancellation

This calculation is bilinear. Express the fields in current physical
coordinates and let \(z=z_{\lambda,\zeta}\) solve the full transpose
problem
\(\mathcal B_\lambda(t,z)=\zeta(\mathcal O t)\), \(\zeta\in Y^*\).
It is homogeneous near the housing and collar, since its load acts
through the enclosing sphere. On the cap, interior and exterior
values of \(s\) agree but
\[
\nabla s_{\rm inside}-\nabla s_{\rm outside}=q_H\nu_H.          \tag{6.1}
\]
For locally homogeneous fields \(s,z\), put
\[
\mathcal P=W(\nabla s\cdot\nabla z-k^2sz)
-(W\cdot\nabla s)\nabla z-(W\cdot\nabla z)\nabla s.
\]
Differentiation shows that \(\operatorname{div}\mathcal P\) is the
full strain integrand. At a true zero-trace material wall its flux
with the fluid-domain normal is
\((W\cdot\nu_E)q_s q_z\). Across the cap, using normals \(+\nu_H\)
for the interior and \(-\nu_H\) for the exterior, (6.1) gives
\[
(\mathcal P_{\rm inside}-\mathcal P_{\rm outside})\cdot\nu_H
=-q_H W\cdot\nabla z.
\]
Consequently
\[
\mathcal B'_\lambda(s,z)
=\int_{\partial E_\lambda}(W\cdot\nu_E)q_s q_z\,dS
-\int_{A_\lambda^H}q_H W\cdot\nabla z\,dS.                    \tag{6.2}
\]
Here \(q_s\) is the piecewise physical conormal: on interior material
walls it equals \(q_E\), and on exposed housing walls it includes
the subtraction of \(q_H\). A weak partition/exhaustion interpretation
retains the same formula at the rim.

Let \(H_\lambda^{\rm E}\) denote the Eulerian derivative of the actual
undrilled-housing total field, with boundary
\(H_\lambda^{\rm E}=-(W\cdot\nu_H)q_H\). Write \(W_T\) for its
tangential part and use mean curvature \(\mathsf H=\operatorname{div}_\Gamma\nu_H\).
The boundary equation gives
\(\partial_{\nu_H\nu_H}H_\lambda=-\mathsf Hq_H\).
Expanding (2.5) then gives the exact identity
\[
\partial^\bullet q_H+q_H\operatorname{div}_\Gamma W
=\partial_{\nu_H}H_\lambda^{\rm E}
                         +\operatorname{div}_\Gamma(q_HW_T). \tag{6.3}
\]
Combining the cap part of (2.4) and (6.2), and integrating the
tangential divergence in (6.3), yields
\[
\mathfrak h_\lambda(z)=
\int_{A_\lambda^H}
[(\partial_{\nu_H}H_\lambda^{\rm E})z
                         -H_\lambda^{\rm E}\partial_{\nu_H}z]\,dS
-\int_{\partial E_\lambda}(W\cdot\nu_E)q_s q_z\,dS.             \tag{6.4}
\]
If a chosen cap partition has an artificial edge not on the material,
one must add its edge term
\(\int_{\partial A}q_H(W_T\cdot\mu_A)z\); adjacent pieces cancel it.
For the full physical apertures, the rim is on the zero-trace material
wall, so this term is zero (or follows by an exhaustion with that trace).
It is not discarded on an arbitrary cut.

Equation (6.4) is an actual source-specific cancellation: normal
variation, area variation and cap tangential transport combine into a
Wronskian. It has no positive sign. The remaining material-wall normal
stress is real physical data. Pairing with only three lifts would not
control all \(\zeta\in Y^*\). The calculation proves neither a positive
lower bound nor a useful upper bound for the response.

## 7. Different attempt: old exact interior plus moved housing exterior

The first attempt estimated the actual derivative by absolute local
energies. We now construct a finite comparison using no unknown
\(s_\lambda\). Let \(I=\Omega\cap C\),
\(\Gamma_0=\partial C\), and \(g_0=\operatorname{Tr}_{\Gamma_0}s_0\),
extended by zero over the blocked part of the housing. This is the
actual old trace, including every physical mode and coefficient.
Zero material extension makes it a legitimate \(H^{1/2}(\Gamma_0)\)
trace. It is not freely selectable.

For each \(\lambda\), let \(P_\lambda\) be the complete outgoing
Dirichlet solver outside the smooth undrilled \(C_\lambda^H\), and put
\[
e_\lambda=
\big(P_\lambda[g_0\circ\Xi_\lambda^{-1}]\big)\circ\Xi_\lambda,\qquad
\widetilde s_\lambda=
\begin{cases}
s_0,&x\in I,\\
e_\lambda,&x\in\Omega\setminus\overline C.
\end{cases}                                                   \tag{7.1}
\]
Both traces on \(A_0^H\) equal \(g_0\). The Sobolev gluing theorem
(also obtained by distributional differentiation of two equal-trace
pieces) proves \(\widetilde s_\lambda\in H^1(\Omega)\).
It vanishes on every material wall: interior walls use \(s_0=0\);
exposed housing uses the zero part of \(g_0\). No material lifting is
missing. At zero, exterior uniqueness gives \(e_0=s_0\) outside \(C\);
hence \(\widetilde s_0=s_0\). Its exterior is exactly outgoing and
satisfies the full sphere condition. It matches all cut values, while
the conormal mismatch is kept below.

Define the pulled flux-density map
\[
\widetilde\Lambda_\lambda g=
J_\lambda^H\big[\partial_{\nu_H}P_\lambda
                      (g\circ\Xi_\lambda^{-1})\big]\circ\Xi_\lambda .
\]
This is the EXTERIOR housing DtN, so no inversion of a bounded-fluid
Dirichlet problem is hidden here. Let
\(\kappa_0^I=n_I\cdot\nabla s_0\) on \(A_0^H\), \(n_I=\nu_{H,0}\).
Because \(u_0=H_0+P_0g_0\) outside and \(s_0=u_0\) inside,
\[
\kappa_0^I=\widetilde q_0+\widetilde\Lambda_0g_0.                \tag{7.2}
\]
Interior integration by parts at zero and exterior integration at
\(\lambda\) give
\[
\mathcal B_\lambda(\widetilde s_\lambda,t)
=D_\lambda^I(s_0,t)+
\langle\kappa_0^I-\widetilde\Lambda_\lambda g_0,t|_{A_0^H}\rangle.
\]
Subtract from \(\mathfrak r_\lambda\) to obtain exactly (S).
The brackets are weak boundary pairings wherever needed. This is a
construction, not a definition of \(\widetilde s\) as the unknown exact
solution.

For additional clarity, the same residual has strong piecewise data
\[
f_\lambda=
\operatorname{div}[(C_\lambda-I_3)\nabla s_0]
                       +k^2(j_\lambda-1)s_0\quad\hbox{in }I,
\]
\[
d_\lambda=
\widetilde q_\lambda+\widetilde\Lambda_\lambda g_0
                       -n_I\cdot C_\lambda\nabla s_0
                                      \quad\hbox{on }A_0^H,   \tag{7.3}
\]
so \(\ell_\lambda(t)=\int_I f_\lambda t+\langle d_\lambda,t\rangle\).
When the divergence is integrated back, its boundary flux cancels the
additional \(n_I\cdot(C_\lambda-I_3)\nabla s_0\) in \(d_\lambda\);
one recovers (S). In particular it would be wrong to use the volume
form in (S) together with \(d_\lambda\) without this correction.
Every artificial subdivision of \(I\) must likewise retain both
conormal sides. Smoothness of \(s_0\) on the fluid side justifies
these formulas locally; their distributional version needs only
the stated \(H^1\) formulation.

Let \(\mathcal P_\lambda^Yg=\mathcal O e_\lambda(g)\), and
\(\mathcal G_\lambda=\operatorname{Obs}(U_{B_\lambda}-U_{C_\lambda^H})\).
Since \(s_\lambda-\widetilde s_\lambda=\mathcal B_\lambda^{-1}\ell_\lambda\),
\[
F_\lambda-F_0=
(\mathcal G_\lambda-\mathcal G_0)
-(\mathcal P_\lambda^Y-\mathcal P_0^Y)g_0
                      -\mathcal O\mathcal B_\lambda^{-1}\ell_\lambda .
                                                               \tag{7.4}
\]
The entire zero-point correction is zero. The first two terms form
one explicit exterior comparison, not unrelated arbitrary outputs.
Every mouth uses the SAME \(P_\lambda\). Formula (7.4) is valid on
the whole geometric interval, without a moment-complement assumption.

As a comparison check, the even simpler globally admissible choice
\(\widetilde s_\lambda=u_0-V_\lambda^H\) has
\(\ell_\lambda=-(\mathcal B_\lambda-\mathcal B_0)u_0\).
Its exterior comparison is \(-Q_\lambda\), so it recovers W7 R.1
exactly. It gives no norm gain. The piecewise choice (7.1) differs
substantively: its exterior solves the new homogeneous problem exactly,
and its volume defect is confined to \(I\); it pays for that change
with the explicit full exterior conormal defect (7.3).

## 8. Quantitative screening of the different comparison

The induced dual from (S) on an interior patch is obtained from (4.2)
by replacing
\[
P_\lambda\longmapsto -(C_\lambda-I_3)\nabla s_0,\qquad
q_\lambda\longmapsto k^2(j_\lambda-1)s_0,\qquad
\beta_\lambda\longmapsto
b_\lambda^{\rm comp}:=\widetilde q_\lambda-\widetilde q_0+
                 (\widetilde\Lambda_\lambda-\widetilde\Lambda_0)g_0.
                                                               \tag{8.1}
\]
For a cap density in \(L^2\) this gives (4.3) with these replacements.
For a general boundary functional the last term is, exactly,
\[
\frac{\|\tau\mapsto\langle b_\lambda^{\rm comp},
                          E_p\tau|_{A_0^H}\rangle\|}
 {|A_p|\rho_p};
                                                               \tag{8.2}
\]
one cannot assert an \(L^2\) density for a generic \(H^{1/2}\) datum.
This qualification matters for a cap trace extended by zero through
the blocked housing. Physical smoothness in the original fluid does
not automatically make that extension a globally smooth housing datum.

Some actual old-field norm information IS supplied. Let
\(\mathcal K=I\cap\operatorname{supp}W\). The supported cavity functions
vanish there. In the original endpoint source representation only,
write \(u_0=v_{{\rm bg},0}+w_0^{\rm phys}\alpha_0\) and
\(\gamma_0=t_h\alpha_0\), \(t_h=h^3e^{-\mu_{\rm ch}/h}\).
BE009 (4.2), (5.4) and AFFC's fixed-box bounds, with their actual
root-map norm conversions, give constants for this old design such that
\[
\|s_0\|_{H^1(\mathcal K)}
\le h^{3/2}\left[C_{\rm bg}
+\sqrt3 C_{\rm lift}\frac{C_c+e_c(h)}{t_h}\right],\qquad
|\gamma_0|\le C_c+e_c(h).                                    \tag{8.3}
\]
Here \(C_c=\sup_{K_\beta\times K_A}|(A-ikG)^{-1}b_{\rm load}|\);
\(e_c(h)=2(\Delta_b+k\Delta_G C_c)/(kg_K)\), exactly as in AFFC (6.6).
For (8.3), the physical lift is compared with the supported physical
mode; that mode is zero on \(\mathcal K\). The three-column bound follows
by Cauchy–Schwarz. The root is \(O(h^3)\), already inside its original
ball. The displayed constants retain \(k\) and the original conversion
factors; they are not new universal constants.

On the OLD receiver, BE009 (6.4) gives the sharper lift bound
\(C h^{3/2}e^{-\mu_{\rm ch}/h}\). After multiplication by
\(\alpha_0=\gamma_0/t_h\), its factor becomes \(C h^{-3/2}|\gamma_0|\),
not \(Ch^{3/2}|\gamma_0|\). The actual \(W\)-band is not proved to lie
entirely in that receiver: it can include earlier terminal or curved
tube portions. Hence this sharper estimate cannot replace (8.3) on
the whole support. Within the old tubes its weighted estimate carries
the actual local weight and inlet/exit normalization, as read in §6.

The old trace itself has the finite bound
\[
\|g_0\|_{L^1(\Gamma_0)}
\le\sqrt3(C_c+e_c(h))M_{\rm TV}+C_{\rm bg,tr}h^3.               \tag{8.4}
\]
This follows from
\(g_0\,dS=\sum_{j=1}^3\gamma_{0,j}\mu_{h,j}+d\nu_{\rm bg}\),
with all three original measures and the background. It is useful
for separated observation, but does not bound the boundary
\((\widetilde\Lambda_\lambda-\widetilde\Lambda_0)g_0\)
in (8.2): the DtN has positive differential order.
Thus neither an aperture mass nor its total variation is silently used
as the needed \(H^{1/2}\) or conormal bound.

Equations (2.2), (8.3) and
\(\|C_\lambda-I_3\|\le e^{5K_\lambda}-1\),
\(\|j_\lambda-1\|\le e^{3K_\lambda}-1\)
give a genuine finite majorant for the interior part of (8.1).
They have not been shown to pay \(S/48\). In particular the selector
does not compare \(a/t_h\), the combined cap/volume defect, or the
transported full cut norm with this budget. A possibly huge upper bound
does not prove the actual quantity large; the cap and volume terms in
(S) may cancel when coupled through the complete receiver.

For separated output the exact cap reconstruction is
\[
\mathcal P_\lambda^Y g_0=
\int_{\Gamma_0}K_\lambda(y)g_0(y)J_\lambda^H(y)\,dS_y,
\quad K_\lambda(y)=\operatorname{Obs}P_{\lambda,\Xi_\lambda y}.
                                                               \tag{8.5}
\]
On a cap chart this has physical factor \(A_p\rho_p^2\), with its
full chart Jacobian, when the trace field is \(A_p\) times its scaled
trace. Thus changing \(A_p\) cancels between (4.2), the solution
reconstruction and (8.5); it is not a new physical attenuation.
All \(Y^*\) functionals may be applied to (8.5), retaining all angular
and annular modes and cross-mouth correlation.

The unproved quantity is consequently more specific than an unspecified
derivative constant: it is the energy-dual size and matched propagation
of the COMBINED vector-gradient, mass, and cap-conormal functional
(8.1), with its common exterior comparison in (7.4), on the frozen
interval. The original selector pays \(E_+(h)\), trace-mass errors,
Gram and source geometry on a fixed-housing retuned box; it neither
contains this functional nor bounds a derivative of its \(C^0\) errors.
No new \(h_0,\delta_0\), or smaller amplitude is substituted.

## 9. Stress tests and limits of the conclusions

Three proposed shortcuts were tested.

1. Dropping the virtual-cap jump is inconsistent with (6.1)–(6.2).
   Its missing term is explicitly \(-\int q_H W\cdot\nabla z\).
   The calculation does not assert that this integral is nonzero for
   the actual frozen parameters; it shows that the derivation must keep it.
2. Matching only values makes (7.1) \(H^1\), but does not make
   (7.3) vanish. Assuming equality of conormals is precisely an extra
   equation. No actual lower bound on that mismatch was found.
3. Using the small cap support twice pays the old complementary
   background. It does not pay (8.3), (8.2), or the full transpose
   field. Normalizing the field by another \(A_p\) cannot alter (3.3)
   and (8.5) jointly.

These checks refute no actual path and establish no certificate-class
impossibility. They leave a lack of a sufficient calibrated estimate.
The current outcome is therefore D, not C. It is also not B: the
local inequalities have remaining field norms and uncalibrated
finite-cell/receiver constants, and no rigorously priced portion of
the total response budget has been obtained.

## 10. Final scoped component proposition and conditional consumer

Under the frozen source, geometry and field hypotheses in
MATHEMATICAL_STATEMENT.md, equations (1.1)–(8.5) establish:
the repaired fixed physical moments and separation; the exact actual
forcing and cap derivative; the complete limiting energy inverse and
the finite-cell induced functional; corrected two-sided cut and
localization laws; the cap Wronskian cancellation; and the explicit
old-interior/moved-exterior comparison with residual (S).
Their proofs are the computations in §§1–8. No complement inverse
on the collar is used.

For any full response certificate obtained later, the downstream
arithmetic is already fixed:
\[
\|F_a\|_X\le S/32+S/48=5S/96,\qquad
e_{\rm in}/2-5S/96\ge S/1280>0.
\]
The complete field varies continuously along the legal compact
source-plus-collar path by local inverse continuity. If the unpaid
response bound held, the first actual half-level would exist and have
\(e_{\rm out}=e_{\rm in}/2\ge203S/3840>0\), with costs charged only
through that level. At intermediate collar parameters the residual is
\(F_\lambda-Q_{\rm tail}(\lambda)\), not \(F_\lambda\).

That implication is conditional. This component package has no
certified half-level, response payment, new endpoint or endpoint
reentry. FIRST_UNPROVED_ARROW.md records the first missing estimate
in the calculation, and RANGE_AND_BUDGET.md records the unpaid
consumer and exact inherited scope.
