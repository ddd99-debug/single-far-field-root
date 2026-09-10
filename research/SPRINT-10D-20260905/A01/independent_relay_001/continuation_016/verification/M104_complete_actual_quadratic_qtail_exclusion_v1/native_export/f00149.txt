# Complete M97 combined proof, with new author repairs first

AUTHOR_CANDIDATE_PENDING_COMPLETE_FRESH_VERIFICATION. No original endpoint
claim or previous-verdict premise is made. The complete source-byte bundle
and strict decoder are the first accompanying files; recover those physical
bytes before executing. The current complete certificate, exact source
grounding and all full proofs/methods follow. The new S1/S2/S3 proof below
precedes the full tail and actual-source proofs in the submitted proof
stream. Those originals remain separately byte-exact and are not rewritten.

# New author repair of the three original scalar-source bridges

STATUS: AUTHOR_CANDIDATE_PENDING_COMPLETE_FRESH_VERIFICATION.

This is a NEW author proof, written after the M96R audit identified omitted
derivations S1, S2 and S3. The audit's elementary reconstructions suggested
the repair, but neither that audit nor any previous verdict is a premise.
The original M96/M96R submissions and their wrong verdicts are unchanged.
This text does not claim that those submissions contained the present proof.
The complete first-field and radial proofs follow this repair in the new
combined candidate and must also be independently checked. Their stated
first-field existence is an internal proved lemma, not a new hypothesis on
the original obstacle problem.

## Exact assertions and normalization

Use dimensionless r=k|x|, t=cos(theta), rho=sqrt(1-t^2), and
chi=rho exp(i phi). Let a<b be the first two positive zeros of j1 and
A_r=j1'(r) at a wall. The seed is U0=j1(r)chi. The selected first field is
F=u+v exp(2i phi), with incident part p=exp(irt), outgoing remainder, and
v=conjugate(u) at both walls. Put v=rho^2 E. Its complete M02 construction
gives factorial angular coefficients and smooth radial derivatives on the
whole shell; all products below consequently converge with all derivatives.
At a wall u=rho^2 E*, where star conjugates the Taylor coefficients and
equals complex conjugation for real t. Write B=v_r-(u_r)*.

The following are the new scoped assertions.

S1. For the affine incident path I(eps)=(1-eps)U0+eps p, the literal second
field derivative V has outgoing incident part zero. Its m=1 scalar imaginary
wall source is exactly

    g_r=2 Im(u v_r+v u_r)/(A_r rho),
    g_r/rho=(E* B-E B*)/(i A_r).                         (S1)

S2. The actual outgoing m=1 second derivative has coefficients
sigma_l=alpha_l^sc+i s_l, alpha_l^sc,s_l real. The two scalar wall equations
are exactly (S8) below. They have an outgoing solution smooth up to the
inner wall if and only if the actual QTAIL condition (S10) holds; the
resonant l=1 compatibility is automatic for the selected F. This is an
equivalence for the projected scalar two-wall problem, not a sufficiency
claim for all second-order Fourier components, a nonlinear wall family or
the original fixed-plane-wave endpoint.

S3. y_l(a) is nonzero for every integer l>=2, and the scalar determinant
Delta_l=y_l(a)j_l(b)-y_l(b)j_l(a) is nonzero for every l>=2. These are two
separate facts. They justify every quotient in S2, including low degrees.

The selected quadratic QTAIL here is distinct from the fourth-order QTAIL4
on the fixed I3 incidence path. No equivalence between those conditions is
claimed, and neither one is decided by this repair.

## S1: the literal Taylor equation and its azimuthal projection

Use the second-derivative convention, rather than a coefficient convention:

    U_eps=U0+eps W+(eps^2/2)V+o(eps^2), W=F-U0,
    r_eps=r+eps H+(eps^2/2)K+o(eps^2), H,K real.           (S2)

These are formal trace-jet equations. If a twice differentiable exact
zero-wall family exists they are necessary by the ordinary chain rule.
Writing them does not assert existence of such a family. For the affine
incident path, the incident second derivative is zero, hence V is outgoing.
All radial derivatives below are taken before restricting to a wall.

At r=a or b, U0=0, U0_r=A_r chi and W=F. The first wall equation gives

    H=-F/(A_r chi)
     =-rho [E* exp(-i phi)+E exp(i phi)]/A_r.             (S3)

It is real on the real sphere. It is smooth at the poles because
rho exp(+-i phi) are Cartesian coordinate functions on the unit sphere
and E is entire in t. Thus the divisions used away from the poles have a
unique smooth continuation. At a root the j1 radial ODE gives
U0_rr=-2 A_r chi/r, and W_r=F_r-A_r chi. The literal second wall equation is

    V+2 H W_r+H^2 U0_rr+K U0_r=0.                       (S4)

Divide by chi at rho>0. The contributions -2 A_r H,
-2 A_r H^2/r and A_r K are real. Taking the imaginary part therefore yields

    Im(V/chi)=-2 H Im(F_r/chi)
              =(2/A_r) Im(F F_r/chi^2).                (S5)

The last equality uses that F/chi=-A_r H is real. Let S(r,t) exp(i phi)
be the m=1 Fourier component of V. The azimuthal average of V/chi is S/rho.
Expanding F F_r, its zero Fourier coefficient after division by chi^2 is
(u v_r+v u_r)/rho^2. Thus averaging (S5) gives precisely Im S=g_r in (S1).
This also proves that the displayed factor 2 is forced by the eps^2/2
normalization in (S2); it is not an independently selected scale for g.

At the wall v=rho^2 E and u=rho^2 E*. Therefore
Im(E u_r+E* v_r)=Im(E*[v_r-(u_r)*])=Im(E*B). Dividing the first equality
in (S1) by rho proves its second equality. Both sides extend through the
poles, and the right side is entire in t after star continuation. In
particular g=rho G(t) for an entire G of finite exponential type.

For completeness, the factorial coefficient assertion for G does not
require a numerical fit. The complete first-field estimates and the
Legendre polynomial derivative bounds imply that E, B and their products
are entire of finite exponential type. If J'=G, J is also of finite
exponential type (enlarge its type constant). Rodrigues' formula for its
Legendre coefficient a_l is

    a_l=(2l+1)/(2^(l+1)l!) integral_-1^1
                                  J^(l)(t)(1-t^2)^l dt.

Cauchy's estimate on the circle of radius l/T centered at t, for a fixed
T larger than a type bound, gives |J^(l)(t)|<=C l! (e T/l)^l uniformly on
[-1,1]. Inserting this in the integral and using Stirling's inequalities
gives |a_l|<=C K^l/l! after absorbing polynomial factors. The differentiated
Legendre series converges locally uniformly in C, so
G=sum_(l>=1) a_l P_l'. Consequently the real source coefficients g_(r,l)
in g_r=sum_(l>=1) g_(r,l)rho P_l' have a factorial bound at both walls.
Reality follows from uniqueness of the expansion on the real interval.

## S3: all low-degree y divisors, separately from the determinant

The complete root-isolation proof and the current exact M02 certificate
give 4<a<9/2, with a in (pi,3pi/2). Since j1(a)=0,
sin(a)=a cos(a), cos(a)<0 and A_a=cos(a). The radial normalization is

    y0=-cos(r)/r, y1=-cos(r)/r^2-sin(r)/r,
    y_(l+1)=(2l+1)y_l/r-y_(l-1).

Substitution at a, without approximation, gives

    y2(a)=-cos(a)(3/a^3+2/a)>0,
    y3(a)=-cos(a)(15/a^4+9/a^2-1)<0.                    (S6)

Indeed 15/a^4+9/a^2-1<15/4^4+9/4^2-1=-97/256<0.
Next y4=(7/a)y3-y2<0, and y4/y3=7/a-y2/y3>7/a>1.
If l>=4, y_l,y_(l-1)<0 and R_l=y_l/y_(l-1)>1, recurrence gives

    R_(l+1)=(2l+1)/a-1/R_l>9/a-1>1.

It follows inductively that y_l(a)<0 for all l>=3. Together with y2>0
this proves y_l(a)!=0 for EVERY l>=2; there is no untested finite head.
No nonvanishing of y_l(b) is required to define Q_l=y_l(b)/y_l(a).

To prove the logically separate determinant assertion, let Z=-r j1(r).
Between consecutive first and second roots Z>0, Z vanishes at the ends,
and -Z''+(2/r^2)Z=Z. For compactly supported smooth f in (a,b), integration
by parts after f=Z w gives

    integral_a^b (|f'|^2+(2/r^2-1)|f|^2)dr
                         =integral_a^b Z^2 |w'|^2 dr>=0.

The left quadratic form is continuous on H^1_0(a,b), so density extends
its nonnegativity to all of H^1_0. This step asserts an inequality for
the left form; it does not assume that the displayed weighted right
integral is finite for every H^1_0 representative. For l>=2 it follows that

    integral (|f'|^2+(l(l+1)/r^2-1)|f|^2)
       >=[l(l+1)-2]/b^2 integral |f|^2>0                (S7)

for nonzero f. If Delta_l=0, the function
f(r)=r[y_l(a)j_l(r)-j_l(a)y_l(r)] is a Dirichlet solution of that radial
equation. It is nonzero: the Wronskian j_l y_l'-j_l' y_l=1/r^2 gives
f'(a)=-1/a. Multiplying its ODE by its conjugate and integrating would
make the left side of (S7) zero, a contradiction. Thus Delta_l!=0, and
j_l(b)-Q_l j_l(a)=Delta_l/y_l(a)!=0 for every l>=2.

## S2: actual outgoing coefficients and both scalar wall equations

Separation in the m=1 spherical harmonics writes the outgoing component as

    S(r,t)=sum_(l>=1) sigma_l h_l(r)rho P_l'(t),
    sigma_l=alpha_l^sc+i s_l, alpha_l^sc,s_l real.

The superscript sc distinguishes alpha_l^sc from the geometric constant
alpha=a/b; this sigma_l also differs from the positive radial quantity
1/(r^2|h_l|^2) denoted sigma_l in the later actual-source proof. There is
no degree zero m=1 harmonic because P0'=0. Since h_l=j_l+i y_l, S1 is
equivalent, coefficient by coefficient, to the actual two wall equations

    y_l(a)alpha_l^sc+j_l(a)s_l=g_(a,l),
    y_l(b)alpha_l^sc+j_l(b)s_l=g_(b,l).                  (S8)

For l>=2, S3 and elementary elimination now prove

    s_l=[g_(b,l)-Q_l g_(a,l)]/[j_l(b)-Q_l j_l(a)],
    alpha_l^sc=[g_(a,l)j_l(b)-g_(b,l)j_l(a)]/Delta_l.    (S9)

Thus s_l is the imaginary part of the outgoing complex coefficient of the
literal second derivative. It has not been introduced as a substitute
incoming amplitude or as an arbitrary quotient detached from (S4).

At l=1, j1(a)=j1(b)=0. At either root r^2 A_r y1(r)=-1. The compatibility
condition in (S8) is b^2 A_b g_(b,1)=a^2 A_a g_(a,1). It holds for the
actual selected F: the current J=Im(conjugate(F) grad F) has zero divergence
since F solves Helmholtz with real coefficient. On either wall,

    integral_0^(2pi) Im(conjugate(F)F_r)dphi
             =2pi Im(v u_r+u v_r)=pi A_r rho g_r.

Integration by parts and ordinary Legendre orthogonality give
integral_-1^1 (1-t^2)P_l' dt=2 integral_-1^1 t P_l dt
=(4/3)delta_(l,1). The full angular flux is consequently
(4pi/3)A_r g_(r,1). The shell divergence theorem proves the claimed
compatibility, with the inner boundary carrying the opposite normal.
One may choose alpha_1^sc=-a^2 A_a g_(a,1) and s1=0; any finite s1 is
allowed and does not alter a rapid-tail condition.

Define rapidity using a fully weighted trace, for example

    QTAIL: for every integer N>=0,
           sum_(l>=2) (1+l)^N |s_l h_l(a)| < infinity.   (S10)

This is the original projected outgoing scalar trace condition for (S8).
It is equivalent to the pointwise bounds
|s_l h_l(a)|<=C_N(1+l)^(-N) for every N: the sum implies each term's bound,
and pointwise bounds with exponent N+2 imply the sum with exponent N.

Here is the precise connection to smooth outgoing solutions. Put
Y_l(theta,phi)=rho P_l'(t)exp(i phi). Its squared L2 norm is
4pi l(l+1)/(2l+1), and it is a spherical Laplacian eigenfunction with
eigenvalue -l(l+1). Every C^m norm of Y_l grows at most polynomially in l,
by the polynomial derivative bounds or the normalized spherical-harmonic
derivative estimates. Repeated integration by parts with the spherical
Laplacian shows that a smooth trace sum z_l Y_l has rapidly decreasing
z_l; the polynomial L2 normalization does not change rapidity. Conversely
rapid z_l and the polynomial derivative bounds give absolutely and
uniformly convergent series after every angular derivative. Thus a smooth
m=1 trace is equivalent to rapid z_l=sigma_l h_l(a).

For necessity, |s_l|<=|sigma_l| immediately implies (S10). For sufficiency,
the first equation of (S8) yields

    alpha_l^sc h_l(a)=(h_l(a)/y_l(a))g_(a,l)
                         -(j_l(a)/y_l(a))[s_l h_l(a)].

The complete radial estimates give uniformly bounded h_l(a)/y_l(a) and
j_l(a)/y_l(a) in all sufficiently large degrees; S3 handles the finite
head. Since g_(a,l) is factorial, (S10) implies rapid alpha_l^sc h_l(a),
hence rapid sigma_l h_l(a). Both wall equations then hold as smooth
identities, not merely formal coefficient equations.

These traces determine an outgoing solution for r>=a. One direct series
justification uses the positive finite expansion
|h_l(r)|^2=r^(-2)sum_(s=0)^l c_(l,s)r^(-2s), c_(l,s)>0,
proved in the complete M02 dependency. For r>=a this gives
|h_l(r)/h_l(a)|<=a/r. The recurrence for radial derivatives adds only
polynomial factors in l on each fixed compact interval [a,R]; adjacent
Hankel ratios at a are polynomially bounded by the same large-degree
estimates. Rapidity thus permits every radial and angular derivative.
It also proves outgoing radiation, including the uniform angular limit:
for each fixed l, r(h_l'-i h_l)/h_l(a) tends to zero. The recurrence
h_l'=h_(l-1)-(l+1)h_l/r gives for r>=a the uniform bound
|r(h_l'-i h_l)/h_l(a)|<=a |h_(l-1)(a)/h_l(a)|+(l+1)+a,
which grows at most polynomially in l. Dominated summation with rapid
z_l and the angular derivative bounds therefore passes the Sommerfeld
limit through the series. This construction asserts no inward extension
through r=a for an arbitrary merely smooth trace.

Finally (S9) and (S10) imply, for every N and sufficiently large l,

    |g_(b,l)-Q_l g_(a,l)|
        <=C_N l^(-N) a^(l+1)b^l/[(2l-1)!!(2l+1)!!].    (S11)

Indeed the radial estimates give
|j_l(b)-Q_l j_l(a)|<=C b^l/(2l+1)!! and
1/|h_l(a)|<=a^(l+1)/(2l-1)!!. Multiply these by the pointwise version
of (S10). All rapid weights are retained. The complete tail proof further
derives the necessary order-at-most-1/2 bound for Phi from (S11); that
whole proof, including its sharp constant, remains in the fresh scope.

## First unresolved implication and original scope

Neither (S10) nor its failure is proved for this actual infinite source.
The later positive individual matched residual does not bound its complete
signed all-shell sum. A full-sum lower bound violating (S11), or an actual
positive weighted QTAIL proof, remains needed. Even failure of this selected
quadratic condition excludes only the selected auxiliary affine path; it
does not prove uniqueness for the full original class. No nonzero-parameter
wall family, physical same-plane-wave pair, original endpoint, Lean result,
or prior-verdict acceptance is asserted by this new repair.
