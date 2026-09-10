# Working proof blueprint: author checkpoint

Independent verification is reserved to the separate controller stage.
This is not a verified proof of the original target.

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


# Original target, unresolved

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

Neither alternative has a proof here. The all-degree linear theorem and the
scoped quadratic results above do not imply the original endpoint. For the
selected auxiliary affine continuation, the one first open arrow is that
its exact quadratic sources satisfy (QTAIL). The original target retains
all its stated hypotheses, quantifiers, fixed k,d, coefficient-one
illumination, and full complex far-field requirement.

Terminal verdict: CHECKPOINT
