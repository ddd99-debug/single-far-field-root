# Complete quadratic realization calculation

RH_MODE=RETHLAS_ONLY. History visibility: current input, explicitly staged
c006/c011/M61 comparison, selective retained c013 state, and this namespace's
fresh work. Requested model gpt-6-astra / ultra; effective backend UNVERIFIED.
This is an author proof packet for controller/root verification. No native
verifier is invoked here and no pending verifier result is a premise.

## 1. Exact objects and retained dependency

Set k=1 and d=e_z for this auxiliary calculation. Let a and b be the roots
of sin r-r cos r in (4.493,4.494) and (7.725,7.726), respectively. Use the
complete, unique bounded-tail solution of c006, not any finite solution:

    U0=j1(r) Psi,   Psi=theta_x+i theta_y,  t=theta_z, s2=1-t^2,
    kappa_R=j1'(R), R=a,b,
    Wp=exp(i x_z)+V,  W=Wp-U0,
    V=sum X_l h_l(r)/h_l(a) P_l(t)
       +Psi^2 sum_{l>=2} Y_l h_l(r)/h_l(a) P_l''(t).

Here j_l,y_l are real spherical Bessel functions at positive real arguments,
h_l=j_l+i y_l is outgoing, and P_l is the Legendre polynomial with P_l(1)=1.
The exact normalization of the infinite X,Y and its operator H is reproduced
in the complete support preceding this proof in PROOF.md. In particular

    (B0Y)_j=-j(j-1)Y_j+2(2j+1)sum_{l>j, l=j mod2}Y_l,
    X_l=conj((B0Y)_l)-(2l+1)i^l j_l(a),
    [B0 diag(tau)-diag(conj(tau))B0]Y
       =((2l+1)(-i)^l[j_l(b)-conj(tau_l)j_l(a)])_l,
    tau_l=h_l(b)/h_l(a), Y0=Y1=0.

The retained proof, its complete finite certificate source and data, and its
analytic infinite-tail argument establish supergeometric decay of X,Y. Our
fresh replay checks the same finite certificate. A certificate alone is not
being promoted into the infinite inverse assertion.

Define the following entire functions of t:

    K_R=sum_{l>=2} [h_l(R)/h_l(a)]Y_l P_l'',
    L_R=sum_{l>=2} [h_l'(R)/h_l(a)]Y_l P_l'',
    P_R=sum_{l>=0} [(2l+1)i^l j_l'(R)+X_l h_l'(R)/h_l(a)]P_l.

The symbol P_R denotes this function; P_l denotes a polynomial. Bars on
functions of real t mean complex conjugation. When an entire extension is
used, the bar means Schwarz reflection Q#(z)=conj(Q(conj z)). Thus products
with bars and imaginary parts below have well-defined entire extensions.

The exact first-order solution gives, on both complete spheres,

    Wp=s2 conj(K_R)+Psi^2 K_R,
    partial_r Wp=P_R+Psi^2 L_R,
    f_R=-(Psi K_R+conj(Psi)conj(K_R))/kappa_R.             (1)

The f_R are real analytic, real-valued, and zero at both poles. In P_R we
retain the incident derivative. Equivalently it is the outgoing azimuth-zero
DtN applied to s2 conj(K_R), plus the exact residual

    G_R=sum [-i(2l+1)i^l/(R^2 h_l(R))]P_l.

This last equality follows from j_l h_l'-j_l' h_l=i/R^2. No term of this
residual may be discarded in the quadratic calculation.

## 2. Full second-order boundary equation and smooth polar reduction

### Statement

Use literal radial graphs and Eulerian field derivatives:

    r_R(epsilon,theta)=R+epsilon f_R+epsilon^2 g_R/2+o(epsilon^2),
    U_epsilon=U0+epsilon W+epsilon^2 Z/2+o(epsilon^2),
    v_epsilon=(1-epsilon)U0+epsilon exp(i x_z).

The full second-order boundary problem for common outgoing Z and real smooth
g_a,g_b is equivalent to

    Z=F_R-kappa_R Psi gamma_R,
    gamma_R=g_R-2f_R-2f_R^2/R,
    F_R=(2/kappa_R){conj(Psi)conj(K_R)P_R
              +Psi[K_R P_R+s2 conj(K_R)L_R]+Psi^3 K_R L_R}. (2)

For three-sector traces Z=conj(Psi)A_R+Psi B_R+Psi^3 C_R, it is equivalent to

    Im B_R=d_R:=(2/kappa_R)Im[K_R P_R+s2 conj(K_R)L_R],
    A_R-s2 conj(C_R)=D_R
        :=(2/kappa_R)conj(K_R)[P_R-s2 conj(L_R)].          (3)

All of these are complete smooth equations, including the poles.

### Proof

Twice differentiating the composed zero trace gives

    Z+2f_R partial_r W+f_R^2 j1''(R)Psi+kappa_R g_R Psi=0.

The radial ODE at j1(R)=0 gives j1''(R)=-2kappa_R/R, and
partial_r W=partial_r Wp-kappa_R Psi. Substitution yields (2). Direct
multiplication of (1) gives the three displayed sectors. For the additive
incident path U0+epsilon plane, the adjusted acceleration would instead be
g_R-2f_R^2/R. Thus g_interpolation=g_additive+2f_R at this order; the
interpolation subtraction has not been ignored.

Put

    E_-=A_R-(2/kappa_R)conj(K_R)P_R,
    E_0=B_R-(2/kappa_R)[K_R P_R+s2 conj(K_R)L_R],
    E_+=C_R-(2/kappa_R)K_R L_R.

On -1<t<1 the residual (Z-F_R)/Psi is
e^(-2i phi)E_-+E_0+s2 e^(2i phi)E_+. It is real for every phi exactly when
E_0 is real and E_-=s2 conj(E_+). These are (3). They give the globally
smooth real reconstruction

    gamma_R=-(E_0+Psi^2 E_++conj(Psi)^2 conj(E_+))/kappa_R. (4)

There is no division by Psi in (4). Necessity extends to endpoints by
continuity. In particular the side equation requires
A_R(+-1)=(2/kappa_R)conj(K_R(+-1))P_R(+-1), not just zero trace values at a
pole. This prevents a merely vanishing residual from being mistaken for a
smooth real multiple of Psi.

There is no loss in keeping just these three sectors. Rotation about e_z
commutes with the outgoing Helmholtz problem. Project any putative solution
onto azimuths -1,1,3 and its real gamma onto 0,-2,2; equation (2) is preserved.
The real projection is still real and smooth. A smooth weight-m function
on a sphere has the form Psi^m times a smooth function of t for m>=0, or
conj(Psi)^(-m) times one for m<0. At a pole this follows from the smooth
rotation-equivariant Taylor expansion in theta_x,theta_y and the smooth
radial-variable form of its remainder; away from the poles it is ordinary
Fourier decomposition. In particular the needed coefficient functions lie
in C-infinity[-1,1]. Additional homogeneous sectors cannot change (3).

## 3. Exact central resonance compatibility

### Statement

The l=1 part of the first equation in (3) is always compatible at the two
radii for the complete c006 first-order field.

### Proof

In the Psi P_l' convention, put

    I_R=int_{-1}^1 s2 [K_R P_R+s2 conj(K_R)L_R] dt.

The coefficient of Psi at l=1 in F_R is 3I_R/(2kappa_R), since
int s2 dt=4/3. The imaginary current Im(conj(Wp) grad Wp) has zero divergence
in a<r<b: use (Delta+1)Wp=0. Integrating its radial flux, and then integrating
the azimuth, proves

    Phi=R^2 int_{S2} Im(conj(Wp)partial_r Wp)domega
        =2pi R^2 Im I_R, R=a,b.                         (5)

The two terms of I_R are exactly the zero azimuth part of the full product.
This cancellation is therefore an all-mode identity, including G_R. It is
not a numerical small residual. The subtraction Wp-U0 gives the same flux
at these spheres, since conj(Wp) kappa_R Psi is real by (1).

At a j1 root, the Wronskian gives kappa_R y1(R)=-1/R^2 and h1(R)=i y1(R).
Writing Z's central dipole as c1 h1(r)Psi, equation (3) says

    y1(R) Re c1=3 Im I_R/(2kappa_R).

Both equations hold with Re c1=-3Phi/(4pi), by (5). Im c1 is free and may
be set to zero; the corresponding real part of B_R is absorbed by gamma.
This solves the central resonance. The complete supporting resonance proof
also derives Phi=||V_infinity||_L2^2-4pi Im V_infinity(e_z), and verifies the
dipole projections and interpolation factors by exact rational algebra.
No optical-theorem assertion Phi=0 is used.

## 4. Exact realization of all coupled side modes

### Statement

For any two entire functions D_a,D_b, the side equation in (3) has a common
outgoing solution in azimuths -1 and 3, with entire angular coefficient
functions at a and b. In the tail coordinates below its inverse has norm
less than 2000 on l-infinity. This applies to the actual entire D_R in (3).

### Angular identity and operator

For every l>=3 one has the exact polynomial identity

    s2 P_l'''=-(l-1)(l-2)P_l'
                   +4 sum_{1<=j<l, j=l mod2}(2j+1)P_j'.  (6)

To prove it, differentiate the B0 polynomial identity in Section 1's
retained proof and combine it with the differentiated Legendre ODE
s2 P_l'''=4tP_l''-[l(l+1)-2]P_l'. Subtraction first yields
tP_l''=(l-1)P_l'+sum_{j<l,same parity}(2j+1)P_j'; substitution gives (6).
The j=0 differentiated polynomial is zero. This proves every degree;
EXACT_SIDE_ALGEBRA.json additionally checks degrees 3 through 150 exactly.

Let B1 be the matrix in (6). Expand the side outgoing field using inner
trace coefficients x_l for conj(Psi)P_l', l>=1, and y_l for Psi^3 P_l''',
l>=3. Thus A_a=sum x_l P_l', C_a=sum y_l P_l''', and the corresponding
outer coefficients are tau_l x_l and tau_l y_l. This y is a new side
unknown, distinct from the retained first-order Y.

Write D_R=sum D_{R,j}P_j'. These coefficients decrease supergeometrically.
Here is one elementary justification of that fact. An entire function's
Taylor polynomial of degree n approximates it on [-1,1] with error at most
C_r r^(-n) for every fixed r>1, by the Cauchy estimate on a larger circle.
Orthogonality to polynomials of degree below j-1 bounds its P_j' coefficient
by a polynomial in j times that error, with weight s2. Since r is arbitrary,
the coefficients decrease supergeometrically. Conversely this decay yields
locally uniform entire convergence of the polynomial series.

At a the side equation is x=D_a+B1 conj(y). Eliminating x at b and
conjugating yields

    [B1 diag(tau)-diag(conj(tau))B1]y
           =diag(conj(tau))conj(D_a)-conj(D_b)=:t_j.      (7)

Set R_j^side=t_j/[4(2j+1)] for j>=1, and

    d_j^side=(j-1)(j-2)/[4(2j+1)], d_1^side=d_2^side=0,
    delta_j=tau_j-conj(tau_j), e_j=tau_j-conj(tau_{j-2}),
    S_j=sum_{l>=j,same parity} y_l, y_j=S_j-S_{j+2}, j>=3.

Define Hside by

    (Hside S)_j=[1+d_j^side delta_j/e_j
                     +d_{j-2}^side delta_{j-2}/e_j]S_j
      -d_{j-2}^side delta_{j-2}S_{j-2}/e_j
      -(1+d_j^side)delta_j S_{j+2}/e_j,
    q_j^side=(R_{j-2}^side-R_j^side)/e_j.                (8)

Absent S1,S2 terms have zero coefficients. If L_j is row j's residual of
(7) divided by 4(2j+1), then direct subtraction gives

    L_{j-2}-L_j=e_j(Hside S)_j-(R_{j-2}^side-R_j^side).  (9)

Indeed L_j=sum_{l>j}(tau_l-conj(tau_j))y_l
-d_j^side delta_j y_j-R_j^side. The tail-sum substitution proves (9) by
telescoping. Exact arbitrary rational tests also check the subtraction;
conjugate tau was even allowed to be independent in those normalization
checks. We will obtain L_j->0, so the two low rows j=1,2 are recovered.

### Finite inverse and the whole tail

Put D_l^odd=(2l-1)!!, E_l^odd=(2l+1)!! and
H_l^*=8^(2l+1)/(D_l^odd E_l^odd). The retained all-index Hankel proof gives,
for j>=128 and q=a/b in (1/2,3/5),

    |e_j|>q^(j-1)/5,
    |delta_j/e_j|<15 H_j^*,
    |delta_{j-2}/e_j|<40 H_{j-2}^*.

Since 0<=d_j^side<=j/4, precisely the same row estimate gives

    ||(Hside-I)_j||_row <=30j H_{j-2}^*.                (10)

This reuse is of the elementary radial inequalities, not of the first-order
finite inverse. A new finite computation was necessary and was performed.
The new blocks have odd indices 3,...,129 and even indices 4,...,130, 64
indices each. certify_side_operator.py uses the exact retained root boxes
with 768-bit Arb/Acb arithmetic; it proves e_j excludes zero in those rows
and all 128 row sums of the enclosed inverse matrices are less than 1000.
Every row enclosure is retained in SIDE_OPERATOR.json and the identical
SIDE_OPERATOR_REPLAY.json.

Let H0 equal those two finite blocks and the identity on omitted indices.
The first omitted row is 131. The exact ratio
H_{l+1}^*/H_l^*=64/[(2l+1)(2l+3)] shows all omitted row norms in (10) are
bounded by 30*131 H_129^*. The two finite-to-tail entries at rows 129 and
130 are bounded by 15(1+j/4)H_j^*, also smaller than that number. The
certificate verifies in rational arithmetic

    30*131 H_129^*<10^(-200),
    ||H0^-1||<1000, ||H0^-1(Hside-H0)||<1/2.

The convergent Neumann series on l-infinity therefore gives the full
inverse with norm less than 2000. It also proves every needed e_j nonzero,
using the finite checks and the all-tail lower bound.

The forcing qside is supergeometric: D coefficients are supergeometric,
tau has at most geometric growth, and 1/e_j has at most geometric growth.
The unique bounded solution S then satisfies, for j>=128,

    |S_j|<=|q_j^side|+30j H_{j-2}^* ||S||_infinity.

It too is supergeometric, as are y and x=D_a+B1 conj(y). Hence all angular
and radial derivatives converge, L_j tends to zero, and (9) recovers every
row of (7). The smooth inner traces have a unique outgoing spherical
Poisson solution with exactly these modal coefficients; this proves the
outgoing property without an unjustified interchange at r=infinity.
Its A_R,C_R are entire. Equation (3), including its endpoint identities,
now holds. This establishes every coupled side mode and pole condition.

## 5. The only remaining equation: a precise central range criterion

### Statement

Define the real coefficients of the actual d_R in (3) by

    d_{R,l}=(2l+1)/[2l(l+1)] int_{-1}^1 s2 d_R(t)P_l'(t)dt,
    d_R=sum_{l>=1} d_{R,l} P_l'.                        (11)

For each l>=2 put T_l=y_l(a)j_l(b)-y_l(b)j_l(a) and define

    u_l=[d_{a,l}j_l(b)-d_{b,l}j_l(a)]/T_l,
    v_l=[y_l(a)d_{b,l}-y_l(b)d_{a,l}]/T_l,
    c_l=u_l+i v_l, z_l=c_l h_l(a).                     (12)

Every T_l is nonzero for l>=2. The complete second-order boundary problem
(2) has a common smooth outgoing Z and real smooth g_a,g_b if and only if

    for every integer M>=0, sup_{l>=2} l^M |z_l|<infinity. (13)

Condition (13) is not proved for the actual load, nor is its negation.

### Proof of radial nonresonance

The finite Acb certificate FULL_LOAD_FINAL.json encloses the nonzero annular
determinants j_l(a)y_l(b)-j_l(b)y_l(a) for l=0,2,3,4,5,6,7. It uses exact
root boxes refined by sign-certified bisection. For l>=8, a zero determinant
would give a nonzero radial Helmholtz solution w with w(a)=w(b)=0. Integration
of its ODE yields

    int_a^b [r^2 |w'|^2+l(l+1)|w|^2]dr
          =int_a^b r^2 |w|^2 dr <=b^2 int_a^b |w|^2 dr.

But l(l+1)>=72>b^2, a strict inequality checked already by b<7.726. This
is impossible. Thus the only resonant angular degree is l=1; its three
azimuths do not create an additional determinant zero. The side system
has handled the m=-1 member, and m=0 is absent from the forcing.

### Proof of the criterion

Write Z's central component as Psi sum c_l h_l(r)P_l'. Then (3) is exactly

    y_l(R) Re c_l+j_l(R) Im c_l=d_{R,l}, R=a,b.

At l>=2 its unique solution is (12); at l=1 Section 3 supplies the
compatible value with free Im c1. No other azimuth changes these equations.

Use normalized surface measure domega/(4pi). The squared norm of
Psi P_l' is l(l+1)/(2l+1). Orthogonality follows either from associated
Legendre orthogonality or directly from the Legendre ODE integrated once
by parts. A smooth spherical trace has rapidly decreasing coefficients
in this basis: repeatedly integrate against the self-adjoint spherical
Laplacian, with eigenvalue l(l+1), and use Cauchy-Schwarz and the displayed
polynomial norm. This proves necessity of (13).

Conversely (13) gives a C-infinity central trace, since every fixed
derivative of Psi P_l' is polynomially bounded in l on S2. Its outgoing
spherical Poisson solution has precisely the c_l in (12). The radial
ratios and every fixed radial derivative are bounded by a fixed power of
l on compact radial intervals [a,R0]. This follows from the positive
Hankel-square identity below and h_l'=h_{l-1}-(l+1)h_l/r. Thus it is smooth
up to a and its trace at b obeys the second equation. Add the side solution
of Section 4 and reconstruct g from (4) and gamma=g-2f-2f^2/R. The central
function E0 is real and smooth, the other coefficient functions are entire,
and the pole condition is exact. This proves sufficiency for the complete
boundary problem. It does not assert a nonlinear path from a formal jet.

## 6. A coefficient certificate for the ENTIRE quadratic load

### Statement

For the actual infinite c006 first-order tangent fixed in Section 1, the
coefficient defined by (11)-(12) at l=200 satisfies

    |c_200 h_200(a)|>10^320,       |c_200|>10^18.         (14)

Consequently any solution of the full second-order problem must satisfy

    ||g_a||_{L2(S2,domega/(4pi))}>10^319.               (15)

These are conditional necessary bounds on the actual quadratic realization.
They neither negate (13) nor imply that a smooth g cannot exist.

### 6.1 Finite computation and exact infinite solution error

The executable source is certify_second_order_load.py, which invokes
probe_second_order.py at N=448 and 4096-bit Arb/Acb precision. Let SN be the
exact principal finite H solve on j=2,...,N, extended by zero. Its entries
are enclosed in balls by the finite solver; it verifies ||SN||<10^6. The
finite solve is not claimed to equal the infinite solution S.

For the following estimates write D_l=(2l-1)!!, E_l=(2l+1)!! and

    J=N+1=449, A_j=16^j/D_{j-1},
    H_l^*=8^(2l+1)/(D_l E_l), epsilon_j=30j H_{j-2}^*.

For all j>=J, the exact first-order forcing obeys |q_j|<=A_j. To see this,
|tau_l|<=1 by the positive Hankel-square formula (each power of r decreases
as r increases), and |j_l(r)|<=r^l/E_l. Hence
|R_l|<=3*8^l/(2E_l), a deliberately loose bound. The retained inequality
|e_j|>q^(j-1)/5, q>1/2, gives

    |q_j| <= (15/256)[1+64/((2j-1)(2j+1))] A_j < A_j.

All rows <=N of H SN-q vanish exactly. An omitted row's residual is at
most A_j+epsilon_j*10^6. Both sequences decrease beyond J, so the complete
first-order inverse bound <2000 gives

    ||S-SN|| <= eta:=2000(A_J+epsilon_J*10^6)<1,
    ||S||<=B:=10^6+1,
    |S_j|<=A_j+epsilon_j B for every j>=J.              (16)

The last line uses a tail row of the exact equation HS=q. This is an
explicit bound for every omitted index, independent of floating agreement.

For p=0,...,5, the exact ratios

    A_{j+1}/A_j=16/(2j-1),
    epsilon_{j+1}/epsilon_j=((j+1)/j)*64/[(2j-3)(2j-1)]

show the weighted ratios ((j+1)/j)^p times these are below 1/2 for j>=J.
The program checks them at J in rational arithmetic; the factors decrease
thereafter. With Yj=Sj-Sj+2 and YNj=SNj-SNj+2, it follows that

    sum_{j>=2} j^p |Yj-YNj| <= M_p,
    M_p=2eta sum_{j=2}^N j^p
            +4 J^p(A_J+epsilon_J B).                  (17)

Indeed the finite differences are at most 2eta, while the tail difference
sum is at most twice the tail sum for S; the geometric bound supplies the
second factor two. This accounts also for the last two finite indices.

### 6.2 Uniform errors of K,L,P

The exact positive identity for real r>0 is

    |h_l(r)|^2=sum_{m=0}^l
      [(2m)!(l+m)!/(2^(2m)(m!)^2(l-m)!)] r^(-2m-2).    (18)

Its leading term is D_l^2 r^(-2l-2). Comparing coefficients at degrees l
and l-1 proves |h_{l-1}(r)|<=|h_l(r)|: for 0<=m<=l-1 their coefficient
ratio is (l+m)/(l-m)>=1, and the lth coefficient is additional positive.
Together with the derivative recurrence and R=a,b>1 this gives

    |h_l(R)/h_l(a)|<=1,
    |h_l'(R)/h_l(R)|<=l+2.                            (19)

Equation (18) is NIST DLMF, paper_id=NIST_DLMF_Ch10,
theorem_id=10.49.18 with 10.49.17 defining its coefficient, arXiv_id=none.
It is applied only to integer l>=0 and real positive r, with h=j+i y;
the right side is then j_l^2+y_l^2. Its finite polynomial identity is also
obtained by multiplying the terminating outgoing spherical Hankel formula
by its conjugate. The complete retained support derives its quantitative
tail bounds rather than using asymptotic equality as an inequality.
Primary source: https://dlmf.nist.gov/10.49.E18 .

On [-1,1], |P_l|<=1: in the elementary Laplace integral for
P_l(cos theta), the integrand (cos theta+i sin theta cos phi)^l has modulus
at most one. Expanding its binomial integral verifies the Legendre formula.
The telescoping derivative identity P_l'=sum_{j<l,l-j odd}(2j+1)P_j gives
|P_l'|<=l(l+1)/2. Applying that identity again bounds |P_l''| by l^4 for
l>=2. No estimate of an uncomputed derivative tail is assumed. Thus (17)-(19)
give errors

    ||K_R-KRN||_sup<=eK:=M4,
    ||L_R-LRN||_sup<=eL:=3M5.                          (20)

For P_R the B0 correction error has bound
sum_l(l+2)|(B0(Y-YN))_l|<=20 sum_j j^3 |Yj-YNj|.
One can check each column directly: its diagonal contributes
(j+2)j(j-1)<=2j^3, and its at most j lower entries have total weighted
absolute value at most 4j^3; the constant 20 is more than sufficient.

There is also an omitted incident derivative and its omitted -p_l(a)
outgoing correction, since P_R includes both. The recurrence for j_l'
and the integral bound |j_l(R)|<=R^l/E_l bound their lth combined magnitude
by 12 l^2 8^l/D_l for l>=J. Explicitly
|j_l'|<=|j_{l-1}|+(l+1)|j_l|/R<=2*8^l/D_l;
multiplying by 2l+1 is at most 6l*8^l/D_l. The outgoing correction is at
most (l+2)a^l/D_l<=3l*8^l/D_l. Their sum is below the stated majorant.
Its successive weighted ratio is below 1/2 beyond J, checked rationally.
Consequently

    ||P_R-PRN||_sup<=eP:=20M3+24 J^2 8^J/D_J.          (21)

This is where silently replacing P_R by an outgoing DtN term would fail.

### 6.3 Complete product and projection error

The finite computation forms the entire polynomial expression

    dRN=(2/kappa_R)Im[KRN PRN+s2 conj(KRN)LRN],

with both terms, in Acb polynomial arithmetic. It converts this full
polynomial into the derivative-Legendre basis by triangular elimination;
the exactly canceled leading coefficient is removed at each step. The
balls enclose the exact coefficients of that finite polynomial, so this
operation is not an approximate least-squares projection.

Certified finite majorants are

    KN=sum_{l=2}^N l^4 |YN_l|,
    LN=3 sum_{l=2}^N l^5 |YN_l|,
    PN_R=sum_{l=0}^N |(2l+1)i^l j_l'(R)+XN_l h_l'(R)/h_l(a)|.

The first two deliberately bound either radius by the same sum. Expanding
the two differences of products, using (20)-(21) and |s2|<=1, proves

    ||d_R-dRN||_sup<=ec_R,
    ec_R=(2/|kappa_R|)[eK(PN_R+LN)+KN(eP+eL)+eK(eP+eL)]. (22)

From (11), |P_l'|<=l(l+1)/2 and the trivial integration bound by 2,

    |d_{R,l}-dRN_l| <= (2l+1)ec_R/2.                  (23)

This very loose error is added as an Arb radius to the complete finite
coefficient at l=200. The exact two-by-two system (12), including both
radius loads, is then inverted in ball arithmetic. Both determinant and
solution are recorded, rather than inferring a sign from one product term.

### 6.4 Actual certified output and norm implication

FULL_LOAD_FINAL.json and its fresh replay record eta about 5.375*10^(-585),
ec_a about 8.899*10^(-563), and ec_b about 1.506*10^(-562). The complete
coefficient balls have d_a,200 about -1.1092*10^(-193) and d_b,200 about
5.4077*10^(-241), with the tail and arithmetic error radii included. The
forced inner coefficient has real part about 2.25309*10^321; the outgoing
coefficient has imaginary part about 6.39791*10^18. These decimal summaries
are explanatory only; the assertions (14) use the entire balls, without
rounding to floating-point values. The certificate exits zero only after
both strict bounds and every other stated inequality succeed.

The same complete estimates show ||F_a||_sup<10^100 and
||2f_a+2f_a^2/a||_sup<10^100, and certify |kappa_a|<1. Orthogonality implies

    ||Z(a dot)||_normalized_L2
       >=|z_200| sqrt(200*201/401)>=|z_200|>10^320.

Equation (2), |Psi|<=1, and gamma=g-(2f+2f^2/a) then imply

    ||g_a|| >= (||Z||-||F_a||)/|kappa_a|
                        -||2f_a+2f_a^2/a|| >10^319.

Thus (15) follows for every full solution, including any additional
homogeneous sectors: orthogonality prevents them from reducing the required
central coefficient. A finite huge norm is still compatible with smoothness.

## 7. Exact opposing mechanisms and the first unsupported line

### Entire compatible loads can fail central smooth realization

Consider auxiliary data in (3), not claimed to arise from the physical
quadratic product: set the side loads zero and let

    d_a=0, d_b=sum_{l>=8} j_l(b)P_l'.                   (24)

These are real on [-1,1] and entire, by the factorial bound for j_l and the
polynomial bounds on every complex compact set. The l=1 flux condition is
zero on both sides. Formula (12) nevertheless yields

    v_l=1/[1-y_l(b)j_l(a)/(y_l(a)j_l(b))] ->1.

For fixed positive r, j_l(r)=r^l/E_l(1+O(1/l)) and
y_l(r)=-D_l r^(-l-1)(1+O(1/l)). These follow from the integral series and
(18): the normalized j integral is 1+O(r^2/l); (18) gives the magnitude
of y after subtracting j^2. Its negative sign follows by continuity from
small r, since for sufficiently large l the j bound is smaller than the
leading |h| bound uniformly on 0<r<=b, so y cannot vanish there. The ratio
in brackets is q^(2l+1)(1+O(1/l))->0. Hence |c_l h_l(a)| grows at least
factorially for all sufficiently large l. This disproves sufficiency of
entireness plus the low flux condition for arbitrary central loads.

### Finite huge coefficients can still be realized

Conversely, for arbitrary finite central data satisfying the l=1 condition,
(12) and the chosen resonant c1 give a finite outgoing harmonic sum. Choose
the side data zero, and take real gamma from the real part of B via (4).
These are smooth solutions for those data, however large any chosen trace
coefficient is. In particular a degree-200 coefficient exceeding 10^320
is no obstruction by itself. Polynomial truncations of (24) are all
realizable and converge with every derivative, even locally uniformly as
entire functions, to the nonrealizable data (24). The central range in
entire compatible loads is therefore proper and not closed, although its
finite polynomial data are dense. This is an exact mechanism of loss of
regularity, not a proof that the actual physical load lies outside the range.

### Actual high-degree evidence and what it does not prove

The retained finite probes N=64,96,224,448 evaluate the complete quadratic
polynomials before projection. They show stable forced inner log10
magnitudes about 14.85 at l=20, 41.40 at 40, 102.56 at 80, 206.81 at 140,
and 321.35 at 200. Outgoing coefficients in the N=448 probe remain large
through l=400. These probes are diagnostic truncations; only (14)-(15)
have the all-tail certificate proved above.

The first-order asymptotic Y_l~C(-i)^l(b^2/a)^l/(2l-3)!! cannot simply
be squared: central forcing contains products with conjugate phases and
their sums, and then a two-radius subtraction. Even leading exponential
indicators may cancel. The exact l=1 cancellation is opposing evidence
against inferring an obstruction from a nonzero individual term. No
all-l lower bound for the complete central sequence was obtained here.

The first unresolved arrow for this calculation is precisely:

    the exact infinite coefficients (11)-(12) of the actual complete load
      => either rapid decrease (13), or a proved infinite subsequence
         that violates (13).

A proof of either side would settle this fixed tangent's second-order
realization question. The present certificate rules out bounded-acceleration
ansatze below (15), but the original problem has no such bound. Adding one
would change the question and is not done here.

## 8. Primary sources and imported statements

The complete retained first-order proof in PROOF.md is an explicit author
dependency with its computations and tail argument, not an unnamed black
box or a historical verifier label. Its first-order physical interpretation
uses Kirsch, *The domain derivative and two applications in inverse
scattering theory*, Inverse Problems 9 (1993), 81-96,
paper_id=Kirsch1993_IP9_81, theorem_id=Theorem 2.1, arXiv_id=none. The applied
statement is: for a real C2 deformation of a C2 sound-soft obstacle at fixed
k and fixed incident plane, the far-field directional derivative is the
far field of the unique outgoing Helmholtz solution with boundary trace
minus normal velocity times the base total-field normal derivative. The
retained proof explicitly extends this by linearity to the varying smooth
incident field. The complete fixed-domain proof on printed pp.83-87 was
read by the bounded helper from its fresh primary PDF, retained here at
resonance/KIR93.pdf and .txt. Tangential vector-field injectivity is not
imported. This first-order result does not establish second-order solvability.

Primary URL: https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf .
For Sections 2-7 one can simply take the explicit analytic Wp and f from
Section 1; the conditional second-order boundary calculation is a direct
Taylor and Helmholtz computation and needs no imported C2 shape-existence
theorem. Bao-Ma-Lai-Li, arXiv:2501.03719, Dirichlet Theorem 3.3 and acoustic
Section 5.1, were read by the helper as context, not used as existence,
convergence, or convention-changing premises. Hagemann-Hettlich's 2020
electromagnetic second-shape-derivative preprint was inspected for method
comparison; its Maxwell/conductor assumptions do not instantiate this
scalar problem and no theorem from it is imported. Native theorem searches
returned unrelated operators; absence of a retrieved theorem is no evidence
of falsity. All mathematical conclusions above are derived here or in the
fully retained c006 support.

## 9. Combined scoped theorem and original-goal coverage

### Statement

For the exact infinite c006 complex-dipole first-order direction and the
actual interpolation path fixed in Section 1, the full quadratic boundary
equation is (2). Its central dipole compatibility cancels by conserved flux.
Its coupled side sectors admit the complete smooth polar-safe outgoing
solution of Section 4. Its full smooth second-order realization is equivalent
to the single precise rapid-decrease criterion (13), with all nonresonant
coefficients given by (11)-(12). The actual complete load obeys the certified
necessary bounds (14)-(15). Entireness, low flux compatibility, and finite
mode realization alone are insufficient to decide (13), as the exact
opposing constructions show.

### Proof

Sections 1-8 establish every component, with the complete retained support,
new analytic tail bounds, and exact-arithmetic execution artifacts specified
there. No inference from a finite spectrum to (13) has been made.

### Scope and physical transformation

Given the fixed original k,d, choose an orthogonal rotation Q with Qe_z=d
and set y=k Q^T x. Compose all dimensionless fields with y. The physical
plane at epsilon=1 is exactly exp(i k x dot d), with coefficient one.
The physical radii, radial velocities and accelerations are a/k,b/k,
f_R/k,g_R/k; outgoing far fields in the e^(ikr)/r normalization are the
dimensionless far fields evaluated at Q^T hat_x and divided by k. Thus
equality, if ever established, is preserved. The bound on physical radial
acceleration is correspondingly greater than 10^319/k in angular L2.

The base balls are distinct admissible nested obstacles for the auxiliary
incident U0. They have bounded smooth boundaries and connected exteriors.
Any actual smooth radial graph path with finite derivatives remains
admissible and strictly nested for sufficiently small epsilon; this fact
does not guarantee that the needed path exists. There is no physical
single-plane equal-data pair here. Even a solution of (13) supplies only
a second-order boundary jet, requiring subsequent nonlinear persistence
and continuation to epsilon=1 with admissibility. A failure of (13) would
exclude only this fixed tangent, not unrestricted uniqueness alternative A.
Neither alternative A nor B of the exact original problem is proved.
