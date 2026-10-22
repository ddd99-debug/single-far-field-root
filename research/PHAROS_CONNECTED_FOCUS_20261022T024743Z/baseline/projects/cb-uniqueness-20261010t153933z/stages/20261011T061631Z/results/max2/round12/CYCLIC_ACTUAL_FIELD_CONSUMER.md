# Actual cyclic projection: a local identity and its precise exterior consumer

Status: COMPLETE AUTHOR CANDIDATE, UNVERIFIED, NOT SUBMITTED.
This is a conditional subclass exclusion, not general X/CB/SC uniqueness.
MAIN_13 and C076/C084 were read before this work; no fresh independent
reconstruction or novelty claim is made. Only native fact
9186596065d1c965 is needed by the proof below. The comparison with formal
seed support additionally cites c3b12ad171482057. The boundary argument
is proved in full here, following the carrying C033 text in C076.
Neither the unverified Goursat candidate nor Morrey boundary analyticity
is a premise.

## Statement

Fix k>0 and d in the unit sphere before choosing the obstacles, and put
p(x)=exp(ik d dot x), with coefficient one. Let D_1,D_2 be nonempty
bounded open sets in R^3 with complete smooth one-sided embedded
boundaries Gamma_i and connected exteriors G_i=R^3 minus closure(D_i).
Let U_i=p+s_i be their actual sound-soft Helmholtz fields; s_i is outgoing
and has complete complex FF4 far field F_i. The fields are smooth up to
their own local smooth walls. Let E be the unbounded component of
G_1 intersect G_2. CB may additionally be imposed, but is not used to
manufacture any hypothesis below.

Choose a point o, orthonormal vectors e_x,e_y,a, and kappa>0. Write

    Phi(theta,X,Y)=o+(kappa^(-1)-X)
                    (cos(theta)e_x+sin(theta)e_y)+Y a,
    theta in R/(2 pi Z).

The curve C={Phi(theta,0,0)} is a full circle. In a uniform sufficiently
small tube T around C, assume the two COMPLETE local boundary sheets
and their one-sided material/fluid germs are exactly

    (X,Y)=t v_i+f_i(theta,t) w_i,
    v_1=(1,0), v_2=(cos alpha,sin alpha),
    w_i=v_i rotated counterclockwise by pi/2,
    alpha in {pi/3,2pi/3},
    f_1=a_1 t^4,
    f_2=a_2 t^4+epsilon cos(r theta)t^5,

where a_1,a_2,epsilon are real and r is a positive integer. There is no
other original wall sheet in T. Write eta=cos(3 alpha), zeta=sin alpha,
D=a_2-eta a_1, and assume D<0. Define

    b=-8D/(kappa^3 zeta)>0,
    mu(q)=sqrt(1/4+b(q+1)(q+2)).

The own-fluid collars S_i=T intersect G_i are taken connected, and the
common local sector S=S_1 intersect S_2 is nonempty, connected, invariant
under theta -> theta+2 pi/r, and contained in E. Shrinking the tube gives
such collars in the usual exposed transverse configuration; these actual
side and exposure assumptions are stated, not inferred from the graph
of an unoriented sheet. The exact local geometry makes each S_i invariant
under the same finite rotation.

Fix n in {3,6,9,...} with mu(n) a positive integer. Under a hypothetical
F_1=F_2, assume the common true-side normal Taylor coefficients of

    V_i(theta,X,Y)=(1-kappa X)^(1/2) U_i(Phi(theta,X,Y))

are zero below degree n. One may take n to be their least nonzero degree;
the existence and resonance of that degree follow in the proof. Define
the FULL residue set, with no upper degree cutoff, by

    A_n={q in {3,6,9,...}: q>=n, mu(q) is a positive integer},
    C_n={mu(q) mod r, -mu(q) mod r: q in A_n}.

For h=0,...,r-1 let R_h be the Euclidean rotation about o+R a through
2 pi h/r, and let Q_h be its linear orthogonal part. For j in Z/rZ set

    W_(i,j)(x)= (1/r) sum_(h=0)^(r-1)
                      exp(-2 pi i jh/r) U_i(R_h x),
    H_i=intersection_(h=0)^(r-1) R_h^(-1)G_i,
    H_(i,infinity)=the unbounded component of H_i,
    P_j(x)= (1/r) sum_h exp(-2 pi i jh/r) p(R_h x).

There is a unique unbounded component because the rotated original
obstacles form a bounded union. Then the following conditional assertions
hold under F_1=F_2.

1. For EVERY omitted residue j not in C_n, the ACTUAL fields W_(i,j)
   vanish on the respective own-fluid collars S_i, for i=1,2. This uses
   actual smooth solutions, their zero local Dirichlet walls and finite
   boundary vanishing order. It needs neither convergence of their Taylor
   series nor analytic boundary regularity nor the strict-slope hypothesis of the
   complete formal seed theorem. The printed exact wall model supplies
   the cyclic local symmetry required by this assertion.
2. If, for one i and one omitted j, the local sector satisfies

                   S intersect H_(i,infinity) != empty,           (A)

   then W_(i,j)=0 throughout H_(i,infinity). If P_j is nonzero, this is
   impossible for the actual coefficient-one incident plane. Thus all
   the stated hypotheses, (A), j not in C_n and P_j !=0 exclude equal
   far fields. The same conclusion follows if S_i meets that component,
   since S_i is connected, contained in H_i and contains S.
3. For nonaxial incidence d not parallel to a and r>=2, P_j is nonzero
   for EVERY residue j. For axial incidence P_0=p and P_j=0 for every
   j!=0; only a missing zero residue supplies this consumer. Since n is
   an admissible resonance, C_n is nonempty, so r=1 has no omitted
   residue and yields no conclusion by this test.

This does not assert that C_n is proper or that (A) follows from CB or
exposure. All later orders and both signs occur in its definition.
No arithmetic, Pell, new-radius, new-mode or physical counterpair search
is part of this proposition. It requires no global symmetry of either
original obstacle. The finite rotated fields are evaluations of the SAME
already supplied response on its domain, not new scattering experiments.

## Proof

### 1. Actual common jets, domains and finite projections

Equality of the full complex far fields gives U_1=U_2 on E. To recall
the exact use: outside one enclosing sphere, the outgoing difference has
its complete spherical harmonic expansion with radial factors
h_l^(1)(k rho). Zero far field makes every coefficient zero. The
difference therefore vanishes there, and interior analyticity propagates
that equality in the connected E. This comparison says nothing about a
hidden component of G_1 intersect G_2.

Interior analyticity here follows from a local elementary fact: for a
real Helmholtz solution u, exp(kt)u(x) is harmonic in four variables.
The harmonic Poisson formula on any interior ball, expanded on a smaller
ball, has a convergent power series and gives real analyticity. Apply
this to real and imaginary parts. A real-analytic zero on an open set
propagates along overlapping balls in a connected domain.

All true-side derivatives of U_1 and U_2 have equal limits on C, since
the actual smooth fields agree on S subset E. Smooth extensions used to
name these derivatives are only extensions of jets, not solutions in
material. Their Taylor coefficients obey the original PDE by limits of
true-side derivatives and obey both wall identities by composition with
the two original zero traces. The gauge is independent of theta. By
fact 9186596065d1c965, it gives the exact circular operator

    Delta_(X,Y)V+k^2 V+(1-kappa X)^(-2)
                         kappa^2(partial_theta^2+1/4)V=0.         (1)

The exact local wall functions, and their specified sides, have period
2 pi/r. Thus R_h maps S_i to itself and maps each local Gamma_i to
itself. The finite sum W_(i,j) is a smooth Helmholtz field on S_i,
smooth to its own local wall, and zero on that wall. It is also an
analytic Helmholtz field on the possibly disconnected open set H_i.
No evaluation at a point of D_i occurs. On S the two projected fields
agree, because every R_h x is in S subset E.

Relabeling the finite sum gives, on S_i,

    W_(i,j)(R_1 x)=exp(2 pi i j/r) W_(i,j)(x).                    (2)

This identity uses R_r=identity and exp(2 pi i j)=1. Both the own-wall
zero condition and the character identity concern actual functions.

### 2. Finite boundary vanishing order, proved on the true side

We need the following local assertion only inside this proof: a nonzero
real smooth Helmholtz solution, zero on a smooth one-sided boundary
graph, cannot have all derivatives zero at any point of that graph.
No uniform order bound is asserted. Here is the complete argument,
retaining the boundary sign. It is the weighted frequency method carried
in C076 Appendix I/C033, rewritten for the present use.

First let v be real harmonic on the side Omega={x_m>f(x')} of a smooth
graph in R^m, smooth up to and zero on that graph. Assume v is nonzero
on every nonempty interior open subset. Translate the boundary point
to zero, rotate its tangent plane to x_m=0, and take f(0)=Df(0)=0 and
||D^2 f||<=M. All balls below lie within this local graph chart.

For y in Omega and s>0 put X=x-y, w=s^2-|X|^2 and integrate over
Omega intersect B_s(y):

    H_y(s)=integral v^2 w,
    I_y(s)=integral |grad v|^2 w^2,
    J_y(s)=integral (X dot grad v)^2 w.

H_y(s)>0. Integrating div(v grad v w^2) and div(X v^2 w), respectively,
using zero graph trace and zero spherical weights, gives

    I_y=4 integral v (X dot grad v) w,
    s H_y'=(m+2)H_y+I_y/2.                                     (3)

The product rule and Delta v=0 give

    div(X |grad v|^2-2(X dot grad v)grad v)=(m-2)|grad v|^2.

Multiply by w^2 and integrate. On the graph, grad v is normal; the
outward normal of Omega is denoted nu. The boundary flux of the vector
in this display is -(X dot nu)|grad v|^2. It follows that

    s I_y'=(m+2)I_y+8J_y+B_y,
    B_y=integral_(partial Omega intersect B_s(y))
                        (X dot nu)|grad v|^2 w^2.                (4)

These identities hold for regular radii and hence almost everywhere;
weighted integrals are absolutely continuous, so their integrated forms
hold throughout the ranges used below. There are no artificial boundary
faces in the integrals because the balls lie in the graph chart.

When X dot nu>=0 on the graph portion, N_y=I_y/H_y satisfies

    N_y'= B_y/(s H_y)+8J_y/(s H_y)-N_y^2/(2s) >=0,              (5)

by I_y^2<=16H_yJ_y. Thus log H_y is convex as a function of log s.
For 0<s_1<s_2<s_3 within that signed range this means

    log[H_y(s_2)/H_y(s_1)]
      <= log(s_2/s_1)/log(s_3/s_2) * log[H_y(s_3)/H_y(s_2)].    (6)

We obtain a signed range at every sufficiently small scale rho.
Choose A>M+1, let a_rho=A rho^2, and take y=a_rho e_m. For a graph
point x=(x',f(x')) in B_rho(0),

    (x-y) dot nu
      =[x' dot Df(x')-f(x')+a_rho]/sqrt(1+|Df|^2) >=0.         (7)

Indeed |x' dot Df-f|<=M|x'|^2/2, by integrating
t x'^T D^2 f(t x')x' on 0<=t<=1. Every graph point in
B_(rho-a_rho)(y) is in B_rho(0), so (3)-(6) apply for
s<=rho-a_rho.

Set G(rho)=integral_(Omega intersect B_rho(0))
v^2(rho^2-|x|^2). It is positive and nondecreasing. For two centers
at distance a_rho the pointwise weight comparison is

    (s^2-|x-y|^2)_+ <= ((s+a_rho)^2-|x|^2)_+.

For positive left side this follows from
|x|^2-|x-y|^2<=2a_rho |x-y|+a_rho^2; otherwise it is immediate.
Interchanging centers gives the reverse comparison. With

    s_1=rho/4-a_rho, s_2=rho/2+a_rho, s_3=rho-a_rho,

these comparisons give H_y(s_1)<=G(rho/4), H_y(s_2)>=G(rho/2),
and H_y(s_3)<=G(rho). They are ordered and positive for small rho.
Insert them in (6) to obtain

    log[G(rho/2)/G(rho/4)]
       <= L(A rho) log[G(rho)/G(rho/2)],
    L(epsilon)=log[(1/2+epsilon)/(1/4-epsilon)]
                    /log[(1-epsilon)/(1/2+epsilon)].            (8)

L is smooth near zero with L(0)=1. On a fixed sufficiently small
nonnegative interval, L(epsilon)<=1+C epsilon. Put
rho_j=2^(-j)rho_0 and F_j=log[G(rho_j)/G(rho_(j+1))]>=0.
Equation (8) gives

    F_j<=F_0 product_(h<j)(1+C A rho_h)
        <=F_0 exp(2 C A rho_0)=C_*<infinity.

Consequently G(rho_j)>=G(rho_0)exp(-j C_*), and monotonicity gives
G(rho)>=c rho^beta for some c>0 and finite beta>0 at every sufficiently
small rho. If v had all jets zero at the origin, smooth one-sided
Taylor remainders in a flattened half-chart would imply
|v(x)|<=C_N|x|^N for every N. Then
G(rho)<=C_N' rho^(2N+m+2), contradicting the fixed power lower bound.

For a Helmholtz solution u in three dimensions use v(x,t)=exp(kt)u(x).
It is harmonic on a four-dimensional product graph, whose Hessian bound
is unchanged. Infinite order of u implies infinite order of v. Interior
analyticity implies that a nonzero component is nonzero on every open
part of its connected local side. Thus the harmonic argument applies.
For a complex solution, use a nonzero real or imaginary component.
This proves the required boundary assertion without analytic boundary
regularity, Cauchy--Kowalevski, or an assumed analytic normal derivative.

### 3. Every omitted character vanishes as an actual local field

Suppose j not in C_n and W_(1,j) is nonzero on its connected own-fluid
collar. Apply section 2 to a nonzero real component on a boundary chart
at a point of C. Some finite derivative is nonzero. If every normal
coefficient along C were identically zero, all of its tangential
derivatives would be zero as well; all full derivatives at that point
would vanish. Therefore the common projected normal jet has a least
nonzero transverse degree q. Since projection is finite and the original
jets vanish below n, q>=n.

The projected common jet is a smooth periodic formal solution of (1)
with both original wall traces zero. The two projected fields need not
be known equal anywhere except S to obtain these common true-side jets.
Apply assertion 1 of fact 9186596065d1c965, with its first degree q:

    q in {3,6,9,...},
    (projected V)_q=A(theta) Im(X+iY)^q,
    A(theta)=A_+ exp(i mu(q)theta)+A_- exp(-i mu(q)theta),        (9)

where mu(q) is a positive integer and at least one of A_+,A_- is
nonzero. The exact f_i have zero sixth and seventh coefficients, so
all stated wall hypotheses of that fact hold. No stronger wall result
than its accepted first-resonance conclusion is used.

The gauge commutes with the finite rotation. Thus (2) applied to the
degree-q term says A(theta+2 pi/r)=exp(2 pi i j/r)A(theta).
The two exponentials in (9) are linearly independent. Each nonzero
coefficient therefore requires +mu(q) congruent to j or -mu(q)
congruent to j modulo r, respectively. Since q is in A_n, either case
puts j in C_n, a contradiction. Hence W_(1,j)=0 on S_1.
The same argument applies to i=2; alternatively equality on S and
interior continuation in S_2 give its zero there.

This is the entire formal-to-actual passage: apply a finite operation to
already existing smooth fields, and exclude a nonzero first jet using
the proved boundary assertion. There is no inference from a convergent
majorant and no assumption that a general flat smooth function is zero.

For completeness, the original actual common jet has some least
nonzero degree by the same argument: U_1 cannot vanish on an open part
of its connected exterior because p+s_1 has its prescribed nondecaying
plane term at infinity. Fact 9186596065d1c965 then supplies its positive
multiple-of-three degree and resonance. This justifies choosing n to be
that first degree when assessing a hypothetical matching pair.

### 4. The exact component where continuation is allowed

All R_h are Euclidean isometries. Hence W_(i,j) solves the original
Helmholtz equation on H_i, retaining every original rotated material
exclusion. S_i is contained in H_i. If (A) holds, the already proved
local zero is zero on a nonempty open subset of H_(i,infinity), because
S and H_(i,infinity) are open. Analytic continuation within that
connected component gives W_(i,j)=0 there. It contains the exterior of
a sufficiently large ball centered at o.

Condition (A) is equivalently an actual escape condition: one point of
S can be joined to that far exterior by a path gamma satisfying

                 R_h gamma(t) in G_i for every h and every t.  (10)

Open connected subsets of Euclidean space are path connected, so the
equivalence follows directly from the definition of H_i. Each G_i
being connected only gives separate paths. It does not provide one
path satisfying all the simultaneous requirements in (10).

### 5. The unchanged plane gives the contradiction, including axial loss

Write W_(i,j)=P_j+S_(i,j), where S_(i,j) is the same finite sum of the
already outgoing s_i(R_h x). In particular S_(i,j)(o+rho omega)=O(1/rho)
uniformly in omega. At the centered point x=o+y,

    P_j(o+y)=exp(ik d dot o) (1/r)
              sum_h exp(-2 pi i jh/r) exp(ik (Q_h^T d) dot y).  (11)

The offset-axis phase has been retained. For nonaxial d and r>=2 the
r real unit vectors d_h=Q_h^T d are distinct. All their coefficients
in (11) have modulus 1/r. The elementary spherical integral

    (1/(4 pi)) integral_(S^2) exp(ik rho v dot omega) d omega
             =sin(k rho |v|)/(k rho |v|)

is obtained by polar integration along v, with the value 1 at v=0.
Applying it to every pair of directions in |P_j|^2 gives

    lim_(rho -> infinity) (1/(4 pi)) integral_(S^2)
                             |P_j(o+rho omega)|^2 d omega=1/r. (12)

Thus every P_j is nonzero. If W_(i,j)=0 in the far exterior then
P_j=-S_(i,j), whose mean square is O(rho^(-2)), contradicting (12).

If d is axial then Q_h^T d=d. The root-of-unity sum in (11) gives
P_j=0 for j!=0 and P_0=p. The latter has mean square 1 and supplies
the same contradiction; the zero projections supply none. In particular
one cannot use a missing nonzero residue to exclude axial incidence.
Since mu(n) is an integer, C_n contains its residue, and for r=1 it
is the entire one-element group. This proves all the assertions.

## Relation to the analytic lifting and previous successful mechanisms

Under the EXTRA strict-slope hypotheses of c3b12ad171482057, every
coefficient of every normalized seed beginning at q has frequencies
in +/-mu(q)+r Z. At each degree only finitely many later seeds appear.
Consequently the complete compatible jet has no coefficient in an
omitted residue. If an actual analytic full-circle representative has
already been supplied, coefficient uniqueness gives the same local
cyclic identity. The round12 frozen positive-measure candidate would
produce that representative from its explicitly stated input bound
after native acceptance and actual source binding.

The physical proof above is stronger for this particular consumer: it
uses local cyclic symmetry and finite boundary order to obtain the
identity directly. It does NOT prove full normal-series convergence or
invalidate the separate need for analytic lifting elsewhere. The strict
slope and Gevrey estimates are unnecessary for this physical projection
argument. A globally analytic boundary theorem is also unnecessary.

C076 supplies the method ancestor: average actual fields in locally
rotation-invariant own-fluid collars, retain both wall traces, apply
finite boundary order and the first resonance, then propagate a fixed
sparse angular restriction through safe fluid boxes. Its increasing
frequency gaps give injective bounded-below restriction on arbitrarily
short arcs; that is what avoids rotational-sweep access in C076.

The present C_n+r Z has entire arithmetic progressions. Its missing
character is a finite NONLOCAL relation at r points. It lacks C076's
short-arc injectivity. The local identity can therefore only be continued
on the stated intersection H_i by the present proof. ACCESS_AND_SCOPE.md
gives both the function-space obstruction and a concrete topology audit.

C084 Part I starts instead with a finite polynomial P_J(L) in the local
rotation generator L. It is defined throughout one actual exterior and
commutes with Helmholtz there. Finite Laurent projectors then yield a
resultant, and its physical zero-wall trace and true outgoing radial
phase force full obstacle symmetry. Infinite residue classes give no
finite polynomial P_J and no finite-degree resultant. No statement of
C084 is being imported here as an unverified fact.

Accepted b94bf5a4f5a56f58 assumes GLOBAL common obstacle symmetries and
uses their action on the full nested shell eigenspace. Here the fields
are rotated only where their original domains allow; no global symmetry
or shell representation is assumed. The cost is precisely (A).

First unpaid arrows for an unconditional exact-model exclusion: prove a
useful residue really is absent from the ALL-order C_n, and prove actual
simultaneous escape (A), or replace it by a different valid propagation
mechanism. Neither follows from the present proof. General smooth X has
the additional unpaid transfer to this exact local cyclic model.
