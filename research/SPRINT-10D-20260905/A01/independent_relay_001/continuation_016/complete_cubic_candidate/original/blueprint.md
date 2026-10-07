# Native author proof blueprint and unresolved original target

Terminal verdict: CHECKPOINT. The scoped proofs below are submitted
for the controller's separate verification. The original alternatives
are not resolved, and this file is not a verified full proof.

Original input SHA256: `6f2e49dc611157be7121c3f78871c8b860564d1537a1f23a5ae5566efc48d967`.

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

---

# Real wall jets through cubic order and the exact next path equations

RH_MODE=RETHLAS_ONLY. Role: bounded author-side mathematical helper, requested
gpt-6-astra / ultra, not an independent verifier. Allowed history: the complete
original input was read and an original-target assessment was appended to MCP
memory before the matching staged references were opened. No other lane was
read. This file supplies geometry and the next nonlinear equation; the root
owns the M13 inverse, its exact certificate, and dependency adjudication.

The target remains the coefficient-one plane wave at the prescribed k,d.
The calculations below concern a selected auxiliary interpolation. A smooth
jet or an approximate equal-data field is not an exact physical counterpair.

# Definitions and explicit dependency boundary

Choose an orthonormal frame (e1,e2,d), put r=k|x|, t=x dot d/|x|,
rho=(1-t^2)^(1/2), q=rho exp(i phi), and p=exp(irt). Heights below are
dimensionless: a height H corresponds to physical height H/k. Let a<b be the
first two positive zeros of j1, A_i=j1'(r_i) for r_i=a,b, and
U0=j1(r)q. Radial primes below mean differentiation in dimensionless r,
before taking the trace r=r_i. The spherical radial ODE gives

    j1''(r_i)=-2A_i/r_i,
    j1'''(r_i)=(8/r_i^2-1)A_i.                         (G0)

The first identity follows by substituting j1(r_i)=0 into
j1''+2j1'/r+(1-2/r^2)j1=0. Differentiating that equation gives the second.

The following input hypotheses are explicit. Their all-degree existence is
not proved by this helper's geometric calculation.

Root integration note: these four inputs are now established in this lane's
`PROOF.md`, not assumed accepted from the staged author's audit. Specifically,
PROOF Lemma 4 establishes input 1 and the actual factorial sources; Lemma 5
establishes input 2, including the flux compatibility, nonzero determinants,
and entire J; Proposition 6 with Lemma 2 establishes input 3; Lemma 2 for
m=0,2 establishes input 4 using the exact certificates in Lemma 3. The
historical references below identify where the notation originated. The
unedited helper submission is preserved in `archive/GEOMETRY_helper_original.md`.

1. The selected first derivative from staged `PROOF.md`, Theorem 6, has
   F=p+s1=u+v exp(2i phi), W=F-U0, and the outgoing scattered coefficients
   obey factorial trace bounds C B^l/l! at r=a. At each seed wall,
   v=conjugate(u), v=rho^2 psi_i(t), with psi_i smooth (in fact entire in t
   in the stronger estimates). Consequently

       h_i=-u/(A_i rho),
       H_i=h_i exp(-i phi)+conjugate(h_i)exp(i phi)       (G1)

   is smooth and real and W=-A_i q H_i at both walls. The pole quotient in
   (G1) means its smooth extension h_i=-rho conjugate(psi_i)/A_i.
2. Define R_l=rho P_l', with no Condon sign. The real scalar source is

       g_i=2 Im[v u'+u v']/(A_i rho)
          =-2 Im[conjugate(h_i)u'+h_i v'].              (G2)

   Its coefficients g_(i,l) in R_l obey C B^l/l!. For l>=2 put

       Delta_l=y_l(a)j_l(b)-y_l(b)j_l(a),
       r_l=[g_(a,l)j_l(b)-g_(b,l)j_l(a)]/Delta_l,
       s_l=[y_l(a)g_(b,l)-y_l(b)g_(a,l)]/Delta_l.        (G3)

   Here r_l is a real coefficient, not a radius. All Delta_l are nonzero.
   The exact degree-one compatibility is
   b^2 A_b g_(b,1)=a^2 A_a g_(a,1), so set
   r_1=-a^2 A_a g_(a,1), s_1=0. Assume the consequences proved in staged
   `NONLINEAR.md`, Lemma 8 and Proposition 10: |r_l h_l(a)|<=C B^l/l!
   and |s_l|<=C B^l after changing constants. Then

       J=i sum_(l>=2) s_l j_l(r) R_l(t)exp(i phi),
       Z1=J+sum_(l>=1)r_l h_l(r)R_l(t)exp(i phi).        (G4)

   J is entire and Z1 has scalar wall amplitude with imaginary part g_i.
3. The root's all-degree M13 construction supplies outgoing fields

       Z_-1=sum_(l>=1)D_l h_l(r)R_l(t)exp(-i phi),
       Z3=sum_(l>=3)E_l h_l(r)rho^3 P_l'''(t)exp(3i phi)

   with |D_l h_l(a)|+|E_l h_l(a)|<=C B^l/l!. At either wall their amplitudes
   satisfy

       z3-conjugate(z_-1)
          =2 conjugate(h_i)(conjugate(u')-v').          (G5)

   No omitted low-mode condition or finite-cutoff surrogate is being
   supplied by this hypothesis: the full equations include degrees 1,2.
4. Only for the later cubic construction on (IP2), use the root's general
   factorial-source inverses for the pairs of spherical orders (0,2)
   and (2,4). Precisely: for m=0 or 2, any two source amplitudes
   rho^m A_i(t), whose coefficients in rho^m P_l^(m) have bounds C B^l/l!,
   admit outgoing amplitudes of orders m+2 and -m satisfying
   t_(m+2)-conjugate(t_(-m))=rho^m A_i(t) at r=a,b. Their normalized
   outgoing trace coefficients have the same factorial form. These are
   the full all-degree inverses, including the lower endpoint degrees.
   The helper does not replace them by finite numerical matrix evidence.

Write Z=Z_-1+Z1+Z3=J+s2, where s2 is outgoing, and use z_-1,z1,z3 for
its scalar azimuthal amplitudes. For the formulas on one wall suppress i
and write U=u', V=v'. The factorial hypotheses above are stronger than
mere smooth traces. Their use to extend across r=a is proved below.

The incident path fixed for this file is exactly

    I_epsilon=(1-epsilon)U0+epsilon p
                       +epsilon^2(1-epsilon)J/2.      (IP)

It has I0=U0, I0'=p-U0, I0''=J, I0'''=-3J, and I1=p with coefficient one.

# Lemma 1: the complete real second wall height, including its poles

## statement

Under the input hypotheses above, define

    beta= -[z_-1+2hU]/(A rho)+2h^2/r,
    kappa= -[z1+2(conjugate(h)U+hV)]/(A rho)
                                                +4|h|^2/r,
    K=2H+beta exp(-2i phi)+kappa
                              +conjugate(beta)exp(2i phi).              (K)

The quotients in (K) have smooth extensions to the poles, kappa is real,
beta=rho^2 times a smooth function of t, and K is a real smooth function
on S2. It satisfies the full second boundary equation

    Z+2H W'+H^2 j1'' q=-A q K.                         (G6)

In the selected azimuthal sector, (K) is the unique such smooth K.

## proof

Put B=Z+2H F'+H^2 j1''q. Its three amplitudes are

    B_-1=z_-1+2hU+j1''rho h^2,
    B1=z1+2(conjugate(h)U+hV)+2j1''rho |h|^2,
    B3=z3+2conjugate(h)V+j1''rho conjugate(h)^2.         (G7)

Equations (G2),(G4) give Im B1=0. Equation (G5), and reality of j1'',
give B3=conjugate(B_-1). Thus B/q is real away from the poles. Since
W'=F'-Aq on a seed wall, (G6) is equivalent to

    K=2H-B/(Aq).

Substitute j1''=-2A/r into (G7); its coefficients are exactly (K).

This phase calculation alone does not license division at a pole. Here
z3=rho^3 times a smooth t function, V=rho^2 times a smooth t function,
and h=rho times a smooth t function. Hence B3 has a rho^3 factor.
The equality B_-1=conjugate(B3) gives the same extra factor for B_-1,
although a general smooth m=-1 amplitude need only contain rho. Therefore
-B_-1/(A rho)=beta is rho^2 times smooth, as required for azimuthal order
-2. Likewise its conjugate gives a smooth order 2 function. Every term
of B1 contains rho, and B1/rho is smooth and real. This proves the stated
regularity of kappa and K at both poles. Uniqueness follows from division
on rho>0 and continuity at the two remaining points.

# Lemma 2: factorial outgoing traces extend across the inner sphere

## statement

Fix any finite collection of azimuthal orders. Suppose an outgoing
spherical series uses their standard associated-Legendre harmonics and
its radial coefficients c_l satisfy |c_l h_l(a)|<=C B^l/l!. It converges
with every spatial derivative on every compact annulus 0<r0<=r<=R.
It therefore defines an actual smooth Helmholtz field on r>0, including
a neighborhood on both sides of r=a. It is outgoing for r>=a.

This applies to s1 and s2 in the input hypotheses. Their possible
singularity at the origin is harmless for the small displaced obstacles.

## proof

Use the explicit normalization

    h_l(r)=(-i)^(l+1)e^(ir)/r
             sum_(m=0)^l (l+m)!/[m!(l-m)!]*(i/(2r))^m.

Its modulus satisfies the elementary bounds from staged `PROOF.md`,
Lemma 2 (also derivable by multiplying this finite sum by its conjugate):

    (2l-1)!!/r^(l+1)<=|h_l(r)|
       <=(2l-1)!!/r^(l+1) exp(r^2/(l+1)).              (G8)

In particular, uniformly on the indicated real annulus,

    |h_l(r)|/|h_l(a)|
       <=(a/r0)^(l+1) exp(R^2/(l+1)).                 (G9)

The finitely many l=0 terms can be treated separately. Repeatedly use
h_l'=l h_l/r-h_(l+1). After any fixed number d of radial derivatives,
the result is a finite sum of h_(l+j), j<=d, multiplied by inverse powers
of r and polynomials in l. Inequality (G8) bounds
(2l+2j-1)!!/(2l-1)!! by a polynomial in l for fixed j. Thus radial
derivatives in (G9) add only a fixed polynomial factor in l.

Angular differentiation is also harmless here. For fixed m>=0,
rho^m exp(plus/minus im phi)P_l^(m)(t) is
(omega_1 plus/minus i omega_2)^m P_l^(m)(omega_3), a polynomial on S2.
The Legendre recurrence bounds the sum of absolute monomial coefficients
of P_l by 3^l: if b_l is that sum, b_(l+1)<=2b_l+b_(l-1), starting
with b0=b1=1. Any fixed number of differentiations adds a polynomial
factor in l. These estimates also control derivatives in any fixed
finite smooth coordinate atlas on S2. Consequently every differentiated
term is bounded by

    C_d (1+l)^N [3B max(1,a/r0)]^l/l!,                 (G10)

for fixed constants depending on the derivative order and annulus.
This is summable by the ratio test. Uniform termwise differentiation
proves smoothness and the Helmholtz equation throughout r>0.

For completeness, the positive polynomial identity for |r h_l(r)|^2
gives r|h_l(r)|<=a|h_l(a)| for r>=a. The derivative recurrence and (G8)
also give a polynomial-in-l bound for r|h_l'-i h_l| by |h_l(a)| on that
whole exterior. Each fixed-l term has Sommerfeld remainder tending to
zero, directly from the finite formula. The factorial trace bound permits
dominated summation, including angular derivatives. Hence the constructed
field is actually outgoing, not only a formal sum of outgoing modes.

The regular field J also converges with every derivative on every bounded
set. Indeed |s_l|<=C B^l, while the regular j_l series has denominator
(2l+1)!! and numerator bounded by a fixed exponential to degree l there.
The origin is removable because r^l R_l exp(i phi) is a homogeneous
harmonic polynomial and j_l(r)/r^l has a power series in r^2 converging
everywhere. The same observations apply to U0 and p.

# Lemma 3: a genuine approximate family with residual O(epsilon^3)

## statement

Define, for i=a,b,

    R_(epsilon,i)(omega)=r_i+epsilon H_i(omega)
                                      +epsilon^2 K_i(omega)/2,
    U_app,epsilon=I_epsilon+epsilon s1+epsilon^2 s2/2
       =U0+epsilon W+epsilon^2 Z/2-epsilon^3 J/2.       (APP)

For sufficiently small real |epsilon| these are two distinct, nested,
smooth radial boundaries of bounded open sets with connected exteriors.
The same actual Helmholtz field U_app,epsilon is defined throughout the
exterior of the inner boundary, and its scattered part is outgoing.
For every nonnegative integer m there are constants C_m,epsilon_0>0
such that the pulled-back traces obey

    ||U_app,epsilon(R_(epsilon,i)(omega),omega)||_(C^m(S2))
                       <=C_m |epsilon|^3              (RES)

for i=a,b and |epsilon|<=epsilon_0.

## proof

The sphere is compact, so H_i,K_i and all their angular derivatives are
bounded. Shrink epsilon_0 so R_(epsilon,a)>a/2 and
R_(epsilon,b)-R_(epsilon,a)>(b-a)/2. Positive smooth radial graphs are
smooth embeddings of S2: the radial component of their differential
retains the nonzero radius times each angular tangent vector. They bound
star-shaped open sets, and the set outside each graph is connected by
radial paths and a sufficiently large sphere. The sets are distinct and
nested by the displayed gap. Physical radii are R_(epsilon,i)/k in the
frame fixed above, without changing the prescribed k,d.

Lemma 2 defines U_app,epsilon on a fixed neighborhood of both moving
walls. Thus (APP) is an actual smooth function of (epsilon,omega), rather
than an evaluation of exterior boundary data outside their domain.
Let f_i(epsilon,omega) be its pulled-back trace. At epsilon=0,

    f_i(0)=0,
    f_i'(0)=W+A_i q H_i=0,
    f_i''(0)=Z+2H_i W'+H_i^2 j1''q+A_i q K_i=0.

Taylor's integral remainder is an identity in each C^m(S2):

    f_i(epsilon)=epsilon^3/2
                  integral_0^1 (1-tau)^2 f_i'''(tau epsilon) d tau.

The C^m norm of the integrand is bounded on a common compact parameter
interval, by Lemma 2, the polynomial formula (APP), and smooth composition.
This proves (RES), including the poles and every angular derivative.

The Helmholtz and outgoing assertions follow termwise from (APP) and
Lemma 2. The common scattered field has one common far field as an
auxiliary field, but its boundary traces are only (RES). It is therefore
not asserted to be either obstacle's physical zero-Dirichlet solution.

# Lemma 4: the full third-order real-wall equation for this path

## statement

Suppose the selected second jet extends to a third-order common field
and real wall jet with

    U_epsilon=U0+epsilon W+epsilon^2 Z/2+epsilon^3 T/6+o(epsilon^3),
    R_(epsilon,i)=r_i+epsilon H_i+epsilon^2 K_i/2
                                  +epsilon^3 M_i/6+o(epsilon^3).

The fixed incident path (IP) requires

    T=-3J+s3,  with s3 outgoing.                       (TINC)

At either sphere put

    Q=3H Z'+3K F'+3H^2 F'',  B=T+Q.                   (Q3)

Then the third real wall condition is that B/q be smooth and real, and
the required third height is

    M= -B/(Aq)+3K+6HK/r-6H^2/r+(1-8/r^2)H^3.         (M3)

For a third field restricted to the forced modes -2,-1,0,1,2,3,4,
write t_m for its azimuthal amplitudes. With beta,kappa from (K),
U2=u'', V2=v'', the amplitudes of Q are explicitly

    Q_-2=3[h z_-1'+beta U+h^2 U2],
    Q_-1=6hU,
    Q0=3[h z1'+conjugate(h)z_-1'+kappa U+beta V
                                      +2|h|^2 U2+h^2 V2],
    Q1=6[conjugate(h)U+hV],
    Q2=3[h z3'+conjugate(h)z1'+conjugate(beta)U+kappa V
                                      +conjugate(h)^2 U2+2|h|^2 V2],
    Q3=6conjugate(h)V,
    Q4=3[conjugate(h)z3'+conjugate(beta)V+conjugate(h)^2 V2].       (QC)

The complete phase equations, with pole conditions retained, are

    t4-conjugate(t_-2)=conjugate(Q_-2)-Q4,
    t3-conjugate(t_-1)=6conjugate(h)(conjugate(U)-V),
    t2-conjugate(t0)=conjugate(Q0)-Q2,
    Im t1=3g.                                          (CUBIC)

Here every field amplitude has its standard smooth spherical behavior,
rho^|m| times a smooth t function, and the equalities are exact on the
whole closed interval. These conditions are sufficient for smooth real
division by q; they are not equations just on the punctured sphere.

## proof

Third differentiation of U_epsilon(R_(epsilon,i),omega)=0 gives

    T+3H Z'+3K W'+3H^2 W''+3HK j1''q+H^3 j1'''q+AqM=0.       (CHAIN3)

Substitute W'=F'-Aq, W''=F''-j1''q and (G0). All terms excluded from
B in (Q3) are q times real functions. Solving for M gives (M3), with
the displayed signs and factorial convention. Expanding the three products
in (Q3) gives (QC). In particular, K has odd modes precisely 2H;
HZ' and H^2F'' have only even azimuthal modes. This explains why the
three odd Q coefficients take their simpler forms.

For a finite azimuthal expansion B=sum B_m exp(im phi), reality of
B/q on rho>0 is equivalent to

    B_m=conjugate(B_(2-m)).                             (PAIR)

The pairs are (-2,4),(-1,3),(0,2), and the central real B1. Substitution
of (QC) and (G2) proves (CUBIC). Conversely, (CUBIC) proves (PAIR).

The polar conditions are substantive. Smoothness of the upper partner
forces B4=rho^4 times smooth, so (PAIR) forces the same extra rho^4
factor in B_-2. Division by rho then gives rho^3 for modes plus/minus 3
of B/q. Likewise B3=rho^3 forces B_-1=rho^3, giving rho^2 for modes
plus/minus 2 of the quotient. B2=rho^2 forces B0=rho^2, giving rho
for quotient modes plus/minus 1. Finally B1=rho times smooth and is
real. Each resulting amplitude is therefore precisely a smooth angular
polynomial factor (omega_1 plus/minus i omega_2)^j times a smooth
function of omega_3. There is no unresolved pole division in (M3).

In particular the even cubic pairs are concrete additional equations:
they cannot be dropped after solving the scalar or the (-1,3) pair.

# Lemma 5: the original scalar tail condition returns at cubic order

## statement

For the fixed path (IP) and the selected first and second jets, the scalar
m=1 outgoing part of s3 must have coefficients

    alpha_l=3r_l+6i s_l,  l>=2,                        (A3)

and Re alpha_1=3r_1 with Im alpha_1 free. Its existence as a smooth
outgoing scalar field down to r=a is equivalent to

    for every N>=0,
    sum_(l>=2)(1+l)^N |h_l(a)|
      *|y_l(a)g_(b,l)-y_l(b)g_(a,l)|/|Delta_l|<infinity.       (QTAIL)

The cubic (-1,3) pair alone is solved by t_-1=3z_-1 and t3=3z3.
The even cubic pairs remain to be solved separately. No conclusion
that (QTAIL) is true or false for the actual source is made here.

## proof

By (TINC), t1=-3J1+sum alpha_l h_l R_l. Since s_l is real,
Im J1=sum s_l j_l R_l. The last equation of (CUBIC) therefore reads
at both radii

    y_l Re alpha_l+j_l Im alpha_l
                   =3g_(i,l)+3s_l j_l
                   =3r_l y_l+6s_l j_l.                (SC3)

For l>=2 the determinant is Delta_l!=0, so (SC3) has the unique solution
(A3). At l=1, j1(a)=j1(b)=0 and the compatibility already assumed in
the inputs is simply multiplied by three. It fixes Re alpha_1=3r_1;
there is no division by the zero degree-one determinant.

The r_l trace is factorially decreasing. Because r_l and s_l are real,
|alpha_l|=(9r_l^2+36s_l^2)^(1/2). Hence the rapid weighted summability
of alpha_l h_l(a) is equivalent to that of s_l h_l(a), which is exactly
(QTAIL) by (G3). For this fixed azimuthal order, smoothness of spherical
traces is equivalent to rapid coefficient decay: necessity follows by
repeated integration by parts with the spherical Laplacian, using its
eigenvalue l(l+1) and the polynomial normalization of R_l; sufficiency
follows by termwise differentiation and polynomial derivative bounds.
The outgoing radial series of a rapid trace converges smoothly down to
a by the exterior Hankel estimates used in Lemma 2. This establishes
the asserted equivalence for the scalar block. It does not assert inward
extension of a merely rapid cubic trace, nor solution of the even blocks.

The noncentral odd equation in (CUBIC) is three times (G5), so the stated
choice t_-1=3z_-1, t3=3z3 proves that pair with genuine outgoing fields.

# Corollary: a further explicit path change repairs the odd cubic block

Replacing (IP) by

    I_hat,epsilon=I_epsilon+epsilon^3(1-epsilon)J       (IP2)

preserves I_hat,0=U0, I_hat,1=p and both its first and second derivatives
at zero, but changes the third derivative to +3J. One may then choose
T_odd=3Z, whose outgoing part is 3s2 and whose incoming part is exactly
3J. Indeed (CUBIC)'s three odd equations are then three times the
second-order equations. This changes the path again. This observation
alone leaves both even cubic pairs open. The next lemma uses the extra
all-degree inverse hypotheses to solve those pairs as well. No iteration
theorem or endpoint assertion follows from the odd-block observation.

# Lemma 6: a complete cubic jet on the explicitly changed path (IP2)

## statement

Under input hypothesis 4 as well as hypotheses 1--3, there is an outgoing
field E with azimuthal modes -2,0,2,4 such that

    T=3Z+E,
    s3=3s2+E,
    T=3J+s3                                             (NEW3)

and the real smooth height M given by (M3) satisfy the full third wall
equation on both seed spheres. The new scattered field s3 extends
smoothly through r=a. Set

    R_hat,(epsilon,i)=r_i+epsilon H_i+epsilon^2 K_i/2
                                             +epsilon^3 M_i/6,
    U_hat,app,epsilon=I_hat,epsilon+epsilon s1
                              +epsilon^2 s2/2+epsilon^3 s3/6
        =U0+epsilon W+epsilon^2 Z/2+epsilon^3 T/6-epsilon^4 J.    (APP3)

For sufficiently small |epsilon| the two walls are distinct, nested,
real smooth boundaries with connected exteriors, and for every m

    ||U_hat,app,epsilon(R_hat,(epsilon,i),omega)||_(C^m(S2))
                                   <=C_m |epsilon|^4.        (RES3)

This is a complete third jet and an actual approximate family for (IP2).
It is not a third jet for (IP), nor an exact nonzero-epsilon zero-wall pair.

## proof

The formulas (QC) depend only on the already constructed H,K,F,Z, so
their even parts are fixed before choosing T. Choose E's amplitudes to solve

    E4-conjugate(E_-2)=conjugate(Q_-2)-Q4,
    E2-conjugate(E0)=conjugate(Q0)-Q2.                   (EVEN3)

We check the input class for the two inverse statements rather than assume
it from smoothness. A factorial trace series in rho^m P_l^(m) has its
normalized amplitude entire in t and bounded by C exp(B|t|): the monomial
bound used in Lemma 2, followed by the factorial sum, proves this, absorbing
fixed polynomial factors in an enlarged B. This remains true for every
fixed radial derivative at a,b by the radial recurrence. Complex conjugation
on real t means conjugating Taylor coefficients, preserving that property.

The normalized height h/rho is entire of finite exponential type by (G1).
In (K), beta/rho^2 can be read from -conjugate(B3)/(A rho^3) using (G7),
so it too is an entire finite-exponential-type function; kappa has the same
property directly from its formula. Products and polynomial factors preserve
this property. The explicit list (QC) now shows that
conjugate(Q0)-Q2 is an entire finite-exponential-type function of t, while
[conjugate(Q_-2)-Q4]/rho^2 is such a function. In particular Q_-2 contains
rho^2 and Q4 contains rho^4; no division was made by a nonvanishing
assumption at the poles.

For clarity, these entire bounds imply the needed factorial coefficients.
If A(t) is entire of finite exponential type and m=0 or 2, take an m-fold
entire antiderivative B with the same property after enlarging constants.
Cauchy's estimate on a circle of radius l/max(1,T) bounds B^(l) on [-1,1]
by C K^l, using l!<=l^l. Rodrigues' formula and l integrations by parts
then give a Legendre coefficient bound C(2l+1)K^l/(2^l l!). Differentiating
the convergent Legendre series m times shows that the coefficients of
rho^m A(t) in rho^m P_l^(m) have a factorial bound. The possible integration
polynomial of degree below m disappears on differentiating.

Thus (EVEN3)'s second pair is in the m=0 inverse's input class and its
first pair is in the m=2 inverse's input class. Hypothesis 4 gives the
actual outgoing E with factorial traces. Lemma 2 extends E across r=a.
Its absence from odd azimuthal modes means (NEW3) retains the already
proved odd cubic equations. The even equations hold by (EVEN3), and
Lemma 4 proves smooth real polar division and hence the third height M.

As a useful algebraic check, the even-azimuthal part of this M is

    M_even=6K_even=6(K-2H).                            (MEVEN)

Indeed B_odd=3Z+6HF'=3[Z+2HF'], so from (G6)
B_odd/q=-3A(K-2H)-3j1''H^2. Substitute this in (M3), take the even
part, and use K_odd=2H: the three H^2/r contributions cancel. The remaining
terms are 6K_even. M has modes only -3,-2,-1,0,1,2,3.

The incidence in (APP3) is exactly (IP2), since its added polynomial has
coefficient -J at epsilon^4. All fields extend on a common annulus by
Lemma 2. The arguments of Lemma 3 therefore apply one order higher:
the zeroth through third derivatives of the trace vanish, and the fourth
derivative is bounded in every C^m. Taylor's integral remainder proves
(RES3). Compactness and the fixed sphere gap preserve admissibility and
distinctness for small |epsilon| just as before.

# Lemma 7: the next equation is fourth order with incoming derivative -24J

## statement

Fix precisely the changed path (IP2), the complete cubic jet in Lemma 6,
and use the derivative convention

    U_epsilon=U0+epsilon W+epsilon^2 Z/2+epsilon^3 T/6
                                         +epsilon^4 Y/24+o(epsilon^4),
    R_(epsilon,i)=r_i+epsilon H_i+epsilon^2 K_i/2+epsilon^3 M_i/6
                                         +epsilon^4 N_i/24+o(epsilon^4).

The incident derivative is I_hat''''(0)=-24J, so Y=-24J+s4 with s4
outgoing. At each wall define

    Q4star=4H T'+6K Z'+6H^2 Z''+4M F'
                                      +12HK F''+4H^3 F''',
    B4star=Y+Q4star.                                   (FOUR)

The next equation is smooth real division of B4star by q. More explicitly,
the necessary and sufficient fourth-height formula is

    N= -B4star/(Aq)+4M+12HK j1''/A+4H^3 j1'''/A
          -(4HM+3K^2)j1''/A-6H^2K j1'''/A-H^4 j1''''/A,       (HEIGHT4)

where all radial j1 derivatives are evaluated at the corresponding root,
and j1''''/A=4/r-40/r^3. In the forced modes -3 through 5 the complete
conditions are, with b_m the amplitudes of B4star,

    b5=conjugate(b_-3), b4=conjugate(b_-2),
    b3=conjugate(b_-1), b2=conjugate(b0), Im b1=0.       (PAIR4)

Each amplitude retains its standard smooth spherical factor. These
pairings enforce, respectively, the extra polar factors rho^5,rho^4,
rho^3,rho^2 in the lower partners. In particular no pole can be discarded
from the fourth-order problem.

## proof

Direct fourth differentiation of the boundary composition gives

    Y+4H T'+6K Z'+6H^2 Z''+4M W'+12HK W''+4H^3 W'''
       +(4HM+3K^2)j1''q+6H^2K j1'''q+H^4j1''''q+AqN=0.

Substituting W=F-U0 and isolating the real q multiples gives (FOUR)
and (HEIGHT4). Differentiating the radial ODE twice, or differentiating
the identity used for j1''' in (G0), gives j1''''/A=4/r-40/r^3 at a root.
The path (IP2) is
U0+epsilon(p-U0)+epsilon^2 J/2+epsilon^3 J/2-epsilon^4 J,
which proves the incoming derivative -24J without an unspecified path jet.

The support of H,K,Z,T,M in azimuthal modes, including (MEVEN), puts
Q4star in modes -3 through 5. Applying the same reality identity (PAIR)
gives (PAIR4). The upper partner's standard smooth factor gives precisely
the extra factor required in each lower partner; after division by rho
the quotient has orders -4 through 4 with their required rho^|order|
factors. This proves smooth pole removal if the full paired outgoing
equations can be solved. No fourth-order solvability is claimed here.

# Scoped theorem: second and third jets on two explicit incident paths

## statement

Under the explicit all-degree first-derivative, scalar-repair, and M13
factorial hypotheses stated above, the incident path (IP) admits the
real smooth second wall jet (G1),(K) on both seed spheres. The outgoing
first and second fields extend smoothly across the inner sphere and
produce the actual approximate family (APP), with residual (RES) in
every C^m(S2) norm. Any third jet extending these selected data along
this same fixed path must satisfy the complete equations (CUBIC),
including their polar divisibility conditions; in particular its scalar
outgoing coefficients are exactly (A3), so its scalar solvability is
equivalent to the original (QTAIL).

Under the additional all-degree pair inverse hypothesis 4, the explicitly
changed path (IP2) admits the complete real smooth cubic jet (NEW3),(M3)
and the actual approximate family (APP3), with boundary residual (RES3)
in every C^m norm. Any fourth jet along that same path must satisfy
(FOUR),(PAIR4), with Y=-24J+s4 and s4 outgoing. Existence of that fourth
jet is not part of this statement.

## proof

Apply Lemmas 1--3 for the second jet and actual approximate family, and
Lemmas 4--5 for the necessary cubic equations and scalar equivalence.
All factors of 2 and 6 refer to derivatives in the epsilon^2/2 and
epsilon^3/6 convention. The transformations to physical coordinates
only divide dimensionless radii and wall heights by the prescribed k;
the incident endpoint remains exp(i k x dot d) with coefficient one.

With the additional all-degree pair inverses in hypothesis 4, Lemma 6
establishes the separate complete cubic result (NEW3),(RES3) for (IP2).
Its next compatibility condition is the specific fourth equation in
Lemma 7, with the incoming term -24J fixed by that path.

# Scope, first unsupported arrow, and reproducibility

For the original fixed path (IP), Lemma 5 identifies its unresolved scalar
cubic condition exactly as (QTAIL). The continued route in Lemma 6 uses
the explicitly different path (IP2). Its one first unsupported arrow is:

    There exists a smooth outgoing s4 such that Y=-24J+s4 makes
    (Y+Q4star)/q smooth and real on both walls, as required by (PAIR4).

This is missing evidence, not a proved false assertion. The next required
work is fourth-order compatibility for the actual sources, including its
scalar tail and any low-degree equations. Even a positive answer would
still require higher compatibility, exact integration, and an endpoint
argument. Neither this selected path nor this selected jet is a
reduction of arbitrary original smooth obstacle pairs. Other choices of
first derivative, other second-order azimuthal sectors, other paths, or
other seeds have not been excluded. An exact local family with the
auxiliary incidence would still not settle the fixed-plane target until
the prescribed endpoint is reached with admissible distinct obstacles.

Reproduce the algebra by substituting (K) into (G6), expanding the
composition through degree three to obtain (CHAIN3), and multiplying
the finite azimuthal products in (Q3) to obtain (QC). All analytic
summations are controlled explicitly by (G8)--(G10). The root's source
and exact logs must be used for the separate M13 input; this file does
not duplicate or certify that finite computation. No executable was
produced by this helper and no verifier was run.

Two public theorem-retrieval calls were made for radial extension and
third boundary derivatives. Their returned results concerned different
equations or settings and are not dependencies. NIST DLMF sections
[10.49](https://dlmf.nist.gov/10.49) and
[10.51](https://dlmf.nist.gov/10.51) were consulted for normalization
background only; the used radial formulas are explicitly given locally.
No external paper theorem is imported by this file. Memory entries tagged
`helper_quadratic_geometry` preserve the assessment, equations, source
scope, and failed inference. The root controls final hashes and review.

Terminal verdict: CHECKPOINT.

---

# The exact next scalar arrow on the fixed cubic-repaired path

RH_MODE=RETHLAS_ONLY. This is an author derivation using PROOF.md and
GEOMETRY.md, not a separate verifier result. It does not decide the source's
tail condition or assert nonlinear existence.

# Definitions

Fix precisely

    I3(eps)=(1-eps)U0+eps p+eps² J/2+eps³ J/2-eps⁴ J,

and the complete H,K,M,W,Z,T constructed in the two preceding proof files.
This path has coefficient-one p at eps=1. At either root sphere write

    Q4=4H T'+6K Z'+6H² Z''+4M F'+12HK F''+4H³ F'''.      (Q4)

An azimuthal subscript denotes the amplitude multiplying exp(i m phi),
and all primes are dimensionless radial derivatives taken before restriction.
Define the real scalar source

    f_r(t)=24 Im J1(r,t)-Im (Q4)_1(r,t)
          =sum_{l>=1} f_(r,l) R_l(t).                   (F4)

The original r_l,s_l,J are those in PROOF Lemma 5; do not confuse them
with the new fourth-order coefficients below. Put, for l>=2,

    D_l=y_l(a)j_l(b)-y_l(b)j_l(a),
    u_l=[f_(a,l)j_l(b)-f_(b,l)j_l(a)]/D_l,
    v_l=[y_l(a)f_(b,l)-y_l(b)f_(a,l)]/D_l.              (UV4)

# Lemma 1: the actual fourth source is factorial and its resonance is automatic

## statement

The coefficients f_(r,l) are factorial and

    b² A_b f_(b,1)=a² A_a f_(a,1).                     (COMP4)

The assertion concerns the actual infinite H,K,M,W,Z,T, not finite
approximations of their products.

## proof

All outgoing fields through T have factorial traces and all fixed radial
derivatives share that property. Their azimuthal amplitudes divided by the
standard factor rho^|m| are entire functions of t of finite exponential type.
The height formulas for H,K,M have the same property: use the upper
partner in each real phase pairing to remove an apparent polar divisor.
Products, conjugation of Taylor coefficients, and multiplication by a
polynomial preserve this class. Each monomial in (Q4) with azimuthal order
1 has total power of rho at least 1 and odd, so division by rho leaves
a polynomial power of 1-t² times such an entire function. J1/rho also
belongs to this class. The antiderivative/Rodrigues argument in PROOF
Lemma 4 now gives factorial coefficients in (F4).

To prove the compatibility without numerical residuals, use the actual
approximate field and graphs of GEOMETRY Lemma 6:

    Uapp=U0+eps W+eps² Z/2+eps³ T/6-eps⁴ J,
    R_(eps,r)=r+eps H+eps² K/2+eps³ M/6.

They are defined on both sides of each graph and solve Helmholtz for
every sufficiently small eps. Their boundary trace vanishes through
order three in every C^s. Fourth differentiation of the trace gives

    Uapp(R_(eps,r),omega)
       =eps⁴ [ -24J+Q4+q L_r ]/24+O_(C^s)(eps⁵),

where L_r is a real smooth function collecting the real multiples of q
from the composition formula; no fourth wall height is included here.
There is an O(eps⁵) remainder because all fixed fields extend across the
walls and all parameter expressions are smooth.

For each eps, on the shell between the two graphs, the current
Im(conjugate(Uapp) grad Uapp) has zero divergence. Thus its oriented
boundary flux is zero. On a radial graph, the outward normal derivative
times surface element has leading term sigma_r r² partial_r U0 dOmega
=sigma_r r² A_r q dOmega; all corrections are O(eps). Because the
Dirichlet trace is O(eps⁴), they do not affect the order-four flux.
Consequently its coefficient gives

    sum_r sigma_r r² A_r
       integral_S² Im(conjugate(-24J+Q4+q L_r) q) dOmega=0.

The q L_r term contributes zero. The azimuthal integral is
2pi integral rho f_r(t) dt, by (F4). Orthogonality of R_l and R1=rho
gives integral rho f_r=4f_(r,1)/3. This proves (COMP4) with the required
orientation. No outgoing inversion, nonzero scalar determinant at l=1,
or unexplained compatibility hypothesis was used.

# Lemma 2: every noncentral fourth-order pair is solvable

## statement

There are factorial-trace outgoing amplitudes z_-m,z_(m+2), for m=0,1,2,3,
satisfying the noncentral real-wall conditions for Y=-24J+s4:

    z_(m+2)-conjugate(z_-m)
                =conjugate((Q4)_(-m))-(Q4)_(m+2)       (C4m)

at both walls. They are unique in each paired sector with rapid traces.
All poles and low-degree equations in these paired blocks are included.

## proof

J has only azimuthal order 1, so it does not enter (C4m). Each right side
is rho^m times an entire finite-exponential-type function of t, by the
same product reasoning as Lemma 1. Its coefficients in R_l^(m) are
factorial. Apply PROOF Lemma 2 for m=0,1,2,3. The new m=3 block has
head degrees 5..129, exact inverse bound below 1.173 and the same uniform
tail estimate; its raw proof artifact is block_35_certificate.json.
The existing blocks cover m=0,1,2. Pairing makes the lower component
gain the rho^(m+2) factor of the upper one, so division by q has the
correct smooth factor rho^(m+1). This is the pole condition, not an
additional unchecked assertion. The reconstruction from infinity in
PROOF Lemma 2 also includes j=m,m+1 in each block.

# Proposition 3: a single scalar criterion for the fourth trace jet

## statement

There is a smooth outgoing s4 on r>=a for which the fourth-order trace
equations and smooth real fourth heights of GEOMETRY Lemma 7 hold if
and only if

    sum_{l>=2}(1+l)^N |h_l(a)|
       *|y_l(a)f_(b,l)-y_l(b)f_(a,l)|/|D_l|<infinity
                      for every integer N>=0.          (QTAIL4)

This is an equivalence for the fourth boundary Taylor equations with
smooth exterior coefficients. It does not by itself give an inward
Helmholtz extension of a merely rapid fourth trace, a nonlinear family,
or an eps=1 physical obstacle pair.

## proof

The central fourth-order equation is Im(s4)_1=f_r, because the entire
incident derivative is exactly -24J. The l>=2 coefficients of (s4)_1
are therefore u_l+i v_l by the same real two-by-two inversion as in
PROOF Lemma 5. The determinant is nonzero there. At degree one (COMP4)
is the exact compatibility, fixing Re coefficient=-a² A_a f_(a,1), with
free imaginary part, which may be set to zero.

The determinant estimate from PROOF Lemma 5 and factorial f imply
u_l h_l(a) is factorial and |v_l|<=C K^l. Since both u_l and v_l are real,
the coefficient norm has no cancellation; smooth outgoing scalar trace
is equivalent to rapid v_l h_l(a). This is precisely (QTAIL4).
Necessity follows by projecting any smooth fourth derivative onto m=1
and then onto R_l; adding other azimuthal sectors cannot change it.
If (QTAIL4) holds, the outgoing central series converges smoothly down
to a, and the four noncentral pairs supplied by Lemma 2 solve the full
phase equation. The explicit fourth-height formula and polar argument
in GEOMETRY Lemma 7 then give smooth real fourth heights. This proves
the stated trace-jet sufficiency and no more.

# Scope and the one active open arrow

The selected continued route now has exactly this first unresolved arrow:

    The actual source (F4), on the fixed path I3 and fixed cubic jet,
    satisfies (QTAIL4).

It has not been proved or refuted. The old QTAIL on the original affine
path, and on I2 at cubic order, is a different retained branch question.
No finite fourth-order computation is represented as deciding (QTAIL4).
An additional entire correction could again change the incident path;
that is not a solution of the equation on this fixed I3 and is not
claimed here. The original alternatives A and B remain unresolved.

Reproducibility: build the sources by (Q4),(F4) from the exact fields in
the previous two proof files, not from a truncated diagnostic. Reproduce
the four exact operator certificates with `certify_blocks.py 02`, `13`,
`24`, `35`. The flux proof is independent of those computations. No
external theorem is imported by this file and no verifier was invoked.

---

# Original target theorem (unresolved)

## statement

Fix the already specified real number k > 0 and direction d in S^2. Work in R^3.

An admissible obstacle is a bounded open set D with C-infinity boundary and connected exterior G_D = R^3 \ closure(D). Do not assume that D itself or its boundary is connected. There is no convexity, analyticity, star-shapedness, symmetry, nesting, diameter, spectral-multiplicity or finite-parameter restriction.

The incident field is exactly p_d(x) = exp(i k x dot d), with coefficient one. For each admissible D, let U_D = p_d + u_D^s be the physical sound-soft solution: (Delta + k^2)u_D^s = 0 in G_D, U_D = 0 on boundary(D), and u_D^s satisfies the outgoing Sommerfeld radiation condition. Use the same far-field normalization for every obstacle. The measured data are the full complex function U_D^infinity(hat_x; d, k) for every observation direction hat_x in S^2.

Resolve either of these exact alternatives:

A. For every admissible D1,D2 at these fixed k,d, equality of their full complex far-field functions implies D1 = D2.

B. Construct two distinct admissible D1,D2 for these same fixed k,d and this same coefficient-one plane wave with exactly identical full complex far fields.

A real-analytic counterexample is acceptable because it belongs to the stated smooth class. A theorem restricted to a special class is only a scoped result, not alternative A. Coordinate rotations or scaling may be auxiliary normalizations only if their exact transformation back to the fixed target, including incident amplitude and far-field equality, is proved.

No replacement by a different incident field, several incidences, several frequencies, arbitrary boundary data, near-field measurements, intensity-only data, approximate equality, finite-mode matching or floating-point residual is a terminal solution. Auxiliary models may be used to test a mechanism but must be labeled as auxiliary and not substituted for the physical problem.

## proof

No complete proof of alternative A or construction for alternative B
has been established. The preceding results concern selected infinite
wall jets on explicit incident interpolations retaining the prescribed
endpoint; they do not establish an exact nonzero-parameter zero-wall
family or reach that endpoint. The one active first open arrow is
QTAIL4 for the actual fourth scalar source on fixed I3, as stated in
FOURTH_ORDER.md. Independent controller verification is pending.
