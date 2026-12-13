---
fact_id: 2c98210dc59fde04
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: [edce6d1507222d53, e134fee5ad2d6fa8]
glossary_introduces: {}
external_refs: []
---

## statement
# Complete actual-wall source rank and phase current

Fix k>0 and d in the unit sphere S^2, and retain the coefficient-one
incident plane p(x)=exp(ik d·x). Let D be a nonempty bounded open subset
of R^3 with complete compact embedded one-sided C-infinity boundary
Gamma and connected own exterior G=R^3\closure(D). Let U=p+s be its
actual sound-soft field: (Delta+k^2)U=0 in G, U=0 on all of Gamma,
and s is outgoing. Use the full complex far-field convention
s(R omega)=exp(ikR)F(omega)/(4 pi R)+O(R^-2), uniformly in omega in S^2.
The solution is locally H^1 up to the wall and therefore smooth there,
as supplied in fact edce6d1507222d53. Put q=partial_nu U, where nu points
from D into G. Every wall derivative below is its actual fluid-side
limit. The material and boundary need not be connected.

Let g be the induced metric on Gamma, nabla_Gamma its Levi-Civita
covariant derivative, and d_Gamma its exterior derivative. Tensor norms
and inner products use g. Define the real one-form and its dual vector
field
    kappa=Im(conjugate(q)d_Gamma q),       K=kappa^sharp.
Area means induced two-dimensional surface measure.

1. At every y in Gamma and for every real theta, the real field
w_theta=Im(exp(-i theta)U) has a nonzero finite full boundary Taylor
derivative. At every y the complex tangential derivatives of q span
C over R. Equivalently, in every smooth wall chart centered at y there
are finite multiindices alpha,beta with
    Im(conjugate(partial^alpha q(y))partial^beta q(y)) != 0.
There are integers N,M>=0 and constants c,c_K>0, depending on this
fixed field and its complete wall, such that
    sum_(j=0)^N |nabla_Gamma^j Im(exp(-i theta)q)(y)|^2 >= c
        for every y in Gamma and theta in R,
    sum_(j=0)^M |nabla_Gamma^j kappa(y)|^2 >= c_K
        for every y in Gamma.
In particular the complete current jet is nonflat at every wall point,
including every critical zero of q.

Here is the first nonzero current term in smooth coordinates z=(z1,z2)
centered at y. Let P_m be the first nonzero homogeneous Taylor term of q,
of degree m>=0. If Omega=Im(conjugate(P_m)dP_m) is nonzero, it is the
first homogeneous term of kappa, of coefficient degree 2m-1. If Omega=0,
one constant phase rotation makes P_m=A_m real and nonzero. The first
nonzero imaginary homogeneous term then has some degree n>m; call it
B_n. The first term of kappa is
    A_m dB_n-B_n dA_m,
of coefficient degree m+n-1, and its contraction with
E_z=z1 partial_z1+z2 partial_z2 is (n-m)A_m B_n != 0.
These are finite Taylor assertions; convergence of wall jets is not
asserted.

2. Put S=d nu on the tangent bundle, H=tr S, and |S|^2=tr(S^2).
For the actual fluid collar x=y+t nu(y), t>=0, let
J=Im(conjugate(U)grad U). Its divergence in G is zero, and
    U(y+t nu)=tq-(H/2)t^2 q
       +(t^3/6)[(H^2+|S|^2-k^2)q-Delta_Gamma q]+O(t^4),
    Im(conjugate(U)d_y U)=t^2 kappa+O(t^3),
    J(y+t nu)·nu(y)=-(t^3/3)div_Gamma K+O(t^4).
The second formula is the tangential covector pulled back to Gamma;
its vector version has first term t^2 K. The remainders are uniform
on compact wall charts with any fixed number of tangential derivatives.
Only t>=0 in actual fluid is involved.

3. There are C,epsilon_0>0 and integers N_0,M_0>=1, depending on U and
the entire Gamma, such that for every real theta and
0<epsilon<=epsilon_0,
    area{y: |Im(exp(-i theta)q(y))|<=epsilon}
        <= C epsilon^(1/N_0),
    area{y: |kappa(y)|<=epsilon}
        <= C epsilon^(1/M_0).
Thus q cannot lie in any fixed real complex line exp(i theta)R on a
positive-area subset of Gamma, and kappa is nonzero almost everywhere.
No constants uniform over a class of geometries or fields are asserted.

4. For the following curve assertions, let D_1,D_2 and U_1,U_2 each
satisfy the one-obstacle hypotheses for this same p. Assume their
complete complex far fields agree. Let E be the unbounded connected
component of G_1 intersect G_2, and let C_curve be a smooth embedded
closed curve contained in Gamma_1 intersect Gamma_2 intersect boundary E
where the two normals are not parallel. Only on E are the fields
identified. Their complete one-sided Cartesian jets agree on C_curve;
there grad U_j=0 and q_j=partial_nu_j U_j=0.

For either original wall choose smooth periodic coordinates (s,r)
near C_curve, with s arclength of period L>0 and r=0 the curve. Define
a_l(s)=partial_r^l q_j(s,0)/l! for integers l>=1. With a prime meaning
d/ds, put
    D_ij=Im(conjugate(a_i)a_j),
    E_ij=Im(conjugate(a_i)a_j').
The exact finite-jet identities, written as formal Taylor series only,
are
    kappa_r ~ sum_(1<=i<j) (j-i)D_ij r^(i+j-1),
    kappa_s ~ sum_(i,j>=1) E_ij r^(i+j),
    D_ij'=E_ij-E_ji,
    d kappa=2 d(Re q_j) wedge d(Im q_j).
Here kappa=kappa_r dr+kappa_s ds on the selected wall.
At every point of C_curve at least one finite mixed s,r derivative
of these current components is nonzero, although kappa itself is zero
on the curve.

If on a connected arc a single constant phase rotation gives
    Re q_j=A(s)r^a+O(r^(a+1)),
    Im q_j=B(s)r^b+O(r^(b+1)),
where 1<=a<b are integers and A,B are smooth real functions with AB
nowhere zero, then
    kappa_r=(b-a)AB r^(a+b-1)+O(r^(a+b)),
    kappa_s=(AB'-BA')r^(a+b)+O(r^(a+b+1)).
All curve remainder assertions hold with fixed tangential derivatives
on compact subarcs.

The exact transport that can be applied to a rigorously derived
amplitude equation is as follows. On a connected interval let
sum_(l=0)^r c_l(s)A^(l)(s)=F(s), with r>=1, smooth real c_l,
c_r nowhere zero, and smooth complex A,F. Set
Y=(A,A',...,A^(r-1))^T, f=e_r F/c_r, and let B be the real companion
matrix whose superdiagonal entries are one and last row is
(-c_0/c_r,...,-c_(r-1)/c_r). The vector e_r is the last coordinate
vector. For W=Im(conjugate(Y)Y^T),
    W'=BW+WB^T+Im(conjugate(f)Y^T+conjugate(Y)f^T).
For two systems Y_i'=B_iY_i+f_i, Y_j'=B_jY_j+f_j with real matrices
and possibly different sizes, M_ij=Im(conjugate(Y_i)Y_j^T) satisfies
    M_ij'=B_iM_ij+M_ijB_j^T
             +Im(conjugate(f_i)Y_j^T+conjugate(Y_i)f_j^T).
If f=0 and Phi(s,s0) is the real fundamental matrix, then
W(s)=Phi(s,s0)W(s0)Phi(s,s0)^T. If f=0 and B is L-periodic, then W(L)=M W(0)M^T,
where M=Phi(L,0). If this solution Y is also L-periodic, then
W(0)=M W(0)M^T. The latter additional hypothesis holds for the
actual smooth periodic amplitudes when this identity is applied
on the closed curve.
For r=2, w=Im(conjugate(A)A') obeys
    w'=-(c_1/c_2)w+Im(conjugate(A)F)/c_2.
These statements do not remove forcing or allow division at a zero
of the top coefficient.

Here is a precise conditional periodic-kernel consumer. On wall 1
let V=span_R{Re U_1,Im U_1}, a two-dimensional real space of actual
fields. For w in V put
a_l[w](s)=partial_r^l(partial_nu_1 w)(s,0)/l!.
Define V_n={w in V: a_l[w] identically zero for 0<=l<n}, n>=1.
Then V_1=V, V_n eventually equals {0}, and
    sum_(n>=1)dim_R(V_n/V_(n+1))=2.
For any index set A of positive integers and any real linear
differential operators L_n with smooth periodic coefficients, suppose
V_n=V_(n+1) for n outside A and
    L_n a_n[w]=0 for every w in V_n, n in A.
With ker_per L_n={a in C-infinity(R/(LZ);R):L_n a=0}, one has
    2 <= sum_(n in A)dim_R ker_per L_n.
Thus a proved upper bound of one would exclude such a pair.
Existence of a family with that upper bound is not asserted; a
leading recurrence by itself supplies no such bound. In particular
a later forced amplitude is not replaced by a homogeneous one.

5. There is the following explicit consequence in the exact additional
scope of fact e134fee5ad2d6fa8(B). Suppose the loop of part 4 is
orthogonal, nu_1·nu_2=0. Orient its parametrization gamma by
gamma'=nu_1 cross nu_2, put tau=nu_1'·nu_2, and assume tau is nowhere
zero on the whole loop. In the exact tube
X(s,x,y)=gamma(s)+x nu_1(s)+y nu_2(s), write the walls as
Gamma_1: x=f(s,y), Gamma_2: y=g(s,x), with
f(s,0)=f_y(s,0)=g(s,0)=g_x(s,0)=0. Define
beta_1=f_yyy(s,0), beta_2=g_xxx(s,0), delta=beta_1-beta_2.

After a single constant phase rotation of both physical fields, their
real and imaginary parts have distinct even transverse orders m<n
and nowhere-zero real leading amplitudes a_m,a_n:
their leading homogeneous normal polynomials are respectively
a_m(s)Im(x+iy)^m and a_n(s)Im(x+iy)^n. The predecessor supplies these
orders and amplitudes, including
    a_l'/a_l=-tau'/(2tau)+(l+1)delta/(6tau), l=m,n.
For wall 2 use r=x and set A=m a_m, B=n a_n. For wall 1 use r=y and set
A=-m(-1)^(m/2)a_m, B=-n(-1)^(n/2)a_n.
On each wall put D_mix=AB. It is nowhere zero on the entire loop and
    D_mix'=[-tau'/tau+(m+n+2)delta/(6tau)]D_mix,
    D_mix(s)=D_mix(0)|tau(0)|/|tau(s)|
       exp((m+n+2)/6 integral_0^s delta/tau),
    kappa_r=(n-m)D_mix r^(m+n-3)+O(r^(m+n-2)),
    kappa_s=(n-m)delta D_mix/(6tau) r^(m+n-2)
                +O(r^(m+n-1)),
    Im(conjugate(partial_r^(m-1)q_j)
                     partial_r^(n-1)q_j)|_(r=0)
        =(m-1)!(n-1)! D_mix != 0.
The current and determinant are unchanged by the constant phase
rotation. Periodicity recovers only the already accepted condition
integral_0^L delta/tau=0. It supplies no further exclusion after that
condition holds, and explicitly retains the later physical phase.

6. The local limitation is real: for every k>0 there are two smooth
transverse local zero walls with accessible straight intersection,
smooth nonanalytic wall germs, and a common actual local-fluid
Helmholtz field U=exp(iks)v(x,y), with v=xy+h and h flat at (0,0),
whose first-wall source in coordinate r=x is
    q(s,r)=exp(iks)Q(r), Q(r)=r+flat(r), Q real smooth.
They satisfy
    Im(conjugate(q_r(s,0))q_sr(s,0))=k,
    kappa_s=k Q(r)^2, kappa_r=0.
The proof supplies the complete functions, the actual local fluid
domains, and both normal source distributions. Each local field has
no analytic full-neighborhood continuation across its edge.
This is a local diagnostic, not a bounded physical scattering pair,
a closed-loop example, or an outgoing source for p.

The theorem concerns the complete original physical source. It proves
neither a source-budget upper inequality nor phase locking of an
actual boundary-control kernel. It does not exclude a general matching
pair or establish general N/X/CB/SC uniqueness. All constants in parts
1 and 3 concern a fixed actual field, and every equality and continuation
is confined to the specified actual fluid domains.

## proof
# Proof

## 1. Dependencies, actual domains, and interior continuation

The predecessors are edce6d1507222d53 and e134fee5ad2d6fa8.
The first supplies smoothness up to the complete original smooth wall
and the actual outgoing/source convention under precisely the
one-obstacle hypotheses here; its proof Section 0 was read.
The second is used only for the orthogonal, nowhere-zero-twist
consequence in Section 9 of this proof, with all its hypotheses retained.
Its full statement and carrying physical-phase consequence were read.

The finite-boundary-order argument below is reproduced and checked
in full. It is not imported by enlarging the planar-third-angle
statement of f240adcc527d81d1. Its proof Section 1 and the historical
C044 proof contain this argument, but here the argument itself is part
of the submission. The open-patch constant-phase obstruction already
appears in ccec61f8b1a236b2; the present conclusion concerns finite jets
at every point and the resulting complete current and area estimates.
No unverified general-curve recurrence is a premise.

For completeness, the interior continuation and common-exterior
identification used here have direct constant-coefficient proofs.
For a smooth Helmholtz solution u in a ball, Green's formula with
Phi_k(z)=exp(ik|z|)/(4pi|z|), satisfying
(Delta+k^2)Phi_k=-delta_0, gives its values on a smaller ball as
integrals over the larger sphere of u and its normal derivative
against Phi_k and its normal derivative. The kernels are separated
from their singularities. At an interior point their square-root,
reciprocal and exponential power series converge in a complex
neighborhood uniformly in the sphere variable. Termwise integration
therefore yields a convergent power series for u. This proves interior
real analyticity. The set of points where the entire jet of an
analytic solution is zero is relatively closed by continuity of
each derivative and relatively open by Taylor convergence. In a
connected domain an open zero set consequently propagates throughout.

For the common-exterior identification, the complete original-source
formula in edce6d1507222d53(1) gives
 s_j(x)=-integral_(Gamma_j)Phi_k(x-y)q_j(y)dS_y.
It applies separately in each actual G_j, and in particular outside
one ball containing both original walls. Thus v=s_1-s_2 is a signed
sum of two fixed compact-source integrals there. The smooth densities
and compact surfaces justify all derivatives of these separated kernels.

In this compact-source representation put x=R omega and t=1/R.
Since
 |R omega-y|=R sqrt(1-2t omega·y+t^2|y|^2),
the kernels, after factoring exp(ikR)/R, have genuinely convergent
power series in t near zero, uniformly in omega and y and with all
fixed angular derivatives. The apparent quotient
[sqrt(1-2t omega·y+t^2|y|^2)-1]/t has a removable singularity.
Thus
 v(R omega)=exp(ikR)sum_(h>=0)R^(-h-1)b_h(omega),
where b_0=F_v/(4pi). Substitution in the polar Helmholtz equation gives
 2ik(h+1)b_(h+1)=[Delta_(S^2)+h(h+1)]b_h.
Here Delta_(S^2) is the unit-sphere Laplace-Beltrami operator. If F_v=0, induction makes every b_h zero.
Convergence gives v=0 outside a sphere, and interior continuation
propagates this only through its connected domain. Applied to s_1-s_2,
this proves U_1=U_2 in the unbounded common component E. No regularity
or connectedness of the entire boundary of E is needed.

For every real theta the field
 w_theta=Im(exp(-i theta)U)
is a smooth real solution with zero Dirichlet wall trace. It is not
zero in G: along x=R d it equals
 sin(kR-theta)+O(R^-1),
which tends to one along R=(theta+pi/2+2pi h)/k as integers h tend to
infinity. If it vanished on an interior open set, the preceding
continuation argument would make it zero in connected G, a contradiction.
The same reasoning applies to every nontrivial real linear combination
of Re U and Im U, since it is a nonzero constant multiple of some w_theta.
It also proves their real linear independence. These components of the
one fixed physical field do not introduce a second incident measurement.

## 2. Complete finite-boundary-order proof

We first prove the following local harmonic assertion in dimension b.
Let Omega be the side x_b>f(x') near zero, where f is real smooth,
f(0)=Df(0)=0 and the operator norm of D^2 f is at most M_f.
Let v be real harmonic in Omega, smooth to and zero on its graph,
and nonzero on every interior open subset. Then its full jet at zero
is nonzero. All radii below are chosen so that the balls remain in
this graph chart; no artificial chart boundary enters an integral.

For an interior center y and radius t put X=x-y, w=t^2-|X|^2, and
integrate over Omega intersect B_t(y):
 H_y(t)=integral v^2 w,
 I_y(t)=integral |grad v|^2 w^2,
 J_y(t)=integral (X·grad v)^2 w.
The quantities are nonnegative and H_y(t)>0. The graph trace of v
and the vanishing spherical weight eliminate the corresponding
boundary terms. Integrating div(v grad v w^2) gives
 I_y=4 integral v(X·grad v)w.                            (2.1)
Integrating div(X v^2 w) and differentiating H_y gives
 t H_y'=(b+2)H_y+I_y/2.                                (2.2)
Indeed div(X v^2 w) integrates to zero and its integral is
 (b+2)H_y+2 integral v(X·grad v)w
                 -2t^2 integral v^2,
while H_y'=2t integral v^2.

Let nu_Omega be the outward normal of the graph side. The product
rule and Delta v=0 give
 div(|grad v|^2 X-2(X·grad v)grad v)=(b-2)|grad v|^2.
On the graph grad v=(partial_nuOmega v)nu_Omega, so this vector's
outward flux is -(X·nu_Omega)|grad v|^2. Integrating against w^2,
using grad(w^2)=-4wX, yields
 t I_y'=(b+2)I_y+8J_y+B_y,
 B_y=integral_(graph intersect B_t(y))
             (X·nu_Omega)|grad v|^2 w^2.                (2.3)
In detail the integrated identity is
 -B_y=(b-2)I_y-4 integral |grad v|^2 |X|^2 w+8J_y.
Replace |X|^2 by t^2-w and use
I_y'=4t integral |grad v|^2 w to obtain (2.3).
Thus the boundary term has the displayed plus sign.

Cauchy-Schwarz in (2.1) gives I_y^2<=16H_yJ_y. On a radius range
where X·nu_Omega>=0 on the graph, the quotient N_y=I_y/H_y obeys
 N_y'=B_y/(tH_y)+8J_y/(tH_y)-N_y^2/(2t)>=0.            (2.4)
By (2.2), d(log H_y)/d(log t)=b+2+N_y/2, so log H_y is convex
as a function of log t. All these identities hold at regular radii
and then in integrated form: the weighted integrals are absolutely
continuous, and the zero weights remove the spherical edge terms.
For 0<t_1<t_2<t_3 in this range,
 log[H_y(t_2)/H_y(t_1)] <=
 [log(t_2/t_1)/log(t_3/t_2)]log[H_y(t_3)/H_y(t_2)].       (2.5)

It remains to arrange the sign without any convexity of the wall.
Fix A_f>M_f+1. For each sufficiently small r>0 put a=A_f r^2 and
y=a e_b, which is interior. At a graph point with |x|<=r,
 (x-y)·nu_Omega=
 [x'·Df(x')-f(x')+a]/sqrt(1+|Df(x')|^2)>=0.
To check the estimate, write
 x'·Df(x')-f(x')=
 integral_0^1 t x'^T D^2f(tx')x' dt;
its absolute value is at most M_f|x'|^2/2.
Every point of B_(r-a)(y) lies in B_r(0), so (2.4)-(2.5) apply
for all t<=r-a with this fixed center y.

Define the positive nondecreasing function
 G_0(r)=integral_(Omega intersect B_r(0))v^2(r^2-|x|^2).
Centers separated by a obey the pointwise comparison
 (t^2-|x-y|^2)_+ <= ((t+a)^2-|x|^2)_+.
When the left side is positive,
 |x|^2-|x-y|^2<=2a|x-y|+a^2<=2at+a^2,
which proves the comparison, including its support. Interchanging
the centers proves the reverse-center version. Hence for
 t_1=r/4-a, t_2=r/2+a, t_3=r-a,
which are positive and ordered for sufficiently small r,
 H_y(t_1)<=G_0(r/4), H_y(t_2)>=G_0(r/2),
 H_y(t_3)<=G_0(r).
Substitution in (2.5) is legitimate in both ratios and gives
 log[G_0(r/2)/G_0(r/4)] <= L(A_f r)log[G_0(r)/G_0(r/2)],
 L(e)=log[(1/2+e)/(1/4-e)]/
                         log[(1-e)/(1/2+e)].            (2.6)
The function L is positive and smooth near e=0, with L(0)=1,
so L(e)<=1+C_f e on a fixed small nonnegative interval.

Choose r_0 in that interval and put r_h=2^(-h)r_0 and
F_h=log[G_0(r_h)/G_0(r_(h+1))]>=0. Formula (2.6) gives
 F_(h+1)<=L(A_f r_h)F_h,
 F_h<=F_0 exp(C_f A_f sum_(j>=0)r_j)=:C_*<infinity.
Consequently
 G_0(r_h)>=G_0(r_0)exp(-h C_*).
For r_(h+1)<=r<=r_h use G_0(r)>=G_0(r_(h+1)).
Since r_h=2^(-h)r_0, this gives G_0(r)>=c_* r^B for some
finite positive B and c_*>0, after increasing B if needed.
If every Taylor derivative of v at zero vanished, smooth Taylor
estimates in a flattened boundary chart would give
|v(x)|<=C_q|x|^q on the one-sided chart for each positive integer q.
The chart distance and |x| are locally comparable. Integration would
give G_0(r)<=C'_q r^(2q+b+2), contradicting the fixed power lower bound
when 2q+b+2>B. This proves the harmonic assertion.

For a real Helmholtz field w in three dimensions, the function
v(x,z)=exp(kz)w(x) is harmonic in the four-dimensional product of its
one-sided chart with a z interval. The product boundary is a smooth
graph independent of z, and v has zero graph trace. Nontriviality on
each interior open subset is inherited from w. If the entire jet of w
at a wall point were zero, so would be the jet of v at that point
with z=0. The harmonic assertion excludes this. Applied to the
w_theta of Section 1, this proves the finite boundary order for
every constant real phase at every original wall point. This proof
never constructs a Helmholtz field inside material and never assumes
convergence of a smooth boundary Taylor series.

## 3. The complete original source jet and compactness

In a smooth fluid normal collar the Euclidean metric is
dt^2+g_t, with
 g_t(v,w)=g((Id+tS)v,(Id+tS)w).
Writing H_t=partial_t log(sqrt(det g_t)), the real collar equation is
 U_tt+H_t U_t+Delta_(g_t)U+k^2 U=0.                      (3.1)
At t=0 its value is zero and U_t=q.

Fix y and theta and suppose every tangential derivative at y of
Im(exp(-i theta)q) is zero. Every tangential derivative of w_theta
itself at t=0 is already zero, from the entire Dirichlet trace.
We prove by induction on normal order that
partial_y^alpha partial_t^j w_theta(y,0)=0 for every multiindex alpha.
Orders j=0,1 are the two data just stated. For j>=2, differentiate
(3.1) j-2 times in t and arbitrarily in y. The coefficient of
partial_t^j is one. Every other term is a smooth real coefficient
times a derivative with normal order at most j-1, possibly with
more tangential derivatives. The induction hypothesis makes all
such terms zero. Thus the full one-sided jet is zero. This contradicts
Section 2. Smooth coordinate changes preserve flatness.

If all complex tangential q derivatives at y spanned a real space
of dimension at most one, there would be a real theta annihilating
their imaginary parts after multiplication by exp(-i theta).
This is precisely the excluded case. The span is therefore C,
and two finite derivatives have a nonzero real two-by-two determinant,
equivalently the imaginary determinant in part 1 of the statement.

For the uniform order, write q_R=Re q, q_I=Im q, and define the
symmetric real two-by-two matrix
 G_N(y)_(ab)=sum_(j=0)^N
       <nabla_Gamma^j q_a,nabla_Gamma^j q_b>,
       a,b in {R,I}.
Covariant and coordinate derivatives up through a finite order are
related by triangular real transformations with the identity at the
top order. Thus they generate the same span. At every y some finite
N makes G_N(y) positive definite by the just proved rank result.
This remains true on a neighborhood by continuity. A finite cover
of compact Gamma and monotonicity G_(N+1)>=G_N as quadratic forms
give a single N for which G_N is positive definite everywhere.
Its least eigenvalue has a positive minimum c.
The unit coefficient vector (-sin theta,cos theta) has quadratic
form exactly
sum_(j=0)^N|nabla_Gamma^j Im(exp(-i theta)q)|^2.
This proves the claimed phase-uniform bound on the complete wall.

## 4. First nonzero source current, including critical zeros

Take smooth coordinates z on the wall at a point. Section 3 ensures
that q has a first nonzero finite homogeneous Taylor polynomial P_m.
Multiplying finite Taylor expansions shows that the first possible
current coefficient is Im(conjugate(P_m)dP_m), of degree 2m-1.
If it is nonzero, no higher q term can contribute at that degree.

If it is zero, write P_m=A+iB with real homogeneous polynomials.
If A is identically zero, rotate by a constant phase first. On a
connected ball where A!=0, A dB-B dA=0 says d(B/A)=0.
The ratio is a real constant c there; the polynomial B-cA vanishes
on an open set and hence is the zero polynomial (successive
one-variable polynomial identities prove this). Therefore P_m has
one constant complex phase globally. Rotate to make it real A_m.
Section 3 still excludes vanishing of all imaginary derivatives,
so the rotated imaginary part has a first nonzero homogeneous
polynomial B_n at a finite n>m.

Write the rotated q=a+ib. Its current is a db-b da. The first
homogeneous coefficient is
 A_m dB_n-B_n dA_m,
because a starts at m and b at n; every unused term has strictly
higher coefficient degree. Euler's identities for homogeneous
polynomials give its contraction with E_z as (n-m)A_m B_n.
Both factors are nonzero polynomials and n-m>0, so this product
is nonzero. Thus the current has a nonzero finite jet at this point.
This covers m=0, for which the first possible expression
Im(conjugate(P_0)dP_0) is zero, and all critical zeros m>=1.
All order comparisons are finite smooth Taylor comparisons.

At each point some finite tensor derivative of kappa is nonzero.
For a sufficiently large finite M its squared derivative sum is
positive on a neighborhood. The finite-cover argument on compact
Gamma, followed by a positive minimum, gives c_K and one M for the
whole wall. No convergence or geometry-uniform order has entered.

## 5. The actual one-sided fluid current

The metric formula in Section 3 gives
 H_t=tr[S(Id+tS)^(-1)], H_0=H,
 partial_t H_t|_0=-tr(S^2).
At t=0 all tangential derivatives of U vanish. Evaluate (3.1) and
its first t derivative there:
 U_t=q, U_tt=-Hq,
 U_ttt=(H^2+|S|^2-k^2)q-Delta_Gamma q.                   (5.1)
In differentiating Delta_(g_t)U, the derivative of its coefficients
acts on a zero tangential jet; the remaining term is Delta_Gamma q.
Taylor's theorem gives the stated cubic field expansion with
smooth tangential remainders.

For J=Im(conjugate(U)grad U), the Helmholtz equation and real k give
 div J=Im(grad(conjugate(U))·grad U-k^2|U|^2)=0.
The pulled-back tangential one-form is
Im(conjugate(U)d_y U)=t^2 kappa+O(t^3).
Conversion to physical tangential vectors uses g_t and Id+tS,
both agreeing with their t=0 values to order t, so the leading
vector term is t^2 K.

For the normal component write U=tq+t^2 a+t^3 b+O(t^4), where
a=-Hq/2 and b is one sixth of the last expression in (5.1).
The coefficient at t^2 of Im(conjugate(U)U_t) is
Im(conjugate(q)a)=0. Its coefficient at t^3 is
2Im(conjugate(q)b)=-(1/3)Im(conjugate(q)Delta_Gamma q).
The product rule gives
div_Gamma K=Im(conjugate(q)Delta_Gamma q),
since the contraction of conjugate(grad_Gamma q) with grad_Gamma q
is real. This proves the displayed normal component and its sign.
In particular its first normal divergence cancels the first tangential
divergence, as required by div J=0.
For every mixed tangential jet of kappa, the corresponding mixed jet
of the coefficient of t^2 in the actual pulled-back current equals it.
Nonflatness therefore has a genuine fluid-side coefficient.
No sign of div_Gamma K or nonzero integrated flux is claimed.

## 6. Whole-wall sublevel estimates

We prove the elementary real one-dimensional estimate used here.
Let f be C^r on a bounded interval, r>=1, and |f^(r)|>=a>0 everywhere
on it. If the set S_e={x:|f(x)|<=e} has length ell>0, select
r+1 ordered points x_0,...,x_r in its closure with consecutive
spacings at least ell/(2r). One way is to use the distribution
function of Lebesgue measure restricted to S_e and choose successive
measure quantiles; coordinate distance is at least the intervening
measure. If an endpoint is not attained in the open interval,
approximate from within it, leaving the factor 2 in the spacing.
At each chosen point |f|<=e by continuity. The order-r divided
difference is
 sum_(j=0)^r f(x_j)/product_(l!=j)(x_j-x_l),
and its modulus is at most (r+1)e(2r/ell)^r.
Repeated Rolle's theorem applied to f minus its degree-r interpolation
polynomial identifies this divided difference with f^(r)(xi)/r!
for a point between the selected endpoints. Its modulus is at least
a/r!. It follows that
 length S_e <= C_r(e/a)^(1/r).                            (6.1)
Limit approximations handle unattained quantiles; sets of length zero
already obey the estimate.

Let f_theta(y)=Im(exp(-i theta)q(y)). At every point of the compact
product Gamma times R/(2pi Z), Section 3 gives a nonzero finite
coordinate derivative of f_theta. If its order r>=1, the symmetric
order-r derivative tensor is nonzero. Its homogeneous directional
polynomial cannot be identically zero; therefore some fixed coordinate
direction v has partial_v^r f_theta!=0 there. On a sufficiently small
rectangular coordinate patch, with one axis in direction v, and
sufficiently small phase interval, its absolute value has a positive
lower bound. If order zero suffices, |f_theta| itself has a positive
lower bound on such a product patch.

Choose finitely many smaller rectangles and phase intervals covering
the compact product, with the derivative lower bounds valid on each
whole rectangle. For fixed theta use all patches whose phase
interval contains theta. They cover Gamma at this theta. Apply (6.1)
on each line slice in the chosen direction, integrate in the other
coordinate, and use bounded smooth surface Jacobians. The largest
positive derivative order across these finitely many patches, or
one if none is positive, is an integer N_0>=1. Choose epsilon_0<=1
below every order-zero lower bound. Those patches then contain no
sublevel points. For r<=N_0 and 0<epsilon<=1,
epsilon^(1/r)<=epsilon^(1/N_0).
Summing the finite slice bounds proves the first area estimate,
uniformly in theta for this one fixed q.

For kappa, at each point Section 4 gives a nonzero finite coordinate
derivative of at least one of its real coordinate components.
Apply the same directional argument to that scalar component.
On a fixed chart |kappa|<=epsilon implies that component's absolute
value is at most C_patch epsilon by metric comparability.
A finite cover of Gamma gives an integer M_0>=1 and the second
area estimate. Enlarge C and decrease epsilon_0 to handle both.
The total wall area is finite. Letting epsilon decrease to zero
and using continuity from above of finite measure proves the
positive-area fixed-phase exclusion and area-zero current zero set.
An intersection curve has surface area zero, so the next section's
identically zero current on that curve is consistent with this result.

## 7. General exposed curves and the full coefficient tower

By Section 1 the two fields agree on E. At a transverse exposed
point choose the two smooth wall defining functions as two coordinates,
with their positive values denoting their own fluid sides; a third
coordinate runs along their intersection. A sufficiently small
coordinate box has connected common-fluid positive quadrant. Since
the point is in boundary E, the quadrant meets E and hence lies in E.
All Cartesian derivatives of the fields agree there. Smoothness to
each own wall makes their boundary derivative limits agree at the
curve. The zero wall trace implies
grad U_j=q_j nu_j on C_curve. Equality of these vectors and the
nonparallel real normals force both q_j and the common gradient to
be zero. This argument applies to every curve point and asserts
no equality on bounded common-fluid components.

The curve has a periodic unit tangent. In each oriented wall its
cross product with the wall normal is a nonvanishing conormal.
A smooth tubular wall coordinate along that vector supplies signed
r and periodic s on a sufficiently small collar of the compact curve.
Any specified smooth such coordinates may be used. Since q_j(s,0)=0,
its finite Taylor coefficients are a_l, l>=1. Multiplying finite
Taylor polynomials for conjugate(q_j)partial_r q_j gives coefficients
j Im(conjugate(a_i)a_j). The terms with i=j are zero; pairing the
(i,j) and (j,i) terms leaves (j-i)D_ij. The s component has coefficient
E_ij at degree i+j. The product rule gives
 D_ij'=Im(conjugate(a_i')a_j)+Im(conjugate(a_i)a_j')
       =-E_ji+E_ij.
Writing q_j=u+iv also gives
d kappa=d(u dv-v du)=2du wedge dv.
These statements hold to every finite order with Taylor remainders.
No convergence of the displayed infinite notation is used and no
inverse metric occurs in these covector identities.

The full current jet at every point of this curve is nonzero by
Section 4 applied to the original wall. The value itself vanishes
because q_j=0. If after one constant phase rotation the real and
imaginary sources begin at a<b with coefficients A,B, substitute
those two finite expansions into u dv-v du. The first transverse
term is (b-a)AB r^(a+b-1); the first longitudinal term is
(AB'-BA')r^(a+b). Higher real coefficients cannot change these terms
because the imaginary part has no degree below b. This proves the
two-phase coefficient formulas with their complete order conventions.

## 8. Forced transport and the conditional periodic consumer

For a regular scalar differential equation in the statement, solving
only for its highest derivative gives Y'=BY+f. Reality of B and
the product rule applied to conjugate(Y)Y^T yield
 W'=BW+WB^T+Im(conjugate(f)Y^T+conjugate(Y)f^T).
The same product rule for conjugate(Y_i)Y_j^T proves the mixed-system
identity, including both forcing terms and unequal matrix sizes.
When f=0, differentiating Phi(s,s0)^(-1)Y(s) shows it is constant.
The real fundamental matrix is invertible, because its inverse solves
the inverse linear equation with identity initial value. Therefore
W(s)=Phi W(s0)Phi^T and rank, including zero versus nonzero, propagates
on that regular connected interval. Periodic coefficients and actual
periodic Y give the stated monodromy constraint on W. This constraint
is necessary, not a converse reconstruction of Y. Directly differentiating
w=Im(conjugate(A)A') in the second-order case gives
w'=Im(conjugate(A)A''); insertion of the equation proves its forced
formula. If F=0, integration gives the loop condition
[exp(-integral_0^L c_1/c_2)-1]w(0)=0.
For an equation of order one its homogeneous complex solutions have
constant phase, but the mixed-system identity can still carry a
nonzero determinant between different onset degrees. All divisions
in this paragraph require the stipulated nonzero top coefficient.

For the physical filtration, V has dimension two by Section 1.
The source on the selected curve is zero for every element of V,
so V_1=V. The map w -> a_n[w] on V_n has kernel exactly V_(n+1).
It consequently induces an injective real map
 V_n/V_(n+1) -> C-infinity(R/(LZ);R).                     (8.1)
If w lies in every V_n, every transverse derivative of its source
vanishes as a function along the whole curve. Every further s
derivative also vanishes. Thus the complete tangential jet of
partial_nu_1 w is zero at every curve point. The collar induction
in Section 3 makes its full field jet zero there. If w were nonzero,
it would be a nonzero multiple of a w_theta and violate Section 2.
Hence the intersection of the descending V_n is {0}.

A decreasing sequence of subspaces of a two-dimensional space can
have only two strict dimension drops. After its last drop it is
constant; since its intersection is zero, it eventually is zero.
Dimension differences therefore telescope to
sum_(n>=1)dim(V_n/V_(n+1))=dim V=2.
Under the statement's additional hypothesis L_n a_n[w]=0, (8.1)
has image in ker_per L_n. Degrees outside A contribute zero by
hypothesis. Summing the dimension inequalities proves the consumer,
also if one of the kernel dimensions or their sum is infinite.
No L_n, bound on that sum, or general-geometry monodromy conclusion
has been assumed without being stated as an extra hypothesis.
In applying a derived coefficient recurrence, it must apply
homogeneously to the first nonzero coefficient of each actual
real phase in the indicated filtration. The equations of subsequent
coefficients may be forced, and the product-rule identities above
retain that forcing.

## 9. The existing orthogonal loop, with both physical phases retained

All hypotheses of e134fee5ad2d6fa8(B) now hold: the original same-plane
pair, exposed smooth closed orthogonal loop, exact stated tube and
wall graphs, and nowhere-zero real tau. That predecessor's statement
gives a constant phase rotation, distinct even field orders m<n,
and everywhere nonzero real amplitudes a_m,a_n for the physical
real and imaginary components. It gives the full logarithmic
transport
 a_l'/a_l=-tau'/(2tau)+(l+1)delta/(6tau)
for each l=m,n, with beta_1,beta_2 the third wall derivatives,
including their factorial convention. It also gives the two
complete leading normal-source signs:
wall 2 multiplies a_l by l, and wall 1 multiplies it by
-l(-1)^(l/2).

Thus on either fixed wall the real source begins at a=m-1 with
coefficient A, and the imaginary source begins at b=n-1 with
coefficient B, exactly as defined in the statement. Their real
multipliers are constants in s. Adding and subtracting the two
logarithmic equations yields
 (AB)'=[-tau'/tau+(m+n+2)delta/(6tau)]AB,
 AB'-BA'=(n-m)delta AB/(6tau).
The functions A and B are nowhere zero, hence so is D_mix=AB.
Solving this scalar real equation gives its displayed formula with
|tau(0)|/|tau(s)|; the absolute value is legitimate because continuous
tau is nowhere zero and therefore has constant sign. Inserting these
identities into Section 7 proves both current coefficients.

At r=0 the derivative of order m-1 of the rotated q_j is
(m-1)! A, a real number. The imaginary part of its derivative
of order n-1 is (n-1)! B. Any real coefficient at that latter
degree contributes only a real product. Hence their imaginary
determinant is (m-1)!(n-1)!AB, nonzero everywhere.
Both the current and this determinant are invariant under the
constant phase rotation. Since the exponential in D_mix is real
and D_mix is nonzero and periodic, periodicity says exactly
integral_0^L delta/tau=0; this condition already belongs to the
predecessor. The computation furnishes no new exclusion if that
condition holds. It demonstrates the retained later phase of the
actual original source rather than a realization of arbitrary
solutions of the scalar equations.

## 10. Complete local smooth-wall diagnostic

This section reproduces the carrying local construction rather than
invoking an unexplained historical label. It is the construction in
C055, continuation_055/phase045/native_phase_045/P.md, Sections 7-10,
read at the exact fixed source recorded in the source ledger.
It is used only for the local limitation, not as an original pair.

Let z=x+iy, eta_0=pi/48, and for j=1,2,3 let S_j be the punctured
sector with continuous argument
 -pi/2-j eta_0 < arg z < pi+j eta_0.
These intervals have width less than 2pi. Put
w=exp(-i pi/4)z. On S_3 choose the holomorphic square-root branch
for which |arg w|<13pi/16, and define
 H_flat(z)=exp(-w^(-1/2)).
Then |H_flat(z)|<=exp(-c|z|^(-1/2)) with c=cos(13pi/32)>0.
Every derivative of order l is a finite sum of H_flat times powers
of w^(-1/2) and w^(-1); for 0<|z|<1 its absolute value is at most
C_l|z|^(-3l/2)exp(-c|z|^(-1/2)).
All these derivatives decay faster than any positive power of |z|.

Choose a real smooth angular cutoff chi equal to one on the closed
angular interval of S_1 and supported within S_2. Define
h(z)=chi(arg z)Re H_flat(z) on S_3, zero outside its angular support,
and h(0)=0. Such a cutoff is smooth on the angle circle since its
support avoids the omitted negative-quadrant ray. Angular derivatives
cost only powers of |z|^(-1), so the derivative bounds just given
show that h is real C-infinity on a small disk and all its derivatives
at zero vanish. On S_1 it equals Re H_flat and is harmonic.
Let v(x,y)=xy+h(x,y). It is exactly harmonic on S_1 and its Taylor
series at zero is xy, but no harmonicity is claimed in the angular
transition region.

To construct actual zero sheets, for x!=0 and |t|<1/4 write
 v(x,xt)/x^2=t+h(x,xt)/x^2.
Every derivative of the second term is a finite sum of derivatives
of h times powers of x^(-1); flatness makes it smoothly extend to
x=0 with every x derivative zero, uniformly for these t.
The smooth implicit function theorem, whose t derivative here is
one at (0,0), gives a smooth flat T(x) solving this zero equation.
Thus f(x)=xT(x) is a smooth flat function with v(x,f(x))=0.
Interchanging x and y yields smooth flat g(y) with v(g(y),y)=0.
After shrinking the disk,
 |f(x)|<=eta|x|, |g(y)|<=eta|y|, eta<min(1,sin(eta_0)/2).
Their graphs intersect only at zero: x=g(f(x)) implies
|x|<=eta^2|x|. Their tangent lines are the coordinate axes.
Away from zero each graph lies in S_1, and
v_y(x,f(x))=x+flat(x), respectively v_x(g(y),y)=y+flat(y),
is nonzero at sufficiently small nonzero points.

The graphs are nonanalytic at zero. On the positive real axis,
 h(x,0)=exp(-x^(-1/2)cos(pi/8))
                           cos(x^(-1/2)sin(pi/8)).
At x_h=(sin(pi/8)/(2pi h))^2 for positive integers h this is
strictly positive. If the flat f were analytic, it would vanish
identically near zero, contradicting its zero equation at these
x_h. The identical computation on the positive imaginary axis
proves nonanalyticity of g.

Choose rho>0 small enough for all these assertions and let
Q_loc=B_rho^2 times (-1,1), with third coordinate s. Within this
open cylinder define the relative solids and actual fluid sides
 D_1loc={y<f(x)}, G_1loc={y>f(x)},
 D_2loc={x<g(y)}, G_2loc={x>g(y)}.
Their internal walls are Sigma_1={y=f(x)} and Sigma_2={x=g(y)}.
They are smooth one-sided sheets meeting along x=y=0 with normals
(0,1,0) and (1,0,0). Their common exterior contains the positive
diagonal (x,y)=(a,a) for sufficiently small a>0, so the edge is
accessible.

The actual-domain check is essential. A nonzero point outside S_1
has angle between pi+eta_0 and 3pi/2-eta_0 and therefore
 x<=-sin(eta_0)|z|, y<=-sin(eta_0)|z|.
But f(x)>=-eta|z| and g(y)>=-eta|z|. It follows that y<f(x) and
x<g(y); the point lies inside both local solids. Consequently the
union of the two local exteriors is contained in S_1 times (-1,1).
The cutoff transition is hidden inside both solids. On the full
union of actual local fluid domains the functions
 U_j(x,y,s)=exp(iks)v(x,y)
therefore solve (Delta+k^2)U_j=0, agree on the common fluid, and
have zero trace on their entire internal own sheet. They are smooth
up to those sheets. Their real and imaginary parts are independent:
on the positive diagonal v>0 and the functions cos(ks),sin(ks)
are real linearly independent on (-1,1) for k>0.

Their full smooth jets at the edge equal those of exp(iks)xy.
If either admitted an analytic full-neighborhood continuation at
(0,0,s_0), its Taylor series would force equality with exp(iks)xy
in a neighborhood. Along x=y=a>0, however,
h(a,a)=exp(-(sqrt(2)a)^(-1/2))>0.
Those diagonal points lie in each actual fluid domain arbitrarily
near the edge. The asserted continuation is impossible. This is
a local statement with smooth walls, independent real phases
as local functions, and the exact homogeneous equation on
both actual fluid sides.

On Sigma_1, using v_x+f'v_y=0, its outward-solid normal source is
 q(s,r)=exp(iks)Q(r), r=x,
 Q(r)=sqrt(1+f'(r)^2)v_y(r,f(r))=r+flat(r).
The real function Q has Q(0)=0 and Q'(0)=1. Therefore
 q_r(s,0)=exp(iks), q_sr(s,0)=ik exp(iks),
 Im(conjugate(q_r(s,0))q_sr(s,0))=k,
 kappa_s=kQ(r)^2, kappa_r=0,
as asserted. In particular local two-wall equations and all common
jets coexist with rank-two source jets at every edge point.

Both local normal source distributions are retained. Extend U_j
by zero into its own local solid, obtaining u_j on Q_loc.
The zero trace makes this a locally H^1 function: in a graph chart
its piecewise first derivatives are bounded on compact subsets and
there is no value jump. For any smooth compactly supported test phi
inside Q_loc, integration by parts on the fluid side, whose wall
outward normal is minus the solid normal, gives
 <(Delta+k^2)u_j,phi>=integral_(Sigma_j)phi q_j dS.
There are no lateral or end terms for this compactly supported test.
On Sigma_2 its source is
exp(iks)sqrt(1+g'(y)^2)v_x(g(y),y), also nonzero off the edge.
Both sources vanish on the edge but each distribution is nonzero;
their signed difference is nonzero since off the edge the sheets
are disjoint. No complete far field, bounded global obstacle
completion, or outgoing realization for p is supplied by this local
construction.

## 11. Scope and the remaining consumer

The proved chain starts from the original unit plane and connected
own fluid domain, obtains finite boundary order for every constant
real phase, obtains rank two of the whole tangential source jet
at every wall point, identifies its first nonzero current determinant,
and carries that coefficient into the actual fluid collar.
Compactness strengthens this to field-dependent finite orders and
area estimates on the complete original wall. The two-wall statements
retain all mixed curve coefficients and all transport forcing.
In the already accepted orthogonal subclass the explicit nonzero
later-phase determinant survives the leading constant-phase amplitude.

To turn this necessary source theorem into an exclusion one would
still have to derive, from the complete actual pair and its full
global source equations, a contradiction to this full rank/current
condition, for example flatness of the entire current at an original
wall point, or the stipulated periodic-kernel bound at most one.
Vanishing of the current on the curve is automatic and supplies no
such contradiction. The local diagnostic rules out a purely local
smooth-jet argument forcing rank one in arbitrary geometry; it does
not rule out an argument using the original complete outgoing field.
No unverified closed-restriction propagation principle or analytic
extension through material is used. No source budget, boundary-control
kernel phase locking, or general N/X/CB/SC uniqueness follows.

## intuition
Every fixed real phase of the original unit-plane field has finite boundary order. Its complete normal-source jet therefore has real rank two at every original wall point. The first mixed homogeneous determinant makes the full phase-current jet nonflat, with actual fluid coefficients and whole-wall sublevel consequences; all curve forcing and later physical phases are retained.
