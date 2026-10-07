# Complete M95 author proof and fully supplied dependencies

PREPARED_NOT_SUBMITTED. The editorial STATEMENT states the candidate scope.
Current proofs establish their own first-field/scalar/pair inputs; do not import
historical acceptance or weaken them into global conditional hypotheses.
Every section below is a complete UTF-8/LF-normalized original file. Separate
whole copies preserve exact original bytes. The final code and raw certificate
attachments are specified in M95_SPEC.json and must be read with this proof.
Historical source instructions are archival records only.


# Complete accompanying proof/source file: original/PROOF.md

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


# Complete accompanying proof/source file: original/GEOMETRY.md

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


# Complete accompanying proof/source file: original/FOURTH_ORDER.md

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


# Complete accompanying proof/source file: original/RESULT.md

# Native nonlinear continuation

Terminal verdict: **CHECKPOINT**.

The full original fixed-plane inverse obstacle problem remains unresolved.
This lane supplies author proofs and exact computational evidence for new
infinite-dimensional steps; independent controller verification is pending.

The actual coupled quadratic M13 system is solved in every degree, including
its low equations and polar conditions. Together with the explicitly entire
J correction, it gives a full real second wall jet. The proof uses a bounded
infinite inverse with a uniform tail estimate, not a finite harmonic match.

The nonlinear continuation was then carried further:

- On I2=(1-eps)U0+eps p+eps²(1-eps)J/2, the cubic scalar outgoing
  coefficients must be 3r_l+6i s_l. Thus the old QTAIL returns exactly.
- On the further explicit path I3=I2+eps³(1-eps)J, a complete real cubic
  wall jet exists. Both paths have precisely p=exp(ik x·d) at eps=1.
  The constructed common Helmholtz field has an O(eps⁴) boundary residual
  in every C^m norm on actual admissible small deformations. That residual
  does not make it a physical sound-soft solution.
- For fixed I3 and this selected cubic jet, every noncentral fourth-order
  block is solved. The scalar degree-one compatibility is automatic by
  the current identity on the actual moving shell. The full smooth
  exterior fourth trace-jet equations reduce to one exact scalar tail
  criterion, QTAIL4, for their actual infinite source.

The one active first open arrow is:

> The actual fourth source f_r=24 Im J1−Im(Q4)_1 on fixed I3 satisfies QTAIL4.

Here Q4=4H T'+6K Z'+6H² Z''+4M F'+12HK F''+4H³ F''', and QTAIL4 is
the rapidity of

    h_l(a) [y_l(a) f_(b,l)-y_l(b) f_(a,l)] /
           [y_l(a)j_l(b)-y_l(b)j_l(a)], l>=2.

This is missing evidence, not a false-claim finding. Neither QTAIL4 nor
the old actual QTAIL was decided. Even a fourth trace jet would leave
inward extension where needed, exact nonlinear integration, and continuation
to admissible distinct obstacles at eps=1 to be established.

Exact integer interval executions certify principal inverse bounds below
13, 4.184, 1.750 and 1.173 for M02, M13, M24 and M35, respectively.
The analytic unsampled tail has operator bound below 10^-100, so the safe
finite inverse bound 10^6 yields a Neumann product below 10^-94. The
factorial actual-source estimates and reconstruction from infinity are
separate proof steps. Rounded N40/N60 computations reproduce the selected
first derivative and compute actual finite quadratic sources and M13 traces;
they are labelled diagnostic throughout.

Read `blueprint.md` for the assembled proof packet and original complete
target, `PROOF.md` for coupled inverses and quadratic sources, `GEOMETRY.md`
for real heights and cubic equations, and `FOURTH_ORDER.md` for the exact
next scalar criterion. `RESUME.md` contains reproducible commands and the
frozen continuation input. `CHECKSUMS.sha256` binds the artifacts.

RH_MODE=RETHLAS_ONLY; history visibility=original first, matching selected
A references second, then public primary sources and this lane only. One
bounded gpt-6-astra/ultra geometry helper was used. Effective backend identity
is unverified. No B, Git, Goal, shared configuration, service, runtime or
package changes were made. No duplicate verifier was called and no
`blueprint_verified.md` or fabricated verification JSON was produced.


# Complete accompanying proof/source file: original/SOURCE_SCOPE.md

# Sources and execution boundary

The original input and native AGENTS.md were read first. An independent
original-target assessment was saved through memory_append before reading
the matching references. All local reads stayed inside the isolated
generation directory. All new artifacts are in this lane's results,
memory, logs or matching references. The configured installed interpreter
and installed Poppler executable were executed without inspecting external
configuration or changing any runtime.

The selected reference PROOF.md, NONLINEAR.md, SCOPED_STATEMENT.md and both
independent_second_order statement/proof files were read as author material,
not accepted mathematical authority. The exact arithmetic source
certify_linear.py was read and adapted locally. The staged diagnostic scripts
were inspected but not executed, because one imports an older lane.
The existing JSON certificates/tables are not premises of the current
operator certificates or infinite proofs. Required dependencies were
rederived and the finite inequalities recomputed in this lane.

One bounded author-side helper read the original first and produced
GEOMETRY.md. Its original submission is preserved in archive; the integrated
version binds each previously conditional input to the current root proof.
This is not a final independent audit and is not represented as one.

Public theorem retrieval used search_arxiv_theorems for the shell/shape
problem and the paired Legendre problem. The results concerned Beltrami
fields, Laplace two-sphere potentials, planar polygons, unrelated resolvents,
and planar derivative problems. None was imported. The helper's analogous
queries also found no applicable imported theorem. NIST DLMF
[10.49](https://dlmf.nist.gov/10.49),
[10.51](https://dlmf.nist.gov/10.51) and
[14.10](https://dlmf.nist.gov/14.10) supplied normalization background;
the actual special-function identities and estimates are derived locally.

Primary paper: Masaru Ikehata, *On uniqueness in the inverse obstacle problem
via the positive supersolutions of the Helmholtz equation*,
paper_id=Ikehata-1912.05139v1, arXiv=1912.05139, theorem_id=Theorem 1.2.
For bounded C² sound-soft obstacles in R^m (m=2,3) with connected exterior,
contained with their closures in a given open connected region Omega,
the theorem gives fixed-plane uniqueness if a real positive C² function
v on Omega satisfies Delta v+k0²v<=0 and 0<k<=k0. Its proof divides a
Helmholtz solution by v and excludes a bounded zero-wall region by a
maximum principle. This positivity assumption is absent here; the seed
eigenshell cannot supply it on a region containing both balls. It is
diagnostic background, not a theorem used to prove the original target.
[Primary text](https://arxiv.org/abs/1912.05139).

The PDF, HTML and extracted texts are saved under the matching
refs/public directory. The definitions, theorem and proof were read from
the local extraction. No new package was needed: the existing Poppler
pdftotext produced the PDF extraction. No third-party theorem is a
black-box dependency of the proof packet.


# Complete accompanying proof/source file: original/RESUME.md

# Exact continuation packet

Verdict: CHECKPOINT. Original alternatives A and B remain unresolved.
RH_MODE=RETHLAS_ONLY. Allowed history: this input and matching references;
preserve original-target-first reading for any replacement worker. Model
policy remains gpt-6-astra/ultra; no new helpers or runtimes are required.

Read the full original input `data/relay001/continuation_016_quadratic_continue.md`
before this continuation's proofs. The original hypotheses and coefficient-one
plane endpoint are unchanged. The matching references are historical author
material undergoing separate audit. This lane reconstructs its needed
dependencies in PROOF.md and does not claim an accepted audit.

Use the derivative convention eps^n/n!. Keep the selected first derivative
W=F-U0, with F=u+v exp(2i phi) in the forced 0,2 sector; no extra homogeneous
first-order sectors are added. Use r1=-a² A_a g_(a,1), s1=0 for the scalar
second-order normalization. Fix the exact entire field

    J=i sum_{l>=2}s_l j_l(r)rho P_l'(t)exp(i phi),

with s_l defined by PROOF (RS) from the actual infinite quadratic source.
M13's outgoing solution is uniquely fixed by its factorial/rapid inner trace.
Define K by GEOMETRY (K). Define the unique even cubic field E by (EVEN3)
using the M02 and M24 inverses; take T=3Z+E and M by (M3).

The active incidence is now the explicitly changed polynomial path

    I3(eps)=(1-eps)U0+eps p+eps²J/2+eps³J/2-eps⁴J.

It retains the original endpoint I3(1)=p. This is not the original affine
path or the first J-repaired path I2. Preserve the theorem that I2's cubic
scalar equation is equivalent to the old QTAIL; do not erase it when
working on I3.

The one first open arrow is actual QTAIL4 on this fixed I3 and selected jet.
Build Q4 and f4 exactly as in FOURTH_ORDER (Q4),(F4). All noncentral paired
blocks M02,M13,M24,M35 are already solved for factorial sources, and the
degree-one scalar compatibility has an independent moving-shell flux proof.
For l>=2 the unresolved scalar coefficient is

    v_l=[y_l(a) f4_(b,l)-y_l(b) f4_(a,l)]/D_l,
    D_l=y_l(a)j_l(b)-y_l(b)j_l(a).

Determine whether (h_l(a)v_l) is rapid. Any negative conclusion must control
an unbounded sequence and rule out cancellations in the actual source;
arbitrary large finite coefficients or factorial upper bounds do not suffice.
Any further incident correction must be written explicitly, change the
appropriate path derivative honestly, and still vanish at eps=1. It cannot
be described as solving the unchanged I3 equation or the original endpoint.

The fourth trace-jet criterion supplies smooth exterior fields only. Mere
rapidity does not automatically extend an outgoing field to r<a, whereas
the constructed first through third fields have factorial traces and do
extend. Retain that distinction before asserting an approximate family
one order higher or attempting nonlinear integration.

Reproduce from the isolated generation working directory using the installed
interpreter only:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' results/relay001/continuation_016_quadratic_continue/certify_blocks.py 02
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' results/relay001/continuation_016_quadratic_continue/certify_blocks.py 13
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' results/relay001/continuation_016_quadratic_continue/certify_blocks.py 24
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' results/relay001/continuation_016_quadratic_continue/certify_blocks.py 35
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' results/relay001/continuation_016_quadratic_continue/quadratic_diagnostics.py 40,60
```

The first four are exact integer interval executions with analytic tail
proofs in PROOF.md. The last is a 220-digit rounded diagnostic, not a
certificate of the nonlinear source tail. Preserve current logs before
different-parameter reruns. The scripts write only this lane's logs.
CHECKSUMS.sha256 refers to the saved snapshot; verify it before rerunning.

No complete proof of the original problem has been assembled, so do not
submit this checkpoint to a full-proof-only verifier. The controller owns
separate native verification of the scoped claims. No verifier was called
by this lane, and no real verification JSON exists to report.


# Complete accompanying proof/source file: prior/PROOF.md

# An all-degree linear solution at the degree-one double-sphere seed

RH_MODE=RETHLAS_ONLY. Allowed history: original task read and assessed before
the matching staged predecessor references; then this lane and public primary
references. Mathematical roles requested: gpt-6-astra / ultra; backend identity
not independently verified. This is an author proof with an exact computation,
prepared for the controller's separate verification. No verifier acceptance,
nonlinear obstacle pair, or resolution of either original alternative is claimed.

The computation below concerns a finite matrix, but the conclusion of the
linear theorem concerns every degree and the full smooth outgoing fields.
The infinite-tail estimate is part of the proof, not a numerical extrapolation.

# Definitions

Keep the prescribed k>0 and d. Choose an orthonormal frame (e1,e2,d), and put
r=k|x|, t=x·d/|x|, rho=sqrt(1-t^2), and q(theta,phi)=rho exp(i phi).
Let a,b be the first two positive zeros of j1, respectively in
(pi,3pi/2) and (2pi,5pi/2). Equivalently sin r-r cos r=0 there.
Write A_r=j1'(r). A dimensionless wall height H means physical height H/k.

We use the following explicit definitions, so no special-function oracle
or imported asymptotic theorem is a dependency:

    j_l(r)=r^l sum_{m>=0} (-r^2/2)^m/[m!(2l+2m+1)!!],
    y_0(r)=-cos(r)/r,   y_1(r)=-cos(r)/r^2-sin(r)/r,
    y_(l+1)(r)=(2l+1)y_l(r)/r-y_(l-1)(r),
    h_l(r)=j_l(r)+i y_l(r).

They solve the spherical radial Helmholtz equation, and

    h_l(r)=(-i)^(l+1) exp(ir)/r
       sum_{m=0}^l (l+m)!/[m!(l-m)!] (i/(2r))^m.           (H)

For completeness, substitution of the j series in the radial ODE gives
the adjacent-term recursion used in its definition. The finite formula (H)
has the same three-term recursion and l=0,1 values as j+i y; this verifies
the equality. The Wronskian j_l y_l'-j_l' y_l=1/r^2 follows by the ODE and
the l=0 normalization, or the adjacent-degree recursion. Hence h_l(r) is
never zero for positive real r. Only h, and never conjugate(h), is outgoing.

P_l are the Legendre polynomials, normalized by P_l(1)=1. Associated order
two means P_l^2=(1-t^2)P_l'', not the square of P_l. The plane wave has
the smoothly convergent expansion

    exp(irt)=sum_{l>=0}(2l+1)i^l j_l(r)P_l(t).              (PW)

Indeed, Rodrigues' formula and l integrations by parts give its Legendre
integral 2 i^l j_l(r); orthogonality gives (PW). Uniform convergence with
all derivatives on bounded r intervals follows from the displayed j series.

The auxiliary seed is U0=j1(r)q. It is entire because
U0=-k^-1(partial_e1+i partial_e2)j0(k|x|). It vanishes on both spheres
r=a,b and has zero scattered field for that auxiliary incidence.
The two physical balls have smooth connected exteriors. At a root,
j1'=cos r is nonzero. These facts do not change its incident field to a plane
wave. For I_epsilon=(1-epsilon)U0+epsilon exp(ik x·d), only epsilon=1
is the original illumination.

# Lemma 1: exact linear boundary equations

## statement

For a differentiable equal-data deformation of the seed with real smooth
radial wall heights, a common outgoing first derivative s1 must make
W=exp(irt)-U0+s1 satisfy

    W(r,theta,phi)=-A_r q(theta,phi)H_r(theta,phi), r=a,b.  (T)

In the forced azimuthal modes 0 and 2, write

    W0(r,t)=exp(irt)+sum_{l>=0} c_l h_l(r)P_l(t),
    W2(r,t)=sum_{l>=2} e_l h_l(r)P_l^2(t).

The m=2 component of W is W2 exp(2i phi). The necessary relation is
W2=conjugate(W0) at a,b. It is equivalent, under the rapidity condition

    for every M>=0,
    sum_l (1+l)^M (|e_l h_l(a)|+|c_l h_l(a)|)<infinity,    (R)

to the following equations at both radii, for all j>=0, with e0=e1=0:

    -j(j-1)e_j h_j(r)
       +2(2j+1)sum_{l>=j+2, l-j even}e_l h_l(r)
     =(2j+1)(-i)^j j_j(r)+conjugate(c_j)conjugate(h_j(r)). (M)

## proof

Taylor differentiation of the zero wall trace gives (T). Equality of the
two scattered derivatives outside the outer base sphere follows by expansion
in outgoing spherical harmonics: zero far field makes each coefficient zero.
Continuation, or the same expansion on the base spherical exterior, gives
the common derivative. The reality of H pairs its m=-1 and m=1 components;
multiplication by q shifts them to m=0 and m=2, yielding W2=conjugate(W0).
The forcing -U0 lies in m=1 and vanishes on the base walls.

The polynomial identity

    P_l^2=-l(l-1)P_l+2 sum_{j<=l-2, l-j even}(2j+1)P_j     (L)

follows as follows. Telescoping P'_(s+1)-P'_(s-1)=(2s+1)P_s gives
tP_l'=lP_l+sum_{j<=l-2}(2j+1)P_j. Substitute this into the Legendre ODE
(1-t^2)P_l''=2tP_l'-l(l+1)P_l. Now insert (L) and (PW) into the boundary
relation. Condition (R), polynomial derivative bounds for P_l, and the
Hankel bounds below justify every sum and coefficient extraction.

Dividing (M) by 2j+1 and subtracting degree j+2 verifies the predecessor's
recurrence, including its phases:

    -j(j-1)/(2j+1) e_j h_j(r)
       +(j+3)(j+4)/(2j+5)e_(j+2)h_(j+2)(r)
     =(-i)^j(2j+3)j_(j+1)(r)/r
       +z_j conjugate(h_j(r))-z_(j+2)conjugate(h_(j+2)(r)),
    z_j=conjugate(c_j)/(2j+1).

Here j_j+j_(j+2)=(2j+3)j_(j+1)/r. No terminal cutoff has been imposed.

# Lemma 2: a positive exact formula and bounds at every large degree

## statement

For l>=1 and r>0, let D_l=(2l-1)!!. Then

    |h_l(r)|^2=r^-2 sum_{m=0}^l
        (l+m)!/(l-m)! * (2m)!/[m!^2 (2r)^(2m)],           (HP)
    D_l/r^(l+1) <= |h_l(r)|
        <= D_l/r^(l+1) exp(r^2/(l+1)),                   (HB)
    |j_l(r)| <= r^l/(2l+1)!! * exp(r^2/[2(2l+3)]).        (JB)

In particular for 0<r<=8 and l>=128,

    |j_l(r)|/|h_l(r)| <= E_l,
    E_l=2*8^(2l+1)/[(2l-1)!!(2l+1)!!],
    E_(l+1)/E_l=64/[(2l+1)(2l+3)]<1/1000.               (E)

## proof

Put z=r h_l and L=l(l+1). Then z''+(1-L/r^2)z=0.
For K=|z|^2, direct differentiation gives

    K'''+4(1-L/r^2)K'+4L K/r^3=0.

Formula (H) says K is a polynomial in r^-2 with constant term one: odd
powers vanish on taking the real modulus square. If K=sum A_m r^-2m,
the last ODE forces

    A_0=1,
    A_(m+1)=(2m+1)[L-m(m+1)]A_m/[2(m+1)].

This gives precisely (HP), all its coefficients are positive, and
A_l=D_l^2. The ratio of consecutive terms, descending from the top term,
is

    (A_(m-1)r^(-2m+2))/(A_m r^(-2m))
      =2m r^2/[(2m-1)(l+m)(l-m+1)]
      <=2r^2/[(l+1)(l-m+1)].

Thus the sum divided by its top term is at most exp(2r^2/(l+1)).
Taking square roots proves (HB). Taking absolute values in the j series
and bounding each new odd denominator below by 2l+3 proves (JB).
For the asserted range the exponential in (JB) is less than 2;
(HB) then gives (E). The ratio in (E) is exact and decreases with l.

# Lemma 3: the infinite tridiagonal reduction

## statement

Define, for j>=0,

    x_j=e_j h_j(a),  x0=x1=0,
    q_j=h_j(b)/h_j(a),  b_j=conjugate(q_j),
    delta_j=q_j-b_j,
    kappa_j=j(j-1)/[2(2j+1)],
    g_j=(-i)^j h_j(a)delta_j/4,
    d_j=b_(j+2)-b_j.

Whenever d_j is nonzero, put

    p_j=kappa_j delta_j/d_j,
    t_j=-(kappa_(j+2)+1)delta_(j+2)/d_j,
    f_j=(g_j-g_(j+2))/d_j.

The rapidly decreasing solutions of (M) are in bijection with the rapidly
decreasing solutions of

    -p_(n-2)x_(n-2)+(1-t_(n-2)+p_n)x_n+t_n x_(n+2)
      =f_(n-2)-f_n,  n>=2.                              (A)

## proof

Subtract conjugate(q_j) times the inner equation (M) from the outer one,
and divide by 2(2j+1). Since j_j=(h_j+conjugate(h_j))/2, the result is

    sum_{l>=j+2, l-j even}(q_l-b_j)x_l
      =kappa_j delta_j x_j+g_j.                          (B)

Set S_j=sum_{l>=j, same parity}x_l and T_j=sum_{l>=j}q_l x_l.
Subtract (B) at j+2 from (B) at j. This gives exactly

    S_(j+2)=p_j x_j+t_j x_(j+2)+f_j.                     (S)

Subtracting (S) at j+2 from (S) at j gives (A).

The converse retains the infinity conditions. For a rapid solution of (A),
write Y_j=p_j x_j+t_j x_(j+2)+f_j. Bounds in the next lemma give Y_j→0.
Equation (A) says Y_j-Y_(j+2)=x_(j+2); summing to infinity proves (S).
The difference between the two sides of (B) is then constant along each
parity. Its limit is zero, so (B) holds including j=0,1. Finally set

    conjugate(c_j)=
     [-j(j-1)x_j+2(2j+1)S_(j+2)-(2j+1)(-i)^j j_j(a)]
       /conjugate(h_j(a)).                               (C)

This recovers (M) at a, and (B) recovers it at b. In particular no lost
low-mode compatibility or arbitrary integration constant survives.

# Lemma 4: analytic control of the infinite tail

## statement

For every j>=128, d_j is nonzero and

    |q_(j+2)/q_j|<3/4,   |d_j|>|q_j|/4,
    |p_j|<=4j E_j,   |t_j|<=4(j+6)E_(j+2).               (TAIL)

The sequence F_n=f_(n-2)-f_n is rapidly decreasing. On the complex
coefficient norm |Re z|+|Im z|, the part of the operator (A) outside its
finite principal block n=2,...,129 differs from the identity, including
both couplings across the block boundary, by an operator of norm at most

    10^5 E_128 < 10^-100.                                (SMALL)

## proof

The exact root certificate in Lemma 5 places 4<a<9/2 and 77/10<b<8;
in particular a/b<3/5. Applying (HB) to the four factors in the q ratio
gives

    |q_(j+2)/q_j|
      <=(a/b)^2 exp(b^2/(j+3)+a^2/(j+1))
      <(9/25)exp(2/3)<18/25<3/4.

The exponent estimate follows even with the larger rational bound
64/130+81/512<2/3. To verify exp(2/3)<2 directly, sum its terms through
degree three and bound the remaining geometric majorant by first omitted
term divided by 1-2/15. Thus |d_j|>=|q_j|-|q_(j+2)|>|q_j|/4.

Writing q explicitly as a quotient of j+i y gives

    |delta_j|/|q_j|
      <=2(|j_j(a)|/|h_j(a)|+|j_j(b)|/|h_j(b)|)<=4E_j.

Since kappa_j<=j/4, these inequalities give (TAIL); for t, use additionally
|q_(j+2)/q_j|<3/4, and weaken the resulting constant if necessary.

To check the forcing rather than assume it, note

    |g_j|/|q_j|
      <=[|j_j(a)|+|h_j(a)||j_j(b)|/|h_j(b)|]/2.

Equations (HB),(JB) bound the right side, for j>=128, by
C R^j/(2j+1)!! with fixed C and R=16, because b^2/a<16.
The same bound with shifted indices, and |d_j|>|q_j|/4, makes f_j and
F_j rapidly decreasing. A fixed finite set of degrees does not affect this.

For row n>=130, the sum of moduli of the coefficients of A-I is at most
32(n+6)E_(n-2). Passing from complex modulus to the coefficient l1 norm
costs at most a factor two. The sequence (n+6)E_(n-2) decreases here by
(E), so all these row sums are at most 64*136*E128. The last two head rows
have only the omitted upper entries t128,t129, and these obey the same
larger bound 10^5 E128. These observations prove the operator bound in
(SMALL), including the tail-to-head lower entries. Its numerical inequality
is an exact rational comparison in the certificate, with no sampled tail.

# Lemma 5: reproducible exact finite certificate

## statement

All d_j for 0<=j<=131 are nonzero. The finite principal matrix of (A) on
n=2,...,129 is invertible. In the norm sup_n(|Re x_n|+|Im x_n|), its inverse
has norm less than 10^6. These statements, the two root isolations, and
the rational comparison in (SMALL) are certified by `certify_linear.py`.

## computation and proof of the certificate's meaning

The complete source is an accompanying immutable proof artifact. The raw
executed output is `logs/relay001/continuation_016_all_mode/linear_certificate.json`;
an immutable byte copy accompanies this proof as `linear_certificate.json`.
The stdout and interpreter version are also preserved. No runtime or package
was installed. Every arithmetic endpoint in this certificate is an integer
divided by Q=10^110. Addition and negation are exact; multiplication rounds
the minimum endpoint product down by integer floor division and the maximum
up by integer ceiling division. Division does the same for all endpoint
quotients and rejects an interval containing zero. Consequently these are
enclosures of exact real operations, not Decimal error estimates.

Complex numbers are rectangles of two such real intervals. The reciprocal
formula conjugate(z)/(Re(z)^2+Im(z)^2) is used only if the computed lower
bound for its denominator is positive. Component-square overestimation is
allowed and cannot invalidate an enclosure.

The two root intervals have the respective left endpoints

    4.4934094579090641753078809272803220822155838722900408028958239619269503
    7.7252518369377071641950689330629866263781593046107911866493282167296450

and each right endpoint is the left endpoint plus 10^-70. Interval Taylor
evaluation certifies opposite strict signs of sin r-r cos r at the endpoints.
The intervals lie in the designated tangent branches, where tan r-r has
strictly positive derivative except at irrelevant integer multiples of pi;
thus they contain exactly the specified first and second positive roots.

Sine and cosine are evaluated through term index 180. For |r|<=8, all
unretained absolute Taylor-term ratios are less than 1/2. Twice the first
omitted absolute term is therefore a rigorous remainder bound. The j_l
series is treated in the same way; its omitted terms have an even smaller
ratio in this range. y_l uses the exact three-term recurrence. After root
isolation, setting j1(a)=j1(b)=0 uses an exact defining equality. All other
dependencies on the root intervals are retained by interval arithmetic.

The source computes q,d,p,t and checks all required complex divisions. The
finite matrix splits into two parity tridiagonal blocks. For each it computes
the interval LU pivots v_i and multipliers m_i by

    v_0=D_0,   m_i=L_i/v_(i-1),   v_i=D_i-m_i U_(i-1).

Every pivot is checked nonzero, proving nonsingularity of the exact matrix.
For a right side with sup coefficient l1 norm at most one, forward elimination
is bounded by Y_0=1 and Y_i=1+|m_i|_1 Y_(i-1). Back substitution is bounded by

    X_i=|1/v_i|_1 [Y_i+|U_i|_1 X_(i+1)],

with zero omitted final term. These are valid because the complex l1 norm
is submultiplicative. The stored bounds are all below 10^6; the largest
computed upper bound is less than 13. The deliberately weaker 10^6 bound
is sufficient for (SMALL). The final rational checks compute E128 from
integer double factorials and prove 10^5 E128<10^-100 exactly.

The assertions in the executable all passed. This is proof by explicit
integer computation of the finite inequalities stated here. It is not a
claim that an uninspected subprocess exit proves the rest of the argument;
the analytic reduction, all-tail bound, and reconstruction are separate lemmas.

# Theorem 6: an actual smooth solution of the full all-degree linear problem

## statement

At the exact degree-one seed and the prescribed plane-wave direction and
frequency, equations (M) have exactly one pair of coefficient sequences
(c_l,e_l), with e0=e1=0, satisfying (R). They define smooth outgoing fields
on r>=a and smooth real dimensionless wall heights H_a,H_b satisfying (T).
This is a solution of the full linearized two-wall problem in the forced
m=0,2 sector, not a finite-mode matching statement.

## proof

Let X be the Banach space of bounded sequences indexed by n>=2 with the
coefficient l1 sup norm. Let A denote (A), and let A0 be its finite principal
block on 2,...,129 direct summed with the identity on all higher indices.
Lemma 5 gives ||A0^-1||<10^6. Lemma 4 gives ||A-A0||<10^-100.
Set K=A0^-1(A-A0). Then ||K||<10^-94<1, so the series
sum_{m>=0}(-K)^m converges in operator norm. Multiplying its partial sums
by I+K leaves a remainder of norm at most ||K||^(m+1), which tends to zero.
Thus A^-1=(sum(-K)^m)A0^-1 exists and is bounded. This supplies the complete
Neumann-series argument here, without importing a result from a paper.

The right side F belongs to X by Lemma 4, so x=A^-1F exists uniquely as a
bounded sequence. Its own recurrence gives

    |x_n| <= |F_n|+||x||_infinity
       (|p_(n-2)|+|t_(n-2)|+|p_n|+|t_n|).

Both sequences on the right are rapidly decreasing. Therefore x is rapidly
decreasing: for each integer M, sum(1+n)^M|x_n| is finite. Lemma 3 now
recovers all of (M), including the equations at j=0,1 and both radii.
In formula (C), multiplication of |conjugate(c_j)| by |h_j(a)| cancels
the denominator's modulus. Polynomial factors times x, its parity tail S,
and the regular plane coefficient are all rapid. This proves (R).
Conversely (R) would give a bounded x solving (A), so uniqueness follows.

We also verify that the coefficient construction produces actual exterior
fields. Positivity of (HP) gives |h_l(r)|<=a|h_l(a)|/r for every r>=a.
Repeated radial differentiation, using the radial ODE or adjacent-degree
recursions and (HB), introduces at most polynomial factors in l on each
bounded radial interval. Angular derivatives of P_l and P_l^2 have polynomial
growth in l. Therefore (R) gives uniform convergence with every spatial
derivative down to r=a. The solutions satisfy Helmholtz termwise.
Their radiation condition is also genuine: for each fixed l it follows
from (H); dominated summation is valid because r|h_l(r)|<=a|h_l(a)| and
the corresponding derivative bound for r(h_l'-i h_l) is at most a polynomial
factor times |h_l(a)| on r>=a. For example use h_l'=l h_l/r-h_(l+1)
and apply the same positive-polynomial bound to each term. The fixed-l
Sommerfeld remainder tends to zero, so the summed remainder does too.
No incoming conjugate(h) term is present in the constructed scattered fields;
conjugate(h) appeared solely from conjugating the m=0 boundary equation.

At either sphere, W2=(1-t^2)psi_r(t) for a smooth function psi_r on [-1,1],
as follows directly from its P_l'' series. Equation (M) makes
W0=(1-t^2)conjugate(psi_r). Define

    h_r(t)=-W0(r,t)/(A_r rho),
    H_r=h_r exp(-i phi)+conjugate(h_r)exp(i phi).

Here h_r=-rho conjugate(psi_r)/A_r, so the apparent division at a pole
is removable in Cartesian angular coordinates: rho exp(±i phi) are smooth
coordinate functions on the sphere. H_r is smooth and real, and
-A_r q H_r=W0+W2 exp(2i phi). Taking W=W0+W2 exp(2i phi)-U0 gives (T).
In particular the polar degeneracy has not been ignored. Dimensionless
heights correspond to H_r/k in the original coordinates and fixed k,d.

## scope and first unsupported implication

This theorem supplies the previously missing all-degree linear arrow.
Its proof does not supply second or higher derivatives of real zero walls,
nor any nonzero-epsilon exact pair, nor continuation to epsilon=1.
The first nonlinear equations and their countertests are developed in the
companion `NONLINEAR.md`. The original alternatives remain unresolved.

# Reproducibility and source scope

From the current generation workspace run the permitted installed interpreter:

    & 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' results/relay001/continuation_016_all_mode/certify_linear.py
    & 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' results/relay001/continuation_016_all_mode/normalized_diagnostics.py 32

The first script is the exact interval/rational certificate. The second
is an exploratory 480-digit Decimal comparison, reproducing the predecessor's
low coefficients by the new recurrence. Its N32 result has e2 approximately
0.4734368352062741446+0.1171464738477140559i. That decimal is not an enclosure
used in the theorem. The raw finite residual in this diagnostic is nonzero.

The matching staged PROOF.md supplied the seed, (M),(REC),(R); their needed
equations were derived again above. The staged source and results were read
and are treated as historical author material. The theorem retrieval service
returned unrelated inverse-scattering theorems and a generic Neumann-series
statement; none is used as an imported theorem. DLMF 10.19 was consulted for
large-order background, but (HP),(HB),(JB) and every bound used here are proved
from explicit formulas. There is thus no external paper theorem used as a
black box in Theorem 6. The elementary geometric-series inverse proof is
included. The controller retains responsibility for independent verification.


# Complete accompanying proof/source file: prior/NONLINEAR.md

# The first nonlinear compatibility problem and a scoped repair

This continues the exact all-degree first derivative in `PROOF.md`. It fixes
the forced first derivative constructed there, with other homogeneous sectors
initially zero. Statements here are author claims pending the controller's
separate verification. The original endpoint is not resolved.

# Proposition 7: exact second-order equations, including the poles

## statement and hypotheses

Keep the notation and solution of Theorem 6. Suppose a twice differentiable
real-wall equal-data family exists for the affine illumination
I_epsilon=(1-epsilon)U0+epsilon p, and expand

    U_epsilon=U0+epsilon W+epsilon^2 Z/2+o(epsilon^2),
    r_epsilon=r+epsilon H_r+epsilon^2 K_r/2+o(epsilon^2).

The field Z must be outgoing. Set F=W+U0=p+s1, and L_r=K_r-2H_r.
At both r=a,b it must satisfy

    Z+2H_r partial_r F+H_r^2 j1''(r) q=-A_r q L_r,        (N)

where L_r is real and smooth. Write

    F=u+v exp(2i phi),  partial_r F=U+V exp(2i phi),
    H_r=h exp(-i phi)+conjugate(h)exp(i phi),
    h=-u/(A_r rho),  v=conjugate(u) at the wall.

It is sufficient to seek Z in azimuthal modes -1,1,3. Its necessary real-wall
conditions are

    z3-conjugate(z_minus1)=2 conjugate(h)(conjugate(U)-V),  (N13)
    Im z1=g_r(t),
    g_r=2 Im[partial_r(u v)]/(A_r rho).                   (N1)

Here u,v in partial_r(uv) are differentiated before restricting to the wall.
The boundary values of g_r are smooth m=1 scalar amplitudes: g_r=rho times
a smooth function of t. Every solution of (N1),(N13) with the indicated
smooth spherical mode behavior makes the quotient defining L_r in (N)
smooth at the poles as well as real.

## proof

Twice differentiating the zero wall trace gives
Z+2H_r partial_r W+H_r^2 j1''q=-A_r q K_r.
Since partial_r W=partial_r F-A_r q on the wall, this is (N).
The radial ODE at j1(r)=0 gives j1''=-2A_r/r, a real number.
The term H_r^2 j1''q divided by q is real and hence drops out of the
phase conditions. In the remaining terms, pairing modes -1 and 3 gives
(N13); taking the imaginary part of the m=1 coefficient gives

    Im z1=-2 Im[conjugate(h)U+hV]
          =2 Im[vU+uV]/(A_r rho),

which proves (N1). The factors u and v at either wall each contain rho^2,
so g_r/rho is smooth; the normal derivatives U and V are also smooth,
and V contains rho^2.

More explicitly, put B=Z+2H partial_r F+H^2j1''q. Its m=3 amplitude is
rho^3 times a smooth t function, as is required for a smooth m=3 field.
Equation (N13) makes B_minus1=conjugate(B3), so this coefficient has the
extra rho^3 factor, beyond the ordinary rho factor of an m=-1 field.
Thus B_minus1/q has the required rho^2 exp(-2i phi) smooth behavior.
The m=3 quotient similarly has rho^2 exp(2i phi). The m=1 quotient is a
smooth real axisymmetric function by (N1). These facts prove full pole
removability, rather than merely a phase identity away from the axis.

# Lemma 8: the scalar m=1 system separates an exact resonance from the tail

## statement

Let R_l(t)=rho P_l'(t), l>=1, with no Condon sign. Expand

    g_r(t)=sum_{l>=1}g_(r,l)R_l(t),   g_(r,l) real,
    z1(r,t)=sum_{l>=1}a_l h_l(r)R_l(t).

The degree-one solvability condition is

    b^2 A_b g_(b,1)=a^2 A_a g_(a,1).                     (COMP1)

It holds exactly for the first derivative of Theorem 6. For l>=2, define

    D_l=y_l(a)j_l(b)-y_l(b)j_l(a),
    r_l=[g_(a,l)j_l(b)-g_(b,l)j_l(a)]/D_l,
    s_l=[y_l(a)g_(b,l)-y_l(b)g_(a,l)]/D_l.                (RS)

Then D_l is nonzero and the unique modewise outgoing coefficient is
a_l=r_l+i s_l. The sequence r_l h_l(a) is rapidly decreasing.
Consequently (N1) has a smooth outgoing solution if and only if

    for every M>=0,
    sum_{l>=2}(1+l)^M |h_l(a)|
       *|y_l(a)g_(b,l)-y_l(b)g_(a,l)|/|D_l|<infinity.    (QTAIL)

The free degree-one imaginary coefficient does not affect this criterion.

## proof

For real r, Im[(r_l+i s_l)h_l]=r_l y_l+s_l j_l.
The two wall equations are a real two-by-two system, whose solution is
(RS). At l=1 both j1 values vanish. The Wronskian at a root is
-A_r y1(r)=1/r^2, so consistency of the two remaining equations is
(COMP1); Re a1=-a^2 A_a g_(a,1), while Im a1 is free.

To show D_l is nonzero for l>=2, consider z(r)=r j1(r) on (a,b).
It has no interior zero and solves -z''+2z/r^2=z. For any compactly
supported smooth f, integration by parts gives

    integral_a^b (|f'|^2+(2/r^2-1)|f|^2)
      =integral_a^b z^2 |(f/z)'|^2>=0.

By density the inequality holds for H1_0(a,b). Replacing 2 by l(l+1)
strictly increases the quadratic form, by at least
[l(l+1)-2]b^-2 ||f||^2. Thus no nonzero l>=2 radial solution at energy
one has zero endpoint values. Such a solution would exist if D_l=0.

For completeness, (COMP1) is not an unexplained favorable residual.
On the shell, F and U0 solve Helmholtz and F=-A_r q H on the walls.
The scalar source has

    Im[conjugate(q)H partial_r F]
      =-Im[conjugate(F)partial_r F]/A_r.

Let sigma_b=1 and sigma_a=-1. Green's identity gives
sum_r sigma_r r^2 Im integral_(S2) conjugate(F)partial_r F=0,
since the shell integral of |gradient F|^2-|F|^2 is real. The azimuthal
average of Im[conjugate(q)H partial_r F] is -rho g_r/2.
Orthogonality of the R_l, in particular R1=rho, turns
this exact flux identity into (COMP1). All integrations are on the smooth
fixed shell, and all series converge with derivatives by Theorem 6.

It remains to separate a true tail issue from a spurious one. For large l,
(JB) and its first-term alternating-series lower bound give

    j_l(r) >= (1/2)r^l/(2l+1)!!, r=a,b,
    |j_l(a)/j_l(b)|<=4(a/b)^l.

Also (HB),(E) give |y_l(r)| comparable to |h_l(r)|. Hence
|y_l(b)j_l(a)/(y_l(a)j_l(b))| tends to zero geometrically, and for all
sufficiently large l

    |D_l| >= (1/2)|y_l(a)j_l(b)|
            >= (1/4)|h_l(a)j_l(b)|.

The formula for r_l now implies

    |r_l h_l(a)|<=4|g_(a,l)|+16(a/b)^l |g_(b,l)|.

These are rapid sequences because the wall sources are smooth. The
finitely many remaining degrees do not matter. Finally
|a_l|=(r_l^2+s_l^2)^(1/2) for real r_l,s_l, so the full outgoing trace
is rapid exactly when the weighted s_l sequence is rapid. This is (QTAIL).

# Lemma 8a: an exact analytic-data counterexample to a sufficiency shortcut

## statement

There are real analytic auxiliary scalar wall data g_a,g_b satisfying
(COMP1) for which (N1) has no smooth outgoing solution, even though every
individual degree is solvable. These auxiliary data are not asserted to
equal the actual quadratic sources in (N1).

## proof

Fix s=1/2 and take

    g_a=0,
    g_b=rho[s(1-2st+s^2)^(-3/2)-s]
       =sum_{l>=2}s^l R_l(t).

The Legendre generating function follows by substituting its power series
into the Legendre recurrence; differentiation in t gives this identity.
The displayed functions times exp(i phi) are real analytic on the sphere,
and their degree-one coefficients vanish. Thus (COMP1) holds exactly.
Formula (RS) gives

    a_l h_l(a)=-s^l |h_l(a)|^2/D_l, l>=2.

The upper bounds (HB),(JB) show, for large l,
|D_l|<=C |h_l(a)| b^l/(2l+1)!! with fixed C. The lower bound (HB) then gives

    |a_l h_l(a)| >= C^-1 s^l
       (2l-1)!!(2l+1)!!/[a^(l+1)b^l].

Each double factorial dominates the corresponding ordinary factorial, so
this grows faster than every polynomial. It violates (QTAIL), indeed the
polynomial growth necessary for distributional angular traces. This proves
that even analytic forcing plus exact resonance compatibility is insufficient.
It does not decide (QTAIL) for the actual source from Theorem 6.

# Actual nonlinear countertest

`second_order_diagnostics.py` forms the actual quadratic sources from the
first derivative. It retains 480 Decimal digits, computes Legendre
polynomial products, and projects the source using exact polynomial
identities before the Decimal evaluation. Its source relation at each wall
uses the exact identity u=conjugate(v); finite mismatch is separately logged.
The runs at N=40,60,80 are retained in
`logs/relay001/continuation_016_all_mode/second_order_diagnostics_N40_60_80.json`;
the later N=100,120 runs are in `second_order_diagnostics.json` there.
These are rounded exploratory computations, not interval certificates.

For N=120 the necessary inner outgoing coefficient magnitudes are:

| l | Magnitude of a_l h_l(a), rounded |
|---|---:|
| 20 | 7.1502708185e14 |
| 40 | 2.5249724166e41 |
| 60 | 8.9992974297e70 |
| 80 | 3.6339874408e102 |
| 100 | 8.0110911370e135 |

N=100 and N=120 agree in the printed 30-digit degree-80 trace. At degree
100 their relative difference is about 1.8e-10. The N=120 degree-one
compatibility residual is about 1.66e-98; the finite outer-wall mismatch
is about 7.91e-100. The tiny resonance residual does not cancel the large
higher-degree trace. The r_l contribution is small; it is s_l h_l(a) that
dominates these values. For example at l=100 the computed s_l is about
9.2884685608e14, whereas r_l is about 1.1857675932e-183.

These data identify a concrete obstruction candidate, but they do not
prove failure of (QTAIL): any finite collection of large coefficients is
consistent with rapid eventual decay. There is no claimed infinite-growth
theorem, no claimed nonlinear no-go theorem, and no original counterpair.

# Proposition 9: the radial kernel does not alter this high-degree countertest

## statement

One unforced first-order kernel, at fixed auxiliary seed illumination, is

    F_rad=i tau h1(r)q,  H_rad,r=tau y1(r)/A_r, tau real.

Adding it to the constructed first derivative changes the scalar m=1
quadratic source only in degree one. It cannot cancel any l>=2 term in
(QTAIL). This statement does not classify other homogeneous sectors.

## proof

At either root, F_rad=-tau y1(r)q=-A_r q H_rad,r; it is outgoing.
Products of its m=1 field or m=0 height with the forced m=0,2 field or
m=±1 heights have azimuthal modes 0 or 2. They do not contribute to m=1.
The pure radial product contributes

    -2 Im[H_rad partial_r(i tau h1)]rho
       =-2 tau^2 y1(r)rho,

using j1'=A_r. This is solely R1=rho. The real radial Hessian term
divided by q remains real and cannot change the phase criterion.

# Proposition 10: an explicit entire-illumination repair of the scalar block

## statement and scope

For the particular first derivative of Theorem 6, all the quadratic source
coefficients g_(a,l),g_(b,l) obey a bound C K^l/l! after adjusting fixed C,K.
Define r_l,s_l by (RS), set s1=0, and use the compatible degree-one value
of r1. The regular field

    J(r,theta,phi)=i sum_{l>=2}s_l j_l(r)R_l(t)exp(i phi)  (J)

is an entire Helmholtz solution. The field

    Z1_repaired=J+sum_{l>=1}r_l h_l(r)R_l(t)exp(i phi)     (ZR)

has a smooth outgoing scattered part and satisfies the scalar condition
(N1) at both walls. This is an actual all-degree repair of that block if
the auxiliary illumination path is explicitly changed to

    I_tilde_epsilon=(1-epsilon)U0+epsilon p
                      +epsilon^2(1-epsilon)J/2.          (IP)

This path retains I_tilde_0=U0, I_tilde_0'=p-U0 and I_tilde_1=p, but has
I_tilde_0''=J. It changes the affine interpolation. It does not solve the
remaining second-order block, integrate zero walls, or construct an
epsilon=1 physical equal-data pair. No outgoing field is being substituted
for the incoming part of J.

## proof

The proof of Lemma 4 gives more than rapidity: its forcing is bounded by
an exponential in l divided by (2l-3)!!. The off-diagonal bounds are
superfactorial. The bounded solution's own recurrence therefore gives
|x_l|<=C K^l/l! after absorbing polynomial factors into K. Formula (C)
gives the same form for c_l h_l(a). Radial derivatives add only polynomial
factors. The corresponding estimates hold on the outer wall by (HB).

The elementary recurrence for P_l implies
|P_l(z)|<=[2(1+|z|)]^l; Cauchy's estimate on a circle of radius one
gives analogous bounds for each fixed derivative. Summing the factorial
coefficient bounds proves that u,v,U,V, and v/(1-t^2) on the walls
extend to entire functions of t with bounds C exp(T|t|), after enlarging
constants to absorb polynomial factors. Products preserve this property.
Complex conjugation of a real-axis analytic function here means conjugating
its Taylor coefficients, also an entire function with the same bound.
Thus g_r/rho is entire of finite exponential type, by the expression in (N1).

Here is a direct coefficient bound to avoid invoking a Paley-Wiener theorem.
Let B(t) be an entire antiderivative of g_r/rho. It has a bound
C exp(T|t|) with enlarged constants. Cauchy's derivative estimate on a
circle of radius l/max(T,1), and l!<=l^l, bounds |B^(l)(t)| on [-1,1]
by C K^l. Rodrigues' formula and integration by parts then bound the
Legendre coefficient b_l of B by C(2l+1)K^l/(2^l l!). Differentiation
shows g_(r,l)=b_l for l>=1, proving the stated factorial estimate.

The determinant bound in Lemma 8 and the lower j bound show

    |s_l|<=C [|g_(b,l)|+(a/b)^(l+1)|g_(a,l)|]/|j_l(b)|

for large l, with harmless fixed constants. Since
(2l+1)!!/l!<=(2l+1)2^l, the factorial estimate implies |s_l|<=C K1^l
after enlarging K1. The regular j series now proves uniform convergence
of (J), with all derivatives, on every bounded set. The origin is removable:
r^l R_l(t)exp(i phi) is a homogeneous harmonic polynomial, and j_l(r)/r^l
is an entire power series in r^2. Thus J is entire and solves Helmholtz.

Lemma 8 already proved that r_l h_l(a) is rapid, so the scattered part
in (ZR) is a genuine smooth outgoing field. Its imaginary wall coefficient
is r_l y_l+s_l j_l, exactly g_(r,l). The compatible l=1 component is
handled by r1 with s1=0. Finally twice differentiating the added term in
(IP) at zero gives J. It vanishes at epsilon=1. This proves precisely
the scoped repair claimed, with its incident-field change explicit.

# The remaining coupled block, written exactly

To retain the rest of the nonlinear problem, put T_l=rho^3 P_l''' for l>=3.
The exact identity

    T_l=-(l-1)(l-2)R_l
          +4 sum_{j<=l-2, l-j even}(2j+1)R_j              (L13)

follows by differentiating the telescoped Legendre identity and combining
it with the differentiated Legendre ODE. Write
z3=sum E_l h_l T_l, z_minus1=sum D_l^out h_l R_l, and expand the right
side of (N13) as sum S_(r,j)R_j. Then at both radii

    -(j-1)(j-2)E_j h_j(r)
       +4(2j+1)sum_{l>=j+2, l-j even}E_l h_l(r)
       -conjugate(D_j^out)conjugate(h_j(r))=S_(r,j), j>=1,
    E1=E2=0.                                            (M13)

This has the same tail-sum structure as (M), with shifted coefficient
kappa_j=(j-1)(j-2)/[4(2j+1)] and with a quadratic two-wall forcing.
Its smoothness, its low-mode conditions, and compatibility with full (N)
must be proved separately. The J repair changes only the scalar block,
so (M13) is unchanged by that repair at this order.

# First open arrow, limitations, and reproduction

For the selected original affine path and its constructed forced first
derivative, the one first open arrow is:

    The exact quadratic sources g_a,g_b satisfy (QTAIL).

The numerical countertest does not decide this arrow. The radial-kernel
repair does not change it. The explicit J repair changes the interpolation
and solves only its scalar second-order block. None of these statements
rules out other derivatives, other seeds, non-differentiable routes, or
arbitrary original equal-data pairs.

Reproduce the diagnostic with the permitted installed interpreter:

    & 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' results/relay001/continuation_016_all_mode/second_order_diagnostics.py 100,120 100

Its default output is the current lane's changing diagnostic log. Preserve
an existing log before rerunning with different arguments. The retained
scripts and raw outputs specify all normalizations and phases. No external
paper theorem is used in these nonlinear reductions or the scalar repair.


# Complete accompanying proof/source file: prior/SCOPED_STATEMENT.md

# Complete claims submitted for separate controller verification

RH_MODE=RETHLAS_ONLY. Requested model/effort: gpt-6-astra / ultra. Effective
backend identity unverified. These are author claims; no independent verifier
request or acceptance is asserted. The original alternatives remain open.

Let a,b be the first two positive zeros of the spherical Bessel function j1,
h_l=j_l+i y_l the outgoing spherical Hankel function, and P_l the Legendre
polynomial with P_l(1)=1. Set e0=e1=0. At each r=a,b impose, for every j>=0,

    -j(j-1)e_j h_j(r)
      +2(2j+1)sum_{l>=j+2, l-j even}e_l h_l(r)
    =(2j+1)(-i)^j j_j(r)+conjugate(c_j)conjugate(h_j(r)).

1. This full system has exactly one pair (c_l,e_l) such that for every integer
   M>=0, sum_l (1+l)^M[|e_l h_l(a)|+|c_l h_l(a)|] is finite. Its spherical
   expansions give actual smooth outgoing exterior fields and smooth real
   wall heights for the forced m=0,2 first derivative of the degree-one seed
   toward the plane wave. Proof: PROOF.md, Lemmas 1–5 and Theorem 6.
   The finite inequalities are supported by the exact-integer interval source
   certify_linear.py and immutable linear_certificate.json. Infinite estimates
   and reconstruction are proved analytically. This is not nonlinear existence.

2. For that selected first derivative, any second derivative on the original
   affine incident path must satisfy the exact real-wall equations (N),(N1),
   (N13) in NONLINEAR.md, including smooth polar division. Its scalar degree-one
   compatibility holds identically by the shell flux identity. For l>=2 put
   D_l=y_l(a)j_l(b)-y_l(b)j_l(a), and expand the actual quadratic source as
   g_r=sum g_(r,l) sqrt(1-t^2)P_l'(t). Every D_l is nonzero, and the scalar
   outgoing coefficient is r_l+i s_l with r_l,s_l given by (RS). The real
   coefficient trace r_l h_l(a) is rapid. Smooth outgoing scalar solvability
   is equivalent to (QTAIL), the rapidity of s_l h_l(a). The actual (QTAIL)
   is not proved or refuted. Proof: NONLINEAR.md, Proposition 7 and Lemma 8.

3. Analytic auxiliary scalar wall data plus exact degree-one compatibility
   do not in general imply a smooth outgoing scalar solution. The explicit
   data g_a=0 and g_b=rho[(1/2)(1-t+1/4)^(-3/2)-1/2] have superpolynomially
   growing necessary outgoing traces. These are auxiliary data, not asserted
   to be the actual quadratic source. Proof: NONLINEAR.md, Lemma 8a.

4. Adding the unforced radial first derivative i tau h1 q, with real tau,
   changes only degree one of the scalar second-order source. It cannot
   alter any l>=2 term in (QTAIL). This does not classify all homogeneous
   sectors. Proof: NONLINEAR.md, Proposition 9.

5. The actual quadratic scalar sources from claim 1 have factorial angular
   coefficient bounds. Therefore J=i sum_{l>=2}s_l j_l R_l exp(i phi),
   with s_l from claim 2 and R_l=rho P_l', is an entire Helmholtz field.
   Replacing the auxiliary affine illumination by
   (1-epsilon)U0+epsilon p+epsilon^2(1-epsilon)J/2 gives the same endpoints
   and first derivative but changes its second derivative. The scalar
   second-order block then has total field J+sum r_l h_l R_l exp(i phi),
   whose scattered part is smooth and outgoing. This solves only that block
   on the explicitly changed interpolation. Proof: NONLINEAR.md, Proposition 10.

The rounded second-order tables are diagnostic observations only. Their large
finite coefficients are not a no-go theorem. The coupled second-order block,
nonlinear integration and continuation to epsilon=1 are not claimed solved.
No original obstacle pair is constructed, and no original uniqueness theorem
is asserted. The original statement is reproduced in full at the end of
blueprint.md. Do not label that file verified without the required full proof
and independent verification.


# Complete accompanying proof/source file: prior/independent_second_order_STATEMENT.md

# Second-order multiple-eigenshell probe

Status: **CANDIDATE, awaiting fresh verification**. The exact statements below are conditional necessary conditions. The numerical findings are **DIAGNOSTIC_ONLY**. The original fixed-plane far-field injectivity problem remains **OPEN**.

Let k=1, d=e_z, p=exp(iz), t=cos(theta), s=sqrt(1-t^2), and let alpha<beta be the first two positive zeros of j_1. Set U_0=j_1(r)s exp(i phi) and I_epsilon=(1-epsilon)U_0+epsilon p. Write q_i=j_1'(r_i), where r_i is alpha or beta. This q_i is a real nonzero scalar; the full radial derivative is q_i s exp(i phi).

Assume a twice differentiable family of two nested smooth zero walls and a common total field has expansions

    r_i(epsilon,t,phi)=r_i+epsilon H_i+epsilon^2 K_i+o(epsilon^2),
    U_epsilon=U_0+epsilon W+epsilon^2 V+o(epsilon^2),

with real smooth H_i,K_i and sufficient smooth dependence to take the indicated boundary traces. Assume W=p-U_0+an outgoing field and V is outgoing and smooth up to r=alpha. These are hypotheses for the particular affine-illumination construction, not a reduction of arbitrary original obstacle pairs to this family.

1. Taylor expansion forces

       W_i=-q_i s exp(i phi)H_i,
       V_i+G_i=-q_i s exp(i phi)K_i,
       G_i=H_i W_r,i-(H_i^2/r_i)q_i s exp(i phi).

   If G_{i,1} is the azimuthal coefficient of exp(i phi), and b_{i,l} is the P_l^1(t) coefficient of -Im G_{i,1}, then the central outgoing coefficient V_1=sum_{l>=1}v_l h_l P_l^1 satisfies

       [ y_l(alpha)  j_l(alpha) ] [ Re v_l ] = [ b_alpha,l ],
       [ y_l(beta)   j_l(beta)  ] [ Im v_l ]   [ b_beta,l  ].

   Convention: h_l=j_l+i y_l and P_l^1=-s P_l'. The determinant is nonzero for every l>=2. The l=1 compatibility is

       beta^2 q_beta b_beta,1-alpha^2 q_alpha b_alpha,1=0.

2. This l=1 compatibility follows automatically from the shell current identity for **every actual smooth first-order W satisfying the first Taylor boundary condition with real H**. It is not a new first-order or second-order obstruction.

3. For the selected first-order ansatz

       W_0=exp(irt)+sum c_l h_l P_l,
       W_2=s^2 E_r(t),    E_r(t)=sum_{l>=2} e_l h_l(r)P_l''(t),
       W_1=-j_1(r)s,

   where all other azimuthal modes vanish, put E_{r,rad}=sum e_l h_l'(r)P_l'' and choose H_-=-s conjugate(E_r)/q_r, H=H_- exp(-i phi)+conjugate(H_-) exp(i phi). If the first-order boundary matching is exact, these are the required real smooth heights. The central second-order forcing is

       F_r(t):=-Im G_{r,1}/s
        =q_r^{-1} Im[(1-t^2) conjugate(E_r) E_{r,rad}+E_r W_{r,0}],

       b_{r,l}=-(2l+1)/(2l(l+1)) integral_{-1}^1
                        (1-t^2) F_r(t) P_l'(t) dt.

   For a finite ansatz, H remains smooth, but W_0 may differ from s^2 conjugate(E_r). Writing that defect as delta_r gives the exact defect identity

       beta^2 q_beta b_beta,1-alpha^2 q_alpha b_alpha,1
       =(3/4) [ beta^2 integral Im(conjugate(delta_beta) W_{r,0}(beta)) dt
                 -alpha^2 integral Im(conjugate(delta_alpha) W_{r,0}(alpha)) dt ].

4. For l>=2 define

       D_l=y_l(alpha)j_l(beta)-y_l(beta)j_l(alpha),
       R_l=Re(h_l(alpha)conjugate(h_l(beta)))/|h_l(alpha)|^2,
       eta_l=b_beta,l-R_l b_alpha,l,
       A_l=|h_l(alpha)|^2/|D_l|.

   Then the exact outgoing solution of this central modal equation obeys

       Re(v_l h_l(alpha))=-|h_l(alpha)|^2 eta_l/D_l.

   Smoothness requires A_l eta_l to decay faster than every inverse power of l. For approximations b_{i,l}^{(N)} with certified errors epsilon_{i,l}, the exact conditional lower bound is

       |Re(v_l h_l(alpha))|
       >= A_l (|eta_l^{(N)}|-epsilon_beta,l-|R_l|epsilon_alpha,l)_+.

   Uniform errors ||F_i-F_i^(N)||_infinity<=e_i give

       epsilon_{i,l} <= sqrt(2(2l+1)/(3l(l+1))) e_i.

   A further explicit bound from errors in E,E_rad,W_r0 is proved in PROOF.md. No such infinite-system errors have been established here. A large finite list of coefficients, even if rigorous, does not contradict smoothness; a nondecaying unbounded sequence would be needed.

The actual finite computations use the original free-tail construction at N=16,24,32,36 and 480 Decimal digits. N=36 was repeated at 640 digits. All 79 degrees l=2..80 agree at the 45-decimal scientific output precision in the eight audited numerical fields. This is a floating-point consistency result, not an interval enclosure or proof of an infinite solution.


# Complete accompanying proof/source file: prior/independent_second_order_PROOF.md

# Proof of the scoped second-order statements

Status: CANDIDATE awaiting a fresh verifier. The exact implications below do not rely on the numerical tables. They do not assert existence or nonexistence of the original equal-far-field pair.

## 1. Geometric expansion and outgoing normalization

All coordinates are dimensionless, k=1. Let alpha,beta be consecutive first and second positive j_1 zeros. On a sphere r=r_i, U_0=0 and partial_r U_0=q_i s exp(i phi). The radial l=1 equation is

    j_1''+2 j_1'/r+(1-2/r^2)j_1=0.

Consequently partial_r^2 U_0=-2q_i s exp(i phi)/r_i on that sphere. Expanding U_epsilon at r_i+epsilon H_i+epsilon^2 K_i gives, in orders epsilon and epsilon^2,

    W_i+H_i partial_r U_0=0,
    V_i+H_i partial_r W_i+K_i partial_r U_0
                         +(H_i^2/2)partial_r^2 U_0=0.

This proves the two Taylor equations and the displayed G_i. There is no hidden factorial: the coefficients in the chosen expansions multiply epsilon^2 directly. Since the incidence is affine in epsilon, its second coefficient is zero. Thus an actual family's second coefficient V has no incoming component. The asserted smooth parameter dependence is needed here; no existence of such a family is inferred from a formal solution.

For any quantity Z let Z_1(t)=(2pi)^(-1) integral_0^(2pi) Z(t,phi) exp(-i phi) dphi. Multiplying the second Taylor equation by exp(-i phi) shows that its imaginary part vanishes pointwise because q_i,s,K_i are real. Averaging gives Im V_1=-Im G_{i,1}. This is only one necessary part of the real-height equation. Noncentral azimuthal equations and smooth division at the poles still have to hold.

Fix h_l=j_l+i y_l, the outgoing spherical Hankel function, and P_l^1=-s P_l'. Separation of the outgoing Helmholtz field gives V_1(r,t)=sum_{l>=1} v_l h_l(r)P_l^1(t). For a smooth trace at r=alpha these coefficients have rapid angular decay, and the trace and projections can be taken termwise. Legendre orthogonality and its differential equation give

    integral (1-t^2)P_l'P_m' dt
      =l(l+1) integral P_l P_m dt
      =2l(l+1)/(2l+1) if l=m, and zero otherwise.

Write this positive diagonal norm as N_l. Projecting Im V_1=-Im G_{i,1} gives Im(v_l h_l(r_i))=b_{i,l}. Since j_l,y_l are real at real radii, Im(v_l h_l)=y_l Re v_l+j_l Im v_l. This is exactly the real matrix in STATEMENT.md.

## 2. Nonresonant degrees and the l=1 equation

The Wronskian j_l y_l'-j_l' y_l=1/r^2 follows either from the radial ODE and the l=0 normalization or the explicit Hankel formula. It implies that j_l,y_l are independent and h_l has no positive real zero. At a j_1 zero,

    y_1(r_i)=-1/(r_i^2 q_i),   q_i!=0.

The l=1 matrix therefore has rank one; the compatibility b_alpha,1/y_1(alpha)=b_beta,1/y_1(beta) is precisely the oriented r_i^2 q_i b_i,1 identity in the statement. When it holds, Re v_1 is fixed and Im v_1 is free in this central equation. Dividing a tiny rounded numerical determinant at l=1 would be invalid; the code does not do so.

For completeness, D_l cannot vanish for l>=2. Put z=r j_1(r). It has no zero in (alpha,beta) and solves

    -z''+2z/r^2=z,  z(alpha)=z(beta)=0.

For a compactly supported test f, integration by parts gives

    integral [|f'|^2+(2/r^2-1)|f|^2] dr
        =integral z^2 |(f/z)'|^2 dr >=0.

By density the left side is nonnegative for every f in H_0^1(alpha,beta). For l>=2, increasing the potential adds

    [l(l+1)-2] integral |f|^2/r^2 dr
        >=[l(l+1)-2]/beta^2 integral |f|^2 dr.

Hence no nonzero l>=2 radial solution of eigenvalue 1 can have both zero endpoint values. If D_l vanished, independence of j_l,y_l would produce just such a solution r(A j_l+B y_l), a contradiction. This also explains why modal inversion at l>=2 is mathematically legitimate, although its numerical conditioning becomes severe.

## 3. The l=1 compatibility is automatic for an exact first derivative

This argument does not need the restricted m=0,1,2 ansatz or outgoing radiation. It holds for any smooth Helmholtz W on the closed shell that satisfies W_i=-q_i s exp(i phi)H_i with real H_i.

Because the Helmholtz equation has real coefficients,

    div Im(conjugate(W) grad W)=0.

The divergence theorem, with the minus radial normal on the shell's inner boundary, gives

    0=beta^2 integral_S2 Im(conjugate(W) W_r)(beta)
       -alpha^2 integral_S2 Im(conjugate(W) W_r)(alpha).

On each wall, substitute W=-q_i s exp(i phi)H_i. The term subtracted in G_i is a real multiple of exp(i phi), so

    Im(conjugate(W)W_r)=-q_i s Im(exp(-i phi)G_i).

Its spherical integral is -2pi q_i integral s Im G_{i,1} dt. By P_1^1=-s and N_1=4/3,

    b_{i,1}=(3/4) integral s Im G_{i,1} dt.

The two boundary fluxes are therefore -8pi q_i b_{i,1}/3. The oriented flux identity gives exactly beta^2 q_beta b_beta,1-alpha^2 q_alpha b_alpha,1=0. Thus this resonant compatibility cannot be promoted into an independent obstruction against a genuine smooth first derivative.

## 4. Central forcing for the selected ansatz and its finite defect

Write W=W_0+W_1 exp(i phi)+W_2 exp(2i phi), with W_1=-j_1 s. Let E=sum e_l h_l P_l'', E_rad=sum e_l h_l'P_l'', W_2=s^2 E, and W_r2=s^2 E_rad. The first-order boundary matching W_0=conjugate(W_2)=s^2 conjugate(E) leads to

    H_-= -s conjugate(E)/q_i,
    H=H_- exp(-i phi)+conjugate(H_-) exp(i phi).

For finite E this is smooth at both poles: s exp(plus/minus i phi) is the smooth coordinate x plus/minus i y on the unit sphere, while E is a polynomial in t. For infinite series, the assertion requires the corresponding smooth coefficient convergence; it is not licensed merely by matching finitely many degrees.

The central coefficient of H W_r is

    H_- W_r2+conjugate(H_-)W_r0
       =-s/q_i [s^2 conjugate(E)E_rad+E W_r0].

The W_r1 term contributes only azimuthal modes 0 and 2 and hence does not enter this expression. The central coefficient of H^2 q_i s exp(i phi)/r_i is 2s^3 |E|^2/(q_i r_i), which is real. Taking -Im G_1/s proves the stated F formula. Since -Im G_1=s F and P_l^1=-s P_l', projection gives b_l=-N_l^(-1) integral s^2 F P_l' dt, including its minus sign.

For any finite approximation define delta=W_0-s^2 conjugate(E). The azimuthal average of the boundary current is

    C_i:=integral Im(conjugate(W_0)W_r0+conjugate(W_2)W_r2) dt
        =q_i integral s^2 F_i dt
           +integral Im(conjugate(delta_i)W_r0) dt
        =-(4/3)q_i b_{i,1}+D_i,

where D_i is the latter defect integral. W_1 contributes zero radial current, since its radial factor is real, so the full shell current identity still yields beta^2 C_beta-alpha^2 C_alpha=0. Rearrangement proves

    beta^2 q_beta b_beta,1-alpha^2 q_alpha b_alpha,1
        =(3/4)(beta^2 D_beta-alpha^2 D_alpha).

The finite approximation's resonant residual is therefore explained by its actual first-order boundary defect. Small resonant residual alone does not certify small boundary defect or a physical derivative.

## 5. Exact amplification formula and the missing tail bridge

For l>=2 abbreviate j_l(alpha),y_l(alpha),j_l(beta),y_l(beta) as j_a,y_a,j_b,y_b. Solving the real matrix gives

    Re v=(b_a j_b-b_b j_a)/D,
    Im v=(y_a b_b-y_b b_a)/D,
    D=y_a j_b-y_b j_a.

Therefore

    Re(v h_a)=j_a Re v-y_a Im v
      =[(j_a j_b+y_a y_b)b_a-(j_a^2+y_a^2)b_b]/D
      =-|h_a|^2 (b_b-R b_a)/D.

This proves the exact eta formula. Smoothness on the inner sphere makes the spherical harmonic coefficients rapidly decreasing. The squared norm of P_l^1 exp(i phi) is 2pi N_l, which grows only polynomially in l. Repeated integration by parts with the spherical Laplacian then implies that v_l h_l(alpha), and hence A_l eta_l in absolute value, decays faster than every inverse power. There is no assertion here that eta fails that requirement for the genuine unknown infinite solution.

For an approximation eta_N=b_b,N-R b_a,N, the triangle inequality gives

    |eta| >= (|eta_N|-epsilon_b-|R|epsilon_a)_+.

Multiplication by A proves the conditional trace lower bound. With ||F-F_N||_infinity<=e, weighted Cauchy-Schwarz gives

    |b_l-b_l,N|
       <=N_l^(-1) e integral (1-t^2)|P_l'| dt
       <=e sqrt[(integral (1-t^2)dt)/N_l]
       =e sqrt[2(2l+1)/(3l(l+1))].

Here is an explicit route from first-order tails to such an e. Suppose, on either fixed wall,

    ||E-E_N||_infinity<=a_E,
    ||E_rad-E_rad,N||_infinity<=a_R,
    ||W_r0-W_r0,N||_infinity<=a_0.

Let M_E=||E_N||_infinity, M_R=||E_rad,N||_infinity, M_0=||W_r0,N||_infinity. Subtract the two quadratic expressions for F and use 0<=1-t^2<=1. The product identity (E_N+delta_E)(R_N+delta_R)-E_N R_N, also with conjugation on the first factor, yields

    ||F-F_N||_infinity
       <= [a_E(M_R+M_0)+(M_E+a_E)(a_R+a_0)]/|q_i|.

This bound is valid for actual uniform errors in the exciting polynomial factors and normal derivatives. A small L2 Dirichlet mismatch cannot replace a_E,a_R,a_0, and no normal-derivative error has been inferred from a trace residual in this package. If these errors and the finite eta_N arithmetic were enclosed rigorously, the displayed lower bound would transfer one finite computation to the whole physical derivative. To refute smoothness, one would additionally need control for an unbounded sequence l, not only a large finite number of modes. Both requirements remain open.

## 6. Exact identities used for the finite projection

The code uses rational Legendre coefficients. The identity

    U_l(t):=(1-t^2)P_l'(t)=l(l+1)/(2l+1)[P_{l-1}(t)-P_{l+1}(t)]

is checked independently against exact polynomial differentiation in every required degree. Rodrigues' formula and integration by parts give

    integral t^m P_n(t) dt = 0, if m<n or m-n is odd;
    integral t^m P_n(t) dt = 2 m!/[(m-n)!!(m+n+1)!!], otherwise.

Thus the polynomial part of integral U_l F is projected with exact rational monomial moments before Decimal coefficients are inserted. For the plane part write

    W_r0=it exp(irt)+S_r(t),
    Q(t)=(1-t^2)conjugate(E)E_rad+E S_r.

The real polynomial contribution is Im integral U_l Q, and the plane contribution is Im[i integral U_l t E exp(irt)]. Exponential moments are computed by the absolutely convergent Taylor formula

    I_m(r)=integral t^m exp(irt)dt
          =sum_(n>=0,m+n even) (ir)^n/n! *2/(m+n+1).

Uniform absolute convergence on [-1,1] justifies integration termwise. An independently evaluated integration-by-parts recurrence,

    I_0=2 sin(r)/r,
    I_m=[exp(ir)-(-1)^m exp(-ir)]/(ir)-m I_(m-1)/(ir),

checks the result but is not used as the primary numerical method because it amplifies roundoff at high m. A second independent audit expands the polynomial U_l t E in ordinary Legendre polynomials by exact rational moments and then uses integral exp(irt)P_n=2 i^n j_n(r). It agrees numerically with the monomial-Taylor projection, with maximum discrepancy about 2.14e-603 in the selected 640-digit checks. These agreements check implementation; they are not interval error bounds.

The normal derivatives in the code use h_0'=-h_1 and h_l'=h_(l-1)-(l+1)h_l/r for l>=1. These follow directly from the normalized spherical Bessel recurrences. The original 480-digit free-tail source is not otherwise altered: its exposed copy adds two raw-array return values. Every e_l,c_l from each run is retained in the output, including the two free tail entries.

## 7. Scope of the actual numerical evidence

The runs at N=16,24,32,36 solve only the original finite first-order equations through degree N. Their real heights are constructed from E, so they are smooth finite polynomials, but the complete plane trace is not matched. The first-order normalized inner L2 mismatch decreases from about 4.49 at N16 to 8.62e-11 at N36. This is not an inverse estimate for the missing infinite system.

At fixed degrees 12,16,20,24, the inner second-order outgoing trace magnitudes at N36 are approximately 9.8994e4, 3.1483e9, 3.5751e14, 2.6742e19. Their relative changes from N32 are respectively 1.19e-9, 2.24e-8, 3.17e-7, 2.50e-7. Degree 32 gives about 5.4128e29 with relative change 1.21e-4. Degree 36 changes by about 5%, and degree 40 and higher are not stabilized by this comparison. All degrees are retained in the raw files, including those unstable values; the latter are not evidence of an infinite obstruction.

Repeating N36 at 640 digits yields agreement in all 79 degrees l=2..80 at the 45-decimal scientific output precision in rhs, v, both complex traces, both trace magnitudes, determinant and condition number. This makes an ordinary floating-point noise explanation of the finite computations implausible, but it does not remove the finite-cutoff modeling error or prove a whole-system lower bound. The stable large coefficients are substantive diagnostics for the candidate first-order sequence, not a proof of nonsmoothness. Other first-order choices or azimuthal components have not been excluded.

No mathematical source beyond the two explicitly bound local native files was consulted for this task. No all_mode files were read, no package was installed, and no solver/verifier session was launched. Fresh verification of these scoped exact implications is still required.


# Complete accompanying proof/source file: PROVENANCE_AND_SCOPE.md

# Provenance, path map and explicit nonpremises

This package contains a new editorial scoped statement, an assembled full proof,
and unmodified whole-file copies of the terminal native author's evidence.
It was prepared mechanically; the preparer invoked no mathematical script,
native verifier, model service, network request, Git command or Lean job.
Its status is PREPARED_NOT_SUBMITTED. Root's final mathematical acceptance and
any later fresh verifier result are separate events and are not prefilled.

The author process actually terminated with exit 0 (root-observed outer
49904, terminal tool 42e2ce), from 2026-09-10T11:52:16.2534310Z to
2026-09-10T12:17:54.0343399Z. Its terminal mathematical verdict is CHECKPOINT,
not an independent verification acceptance. Original alternatives A/B remain
unresolved. The actual run_status.json is supplied unchanged. Configured
gpt-6-astra/ultra does not authenticate an effective backend identity.

## Read-order and archive erratum

The original GEOMETRY.md and archive/GEOMETRY_helper_original.md headers
claim that the helper saved an original-target assessment before opening
selected references. Root's actual session-order observation supplied to this
preparer is original input -> selected references -> memory save.
The stronger original -> saved assessment -> selected references gate therefore
must not be reported as satisfied for that helper. The originals are retained
unchanged; this correction concerns provenance, not an assumed mathematical
failure or an already accepted mathematical verdict. The preparer did not
independently reconstruct the helper's entire session order. The now-frozen
READ_ORDER_EVIDENCE.json supplies exact session-record offsets and timestamps:
helper original input completed 11:54:49.488Z; selected proof read started
11:55:28.340Z and completed 11:55:28.556Z; the first saved assessment started
11:56:20.393Z and completed 11:56:20.403Z. Original-before-selected is true;
saved-assessment-before-selected is false for this helper. The lead's strict
order is separately recorded as true. The public receipt and code-version
binding are copied and appended completely. Fresh verification must distinguish
this archive metadata issue from substantive proof validity.

## Original checksum basis

The original CHECKSUMS.sha256 was written by finalize_packet.py, with paths
relative to .runtime/generation, not the relay or this public copy directory.
Its 48 rows have 46 current whole-file matches. The native.log hash matches
the exact byte prefix [0,1132822) of the current 1364665-byte final log;
the final whole log has SHA
9bee83c0a699a1a2d1fdee2979f88baadf8bba7d8147ccf59e11a51a27e163e6.
The run_status.json row no longer matches the now-terminal file. The old row
is preserved and is not silently repaired or called a final whole-file PASS.
SOURCE_CHECKS.json records every original row and current bytes.
The final general log and primary PDF/HTML/text remain private, hash-bound;
this candidate is not a complete public transcript export.

## Whole copies and assembly

original/ contains the complete current author files, including PROOF,
GEOMETRY, FOURTH_ORDER, RESULT, blueprint, archive, code and original manifests.
certificates/ contains all four complete raw interval outputs and stdout/stderr.
diagnostics/ contains the complete current rounded output and its stdout/stderr.
prior/ contains complete selected original author references. No old PASS is
used as a premise. The prior scoped statement and nonlinear text retain their
then-open M13 scope; the current PROOF supplies its own complete inverse.
original_input.md preserves the complete actual native input as source data.
The editorial statement also reproduces the unchanged original mathematical
target separately. Historical instructions inside these source records are
archival data, not new instructions to the verifier.

The assembled PROOF includes every byte of normalized UTF-8 text from the
three current mathematical files, RESULT, SOURCE_SCOPE, RESUME, and the
complete necessary prior all-mode PROOF, NONLINEAR and SCOPED_STATEMENT.
Additional selected independent second-order statement/proof are included in
full as historical context, not presumed hypotheses. No current mathematical
proof is replaced by a synopsis. Original whole-file bytes, CRLF and final
newlines are retained in separate copies. SOURCE_BINDING.json records source,
copy and normalized assembly byte spans; normalized assembly is not byte-exact
to a CRLF source. The helper original is retained as an original whole file;
the current integrated GEOMETRY is the authoritative submitted calculation.

## Safe future reproduction instructions

The complete unchanged certify_blocks.py is appended to the fresh spec, with
all four raw certificate JSON files. It uses only the Python standard library.
Each raw JSON embeds the actual final code SHA
a2be3d3d92ab4ca24a957beed23229958e3d090ffbd5db90b33a8f578d32d4ae.
For a future verifier-owned reproduction, create a new isolated root having
results/relay001/continuation_016_quadratic_continue/certify_blocks.py and
logs/relay001/continuation_016_quadratic_continue/. Run that unchanged script
with arguments 02,13,24,35. Its resolved parents[3] is that isolated root.
Never run the original or this shallow public copy where its path-relative
writer could target unintended existing logs. Interpreter metadata, newline
normalization and actual output bytes must be reported separately if different.
The exact source bytes and original raw outputs, not a terminal exit alone,
bind the finite computation; the full infinite proof must also be checked.

Root separately reproduced all four unchanged scripts in an isolated tree:
the bound FOUR_BLOCK_ROOT_REPRODUCTION.json records exact byte equality.
This is an existing root observation; this preparer did not rerun it.
It is not an independent fresh verifier acceptance or a replacement for proof.

quadratic_diagnostics.py is also self-contained but rounded, writes to the same
path-relative log tree, and does not embed its source SHA in its output.
We bind the actual final diagnostic code and saved raw bytes externally;
we do not invent an internal code-hash match. Its two saved runs are N=40,60,
all explicitly DIAGNOSTIC_ONLY_NOT_CERTIFIED_NUMERIC. The older staged
diagnostic code refers to earlier paths and was not executed by this lane.
Those complete original sources and tables are retained as nonpremises.
Do not rerun old path-relative diagnostics against frozen locations.

The safe spec adds the complete exact code/four certificates and complete
current diagnostic code/output; diagnostic inclusion requests scope checking,
not promotion to interval certification. The prior linear code and raw
certificate are also complete attachments for checking any invoked historical
proof. Only the four current exact block executions are required anew by the
fresh scope; they also rederive the m=0 first-field inverse.
