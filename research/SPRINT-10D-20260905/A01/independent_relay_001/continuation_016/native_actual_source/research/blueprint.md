# The actual mixed source: reindexing, wall cancellation, and a surviving summand

Author mathematics for the root's separate audit. RH_MODE=RETHLAS_ONLY.
Required mathematical role: gpt-6-astra/ultra; effective backend UNVERIFIED.
No helper or verifier was called. The original alternatives A and B, and
the actual QTAIL condition, remain unresolved.

The new result is Theorem 7. It performs both conjugate cross terms and the
two-radius subtraction on the actual highest-degree product summands. Its
first surviving coefficient is positive, with a uniform error estimate.
It is **not** a lower bound for their alternating sum. Lemma 4 retains all
lower Legendre degrees in an exact absolutely convergent formula.

## Definitions and precise dependency boundary

Use r=k|x|, t=x dot d/|x|, rho=sqrt(1-t^2) in the fixed physical frame.
Then the coefficient-one plane wave is p=exp(irt). Let a<b be the first
two positive zeros of j_1, A_r=j_1'(r), alpha=a/b, c=alpha^2, beta=b^2/a,
and gamma_r=b^2/r. Thus A_a<0<A_b. These are auxiliary spheres for the
selected first variation, not a physical counterexample pair.

Use P_l(1)=1, B_l=(2l-1)!!, and the radial functions defined by

    j_l(r)=r^l sum_(v>=0) (-r^2/2)^v/[v!(2l+2v+1)!!],
    y_0=-cos(r)/r, y_1=-cos(r)/r^2-sin(r)/r,
    y_(l+1)=(2l+1)y_l/r-y_(l-1), h_l=j_l+i y_l.

The actual selected M02 field is

    u=p+sum c_l h_l P_l,
    v=(1-t^2)E_r(t), E_r(t)=sum_(l>=2) X_l(r) P_l''(t),
    X_l(r)=e_l h_l(r), x_l=X_l(a), x_0=x_1=0.                 (1)

It obeys v=u* at both walls; star conjugates Taylor coefficients. Define

    B_r(t)=v_r-u_r*,
    g_r/rho=(E_r* B_r-E_r B_r*)/(i A_r),
    g_r/rho=sum_(l>=1) g_(r,l) P_l'.                         (2)

The symbol B_r(t) is a function; the previously defined B_l is a double
factorial. For r=a,b set

    i^l X_l(r)=U_l(r)+i V_l(r),
    i^l [P_l]B_r=D_l(r)+i T_l(r).                            (3)

All four quantities in (3) are real. They are rotated coefficient
components, not the physical total field U_D. For l>=128 let

    Q_l=y_l(b)/y_l(a), dgamma_l=g_(b,l)-Q_l g_(a,l).           (4)

All O-estimates below are inequalities with constants depending only on
a,b. A uniform O(m^-2+n^-1), for example, means a single constant bounds
the remainder for every sufficiently large m and n in the stated range.

# Lemma 0: reconstruction of the actual infinite input

## statement

The forced M02 inverse defines a unique bounded x with factorial decay.
It and the reconstructed c_l satisfy (1) at both walls in every degree.
With C_r=b a^2/[2r^3(1-c)], one has, at r=a,b,

    U_l(r)=C_r gamma_r^(l-2)/(2l-3)!!
              [1-(2b^2-r^2)/(4l)+O(l^-2)].                  (5)

For theta_j=j_j(a)/y_j(a)-j_j(b)/y_j(b), kappa_j=j(j-1)/[2(2j+1)],

    V_(j+2)(r)=(a/r)^2 2 kappa_j theta_j U_j(r)/(1-c)
                                                    [1+O(j^-2)], (6)
    V_(l+2)(r)/V_l(r)=gamma_r^2 b^4/(64l^6)[1+O(l^-1)].     (7)

In particular U_l and V_l are strictly positive in every sufficiently
large degree. The V_l have factorial-cubed upper bounds. Further,

    U_l(b)=Q_l U_l(a)[1+O(l^-8)],
    V_l(b)=Q_l V_l(a)[1+O(l^-7)],
    Q_l=alpha^(l+1)[1+(b^2-a^2)/(4l)+O(l^-2)].              (8)

The exponent 8 in the first relation is merely a convenient weakening of
a bound smaller than every inverse power.

## dependencies and proof

This lemma reconstructs the particular input used here from the complete
staged PROOF.md, Lemmas 1–2 and Propositions 3–4, and its staged
prior_PROOF.md, generic m=0 inverse. No historical verification verdict is
a premise. The only computational premise is the newly run integer
interval certificate in evidence/block_02_certificate.json.

For completeness, put q_j=h_j(b)/h_j(a), delta_j=q_j-conj(q_j),
d_j=conj(q_(j+2))-conj(q_j), and

    p_j=kappa_j delta_j/d_j,
    t_j=-(kappa_(j+2)+1)delta_(j+2)/d_j,
    G_j=(-i)^j[j_j(b)-conj(q_j)j_j(a)]/2,
    f_j=(G_j-G_(j+2))/d_j.

The infinite recurrence is

    -p_(l-2)x_(l-2)+(1-t_(l-2)+p_l)x_l+t_l x_(l+2)
                                         =f_(l-2)-f_l.     (9)

To see its origin, the Legendre equation and differentiated recurrence give

    (1-t^2)P_l''=-l(l-1)P_l
                       +2 sum_(j<=l-2, same parity)(2j+1)P_j.

Eliminating the zero-sector outgoing coefficients from the two wall
equations therefore gives

    sum_(l>=j+2, same parity)(q_l-conj(q_j))x_l
                                         =kappa_j delta_j x_j+G_j.

Two successive same-parity differences give (9). Conversely, if
Y_j=p_jx_j+t_jx_(j+2)+f_j, then (9) says Y_j-Y_(j+2)=x_(j+2).
The factorial estimates below imply Y_j tends to zero, so summation
recovers the genuine parity tail, including j=0,1. The eliminated residual
is then constant in each parity and has zero limit. Finally

    conj(c_j)=[-j(j-1)x_j+2(2j+1)sum_(l>=j+2,parity)x_l
                 -(2j+1)(-i)^j j_j(a)]/conj(h_j(a))

recovers both walls, the low degrees and the polar zero. This proves that
the recurrence has not substituted a different forcing.

Here are the quantitative input estimates. The exact finite Hankel formula

    h_l(r)=(-i)^(l+1)e^(ir)/r
             sum_(v=0)^l (l+v)!/[v!(l-v)!](i/(2r))^v

gives a positive polynomial for |h_l|^2 with top term B_l^2/r^(2l+2).
Comparing its descending coefficients, and bounding the j series, gives

    B_l/r^(l+1)<=|h_l(r)|<=B_l/r^(l+1)exp(r^2/(l+1)),
    |j_l(r)|<=r^l/(2l+1)!! exp(r^2/[2(2l+3)]).

For j>=128 let eps_j=2*8^(2j+1)/[(2j-1)!!(2j+1)!!]. These bounds and
4<a<9/2, 77/10<b<8 imply

    |q_(j+2)/q_j|<3/4, |d_j|>|q_j|/4,
    |p_j|<=4j eps_j, |t_j|<=4(j+6)eps_(j+2),
    eps_(j+1)/eps_j=64/[(2j+1)(2j+3)]<1/1000.

For the first bound use alpha^2 exp(2/3)<18/25<3/4. The head 2..129 has
coefficient-l1 inverse bound <13 by this lane's exact certificate; each
root enclosure, interval pivot and row bound is stored. It uses endpoints
in integers divided by 10^110, outward rounding at every operation, and
181 trigonometric/Bessel Taylor terms with a rigorous twice-next-term
remainder. The root intervals have width 10^-70, opposite endpoint signs
of sin(r)-r cos(r), and lie on the first two positive tangent branches.
Thus they isolate exactly the designated roots. The operator obtained by
adding the identity after degree 129 differs from (9) by norm at most
10^5 eps_128<10^-100, an exact rational inequality also recomputed.
The convergent geometric inverse series now proves bounded invertibility
of the infinite operator. Rearranging (9) makes its bounded solution
factorial since f is factorial and eps is smaller still.

The needed sharp remainder bounds can also be checked directly. Uniformly
at r=a,b, the j series and the reversed finite Hankel sum give

    j_l=r^l/(2l+1)!![1-r^2/(4l)+O(l^-2)],
    y_l=-B_l/r^(l+1)[1+r^2/(4l)+O(l^-2)].                   (10)

In the reversed sum, the coefficient of (-ir)^s/s! is
prod_(v<s)(1-v/l)/(1-v/(2l)). Its error after 1-s(s-1)/(4l) is bounded
by 10(1+s)^4/l^2, for 0<=s<=l. Summing the exponential moments, and
bounding the omitted s>l terms the same way, proves a uniform remainder.
Radial differentiation multiplies the majorant by at most s/a, so the
corresponding derivative remainder is justified as well. In particular,

    zeta_l(r)=Re(h_l'/h_l)=-(l+1)/r+r/(2l)+O(l^-2),
    zeta_(l+2)-zeta_l=-2/r+O(l^-2).                         (11)

Define the explicit real-radial comparison in high degrees by replacing
conj(q_j) in G_j and d_j by Q_j:

    G0_j=(-i)^j[j_j(b)-Q_j j_j(a)]/2,
    f0_j=(G0_j-G0_(j+2))/(Q_(j+2)-Q_j),
    x0_l=f0_(l-2)-f0_l (l>=130), x0_l=0 (l<130).

The exact identities, with eta=j_j(a)/y_j(a), are

    q_j-Q_j=-Q_j theta_j/(eta+i),
    delta_j=2i Q_j theta_j/(1+eta^2),
    p_j=-2i kappa_j theta_j/(1-c)[1+O(j^-2)].

They give |f_j-f0_j|<=C theta_j|f0_j|. Subtracting the comparison from
(9) first proves |x_l-x0_l|<=C K^l/(l!)^3, using the bounded solution's
factorial bound. The uniquely largest term in this difference at l=j+2 is
p_j x_j: |f0_j/x0_j|=O(j^-2), |x0_(j+2)/x0_j|=O(j^-2),
theta_(j+2)/theta_j=O(j^-4), and |t_j|=O(j theta_(j+2)). Hence

    x_(j+2)-x0_(j+2)
           =-2i kappa_j theta_j x0_j/(1-c)[1+O(j^-2)].     (12)

Expanding f0 with (10) gives (5) at a. Multiplying by h_l(r)/h_l(a)
gives (5) at r. Rotating (12) gives the positive sign in (6); the ratio
of the real-radial transport in degrees j+2 and j is (a/r)^2[1+O(j^-2)].
The difference between Hankel and real-radial transport has relative
size O(l^-7) compared with the correction in (12), by the exact quotient
identity above. This proves (6).

More explicitly, with C_a=b/[2a(1-c)],

    V_l(r)=(a/r)^(l+1) H_l[1+O(l^-1)],
    H_l=2 kappa_(l-2) C_a beta^(l-4)b^(2l-3)
            /[(1-c)(2l-7)!!(2l-5)!!(2l-3)!!].             (13)

The ratio in (7) follows. Finally rotating X_l(b)=q_l X_l(a) gives
U_b=Re(q)U_a-Im(q)V_a and V_b=Im(q)U_a+Re(q)V_a.
Use Im(q)=Q theta/(1+eta^2), Re(q)-Q=-Q theta eta/(1+eta^2), and
theta_l U_l/V_l=O(l^-7) from (6). This proves (8).

All comparisons use denominators bounded away from zero for sufficiently
large degree; the displayed exponential majorants and exact head inverse
give uniform constants. The new results do not import the prior packet's
entire order/type theorem, higher jets, or pending audit acceptance.

# Lemma 1: the exact signed angular kernel

## statement

For l>=1, m>=2, n>=0, define

    K(l,m,n)=(2l+1)/(2l(l+1))
                   integral_-1^1 (1-t^2)P_l' P_m'' P_n dt. (14)

Then P_m''P_n=sum_l K(l,m,n)P_l'. The kernel vanishes unless
l<=m+n-1 and m+n-l is odd. With L=l(l+1) and
G(l,j,n)=(1/2)integral_-1^1 P_l P_j P_n,

    K(l,m,n)=(2l+1)/(2L)
      sum_(j=m-1,m-3,...>=1)(2j+1)[L+j(j+1)-n(n+1)]G(l,j,n). (15)

Writing L_l=(2l-1)!!/l! for the leading coefficient of P_l, the top case is

    K(m+n-1,m,n)=m(m-1)L_m L_n/[(m+n-1)L_(m+n-1)].          (16)

In particular, if l=m+n-1,

    K(l,n+2,m-2)/K(l,m,n)
                      =(2n+1)(2n+3)/[(2m-1)(2m-3)].        (17)

## proof

Integration by parts and the Legendre equation show that the P_l' are
orthogonal with weight 1-t^2 and norm squared 2l(l+1)/(2l+1), proving
(14). Polynomial degree and parity prove the vanishing conditions.
Differentiate P_m'=sum_(j=m-1,m-3,...>=0)(2j+1)P_j. For each j the
product rule for the self-adjoint Legendre differential operator gives

    integral (1-t^2)P_l' P_j' P_n
       =[l(l+1)+j(j+1)-n(n+1)] G(l,j,n).

One can obtain this identity by writing the eigenvalue equations for
the three factors, integrating by parts, and adding the l and j equations
minus the n equation. Every boundary term vanishes through 1-t^2.
This proves (15). Equating leading monomials proves (16). Since
L_(s+1)/L_s=(2s+1)/(s+1), (17) follows exactly.

The kernel is not positive: for n>=2,

    P_2''P_n=3[P'_(n+1)-P'_(n-1)]/(2n+1).                (18)

The lower-degree term has the same magnitude as the upper term.

For public grounding, NIST DLMF 34.3.19 and 34.3.21 state, for nonnegative
integer degrees, P_i P_j=sum_l(2l+1)G(i,j,l)P_l, with G equal to the
square of the Wigner 3j symbol with all magnetic indices zero. Here
paper_id=NIST-DLMF-Ch34, theorem_id=34.3.19/34.3.21, arXiv id=not applicable.
The exact downloaded TeX is in the matching reference folder. Our G is
defined by its polynomial integral, and (14)–(17) were proved above;
no normalization or external package is left implicit.
Source: https://dlmf.nist.gov/34.3#E19 and https://dlmf.nist.gov/34.3#E21.

# Lemma 2: the imaginary commutator without subtractive roundoff

## statement

Put sigma_l=1/(r^2|h_l|^2), zeta_l=Re(h_l'/h_l). At either wall,

    T_n=-2n(n-1)sigma_n U_n -(2n+1)j_n sigma_n
        +2(2n+1)sum_(j>=n+2,parity)(-1)^((j-n)/2)
             [(zeta_j-zeta_n)V_j+(sigma_j+sigma_n)U_j].    (19)

The corresponding real component is

    D_n=2n(n-1)sigma_n V_n +(2n+1)y_n sigma_n
        +2(2n+1)sum_(j>=n+2,parity)(-1)^((j-n)/2)
             [(zeta_j-zeta_n)U_j-(sigma_j+sigma_n)V_j].    (20)

These are actual infinite identities, with absolutely convergent sums.

## proof

At the walls v=u*, but radial differentiation is taken before restriction.
Applying the angular identity from Lemma 0 to v_r, and using outgoing
DtN multiplier lambda_n=h_n'/h_n for the outgoing part of u, gives

    [P_n]B_r=-n(n-1)(lambda_n-conj(lambda_n))X_n
      +2(2n+1)sum_(j>=n+2,parity)(lambda_j-conj(lambda_n))X_j
      -i(2n+1)(-i)^n/[r^2 conj(h_n)].                     (21)

The last term follows from j_n y_n'-j_n' y_n=1/r^2. This Wronskian
follows from the radial equation and the n=0 values, propagated by the
recurrence. It also gives Im(lambda_n)=sigma_n. Now rotate (21) by i^n,
use i^n(-i)^j=(-1)^((j-n)/2), and
-i/conj(h_n)=(y_n-i j_n)/|h_n|^2. Real and imaginary parts are exactly
(19)–(20). Factorial bounds justify termwise operations.

# Lemma 3: different imaginary mechanisms at the two radii

## statement

The actual coefficients satisfy

    D_n(a)/U_n(a)=2 beta^2/(a n)[1+O(n^-1)],
    D_n(b)/U_n(b)=-2b(1-c)/c+O(n^-1),                     (22)
    T_n(a)/V_n(a)=beta^2 b^4/(8a n^5)[1+O(n^-1)],
    T_n(b)/V_n(b)=-(1-c)b^7/(8a^2 n^4)[1+O(n^-1)].        (23)

The following shifted forms, including the second term at b, are needed
for cancellation in Theorem 7:

    T_j(a)/V_(j+2)(a)=8j/a+O(1),
    T_j(b)/V_(j+2)(b)
           =-2(1-c)(2j+1)^2/(c b)+8j/b+O(1).              (24)

## proof

In (19), the j=n+2 contribution containing V is
2(2n+1)(2/r+O(n^-2))V_(n+2)=(8n/r+O(1))V_(n+2).
The rest of this V tail is bounded by C n V_(n+4): use (7) repeatedly
and |zeta_j-zeta_n|<=C(j-n+1). Hence its relative error tends to zero
at least as fast as n^-6. In (20) the analogous U tail has leading
term (8n/r)U_(n+2), which divided by U_n is 2 gamma_r^2/(rn).

At a, all terms in (19) containing sigma are exponentially smaller than
n V_(n+2). Indeed sigma_n(a) U_n(a)/V_(n+2)(a) is bounded by a fixed
polynomial times alpha^(2n), by (6), (10), and the formula for theta.
The sigma parity tail is controlled by the U ratio O(n^-2) and the
sigma ratio O(n^-2); the plane term is smaller too. This proves the
first formula in (24), and (7) gives the first formula in (23).
In (20) the plane term at a has base a<beta, so the U tail gives (22).

At b the diagonal radiation term -2n(n-1)sigma_n U_n dominates the V
tail by one power of n. The other sigma tail is smaller than this
diagonal by O(n^-3): sum U_(n+2s)=O(U_n/n^2), sigma_j<=C sigma_n
there, and its outside factor is O(n) instead of O(n^2). The plane
term is also smaller by O(n^-3), since j_n(b)/U_n(b)=O(n^-2).

For a more accurate local comparison, (6) gives

    V_(j+2)(b)=c*2 kappa_j theta_j U_j(b)/(1-c)[1+O(j^-2)],
    sigma_j(b)/theta_j=(2j+1)/b[1+O(j^-2)].                (25)

The second relation follows from
j_j(b)y_j(b)=-1/[b(2j+1)] [1+O(j^-2)]; the 1/j corrections in (10)
cancel. The a contribution to theta is exponentially smaller and
|h|^2/y^2-1 is smaller still. Thus the diagonal term, divided by
V_(j+2)(b), is -2(1-c)(2j+1)^2/(c b)+O(1). Adding the V tail gives
the second formula in (24). Equations (7) and (24) give (23).
Finally the leading real plane term at b is
(2n+1)y_n sigma_n=-b^(n-1)/(2n-3)!![1+O(n^-1)]. The U tail is
smaller by 1/n. Division by (5) gives (22).

The geometric tail bounds just used hold uniformly beyond one fixed
degree. In particular (24)'s O(1) is a uniform bounded error, not a
formal coefficient extracted from a finite computation.

# Lemma 4: both cross terms and every lower angular shell

## statement

For odd l>=129, define, for m>=2,n>=0,

    H_r(l;m,n)=K(l,n+2,m-2) U_(n+2)(r)T_(m-2)(r)
                         -K(l,m,n)V_m(r)D_n(r),
    M_l(m,n)=H_b(l;m,n)/A_b-Q_l H_a(l;m,n)/A_a.            (26)

The exact actual mismatch is

    dgamma_l=2(-1)^((l+1)/2)
      sum_(s>=0)(-1)^s
        sum_(m+n=l+1+2s, m>=2,n>=0)(-1)^m M_l(m,n).       (27)

The entire sum is absolutely convergent before signs are taken. Thus
reindexing it does not discard any cross term, low coefficient or lower
Legendre degree. The shell s=0 is only one part of (27).

## proof

From (2), (3), and the real kernel, a product contributes
K(l,m,n)(conj(X_m)B_n-X_m conj(B_n))/(i A_r).
When l is odd, the parity condition forces m+n even. The numerator is

    2i(-i)^(m+n)(-1)^m[U_m T_n-V_m D_n].                  (28)

Hence both the real-real and imaginary-imaginary products vanish
identically in odd output degrees. This is an exact phase-component
statement and does not replace the actual field by x0.

In the U_m T_n term reindex its original indices to (n+2,m-2).
An original E index >=2 becomes n>=0 and an original B index >=0 becomes
m>=2, exactly the range of the other term. The parity factor changes by
an even integer, so it is unchanged. There are no boundary terms.
The degree condition from Lemma 1 writes m+n=l+1+2s. Equation (28)
then yields (26)–(27).

For fixed l, the integral (14) bounds |K(l,m,n)| by a constant depending
on l times a polynomial in m: P_n is bounded by one on [-1,1], and
P_m'' has a polynomial bound there, obtainable by twice differentiating
the finite derivative expansion. All U,V,D,T have factorial bounds.
The double sum is therefore absolutely convergent. This also justifies
grouping by s and exact passage from polynomial products to (27).

# Lemma 5: an equivalent volume integral already includes the subtraction

## statement

Extend u and E from (1) throughout a<=r<=b using their actual radial
series, and set W(r,t)=2 rho Im(uE). Define

    F=-uE+2u_r E_r+r^-2[2(1-t^2)u_t E_t
                                +2t(uE_t-u_t E)+4uE],
    2rho Im F=sum_(l>=1) S_l(r)rho P_l'(t).               (29)

Let z_l solve the scalar homogeneous radial equation
z_l''+2z_l'/r+[1-l(l+1)/r^2]z_l=0 with

    z_l(a)=Q_l/(a^2 A_a), z_l(b)=1/(b^2 A_b).             (30)

For l>=128 the solution exists uniquely and

    dgamma_l=integral_a^b r^2 z_l(r)S_l(r)dr.             (31)

## proof

On the walls u=rho^2 E*, so W vanishes and W_r=A_r g_r by (2).
For an amplitude rho^m f(t)exp(i m phi), the spherical Laplacian is

    rho^m exp(i m phi)[(1-t^2)f''-2(m+1)t f'-m(m+1)f].

The m=0 equation for u, the m=2 equation for E, and the product rule
therefore give (Delta+1)(rho uE exp(i phi))=rho F exp(i phi), with F
exactly (29). Thus W_l, the rho P_l' coefficient of W, solves the radial
equation with forcing S_l and zero values at a,b.

Nonvanishing of the Dirichlet determinant for l>=2 can be checked without
assuming a numerical spectral gap. The positive first radial mode
r j_1(r), up to sign, has no zero in (a,b) and vanishes at its endpoints.
Integration of its squared logarithmic-derivative factorization gives
nonnegativity of integral (|f'|^2+(2/r^2-1)|f|^2) on H_0^1(a,b).
Raising 2 to l(l+1)>2 gives strict positivity for nonzero f. A zero
determinant would contradict this using a radial Dirichlet solution.

If Delta_l=y_l(a)j_l(b)-y_l(b)j_l(a), the explicit test function is

    z_l(r)=[y_l(a)/(b^2 A_b)-Q_l y_l(b)/(a^2 A_a)]j_l(r)/Delta_l
           +[Q_l j_l(b)/(a^2 A_a)-j_l(a)/(b^2 A_b)]y_l(r)/Delta_l.

Multiply the W_l equation by r^2 z_l and integrate. Its Wronskian
boundary term is [r^2(z_l W_l'-z_l'W_l)]_a^b. Since W_l=0 and
W_l'=A_r g_(r,l), (30) makes that term precisely (4). This proves (31).
All differentiations and projections are valid by factorial convergence
on the compact shell. The kernel changes sign between its endpoints,
since Q_l>0 and A_a<0<A_b; (31) is not a positivity argument.

# Lemma 6: the proposed sublinear scale for actual unsigned top terms

## statement

For l=m+n-1 put w_l(m)=K(l,m,n)V_m(a)U_n(a). In the regime m,n->infinity,

    w_l(m+1)/w_l(m)=b^2 n/(4m^3)[1+O(m^-1+n^-1)].        (32)

Consequently its local maximal-term scale in windows m comparable to
l^(1/3) is m~(b^2 l/4)^(1/3). This is an unsigned scale, not a complex
saddle expansion or a lower bound for (27).

## proof

From (13), V_(m+1)/V_m=gamma_a b^2/(8m^3)[1+O(m^-1)]. From (5),
U_(n-1)/U_n=(2n-3)/gamma_a[1+O(n^-1)]. The exact top kernel ratio
as m increases by one and n decreases by one is
(2m+1)n/[(m-1)(2n-1)]=1+O(m^-1+n^-1). This proves (32).
In a fixed window delta l^(1/3)<=m<=C l^(1/3), (32) tends uniformly to
b^2 l/(4m^3). On the two sides of any fixed relative neighborhood of
(b^2 l/4)^(1/3), the ratio is uniformly above or below one. This
establishes the asserted local scale for the actual positive weights.

# Theorem 7: the first surviving matched top-shell amplitude

## statement

Use the actual field (1), the exact kernel (14), and M_l in (26).
Let l be odd, l=m+n-1, with m,n tending to infinity and m/n tending to
zero. Then

    M_l(m,n)=Q_l K(l,m,n)V_m(a)U_n(a)
                    [Lambda/m+O(m^-2+n^-1)],             (33)
    Lambda=2[b/A_b-b^4/(a^3 A_a)]>0.                     (34)

The O-bound in (33) is uniform for all sufficiently large m,n. In
particular, on any window delta l^(1/3)<=m<=C l^(1/3), with fixed
0<delta<C<infinity, the relative error is O(l^-1/3) and M_l(m,n)>0
for every sufficiently large odd l and every integer m in that window.
This includes both conjugate cross terms and both wall radii. It does
not assert that dgamma_l has one sign or is nonzero.

## proof

Use (17) and the adjacent-degree ratio from (5). If w_r=K(l,m,n)V_m(r)U_n(r),
then the first term of H_r divided by w_r is exactly

    (2n+1)(2n+3)/[(2m-1)(2m-3)]
          * U_(n+2)(r)/U_n(r) * T_(m-2)(r)/V_m(r),

and

    U_(n+2)(r)/U_n(r)
         =gamma_r^2/[(2n-1)(2n+1)][1+O(n^-2)].            (35)

At a, insert (24). The product is 2 beta^2/(a m)+O(m^-2+n^-1).
Subtracting D_n(a)/U_n(a)=O(n^-1) gives

    H_a/w_a=2 beta^2/(a m)+O(m^-2+n^-1).                  (36)

At b write j=m-2 in (24). Its second formula becomes

    T_(m-2)(b)/V_m(b)
        =-2(1-c)(2m-3)^2/(c b)+8m/b+O(1).                (37)

Multiplying (37) by the kernel and (35) gives

    -2b(1-c)/c * (2n+3)/(2n-1) * (2m-3)/(2m-1)
      +8b m/[(2m-1)(2m-3)] * (2n+3)/(2n-1)
      +O(m^-2+n^-1)
    =-2b(1-c)/c + 2b/(c m)+O(m^-2+n^-1).

The constant term cancels the second term of H_b, because
D_n(b)/U_n(b)=-2b(1-c)/c+O(n^-1). Therefore

    H_b/w_b=2b/(c m)+O(m^-2+n^-1).                       (38)

This cancellation occurs term by term after the exact two-step shift;
no saddle approximation or omission of the other cross term was used.

Finally (8) gives

    w_b/(Q_l w_a)=Q_m Q_n/Q_l [1+O(m^-7+n^-8)]
                   =alpha^2[1+O(m^-1+n^-1)].             (39)

Here m+n=l+1, so the leading power is alpha^2, not one. Substituting
(36),(38),(39) into M_l=H_b/A_b-Q_l H_a/A_a proves (33), since
alpha^2*2b/c=2b and beta^2/a=b^4/a^3. The coefficient is strictly
positive because A_a<0<A_b. Dividing the error by Lambda/m gives
O(m^-1+m/n), which is O(l^-1/3) on the stated windows. Positivity of
Q_l, the top kernel, V_m and U_n follows from Lemmas 0–1.

## Scope and the first unsupported implication

The statements above are author derivations about the actual infinite
first field and its actual source. The exact source still contains the
alternating sum over m and every lower shell s>=1 in (27).

The first open arrow is:

> Establish a nonzero lower bound on an unbounded sequence of the exact
> odd-degree sums (27), including all lower shells, that violates the
> QTAIL weighted estimate (40) below.

The unsupported implication would be to pass from positivity of (33) to
a lower bound for (27). It is not made. For an explicit diagnostic of
this logical issue, for any x>0,

    sum_(m>=0)(-1)^m(m^3+x)x^m/(m!)^3=0.

Indeed shift the m^3 term by one. Every unsigned amplitude is positive,
and it has the same cubic maximal-term scale. This is an auxiliary
counterexample to an inference, not a substitute for the physical source.

For reference the exact scalar coefficient is
s_l=dgamma_l/[j_l(b)-Q_l j_l(a)]. If QTAIL holds, then for every N

    |dgamma_l|<=C_N l^-N a^(l+1)b^l
                               /[(2l-1)!!(2l+1)!!].      (40)

This follows directly from rapidity of s_l h_l(a), the Hankel lower
bound, and |j_l(b)-Q_l j_l(a)|<=C j_l(b). A lower bound for a single
summand is not a violation of (40). No bound of the required kind, and
no positive QTAIL weighted estimate, has been established here.

Even a future failure of QTAIL would exclude only this selected affine
auxiliary construction. It would neither prove original alternative A
nor construct a coefficient-one plane-wave pair for alternative B.
No nonzero-parameter zero-wall family, endpoint pair, or verified proof
of the original problem is claimed. Reproduction and raw evidence are
specified in RESUME.md; METHOD.md records failures and the next test.


# theorem: original fixed-incidence inverse obstacle problem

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

Not established. Neither alternative A nor alternative B has been resolved. Theorem 7 above concerns actual matched auxiliary summands only; the full infinite signed tail and the original endpoint remain unresolved. The first open arrow is the one stated after Theorem 7. This is an unverified working blueprint, not a verified proof.
