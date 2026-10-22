# Complete stage11n26 author diagnostic evidence

Status: AUTHOR / UNVERIFIED numerical diagnostic and conditional framework. Zero fact_submit. Original fixed k,d and coefficient-one plane retained. No actual matching pair constructed or excluded. Plan GM be89b032e862ac0b.

## FILE: results/launch-20261021/C_C081_ACTUAL_OUTWARD_RETURN/SCOPE.md

# C081 actual outward-return diagnostic — scope fixed before computation

Worker stage11n, continuation round26. Execution backend PHAROS.
AUTHOR / UNVERIFIED. No fact_submit is authorized or performed.

The object is the exact C081 C4 inner solid torus, at normalized k=1,
R=3, a=(4/5){1+(3/20)[sin(phi)+(37/100)sin(2phi+theta)
+(23/100)cos(3phi-2theta)]}, and the coefficient-one incident plane
p_0(x)=exp(i d_0.x), d_0=(sin(7/10),0,cos(7/10)). All three
nonaxisymmetric modes are retained. No wall shape is varied in this run.
For originally prescribed k,d, choose a proper rotation Q with Qd_0=d
and use QA/k, with field U_0(k Q^T x). This retains the original unit
plane, complete outgoing field and whole complex FF4 convention.

The tested phase reference is fixed BEFORE solving:
zeta(phi,theta)=p_0(X_a(phi,theta)). It is analytic, periodic and never
zero, has modulus one, and needs no inferred phase lift of U or q.
Its explicit real exponent is not an assertion about the phase of q.

The complete geometric band is
K={X_r(phi,theta): (phi,theta) in T^2, a(phi,theta)+1/5 <= r <=14/5}.
Thus g=eta=1/5 and b<=3-eta. Any proposed analytic graph b in this
band is a legal strictly enclosing solid torus. Its material and full
boundary and exterior are connected. The physical gap is proved in
PROOF.md; a radial gap is not silently identified with Euclidean gap.
Candidate graphs with 2 max b < pi are screened out independently.

Question: does W=Re(conj(zeta) U_0(X_r)) have a credible nontrivial
zero graph covering all angles in this band, preferably a complete
negative-to-positive strip with strictly positive radial derivative?
If so, the ENTIRE remaining imaginary trace must also be examined.
If some whole radial fibers have no scalar return, this defeats this
specified reference/band entrance, without excluding other references,
larger allowed geometries, critical walls or different inner obstacles.

ONE fresh bounded default-tier computation is authorized. No historical
program or floating certificate is replayed; both source systems are
solved afresh from the exact geometry. Historical C4 supplies only the
interior source placement rule and the two resolution choices.
All numerical files live in the project computation/ directory.

No output is a certified actual-field estimate without the complete
Dirichlet inverse, full-wall residual and all coverage/roundoff bounds.
No numerical zero is a physical zero or an original counterexample.
No shape optimization follows unless an actual credible entrance appears.

The prior C050 genus-five connected screen remains a successful legal
CB geometry, with its original Schur/load/two-phase construction and
the scoped even-trace obstruction preserved. It is not rerun here.
R019's actual disconnected original-plane construction and its local
illumination/control degree remain successful at their original scope.
Nothing here transfers those results to connected physical matching.


## FILE: results/launch-20261021/C_C081_ACTUAL_OUTWARD_RETURN/FORMULATION.md

# Physical formulation and precommitted finite diagnostic

Use the geometry, fixed source and band of SCOPE.md. Write Gamma=partial A,
nu for its normal into its own complete exterior G, U=p_0+s for its
actual sound-soft field, q=partial_nu U, and
Phi(x,y)=exp(i|x-y|)/(4 pi |x-y|). The complete actual equations are

  U(x)=p_0(x)-integral_Gamma Phi(x,y) q(y) dS_y, x in G;
  S_Gamma q=p_0 on Gamma;
  F(omega)=-integral_Gamma exp(-i omega.y)q(y)dS_y.

These conventions are the accepted part 1 of fact edce6d1507222d53.
At a resonant interior frequency the displayed single-layer equation
alone is not inverted or used to select q. q is the actual outgoing
Dirichlet source, equivalently partial_nu p_0-Lambda_G(p_0|Gamma).
No mode, wall patch or zero of q is discarded.

For each n=(64,20) and (80,24), take its full tensor grid of phi,theta
and put one source at X_{(2/5)a}(phi,theta), strictly inside A.
Solve the square complex collocation system

  sum_j Phi(X_a(phi_i,theta_i),y_j)c_j=-p_0(X_a(phi_i,theta_i)).

The resulting V_N=p_0+sum c_j Phi is exactly outgoing after subtracting
the original unit plane and solves Helmholtz on the whole own exterior
when the mathematical coefficients/coordinates are fixed. Its full
wall residual r_N=V_N|Gamma is retained. If E_G[f] is the actual full
outgoing exterior Dirichlet response, then exactly

  U=V_N+E_G[-r_N], q=q_N+Lambda_G[-r_N],
  F=F_N+F_{E_G[-r_N]}, F_N=sum_j c_j exp(-i omega.y_j).

There is no freely tunable incoming amplitude or physical density.
The finite-source systems are an approximation device for this one U.

The derivatives used in the computation are analytic:

  grad_x Phi=Phi(i-1/R)(x-y)/R, R=|x-y|;
  partial_r U_N = i(d_0.e_r)p_0 + sum c_j grad Phi.e_r,
  e_r=(cos(theta)cos(phi),cos(theta)sin(phi),sin(theta)).

Full wall normals and angular tangents come from differentiating the
exact a(phi,theta), not finite differences. Dense wall residual and its
two parameter derivatives, and q_N on that entire grid, are recorded.

Fixed finite sampling, not an optimization:

* Both source resolutions: same complete 64 x 32 angular grid and 65
  affine radial levels from a+1/5 to14/5. Retain full complex V_N and
  radial derivatives at all 133120 points per resolution.
* Independent wall check: 160 x64 tensor samples shifted by (1/3,1/5)
  of a cell. This is neither a supremum nor an inverse estimate.
* Fine source system only: an independently shifted 32 x16 x65 grid
  over the same complete band, to expose angular-grid dependence.
* Four predetermined side fibers (phi,theta)=(pi/2,0),(pi/2,pi),
  (3pi/2,0),(3pi/2,pi), each with1025 radial levels, both systems.
  These are additional witnesses, not a replacement for the full band.
* For every negative-to-positive sampled radial bracket on the main
  angular grid,16 bisections using the same finite source field; record
  the entire collection of roots, radial derivatives and imaginary
  residuals. Also count negative crossings and missing fibers. No
  single-root-per-fiber assumption is imposed.
* Full sphere diagnostic:64 Gauss-Legendre latitudes x128 longitudes,
  both systems, retaining the full complex finite-source far field.

No new geometry or phase is selected after seeing the output. The
run has one CPU, default2G/10min cap, at most the two specified dense
linear solves, bounded evaluation batches, and no subprocesses. Scripts,
arrays, coefficients, raw summaries and logs are under
../../computation/stage11n_c081_outward_20261022/ from this worker.

The anticipated numerical answer is deliberately weaker than a proof.
For the actual band values and derivatives the missing quantities are
delta_j=||E_G[-r_N]||_{C^j(K)}, j=0,1,2, together with validated
finite-sum evaluation and complete-cell coverage errors. If one fiber
has a certified finite-source positive lower bound m and delta_0<m,
that fiber cannot meet ANY scalar zero graph for this fixed zeta.
If a complete strip has margins c_0,c_1, transfer requires the value
error below c_0 and radial-derivative error below c_1 everywhere.
The full inverse and the omitted tail cannot be replaced by agreement
of these two solves. ERROR_AND_TAIL.md gives the precise obligations.

Post-run amendment, preserving the original plan above: the proposed
half-cell-shift32x16 angular grid is exactly the odd-index subset of
the64x32 grid, so its intended independent angular coverage was not
achieved. It is reported only as a duplicated subsample in RESULT.md.
No extra computation was launched. The160x64 wall-residual grid has
different noncollocation shifts and does supply a separate wall sample
set, still without any continuum or full-inverse certification.


## FILE: results/launch-20261021/C_C081_ACTUAL_OUTWARD_RETURN/PROOF.md

# Exact geometry, correction and conditional obstruction

Worker stage11n26. AUTHOR / UNVERIFIED; zero fact_submit.
The claims proved below are the exact analytic framework for the bounded
diagnostic, not a claim that its numerical antecedents hold for the actual
field. In particular the conditional obstruction in section5 has unpaid
finite-sum certification and actual-response hypotheses. No new fact is
used downstream without verification. The numerical evidence and the
precise unpaid arrows are in RESULT.md and ERROR_AND_TAIL.md.

## 1. Complete physical objects and a positive Euclidean gap

Let T^2=(R/(2pi Z))^2, with coordinates phi,theta. Define

 a(phi,theta)=(4/5){1+(3/20)[sin(phi)+(37/100)sin(2phi+theta)
                          +(23/100)cos(3phi-2theta)]},
 X_r(phi,theta)=((3+r cos(theta))cos(phi),
                (3+r cos(theta))sin(phi),r sin(theta)).

Let A consist of the core circle C={rho=3,z=0}, together with all points
X_r with0<r<a(phi,theta). Here rho=sqrt(x_1^2+x_2^2). Let b be any
real analytic periodic function with a+1/5<=b<=14/5, and define B_b by
the same rule with a replaced by b. Its full boundary is Gamma_b=X_b(T^2).
The closed exterior band is K={X_r:a+1/5<=r<=14/5}.

The coefficient sum1+37/100+23/100=8/5 gives

 76/125<=a<=124/125,
 |a_phi|<=729/2500,  |a_theta|<=249/2500.                 (1.1)

Indeed differentiation multiplies the second and third terms in a_phi
by2 and3, and those in a_theta by1 and2; the absolute sums are
(3/25)(1+74/100+69/100) and (3/25)(37/100+46/100).

For r<3, rho=3+r cos(theta)>0. Thus phi is recovered from(x_1,x_2),
and r,theta are recovered as polar coordinates of(rho-3,z). On any
positive radial graph c(phi,theta), let e_r=partial_r X and let e_phi
be the azimuthal unit vector. The theta tangent equals
c_theta e_r+c e_theta and is nonzero because c>0. The phi tangent has
the nonzero component(3+c cos(theta))e_phi perpendicular to the
meridional plane. The tangents are independent. These inverse
coordinates prove injectivity of the graph; compactness proves it is
embedded. The level r-c defines its material side because its radial
derivative is1. Both A and B_b are bounded open and nonempty.

For completeness, their topology can be obtained without assuming that
every star-shaped fiber map is smooth at its polar center. Interpolate
c_t=(1-t)/2+t c. Each c_t lies strictly between0 and3, uniformly in
t and the compact angular torus. In a small tubular collar of r=c_t,
use the smooth vector field(c-1/2)e_r; multiply it by a smooth cutoff
which is one on the moving graph and supported in0<r<3, away from
both the core and the rotation axis. Its time-dependent flow exists
globally, equals the identity outside a compact set, and moves the
standard radius1/2 graph exactly through X_{c_t}. It maps the
enclosed material to the displayed radial material. The standard solid
torus has connected material, connected complete boundary and connected
exterior (each exterior meridional point connects outwards to infinity,
and the axis supplies the interior-hole route). An ambient diffeomorphism
preserves all three connectedness properties. Thus these are legal CB
obstacles, and the pointwise strict radial inequality gives closure(A)
compactly contained in B_b.

There is also a uniform Euclidean gap, not just a coordinate gap:

             dist(K,Gamma_a)>=1/20.                    (1.2)

To prove this, put F(x)=r(x)-a(phi(x),theta(x)). The tube distance r
to the core circle is globally1-Lipschitz. Every x in K has r>=101/125
and rho>=1/5. Suppose y in Gamma_a satisfies |x-y|<1/20. The straight
segment from x to y remains where rho>3/20 and r>3/4. Here tubular
coordinates are smooth and orthogonal, and

 |grad F|^2=1+(a_theta/r)^2+(a_phi/rho)^2
          <=1+[(249/2500)/(3/4)]^2+[(729/2500)/(3/20)]^2<16.

The fundamental theorem of calculus on this segment gives
F(x)-F(y)<4/20=1/5. But F(x)>=1/5 and F(y)=0, a contradiction.
Hence(1.2). Since Gamma_b is contained in K, it also bounds the gap
between the two complete walls. In physical coordinates this gap is
at least1/(20k). K lies inside B_8 since |X_r|<=3+r<=29/5<8.

## 2. Fixed physical loading, full source and normalization

Set d_0=(sin(7/10),0,cos(7/10)), p_0(x)=exp(i d_0.x). Let U=p_0+s
be the actual complete sound-soft field for A, with outgoing s,
and let q=partial_nu U on all Gamma_a. The normal is into the fluid.
Part1 of native fact edce6d1507222d53 gives, with every source patch
and every q zero retained,

 s(x)=-integral_Gamma_a exp(i|x-y|)q(y)/(4pi|x-y|)dS_y,
 F(omega)=-integral_Gamma_a exp(-i omega.y)q(y)dS_y.       (2.1)

This is the FF4 convention s(R omega)=exp(iR)F(omega)/(4pi R)+O(R^-2).
The actual q can be defined as partial_nu p_0-Lambda_G(p_0|Gamma_a),
as in part4 of the same fact. Inverting a resonant single-layer
equation is neither required nor justified by(2.1).

For any preassigned physical k>0 and d in S^2, choose Q in SO(3) with
Qd_0=d. Put A_phys=QA/k and U_phys(x)=U(k Q^T x). The Laplacian
scales by k^2, and p_0(k Q^T x)=exp(ik d.x), with coefficient one.
The radiation condition transforms into the physical one. Direct
substitution in the displayed asymptotic gives

 F_phys(omega)=F(Q^T omega)/k,
 q_phys(Qy/k)=k q(y).                                   (2.2)

All candidate outer graphs transform by the same map. Nothing in the
computation changes d_0 or its physical image after the geometry is fixed.

Let y_j=X_{(2/5)a}(phi_j,theta_j) for either specified finite tensor
grid. By(1.1), all sources are strictly inside A, with positive radial
margin(3/5)a>=228/625. For arbitrary fixed complex coefficients c_j,
define

 V_N=p_0+sum_j c_j Phi(x,y_j),
 r_N=V_N|Gamma_a, Phi(x,y)=exp(i|x-y|)/(4pi|x-y|).

It solves Helmholtz throughout G; its scattered part is outgoing.
Let E_G[f] denote the complete outgoing Dirichlet response on G.
The field V_N+E_G[-r_N] solves the same equation, has zero complete
wall trace, the original unit plane, and outgoing scattered part.
Complete outgoing Dirichlet uniqueness identifies it with U. Taking
normal traces and far fields proves

 U=V_N+E_G[-r_N], q=q_N+Lambda_G[-r_N],
 F=sum_j c_j exp(-i omega.y_j)+F_{E_G[-r_N]}.              (2.3)

The outgoing uniqueness used here is part of the foundation explicitly
proved in edce6d1507222d53 section0: Green's imaginary identity kills
the whole far field for zero boundary data, the convergent outgoing
expansion kills the field outside an enclosing sphere, and unique
continuation uses the connected complete own exterior. Thus there is
no hidden component, incoming wave or freely chosen source in(2.3).

The norm model in ERROR_AND_TAIL.md follows by applying the actual
full truncated-exterior inverse to an inner trace lift and then local
elliptic estimates on the positive-distance set K. No numerical upper
bound for that inverse, lift composition or regularity constants has
been established. The exact identities(2.3) hold independently of
whether the matrix solve is accurate or its residual is small.

## 3. What a complete scalar return would and would not prove

Fix the explicit analytic, periodic, nonzero reference
zeta(phi,theta)=exp(i d_0.X_a(phi,theta)). It has modulus one. Define

 W(r,phi,theta)=Re(conj(zeta)U(X_r)),
 H(r,phi,theta)=Im(conj(zeta)U(X_r)).

No division by q occurs, and no global phase lift of U or q is used.
Suppose analytic complete graphs l,u in the allowed band satisfy
l<u, W(l)<=-c_0, W(u)>=c_0, and partial_r W>=c_1 on every point
between them, with c_0,c_1>0. Along each fiber the intermediate value
theorem and strict monotonicity give exactly one root b. The analytic
implicit-function theorem applies because the radial derivative is
nonzero; uniqueness makes the local analytic roots agree on overlaps
and across both periodic seams. Compactness keeps b inside(l,u).
Section1 makes B_b a legal outer CB. Its complete remaining trace is
i zeta H(b,phi,theta), and is zero if and only if H(b)=0 EVERYWHERE.

If this second equation holds, U restricted to the complete exterior
of B_b has the original unit plane, is outgoing after subtraction of
that plane, and has zero entire boundary trace. Exterior uniqueness
therefore identifies it with U_{B_b}, giving equal full FF4. This is
only a conditional implication. Neither a real root nor smallness of
one angular moment proves its second premise.

Conversely, if W is strictly positive on any one whole fiber in K,
no complete scalar zero graph for this zeta can lie in K: every graph
takes exactly one point on that fiber. More strongly, if U has no
complex zero on that fiber, no complex zero graph in K exists for ANY
choice of phase reference. This geometric observation applies to all
analytic or continuous b in the specified band, not just the sampled
constant-radius surfaces.

## 4. The width screen and its exact role

If a bounded outer obstacle B is contained in a slab of width w<pi
at normalized frequency1, it cannot form a strict nested equal-data
pair with an inner original obstacle. Indeed, by native fact
e069ec44db95bf21, equality holds in the outer complete exterior. Smooth
traces of the inner actual field U_A then vanish on the outer wall as
well as the inner wall. Its restriction to the nonempty shell is a
Dirichlet Helmholtz field. It is nonzero: otherwise it would vanish
on an open subset of the connected exterior of A and hence everywhere,
contradicting the unit incoming plane and outgoing condition. Green's
identity gives integral|grad U_A|^2=integral|U_A|^2.

Extend it by zero to the slab. For smooth compactly supported functions
in an interval(0,w), expanding in sin(n pi z/w) gives
integral|f'|^2>=pi^2/w^2 integral|f|^2. Density extends this to H1_0;
integrating over the transverse variables proves the same inequality
for the slab extension. Since pi^2/w^2>1, it contradicts the energy
identity. For a smooth strictly nested shell the zero extension belongs
to H1_0, so no irregular-boundary assumption is needed here.

By(1.1), the exact C4 body A lies in the slab |z|<124/125 of width
248/125<pi; it therefore cannot be the OUTER original member. In this
packet A is always the inner member. A candidate B_b with2 max b<pi
has the same screen, because |z|<max b. The entire search band reaches
14/5, so this screen does not by itself exclude its thick graphs.
An individual small radial root is not promoted to a thin full wall.
Under(2.2) the width threshold is pi/k. This is a direct author proof
of the supplied card's screening argument, not a separate submitted fact.

## 5. Quantitative conditional whole-graph obstruction on a fixed side ray

The following implication gives a concrete certification budget. It
does not claim that its numerical premises have been proved.

Use the exact source locations in section2, with any finite coefficient
list satisfying sum|c_j|<=400. Let

 x(r)=X_r(pi/2,0)=(0,3+r,0),
 I=[28/25,14/5], r_l=28/25+l(21/12800), 0<=l<=1024.

Suppose exact finite-sum evaluations certify

           Re V_N(x(r_l))>=149/1000 for all l.           (5.1)

Then Re V_N(x(r))>57/1000 for every r in I. If in addition

       ||E_G[-r_N]||_C0(x(I))<=1/20,                   (5.2)

the actual field satisfies Re U(x(r))>7/1000 throughout I. In
particular there is no complete complex-zero graph a+1/5<=b<=14/5,
independently of which phase reference one uses for a scalar test.

Proof. At(phi,theta)=(pi/2,0), all the nonconstant extra trig terms
except sin(phi) vanish, so a=23/25 and a+1/5=28/25. The reference
zeta=1 there, and p_0(x(r))=1, since d_0 has zero second coordinate.
The distance to the core circle is1-Lipschitz, while every y_j has
that distance <=(2/5)(124/125)=248/625. Consequently

 |x(r)-y_j|>=28/25-248/625=452/625>18/25.

Differentiating the exact Green kernel along this unit-speed line gives

 |d V_N(x(r))/dr|
 <=400/(4pi){25/18+(25/18)^2}
 <(100/3)(1075/324)<111,                                (5.3)

where pi>3 suffices. For every r in I the nearest r_l is at distance
at most21/25600. Thus(5.1),(5.3) give

 Re V_N(x(r))>=149/1000-2331/25600>57/1000.

Adding the full correction in(5.2) gives the claimed7/1000 margin.
Every permitted full graph has b(pi/2,0) in I and would contradict
this nonzero actual field. This proves the implication.

The fine floating run suggests sum|c_j|=389.3006009 and the minimum
in(5.1) approximately0.1495775732. These are NOT interval certificates
for(5.1) or the coefficient bound, and(5.2) is wholly unproved. The
large gap between the observed residual and the proposed1/20 response
budget cannot be justified by dividing them and inventing an inverse
constant. The computation supports a concrete negative diagnostic;
it does not establish this conditional exclusion's hypotheses.

## 6. Finite-source angular tail versus actual-response tail

Every exact source has |y_j|<=3+248/625<7/2. Let C=sum|c_j| and let
P_L(omega) replace each exp(-i omega.y_j) in F_N by its Taylor
polynomial of degree L. The scalar Taylor remainder at |omega.y_j|
<=7/2 is at most exp(7/2)(7/2)^(L+1)/(L+1)!; summing absolute
values yields ||F_N-P_L||_infinity<=epsilon_L as stated in
ERROR_AND_TAIL.md. This pays every spherical degree above L for F_N.

At L=48, |P_L|^2 is a polynomial of total degree<=96 restricted to
the sphere. The128 equally spaced longitudes integrate every
nonconstant Fourier frequency of absolute value<=96 to zero. Terms
remaining after this integration are polynomials of degree<=96 in
mu=cos(polar angle): the total transverse degree is even, producing
powers of1-mu^2. The64-point Gauss-Legendre rule integrates them
exactly, since its exactness degree is127. This follows directly by
dividing any polynomial of degree<=127 by the degree64 Legendre
polynomial: the remainder has degree<=63 and is integrated exactly
by its interpolation weights, while the quotient has degree<=63,
so orthogonality makes the integral of its product with the Legendre
polynomial zero; that product also vanishes at every quadrature node.
Let Q be this positive
quadrature, with total weight4pi. The two triangle inequalities in
L2 and in the weighted sample Euclidean norm give

 | ||F_N||_L2-sqrt(Q|F_N|^2) |
 <=||F_N-P_L||_L2+sqrt(Q|F_N-P_L|^2)
 <=2 sqrt(4pi) epsilon_L.

This is an exact analytic statement for exact evaluation and exact
nodes/weights, not a bound on floating roundoff. Moreover F_N is not
the actual F; the separate term F_{E_G[-r_N]} in(2.3) remains. The
very small printed Taylor tail does not pay that missing physical term.

## 7. Interpretation boundary

The diagnostic below can reject confidence in this particular complete
return entrance. It cannot refute arbitrary toroidal counterexamples,
assert an actual global q phase, or certify any zero or nonzero wall
without the full error conditions. No closed eigenspace is substituted
for the actual source, and no continuation from the earlier positive-gap
spectral or central-inversion branch is assumed.


## FILE: results/launch-20261021/C_C081_ACTUAL_OUTWARD_RETURN/RESULT.md

# Result: no credible complete return in the tested C081 band

AUTHOR / UNVERIFIED numerical diagnostic. One default-tier pharos compute
job completed successfully in26.11 seconds. Both finite-source fields
were freshly solved; there was no historical coefficient/program replay,
shape optimization, new actor or fact_submit.

For the exact C4 inner geometry and unit oblique plane, the fixed
reference zeta=p_0(X_a) gives no credible complete scalar return graph
in a+1/5<=r<=14/5. Missing returns occur across most sampled angles,
including four predetermined complete side fibers. This is a scoped
negative diagnostic; the actual full-response correction is not certified.

The sampling count is133120 per main field:64 longitudes,
32 meridional angles and65 radial levels. The complete arrays, not
only selected meridians, are retained in the linked output directory.

| Main-grid diagnostic |64x20 sources|80x24 sources|
|---|---:|---:|
| strictly positive at all radial samples |1455/2048|1455/2048|
| strictly negative at all radial samples |327/2048|327/2048|
| no sampled scalar sign change |1782/2048|1782/2048|
| upward crossing brackets |33|33|
| downward crossing brackets |233|233|
| maximum sampled crossings on one fiber |1|1|
| whole-band sampled W range |[-1.766440,1.853644]|[-1.766443,1.853640]|
| whole-band sampled partial_r W range |[-1.155832,1.030437]|[-1.155834,1.030438]|

The nominally shifted fine32x16x65 grid has437/512 fibers without
a sampled sign change:356 positive,81 negative,11 upward crossings
and64 downward crossings. **Post-run coverage audit:** its half-cell
shift makes its angular nodes exactly the odd-index subset of the
main64x32 grid: (j+1/2)/32=(2j+1)/64, and similarly for theta.
It adds NO independent angular coverage. The pre-run intended
independence was a sampling-design error; the source and raw output
are preserved unchanged, and no second job was run to hide or fix it.
The main full-period64x32x65 diagnostic and both1025-level side-ray
checks are unaffected, but remain finite sampling, not a continuum
certificate. The independent shifted160x64 wall grid is distinct
from both collocation grids.

The prescribed side fibers, each tested at1025 radial levels in BOTH
models, show the following fine-model minima:

| (phi,theta) | starting r | min sampled W | min sampled modulus of U_N |
|---|---:|---:|---:|
| (pi/2,0) |1.12|0.1495775732|0.1948431619|
| (pi/2,pi) |1.12|0.0818454190|0.2376299999|
| (3pi/2,0) |0.88|0.1651186273|0.2099234013|
| (3pi/2,pi) |0.88|0.0931472579|0.2498784085|

Their fine-model radial real derivative sample minima are respectively
0.38176037,0.09932210,0.29776946,0.01078057. The first side ray has
p_0=zeta=1 identically. Every full graph in the band must intersect
that ray, so this cannot be repaired by patching together roots from
other angular regions. PROOF.md section5 gives a whole-geometric
conditional certificate: if the finite sums certify sampled Re V_N
>=0.149 and sum|c_j|<=400, the exact finite-source fiber has margin
>0.057; a full actual correction <=0.05 there would retain >0.007.
Those certification hypotheses have NOT been proved. They identify
the precise missing quantitative arrow, rather than calling the
floating line an actual obstruction.

There is no full scalar graph on which to define a whole-torus second
phase. For completeness, EVERY detected upward crossing on the main
two-angle grid was bisected16 times, and its complex value and radial
derivative were stored. For the fine model these33 partial roots have
r in[1.319185648,2.793838236], positive sampled derivative in
[0.021020726,0.226814725], and scalar error at most4.10e-8. Their
remaining imaginary values range from-1.112682359 to-0.045516103;
sample RMS is0.474322574 and maximum modulus is1.112682359.
These are values over the entire detected partial set, not a norm of
a nonexistent full-torus residual. The tiny scalar errors are only
bisection accuracy. They neither imply small complex trace nor pay
the correction e_N. No near-root of the original two-wall problem
was obtained. Individual roots below pi/2 are not promoted to a thin
complete wall; the complete outer-body slab screen remains in force.

The fresh whole-wall and original-amplitude diagnostics are:

| Quantity |64x20|80x24|
|---|---:|---:|
| sources |1280|1920|
| estimated reciprocal matrix1-norm condition |4.33e-7|2.75e-8|
| sum of coefficient moduli |389.334599|389.300601|
| collocation max residual |2.55e-15|2.18e-15|
| shifted whole-wall sampled max residual |3.14820e-4|3.35466e-5|
| shifted whole-wall residual L2 quadrature |5.88075e-4|6.05047e-5|
| sampled max phi derivative of wall residual |9.94824e-3|1.59281e-3|
| sampled max theta derivative of wall residual |7.71676e-4|8.54238e-5|
| sampled q_N minimum modulus |0.0151630|0.0152146|
| q_N L2 wall quadrature |14.225940|14.226298|
| F_N full FF4 L2 sphere quadrature |116.682231|116.683671|

The positive sampled q_N minimum does NOT prove q_N or actual q is
nonzero on the complete wall. All points were retained, including the
patches of the historical candidate q zeros; no q phase normalization,
winding conclusion or deletion was used. The larger far-field numbers
use the original FF4 amplitude, not a rescaled or unit-norm response.

The two approximations differ by at most9.22313e-5 in U_N and
1.14883e-4 in its radial derivative on the main band samples;
6.99695e-5 and9.87732e-5 respectively on the prescribed side samples;
and2.64470e-3 in F_N at the sphere samples. Agreement is useful
diagnostically but is not an estimate of U-U_N. The finite-source
Taylor48 uniform-tail expression is9.67265e-33 for the fine model,
and the corresponding analytic L2 quadrature-tail expression is
6.85773e-32. These omit floating evaluation error AND the separate
unpaid full physical correction F_eN; they are not actual far-field
accuracy claims. The optical-identity defect decreased from5.32768e-4
to6.70921e-5 but is only another scalar diagnostic, not a full-source
inverse or tail bound.

Route decision: **no** for continuing this exact inner seed, fixed
reference and band into small shape corrections. The first full scalar
entrance is absent in the diagnostic, and even its partial upward
returns carry order-one second phase. There is no basis for invoking
a full residual derivative or a small-inner-wall family. General C081
actual non-return is still unproved; other references, larger bands,
finite inner-body changes and general CB matching remain open. A
different phase reference alone cannot cure an actual complex nonzero
fiber if the conditional certificate is eventually established.

A useful next action, only if the main wants a rigorous exclusion of
this exact band, is to certify the first side fiber and its full
response correction under PROOF.md section5. Otherwise this bounded
diagnostic is complete; do not launch another parameter or phase scan.

Artifacts from this worker directory:

* [full computation summary](../../../../../computation/stage11n_c081_outward_20261022/summary.json)
* [single fresh source](../../../../../computation/stage11n_c081_outward_20261022/outward.py)
* [progress log](../../../../../computation/stage11n_c081_outward_20261022/progress.log)

The source/array manifest lists every output and its hash. The principal
arrays are band_main_64x20.npz, band_main_80x24.npz,
band_shifted_80x24.npz, wall_*.npz, witness_*.npz,
partial_roots_*.npz, far_*.npz and sources_*.npz. All are numerical
diagnostics and remain inside computation/.


## FILE: results/launch-20261021/C_C081_ACTUAL_OUTWARD_RETURN/ERROR_AND_TAIL.md

# Actual correction, discretization and complete tail obligations

AUTHOR / UNVERIFIED. This file fixes the error model before the run.
Computed values will be summarized separately. No value of the actual
inverse constant is assumed.

1. Exact physical correction. Let e_N=E_G[-r_N]. The actual trace on
the whole closed band, every radial derivative, both phase components,
wall conormal and whole FF4 are respectively V_N+e_N,
partial_r V_N+partial_r e_N, q_N+Lambda_G[-r_N] and F_N+F_eN.
There are no other scattered waves or adjusted loads. In physical
coordinates x=Qy/k, U_phys(x)=U(y), q_phys=k q(y), and
F_phys(omega)=F(Q^T omega)/k. Norms scale with their actual area or
volume measures; scalar field amplitudes do not receive an arbitrary
renormalization.

2. Full inverse required for transfer. Take a fixed sphere S_8 enclosing
A and K. On Omega_8=B_8 minus closure(A), use the full outgoing sphere
DtN operator T_8, retaining all spherical harmonic degrees. Let V be
the H1 space with zero inner trace, and let

 A_8(u,v)=integral_Omega8(grad u.grad conjugate(v)-u conjugate(v))
         -<T_8 u,v>_S8.

An exact bounded inner-wall lift L, supported away from S_8, gives
e_N=L(-r_N)+w, A_8 w=-A_8 L(-r_N) on V. Write M=||A_8^{-1}||
on the full V-to-V* space, not on a collocation section. Exterior
uniqueness gives existence/finite M at this fixed geometry, but no
small numerical M is known here. With the actual lift and interior
regularity constants,

 ||e_N||_H1(Omega8) <= (1+M||A_8||)||L|| ||r_N||_H1/2(Gamma),
 delta_j <= C_j,K (1+M||A_8||)||L|| ||r_N||_H1/2(Gamma), j<=2.

K has positive Euclidean separation from Gamma (PROOF.md). Local
elliptic regularity hence supplies the displayed C_j,K, but this run
does not certify them or M or the whole residual norm. A boundary
C0/C1 estimate for q needs additional residual regularity and full
boundary estimates; it does not follow from a sampled wall residual.
The same exact response gives ||F_eN||_L2(S2)<=C_F||r_N||_H1/2(Gamma),
with a full, presently unbounded-for-certification constant C_F.

3. Source discretization and numerical evaluation are distinct.
The stored source formula has all its nodes inside A, including all
nonaxisymmetric shape terms. A finite coefficient list does not exhaust
the boundary density. The missing physical part is e_N, not a discarded
small high Fourier mode. Complete r_N and angular derivatives are
smooth functions; samples of their magnitudes are only lower bounds
on suprema. Source nodes, normals, matrix assembly, solve and field
evaluation use binary floating arithmetic. LU reciprocal conditioning,
coefficient magnitudes, collocation residual, independent shifted wall
residual and two-solve differences are recorded as diagnostics.
They do not certify forward error or exact source positions. A rigorous
finite-source certificate would bind coefficients to exact decimals
and enclose all trig/exponential evaluations and coordinate errors.
Source placement has a large strict interior margin; it is not inferred
from solving the system. Rounding-aware containment is still owed if
the stored coordinates rather than the exact placement formula define
the finite-source field.

4. Band coverage. The grids cover both periodic angles and the entire
specified radial interval, with no deleted q zeros or shadow patches.
They are NOT continuum estimates. To certify a sampled positive fiber
with radial spacing h, one could prove a bound L_r for |partial_r W_N|
on every interval and subtract L_r h/2 (plus roundoff) from the smallest
sample. To extend to an angular patch one must also pay both angular
derivative bounds in physical coordinates. Second derivative bounds
and interval Newton may give sharper enclosures. No spacing argument
uses derivatives of the actual field without adding the matching
derivatives of e_N. A derivative positive at the scalar root alone
does not give the full-strip condition (5).

5. Second phase. For any genuine complete monotone scalar strip with
source derivative >=c_1>0 and correction derivative small enough,
the actual scalar root displacement is bounded by delta_0/c_1 when
the source strip and endpoints have the required margins. The entire
imaginary trace changes by at most
delta_0+sup_band|partial_r Im(conj(zeta)V_N)| delta_0/c_1.
This must be combined with angle coverage and root-bracketing error.
Smallness of one meridian or one moment cannot replace that norm.
No complete scalar graph is asserted merely because some sampled
radial lines have roots.

6. Full angular far-field tail. F_N=sum c_j exp(-i omega.y_j) is
retained as a complete analytic function. Its sphere quadrature is a
diagnostic, not truncation of the physical far field. If |y_j|<=7/2
and C=sum|c_j|, the degree-L Taylor polynomial in omega of each
exponential has uniform total remainder at most

 epsilon_L = C exp(7/2) (7/2)^(L+1)/(L+1)!.

All spherical harmonics above L are included in this error. For L=48,
the exact64-latitude Gauss/128-longitude rule integrates the squared
modulus of that polynomial exactly: after longitude integration the
remaining polynomial in the latitude variable has degree<=96.
Consequently the discrepancy between the exact finite-source L2 norm
and the square-root quadrature norm is at most2 sqrt(4 pi) epsilon_48.
This statement is about exact nodes, weights, coefficients and fields;
their floating roundoff errors must be added. The program prints a
floating estimate of this analytic upper-bound expression, not a
certified interval. The missing ACTUAL far-field component F_eN is
separate and bounded only by the as-yet unpaid full-response estimate
in item2. The high spherical-mode tail of T_8 is never replaced with
a finite matrix inverse.

7. Decision boundary. A negative numerical diagnostic is a scoped
failure of this construction entrance, not a rigorous exclusion of the
actual C081 field, all analytic phase references, all bands or all CB
pairs. A promising positive diagnostic would require a new validated
whole inverse/tail/residual argument before any physical conclusion.
The assignment permits no automatic numerical scan or shape tuning.


## FILE: results/launch-20261021/C_C081_ACTUAL_OUTWARD_RETURN/SOURCE_SCOPE.md

# Sources, personal reading and execution boundary

Worker stage11n, round26. Execution backend PHAROS. AUTHOR / UNVERIFIED.
No native fact submission or verification was attempted. This packet is
a bounded physical diagnostic, not a historical acceptance or a proof
of the main problem.

Steering and own continuity, personally read this round:

* TASK.md in full, SHA256 c444a7dd73f60a1e8af1c6e96ad6b65b34da2ff19f2cb6ad92f50237ecc7969d.
  It authorizes one fresh default-tier outward-return computation,
  prohibits fact_submit and stops naturally after its scoped outcome.
* The complete sub57 card at project
  control/launch-20261021/C_ORIGINAL_SEED_PORTFOLIO_SYNTHESIS.md,
  SHA25691d4c06bde15ff05ca285e9fce98d1dc93f7de9a0cc9125577b6426493b6c308.
  An initially truncated combined output was replaced with a separate
  full read. Its C050 NONAFFINE, C081 source-role screen, complete
  equations(3)-(7), and final original-scope/source ledger were read.
  This is advice, not a fact. The NONAFFINE original was not separately
  reread; this round does not make a new claim from it.
* Own local_memory last12 notes and8 events. The completed n24 toroidal
  small-branch source gap and n25 inversion-even pocket obstruction
  were recalled, and neither was restarted. The legal connected genus5
  C050 screen and its actual Schur/load/two-phase success remain intact.
* Own C_CONNECTED_PAIRED_DONOR_CONSTRUCTION/SOURCE_SCOPE.md, full, for
  precise R019 historical scope and prior personal-reading boundaries.
  No new claim of reading R019's entire original proof this round.
* Native query-memory and compute skills, full. The native
  pharos compute --help contract was read before the job. The
  obtain-immediate-conclusions skill was inspected for possible use;
  no separate immediate-conclusion fact or publication was made.

Exact C081 sources, all personally read in full from OWN prior copies
in results/launch-20261021/C_FINITE_CURVATURE_TOROIDAL_SEED/sources/:

| File | personal scope |
|---|---|
| C081_C4_PROOF.md | all126 original lines, geometry, correction, phase limitations, auxiliary model, failed physical arrow |
| C081_C4_RESULT.md | all68 lines, numerical lead only; no actual correction certificate |
| C081_C4_FAILED_ATTEMPTS.md | all16 original lines and all10 enumerated failures |
| C081_C4_EXACT_NEXT_TEST.md | all19 lines; original question is one wall-normal loop, not a return wall |
| C081_RESULT.md | complete root result, including accepted A-C versus later author/review scope |
| C081_ROOT_FINAL_SCOPE_REVIEW.md | complete25-line original scope review |
| C020_RESULT.md | complete; local double walls and entire-source tails are distinct obligations |
| C087_RESULT.md | complete; full physical source and resonant terms cannot be removed |

The fixed original history commit is
5afeef3da02a27edf671e3b35f90083fd504ec03. Under
research/SPRINT-10D-20260905/A01/independent_relay_001/, C4's exact
source directory is continuation_081/phase075/tasks/C4/.
Its PROOF blob is1db06035cfac73fd8d8a2c58cea8314f50eb08e7;
RESULT c46bb84a7ad8831044f5e44fd12a66c24f0ee641;
FAILED_ATTEMPTS9a3443e39cd4898d63d5172a4ea911ad5e9c1bf9;
EXACT_NEXT_TEST80cb77b6f740d0b3ec29a8c0e5dc703e790d9479.
The PROOF SHA256 is
ca3388188ae136d406a8faeadbc9803607350cfb9228efc0b10e9062014afd00.
All other exact file hashes are retained in SOURCE_SHA256SUMS.txt.
These hashes bind source bytes, not correctness.

C081 C4 remains an author numerical lead. C081 root A-C acceptance
does not extend to C4's phase winding, q zeros, error certificate or
any second wall. Its formula for the source depth2/5 and two useful
resolutions was reused with explicit credit. No historical source
coordinates, coefficients, script, arithmetic certificate or JSON
numerical result was loaded as input. The two new systems were solved
from fresh code with the exact same nonaxisymmetric geometry.

Shared retrieval and native facts:

* Targeted gm_search queries on C081/C4/outward-return and route
  failures recovered own63bd1d93f6bdf536, old shape-evolution failure
  d58e257d0d1b9116 and the reflected-pair screen7800a348dbb809dc.
  These search summaries were awareness only; no unverified statement
  was adopted as a proof premise or republished as new work.
  A later verification-only recall returned the accepted abstract
  smoothing-path counterexample31ab7480f98e7df6 and source-regularity
  trace-cost entry2d1911fb4a2483cd. Their summaries were not used as
  inputs to this probe; neither supplies its missing actual inverse.
* fact_search before proof development located the original N/X
  foundation e069ec44db95bf21. Its complete statement was read, and
  a targeted search of its known full file checked the entrance/whole
  exterior scope. Its entire proof was not reread this round.
* Native edce6d1507222d53: complete statement retrieved; its section0
  analytic foundation was read at exact raw-file lines292-402. The
  latter includes the complete exterior Dirichlet existence scope,
  local boundary regularity, continuation, whole outgoing uniqueness
  and the normal convention. Parts1 and4 alone supply the actual
  source/FF4 equations and q=partial_nu p-Lambda p. Its special
  two-wall collar theorem is not used. Full proof outside section0
  was not reread.
* No new external published theorem was imported. Accepted native
  facts retain their own external dependencies; no internet search,
  Matlas claim or ungrounded paper quotation is used as a new premise.

Exact execution and audit:

* One command only: pharos compute
  computation/stage11n_c081_outward_20261022/outward.py, from the
  project root. Default tier, no --heavy, subprocesses or bare Python.
  Exit0; internal elapsed26.096211432 seconds; stored footprint18M.
* All numerical source, arrays and outputs are under that computation/
  directory. The script uses one BLAS thread and bounded256-point
  evaluation batches. The original unit source is retained in every
  solve, boundary norm, band value and far-field norm.
* The full E[-r_N] correction, all wall patches, critical-q possibilities,
  actual full inverse and complete physical missing tail are explicit.
  Two resolutions and wall residuals are never a physical error bound.
* The intended extra shifted angular coverage FAILED by exact index
  aliasing:32x16 half-cell nodes coincide with odd64x32 main nodes.
  The raw output and code are preserved; the result explicitly gives
  this subset no independent-coverage credit. No extra run was made.
* No C158/other-project text, sibling private memory, global store
  scan, new actor/Goal/model/account, publication, gate or U-lane
  modification occurred. GM publication below is native project
  evidence sharing required by the worker contract, not public release.

New content: a fresh complete-band numerical diagnostic for the actual
original C4 direct problem; its all-angle missing-return/partial-phase
structure; an explicit complete-graph conditional side-fiber certificate
with positive Euclidean gap and numerical transfer budget; and the
complete error/tail ledger. The scalar-strip machinery and correction
identity are not claimed as new discoveries. All new content remains
author-level and is not an accepted theorem about the actual field.


## FILE: results/launch-20261021/C_C081_ACTUAL_OUTWARD_RETURN/SELF_AUDIT.md

# Author audit, not a verifier verdict

The requested scope is complete: one actual normalized C4 inner body,
all three nonaxisymmetric terms and the fixed oblique unit plane, one
preselected nonvanishing analytic phase reference, a complete toroidal
band with a proved Euclidean gap, and no thin outer-wall promotion.
Both source systems were solved afresh in one authorized default-tier
job. Their full complex band values, radial derivatives, complete
shifted-wall samples, q samples, all partial upward crossings and full
far-field sample arrays are saved. No actual or sampled q zeros were
divided out. No incoming amplitude or source density became a control.

The honest outcome is a numerical failure to find the first complete
scalar entrance, with a concrete conditional all-graph obstruction on
one whole fiber. It is not actual non-return, an all-reference scalar
exclusion, a whole-torus complex near-root or a general CB theorem.
The conditional obstruction would exclude complex graphs independently
of reference only after its exact finite-sum and full-response premises
are paid. Those premises remain open.

The full correction U=V_N+E[-r_N] and its derivatives and far field
remain in every interpretation. The full inverse, residual continuum
norm, floating error, angular/radial coverage and physical tail are
unpaid. The finite-source Taylor tail was separately proved; it cannot
replace the missing actual response. The partial-root RMS is clearly
labeled a sample statistic, not a norm on a nonexistent full graph.

One failed auxiliary design is preserved: the nominal half-cell32x16
angular grid aliases an odd-index subset of the64x32 grid. RESULT and
the appended FORMULATION amendment give it no independent coverage
credit. No extra computation was run. The independent dense-wall grid
and the two source solves also do not constitute an error certificate.

The conditional side-ray constants were checked directly: exact tube
distance >=452/625>18/25; sum|c|<=400 gives the derivative bound<111;
nearest-sample distance <=21/25600;149/1000-2331/25600>57/1000;
then the actual correction <=1/20 would leave >7/1000. These are
internal author deductions, not externally accepted facts. The sampled
threshold and coefficient bound were not interval-certified.

All exact claims have their written derivation in PROOF.md. Accepted
native facts are cited only at their full original scope. C081 C4's
author status, root A-C acceptance boundary, R019's historical positive
construction, C020/C087 source limitations and C050's connected-screen
success remain unchanged. Zero fact_submit, no new actor/Goal/account,
no U gate work and no automatic follow-on scan.

Recommendation: do not continue small inner-wall tuning from this
diagnostic. Certification of the specified fixed side fiber is a
possible bounded future task if the main wants an exact-band exclusion;
it is not automatically launched. General physical returns remain open.


## FILE: results/launch-20261021/C_C081_ACTUAL_OUTWARD_RETURN/SOURCE_SHA256SUMS.txt

c444a7dd73f60a1e8af1c6e96ad6b65b34da2ff19f2cb6ad92f50237ecc7969d  TASK.md
91d4c06bde15ff05ca285e9fce98d1dc93f7de9a0cc9125577b6426493b6c308  ../../control/launch-20261021/C_ORIGINAL_SEED_PORTFOLIO_SYNTHESIS.md
ca3388188ae136d406a8faeadbc9803607350cfb9228efc0b10e9062014afd00  results/launch-20261021/C_FINITE_CURVATURE_TOROIDAL_SEED/sources/C081_C4_PROOF.md
712c54f4a39b0e5de91314a303099e58d31bb5e5338f6ec907f7d8ba8003bebf  results/launch-20261021/C_FINITE_CURVATURE_TOROIDAL_SEED/sources/C081_C4_RESULT.md
420d9ac04bccc8bdc0d12d4e0c27725578cc6b1faa7f744b1235f57aafe02e06  results/launch-20261021/C_FINITE_CURVATURE_TOROIDAL_SEED/sources/C081_C4_FAILED_ATTEMPTS.md
6bf8782a9210f2136e600c0a1d17bebe91e41e92eb5fe59e220ca7e60e6be8d1  results/launch-20261021/C_FINITE_CURVATURE_TOROIDAL_SEED/sources/C081_C4_EXACT_NEXT_TEST.md
44b08135d067ec90275ee1a03866d0409f786c1b302917b7fd97ead344d4f0c3  results/launch-20261021/C_FINITE_CURVATURE_TOROIDAL_SEED/sources/C081_RESULT.md
cf73935ffbe98a4c1267d68c76b5539d6e804cb48a62c16d4d2c00788bb90c4e  results/launch-20261021/C_FINITE_CURVATURE_TOROIDAL_SEED/sources/C081_ROOT_FINAL_SCOPE_REVIEW.md
0d5e0a0e44803767442be8b019ec2ad01bcec08064c3968485a96d8593b3b211  results/launch-20261021/C_FINITE_CURVATURE_TOROIDAL_SEED/sources/C020_RESULT.md
7d6a0b0935f1de9b23fdf90c561f2e2e82d5b431e227a91ee631bf2a78f7be58  results/launch-20261021/C_FINITE_CURVATURE_TOROIDAL_SEED/sources/C087_RESULT.md
ecdabac80353ce2c1c3637b8604db63843e36fdb1ffc2788ed48864885becb4c  ../../fact_graph/facts/edce6d1507222d53.md
7a287d3a02963d32993ba16eed4e0c19559ed5d7e58596dd3b15ea7f085a118d  ../../fact_graph/facts/e069ec44db95bf21.md


## FILE: ../../computation/stage11n_c081_outward_20261022/outward.py

"""One fresh bounded C081 C4 field diagnostic; no numerical certificate.
Run ONLY with pharos compute, default tier. No subprocesses or downloads.
See stage11n/results/launch-20261021/C_C081_ACTUAL_OUTWARD_RETURN/FORMULATION.md.
"""
import os
os.environ['OPENBLAS_NUM_THREADS'] = '1'
os.environ['OMP_NUM_THREADS'] = '1'
os.environ['MKL_NUM_THREADS'] = '1'
import json
import math
import time
from pathlib import Path
import numpy as np
import scipy.linalg as la
from scipy.linalg.lapack import zgecon

OUT = Path(__file__).resolve().parent
START = time.monotonic()
D = np.array([math.sin(.7), 0., math.cos(.7)])
PI = np.pi
BATCH = 256
GAP = .2
TOP = 2.8
LOG = open(OUT/'progress.log', 'w', buffering=1)

def log(message):
    s = f'{time.monotonic()-START:.3f}s {message}'
    print(s, flush=True)
    LOG.write(s+'\n')

def checktime():
    if time.monotonic()-START > 510:
        raise RuntimeError('Precommitted internal 510-second work limit reached')

def grid(nphi, ntheta, offphi=0., offtheta=0.):
    return np.meshgrid(2*PI*(np.arange(nphi)+offphi)/nphi,
                       2*PI*(np.arange(ntheta)+offtheta)/ntheta, indexing='ij')

def shape(phi, theta):
    a = .8*(1+.15*(np.sin(phi)+.37*np.sin(2*phi+theta)+.23*np.cos(3*phi-2*theta)))
    ap = .12*(np.cos(phi)+.74*np.cos(2*phi+theta)-.69*np.sin(3*phi-2*theta))
    at = .12*(.37*np.cos(2*phi+theta)+.46*np.sin(3*phi-2*theta))
    return a, ap, at

def coords(phi, theta, r):
    erho = np.stack((np.cos(phi), np.sin(phi), np.zeros_like(phi)), axis=-1)
    ephi = np.stack((-np.sin(phi), np.cos(phi), np.zeros_like(phi)), axis=-1)
    er = np.cos(theta)[...,None]*erho
    er[...,2] = np.sin(theta)
    et = -np.sin(theta)[...,None]*erho
    et[...,2] = np.cos(theta)
    x = 3*erho+r[...,None]*er
    return x, er, et, ephi

def wall(phi, theta):
    a, ap, at = shape(phi,theta)
    x, er, et, ep = coords(phi,theta,a)
    xp=(3+a*np.cos(theta))[...,None]*ep+ap[...,None]*er
    xt=a[...,None]*et+at[...,None]*er
    normal=np.cross(xp,xt)
    jac=np.linalg.norm(normal,axis=-1)
    normal/=jac[...,None]
    assert np.min(np.sum(normal*er,axis=-1))>0
    return x,xp,xt,normal,jac

def kernel_matrix(x, y):
    a=np.empty((len(x),len(y)),dtype=complex)
    for j in range(0,len(x),BATCH):
        r=np.linalg.norm(x[j:j+BATCH,None,:]-y[None,:,:],axis=2)
        a[j:j+BATCH]=np.exp(1j*r)/(4*PI*r)
    return a

class Field:
    def __init__(self,nphi,ntheta):
        self.name=f'{nphi}x{ntheta}'
        pp,tt=grid(nphi,ntheta)
        a,_,_=shape(pp,tt)
        self.y=coords(pp,tt,.4*a)[0].reshape(-1,3)
        x=wall(pp,tt)[0].reshape(-1,3)
        mat=kernel_matrix(x,self.y)
        anorm=la.norm(mat,1)
        rhs=-np.exp(1j*(x@D))
        lu,piv=la.lu_factor(mat,overwrite_a=False,check_finite=False)
        self.c=la.lu_solve((lu,piv),rhs,check_finite=False)
        rcond,info=zgecon(lu,anorm,norm='1')
        coll=mat@self.c-rhs
        self.solve={'nphi':nphi,'ntheta':ntheta,'n_sources':len(self.c),
                    'sigma':.4,'rcond_estimate':float(rcond),'gecon_info':int(info),
                    'collocation_max':float(np.max(np.abs(coll))),
                    'coefficient_l1':float(np.sum(np.abs(self.c))),
                    'coefficient_linf':float(np.max(np.abs(self.c))),
                    'max_source_radius':float(np.max(np.linalg.norm(self.y,axis=1)))}
        np.savez_compressed(OUT/f'sources_{self.name}.npz',phi=pp,theta=tt,
                            y=self.y,c=self.c,d=D,a=a)
        log(self.name+' solve '+json.dumps(self.solve))
        del mat,lu

    def values(self,x,dirs=()):
        x=np.asarray(x).reshape(-1,3)
        dirs=[np.asarray(z).reshape(-1,3) for z in dirs]
        val=np.empty(len(x),complex)
        der=[np.empty(len(x),complex) for z in dirs]
        for j in range(0,len(x),BATCH):
            xx=x[j:j+BATCH]
            diff=xx[:,None,:]-self.y[None,:,:]
            rr=np.linalg.norm(diff,axis=2)
            ker=np.exp(1j*rr)/(4*PI*rr)
            p=np.exp(1j*(xx@D))
            val[j:j+BATCH]=p+ker@self.c
            if dirs:
                gradker=ker*(1j-1/rr)/rr
                for k,vec in enumerate(dirs):
                    vec=vec[j:j+BATCH]
                    dot=np.einsum('bji,bi->bj',diff,vec,optimize=False)
                    der[k][j:j+BATCH]=1j*(vec@D)*p+(gradker*dot)@self.c
        return val,der

    def farfield(self,omega):
        ans=np.empty(len(omega),complex)
        for j in range(0,len(omega),BATCH):
            ans[j:j+BATCH]=np.exp(-1j*(omega[j:j+BATCH]@self.y.T))@self.c
        return ans

def wall_diagnostic(f):
    pp,tt=grid(160,64,1/3,1/5)
    x,xp,xt,nn,jac=wall(pp,tt)
    v,der=f.values(x,(xp,xt,nn))
    reshape=lambda t:t.reshape(pp.shape)
    v=reshape(v);rp,rt,qn=map(reshape,der)
    weight=jac*(2*PI/160)*(2*PI/64)
    ans={'sample_count':int(v.size),'residual_max_sample':float(np.max(abs(v))),
         'residual_l2_quadrature':float(np.sqrt(np.sum(abs(v)**2*weight))),
         'residual_phi_max_sample':float(np.max(abs(rp))),
         'residual_theta_max_sample':float(np.max(abs(rt))),
         'q_min_modulus_sample':float(np.min(abs(qn))),
         'q_max_modulus_sample':float(np.max(abs(qn))),
         'q_l2_quadrature':float(np.sqrt(np.sum(abs(qn)**2*weight))),
         'surface_area_quadrature':float(np.sum(weight))}
    np.savez_compressed(OUT/f'wall_{f.name}.npz',phi=pp,theta=tt,residual=v,
                        residual_phi=rp,residual_theta=rt,q=qn,jacobian=jac)
    return ans

def band(f,nphi=64,ntheta=32,shift=0.,label='main'):
    pp,tt=grid(nphi,ntheta,shift,shift)
    a,_,_=shape(pp,tt)
    xwall=coords(pp,tt,a)[0]
    zeta=np.exp(1j*(xwall@D))
    ss=np.linspace(0,1,65)
    rr=(a[...,None]+GAP)+(TOP-a[...,None]-GAP)*ss
    pb=np.broadcast_to(pp[...,None],rr.shape)
    tb=np.broadcast_to(tt[...,None],rr.shape)
    x,er,_,_=coords(pb,tb,rr)
    v,der=f.values(x,(er,))
    v=v.reshape(rr.shape);vr=der[0].reshape(rr.shape)
    w=np.real(np.conj(zeta[...,None])*v)
    wr=np.real(np.conj(zeta[...,None])*vr)
    up=(w[...,:-1]<0)&(w[...,1:]>=0)
    down=(w[...,:-1]>0)&(w[...,1:]<=0)
    counts=np.sum(up|down,axis=-1)
    raymin=np.min(w,axis=-1);raymax=np.max(w,axis=-1)
    idx=np.unravel_index(np.argmax(raymin),raymin.shape)
    ans={'grid':[nphi,ntheta,65],'offset_cells':shift,
         'value_real_range':[float(np.min(w)),float(np.max(w))],
         'radial_real_derivative_range':[float(np.min(wr)),float(np.max(wr))],
         'positive_sampled_fibers':int(np.sum(raymin>0)),
         'negative_sampled_fibers':int(np.sum(raymax<0)),
         'fibers_without_sampled_sign_change':int(np.sum(counts==0)),
         'fibers_with_upcrossing':int(np.sum(np.any(up,axis=-1))),
         'fibers_with_downcrossing':int(np.sum(np.any(down,axis=-1))),
         'upcrossing_brackets':int(np.sum(up)),'downcrossing_brackets':int(np.sum(down)),
         'max_crossings_per_fiber':int(np.max(counts)),
         'max_positive_fiber_min':float(raymin[idx]),
         'max_positive_fiber_angles':[float(pp[idx]),float(tt[idx])],
         'lower_wall_real_range':[float(np.min(w[...,0])),float(np.max(w[...,0]))],
         'outer_wall_real_range':[float(np.min(w[...,-1])),float(np.max(w[...,-1]))]}
    np.savez_compressed(OUT/f'band_{label}_{f.name}.npz',phi=pp,theta=tt,r=rr,
                        zeta=zeta,U=v,Ur=vr,W=w,Wr=wr,counts=counts)
    if label=='main':
        ii,jj,kk=np.where(up)
        if len(ii):
            proot=pp[ii,jj];troot=tt[ii,jj]
            left=rr[ii,jj,kk].copy();right=rr[ii,jj,kk+1].copy()
            zz=zeta[ii,jj]
            for step in range(16):
                mid=(left+right)/2
                vx,_=f.values(coords(proot,troot,mid)[0])
                pos=np.real(np.conj(zz)*vx)>0
                right=np.where(pos,mid,right);left=np.where(pos,left,mid)
            mid=(left+right)/2
            xx,er,_,_=coords(proot,troot,mid)
            vx,dx=f.values(xx,(er,))
            phase=np.conj(zz)*vx;dphase=np.conj(zz)*dx[0]
            ans['partial_upcrossing_roots']={
                'count':int(len(ii)),
                'radius_range':[float(np.min(mid)),float(np.max(mid))],
                'scalar_residual_max_sample':float(np.max(abs(phase.real))),
                'remaining_imag_range':[float(np.min(phase.imag)),float(np.max(phase.imag))],
                'remaining_imag_abs_min_sample':float(np.min(abs(phase.imag))),
                'remaining_imag_abs_max_sample':float(np.max(abs(phase.imag))),
                'remaining_imag_sample_rms':float(np.sqrt(np.mean(phase.imag**2))),
                'radial_real_derivative_range':[float(np.min(dphase.real)),float(np.max(dphase.real))],
                'root_bracket_max_width':float(np.max(right-left))}
            np.savez_compressed(OUT/f'partial_roots_{f.name}.npz',iphi=ii,itheta=jj,
                                phi=proot,theta=troot,r=mid,left=left,right=right,
                                phase=phase,radial_phase_derivative=dphase)
        else:
            ans['partial_upcrossing_roots']={'count':0}
    log(f.name+' '+label+' band '+json.dumps(ans))
    return ans,v,vr

def witness(f):
    pp=np.array([PI/2,PI/2,3*PI/2,3*PI/2])
    tt=np.array([0.,PI,0.,PI])
    a,_,_=shape(pp,tt)
    rr=a[:,None]+GAP+(TOP-a[:,None]-GAP)*np.linspace(0,1,1025)
    pb=np.broadcast_to(pp[:,None],rr.shape);tb=np.broadcast_to(tt[:,None],rr.shape)
    xx,er,_,_=coords(pb,tb,rr)
    vx,dx=f.values(xx,(er,))
    vx=vx.reshape(rr.shape);dx=dx[0].reshape(rr.shape)
    zz=np.exp(1j*(coords(pp,tt,a)[0]@D))
    ww=np.conj(zz[:,None])*vx;dw=np.conj(zz[:,None])*dx
    ans=[]
    for i in range(4):
        ans.append({'phi':float(pp[i]),'theta':float(tt[i]),'r_start':float(rr[i,0]),
                    'min_W_sample':float(np.min(ww[i].real)),
                    'max_W_sample':float(np.max(ww[i].real)),
                    'min_abs_U_sample':float(np.min(abs(vx[i]))),
                    'radial_real_derivative_range':[float(np.min(dw[i].real)),float(np.max(dw[i].real))],
                    'imaginary_range':[float(np.min(ww[i].imag)),float(np.max(ww[i].imag))]})
    np.savez_compressed(OUT/f'witness_{f.name}.npz',phi=pp,theta=tt,r=rr,zeta=zz,U=vx,Ur=dx,W=ww.real)
    return ans,vx,dx

def far(f):
    mu,wt=np.polynomial.legendre.leggauss(64)
    ph=2*PI*np.arange(128)/128
    mm,pp=np.meshgrid(mu,ph,indexing='ij')
    omega=np.stack((np.sqrt(1-mm*mm)*np.cos(pp),np.sqrt(1-mm*mm)*np.sin(pp),mm),axis=-1)
    ff=f.farfield(omega.reshape(-1,3)).reshape(mm.shape)
    norm=float(np.sqrt(np.sum(abs(ff)**2*wt[:,None])*(2*PI/128)))
    eps=float(np.sum(abs(f.c))*math.exp(3.5)*3.5**49/math.factorial(49))
    fw=f.farfield(D[None,:])[0]
    ans={'FF4_l2_quadrature':norm,'FF4_max_sample':float(np.max(abs(ff))),
         'finite_source_Taylor48_uniform_tail_expression':eps,
         'finite_source_L2_quadrature_tail_expression':2*math.sqrt(4*PI)*eps,
         'forward_complex':[float(fw.real),float(fw.imag)],
         'optical_identity_defect_diagnostic':float(fw.imag-norm**2/(16*PI*PI))}
    np.savez_compressed(OUT/f'far_{f.name}.npz',omega=omega,F=ff,mu=mu,weights=wt)
    return ans,ff

def main():
    summary={'status':'NUMERICAL_DIAGNOSTIC_NOT_CERTIFICATE','k':1.,'d':D.tolist(),
             'phase_reference':'exp(i d0 dot X_a(phi,theta))','g':GAP,'b_max':TOP,
             'source_placement_fraction':.4,'models':{},
             'actual_inverse_bound_available':False,'actual_error_certified':False}
    previous=None
    for nphi,ntheta in [(64,20),(80,24)]:
        checktime();f=Field(nphi,ntheta)
        wd=wall_diagnostic(f);log(f.name+' wall '+json.dumps(wd))
        bd,v,vr=band(f)
        wi,wv,wr=witness(f);log(f.name+' witnesses '+json.dumps(wi))
        fd,ff=far(f);log(f.name+' far '+json.dumps(fd))
        model={'solve':f.solve,'wall':wd,'band':bd,'witnesses':wi,'farfield':fd}
        summary['models'][f.name]=model
        if previous is not None:
            pv,pvr,pwv,pwr,pff=previous
            summary['two_resolution_differences']={
                'band_U_sup_sample':float(np.max(abs(v-pv))),
                'band_Ur_sup_sample':float(np.max(abs(vr-pvr))),
                'witness_U_sup_sample':float(np.max(abs(wv-pwv))),
                'witness_Ur_sup_sample':float(np.max(abs(wr-pwr))),
                'farfield_sup_sample':float(np.max(abs(ff-pff)))}
            shifted,_,_=band(f,32,16,.5,'shifted')
            model['shifted_band']=shifted
        previous=(v,vr,wv,wr,ff)
        summary['elapsed_seconds']=time.monotonic()-START
        (OUT/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
        checktime()
    summary['complete']=True
    summary['elapsed_seconds']=time.monotonic()-START
    (OUT/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    log('COMPLETE '+json.dumps(summary['two_resolution_differences']))

if __name__=='__main__':
    main()


## FILE: ../../computation/stage11n_c081_outward_20261022/summary.json

{
  "status": "NUMERICAL_DIAGNOSTIC_NOT_CERTIFICATE",
  "k": 1.0,
  "d": [
    0.644217687237691,
    0.0,
    0.7648421872844885
  ],
  "phase_reference": "exp(i d0 dot X_a(phi,theta))",
  "g": 0.2,
  "b_max": 2.8,
  "source_placement_fraction": 0.4,
  "models": {
    "64x20": {
      "solve": {
        "nphi": 64,
        "ntheta": 20,
        "n_sources": 1280,
        "sigma": 0.4,
        "rcond_estimate": 4.330134253880693e-07,
        "gecon_info": 0,
        "collocation_max": 2.548832455930955e-15,
        "coefficient_l1": 389.33459892875703,
        "coefficient_linf": 1.2845589528606087,
        "max_source_radius": 3.3680289281623828
      },
      "wall": {
        "sample_count": 10240,
        "residual_max_sample": 0.0003148198213984909,
        "residual_l2_quadrature": 0.0005880750470436133,
        "residual_phi_max_sample": 0.009948238975507399,
        "residual_theta_max_sample": 0.0007716758679985854,
        "q_min_modulus_sample": 0.015162984303494213,
        "q_max_modulus_sample": 2.6227837368007028,
        "q_l2_quadrature": 14.225939647670556,
        "surface_area_quadrature": 95.01548539146918
      },
      "band": {
        "grid": [
          64,
          32,
          65
        ],
        "offset_cells": 0.0,
        "value_real_range": [
          -1.7664395960326247,
          1.8536437176629377
        ],
        "radial_real_derivative_range": [
          -1.15583167593303,
          1.0304372215867437
        ],
        "positive_sampled_fibers": 1455,
        "negative_sampled_fibers": 327,
        "fibers_without_sampled_sign_change": 1782,
        "fibers_with_upcrossing": 33,
        "fibers_with_downcrossing": 233,
        "upcrossing_brackets": 33,
        "downcrossing_brackets": 233,
        "max_crossings_per_fiber": 1,
        "max_positive_fiber_min": 0.21519935937038617,
        "max_positive_fiber_angles": [
          2.2580197197676637,
          3.5342917352885173
        ],
        "lower_wall_real_range": [
          -0.24749718587495978,
          0.21519935937038617
        ],
        "outer_wall_real_range": [
          -1.7664395960326247,
          1.8536437176629377
        ],
        "partial_upcrossing_roots": {
          "count": 33,
          "radius_range": [
            1.3191721297201162,
            2.7938535460865896
          ],
          "scalar_residual_max_sample": 4.2628625354160344e-08,
          "remaining_imag_range": [
            -1.1126760362288828,
            -0.04548377879942961
          ],
          "remaining_imag_abs_min_sample": 0.04548377879942961,
          "remaining_imag_abs_max_sample": 1.1126760362288828,
          "remaining_imag_sample_rms": 0.4743174358785222,
          "radial_real_derivative_range": [
            0.020990917042812328,
            0.22681374216007044
          ],
          "root_bracket_max_width": 4.610152073425411e-07
        }
      },
      "witnesses": [
        {
          "phi": 1.5707963267948966,
          "theta": 0.0,
          "r_start": 1.1199999999999999,
          "min_W_sample": 0.14959064176761291,
          "max_W_sample": 1.0163054417170725,
          "min_abs_U_sample": 0.19485038163150822,
          "radial_real_derivative_range": [
            0.3817570569411671,
            0.679854513031123
          ],
          "imaginary_range": [
            -0.45028545072771725,
            -0.12485716286019835
          ]
        },
        {
          "phi": 1.5707963267948966,
          "theta": 3.141592653589793,
          "r_start": 1.1199999999999999,
          "min_W_sample": 0.08184578905871538,
          "max_W_sample": 0.535115005490963,
          "min_abs_U_sample": 0.23763014884669878,
          "radial_real_derivative_range": [
            0.09932217499612644,
            0.39086165067921846
          ],
          "imaginary_range": [
            -1.3336713405519294,
            -0.22309046249057907
          ]
        },
        {
          "phi": 4.71238898038469,
          "theta": 0.0,
          "r_start": 0.8800000000000001,
          "min_W_sample": 0.16518718876387678,
          "max_W_sample": 1.0817096762576648,
          "min_abs_U_sample": 0.2099859557313862,
          "radial_real_derivative_range": [
            0.29775672122975555,
            0.7300485767206968
          ],
          "imaginary_range": [
            -0.4205021688134314,
            -0.1296429491824026
          ]
        },
        {
          "phi": 4.71238898038469,
          "theta": 3.141592653589793,
          "r_start": 0.8800000000000001,
          "min_W_sample": 0.0931488233426257,
          "max_W_sample": 0.5530009198265685,
          "min_abs_U_sample": 0.2498782593496274,
          "radial_real_derivative_range": [
            0.010780810591915777,
            0.43114772968431536
          ],
          "imaginary_range": [
            -1.3680323105452512,
            -0.2318672922287315
          ]
        }
      ],
      "farfield": {
        "FF4_l2_quadrature": 116.68223103276415,
        "FF4_max_sample": 102.74481722100083,
        "finite_source_Taylor48_uniform_tail_expression": 9.673485644374186e-33,
        "finite_source_L2_quadrature_tail_expression": 6.858322752820101e-32,
        "forward_complex": [
          -52.56885224075306,
          86.21690024806469
        ],
        "optical_identity_defect_diagnostic": 0.0005327683267069006
      }
    },
    "80x24": {
      "solve": {
        "nphi": 80,
        "ntheta": 24,
        "n_sources": 1920,
        "sigma": 0.4,
        "rcond_estimate": 2.751678695125256e-08,
        "gecon_info": 0,
        "collocation_max": 2.1812421540521875e-15,
        "coefficient_l1": 389.3006009084452,
        "coefficient_linf": 0.8923541897195775,
        "max_source_radius": 3.3680530713013352
      },
      "wall": {
        "sample_count": 10240,
        "residual_max_sample": 3.354664362329805e-05,
        "residual_l2_quadrature": 6.050474910009352e-05,
        "residual_phi_max_sample": 0.0015928069709919323,
        "residual_theta_max_sample": 8.542378666874973e-05,
        "q_min_modulus_sample": 0.01521462655338871,
        "q_max_modulus_sample": 2.6233288670741675,
        "q_l2_quadrature": 14.2262975959029,
        "surface_area_quadrature": 95.01548539146918
      },
      "band": {
        "grid": [
          64,
          32,
          65
        ],
        "offset_cells": 0.0,
        "value_real_range": [
          -1.7664429089009404,
          1.8536397738657757
        ],
        "radial_real_derivative_range": [
          -1.1558343993173286,
          1.0304381322135479
        ],
        "positive_sampled_fibers": 1455,
        "negative_sampled_fibers": 327,
        "fibers_without_sampled_sign_change": 1782,
        "fibers_with_upcrossing": 33,
        "fibers_with_downcrossing": 233,
        "upcrossing_brackets": 33,
        "downcrossing_brackets": 233,
        "max_crossings_per_fiber": 1,
        "max_positive_fiber_min": 0.21519841848305946,
        "max_positive_fiber_angles": [
          2.2580197197676637,
          3.5342917352885173
        ],
        "lower_wall_real_range": [
          -0.24749689262742863,
          0.21519841848305946
        ],
        "outer_wall_real_range": [
          -1.7664429089009404,
          1.8536397738657757
        ],
        "partial_upcrossing_roots": {
          "count": 33,
          "radius_range": [
            1.319185648004265,
            2.7938382362700604
          ],
          "scalar_residual_max_sample": 4.0959433654186434e-08,
          "remaining_imag_range": [
            -1.1126823592104798,
            -0.04551610348690911
          ],
          "remaining_imag_abs_min_sample": 0.04551610348690911,
          "remaining_imag_abs_max_sample": 1.1126823592104798,
          "remaining_imag_sample_rms": 0.4743225742698248,
          "radial_real_derivative_range": [
            0.021020726005121924,
            0.22681472499577435
          ],
          "root_bracket_max_width": 4.610152073425411e-07
        }
      },
      "witnesses": [
        {
          "phi": 1.5707963267948966,
          "theta": 0.0,
          "r_start": 1.1199999999999999,
          "min_W_sample": 0.14957757324002904,
          "max_W_sample": 1.0163030154250763,
          "min_abs_U_sample": 0.1948431618976953,
          "radial_real_derivative_range": [
            0.38176037383302946,
            0.6798623372192654
          ],
          "imaginary_range": [
            -0.4502889099221299,
            -0.1248615526169495
          ]
        },
        {
          "phi": 1.5707963267948966,
          "theta": 3.141592653589793,
          "r_start": 1.1199999999999999,
          "min_W_sample": 0.08184541901782912,
          "max_W_sample": 0.5351130741981266,
          "min_abs_U_sample": 0.23762999989193698,
          "radial_real_derivative_range": [
            0.09932210491877198,
            0.39085980640240964
          ],
          "imaginary_range": [
            -1.3336710008861845,
            -0.22309043958546934
          ]
        },
        {
          "phi": 4.71238898038469,
          "theta": 0.0,
          "r_start": 0.8800000000000001,
          "min_W_sample": 0.16511862725162968,
          "max_W_sample": 1.0817032834131657,
          "min_abs_U_sample": 0.20992340129638698,
          "radial_real_derivative_range": [
            0.2977694645346314,
            0.7301157431707078
          ],
          "imaginary_range": [
            -0.4205134525593033,
            -0.12962898343496063
          ]
        },
        {
          "phi": 4.71238898038469,
          "theta": 3.141592653589793,
          "r_start": 0.8800000000000001,
          "min_W_sample": 0.09314725792272377,
          "max_W_sample": 0.5529990261882664,
          "min_abs_U_sample": 0.24987840850232973,
          "radial_real_derivative_range": [
            0.010780569681331573,
            0.43114870723506915
          ],
          "imaginary_range": [
            -1.3680320368523327,
            -0.2318680818420999
          ]
        }
      ],
      "farfield": {
        "FF4_l2_quadrature": 116.68367132870797,
        "FF4_max_sample": 102.74719364254777,
        "finite_source_Taylor48_uniform_tail_expression": 9.672640922732882e-33,
        "finite_source_L2_quadrature_tail_expression": 6.857723860769671e-32,
        "forward_complex": [
          -52.57083953891278,
          86.21856305103498
        ],
        "optical_identity_defect_diagnostic": 6.709209878863476e-05
      },
      "shifted_band": {
        "grid": [
          32,
          16,
          65
        ],
        "offset_cells": 0.5,
        "value_real_range": [
          -1.7664429089009404,
          1.7497374907894938
        ],
        "radial_real_derivative_range": [
          -1.1558343993173286,
          0.9950633157607267
        ],
        "positive_sampled_fibers": 356,
        "negative_sampled_fibers": 81,
        "fibers_without_sampled_sign_change": 437,
        "fibers_with_upcrossing": 11,
        "fibers_with_downcrossing": 64,
        "upcrossing_brackets": 11,
        "downcrossing_brackets": 64,
        "max_crossings_per_fiber": 1,
        "max_positive_fiber_min": 0.20766411138510607,
        "max_positive_fiber_angles": [
          4.221515128261284,
          3.730641276137879
        ],
        "lower_wall_real_range": [
          -0.24749689262742863,
          0.20766411138510607
        ],
        "outer_wall_real_range": [
          -1.7664429089009404,
          1.7497374907894938
        ]
      }
    }
  },
  "actual_inverse_bound_available": false,
  "actual_error_certified": false,
  "elapsed_seconds": 26.09621143199911,
  "two_resolution_differences": {
    "band_U_sup_sample": 9.223121593800014e-05,
    "band_Ur_sup_sample": 0.00011488209196412601,
    "witness_U_sup_sample": 6.996944378242787e-05,
    "witness_Ur_sup_sample": 9.877317037112405e-05,
    "farfield_sup_sample": 0.0026446997011624123
  },
  "complete": true
}


## FILE: ../../computation/stage11n_c081_outward_20261022/OUTPUT_SHA256SUMS.txt

69237c5301f6c05f6f57b3c0a84ce42038784455743cb28d41a78f9d77050726  computation/stage11n_c081_outward_20261022/outward.py
e00a1271a80e73d1fe06912703caff89d48ea73689cde577637dbe1d0e373052  computation/stage11n_c081_outward_20261022/summary.json
462ce49020e6f1c89cb772f285d63ca0705e18c26f58ef1740e39f881f972889  computation/stage11n_c081_outward_20261022/progress.log
1ffe1e91de0136cc26fc5f2d34791e887e76379d658fb495868d396b71585d2e  computation/stage11n_c081_outward_20261022/band_main_64x20.npz
a5a6b47fedde3254555ffff8a881dcc6aaa65768835f4e77f3ff6e99b82eeeff  computation/stage11n_c081_outward_20261022/band_main_80x24.npz
0e8e947683160912f63d3df0a7d7bfba58f4f53a3704c529e0d8c2063933e20e  computation/stage11n_c081_outward_20261022/band_shifted_80x24.npz
e5d04532526da7071736bf64b23313ba2afb0f877d1e6d7cc178ad06b2356a6e  computation/stage11n_c081_outward_20261022/far_64x20.npz
6bf0be05de17d991e6a929781b33b61d0903386ca78fc9fc7d938a0f3be67b90  computation/stage11n_c081_outward_20261022/far_80x24.npz
91fe534744c6bb5381414b6533f02f3b4a9360415937137d405b0cd128cdd10b  computation/stage11n_c081_outward_20261022/partial_roots_64x20.npz
ac17fc7956f8f1e18be80ae55a5695fa7a2bf0cc948c17def9d95be0e45fd793  computation/stage11n_c081_outward_20261022/partial_roots_80x24.npz
a9a4749e20ff1abc5aff7ba8780198e7a4b84ec9f2a7ace13345e0383e8a5437  computation/stage11n_c081_outward_20261022/sources_64x20.npz
c947ff7912ca0423a8c7f758ceabd7997e982c23bc9f7126d292a199e9a75ded  computation/stage11n_c081_outward_20261022/sources_80x24.npz
27f39146007942411d28c89b256c14f23eaa81c6cc0c181484ba785e0cd89853  computation/stage11n_c081_outward_20261022/wall_64x20.npz
945e92abd5d8368f43861aa2d4ff6b5d8cb14f351e6755630d72b9aa66c136b3  computation/stage11n_c081_outward_20261022/wall_80x24.npz
053ec95bc8bc7a9b4c0102a58fc1690e7030699c3189d2324a62034a0e8ed07a  computation/stage11n_c081_outward_20261022/witness_64x20.npz
cb25ecfb0fed10753ae74c9eaa699774bbf66acd4658bee1369df151a8f4b959  computation/stage11n_c081_outward_20261022/witness_80x24.npz

