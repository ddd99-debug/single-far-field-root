# Exact transforms of the complete signed source

Author mathematics, for the root's separate audit. Terminal lane verdict:
CHECKPOINT. RH_MODE=RETHLAS_ONLY; DEVICE=A. Required mathematical role:
gpt-6-astra/ultra; effective backend identity UNVERIFIED. No helper or verifier
calls. The original obstacle alternatives and actual QTAIL are not decided.

The principal new result is an **exact transform of the complete source**,
with a convergent formula for the complete two-radius operator. Theorem 5
also bounds an infinite part of that operator by an entire function of order
at most 1/3. Proposition 6 carries the matched amplitude through all internal
Legendre shells and the full radial operator. It does not estimate the
remaining alternating sum from below. The one first open arrow is (35).

All series and coefficients below refer to the forced actual M02 solution,
not a replacement factorial sequence. Constants are finite and depend only
on the designated radii, except where a type bound T is specified. Low input
degrees are retained. The odd output sector is sufficient for a possible
negative QTAIL result; no assertion is made about the other sector.

# Definitions and dependency boundary

Use the fixed physical frame r=k|x|, t=x dot d/|x| and rho=sqrt(1-t^2).
The prescribed incident field remains exp(irt), with coefficient one. Let
a<b be the first two positive roots of j_1, A_r=j_1'(r), alpha=a/b,
c=alpha^2, beta=b^2/a and gamma_r=b^2/r. In particular A_a<0<A_b.
The spheres are auxiliary; they are not a physical counterexample pair.

Radial functions and their normalization are

    j_l(r)=r^l sum_(v>=0) (-r^2/2)^v/[v!(2l+2v+1)!!],
    y_0=-cos(r)/r, y_1=-cos(r)/r^2-sin(r)/r,
    y_(l+1)=(2l+1)y_l/r-y_(l-1), h_l=j_l+i y_l.

Write B_l=(2l-1)!! and L_l=B_l/l!, the leading coefficient of P_l,
where P_l(1)=1. The actual first field and commutator are

    u=exp(irt)+sum c_l h_l P_l,
    v=(1-t^2)E_r(t), E_r=sum_(l>=2) X_l(r)P_l''(t),
    X_l=e_l h_l,  x_l=X_l(a), x_0=x_1=0,
    B_r(t)=v_r-(u_r)^*,
    G_r(t)=g_r(t)/rho=(E_r^*B_r-E_r B_r^*)/(i A_r).       (1)

The star conjugates Taylor coefficients; radial differentiation is taken
before wall restriction. Rotated real sequences are defined by

    i^l X_l=U_l+i V_l,  i^l [P_l]B_r=D_l+i T_l.          (2)

They are not the physical total scattering field. Uppercase D_l is not
an obstacle; lowercase Taylor coefficients introduced below are also not
scattering coefficients c_l.

# Lemma 0: actual input, bounds and low radial denominators

## statement

The forced infinite M02 system has one bounded solution x, with factorial
decay, and reconstructs (1) with v=u^* on both walls, in every degree.
All y_l(a), l>=1, are nonzero. Put Q_l=y_l(b)/y_l(a). For a finite M,

    |Q_l|<=M alpha^(l+1),
    Q_l=alpha^(l+1)[1+(b^2-a^2)/(4l)+O(l^-2)].           (3)

For r=a,b and sufficiently large l,

    U_l(r)=C_r gamma_r^(l-2)/(2l-3)!!
          [1-(2b^2-r^2)/(4l)+O(l^-2)],
    C_r=b a^2/[2r^3(1-c)],                              (4)
    V_(j+2)(r)=(a/r)^2 2 kappa_j theta_j U_j(r)/(1-c)
                                                    [1+O(j^-2)],
    kappa_j=j(j-1)/[2(2j+1)],
    theta_j=j_j(a)/y_j(a)-j_j(b)/y_j(b),
    V_(l+2)(r)/V_l(r)=gamma_r^2 b^4/(64l^6)[1+O(l^-1)]. (5)

In particular U_l,V_l are eventually positive. Globally, after adjusting
constants, U,D have factorial bounds and V,T have factorial-cubed bounds.
The sharp comparisons used only in Proposition 6 are

    D_n(a)/U_n(a)=O(n^-1),
    D_n(b)/U_n(b)=-2b(1-c)/c+O(n^-1),
    T_j(a)/V_(j+2)(a)=8j/a+O(1),
    T_j(b)/V_(j+2)(b)=-2(1-c)(2j+1)^2/(c b)+8j/b+O(1), (6)
    U_l(b)=Q_l U_l(a)[1+O(l^-8)],
    V_l(b)=Q_l V_l(a)[1+O(l^-7)].                       (7)

The functions in (1), and their needed derivatives, continue by their
actual radial series to every compact annulus with r>0.

## dependencies, reconstruction and checks

The complete supplied derivations are ACTUAL_SOURCE_PROOF.md, Lemmas 0,2,3;
TAIL_PROOF.md, Lemmas 1,2 and Propositions 3,4; and M02_COMPLETE_PROOF.md,
Lemmas 1--4, in the matching reference directory. No verdict in those
documents is a premise. The used computations were executed anew in this
lane. Here is the dependency calculation, including the places where the
sharp comparisons arise.

Let q_j=h_j(b)/h_j(a), delta_j=q_j-conj(q_j),
d_j=conj(q_(j+2))-conj(q_j), and

    p_j=kappa_j delta_j/d_j,
    t_j^op=-(kappa_(j+2)+1)delta_(j+2)/d_j,
    G_j^op=(-i)^j[j_j(b)-conj(q_j)j_j(a)]/2,
    f_j=(G_j^op-G_(j+2)^op)/d_j.

The actual equation is

    -p_(l-2)x_(l-2)+(1-t_(l-2)^op+p_l)x_l+t_l^op x_(l+2)
                                            =f_(l-2)-f_l. (8)

It follows by two parity differences from
sum_(l>=j+2,parity)(q_l-conj(q_j))x_l=kappa_j delta_j x_j+G_j^op.
This uses the exact identity
(1-t^2)P_l''=-l(l-1)P_l+2 sum_(j<=l-2,parity)(2j+1)P_j.
The plane-wave normalization follows from its coefficients
(2j+1)i^j j_j(r); these follow by Rodrigues' formula and integration by
parts. Thus (8) keeps the specified forcing.

The finite Hankel formula obtained from the radial recurrence gives

    B_l/r^(l+1)<=|h_l(r)|<=B_l/r^(l+1) exp(r^2/(l+1)),
    |j_l(r)|<=r^l/(2l+1)!! exp(r^2/[2(2l+3)]).

For j>=128, put eps_j=2*8^(2j+1)/[(2j-1)!!(2j+1)!!]. Then
|q_(j+2)/q_j|<3/4, |d_j|>|q_j|/4,
|p_j|<=4j eps_j, |t_j^op|<=4(j+6)eps_(j+2), and
eps_(j+1)/eps_j=64/[(2j+1)(2j+3)]<1/1000.
The elementary ratio bound uses alpha<3/5 and exp(2/3)<2.

Fresh exact integer-interval arithmetic in block_02_certificate.json
certifies the head 2..129 inverse norm <13, all needed finite denominators,
and the rational inequality 10^5 eps_128<10^-100. Endpoints are integers
divided by 10^110, with floor/ceiling at every product and quotient;
181 Taylor terms with twice-next-term remainders enclose sin, cos and j.
Root signs isolate exactly the first two positive tangent-branch roots.
The tail operator differs from the identity by a norm bounded as above,
including both joining couplings. The convergent geometric inverse series
therefore inverts (8) on bounded sequences. Rearranging (8) proves factorial
decay. Summing Y_j-Y_(j+2)=x_(j+2), with
Y_j=p_jx_j+t_j^op x_(j+2)+f_j tending to zero, restores the genuine parity
tails, including j=0,1. The original wall equations then reconstruct c_j.

The separately rerun radial_head_check.json certifies y_l(a)!=0 for
1<=l<=128, so no unproved low-degree extension of Q is being used. For
l>=128 the preceding estimates give |j_l/h_l|<eps_l<1 on 0<r<=8;
y_l is nonzero, negative there, and (3) follows from the same estimates.

For clarity about the high-degree inputs, the j series and reversed finite
Hankel formula give, uniformly for r in [a,b],

    j_l=r^l/(2l+1)!![1-r^2/(4l)+O(l^-2)],
    y_l=-B_l/r^(l+1)[1+r^2/(4l)+O(l^-2)].

In that reversed finite sum the coefficient is
prod_(v<s)(1-v/l)/(1-v/(2l)); its error from
1-s(s-1)/(4l) is bounded by 10(1+s)^4/l^2. Exponential moments of s
bound the summed remainder and its radial derivative. In (8), replacing
conj(q_j) by Q_j gives f0_j and x0_l=f0_(l-2)-f0_l. It yields (4).
The exact quotient identities, with eta=j_j(a)/y_j(a), are

    q_j-Q_j=-Q_j theta_j/(eta+i),
    delta_j=2i Q_j theta_j/(1+eta^2).

Subtracting the real-radial comparison in (8) first bounds x-x0 by
C K^l/(l!)^3. Its leading difference in degree j+2 is p_j x0_j:
p_j=-2i kappa_j theta_j/(1-c)[1+O(j^-2)],
|f0_j/x0_j|=O(j^-2), |x0_(j+2)/x0_j|=O(j^-2), and
theta_(j+2)/theta_j=O(j^-4). These inequalities prove (5), not merely
an unsigned comparison. Transporting X by h_l(r)/h_l(a) proves (7).

Finally put sigma_n=1/(r^2|h_n|^2), zeta_n=Re(h_n'/h_n). The Wronskian
j_n y_n'-j_n' y_n=1/r^2 gives the exact identities

    D_n=2n(n-1)sigma_n V_n+(2n+1)y_n sigma_n
        +2(2n+1)sum_(j>=n+2,parity)(-1)^((j-n)/2)
           [(zeta_j-zeta_n)U_j-(sigma_j+sigma_n)V_j],
    T_n=-2n(n-1)sigma_n U_n-(2n+1)j_n sigma_n
        +2(2n+1)sum_(j>=n+2,parity)(-1)^((j-n)/2)
           [(zeta_j-zeta_n)V_j+(sigma_j+sigma_n)U_j].     (9)

They are the real and imaginary parts of the differentiated wall
commutator, not differentiated wall restrictions. The differentiated
radial expansion gives zeta_(j+2)-zeta_j=-2/r+O(j^-2). The first V tail
in T is (8j/r+O(1))V_(j+2). At a the sigma terms are exponentially
smaller. At b the diagonal is larger by one power of j and
sigma_j(b)/theta_j=(2j+1)/b[1+O(j^-2)]. Substitution of (5) gives
exactly (6), including its bounded, rather than order-j, error. The first
U tail and the real incident term give the two D statements. Their
remaining tails are bounded geometrically using (4),(5). This also proves
the global factorial/factorial-cubed bounds just asserted.

For radial continuation, |h_l(r)/h_l(a)|<=C(a/r0)^(l+1) on any compact
annulus r0<=r<=r1; radial derivatives add polynomial factors by the ODE.
Factorial decay therefore permits all operations used here throughout
that annulus. Nothing substitutes an interior-radius numerical routine.

# Lemma 1: an exact positive angular transform

## statement

Set S_l(w)=i^(-l)P_l(iw). It is a real polynomial with nonnegative
coefficients. For any of the actual sequences Z=U,V,D,T set
F_(r,Z)(w)=sum_l Z_l(r)S_l(w), and use the lowercase letters
u_(r,n), v_(r,n), d_(r,n), t_(r,n) for their Taylor coefficients.
Then, with the rising factorial (x)_s,

    [w^n]F_(r,Z)=L_n sum_(s>=0) (n+1/2)_s Z_(n+2s)(r)/s!. (10)

All sums are absolute. In particular these Taylor coefficients retain
all lower Legendre monomials. Their degree-zero and degree-one values
are generally nonzero even though U_0=U_1=V_0=V_1=0.

For every T>gamma_r, |u_n|+|d_n|<=C_T T^n/n!, and
|v_n|+|t_n|<=C K^n/(n!)^3. Uniformly at large n,

    u_n=L_n U_n[1+gamma_r^2/(4n)+O(n^-2)],
    v_n=L_n V_n[1+O(n^-5)],
    t_n=L_n T_n[1+O(n^-5)].                            (11)

For d_n the relative error from L_n D_n is O(1/n). Consequently
d_n/u_n has the two comparisons in (6).

## proof

Expansion of Rodrigues' polynomial, or direct substitution in the
Legendre recurrence, gives

    S_l(w)=2^-l sum_(s=0)^floor(l/2)
                  (2l-2s)!/[s!(l-s)!(l-2s)!] w^(l-2s).

This proves positivity and (10), since
[w^n]S_(n+2s)/L_n=(n+1/2)_s/s!. The factorial bounds justify every
exchange of sums. For instance bounding S_l by
(|w|+sqrt(1+|w|^2))^l and using (4) gives exponential type at most
gamma_r for F_U and F_D. One can prove the displayed polynomial bound
by expanding the elementary Legendre integral representation and checking
its recurrence. The cubic-factorial estimates give
|F_V|+|F_T|<=C exp(C|w|^(1/3)). Cauchy's coefficient estimate on a radius
proportional to n^3 gives the claimed Taylor bounds. For an exponential
type strictly less than T, the same estimate and elementary factorial
bounds give C_T T^n/n!; a small slack in T absorbs polynomial factors.

For the more precise U assertion, divide (10) by L_n U_n and use (4).
The s=1 term is gamma_r^2/(4n)+O(n^-2). The sum s>=2 is O(n^-2):
uniformly, its terms are bounded by a constant times

    (gamma_r^2/4)^s (n+1/2)_s/[s!(n-1/2)_(2s)].

For s>=1, the ratio of the two rising factorials equals
1/[(n-1/2)(n+s+1/2)_(s-1)], which is at most (n-1/2)^-s.
This proves a uniform exponential-series majorant, including unbounded s.
The same argument for D gives an O(1/n) relative error using (6).
For V and T their successive two-degree ratios are O(n^-6);
multiplication by (n+1/2)_s/s! gives a tail bounded by
sum_(s>=1)(C/n^5)^s/s!, proving (11).

# Lemma 2: combine both conjugate products exactly

## statement

Let C_r(w) be the even part of G_r(iw). With derivatives now taken in w,

    C_r(w)=[F_V''(-w)F_D(w)+F_V''(w)F_D(-w)
             -F_U''(-w)F_T(w)-F_U''(w)F_T(-w)]/A_r.     (12)

All F's in a term have the indicated radius r. Define, for m>=2,q>=0,

    J_r(m,q)=m(m-1)v_(r,m)d_(r,q)
                       -(q+2)(q+1)u_(r,q+2)t_(r,m-2). (13)

If C_r=sum_n c_(r,n)w^n, then for even n>=0,

    c_(r,n)=2/A_r sum_(m=2)^(n+2)(-1)^m J_r(m,n+2-m),  (14)

and c_(r,n)=0 for odd n. This is an identity for the actual infinite
source. The finite convolution in (14) is the coefficient of a product
of entire functions; it is not a truncation of the original sequences.

## proof

Directly from (2), E_r(iw)=-(F_U''(w)+iF_V''(w)) and
B_r(iw)=F_D(w)+iF_T(w). Coefficient conjugation gives
E_r^*(iw)=-(F_U''(-w)-iF_V''(-w)) and
B_r^*(iw)=F_D(-w)-iF_T(-w). Insert these in (1) and take the even
part. Real-real and imaginary-imaginary products cancel in that part;
the remaining four products are (12). Taylor multiplication and the
change of index in the U''T term give (14), with no boundary term.
In the original basis
C_r=sum_(l odd) i^(l-1)g_(r,l)S_l', so this is precisely the odd sector
of the supplied all-shell formula, rather than a different source.

# Lemma 3: the exact radial operator in Taylor coordinates

## statement

Define the spectral operator Q by Q(S_l')=Q_l S_l', l>=1. Set
lambda_l=l(l+1). For n,j>=0 put

    delta_(n,j)=Q[lambda_(n+1),lambda_(n+3),...,lambda_(n+2j+1)], (15)

where brackets denote the ordinary divided difference of the indicated
values Q_l, and delta_(n,0)=Q_(n+1). No interpolation of Q between
integer degrees is assumed. Then

    Q(w^N)=sum_(j=0)^floor(N/2)
         N!/(N-2j)! delta_(N-2j,j) w^(N-2j),            (16)
    [w^n]Q f=sum_(j>=0) (n+2j)!/n! f_(n+2j)delta_(n,j). (17)

For every entire f with |f_n|<=C T^n/n!, (17) converges absolutely,
locally uniformly in w. It agrees with the spectral action, and

    |delta_(n,j)|<=M alpha^(n+2)
                     (1+alpha^2)^j/[(4n+10)^j j!],     (18)
    |Q f(w)|<=CM alpha^2 exp(T^2/5)exp(alpha T|w|).      (19)

Thus Q contracts exponential type by at most alpha. It is not the
ordinary dilation f(w) -> alpha^2 f(alpha w).

## proof

The differentiated Legendre equation gives

    L=(1+w^2)partial_w^2+4w partial_w+2,
    L S_l'=lambda_l S_l',
    L w^N=(N+1)(N+2)w^N+N(N-1)w^(N-2).

On either finite parity polynomial space this is triangular with distinct
diagonal entries. The matrix entry of a polynomial in L across j lower
steps is the product N!/(N-2j)! times the divided difference at those
j+1 diagonal entries. This can be proved first for 1/(z-L) by solving
its triangular equations: the entry is the product of the lower entries
divided by the j+1 factors z-lambda. Partial fractions give the divided
difference formula. Equivalently apply polynomial interpolation at the
distinct eigenvalues. Since every specified finite list Q_l has an
interpolation polynomial, this proves (16) without any analytic extension
of the Bessel order.

For nodes lambda_(n+2h+1), h=0,...,j, their pairwise distance is
2|h-k|(2n+2h+2k+3), at least (4n+10)|h-k| when h!=k.
The barycentric formula for the divided difference and (3) therefore give

    |delta_(n,j)|<=M alpha^(n+2)/(4n+10)^j
                     sum_(h=0)^j alpha^(2h)/[h!(j-h)!],

which is (18). Substituting the Taylor bound into (17) proves absolute
convergence and bounds its nth Taylor coefficient by
CM alpha^2 (alpha T)^n/n! times
exp(T^2(1+alpha^2)/(4n+10)). This proves (19).

To verify agreement with the infinite spectral action, take Taylor
polynomials of f. Their ordinary Legendre-derivative coefficients, after
the rotation w=-it, are obtained by integrating against
(1-t^2)P_l'(t); the factor is (2l+1)/(2l(l+1)). They converge for each
l. More uniformly, Taylor coefficients bounded by CT^n/n! give bounded
exponential type on the complex t-plane. Integrating an antiderivative
and using Rodrigues' formula bounds these spectral coefficients by a
common factorial sequence (the powers T may be enlarged). This is also
seen by differentiating that antiderivative l times under the integral:
its derivative on [-1,1] is bounded by a constant times (T+1)^l.
Multiplication by Q_l preserves the bound. The spectral series therefore
converges locally uniformly and passes to the same polynomial limit as
(17). This justifies the use of Q on the actual source.

For an explicit counterexample to dilation, even the simpler multiplier
q_l=alpha^(l+1) satisfies

    q(w^2)=alpha^4 w^2+(alpha^4-alpha^2)/5.              (20)

The second term is an exact lower-degree contribution. Rational checks
of (12),(16),(20) are in transform_checks.json, separate from the proof.

# Lemma 4: exact complete mismatch and the Borel test

## statement

Set

    Psi(w)=C_b(w)-Q C_a(w)=sum_(n even) k_n w^n,
    A_n=n! k_n.

Then

    A_n=n!c_(b,n)-sum_(j>=0)(n+2j)!c_(a,n+2j)delta_(n,j). (21)

All expressions are exact and absolute before their signed summation.
Psi has exponential type at most b. Up to its finite degree-126 polynomial
it equals Phi_odd(iw), with the actual odd mismatch
dgamma_l=g_(b,l)-Q_l g_(a,l), l>=129. If actual QTAIL holds, Psi has
order at most 1/2 and

    limsup_(R->infinity) log max_(|w|=R)|Psi(w)|/sqrt(R)
                                                    <=sqrt(2ab). (22)

Consequently the following would exclude QTAIL:

    limsup_(n even -> infinity) |A_n|^(1/n)>0.          (23)

Equivalently, it would suffice to prove that the Borel series
sum_(n even) A_n/zeta^(n+1), initially defined for |zeta|>b, does not
extend as a single-valued holomorphic function throughout zeta!=0.
Neither condition is asserted here.

## proof

Equation (21) is (17). Lemma 1 makes C_r of type at most gamma_r,
because the U,D factors have that type and the V,T factors have type
zero on the order-one scale. Equation (19) and alpha gamma_a=b give
the stated upper bound. The spectral identity in Lemma 2 proves the
relation to the actual dgamma_l, including every lower shell and radius.

For completeness QTAIL means rapidity of s_l h_l(a), where
s_l=dgamma_l/[j_l(b)-Q_l j_l(a)]. The denominators for l>=2 are
nonzero: the positive interior radial mode r j_1(r), up to sign, gives
nonnegativity of int_a^b (|f'|^2+(2/r^2-1)|f|^2) for f in H_0^1;
replace 2 by l(l+1)>2 to obtain strict positivity. A zero determinant
would produce a nonzero radial Dirichlet solution contradicting that
inequality. The j and h bounds give, for every N,

    |dgamma_l|<=C_N l^-N a^(l+1)b^l/[(2l-1)!!(2l+1)!!]. (24)

Combining the Legendre polynomial bound with
sum_l T^l/(l!)^2<=exp(2sqrt(T)) proves (22); polynomial factors are
absorbed by the arbitrary rapid weight. Finite polynomials do not affect
that upper bound. This is a necessary condition, not a sufficient one.

Cauchy's estimate applied on R proportional to n^2 in (22) gives
|n!k_n|^(1/n)->0. More generally, if limsup |n!k_n|^(1/n)=tau,
Taylor majorants show type(Psi)<=tau. Conversely type(Psi)<T and
Cauchy on R=n/T, together with log(n!)=n log n-n+O(log n), show
that limsup is at most T. Thus it equals the exponential type.
These elementary estimates prove (23). The reciprocal variable 1/zeta
then proves the Borel formulation: holomorphy on all of zeta!=0 gives
arbitrarily small positive exterior radii for the Laurent series at
infinity. No unsupported analytic continuation is imported.

# Theorem 5: complete central sum and an infinite small-order remainder

## statement

For even n and m>=2 define the exact matched amplitudes

    M_n(m)=1_(m<=n+2) J_b(m,n+2-m)/A_b
       -1/A_a sum_(j>=max(0,ceil((m-n-2)/2)))
          (n+2j)!/n! delta_(n,j)J_a(m,n+2j+2-m).        (25)

Then

    k_n=2 sum_(m>=2)(-1)^m M_n(m).                     (26)

Let k_n^central be the part with 2<=m<=n+2, and let
k_n^overflow be the part with m>n+2. Both define entire even functions,
and for fixed constants C,K,

    |k_n^overflow|<=C K^n/(n!)^3.                      (27)

In particular the overflow function has order at most 1/3. Positive
exponential type of Psi is equivalent to positive exponential type of
the central function. No finite number of original Legendre degrees,
angular shells, or radial degrees has been substituted for the source.

## proof

Substitute (14) in (21) and reorder. The bounds below prove absolute
convergence, so this gives (25),(26) exactly. To see the infinite remainder
bound, let k=n+2j and q=k+2-m>=0. Lemma 1, with fixed shifts and polynomial
factors absorbed into a constant H, gives

    k! |J_a(m,q)|<=C H^k binom(k+2,m)/(m!)^2.           (28)

For the first product in (13), use cubic-factorial v_m and factorial d_q.
For the second, use cubic-factorial t_(m-2) and factorial u_(q+2).
The differences between m! and (m-2)!, and all displayed derivative
factors, are polynomial in k+2; increasing H absorbs them. This proves
(28) for every m,q, including q=0,1.

For m>n+2, (m!)^-2<=((n+3)!)^-2. Summing the binomial coefficients
over m is at most 2^(k+2). Thus the absolute overflow part of A_n is
bounded, using (18), by

    C M alpha^(n+2) (2H)^n/((n+3)!)^2
       * sum_(j>=0) [(2H)^2(1+alpha^2)/(4n+10)]^j/j!.

The last series is bounded by a constant independent of n. Dividing
by n! proves (27). The same estimate without the restriction on m,
using sum binom<=2^(k+2), proves absolute convergence for all of (26).
Since Psi is entire of finite exponential type, subtracting the entire
overflow function also proves that the central series is entire.

Finally (27) implies |n!k_n^overflow|^(1/n)->0. The triangle inequality
in both directions shows that adding or subtracting this sequence
cannot change a strictly positive limsup in (23). Notice the precise
limitation: this argument makes the overflow harmless for a **positive
exponential-type test**. It does not prove the actual rapid weighted
estimate, and it does not permit its omission in a proposed positive
QTAIL proof.

# Proposition 6: the matched amplitude survives the complete transforms

## statement

Let n be even, q=n+2-m, m,q->infinity, and m/q->0. In (25), which
includes every radial j and every internal Legendre shell, set

    W_n(m)=m(m-1)v_(a,m)u_(a,q),
    Lambda=2[b/A_b-b^4/(a^3 A_a)]>0.

Then, uniformly for sufficiently large m,q with m<=n/2,

    M_n(m)=-Q_(n+1)W_n(m)
                  [Lambda/m+O(m^-2+q^-1)].            (29)

Consequently these exact amplitudes are negative on any window
delta n^(1/3)<=m<=C n^(1/3), for all sufficiently large even n.
This is not a sign or lower bound for their alternating sum (26).

## proof

Equations (4),(10),(11) give

    (q+2)(q+1)u_(r,q+2)/u_(r,q)
                   =gamma_r^2 (2q+3)/(2q-1)[1+O(q^-2)], (30)
    t_(r,m-2)/v_(r,m)
       =m(m-1)/[(2m-1)(2m-3)]
                    * T_(m-2)(r)/V_m(r)[1+O(m^-5)].   (31)

In (30), the adjacent difference of the 1/q term in (11) is O(q^-2);
the bounded O(q^-2) remainders also suffice for the asserted error.
Equations (6),(30),(31) and the d/u comparison yield

    J_a(m,q)/[m(m-1)v_(a,m)u_(a,q)]
                         =-2 beta^2/(a m)+O(m^-2+q^-1),
    J_b(m,q)/[m(m-1)v_(b,m)u_(b,q)]
                         =-2b/(c m)+O(m^-2+q^-1).      (32)

For the second line, the constant terms cancel: the T ratio contains
-2(1-c)(2m-3)^2/(c b)+8m/b+O(1), and multiplication by (30),(31)
gives -2b(1-c)/c+2b/(c m)+O(m^-2+q^-1). Subtract this from
d_q/u_q=-2b(1-c)/c+O(q^-1). This verifies both the sign and the
coefficient in (32) after the exact angular transform.

The radial transport of the Taylor coefficients satisfies

    v_(b,m)/v_(a,m)=Q_m[1+O(m^-5)],
    u_(b,q)/u_(a,q)=Q_q[1+O(q^-1)],
    Q_m Q_q/Q_(n+1)=alpha^2[1+O(m^-1+q^-1)].           (33)

The last power is alpha^2 because m+q=n+2. Using (32),(33) in the
j=0 part of (25) gives exactly the leading expression in (29).

It remains to check the entire j>=1 part, rather than discard it.
Uniformly for q>=n/2 and large m, the inner-wall estimates give

    |J_a(m,q+2j)|<=C m(m-1)v_(a,m)u_(a,q+2j)/m.

This follows from |d_s/u_s|<=C/s, the bounded derivative ratio in
(30), and t_(m-2)/[m(m-1)v_m]=O(1/m). Positivity and (4),(11) give

    u_(a,q+2j)/u_(a,q)
       <=C beta^(2j) (q+2j+1)/(q+1) * q!/(q+2j)!.

Also (n+2j)!q!/[n!(q+2j)!]<= (n/q)^(2j)<=4^j.
Using (18) and Q_(n+1) comparable to alpha^(n+2), the sum j>=1
in (25), divided by Q_(n+1)W_n(m), is therefore at most

    C/m sum_(j>=1) (C0/n)^j(1+2j/q)/j! = O(1/(mn)).   (34)

This is an actual uniform bound over every j, with the low Taylor
coefficients retained in the global definitions. It is smaller than
the error in (29). Finally positivity of v_m,u_q,Q_(n+1) and Lambda
proves the window assertion. The alternating factor (-1)^m in (26)
has not disappeared.

# The first open arrow and a failed implication

The one active first open arrow is

    limsup_(n even -> infinity)
      |2 n! sum_(m=2)^(n+2)(-1)^m M_n(m)|^(1/n) > 0.   (35)

Here every M_n(m) is the exact infinite expression (25), not its
asymptotic (29). Theorem 5 would transfer (35) to the actual infinite
mismatch, and Lemma 4 would then disprove QTAIL for this selected route.
An equivalent sufficient formulation is a nonremovable nonzero Borel
singularity of the exact central function. Its analytic continuation
or singularity has not been established.

The first unsupported line would be replacing the signed sum in (35)
by the positive magnitude of one term of (29), or by its unsigned
cubic maximal term. Neither line is used. There is also a stronger
generic warning about coefficient asymptotics: for n>=1 let
a_n=(1+(-1)^n exp(-sqrt(n)))/n!, and a_0=1. These coefficients are
positive and satisfy a_n n!=1+o(n^-N) for every N. But
sum a_n(-x)^n=e^-x+sum_(n>=1)exp(-sqrt(n))x^n/n!. The term n=floor(x)
alone has logarithm at least x-sqrt(x)-O(log x), whereas the unperturbed
transform is e^-x. This exactly refutes a general all-orders-to-signed-
growth inference. It is an auxiliary inference test, not the actual source.

No structural cancellation of the actual infinite mismatch has been
proved; none has been excluded. The proof above gives no unbounded-sequence
lower bound violating (24), and no positive rapid weighted estimate.
It also constructs no nonzero-parameter physical zero-wall family.
Even a future proof of (35) would exclude only the selected auxiliary
route, not prove original alternative A or construct alternative B.

## Reproducibility and verification boundary

RESUME.md gives exact installed-interpreter commands. Exact computations:
block_02_certificate.json, radial_head_check.json, transform_checks.json.
Rounded full-source diagnostics and all raw finite coefficients:
transform_N180_P400.json, transform_N300_P500.json, transform_N500_P600.json.
The checksums cover the code, proof packet, staged mathematical inputs and
raw logs. The source adaptations preserve the original bytes and assert
exactly one lane-name change before execution. No numerical report is a
premise of the infinite signed lower bound, which remains unproved.

The input explicitly assigns fresh candidate verification to the root.
No verification JSON or blueprint_verified.md is fabricated. This is a
substantive author checkpoint, not a verified proof of the original target.

# Target theorem: the original complete problem (unproved)

## statement

# A fixed-incidence inverse obstacle problem

Fix the already specified real number k > 0 and direction d in S^2. Work in R^3.

An admissible obstacle is a bounded open set D with C-infinity boundary and connected exterior G_D = R^3 \ closure(D). Do not assume that D itself or its boundary is connected. There is no convexity, analyticity, star-shapedness, symmetry, nesting, diameter, spectral-multiplicity or finite-parameter restriction.

The incident field is exactly p_d(x) = exp(i k x dot d), with coefficient one. For each admissible D, let U_D = p_d + u_D^s be the physical sound-soft solution: (Delta + k^2)u_D^s = 0 in G_D, U_D = 0 on boundary(D), and u_D^s satisfies the outgoing Sommerfeld radiation condition. Use the same far-field normalization for every obstacle. The measured data are the full complex function U_D^infinity(hat_x; d, k) for every observation direction hat_x in S^2.

Resolve either of these exact alternatives:

A. For every admissible D1,D2 at these fixed k,d, equality of their full complex far-field functions implies D1 = D2.

B. Construct two distinct admissible D1,D2 for these same fixed k,d and this same coefficient-one plane wave with exactly identical full complex far fields.

A real-analytic counterexample is acceptable because it belongs to the stated smooth class. A theorem restricted to a special class is only a scoped result, not alternative A. Coordinate rotations or scaling may be auxiliary normalizations only if their exact transformation back to the fixed target, including incident amplitude and far-field equality, is proved.

No replacement by a different incident field, several incidences, several frequencies, arbitrary boundary data, near-field measurements, intensity-only data, approximate equality, finite-mode matching or floating-point residual is a terminal solution. Auxiliary models may be used to test a mechanism but must be labeled as auxiliary and not substituted for the physical problem.

## proof

No proof of alternative A or construction for alternative B has been obtained.
The preceding author results concern the complete signed auxiliary source.
The first open arrow is PROOF.md (35); even its resolution would not decide
the original alternatives. This document is an unverified CHECKPOINT.
