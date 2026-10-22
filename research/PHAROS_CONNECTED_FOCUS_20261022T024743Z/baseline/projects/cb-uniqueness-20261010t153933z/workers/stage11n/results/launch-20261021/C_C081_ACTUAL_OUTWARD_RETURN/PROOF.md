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
