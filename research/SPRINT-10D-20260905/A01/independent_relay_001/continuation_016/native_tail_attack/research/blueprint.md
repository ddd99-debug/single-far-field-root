# Sharp radiation remainder and the actual quadratic obstruction

Author candidate for separate root audit. No helper or verifier was called.
RH_MODE=RETHLAS_ONLY; DEVICE=A; required model policy gpt-6-astra/ultra;
effective backend identity remains UNVERIFIED. History visibility: original
target first, independent native-memory assessment second, matching selected
references third, then public retrieval and this lane's work.

This is an infinite-degree attack on the original actual quadratic QTAIL.
It constructs no higher wall jet and changes no incident path. The original
fixed-plane alternatives are not resolved. The new positive results below
concern the actual selected first derivative, its sharp radiation remainder,
and necessary conditions for its actual nonlinear source. In particular,
the nonzero remainder theorem is NOT a nonrapid-tail theorem for QTAIL.

# Definitions

Use the fixed physical frame (e1,e2,d), r=k|x|, t=x dot d/|x| and
rho=sqrt(1-t^2). Thus p=exp(irt) is precisely the coefficient-one prescribed
plane wave. Let a<b be the first two positive zeros of j1 and A_r=j1'(r).
The seed j1(r)rho exp(i phi) is auxiliary. No physical normalization changes.

The radial normalization, Legendre polynomials P_l(1)=1, and associated
functions R_l^(m)=rho^m P_l^(m) are as in the matching PROOF.md. Explicitly,

    j_l(r)=r^l sum_{v>=0}(-r^2/2)^v/[v!(2l+2v+1)!!],
    y_0=-cos(r)/r, y_1=-cos(r)/r^2-sin(r)/r,
    y_(l+1)=(2l+1)y_l/r-y_(l-1), h_l=j_l+i y_l.

Set B_l=(2l-1)!!, alpha=a/b, c=alpha^2, beta=b^2/a and
C_a=(b/a)/[2(1-c)]. Throughout, l tending to infinity means every integer
degree, not a fitted or selected finite subsequence. O-constants depend only
on the fixed a,b (and, when indicated, a fixed radius). The proofs give
uniform remainder inequalities, not merely a formal asymptotic expansion.

Write q_l=h_l(b)/h_l(a), delta_l=q_l-conjugate(q_l),
d_l=conjugate(q_(l+2))-conjugate(q_l), and

    kappa_l=l(l-1)/[2(2l+1)],
    p_l=kappa_l delta_l/d_l,
    t_l=-(kappa_(l+2)+1)delta_(l+2)/d_l,
    G_l=(-i)^l [j_l(b)-conjugate(q_l)j_l(a)]/2,
    f_l=(G_l-G_(l+2))/d_l.                         (1)

The actual selected outgoing first field is

    F=u+v exp(2i phi),
    u=p+sum c_l h_l P_l,
    v=sum_(l>=2) e_l h_l rho^2 P_l'',
    x_l=e_l h_l(a), x_0=x_1=0.                    (2)

Here the c_l are scattering coefficients, distinct from the constant c.
At r=a,b, v=conjugate(u). Put X_l(r)=e_l h_l(r) and
E_r(t)=sum X_l(r)P_l''(t), so v=rho^2 E_r.

# Lemma 1: the actual infinite M02 solution is well defined

## statement

Equations (1)--(2) determine one bounded x, and it is factorial:
|x_l|<=C K^l/l!. It obeys, in every degree l>=2,

    -p_(l-2)x_(l-2)+(1-t_(l-2)+p_l)x_l+t_l x_(l+2)
                                      =f_(l-2)-f_l.       (3)

The reconstructed c_l h_l(a) are also factorial. Both walls satisfy the
full equation v=conjugate(u), including degrees zero and one and both poles.

## dependencies and proof

Here is the part of the matching author argument actually used, reconstructed
with this lane's freshly executed exact M02 arithmetic. The Legendre equation
and tP_l'=lP_l+sum_(j<=l-2, parity)(2j+1)P_j give

    rho^2 P_l''=-l(l-1)P_l
                       +2 sum_(j<=l-2, parity)(2j+1)P_j.  (4)

Project the two wall equations and eliminate conjugate(c_j). The result is

    sum_(l>=j+2, parity)(q_l-conjugate(q_j))x_l
                                  =kappa_j delta_j x_j+G_j. (5)

The incident plane coefficients are (2j+1)i^j j_j(r), obtained by Rodrigues'
formula and j integrations by parts. The identity
j_j(b)-conjugate(q_j)j_j(a)=delta_j h_j(a)/2 checks (1)'s normalization.
Subtract adjacent parity equations twice to obtain (3).

The following radial estimates follow by multiplying the finite h formula
in Lemma 2 and using the displayed j series:

    |h_l(r)|^2=r^-2 sum_(v=0)^l (l+v)!/(l-v)!
                                  * (2v)!/[v!^2(2r)^(2v)],
    B_l/r^(l+1)<=|h_l(r)|<=B_l/r^(l+1) exp(r^2/(l+1)),
    |j_l(r)|<=r^l/(2l+1)!! exp(r^2/[2(2l+3)]).             (6)

For example, the positive coefficients in the first formula satisfy
C_0=1 and C_(v+1)=(2v+1)[l(l+1)-v(v+1)]C_v/[2(v+1)].
Comparison of terms descending from C_l=B_l^2 gives (6).
For j>=128 define

    eps_j=2*8^(2j+1)/[(2j-1)!!(2j+1)!!].

The bounds 4<a<9/2, 77/10<b<8, alpha<3/5 and (6) imply

    |q_(j+2)/q_j|<3/4, |d_j|>|q_j|/4,
    |delta_j/q_j|<=4 eps_j,
    |p_j|<=4j eps_j, |t_j|<=4(j+6)eps_(j+2),
    eps_(j+1)/eps_j=64/[(2j+1)(2j+3)]<1/1000.           (7)

The first ratio follows from (9/25) exp(2/3)<18/25; the other inequalities
are direct quotient and reverse-triangle estimates. The actual forcing f
is factorial since |q_j|^-1<=C(b/a)^(j+1). All quantities in the head
2..129 and d_0..d_131 were evaluated with integer interval arithmetic in
this lane's certify_blocks.py 02. The root enclosures, every interval LU
pivot, and row bounds are preserved in evidence/block_02_certificate.json.
The complex coefficient-l1 inverse bound is strictly less than 13.

For completeness the computational rules are endpoints in Z/10^110,
integer floor/ceiling on every multiplication and division, complex division
through a strictly positive enclosed squared modulus, and 181 Taylor terms
for sin/cos and j with a twice-next-term remainder. Roots are isolated by
opposite signs of sin r-r cos r, and uniqueness on their tangent branches.
There is no floating-point premise in this head certificate.

Let A0 be that principal block plus the identity on degrees >=130. On
bounded complex sequences, with coefficient norm |Re|+|Im|, (7) gives
||A-A0||<=10^5 eps_128<10^-100, including both joining directions.
The exact rational inequality was recomputed. Thus
||A0^-1(A-A0)||<10^-94, using the weaker certified bound 10^6, and the
geometric inverse series converges. Rearranging (3) bounds x_l by its
factorial forcing plus a constant times (l+6)eps_(l-2); hence x is factorial.

No integration constants at infinity are dropped: put
Y_j=p_j x_j+t_j x_(j+2)+f_j. Equation (3) gives
Y_j-Y_(j+2)=x_(j+2); Y_j tends to zero. Summing proves
Y_j=sum_(l>=j+2, parity)x_l, including j=0,1. The residual of (5) is then
constant in each parity and tends to zero. Finally

    conjugate(c_j)=[-j(j-1)x_j
                +2(2j+1)sum_(l>=j+2, parity)x_l
                -(2j+1)(-i)^j j_j(a)]/conjugate(h_j(a))    (8)

restores both walls. Factorial tails remain factorial. Equations (4),(8)
give v=conjugate(u) on the whole sphere. In particular u has the same
rho^2 polar factor as v. This checks the dependency actually used below;
M13, M24, M35 and the third/fourth jets are not premises of this paper.

# Lemma 2: radial asymptotics with uniform remainders

## statement

For fixed r in [a,b], uniformly as l tends to infinity,

    j_l(r)=r^l/(2l+1)!! [1-r^2/(4l)+O(l^-2)],
    h_l(r)=-i B_l/r^(l+1) [1+r^2/(4l)+O(l^-2)],
    y_l(r)=-B_l/r^(l+1) [1+r^2/(4l)+O(l^-2)].           (9)

Define Q_l=y_l(b)/y_l(a) and eta_l(r)=j_l(r)/y_l(r). For all l>=128
these are defined, Q_l>0 and Q_(l+2)/Q_l<3/4. In addition

    Q_l=alpha^(l+1)[1+(b^2-a^2)/(4l)+O(l^-2)],
    Q_(l+2)/Q_l=c[1+O(l^-2)],
    theta_l=eta_l(a)-eta_l(b)
      =b^(2l+1)/[(2l-1)!!(2l+1)!!] [1+O(l^-1)]>0       (10)

for sufficiently large l. The final positivity claim is asymptotic; it is
not needed in low degrees.

## proof and quantitative meaning of the remainder

The j estimate follows from its first two terms. If
w=r^2/[2(2l+3)], the absolute normalized remainder after these terms is
at most w^2 exp(w)/2. Replacing 2(2l+3) by 4l adds an explicit O(l^-2).

For h, induction on the radial recurrence gives the exact finite formula

    h_l(r)=(-i)^(l+1)e^(ir)/r
                    sum_(v=0)^l (l+v)!/[v!(l-v)!](i/(2r))^v.

Reverse the index, s=l-v, to obtain

    h_l(r)=-i B_l r^(-l-1) e^(ir)
           sum_(s=0)^l a_(l,s)(-ir)^s/s!,
    a_(l,s)=prod_(v=0)^(s-1) (1-v/l)/(1-v/(2l)).         (11)

For 0<=s<=l, direct product estimates give

    |a_(l,s)-1+s(s-1)/(4l)|<=10(1+s)^4/l^2.             (12)

One way to check the constant is to separate s^2<=l and s^2>l. In the
first range expand prod(1-u_v), u_v=v/(2l-v); sum u_v is bounded, the
quadratic product error is bounded by (sum u_v)^2 exp(sum u_v)/2, and
sum u_v-s(s-1)/(4l) is bounded by s^3/(2l^2). The finitely small l obey
(12) directly or the second estimate. In the second range 0<=a<=1 and
1+s^2/(4l)<=2(1+s)^4/l^2 suffice. The omitted terms s>l of the exponential
and its second derivative obey the same bound when a is replaced by zero.
Thus the error in the sum in (11) is at most

    10 e^r(r^4+10r^3+25r^2+15r+1)/l^2.                (13)

Summing 1-s(s-1)/(4l) exactly gives e^(-ir)(1+r^2/(4l)). This proves (9),
including a concrete, deliberately generous bound uniform for r<=8.
Take imaginary parts for y. For l>=128, (6) gives |j_l/h_l|<eps_l<1 on
0<r<=8. Consequently y_l has no zero there; its negative sign at small r
fixes its sign throughout. Bounds (6) with
|y_l|=|h_l| sqrt(1-|j_l/h_l|^2) give the strict Q ratio bound, with the
margin in 18/25<3/4 absorbing eps_128. Quotients of (9) prove (10);
the a-radius term in theta is smaller by O(alpha^(2l+1)).

# Proposition 3: a sharp actual first-derivative tail

## statement

For every sufficiently large integer l,

    x_l=(-i)^l C_a beta^(l-2)/(2l-3)!!
              [1-(2b^2-a^2)/(4l)+O(l^-2)].             (14)

For r=a,b (also for any fixed r in [a,b]), put gamma_r=b^2/r and
C_r=b a^2/[2r^3(1-c)]. Then

    X_l(r)=(-i)^l C_r gamma_r^(l-2)/(2l-3)!!
              [1-(2b^2-r^2)/(4l)+O(l^-2)].             (15)

These are statements about the infinite solution, independent of any
diagnostic cutoff. They provide nonzero lower bounds in all sufficiently
large degrees for this first derivative only.

## proof

From (3),(7), with M=sup_l(|Re x_l|+|Im x_l|),

    |x_l-f_(l-2)+f_l|<=C M(l+6)eps_(l-2).             (16)

The right side divided by the leading term in (14) decreases faster than
every power of 1/l. This follows directly from the explicit double
factorials and does not require a value of M.

Using (9),(10) and the exact quotient q_l=Q_l(eta_l(b)+i)/(eta_l(a)+i)
in (1) yields

    f_l=-(-i)^l C_a beta^l/(2l+1)!!
              [1-(2b^2-a^2)/(4l)+O(l^-2)].             (17)

Indeed the term Q_l j_l(a) relative to j_l(b) is O(alpha^(2l+1));
G_(l+2)/G_l=O(l^-2); d_l=-(1-c)Q_l[1+O(l^-2)] up to a
double-factorial-small relative error. The order 1/l term in j_l(b)/Q_l
is -(2b^2-a^2)/(4l). Also f_l/f_(l-2)=O(l^-2).
Substitute (17) in (16), taking account of (-i)^(l-2)=-(-i)^l, to get
(14). Multiply by h_l(r)/h_l(a) from (9) to obtain (15).

The O-bounds here and below mean inequalities valid uniformly beyond a
finite threshold; they follow by addition, multiplication and division of
(7),(13),(16), with denominators bounded away from zero by 1-c>16/25.
Thus all constants and thresholds can in principle be made explicit from
these formulas. No numerical threshold for the asymptotic lower bound is
claimed by the rounded diagnostic tables.

# Proposition 4: explicit comparison and sharp radiation remainder

## statement

For j>=128 define the real-radial comparison

    G0_j=(-i)^j [j_j(b)-Q_j j_j(a)]/2,
    f0_j=(G0_j-G0_(j+2))/(Q_(j+2)-Q_j),
    x0_l=f0_(l-2)-f0_l, l>=130; x0_l=0 for l<130.     (18)

The low-degree choice is explicit; replacing it by any finite polynomial
does not change the conclusions about order and type. This comparison is
not substituted for the outgoing field (2). Let R_l=x_l-x0_l. Then

    |R_l|<=C K^l/(l!)^3,                              (19)
    R_l= -2i kappa_(l-2) theta_(l-2) x0_(l-2)/(1-c)
                                            [1+O(l^-2)]. (20)

In particular, writing

    H_l= [2 kappa_(l-2) C_a/(1-c)]
          * beta^(l-4)b^(2l-3)
          /[(2l-7)!!(2l-5)!!(2l-3)!!],

one has H_l>0 and

    R_l=i(-i)^l H_l [1+O(l^-1)].                      (21)

For a fixed r in [a,b], compare X_l(r) with
X0_l(r)=y_l(r)x0_l/y_l(a). Its difference satisfies (19) with adjusted
constants and has the leading term (21) multiplied by (a/r)^(l+1).

Consequently the actual angular correction

    R_r(z)=sum_(l>=2) [X_l(r)-X0_l(r)] P_l''(z)         (22)

is a nonpolynomial entire function of exact order 1/3 and type

    tau_r=3 [b^4/(4r)]^(1/3).                         (23)

Here order and type use M(R)=max_(|z|=R)|R_r(z)|:
limsup log log M(R)/log R=1/3 and
limsup log M(R)/R^(1/3)=tau_r. In fact the latter limit holds on z=iR.

## proof of the coefficient remainder

The numbers in (18) are explicit. Formula (17) and (14), with the same
uniform radial estimates, hold for f0 and x0 respectively. Put eta=eta_j(a).
The following identities avoid subtraction of nearly equal complex numbers:

    q_j=Q_j(eta_j(b)+i)/(eta+i),
    q_j-Q_j=-Q_j theta_j/(eta+i),
    delta_j=2i Q_j theta_j/(1+eta^2).                  (24)

In high degrees they show |q-Q|<=C Q theta,
|d-(Q_(j+2)-Q_j)|<=C Q_j theta_j, and

    |f_j-f0_j|<=C theta_j |f0_j|,
    p_j=-2i kappa_j theta_j/(1-c)[1+O(j^-2)].          (25)

For the first inequality, write the two quotients defining f,f0 over a
common denominator; use |G0_j| comparable to j_j(b),
|G0_(j+2)/G0_j|<=C/j^2 and theta_(j+2)/theta_j<=C/j^4.
These estimates also exclude a cancellation in G0 at large j.

Subtract (18) from the exact equation (3):

    R_l=(f_(l-2)-f0_(l-2))-(f_l-f0_l)
          +p_(l-2)x_(l-2)+(t_(l-2)-p_l)x_l-t_l x_(l+2). (26)

All terms on the right are bounded by C K^l/(l!)^3: theta has a
double-factorial-square bound, f0 and x are factorial, and fixed index
shifts and powers of l can be absorbed in K. This proves (19) before
any leading-term assertion. In particular x_l/x0_l tends to one with
an error smaller than every inverse power of l.

Let j=l-2. The term p_j x_j in (26) is now the unique largest term.
For clarity the uniform comparisons are

    |f0_j/x0_j|<=C/j^2,
    |x0_(j+2)/x0_j|<=C/j^2,
    theta_(j+2)/theta_j<=C/j^4,
    |p_j| comparable to j theta_j,
    |t_j|<=C j theta_(j+2).                            (27)

It follows that the first error in (26), divided by |p_j x0_j|, is
O(j^-3); the next error is still smaller. Terms involving x_(j+2) have
relative size O(j^-6), and the last term is smaller again. Replacing
x_j by x0_j makes a superpolynomially small relative error by (19).
Equations (25)--(27) prove (20), including a uniform relative O(l^-2),
rather than just an upper bound. Substitution of (10),(14) gives (21)
with the displayed positive leading coefficient.

For r in [a,b], the exact analogue of (24) gives

    h_l(r)/h_l(a)-y_l(r)/y_l(a)
       =-[y_l(r)/y_l(a)]
           [eta_l(a)-eta_l(r)]/[eta_l(a)+i].           (28)

Multiply (28) by x0_l and add (h_l(r)/h_l(a))R_l. The first term is
smaller than the leading second term by O(l^-7), uniformly on [a,b],
using (27) and |eta_l(a)-eta_l(r)|<=C theta_l. The ordinary radial
ratio contributes (a/r)^(l+1)[1+O(l^-1)]. This proves the radius statement.

## proof of exact order and type

Elementary factorial estimates, for example obtained by bounding
sum_(j=1)^n log j by integrals, give log(n!)=n log n-n+O(log n).
The positive coefficients in (21) satisfy

    log H_l=l log(beta b^2/8)-3 log(l!)+O(log l).      (29)

Multiplication by (a/r)^(l+1) replaces beta by gamma_r. The leading
coefficient of P_l'' is (2l-1)!!/(l-2)!. For y>0,
(-i)^l P_l''(iy) is negative real: all terms have that sign because
the alternating signs in the Legendre polynomial cancel the powers
of i. In particular no cancellation of leading imaginary parts of
(21) occurs for l beyond a fixed threshold. The finite head is a polynomial.

The Legendre integral formula (obtained by expanding the integrand and
checking the Legendre recurrence) gives
|P_l(z)|<= [|z|+sqrt(1+|z|^2)]^l. Cauchy's derivative bound on a circle
of radius one gives the same exponential base with a harmless shift in
|z| for P_l''. Combining it with (29), the log of the l-th majorant is

    l log((gamma_r b^2/4)R)-3l log l+3l+O(log l)+o(l)

at large |z|=R. Its maximum occurs at
l=((gamma_r b^2/4)R)^(1/3)(1+o(1)). Sum the majorant by splitting
l into a fixed relative neighborhood of this value and its two tails;
successive term ratios there are bounded away from one in the tails.
The result is log M(R)<=3((gamma_r b^2/4)R)^(1/3)+o(R^(1/3)).

For the reverse bound choose this single saddle degree on z=iR.
The leading monomial of P_l'' supplies the same logarithm. All sufficiently
large terms have imaginary parts of one sign by (21); the relative
O(1/l) cannot change it. The finitely many remaining terms grow only
polynomially, so cannot cancel this bound. Hence the matching lower
bound holds, which proves (23) and the asserted directional limit.

# Proposition 5: an exact commutator for the actual nonlinear source

## statement

At either wall define lambda_l(r)=h_l'(r)/h_l(r), and let the linear
angular map L from order two to order zero be

    (LZ)_n=-n(n-1)Z_n+2(2n+1)sum_(l>=n+2, parity)Z_l.

Then the entire function B_r(t)=v'(r,t)-conjugate(u'(r,t)) has its
ordinary Legendre coefficients given exactly by

    B_(r,n)=-n(n-1)(lambda_n-conjugate(lambda_n))X_n(r)
       +2(2n+1)sum_(l>=n+2, parity)
                        (lambda_l-conjugate(lambda_n))X_l(r)
       -i(2n+1)(-i)^n/[r^2 conjugate(h_n(r))].         (30)

The actual quadratic source is

    g_r(t)/rho = [E_r^*(t)B_r(t)-E_r(t)B_r^*(t)]/(i A_r), (31)

where V^*(z)=conjugate(V(conjugate(z))). Formula (31) is an entire
identity, including t=+/-1. No approximate radial replacement is used.

For additional comparison, the actual B coefficients have the high-degree
asymptotics

    B_(a,n)=[2 beta^2/(a n)]x_n[1+O(n^-1)],
    B_(b,n)=-(-i)^n b^(n-1)/(2n-3)!![1+O(n^-1)].      (32)

## proof

Equation (4) gives v=LX, while at the walls u=conjugate(v). Radial
differentiation must occur before restriction. The outgoing part of u
has derivative multiplier lambda_n, and the remaining incident forcing is

    (2n+1)i^n[j_n'-lambda_n j_n]
                             =-i(2n+1)i^n/(r^2 h_n),

by j_n y_n'-j_n' y_n=1/r^2. Conjugate this identity and subtract it from
v'=L(lambda X) to get (30). All series converge with their derivatives
by factorial bounds, so this is an exact operator calculation.

The source from the actual wall equation is
g=2 Im(vu'+uv')/(A rho). Since v=rho^2 E and u=rho^2 E^*,
Im(Eu'+E^*v')=Im(E^*(v'-(u')^*)). This proves (31).
In particular it exposes the polar factor rho instead of dividing by an
uncontrolled zero. Also Im lambda_n=1/(r^2|h_n|^2); this checks the sign
of the radiation term in (30).

To check (32), first differentiate the normalized finite sum in (11).
Estimate (12) still gives a uniform O(l^-2) derivative remainder on
[a,b]: differentiating (-ir)^s multiplies its absolute majorant by at
most s/a, and the resulting exponential moment is finite. Consequently
the logarithmic radial derivative of (9) is justified with its remainder,
and gives
lambda_n=-(n+1)/r+r/(2n)+O(n^-2), and for adjacent degrees
lambda_(n+2)-conjugate(lambda_n)=-2/r+O(n^-2).
In (30) the parity tail is led by l=n+2 because
X_(n+2)/X_n=-gamma_r^2/[(2n-1)(2n+1)] [1+O(n^-1)].
The diagonal radiation term and higher parity terms are smaller. Thus
the tail's leading term is 2 gamma_r^2 X_n/(rn).
At a the incident forcing has exponentially smaller base a<beta.
At b it instead dominates that tail by a factor comparable to n, and
1/conjugate(h_n(b))=-i b^(n+1)/B_n[1+O(n^-1)].
Its sign in (30) is therefore negative, proving the second formula.

Notice that the leading E and B phases in these formulas are the same;
conjugation in (31) can remove their combined exponential growth. No
nonlinear lower bound follows from (14),(21), or (32) alone.

# Proposition 6: a necessary order-1/2 bound for the actual mismatch

## statement

Expand the actual real source in g_r=sum_(l>=1) g_(r,l)rho P_l'.
For l>=128 put

    dgamma_l=g_(b,l)-Q_l g_(a,l),
    Phi(z)=sum_(l>=128) dgamma_l P_l'(z).              (33)

This is an entire function of finite exponential type. If the original
actual QTAIL holds, then Phi has order at most 1/2, with

    limsup_(R->infinity) log max_(|z|=R)|Phi(z)|/sqrt(R)
                                                <=sqrt(2ab). (34)

Polynomials and the identically zero function are allowed in this bound.
Equivalently (34) is a necessary bound, not a sufficiency statement.
In particular a proved order greater than 1/2, or a violation of (34),
would exclude QTAIL for this actual selected first derivative.

## hypotheses, proof and resonance check

The first derivative and actual g are exactly (2),(31). Their normalized
amplitudes are entire of finite exponential type by the factorial estimates;
products and conjugation of Taylor coefficients preserve that class.
Rodrigues' formula applied to an antiderivative gives factorial Legendre
derivative coefficients. Thus (33) is entire, since Q_l decays geometrically.

For l>=2 the exact outgoing scalar equations would give

    s_l=[g_(b,l)-Q_l g_(a,l)]/[j_l(b)-Q_l j_l(a)].     (35)

The denominators do not vanish. Indeed z=rj1(r) is nonzero inside (a,b),
zero at its endpoints, and solves -z''+2z/r^2=z. Integration of
z^2|(f/z)'|^2 gives nonnegativity of
int(|f'|^2+(2/r^2-1)|f|^2) for f in H1_0(a,b).
Replacing 2 by l(l+1)>2 makes this quadratic form strictly positive.
A zero determinant y_l(a)j_l(b)-y_l(b)j_l(a) would give a nonzero
radial Dirichlet solution with this eigenvalue, a contradiction.

The l=1 resonance is separate and compatible: the divergence-free current
Im(conjugate(F) grad F) on the shell has zero total flux. At a,b,
F=-A_r rho exp(i phi)H_r with a smooth real first height, using (8).
Azimuthal integration and int_(−1)^1 rho^2 dt=4/3 yield
b^2 A_b g_(b,1)=a^2 A_a g_(a,1). This does not constrain the high tail.

QTAIL means (s_l h_l(a)) is rapid. Therefore for every integer N there
is C_N such that, in all sufficiently large degrees,

    |dgamma_l|<=C_N l^-N
        * a^(l+1)b^l/[(2l-1)!!(2l+1)!!].             (36)

Here (9),(10) bound the denominator in (35) by a constant times j_l(b),
and (6) supplies 1/|h_l(a)|. The double-factorial expression in (36)
is (ab/4)^l/(l!)^2 times a factor polynomial in l, by factorial identities.
The Legendre integral bound used above, with Cauchy's first derivative
estimate, makes (36) summable by

    sum_(l>=0) T^l/(l!)^2 <= exp(2 sqrt(T)).

This inequality follows from (2l)!/(l!)^2<=4^l and the even exponential
series. Since |z|+1+sqrt(1+(|z|+1)^2)=2|z|+O(1), polynomial factors
do not change the limsup divided by sqrt(R). Equation (34) follows.
This proof preserves the exact weighted requirement; it does not replace
it by the weaker entire growth condition.

# The first unproved implication and exact scope

The first open arrow in this lane is:

> Prove a lower bound on an unbounded sequence of the actual dgamma_l in
> (33), after the exact cancellations in (30)--(31), that violates (36)
> (or prove a corresponding violation of (34)).

No such lower bound has been established here. Nor has (36), with all
rapid weights, been proved. QTAIL and QTAIL4 both remain undecided.
The proved sharp remainder (21) is a remainder in a first field, not in
the nonlinear mismatch. Auxiliary entire functions with nonzero sharp
remainders can nevertheless have Im(E^*B)=0; METHOD.md records the concrete
counterexample and the next necessary cancellation analysis.

Even an eventual exclusion of QTAIL would only exclude the chosen affine
two-sphere jet (and its previously derived reappearance on I2). It would
not establish uniqueness for arbitrary smooth obstacles, exclude all paths,
decide QTAIL4 on I3, or solve the original endpoint. No verified blueprint
is asserted. Reproducibility and raw evidence are in RESUME.md and evidence/.


# theorem original-fixed-incidence-target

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

Unresolved. The preceding scoped propositions do not prove alternative A or B.
The first open arrow of this selected attack is an unbounded-sequence lower
bound for the actual nonlinear mismatch dgamma_l violating (36), after the
cancellations in (30)--(33). No complete proof of the original theorem exists
in this packet, and it is not submitted as a verified blueprint.
