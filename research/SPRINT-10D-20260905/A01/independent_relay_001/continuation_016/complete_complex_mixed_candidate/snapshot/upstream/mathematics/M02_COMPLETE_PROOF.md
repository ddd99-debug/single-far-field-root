# All-degree coupled inversion and the full quadratic wall jet

RH_MODE=RETHLAS_ONLY. Native author continuation on Device A. Allowed history:
the original problem was read and assessed in MCP memory before the selected
matching references. One bounded gpt-6-astra/ultra helper produced the geometric
reconstruction and cubic continuation in GEOMETRY.md. Effective backend identity
is not independently verified. No controller verification is represented here.

The statements below concern the actual infinite quadratic sources of the
selected first derivative. Finite Decimal tables are not premises. The only
computational premises are exact integer interval inequalities in
`certify_blocks.py`, executed separately for blocks 02, 13, 24 and 35. The global
fixed-plane inverse problem is not resolved.

# Definitions

Use an orthonormal frame (e1,e2,d), dimensionless r=k|x|,
t=x·d/|x|, rho=sqrt(1-t²), and q=rho exp(i phi). Thus p=exp(irt)
is exactly the original coefficient-one plane wave, without changing k or d.
Physical radial displacements are dimensionless displacements divided by k.
Let a<b be the first two positive zeros of j1, and A_r=j1'(r), r=a,b.
The auxiliary entire seed U0=j1(r)q vanishes on both spheres; it is not p.

Define P_l by the Legendre recurrence and P_l(1)=1. Write

    R_l^(m)(t)=rho^m (d/dt)^m P_l(t), l>=m.

The superscript here is an order, with no Condon sign. Put R_l=R_l^(1),
T_l=R_l^(3). All coefficient conjugations below are taken at real t and r.
Entire continuation of a conjugate means conjugation of its Taylor coefficients.

The radial functions are fixed by

    j_l(r)=r^l sum_{v>=0}(-r²/2)^v/[v!(2l+2v+1)!!],
    y0=-cos(r)/r, y1=-cos(r)/r²-sin(r)/r,
    y_(l+1)=(2l+1)y_l/r-y_(l-1), h_l=j_l+i y_l.

These solve the spherical radial Helmholtz equation. The three-term recurrence
and the l=0,1 values give

    h_l(r)=(-i)^(l+1)e^(ir)/r
            sum_{v=0}^l (l+v)!/[v!(l-v)!] (i/(2r))^v.       (H)

The Wronskian j_l y_l'-j_l' y_l=1/r² follows from the radial equation and
the l=0 normalization, propagated by the recurrence. Therefore h_l never
vanishes for positive real r. At a root of j1,

    A_r=j0(r)=cos(r) !=0, y1(r)=-1/(r² A_r), j1''(r)=-2A_r/r.

A sequence is factorial if |v_l|<=C K^l/l! for some finite C,K>0, and rapid
if sum_l(1+l)^M |v_l|<infinity for every integer M>=0. Factorial implies rapid.

# Lemma 1: estimates for every sufficiently large degree

## statement

For l>=1 and r>0, with B_l=(2l-1)!!,

    |h_l(r)|²=r^-2 sum_{v=0}^l
       (l+v)!/(l-v)! * (2v)!/[v!²(2r)^(2v)],              (HP)
    B_l/r^(l+1)<=|h_l(r)|<=B_l/r^(l+1) exp(r²/(l+1)),
    |j_l(r)|<=r^l/(2l+1)!! exp(r²/[2(2l+3)]).            (B)

Set q_j=h_j(b)/h_j(a), b_j=conjugate(q_j), delta_j=q_j-b_j,
d_j=b_(j+2)-b_j, and

    E_j=2*8^(2j+1)/[(2j-1)!!(2j+1)!!].

For j>=128,

    |q_(j+2)/q_j|<3/4, |d_j|>|q_j|/4,
    |delta_j|/|q_j|<=4E_j,
    E_(j+1)/E_j=64/[(2j+1)(2j+3)]<1/1000.              (Btail)

Also |q_j|^-1<=C(b/a)^(j+1), with a fixed C, for all j.

## proof

For z=rh_l, its equation is z''+(1-l(l+1)/r²)z=0. The real function
K=|z|² satisfies K'''+4(1-l(l+1)/r²)K'+4l(l+1)K/r³=0.
Formula (H) makes K a finite polynomial in r^-2 with constant term 1.
If K=sum C_v r^-2v, the last equation gives

    C_0=1, C_(v+1)=(2v+1)[l(l+1)-v(v+1)]C_v/[2(v+1)].

This proves (HP), including positivity and C_l=B_l². Descending from the
top power, the next-term ratio is bounded by
2r²/[(l+1)(l-v+1)]. Summation bounds K by its top term times
exp(2r²/(l+1)); taking square roots proves the two Hankel estimates.
The j series, with all new odd denominators bounded below by 2l+3,
proves its bound in (B).

The exact root isolations in Lemma 3 give 4<a<9/2, 77/10<b<8 and a/b<3/5.
Consequently for j>=128,

    |q_(j+2)/q_j|
      <=(a/b)² exp(b²/(j+3)+a²/(j+1))
      <(9/25) exp(2/3)<18/25<3/4.

Here 64/130+81/512<2/3; exp(2/3)<2 follows by summing terms through
degree three and bounding the rest by a geometric series of ratio 2/15.
The reverse triangle inequality proves the bound on d_j. Directly expanding
the quotient q_j gives

    |delta_j|/|q_j|
       <=2(|j_j(a)|/|h_j(a)|+|j_j(b)|/|h_j(b)|)<=4E_j.

The ratio formula for E_j is exact. Finally (B) gives
|h_j(a)|/|h_j(b)|<=(b/a)^(j+1)exp(a²/(j+1)); enlarge a constant for
the finitely many small degrees. No numerically sampled tail is used.

# Lemma 2: four complete coupled operators

## statement

Fix m in {0,1,2,3}. Let S_a(t),S_b(t) have factorial coefficients S_(r,j)
in the basis R_j^(m), j>=m. There exists exactly one pair of outgoing
fields

    z_(m+2)=sum_{l>=m+2}e_l h_l R_l^(m+2),
    z_(-m)=sum_{l>=m}c_l h_l R_l^(m)

with rapid inner traces, satisfying at both r=a,b

    z_(m+2)-conjugate(z_(-m))=S_r.                       (Cm)

Both inner trace sequences e_l h_l(a) and c_l h_l(a) are factorial.
There is no extra low-degree compatibility for these four operators.
The assertion concerns these paired sectors, not the separate scalar m=1
phase equation.

## proof of the angular identity and reduction

Telescoping P'_(s+1)-P'_(s-1)=(2s+1)P_s, or the differentiated Legendre
recurrence, gives

    tP_l'=lP_l+sum_{j<=l-2, l-j even}(2j+1)P_j.

Differentiate this m times and also differentiate the Legendre equation
m times. The resulting equations are

    tP_l^(m+1)=(l-m)P_l^(m)+sum(2j+1)P_j^(m),
    (1-t²)P_l^(m+2)-2(m+1)tP_l^(m+1)
                 +[l(l+1)-m(m+1)]P_l^(m)=0.

Elimination and multiplication by rho^m prove

    R_l^(m+2)=-(l-m)(l-m-1)R_l^(m)
       +2(m+1)sum_{m<=j<=l-2, l-j even}(2j+1)R_j^(m).  (Lm)

The finite rational checks in the diagnostic source test this identity for
m=0,1,2 through l=40; its proof above covers every l.

Put x_j=e_j h_j(a), x_m=x_(m+1)=0, and

    kappa_j=(j-m)(j-m-1)/[2(m+1)(2j+1)],
    G_j=[S_(b,j)-b_j S_(a,j)]/[2(m+1)(2j+1)].

Equation (Cm), projected with (Lm) and eliminating conjugate(c_j), becomes

    sum_{l>=j+2, parity}(q_l-b_j)x_l
                   =kappa_j delta_j x_j+G_j, j>=m.     (Bm)

Define

    p_j=kappa_j delta_j/d_j,
    t_j=-(kappa_(j+2)+1)delta_(j+2)/d_j,
    f_j=(G_j-G_(j+2))/d_j.

Subtract (Bm) in adjacent same-parity degrees. For the genuine parity tail
X_j=sum_{l>=j, parity}x_l this gives

    X_(j+2)=p_j x_j+t_j x_(j+2)+f_j.                    (Sm)

Subtract again to obtain the tridiagonal equations

    -p_(n-2)x_(n-2)+(1-t_(n-2)+p_n)x_n+t_n x_(n+2)
                         =f_(n-2)-f_n, n>=m+2.         (Am)

All d_j are nonzero by Lemmas 1 and 3. Since kappa_j<=j/4 in the relevant
range, Lemma 1 implies

    |p_j|<=4jE_j, |t_j|<=4(j+6)E_(j+2), j>=128.         (PT)

The constants are deliberately common to all four values of m.

For the forcing, factorial S and the last assertion of Lemma 1 imply
|G_j|/|q_j|<=C K^j/j!, after increasing C,K. Apply |d_j|>|q_j|/4 and
|q_(j+2)/q_j|<3/4 to both terms defining f_j. Thus f_j and f_(n-2)-f_n
are factorial. Shifts and polynomial factors can always be absorbed by
increasing K. In particular they are bounded and tend to zero.

## proof of the infinite inverse and reconstruction

Use the Banach space of bounded complex sequences indexed by n>=m+2,
with norm sup_n(|Re x_n|+|Im x_n|). Let A be (Am) and A0 its principal
block m+2..129 direct summed with the identity at n>=130.
Lemma 3 proves ||A0^-1||<10^6. From (PT), each tail row of A-I has complex
coefficient l1 row sum at most 64(n+6)E_(n-2), n>=130. This accounts for
conversion from complex modulus to the coefficient l1 norm. The last two
head rows have omitted upper couplings t128,t129. Including these and the
tail-to-head couplings gives

    ||A-A0||<=10^5 E128<10^-100.

Hence ||A0^-1(A-A0)||<10^-94. The operator series
sum_{v>=0}[-A0^-1(A-A0)]^v converges: multiplying its partial sums by
I+A0^-1(A-A0) leaves a remainder tending to zero geometrically.
It supplies a bounded inverse for A on the whole infinite space.

For its bounded solution x, rearranging (Am) yields

    |x_n|<=|f_(n-2)-f_n|+C||x||_∞
                  (|p_(n-2)|+|t_(n-2)|+|p_n|+|t_n|).

The right side is factorial: the forcing was just bounded, and E_j is
bounded by C K^j/j! (indeed much smaller) using its explicit double
factorials. Thus x is factorial.

No constants at infinity may be discarded without checking. Set
Y_j=p_jx_j+t_jx_(j+2)+f_j. Equation (Am) says
Y_j-Y_(j+2)=x_(j+2), and Y_j tends to zero. Sum to infinity to prove
(Sm), including j=m,m+1. The difference of the two sides of (Bm) is then
constant in each parity and has zero limit, so (Bm) holds in every degree.
Finally define

    conjugate(c_j)=
      [-(j-m)(j-m-1)x_j+2(m+1)(2j+1)X_(j+2)-S_(a,j)]
                                         /conjugate(h_j(a)).   (Rc)

This restores both wall equations, including the two lowest ones. Parity
tails of factorial sequences are factorial (beyond j>2K use a geometric
majorant, then enlarge C for the head), so c_j h_j(a) is factorial.
Conversely rapid traces satisfying (Cm) give a bounded solution of (Am);
the infinite inverse proves uniqueness. This also proves explicitly the
absence of an omitted low-mode condition.

# Lemma 3: exact computational premises and their meaning

## statement

The d_j for 0<=j<=131 are nonzero. The finite principal matrices of (Am)
for m=0,1,2,3 are invertible, with coefficient l1 sup inverse bounds less
than 13, 4.184, 1.750, and 1.173 respectively. All four therefore satisfy the
weaker common bound 10^6. The root isolations and 10^5 E128<10^-100 are
also exact computational conclusions.

## computation and justification

`certify_blocks.py` is a lane-local adaptation of the staged exact arithmetic
source. It has no dependency on another lane at execution. Run arguments
02,13,24,35 select kappa and starting index m+2; all other proof premises
are computed anew. Raw JSON files are
`logs/relay001/continuation_016_quadratic_continue/block_XX_certificate.json`.
Each contains the source SHA256, interpreter version, all interval LU pivots
and multipliers, row inverse bounds, root intervals and signs, and rational
tail comparison. Stdout and stderr are retained alongside them.

Every real interval endpoint is an integer divided by Q=10^110. Addition
and negation are exact. Multiplication uses the minimum and maximum of all
endpoint products, rounded by integer floor and ceiling. Division does the
same for endpoint quotients and refuses a denominator containing zero.
Complex rectangles use conjugate(z)/(Re(z)²+Im(z)²), with a strictly positive
enclosed lower bound required for the denominator. Possible overestimation
in component squares is harmless because all enclosures remain inclusive.

Root left endpoints are

    4.4934094579090641753078809272803220822155838722900408028958239619269503
    7.7252518369377071641950689330629866263781593046107911866493282167296450

and each right endpoint is larger by 10^-70. Sine and cosine Taylor sums
through term 180, widened by twice the first omitted absolute term, certify
opposite strict signs of sin(r)-r cos(r) at both pairs of endpoints.
These intervals lie in (pi,3pi/2) and (2pi,5pi/2), respectively. In each
such tangent branch tan(r)-r increases strictly from a negative value to
infinity, so the roots are exactly the designated first two positive ones.
There are no positive roots in the intervening branches where tan is
negative, and tan(r)>r on (0,pi/2).

The j series uses the same rigorous omitted-term majorant for r<=8;
y uses its exact recurrence. At these isolated roots j1=0 is imposed as
its exact defining equality; all other quantities keep their root intervals.
The code evaluates every d_j and refuses any unverified complex division.
Each finite block splits by parity. Interval LU uses

    pivot_0=diagonal_0,
    multiplier_i=lower_i/pivot_(i-1),
    pivot_i=diagonal_i-multiplier_i*upper_(i-1).

Every pivot reciprocal is certified. For RHS norm at most one,
forward-elimination bounds are Y_0=1, Y_i=1+|multiplier_i|_1 Y_(i-1).
Backward bounds are
X_i=|1/pivot_i|_1(Y_i+|upper_i|_1 X_(i+1)).
These use submultiplicativity of the complex coefficient l1 norm. Maximum
stored bounds are approximately 12.90896, 4.18345, 1.74953, and 1.17201, with the
strict rational bounds in the statement checkable from the stored integers.
The tail rational is computed from E128 exactly. Thus the certificate
proves precisely these finite inequalities, while Lemmas 1 and 2 supply
the unsampled infinite argument. A process exit is not used in place of it.

# Lemma 4: reconstruction of the actual first derivative and its sources

## statement

There are factorial trace sequences c_l h_l(a), e_l h_l(a), e0=e1=0,
such that, for

    u=p+sum c_l h_l P_l, v=sum_{l>=2}e_l h_l R_l^(2),
    F=u+v exp(2i phi), W=F-U0,

one has v=conjugate(u) at both walls. These sequences are unique within
the forced 0,2 sector with rapid traces. With

    u=(1-t²)conjugate(E), v=(1-t²)E on each wall,
    h=-rho conjugate(E)/A_r,
    H=h exp(-i phi)+conjugate(h)exp(i phi),

the height H is real and smooth and W=-A_r q H at the walls. All these
fields extend smoothly across either base sphere, indeed to every compact
annulus with r>0. Their outgoing parts satisfy Sommerfeld radiation.

For U=partial_r u and V=partial_r v, differentiated before restricting
to the walls, the actual quadratic sources

    g_r=2 Im(vU+uV)/(A_r rho),
    S_r=2 conjugate(h)(conjugate(U)-V)                   (sources)

have factorial coefficients in R_l. The functions g_r/rho and S_r/rho
are entire functions of t of finite exponential type.

## proof

The plane expansion
p=sum(2l+1)i^l j_l(r)P_l follows by Rodrigues' formula and integration
by parts in its Legendre coefficients. The j series proves convergence
with all derivatives on bounded r sets. Apply Lemma 2 with m=0 and
S_(r,l)=(2l+1)(-i)^l j_l(r). This is factorial by (B). Its paired
equation for the outgoing parts is exactly v-conjugate(u-p)=conjugate(p),
so v=conjugate(u). This derives the needed first-order solution without
promoting a prior author claim. Its low coefficient diagnostics reproduce
e2 approximately 0.4734368352+0.1171464738i; that approximation is not used.

The series E=sum e_l h_l P_l'' converges smoothly. The displayed H uses
rho exp(±i phi), which are smooth Cartesian coordinate functions on S²,
and directly gives -A_r q H=u+v exp(2i phi).

On any compact annulus r0<=r<=r1, (B) bounds
|h_l(r)/h_l(a)|<=C(r0,r1)(a/r0)^(l+1). Repeated radial differentiation
adds polynomial factors in l, by h_l'=l h_l/r-h_(l+1), (B), and the ODE.
Angular derivatives of the harmonics have polynomial bounds. Factorial
traces therefore give convergence with every derivative on the annulus.
The functions are real analytic there: the finite formula (H) gives the
same locally uniform convergence in complex coordinate neighborhoods
away from the origin, or the factorial angular and radial power series
give that extension directly.

For radiation, positivity in (HP) gives r|h_l(r)|<=a|h_l(a)| for r>=a.
The recurrence similarly bounds r|h_l'-i h_l| by a polynomial in l times
|h_l(a)| uniformly on r>=a. For each fixed l the latter Sommerfeld
remainder tends to zero by (H). Dominated summation proves radiation for
the infinite field, not only termwise radiation.

The elementary Legendre recurrence implies
|P_l(z)|<=[2(1+|z|)]^l; Cauchy's estimate on a circle of radius one bounds
each fixed derivative similarly. Factorial trace bounds thus make E,u,U,
and V/(1-t²) entire of finite exponential type as functions of t on each
wall. The formulas (sources), using u=rho² conjugate(E), give the same
property for g/rho and S/rho, including all polar divisions.

For precision about coefficients, if B(t) is entire with |B(z)|<=C exp(T|z|),
an entire antiderivative (or m-fold antiderivative) has the same property
after increasing constants. Cauchy's estimate on radius l/max(T,1) gives
|B^(l)(t)|<=C K^l for t in [-1,1]. Rodrigues' formula then bounds its
Legendre coefficient by C(2l+1)K^l/(2^l l!). Differentiating the convergent
series recovers the R_l^(m) coefficients. This proves their factorial
bound, and also applies to the cubic sources used in GEOMETRY.md.

# Lemma 5: exact scalar resonance, tail criterion, and explicit entire repair

## statement

Expand the real scalar source g_r=sum_{l>=1}g_(r,l)R_l. It satisfies

    b² A_b g_(b,1)=a² A_a g_(a,1).                      (COMP)

For l>=2 put

    D_l=y_l(a)j_l(b)-y_l(b)j_l(a),
    r_l=[g_(a,l)j_l(b)-g_(b,l)j_l(a)]/D_l,
    s_l=[y_l(a)g_(b,l)-y_l(b)g_(a,l)]/D_l.              (RS)

Every D_l is nonzero. The sequences r_l h_l(a) are factorial and
|s_l|<=C K^l. Define r1=-a² A_a g_(a,1), s1=0. The regular field

    J=i sum_{l>=2}s_l j_l(r)R_l(t)exp(i phi)             (J)

is entire on physical R³ and solves Helmholtz. Then

    Z1=J+sum_{l>=1}r_l h_l(r)R_l(t)exp(i phi)            (Z1)

satisfies Im(z1)=g at both walls and has a smooth outgoing scattered part.
For an entirely outgoing scalar second derivative, the necessary and
sufficient condition instead is

    sum_{l>=2}(1+l)^M |s_l h_l(a)|<infinity
                for every integer M>=0.               (QTAIL)

No assertion that the actual source satisfies or violates QTAIL is made.

## proof

At real radii Im[(r_l+i s_l)h_l]=r_l y_l+s_l j_l. For l=1 the two j1
values vanish; the Wronskian gives the stated compatibility and r1.
For l>=2, z=rj1 has no zero inside (a,b), vanishes at its endpoints and
solves -z''+2z/r²=z. Integration by parts for compactly supported f gives

    integral_a^b (|f'|²+(2/r²-1)|f|²)
             =integral_a^b z² |(f/z)'|²>=0.

Density extends the left inequality to H1_0(a,b). Increasing the potential
to l(l+1)/r² makes the form strictly positive for nonzero f, so no such
radial Dirichlet solution can exist at eigenvalue one. D_l=0 would produce
one by a linear combination of rj_l and ry_l, contradicting the Wronskian
and this positivity. This proves nonvanishing and hence (RS).

Compatibility (COMP) follows from a genuine shell flux identity. Since F
solves Helmholtz and F=-A_r q H on both walls,

    0=sum_{r=a,b}sigma_r r² Im integral_S² conjugate(F)F_r,
       sigma_b=1, sigma_a=-1.

The azimuthal average of Im(conjugate(q)H F_r) is -rho g_r/2, by
(sources), whereas conjugate(F)=-A_r conjugate(q)H. Orthogonality with
R1=rho and integral rho² dt=4/3 now gives (COMP), including its sign.

For large l the j series gives
j_l(r)>=(1/2)r^l/(2l+1)!! at r=a,b, and |j_l(a)/j_l(b)|<=4(a/b)^l.
Also (B) gives |y_l| comparable to |h_l|. Thus
|y_l(b)j_l(a)/(y_l(a)j_l(b))| tends geometrically to zero and
|D_l|>=(1/4)|h_l(a)j_l(b)| for all sufficiently large l.
Substituting in (RS) yields

    |r_l h_l(a)|<=4|g_(a,l)|+16(a/b)^l|g_(b,l)|,
    |s_l|<=C[|g_(b,l)|+(a/b)^(l+1)|g_(a,l)|]/|j_l(b)|.

The first is factorial; for the second use
(2l+1)!!/l!<=(2l+1)2^l to obtain |s_l|<=C K^l.
The j series and the fact that r^l R_l exp(i phi) is a homogeneous
harmonic polynomial prove locally uniform convergence of J and every
derivative, including at the origin. Its remaining series is in r²,
so there is no hidden singularity at r=0. This proves the entire repair.

For the purely outgoing equation the coefficients are uniquely r_l+i s_l
in l>=2. Since r_l,s_l are real, |r_l+i s_l|²=r_l²+s_l²: there is no
complex cancellation in this coefficient norm. Polynomial harmonic norm
factors do not change rapidity. This proves the QTAIL equivalence, without
deciding QTAIL for the actual data.

# Proposition 6: the previously unclosed M13 is fully solvable

## statement

For the actual source S in Lemma 4, the equations

    -(j-1)(j-2)e_j^(2)h_j(r)
       +4(2j+1)sum_{l>=j+2, parity}e_l^(2)h_l(r)
       -conjugate(c_j^(2))conjugate(h_j(r))=S_(r,j),
       j>=1, r=a,b, e1^(2)=e2^(2)=0                   (M13)

have exactly one solution with rapid inner traces. These traces are
factorial; the corresponding fields z3 and z_minus1 are smooth outgoing
Helmholtz fields on r>0, in particular across both base spheres. There is
no independent degree-one or degree-two compatibility in M13.

## proof

Apply Lemma 2 with m=1 and the actual factorial source S of Lemma 4.
This is an all-degree conclusion for that source. Lemma 3 checks a finite
matrix of the operator, not a truncation of its forcing. The reconstruction
(Sm),(Bm),(Rc) restores j=1,2 exactly. The scalar degree-one resonance of
Lemma 5 is a different equation and was handled by flux, not by this inverse.

Combine z_minus1 exp(-i phi), (Z1), and z3 exp(3i phi) into Z. On the
explicit path

    I2(eps)=(1-eps)U0+eps p+eps²(1-eps)J/2,             (I2)

one has I2''(0)=J, I2(0)=U0, I2'(0)=p-U0, I2(1)=p. GEOMETRY.md gives
the full real K at both walls and proves the second-order boundary identity,
including the poles. Thus the full second-order real-wall jet exists for
this path. An affine-path second derivative is not inferred.

# Computational diagnostics and source scope

The self-contained standard-library script `quadratic_diagnostics.py` uses
220-digit Decimal arithmetic and exact rational Legendre polynomials. Runs
N=40,60 reconstruct the finite first derivative, form both actual quadratic
expressions, and solve finite M13 systems of sizes reaching degree 92,132.
It stores every computed M13 trace and source coefficient, selected scalar
J coefficients, and the required cubic scalar traces. The normalized finite
M13 eliminated residual is about 3.6e-217 for N60; the first-order outer
coefficient mismatch is about 1.7e-32. Both describe rounded finite equations.
The finite inner first-order mismatch excludes omitted plane degrees and
must not be reported as a norm of the full plane-wave boundary defect.

For example N60 gives e3^(2)h3(a) approximately -38.06024-21.01069i and
c3^(2)h3(a) approximately -2.45368+19.98094i. These numbers are diagnostic
only. The exact infinite-source theorem is established by the source bounds
and infinite inverse above, independently of these finite values.

All mathematical sources read before public retrieval were in the matching
reference directory. Its author arguments were reconstructed; their separate
M94 audit is not assumed accepted. The staged diagnostic scripts point to
older paths, so they were not executed. This lane's scripts do not import
those paths. NIST recurrence pages and a downloaded, extracted primary
paper were inspected for grounding; SOURCE_SCOPE.md records applicability.
No external paper theorem is a black-box dependency of Lemmas 1–6.

# Scope, limitations, and continuation

GEOMETRY.md proves two distinct next statements: on fixed I2, cubic scalar
solvability brings back exactly QTAIL; on the further explicit endpoint-
preserving path I3=I2+eps³(1-eps)J, M02 and M24 give a complete cubic jet.
This further construction retains the original plane-wave endpoint, but
does not establish any nonzero-eps exact zero-wall pair or reach eps=1.
FOURTH_ORDER.md reduces that next trace-jet equation to the exact scalar
condition QTAIL4 for its actual source, solving all four coupled blocks and
proving that its degree-one compatibility is automatic. See RESULT.md and
RESUME.md for the single active next arrow and reproducible
commands. No field with a merely small boundary residual is promoted to a
physical sound-soft scattering solution.
