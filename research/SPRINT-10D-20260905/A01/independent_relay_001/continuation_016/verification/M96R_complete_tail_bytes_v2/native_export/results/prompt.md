Run_id: 20260910T133241Z_e83e41a12cd7. Statement: # M96: complete selected-first-field radiation remainder candidate

STATUS: AUTHOR_CANDIDATE_PENDING_FRESH_VERIFICATION. This document submits the complete scoped author claims; it does not assert a verifier verdict. The original target below remains unresolved. No M95 verdict or higher-jet premise is imported.

The normative objects are the exact Definitions and the exact six author statement sections reproduced below, together with every assertion in the complete attached PROOF.md. All author proofs and METHOD.md are supplied in full, not summarized. The first open implication and scope are retained verbatim. The only exact computational premise is the actual M02 certificate and unchanged code. The matching complete m=0 proof is supplied as a complete dependency, and current Lemma 1 reconstructs its use independently.

# Original target, unchanged and complete

# A fixed-incidence inverse obstacle problem

Fix the already specified real number k > 0 and direction d in S^2. Work in R^3.

An admissible obstacle is a bounded open set D with C-infinity boundary and connected exterior G_D = R^3 \ closure(D). Do not assume that D itself or its boundary is connected. There is no convexity, analyticity, star-shapedness, symmetry, nesting, diameter, spectral-multiplicity or finite-parameter restriction.

The incident field is exactly p_d(x) = exp(i k x dot d), with coefficient one. For each admissible D, let U_D = p_d + u_D^s be the physical sound-soft solution: (Delta + k^2)u_D^s = 0 in G_D, U_D = 0 on boundary(D), and u_D^s satisfies the outgoing Sommerfeld radiation condition. Use the same far-field normalization for every obstacle. The measured data are the full complex function U_D^infinity(hat_x; d, k) for every observation direction hat_x in S^2.

Resolve either of these exact alternatives:

A. For every admissible D1,D2 at these fixed k,d, equality of their full complex far-field functions implies D1 = D2.

B. Construct two distinct admissible D1,D2 for these same fixed k,d and this same coefficient-one plane wave with exactly identical full complex far fields.

A real-analytic counterexample is acceptable because it belongs to the stated smooth class. A theorem restricted to a special class is only a scoped result, not alternative A. Coordinate rotations or scaling may be auxiliary normalizations only if their exact transformation back to the fixed target, including incident amplitude and far-field equality, is proved.

No replacement by a different incident field, several incidences, several frequencies, arbitrary boundary data, near-field measurements, intensity-only data, approximate equality, finite-mode matching or floating-point residual is a terminal solution. Auxiliary models may be used to test a mechanism but must be labeled as auxiliary and not substituted for the physical problem.

## Independent research protocol

Use only this mathematical problem, the separately provided lane objective, public primary literature, and fresh work generated in this lane. Do not seek private project history or another lane's output. You may cite standard mathematical theorems with exact statements, hypotheses and justified instantiation; you need not reconstruct elementary foundations. Retrieval failure is missing evidence, not proof that the referenced theorem is false.

Identify up to three genuinely different mechanisms, not merely new names for equivalent formulations. Select one and make a substantive proof or counterexample attempt. For its critical implication H => C, independently try to satisfy H while violating C. Maintain a clear distinction between a proved intermediate lemma, a conjectural bridge, a heuristic and a numerical observation.

A success must provide an end-to-end dependency chain and all original admissibility checks. Otherwise record the strongest exact result actually justified and one explicit first unresolved implication. Specify which terminal assumptions that result still does not address. Do not replace an unresolved bridge by an extra assumption and label the terminal problem solved.

Run a fresh proof verifier on the normalized statement and actual proof. Its output is author-side evidence, not final certification. Freeze the pre-reveal candidate, public-source list, real verifier output, and execution provenance. Never fabricate a verifier run, theorem source, interval certificate, model identity, or completed formalization.


# Complete scoped author statements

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
. Proof:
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


# Complete accompanying file: METHOD.md

```text
# Actual-tail method, failures, and next proof input

This document distinguishes established author derivations in PROOF.md from
tested hypotheses and failed implications. All independent verification is
reserved to the root. The original endpoint has not changed.

The method change is to analyze the fixed first field and the actual quadratic
source in complex angle. No automatic fourth/fifth jet was generated. The
entire incidence was not corrected again.

## What the new asymptotic does establish

The exact infinite M02 inverse yields an explicit comparison x0 built from
y_l(b)/y_l(a). Its difference from the actual outgoing trace is not an
uncontrolled small error: it has the nonzero leading coefficient (20)--(21),
a relative O(l^-2) error in its local-radial form, and angular order exactly
1/3. The proof includes an unbounded set of actual coefficients (indeed all
sufficiently large degrees). The angular types are approximately 17.49012
at a and 14.59981 at b, but their exact values are (23).

This identifies a term that any cancellation proof for the nonlinear source
must retain. It does not identify that term with the incoming coefficient
s_l of QTAIL. In particular, order 1/3 is below the order-1/2 necessary
class in Proposition 6; the remainder alone cannot violate that class.
Its products with the main exponential-type field can have larger order.

## An explicit failed inference

For a fixed c>0 take

    T(z)=sum_(n>=0)(-ic z)^n/(n!)^3,
    E(z)=exp(-ic z)+i T(z), B(z)=E(z).

The correction T is nonzero and has order 1/3, yet on every real t,
Im(conjugate(E(t))B(t))=0. Even the simpler choice E=B=exp(-ic z)
annuls the quadratic expression despite both factors having type c.
These are auxiliary counterexamples to an inference, not solutions of the
actual DtN equations and not physical obstacle pairs.

Thus neither a sharp leading factorial tail, a nonzero radiative correction,
nor separate exponential types of factors implies a nonlinear lower bound.
The exact commutator (30) is needed. Its two different wall asymptotics (32)
are useful data, but their multiplication with E and E* still needs proof.

## Direct screening of the two approaches

The coefficient approach now has sharp all-degree first-field and commutator
asymptotics. It fails at replacing the full convolution in (31) by its
largest separate terms. Opposite phases can remove an exponential contribution,
and unequal cutoffs create spurious convolution tails.

The complex-growth approach now has an exact order/type result for the
radiation remainder and the necessary bound (34). It fails at controlling
the comparison field in the opposite complex-angular direction and the
cross-products of that field with the small remainder, at both radii.
No one-sided indicator bound for that comparison field is presumed.

Both failures locate the same missing implication: a lower bound for the
actual nonlinear two-wall mismatch, rather than its separate factors.

## A new screened route for the same open arrow

Keep the explicitly fixed decomposition (18),(22) and the actual B in (30).
Freeze the object to be estimated as the high-degree function Phi in (33).
The proposed next route is a Borel-transform or complex-direction analysis
of the explicit comparison coefficients, followed by the full commutator
product. Its necessary substeps are:

1. Prove directional bounds for the explicit comparison E0 and for its
   commutator counterpart in the direction opposite their dominant phase.
   Large-degree asymptotics alone do not supply these bounds.
2. Combine those bounds with the sharp radiation term, keeping both
   conjugate cross-products in (31). Obtain a lower bound on an unbounded
   complex-direction sequence or on an unbounded coefficient sequence.
3. Perform the actual two-radius subtraction in (33), including the exact
   multiplier Q_l, before comparing with (34) or (36).

Direct screening gets through definition and entire convergence of these
objects but does not complete substep 1. A tempting assertion that a single
dominant phase in the coefficients forces zero opposite-direction indicator
is false without extra information: adding exp(+id z), 0<d<c, to exp(-ic z)
does not change the leading coefficient asymptotic, but gives a positive
opposite-direction indicator. This is another auxiliary inference test;
the explicit comparison coefficients, not just their asymptotic series,
must be used.

This is a substantive unresolved proof input for the same quadratic source,
not a claim that the open scalar condition was solved or moved to higher order.

## Diagnostic evidence and its limits

The N100 and N160 computations evaluate finite approximations to the original
quadratic source. They suggest large outgoing requirements, but supply no
interval enclosure or lower bound on an unbounded set of actual coefficients.
Representative values are:

| degree | s_l, N160 (rounded) | relative N100/N160 discrepancy |
|---:|---:|---:|
| 40 | 1.58634938e9 | 1.29e-65 |
| 80 | 4.51985391e13 | 1.23e-31 |
| 100 | 9.28846856e14 | 1.77e-10 |
| 120 | 1.00499458e16 | 3.98e10 |
| 160 | 3.82031293e17 | 6.89e31 |

The last rows invalidate interpreting a finite-source tail beyond the cutoff
as the actual infinite tail. Both raw reports are retained. No extrapolated
value or plot is used in PROOF.md.

For the radiation correction, the ratio to the local leading expression
in (20) has real parts approximately 0.994805 at l=40, 0.999053 at l=100,
and 0.999829 at l=240. These support the derivation but do not prove it.
The proof is (24)--(29). Real-part differences below working precision can
round to zero in this diagnostic; the stable rotated imaginary component
is stored separately and zero output is not an exact vanishing claim.

The commutator script independently evaluates v'-conjugate(u') and (30)
for the same finite field. The maximum differences are about 1.68e-228
at a and 6.99e-100 at b. The latter includes the finite outer-wall mismatch.
These are normalization diagnostics only. The analytical identity uses
the exact all-degree wall relation in Lemma 1.

The Decimal context varies from 400 to 600 digits. The inherited elementary
series stop at relative 1e-225, and root iteration at 1e-210; the extra
context digits reduce subsequent cancellation but do not upgrade those
input accuracies. Only the separate integer-interval M02 certificate is
an exact computational premise.

## Scope and first open arrow

The one first open arrow remains an unbounded-sequence lower bound for
the actual dgamma_l violating (36), after all cancellations in (30)--(33).
There is no proof that this lower bound holds and no proof of QTAIL.
The native task allows a substantive unresolved checkpoint; it does not
allow promoting these local results to the original alternatives A or B.

```


# Complete accompanying file: M02_COMPLETE_PROOF.md

```text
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

```


# Complete accompanying file: certify_blocks.py

```python
"""Exact-integer interval certificates for M02, M13, M24, and M35.

Endpoints are integers divided by Q=10**110. Arithmetic uses integer floor/ceil;
there is no binary or Decimal floating-point arithmetic in this certificate.
The infinite tail is bounded by explicit rational inequalities also checked here.
"""
from pathlib import Path
from math import factorial
from fractions import Fraction
import json
import hashlib
import sys
sys.dont_write_bytecode = True

Q=10**110
def ceildiv(a,b): return -((-a)//b)

class I:
    def __init__(self,a=0,b=None,raw=False):
        if isinstance(a,I): self.lo,self.hi=a.lo,a.hi; return
        if raw: self.lo,self.hi=int(a),int(b); return
        f=Fraction(a); self.lo=(f.numerator*Q)//f.denominator; self.hi=ceildiv(f.numerator*Q,f.denominator)
    def __add__(self,v):
        v=I(v); return I(self.lo+v.lo,self.hi+v.hi,True)
    __radd__=__add__
    def __neg__(self): return I(-self.hi,-self.lo,True)
    def __sub__(self,v): return self+-I(v)
    def __rsub__(self,v): return I(v)+-self
    def __mul__(self,v):
        v=I(v); t=[a*b for a in (self.lo,self.hi) for b in (v.lo,v.hi)]
        return I(min(t)//Q,ceildiv(max(t),Q),True)
    __rmul__=__mul__
    def __truediv__(self,v):
        v=I(v)
        if v.lo<=0<=v.hi: raise ArithmeticError('Interval divisor contains zero')
        if v.hi<0: return (-self)/(-v)
        lows=[(a*Q)//b for a in (self.lo,self.hi) for b in (v.lo,v.hi)]
        highs=[ceildiv(a*Q,b) for a in (self.lo,self.hi) for b in (v.lo,v.hi)]
        return I(min(lows),max(highs),True)
    def __rtruediv__(self,v): return I(v)/self
    def __pow__(self,n):
        if n<0: return I(1)/(self**(-n))
        ans=I(1); b=self
        while n:
            if n&1: ans=ans*b
            b=b*b; n//=2
        return ans
    def mag(self): return I(max(abs(self.lo),abs(self.hi)),max(abs(self.lo),abs(self.hi)),True)
    def out(self): return [str(self.lo),str(self.hi)]

class Z:
    def __init__(self,r=0,i=0):
        if isinstance(r,Z): self.r,self.i=r.r,r.i
        else: self.r,self.i=I(r),I(i)
    def __add__(self,v):
        v=Z(v); return Z(self.r+v.r,self.i+v.i)
    __radd__=__add__
    def __neg__(self): return Z(-self.r,-self.i)
    def __sub__(self,v): return self+-Z(v)
    def __rsub__(self,v): return Z(v)+-self
    def __mul__(self,v):
        v=Z(v); return Z(self.r*v.r-self.i*v.i,self.r*v.i+self.i*v.r)
    __rmul__=__mul__
    def conj(self): return Z(self.r,-self.i)
    def __truediv__(self,v):
        v=Z(v); d=v.r*v.r+v.i*v.i
        # Component squaring by interval multiplication can overestimate at zero,
        # but this is a valid enclosure. Require strictly positive lower bound.
        if d.lo<=0: raise ArithmeticError('Complex denominator not certified nonzero')
        n=self*v.conj(); return Z(n.r/d,n.i/d)
    def norm1(self): return self.r.mag()+self.i.mag()
    def out(self): return [self.r.out(),self.i.out()]

def widen(x,bound):
    return x+I(-bound.hi,bound.hi,True)

def sincos(x):
    ss=st=x; cc=ct=I(1)
    for n in range(1,181):
        st=st*(-x*x)/I((2*n)*(2*n+1))
        ct=ct*(-x*x)/I((2*n-1)*(2*n))
        ss=ss+st; cc=cc+ct
    # For |x|<=8 the unretained absolute terms have ratio <1/2.
    assert x.mag().hi<=8*Q
    sr=I(2)*st.mag()*I(64)/I(362*363)
    cr=I(2)*ct.mag()*I(64)/I(361*362)
    return widen(ss,sr),widen(cc,cr)

def root_interval(prefix):
    lo=Fraction(prefix); step=Fraction(1,10**len(prefix.split('.')[1])); hi=lo+step
    fl=[]
    for x in (lo,hi):
        s,c=sincos(I(x)); fl.append(s-I(x)*c)
    assert fl[0].hi<0<fl[1].lo or fl[1].hi<0<fl[0].lo
    return I(I(lo).lo,I(hi).hi,True),[v.out() for v in fl]

def bessel(x,nmax):
    s,c=sincos(x)
    yy=[-c/x,-c/(x*x)-s/x]
    for l in range(1,nmax): yy.append(I(2*l+1)*yy[-1]/x-yy[-2])
    jj=[]; lead=I(1)
    for l in range(nmax+1):
        if l: lead=lead*x/I(2*l+1)
        term=total=lead
        for m in range(1,181):
            term=term*(-x*x)/I(2*m*(2*l+2*m+1)); total=total+term
        rem=I(2)*term.mag()*I(64)/I(362*(2*l+363))
        jj.append(widen(total,rem))
    jj[1]=I(0)  # Exactly the defining equation of each isolated root.
    return jj,yy,[Z(j,y) for j,y in zip(jj,yy)]

def doublefact(n):
    p=1
    for j in range(n,0,-2): p*=j
    return p

def main():
    a,sa=root_interval('4.4934094579090641753078809272803220822155838722900408028958239619269503')
    b,sb=root_interval('7.7252518369377071641950689330629866263781593046107911866493282167296450')
    assert a.lo>4*Q and a.hi<Fraction(9,2)*Q and b.lo>Fraction(77,10)*Q and b.hi<8*Q
    ja,ya,ha=bessel(a,133); jb,yb,hb=bessel(b,133)
    q=[hb[j]/ha[j] for j in range(134)]
    delta=[Z(0,I(2)*(yb[j]*ja[j]-jb[j]*ya[j])/(ja[j]*ja[j]+ya[j]*ya[j])) for j in range(134)]
    mode = sys.argv[1] if len(sys.argv)>1 else '13'
    assert mode in ('02','13','24','35')
    order = int(mode[0])
    start = order+2
    kap=[I(Fraction((j-order)*(j-order-1),2*(order+1)*(2*j+1))) for j in range(134)]
    ds=[q[j+2].conj()-q[j].conj() for j in range(132)]
    p=[delta[j]*kap[j]/ds[j] for j in range(132)]
    t=[-delta[j+2]*(kap[j+2]+I(1))/ds[j] for j in range(132)]
    # Head start..129; two parity tridiagonal blocks. Verified interval LU.
    certificates=[]; inv_bound=I(0)
    for parity in (0,1):
        ns=list(range(start+parity,130,2)); piv=[]; mult=[]; upper=[]
        for i,n in enumerate(ns):
            diag=Z(1)-t[n-2]+p[n]
            u=t[n] if i+1<len(ns) else Z(0)
            m=(-p[n-2])/piv[-1] if i else Z(0)
            pv=diag-m*upper[-1] if i else diag
            # Actually execute reciprocal test for every pivot, including last.
            _=Z(1)/pv
            piv.append(pv);mult.append(m);upper.append(u)
        ybound=[]
        for i,m in enumerate(mult): ybound.append(I(1)+(m.norm1()*ybound[-1] if i else I(0)))
        xbound=[I(0) for _ in ns]
        for i in range(len(ns)-1,-1,-1):
            nxt=upper[i].norm1()*xbound[i+1] if i+1<len(ns) else I(0)
            xbound[i]=(Z(1)/piv[i]).norm1()*(ybound[i]+nxt)
        top=max(v.hi for v in xbound)
        inv_bound=I(max(inv_bound.hi,top),max(inv_bound.hi,top),True)
        certificates.append({'parity':parity,'degrees':ns,'pivots':[v.out() for v in piv],'multipliers':[v.out() for v in mult],'inverse_row_bound_numerators':[str(v.hi) for v in xbound]})
    assert inv_bound.hi<10**6*Q
    sharp_bound={'02':Fraction(13),'13':Fraction(4184,1000),
                 '24':Fraction(1750,1000),'35':Fraction(1173,1000)}[mode]
    assert inv_bound.hi<sharp_bound*Q
    # Infinite-tail proof uses E_j, not numerically sampled degrees.
    E128=Fraction(2*8**257,doublefact(255)*doublefact(257))
    tail_bound=10**5*E128  # Includes conversion from complex modulus to l1 norm.
    assert tail_bound<Fraction(1,10**100)
    # |q_(j+2)/q_j| < 3/4 for all j>=128 via analytic proof.
    assert Fraction(64,130)+Fraction(81,512)<Fraction(2,3)
    assert Fraction(18,25)<Fraction(3,4)
    # E_(j+1)/E_j decreases and is <1/1000 starting at j=128.
    assert Fraction(64,257*259)<Fraction(1,1000)
    # The two finite-to-infinite couplings are also covered analytically.
    assert 4*134*E128<Fraction(1,10**100)
    report={'certificate_kind':'EXACT_INTEGER_INTERVAL_FINITE_BLOCK_PLUS_RATIONAL_TAIL',
            'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'block':mode,
            'arithmetic_scale':str(Q),'endpoint_interpretation':'each stored endpoint integer is divided by arithmetic_scale',
            'python':sys.version,'root_intervals':[a.out(),b.out()],'root_endpoint_function_intervals':[sa,sb],
            'all_d_0_through_131_certified_nonzero':True,'finite_head_degrees':[start,129],
            'finite_inverse_norm_bound':'1000000 (complex l1 coefficient norm)',
            'sharper_inverse_bound_rational':str(sharp_bound),
            'computed_inverse_bound_numerator':str(inv_bound.hi),
            'tail_operator_bound':'1e-100','neumann_product_bound':'1e-94',
            'tail_exact_rational':[str(tail_bound.numerator),str(tail_bound.denominator)],
            'blocks':certificates,
            'scope':'Exact finite inequalities for M02, M13, M24 or M35; uniform infinite-tail argument is separate proof text. No nonlinear pair, original alternative, or verifier acceptance.'}
    dest=Path(__file__).resolve().parents[3]/('logs/relay001/continuation_016_tail_attack/block_'+mode+'_certificate.json')
    dest.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:v for k,v in report.items() if k not in ('blocks','tail_exact_rational')},indent=2))

if __name__=='__main__': main()


```


# Complete accompanying file: block_02_certificate.json

```text
{
  "certificate_kind": "EXACT_INTEGER_INTERVAL_FINITE_BLOCK_PLUS_RATIONAL_TAIL",
  "source_sha256": "6b87f6a3826d6c89ca4783126378da1800156d758f099dda9c1921a654f0cf94",
  "block": "02",
  "arithmetic_scale": "100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
  "endpoint_interpretation": "each stored endpoint integer is divided by arithmetic_scale",
  "python": "3.12.14 (main, Aug 25 2026, 14:01:42) [MSC v.1944 64 bit (AMD64)]",
  "root_intervals": [
    [
      "449340945790906417530788092728032208221558387229004080289582396192695030000000000000000000000000000000000000000",
      "449340945790906417530788092728032208221558387229004080289582396192695040000000000000000000000000000000000000000"
    ],
    [
      "772525183693770716419506893306298662637815930461079118664932821672964500000000000000000000000000000000000000000",
      "772525183693770716419506893306298662637815930461079118664932821672964510000000000000000000000000000000000000000"
    ]
  ],
  "root_endpoint_function_intervals": [
    [
      [
        "6402443449220833959996122159981419537112",
        "6402443449220833959996122159981419538163"
      ],
      [
        "-37458608756183952991486904875424038251328",
        "-37458608756183952991486904875424038250298"
      ]
    ],
    [
      [
        "-1289163635082723307363767905641444430450",
        "-1289163635082723307363767905641444428045"
      ],
      [
        "75324148504585532144072906534568343844948",
        "75324148504585532144072906534568343847394"
      ]
    ]
  ],
  "all_d_0_through_131_certified_nonzero": true,
  "finite_head_degrees": [
    2,
    129
  ],
  "finite_inverse_norm_bound": "1000000 (complex l1 coefficient norm)",
  "sharper_inverse_bound_rational": "13",
  "computed_inverse_bound_numerator": "1290895963803409619158796325908867589164476620047623324326475672206560275204328465338342487524576939611858352622",
  "tail_operator_bound": "1e-100",
  "neumann_product_bound": "1e-94",
  "tail_exact_rational": [
    "794889263257962974796277498092801308291525640763748664903194643469338087775424965801409745320266996710649718116931109481559848982586784968419475084821084743272680947722675151641735826243378403750534655587182832000457137589153821622272",
    "3514585452841575965578719126610068618549265292574966641316004750110362768790613952744233512424024411717780616544156370509443814653452620333154914294028579501772865073101919559631976574152351323891282805435585522750476786279280066769180463127102042557822810216394057312743326360623977853818927585731874666848771980514850198899030789292632074371876000672207271562226517797609586622870859236610405943871027280343853435663168945545887297108218525823709971724715127017364679762323476097662933170795440673828125"
  ],
  "blocks": [
    {
      "parity": 0,
      "degrees": [
        2,
        4,
        6,
        8,
        10,
        12,
        14,
        16,
        18,
        20,
        22,
        24,
        26,
        28,
        30,
        32,
        34,
        36,
        38,
        40,
        42,
        44,
        46,
        48,
        50,
        52,
        54,
        56,
        58,
        60,
        62,
        64,
        66,
        68,
        70,
        72,
        74,
        76,
        78,
        80,
        82,
        84,
        86,
        88,
        90,
        92,
        94,
        96,
        98,
        100,
        102,
        104,
        106,
        108,
        110,
        112,
        114,
        116,
        118,
        120,
        122,
        124,
        126,
        128
      ],
      "pivots": [
        [
          [
            "-57667185478986515966572213730224928506090996161186453379729207723785351485227214902980840512556573473539512239",
            "-57667185478986515966572213730224928506090996161186453379729207723036432223882503147964733423786635903713473603"
          ],
          [
            "44432570744766753350222207148059299907597920940676089573024033088128151396944119111238904428497024025733617372",
            "44432570744766753350222207148059299907597920940676089573024033088441412059627264893595578480742615939598081592"
          ]
        ],
        [
          [
            "-42780094363947218406514750838194306063916132758164679310426639761140349738311745966684242727948504470000949986",
            "-42780094363947218406514750838194306063916132758164679310426639758439899240536622370899270413064115476554959897"
          ],
          [
            "299587224391236763987691887360950728701198808503070053774821152614415063938898014769451113005272395151066013263",
            "299587224391236763987691887360950728701198808503070053774821152617444899544343049544711895311676372521354376169"
          ]
        ],
        [
          [
            "347996039099525087389856472078610647008130956498410118469297943770338071862597682851503521738623202711310752371",
            "347996039099525087389856472078610647008130956498410118469297943774186650055461230816304594428112152359435351010"
          ],
          [
            "78267435710873942692439164971029380988254419186345475094041931534294061115182337015103486470698852268720150448",
            "78267435710873942692439164971029380988254419186345475094041931539039668545565500064291835681255847060647927099"
          ]
        ],
        [
          [
            "151178095046626091836059816438856702785590578077308415654178226146578623102061280902997568087538863954062835521",
            "151178095046626091836059816438856702785590578077308415654178226148339697899067853126712696254972068007949869102"
          ],
          [
            "-95004866699208167170441284863409104228300468797246223045152881929192831691001249716975620992635529141078064590",
            "-95004866699208167170441284863409104228300468797246223045152881925809090539847979489047072920126035538588662068"
          ]
        ],
        [
          [
            "102019708499789383476352661887123173056010036560994856236953924936665319965194004042348439357274709963188369330",
            "102019708499789383476352661887123173056010036560994856236953924936874008905500741016312187322617757998374890878"
          ],
          [
            "-13047989932798844259429686924720520899469743227915842058272241885206898919649803331209618400229462668826818713",
            "-13047989932798844259429686924720520899469743227915842058272241884223865102903935943273025276626031220964146917"
          ]
        ],
        [
          [
            "100017205736078892940355689119139316280929689460653272513271725379552062027613578574188687792678986842723553445",
            "100017205736078892940355689119139316280929689460653272513271725379554032469278249008030683321896039653503679505"
          ],
          [
            "-481787242823740078917016228135775025669813912226950798142926791363483810366000361994798241369594199896173014",
            "-481787242823740078917016228135775025669813912226950798142926791314014389193615619891544792115328729968140747"
          ]
        ],
        [
          [
            "100000007089323387712778735610165594731465129472887068560954179024538259604282084844996637179766152094856780280",
            "100000007089323387712778735610165594731465129472887068560954179024538261054216976548644786852978887691417368674"
          ],
          [
            "-6062461323905372182829411140897559306582278366855913695488169340639063650505107364555761786206380978942488",
            "-6062461323905372182829411140897559306582278366855913695488169339692660634146596260171618458297519187803246"
          ]
        ],
        [
          [
            "100000000000522827584812798843043246510566330582569131565853141762041292865285548919660468447619749335576666416",
            "100000000000522827584812798843043246510566330582569131565853141762041292865448327898263978183437531010696003963"
          ],
          [
            "-36912509904919663956540481355832440219633737663194387339117524739121551286402342554615088791093399307678",
            "-36912509904919663956540481355832440219633737663194387339117524731246111907619778429563167583555505783869"
          ]
        ],
        [
          [
            "100000000000000010572253668962743782676525359460577581634817665497651484656028629621790472268273265240987253059",
            "100000000000000010572253668962743782676525359460577581634817665497651484656028634078407198366952828248777097886"
          ],
          [
            "-125316188171685617857837297917177750408617729352849284498648856177449907549597138306809912614899637619",
            "-125316188171685617857837297917177750408617729352849284498648856143564135332034221927557673093453695309"
          ]
        ],
        [
          [
            "100000000000000000000072773728108834266469974688541912930863804315839072044941293597621927947821378438574596878",
            "100000000000000000000072773728108834266469974688541912930863804315839072044941293597660581232344064940991705818"
          ],
          [
            "-258438869651400757313074681045900994345140652944673214822974963944327439831835722560194878352420158",
            "-258438869651400757313074681045900994345140652944673214822974963860137482072380338045303666737632741"
          ]
        ],
        [
          [
            "100000000000000000000000000197084648890296092783524718772030705033120853249777204884649912044863845279227088952",
            "100000000000000000000000000197084648890296092783524718772030705033120853249777204884649912170531668562255242727"
          ],
          [
            "-344164090461149721161652895611453767909400061281473372082372716846311133711982642377841768211552",
            "-344164090461149721161652895611453767909400061281473372082372716716001408681798433545720855108459"
          ]
        ],
        [
          [
            "100000000000000000000000000000000233684363723449027587775158072288973004688334603176907465007639239445772404995",
            "100000000000000000000000000000000233684363723449027587775158072288973004688334603176907465007639412905063850657"
          ],
          [
            "-310084290676882175268746808480708396454342907623613456095593714401204014819464442833982476056",
            "-310084290676882175268746808480708396454342907623613456095593714268298235977451350716167307679"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000131834344267551085949436228255452540867173526729553775431216041037502785",
            "100000000000000000000000000000000000000131834344267551085949436228255452540867173526729553775431221743527360223"
          ],
          [
            "-196150387716238827378166726056426360813246112423052302598892960525924493878318354244961459",
            "-196150387716238827378166726056426360813246112423052302598892960432635470929967945800637623"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000037839285058763339473894501174036125194470014038875373053122397778",
            "100000000000000000000000000000000000000000000037839285058763339473894501174036125194470014038875426177782980815"
          ],
          [
            "-89793526169650112790905998581656338618402131257851894238359019040933895399927680233975",
            "-89793526169650112790905998581656338618402131257851894238359018994275158203917876254404"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000000000005839827587001436101458399987807501183416515188576235488720",
            "100000000000000000000000000000000000000000000000000005839827587001436101458399987807501183416515678875015993302"
          ],
          [
            "-30509157218479772667139702529553591490963561912468602086835158250314118892183459660",
            "-30509157218479772667139702529553591490963561912468602086835158233204410764456567092"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000000000000000000507726819247710914672714356756197206011632054287626",
            "100000000000000000000000000000000000000000000000000000000000507726819247710914672714356756197210503118844023110"
          ],
          [
            "-7860912673689372032288171442833133958280357851156475508170267824746808439936226",
            "-7860912673689372032288171442833133958280357851156475508170267812627824731564550"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000000000000000000000000025878021322575745865164906058037206486235583",
            "100000000000000000000000000000000000000000000000000000000000000000025878021322575745865164906098935608733262089"
          ],
          [
            "-1564608895049464465316622671129268292335023589811264932887311804148233815860",
            "-1564608895049464465316622671129268292335023589811264932887270905084295048423"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000000000000000000000000000000000800353695849302383229702172827832067",
            "100000000000000000000000000000000000000000000000000000000000000000000000000800353695849302383600281049432005948"
          ],
          [
            "-244469654258603836998552813905919034663719810514573364091461688569435904",
            "-244469654258603836998552813905919034663719810514573363720882811856390611"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000015480758295186680984442435403",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000015480758298530761583109474922"
          ],
          [
            "-30414703472871552065982146393622505842525335972788469636587031267681",
            "-30414703472871552065982146393622505842525335972785125555988364213979"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000191369607615844622922",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000221442823445186145646"
          ],
          [
            "-3050974709241272035796807973122313618486871928614634454357152712",
            "-3050974709241272035796807973122313618486871898541418625015629986"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001493965818374",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000269660380918640334512"
          ],
          [
            "-249554163618182391512554568144320973583027681205760280896485",
            "-249554163618182391512554568144320973582758020826335606380346"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000008220",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000000002411968295617027755490"
          ],
          [
            "-16812988958969623905978608719004296455701392957318199186",
            "-16812988958969623905978608719004294043733097340290451916"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000000021527444212908087958068"
          ],
          [
            "-941546207757155843867917457194912662767323879310250",
            "-941546207757155843867917457173385218554415791352180"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000000191779726776020260704014"
          ],
          [
            "-44193270460292581996790713570990665734879578466",
            "-44193270460292581996790521791263889714618874451"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000001705707043625828318634401"
          ],
          [
            "-1751765930312001783344510792656345198828213",
            "-1751765930312001781638803749030516880193811"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000015148978936494823372082926"
          ],
          [
            "-59049369342608690689909393630238961114",
            "-59049369342593541710972898806866878187"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000134372931207935029386893460"
          ],
          [
            "-1703518968379035979681843744970452",
            "-1703518834006104771746814358076990"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000001190559913611333285757785719"
          ],
          [
            "-43324503381028476193345284059",
            "-42133943467417142907587498337"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000010537908423331651306137225705"
          ],
          [
            "-10537908423331651306137225704",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999998",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000093189424771284753711636071055"
          ],
          [
            "-93189424771284753711636071055",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999260290441937304961464974710140",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000823430877086597752359288084220"
          ],
          [
            "-823430877086597752359288084220",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999992729401958312114361600115499571",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000007270598041687885638399884500429"
          ],
          [
            "-7270598041687885638399884500429",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999935845745714476460320301451545177",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000064154254285523539679698548454823"
          ],
          [
            "-64154254285523539679698548454823",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999434256781366983447132026337062042",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000565743218633016552867973662937958"
          ],
          [
            "-565743218633016552867973662937958",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999995013739628065949969379802261554420",
            "100000000000000000000000000000000000000000000000000000000000000000000000000004986260371934050030620197738445580"
          ],
          [
            "-4986260371934050030620197738445580",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999956074903495815402369222197109368983",
            "100000000000000000000000000000000000000000000000000000000000000000000000000043925096504184597630777802890631017"
          ],
          [
            "-43925096504184597630777802890631017",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999613231706970289383223974504363915310",
            "100000000000000000000000000000000000000000000000000000000000000000000000000386768293029710616776025495636084690"
          ],
          [
            "-386768293029710616776025495636084690",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999996595874293027617150995750649282362411",
            "100000000000000000000000000000000000000000000000000000000000000000000000003404125706972382849004249350717637589"
          ],
          [
            "-3404125706972382849004249350717637589",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999970050373790419027236985780144463368783",
            "100000000000000000000000000000000000000000000000000000000000000000000000029949626209580972763014219855536631217"
          ],
          [
            "-29949626209580972763014219855536631217",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999736596628907378341902217171641926836655",
            "100000000000000000000000000000000000000000000000000000000000000000000000263403371092621658097782828358073163345"
          ],
          [
            "-263403371092621658097782828358073163345",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999997684167924103224595988803399572604874951",
            "100000000000000000000000000000000000000000000000000000000000000000000002315832075896775404011196600427395125049"
          ],
          [
            "-2315832075896775404011196600427395125049",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999979645559076592891546876421238239403749306",
            "100000000000000000000000000000000000000000000000000000000000000000000020354440923407108453123578761760596250694"
          ],
          [
            "-20354440923407108453123578761760596250694",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999821150708760159552776173026893265430909823",
            "100000000000000000000000000000000000000000000000000000000000000000000178849291239840447223826973106734569090177"
          ],
          [
            "-178849291239840447223826973106734569090177",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999998428914337639181105488986679415055276580716",
            "100000000000000000000000000000000000000000000000000000000000000000001571085662360818894511013320584944723419284"
          ],
          [
            "-1571085662360818894511013320584944723419284",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999986202354616393321759888152660529155526902080",
            "100000000000000000000000000000000000000000000000000000000000000000013797645383606678240111847339470844473097920"
          ],
          [
            "-13797645383606678240111847339470844473097920",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999878853816211828129315277619208419659036702212",
            "100000000000000000000000000000000000000000000000000000000000000000121146183788171870684722380791580340963297788"
          ],
          [
            "-121146183788171870684722380791580340963297788",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999998936541144739585963346611063076600640964907237",
            "100000000000000000000000000000000000000000000000000000000000000001063458855260414036653388936923399359035092763"
          ],
          [
            "-1063458855260414036653388936923399359035092763",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999990666515053026004613629014459172210555200669592",
            "100000000000000000000000000000000000000000000000000000000000000009333484946973995386370985540827789444799330408"
          ],
          [
            "-9333484946973995386370985540827789444799330408",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999918099859380051135989317888233650951845885465823",
            "100000000000000000000000000000000000000000000000000000000000000081900140619948864010682111766349048154114534177"
          ],
          [
            "-81900140619948864010682111766349048154114534177",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999281464578665366578973851808603630936831664511667",
            "100000000000000000000000000000000000000000000000000000000000000718535421334633421026148191396369063168335488333"
          ],
          [
            "-718535421334633421026148191396369063168335488333",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999993697119486051303346347685641571032493787639673178",
            "100000000000000000000000000000000000000000000000000000000000006302880513948696653652314358428967506212360326822"
          ],
          [
            "-6302880513948696653652314358428967506212360326822",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999944720819349181830423845920038103070348953127528049",
            "100000000000000000000000000000000000000000000000000000000000055279180650818169576154079961896929651046872471951"
          ],
          [
            "-55279180650818169576154079961896929651046872471951",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999515247902609705921885709530476104069983830083830361",
            "100000000000000000000000000000000000000000000000000000000000484752097390294078114290469523895930016169916169639"
          ],
          [
            "-484752097390294078114290469523895930016169916169639",
            "484752097390294078114290469523895930016169916169639"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999995749725104933976025579684659182238149350349909829221",
            "100000000000000000000000000000000000000000000000000000000004250274895066023974420315340817761850649650090170779"
          ],
          [
            "-4250274895066023974420315340817761850649650090170779",
            "4250274895066023974420315340817761850649650090170779"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999962738790927564354471082038207294575032433090181128194",
            "100000000000000000000000000000000000000000000000000000000037261209072435645528917961792705424967566909818871806"
          ],
          [
            "-37261209072435645528917961792705424967566909818871806",
            "37261209072435645528917961792705424967566909818871806"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999673380133182593549196698812524094348582264978734967002",
            "100000000000000000000000000000000000000000000000000000000326619866817406450803301187475905651417735021265032998"
          ],
          [
            "-326619866817406450803301187475905651417735021265032998",
            "326619866817406450803301187475905651417735021265032998"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999997137293064827052318673389160291061961669023603454529895",
            "100000000000000000000000000000000000000000000000000000002862706935172947681326610839708938038330976396545470105"
          ],
          [
            "-2862706935172947681326610839708938038330976396545470105",
            "2862706935172947681326610839708938038330976396545470105"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999974912203148277500108207494469849294542506280575308906512",
            "100000000000000000000000000000000000000000000000000000025087796851722499891792505530150705457493719424691093488"
          ],
          [
            "-25087796851722499891792505530150705457493719424691093488",
            "25087796851722499891792505530150705457493719424691093488"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999780162378545222645772259035334312230983425182064542108011",
            "100000000000000000000000000000000000000000000000000000219837621454777354227740964665687769016574817935457891989"
          ],
          [
            "-219837621454777354227740964665687769016574817935457891989",
            "219837621454777354227740964665687769016574817935457891989"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999998073816259036090185445704672088721992946269869848486375063",
            "100000000000000000000000000000000000000000000000000001926183740963909814554295327911278007053730130151513624937"
          ],
          [
            "-1926183740963909814554295327911278007053730130151513624937",
            "1926183740963909814554295327911278007053730130151513624937"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999983124688349764401832539118302071729200266104897389525936401",
            "100000000000000000000000000000000000000000000000000016875311650235598167460881697928270799733895102610474063599"
          ],
          [
            "-16875311650235598167460881697928270799733895102610474063599",
            "16875311650235598167460881697928270799733895102610474063599"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999852168722272259771993458047603443598625539906481296169125440",
            "100000000000000000000000000000000000000000000000000147831277727740228006541952396556401374460093518703830874560"
          ],
          [
            "-147831277727740228006541952396556401374460093518703830874560",
            "147831277727740228006541952396556401374460093518703830874560"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999998705079184650217098765925168910151037015391896938172288678554",
            "100000000000000000000000000000000000000000000000001294920815349782901234074831089848962984608103061827711321446"
          ],
          [
            "-1294920815349782901234074831089848962984608103061827711321446",
            "1294920815349782901234074831089848962984608103061827711321446"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999988658141137561564630146724902538813917526380114050910450206702",
            "100000000000000000000000000000000000000000000000011341858862438435369853275097461186082473619885949089549793298"
          ],
          [
            "-11341858862438435369853275097461186082473619885949089549793298",
            "11341858862438435369853275097461186082473619885949089549793298"
          ]
        ]
      ],
      "multipliers": [
        [
          [
            "0",
            "0"
          ],
          [
            "0",
            "0"
          ]
        ],
        [
          [
            "-15305686611221181537310697730133036752151627512674637598111567311905177305023982360403240259840048882835443729",
            "-15305686611221181537310697730133036752151627512674637598111567311363603250197734347076053507960737945195315755"
          ],
          [
            "2618601693474603671987540840850263712356269897437987127275688624708257092272016296759827245541013729845930246",
            "2618601693474603671987540840850263712356269897437987127275688624982430106970386929475842209177170508826248901"
          ]
        ],
        [
          [
            "-32444541718998595233502341475281077986722962619252601387235357487689452492890462240734094519497294835992272619",
            "-32444541718998595233502341475281077986722962619252601387235357486350420940176612159770793196831865208627339884"
          ],
          [
            "20385067313607786783646329344101957126573081432769254036493437619804480999486994983004093431905528389448548499",
            "20385067313607786783646329344101957126573081432769254036493437620795045690672086557376840852992684246058582514"
          ]
        ],
        [
          [
            "-59226611591796575490537392588447478202016814032003817060380373979922547616801494782938187933483342386715546276",
            "-59226611591796575490537392588447478202016814032003817060380373977229022063660394044230208933222449467863913849"
          ],
          [
            "30925986316645301109013870440624028206541432073439058081861257044640163921351562860355167126579560185536731157",
            "30925986316645301109013870440624028206541432073439058081861257046724672935649422381046636105413218651713078806"
          ]
        ],
        [
          [
            "-46725370622036438322468863986070631121699938829720535938443404319696366828291561221871710560241188781898004452",
            "-46725370622036438322468863986070631121699938829720535938443404315789162426829372646486021470053767702139813996"
          ],
          [
            "37986880864460229444226165491861584303397066498931940479814091169967689455475202908178672091565340826896793518",
            "37986880864460229444226165491861584303397066498931940479814091173518310376650880718351003099349090744654043285"
          ]
        ],
        [
          [
            "-1771941968028837501943139414520320483777831092697151204934989618034124293836691231894279078881764732766343222",
            "-1771941968028837501943139414520320483777831092697151204934989617809891106741282580320856338317166584160343384"
          ],
          [
            "11366219980338350811650222863375516937960999165234826151166954392920870724310822973424045768818557156652263005",
            "11366219980338350811650222863375516937960999165234826151166954393720436933923667716705100150259017974908106753"
          ]
        ],
        [
          [
            "-2001540925517717249693256225253370692107354802080627605253156679908481609229577488496439763687553537607029",
            "-2001540925517717249693256225253370692107354802080627605253156679508772193483424382878111635402388611229004"
          ],
          [
            "363654333250625179547908343994046234016940160117189685536675159812265928214803339512357558571269557185057864",
            "363654333250625179547908343994046234016940160117189685536675159853916111672503651569454120335035402481761484"
          ]
        ],
        [
          [
            "-299787067480495013758208341881795478762193400425167002703827646130399649623407928427943488125241450149",
            "-299787067480495013758208341881795478762193400425167002703827646038843431411150446139047729374390851636"
          ],
          [
            "4429975318620891755175337079821536858081518368755846099474496554050053137676990843582342812295760446350177",
            "4429975318620891755175337079821536858081518368755846099474496554809460458171453511681479396412433649992369"
          ]
        ],
        [
          [
            "-10856877799760348563696992481772358846626282144092634020403246913304062095811535523214992861785468",
            "-10856877799760348563696992481772358846626282144092634020403246908782634492562293364549226607389657"
          ],
          [
            "26749519263794002403793265671167631136080424464684622243557269118374465015352577558466395409982815342309",
            "26749519263794002403793265671167631136080424464684622243557269124507126565880106224370549803363412637698"
          ]
        ],
        [
          [
            "-123454819536947618681658143193836606385581987893015131348481251246860408682038679922620519522",
            "-123454819536947618681658143193836606385581987893015131348481251181770916589156925791543319543"
          ],
          [
            "90599300983651079774356760460978058746736836415607378159253553785689983245768658728343224650717853193",
            "90599300983651079774356760460978058746736836415607378159253553811614779951841519258302495856514828905"
          ]
        ],
        [
          [
            "-520432426155768646262333915252586476122796274768521698404123435074619052618796503553744",
            "-520432426155768646262333915252586476122796274768521698404123434744149162806619512321628"
          ],
          [
            "186811403304222149246488190882773861400339039237709398790612970621722247865324471301500262200286339",
            "186811403304222149246488190882773861400339039237709398790612970685413184740571108129343219949240995"
          ]
        ],
        [
          [
            "-917204499568901444500780705160182195080872429815641006569594500588518681714609223",
            "-917204499568901444500780705160182195080872429815641006569594499911455523851225578"
          ],
          [
            "248964697796823031974974212644495286560458442831391082672538275968313105816477260782275750219487",
            "248964697796823031974974212644495286560458442831391082672538276066162429101190430770222109829538"
          ]
        ],
        [
          [
            "-741105233049197167927906036601124387212531663145626091918693716324832659957",
            "-741105233049197167927906036601124387212531663145626091918693715157817175701"
          ],
          [
            "224567191865780506052532579524926394986306171288578817351913986448065224598962547380846038995",
            "224567191865780506052532579524926394986306171288578817351913986547358006146659215295634370543"
          ]
        ],
        [
          [
            "-295491766302173085369698781175846008358009104234519904225685665702554",
            "-295491766302173085369698781175846008358009104234519904220530777614941"
          ],
          [
            "142236675528897129188535548905272878042816255763904046232999030244514221668238046784224314",
            "142236675528897129188535548905272878042816255763904046232999030313963739139572170042990516"
          ]
        ],
        [
          [
            "-61748144859804737257150572101283287701534602199541467881890198",
            "-61748144859804737257150572101283287701534602199493498109120528"
          ],
          [
            "65197942786806417063281785715472775531963452084724251554377634086559622369662344454879",
            "65197942786806417063281785715472775531963452084724251554377634121208551792020580835955"
          ]
        ],
        [
          [
            "-7112004372669797068714242280821395770134062222248459752",
            "-7112004372669797068714242280821395770133619893240724836"
          ],
          [
            "22180501627492357244223349686333073128124414038567806037809591212791074905109465584",
            "22180501627492357244223349686333073128124414038567806037809591225474347817188912973"
          ]
        ],
        [
          [
            "-471245422949798014019873095637443489863474467212",
            "-471245422949798014019873095637439440705692466640"
          ],
          [
            "5721905553233191762713212839849638881951486180933990516187289607156561962962563",
            "5721905553233191762713212839849638881951486180933990516187289617576707695278461"
          ]
        ],
        [
          [
            "-18638617553856710412900989618085803484193",
            "-18638617553856710412900952768841338458256"
          ],
          [
            "1140169872646662392249607998327504282498172840185333519450244970365269889558",
            "1140169872646662392249607998327504282498172840185333519450281820099198136110"
          ]
        ],
        [
          [
            "-454417910427055960563651432631931",
            "-454417910427055626834019293483984"
          ],
          [
            "178341755629898890220353906982594994500958882234318318673666884324438282",
            "178341755629898890220353906982594994500958882234318319007396516544069614"
          ]
        ],
        [
          [
            "-7025184735979013782962899",
            "-7025181725628047255071323"
          ],
          [
            "22209810092910633411857122239139894012913084940805797152927247352005",
            "22209810092910633411857122239139894012913084940808807503893775254061"
          ]
        ],
        [
          [
            "-27130901374794359081",
            "-68036511980727929"
          ],
          [
            "2229992656925284986807430200893284281146550780842402647871170510",
            "2229992656925284986807430200893284281146550807905267510684801664"
          ]
        ],
        [
          [
            "-242597514562316470970",
            "-455585980"
          ],
          [
            "182559960128959152298662407406800105533282411253145697164237",
            "182559960128959152298662407406800105533525008767707558049227"
          ]
        ],
        [
          [
            "-2169370781055166862285",
            "-1"
          ],
          [
            "12309372420969167721802470615883869947512445751612279610",
            "12309372420969167721802470615883872116883226806779141894"
          ]
        ],
        [
          [
            "-19358073431852921095789",
            "0"
          ],
          [
            "689857399859881126705651761533227114176058680251989",
            "689857399859881126705651761552585187607911601347781"
          ]
        ],
        [
          [
            "-172421653344167339608230",
            "0"
          ],
          [
            "32402530107515545727720872619534875569676125503",
            "32402530107515545727721045041188219737015733735"
          ]
        ],
        [
          [
            "-1533285390281660979026176",
            "0"
          ],
          [
            "1285239775335248520345391639459697752307747",
            "1285239775335248521878677029741358731333925"
          ]
        ],
        [
          [
            "-13615693546213162393056755",
            "0"
          ],
          [
            "43350142788103619756511086430203906737",
            "43350142788117235450057299592596963494"
          ]
        ],
        [
          [
            "-120757237661721866993836710",
            "0"
          ],
          [
            "1251332746672786425265194596864407",
            "1251332867430024086987061590701120"
          ]
        ],
        [
          [
            "-1069802675949611418763949014",
            "0"
          ],
          [
            "31024277602538731144154521297",
            "32094080278488342562918470314"
          ]
        ],
        [
          [
            "-9468105747382039887373276696",
            "2"
          ],
          [
            "-2",
            "9468105747382039887373276696"
          ]
        ],
        [
          [
            "-83721319023902713824262794363",
            "2"
          ],
          [
            "-2",
            "83721319023902713824262794363"
          ]
        ],
        [
          [
            "-739709558062695038535025289861",
            "739709558062695038535025289861"
          ],
          [
            "-2",
            "739709558062695038535025289861"
          ]
        ],
        [
          [
            "-6530888483625190599864859210572",
            "6530888483625190599864859210572"
          ],
          [
            "-2",
            "6530888483625190599864859210572"
          ]
        ],
        [
          [
            "-57623365801898349079833689244255",
            "57623365801898349079833689244255"
          ],
          [
            "-2",
            "57623365801898349079833689244255"
          ]
        ],
        [
          [
            "-508119852831118203788139973693707",
            "508119852831118203788139973693707"
          ],
          [
            "-2",
            "508119852831118203788139973693707"
          ]
        ],
        [
          [
            "-4478140519102931826832057764751877",
            "4478140519102931826832057764751877"
          ],
          [
            "-2",
            "4478140519102931826832057764751877"
          ]
        ],
        [
          [
            "-39446955985081665803945745125879144",
            "39446955985081665803945745125879144"
          ],
          [
            "-2",
            "39446955985081665803945745125879144"
          ]
        ],
        [
          [
            "-347321337044628950972079750510205550",
            "347321337044628950972079750510205550"
          ],
          [
            "-2",
            "347321337044628950972079750510205550"
          ]
        ],
        [
          [
            "-3056804369927753898032169600207432043",
            "3056804369927753898032169600207432043"
          ],
          [
            "-2",
            "3056804369927753898032169600207432043"
          ]
        ],
        [
          [
            "-26892821839653218864982050255329199178",
            "26892821839653218864982050255329199178"
          ],
          [
            "-2",
            "26892821839653218864982050255329199178"
          ]
        ],
        [
          [
            "-236510549252968439232800778102743964171",
            "236510549252968439232800778102743964171"
          ],
          [
            "-2",
            "236510549252968439232800778102743964171"
          ]
        ],
        [
          [
            "-2079321526643806964778395822324651160882",
            "2079321526643806964778395822324651160882"
          ],
          [
            "-2",
            "2079321526643806964778395822324651160882"
          ]
        ],
        [
          [
            "-18275119396763301488345182939435945089816",
            "18275119396763301488345182939435945089816"
          ],
          [
            "-2",
            "18275119396763301488345182939435945089816"
          ]
        ],
        [
          [
            "-160574171843077145735481790167298624000365",
            "160574171843077145735481790167298624000365"
          ],
          [
            "-2",
            "160574171843077145735481790167298624000365"
          ]
        ],
        [
          [
            "-1410511490517741748775531530417646099418923",
            "1410511490517741748775531530417646099418923"
          ],
          [
            "-2",
            "1410511490517741748775531530417646099418923"
          ]
        ],
        [
          [
            "-12387133893088936491336315809053198373679001",
            "12387133893088936491336315809053198373679001"
          ],
          [
            "-2",
            "12387133893088936491336315809053198373679001"
          ]
        ],
        [
          [
            "-108759049895082934193386064982527142589618791",
            "108759049895082934193386064982527142589618791"
          ],
          [
            "-2",
            "108759049895082934193386064982527142589618791"
          ]
        ],
        [
          [
            "-954699805365331102460002871940872216445473976",
            "954699805365331102460002871940872216445473976"
          ],
          [
            "-2",
            "954699805365331102460002871940872216445473976"
          ]
        ],
        [
          [
            "-8378785141608664283910982668886917228353856436",
            "8378785141608664283910982668886917228353856436"
          ],
          [
            "-2",
            "8378785141608664283910982668886917228353856436"
          ]
        ],
        [
          [
            "-73521355478340199726771129097462130925760677745",
            "73521355478340199726771129097462130925760677745"
          ],
          [
            "-2",
            "73521355478340199726771129097462130925760677745"
          ]
        ],
        [
          [
            "-645014065856293221299377062298906932242574810592",
            "645014065856293221299377062298906932242574810592"
          ],
          [
            "-2",
            "645014065856293221299377062298906932242574810592"
          ]
        ],
        [
          [
            "-5657866448092403432352937296130060573969785516234",
            "5657866448092403432352937296130060573969785516234"
          ],
          [
            "-2",
            "5657866448092403432352937296130060573969785516234"
          ]
        ],
        [
          [
            "-49621314202725766143801142665766869077077086955721",
            "49621314202725766143801142665766869077077086955721"
          ],
          [
            "-2",
            "49621314202725766143801142665766869077077086955721"
          ]
        ],
        [
          [
            "-435130783187568311970489326858129060939092829213922",
            "435130783187568311970489326858129060939092829213922"
          ],
          [
            "-435130783187568311970489326858129060939092829213922",
            "435130783187568311970489326858129060939092829213922"
          ]
        ],
        [
          [
            "-3815144111878455662449826013959632789710557260956861",
            "3815144111878455662449826013959632789710557260956861"
          ],
          [
            "-3815144111878455662449826013959632789710557260956861",
            "3815144111878455662449826013959632789710557260956861"
          ]
        ],
        [
          [
            "-33446064960557189866468135778745792177856352557914949",
            "33446064960557189866468135778745792177856352557914949"
          ],
          [
            "-33446064960557189866468135778745792177856352557914949",
            "33446064960557189866468135778745792177856352557914949"
          ]
        ],
        [
          [
            "-293173801856849260936833051697159859239878668707118053",
            "293173801856849260936833051697159859239878668707118053"
          ],
          [
            "-293173801856849260936833051697159859239878668707118053",
            "293173801856849260936833051697159859239878668707118053"
          ]
        ],
        [
          [
            "-2569533133316098420389777788011778179091097727838352056",
            "2569533133316098420389777788011778179091097727838352056"
          ],
          [
            "-2569533133316098420389777788011778179091097727838352056",
            "2569533133316098420389777788011778179091097727838352056"
          ]
        ],
        [
          [
            "-22518263718406401471402727742138927278402621696852741457",
            "22518263718406401471402727742138927278402621696852741457"
          ],
          [
            "-22518263718406401471402727742138927278402621696852741457",
            "22518263718406401471402727742138927278402621696852741457"
          ]
        ],
        [
          [
            "-197319357736370952756338236923548841738172196238605152280",
            "197319357736370952756338236923548841738172196238605152280"
          ],
          [
            "-197319357736370952756338236923548841738172196238605152280",
            "197319357736370952756338236923548841738172196238605152280"
          ]
        ],
        [
          [
            "-1728864383227538861797957090987729165315557933912908606820",
            "1728864383227538861797957090987729165315557933912908606820"
          ],
          [
            "-1728864383227538861797957090987729165315557933912908606820",
            "1728864383227538861797957090987729165315557933912908606820"
          ]
        ],
        [
          [
            "-15146447267008059305662924606940541634418337168697575754249",
            "15146447267008059305662924606940541634418337168697575754249"
          ],
          [
            "-15146447267008059305662924606940541634418337168697575754249",
            "15146447267008059305662924606940541634418337168697575754249"
          ]
        ],
        [
          [
            "-132684830460732168700879027789615859740041756350007045354779",
            "132684830460732168700879027789615859740041756350007045354779"
          ],
          [
            "-132684830460732168700879027789615859740041756350007045354779",
            "132684830460732168700879027789615859740041756350007045354779"
          ]
        ],
        [
          [
            "-1162235984889050732533195803300233103244566346711881298602872",
            "1162235984889050732533195803300233103244566346711881298602872"
          ],
          [
            "-1162235984889050732533195803300233103244566346711881298602872",
            "1162235984889050732533195803300233103244566346711881298602872"
          ]
        ]
      ],
      "inverse_row_bound_numerators": [
        "1290895963803409619158796325908867589164476620047623324326475672206560275204328465338342487524576939611858352622",
        "126010808415969775376217978950173434205552286875083824740676750450800634004476422552833775477234810542967460547",
        "83268677635722340957702437951772721505241181091554068790027718105670950916814049403789107935683547888301235610",
        "200710183773271012183831502946211222031226237051499406795766075733521483128928458014095115537920027312416003296",
        "335943124487392455832948539960447550840057402141536832992114159092674600392238607758269272562463958033987249648",
        "141203431927313446881517358337548084931900900636229935574255804157937880321872235305958090857606042574613103078",
        "100520034054993726765914116980561477352413710388971477386073478410933253918627130350646967219784922112692778355",
        "100004489992296765808882929009449092003494118955225114297669888924419744817724734317331524499622229904620996174",
        "100000026876109127439772275119250455305204009625328530261510596363039661047628426512086757964728129051385543817",
        "100000000090857859412277196027289436261343792909788597507427481057193229280363134192951559345067948717587800622",
        "100000000000187155653081552858222655483860231355621843989744706572809929601125410064783495428535077489105795791",
        "100000000000000249274836001678113679904578677459575996838673960220555236091881313344612910914667006370161875016",
        "100000000000000000224763366849080687558050557832711738823308394079508051607068012157576410026815215206931086533",
        "100000000000000000000142326477383722370608454367424422384776980553378289520217812975573043470335105445412325959",
        "100000000000000000000000065228454083032017292221992141481186100666617474428608178218443082397331209631559855773",
        "100000000000000000000000000022188362964605069019057725393134579600813817503045954722328205618555534620213970511",
        "100000000000000000000000000000005723470228256139855883476241989293736972218586665631680110608132340517402064346",
        "100000000000000000000000000000000001140414350505814376047525205266499614099311622681718462240033124706703940772",
        "100000000000000000000000000000000000000178372171154353814088406938118366391269684169614387071373238394894805155",
        "100000000000000000000000000000000000000000022212861134614078173116158261005177064092056253209882937971127153617",
        "100000000000000000000000000000000000000000000002230242215592519707199398939637566705240559209070573042243407784",
        "100000000000000000000000000000000000000000000000000182576773369606929819843103177784805477132121915382739019240",
        "100000000000000000000000000000000000000000000000000000012310313978967665230423374802410778614236865944698235494",
        "100000000000000000000000000000000000000000000000000000000000689901593596867574264401814115549394740673469828574",
        "100000000000000000000000000000000000000000000000000000000000000032404281889145084283999256205920221776493828381",
        "100000000000000000000000000000000000000000000000000000000000000000001285298825156777261816336704819417868730234",
        "100000000000000000000000000000000000000000000000000000000000000000000000043351846318584783450992985125542534622",
        "100000000000000000000000000000000000000000000000000000000000000000000000000001251379642855908287741245215505637",
        "100000000000000000000000000000000000000000000000000000000000000000000000000000000073175911295865336368703424131",
        "100000000000000000000000000000000000000000000000000000000000000000000000000000000372757699085139014846544284232",
        "100000000000000000000000000000000000000000000000000000000000000000000000000000004773142624471781086507202916608",
        "100000000000000000000000000000000000000000000000000000000000000000000000000000043623588250127313830399307002582",
        "100000000000000000000000000000000000000000000000000000000000000000000000000000384925525713141238078191290728946",
        "100000000000000000000000000000000000000000000000000000000000000000000000000003394459311798099317207841977627756",
        "100000000000000000000000000000000000000000000000000000000000000000000000000029917562231604300183721186430673488",
        "100000000000000000000000000000000000000000000000000000000000000000000000000263550579025107585784666817343786110",
        "100000000000000000000000000000000000000000000000000000000000000000000000002320609758178263700656152973816508148",
        "100000000000000000000000000000000000000000000000000000000000000000000000020424754241834297094025496104305825542",
        "100000000000000000000000000000000000000000000000000000000000000000000000179697757257485836578085319133219787310",
        "100000000000000000000000000000000000000000000000000000000000000000000001580420226555729948586696970148438980078",
        "100000000000000000000000000000000000000000000000000000000000000000000013894992455380652424067179602564370750302",
        "100000000000000000000000000000000000000000000000000000000000000000000122126645540442650718741472570563577504172",
        "100000000000000000000000000000000000000000000000000000000000000000001073095747439042683342961838640407414541070",
        "100000000000000000000000000000000000000000000000000000000000000000009426513974164913367066079923509668340515712",
        "100000000000000000000000000000000000000000000000000000000000000000082785872301640069440671084036825066838587528",
        "100000000000000000000000000000000000000000000000000000000000000000726877102729031224108334284749482045779786736",
        "100000000000000000000000000000000000000000000000000000000000000006380753131562484219920333621540396154210556586",
        "100000000000000000000000000000000000000000000000000000000000000056000909681843972318225913244966736668795982456",
        "100000000000000000000000000000000000000000000000000000000000000491400843719693184064092670598094288924687205070",
        "100000000000000000000000000000000000000000000000000000000000004311212528007800526156889148378214379010012930006",
        "100000000000000000000000000000000000000000000000000000000000037817283083692179921913886150573805037274161960940",
        "100000000000000000000000000000000000000000000000000000000000331675083904909017456924479771381577906281234831714",
        "100000000000000000000000000000000000000000000000000000000002908512584341764468685742817143375580097019497017842",
        "100000000000000000000000000000000000000000000000000000000025501649370396143846521892044906571103897900541024682",
        "100000000000000000000000000000000000000000000000000000000223567254434613873173507770756232549805401458913230844",
        "100000000000000000000000000000000000000000000000000000001959719200904438704819807124855433908506410127590197996",
        "100000000000000000000000000000000000000000000000000000017176241611037686087959665038253628229985858379272820645",
        "100000000000000000000000000000000000000000000000000000150526781110334999350755033180904232744962316548146561629",
        "100000000000000000000000000000000000000000000000000001319025728728664125366445787994126614099448907612747405305",
        "100000000000000000000000000000000000000000000000000011557102445783458887325771967467668042322380780909085846360",
        "100000000000000000000000000000000000000000000000000101251869901413589004765290187569624798403370615663158800518",
        "100000000000000000000000000000000000000000000000000886987666366441368039251714379338408246760561112247112182029",
        "100000000000000000000000000000000000000000000000007769524892098697407404448986539093777907648618372344089510409",
        "100000000000000000000000000000000000000000000000047691907419531842944479491996445210536383612237231472539139198"
      ]
    },
    {
      "parity": 1,
      "degrees": [
        3,
        5,
        7,
        9,
        11,
        13,
        15,
        17,
        19,
        21,
        23,
        25,
        27,
        29,
        31,
        33,
        35,
        37,
        39,
        41,
        43,
        45,
        47,
        49,
        51,
        53,
        55,
        57,
        59,
        61,
        63,
        65,
        67,
        69,
        71,
        73,
        75,
        77,
        79,
        81,
        83,
        85,
        87,
        89,
        91,
        93,
        95,
        97,
        99,
        101,
        103,
        105,
        107,
        109,
        111,
        113,
        115,
        117,
        119,
        121,
        123,
        125,
        127,
        129
      ],
      "pivots": [
        [
          [
            "-139868166500061591610994319190019641392683212854702683183576823689653710063761454817838469211817076256862956491",
            "-139868166500061591610994319190019641392683212854702683183576823689068850280916835728802810446865928419569399206"
          ],
          [
            "161213980353201982862437302401516931005641899431022145688454357997010317860827398120267999132500247885265549443",
            "161213980353201982862437302401516931005641899431022145688454357997504191011454088445739596334744937726377078639"
          ]
        ],
        [
          [
            "195272064259136792303699169742714913371236291913641733714680878258790528770321680726148577263047442067731227483",
            "195272064259136792303699169742714913371236291913641733714680878260357456823871952152250337890576230468198154697"
          ],
          [
            "312891903684791937460088738329077267973356648402394081294258546940869156735442609032575649321628247313276535187",
            "312891903684791937460088738329077267973356648402394081294258546943097700922377774862305651726154386115582812589"
          ]
        ],
        [
          [
            "261908327934890448179156876610901657124589280673815892837920393203684372507240388516893975865481235248574966328",
            "261908327934890448179156876610901657124589280673815892837920393206292653324442707997659833520507855001020142643"
          ],
          [
            "-96712357628002994870031377377466037492859618107749720175977368797221239454834117206094346201918526419659661146",
            "-96712357628002994870031377377466037492859618107749720175977368793841802147326164470863037797639974941773088973"
          ]
        ],
        [
          [
            "110504837765692944309348283031252607830418575649458474221561699233241013855149008687924698940386541754448460439",
            "110504837765692944309348283031252607830418575649458474221561699233942265358593680617654084198877243054117935030"
          ],
          [
            "-43173178401752587433782326944385935912510371164977509216694212191299809729195517636360283832305250899492797106",
            "-43173178401752587433782326944385935912510371164977509216694212189013734460319203634331506176006205973502451750"
          ]
        ],
        [
          [
            "100301388137438172496349321443532804222129324726095818946719912846502759259324603934760591875989816856579876616",
            "100301388137438172496349321443532804222129324726095818946719912846532913556160005597185170913776938251552053815"
          ],
          [
            "-2941314021450712580157619563927171449007412292539453016149703146962583849698932313602855141992248738966447085",
            "-2941314021450712580157619563927171449007412292539453016149703146708753082808929151004336389031423599411326427"
          ]
        ],
        [
          [
            "100000453699418182366722108666943837707905636945709396307952764289069696980325494732797621652771880332101059633",
            "100000453699418182366722108666943837707905636945709396307952764289069767191786263860465199077033123252014869561"
          ],
          [
            "-59989434492159387910564062878873024335570264348775133717473683063763349548643760144384881842143907764689712",
            "-59989434492159387910564062878873024335570264348775133717473683056070999365025329092240399253759421359586246"
          ]
        ],
        [
          [
            "100000000072890218224094976777779973745492917242087111402737025601596523197589187549891153480717979532248340810",
            "100000000072890218224094976777779973745492917242087111402737025601596523216336504727529292088435200730765937825"
          ],
          [
            "-512375563421244428085939480836090985303090653484405421867867347959613683974179942343556689917430898298700",
            "-512375563421244428085939480836090985303090653484405421867867347865014824575826021148276429865218652865213"
          ]
        ],
        [
          [
            "100000000000002720317487406789832276487108269048795157835740821178630624420400472829089999031616337710708799047",
            "100000000000002720317487406789832276487108269048795157835740821178630624420401469290842668859174463292559247475"
          ],
          [
            "-2299572990263357166285209139729049617887292856700726714502507039753536275198791333166442616837059977716",
            "-2299572990263357166285209139729049617887292856700726714502507039197004552533871132338758541436437621238"
          ]
        ],
        [
          [
            "100000000000000000031416071124283419654862398512933926119727975616499307210694015670215489846381631565767320465",
            "100000000000000000031416071124283419654862398512933926119727975616499307210694015685188494906441682387196026812"
          ],
          [
            "-6031176379285227869146987944699508088058175467752481617556061059024933055915061324380091567144375471",
            "-6031176379285227869146987944699508088058175467752481617556061057225489178538934377941616369062872604"
          ]
        ],
        [
          [
            "100000000000000000000000133585632319635899714201886572256878870880695852091328730865227885237879061371293718226",
            "100000000000000000000000133585632319635899714201886572256878870880695852091328730865227963370486817578408917595"
          ],
          [
            "-9929391174341661703869579632180121105303248546814356870196230087441156145742104114274171828533871",
            "-9929391174341661703869579632180121105303248546814356870196230083940659422732024174012993915922816"
          ]
        ],
        [
          [
            "100000000000000000000000000000236606500186225778917325638055180418758668165738581867829681339439469821710895730",
            "100000000000000000000000000000236606500186225778917325638055180418758668165738581867829681339602547126980864967"
          ],
          [
            "-10820530099626257106197193849474414322923306733148684802008406835085316628775380740340014017277",
            "-10820530099626257106197193849474414322923306733148684802008406830713919187165682378111838592326"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000191732464105489591235685721311520389149152850092680769160201794679934438139",
            "100000000000000000000000000000000000191732464105489591235685721311520389149152850092680769160201796691317495636"
          ],
          [
            "-8134949559542808383416540694880546621975430745280762390795712850373336103769675721029199657",
            "-8134949559542808383416540694880546621975430745280762390795712846692427094046664318022238646"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000076571687777574660983166472008173117280626432587901503000566803044757",
            "100000000000000000000000000000000000000000076571687777574660983166472008173117280626432587901503017994865999452"
          ],
          [
            "-4362580943727341850526099220562109748629514583867672588779079448702318228630324487130391",
            "-4362580943727341850526099220562109748629514583867672588779079446529859093498297039840168"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000000016014444816416610170439287686607874181738248327560710780816237",
            "100000000000000000000000000000000000000000000000016014444816416610170439287686607874181738248327722269092579105"
          ],
          [
            "-1715554229066918989751508573570961573025225223712320801667781566782436243556791835349",
            "-1715554229066918989751508573570961573025225223712320801667781565855081526309449708168"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000000000000001845129075512744900606121437737244329882798150074291832",
            "100000000000000000000000000000000000000000000000000000001845129075512744900606121437737244329884283356492556252"
          ],
          [
            "-506337885788499417810085475410934245059042903961550604552109173156033227628574442",
            "-506337885788499417810085475410934245059042903961550604552109172861089645261226248"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000000000000000000000122260762039941204294550708090647760929872772102",
            "100000000000000000000000000000000000000000000000000000000000000122260762039941204294550708090661323515022044037"
          ],
          [
            "-114417933480095883700577706787796059465177075760559581868005384573105092063822",
            "-114417933480095883700577706787796059465177075760559581868005370963479777235177"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000000000000000000000000000004834666437607139444175331673892150456187",
            "100000000000000000000000000000000000000000000000000000000000000000000004834666437607139444175454852810334936681"
          ],
          [
            "-20139661258521428676243065185838432076838312485607372548600633925850213793",
            "-20139661258521428676243065185838432076838312485607372548477454998918863343"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000000000000000000000000000000000000117831396999002917845500564946231",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000117831396999004031579766715271769"
          ],
          [
            "-2803292637483367370855420684737225571881806076384110636123253915578427",
            "-2803292637483367370855420684737225571881806076384109522388987763974570"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000001820862679544887121153939",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000001820872711822790013593201"
          ],
          [
            "-312702882594041183379143686804488141326840774319883001075368951583",
            "-312702882594041183379143686804488141326840774309850723172476512172"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000017368782399417103",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000090100692688489701269"
          ],
          [
            "-28287579199039809521434069888788540405112971135033525819733223",
            "-28287579199039809521434069888788540405112881051709619729449056"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000116336813",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000806714195159674605439"
          ],
          [
            "-2097388427050111120194813879337309269269859789894674609068",
            "-2097388427050111120194813879337309268463145594735116340441"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000000007207597141036892364888"
          ],
          [
            "-128690286408951163024962024597945033880364575701108599",
            "-128690286408951163024962024597937826283223538808743710"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000000064267602436149556625495"
          ],
          [
            "-6591311570521452838269503655598571669926814210753",
            "-6591311570521452838269503591330969233777257585256"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000000572053214215339842505362"
          ],
          [
            "-284050832346177412139939281922042049814179718",
            "-284050832346177412139367228707826709971674355"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000005084133607950631869793124"
          ],
          [
            "-10374439627040493615840167475301552511860",
            "-10374439627040488531706559524669682718735"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000045124490772290860771591405"
          ],
          [
            "-323271423562891916253592914421908534",
            "-323271423517767425481302053650317128"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000400026870390918635737533052"
          ],
          [
            "-8647238742996643843382047437631",
            "-8646838716126252924746309904577"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000003542455354315381223887439543"
          ],
          [
            "-3542455354315381223887439542",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999998",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000031340564237456557587026611485"
          ],
          [
            "-31340564237456557587026611485",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999998",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000277037530215917954415825646102"
          ],
          [
            "-277037530215917954415825646102",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999997801866401480375604689265710913",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000002447013547606723144567105070494"
          ],
          [
            "-2447013547606723144567105070494",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999978401079899405379650745295779989",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000021598920100594620349254704220011"
          ],
          [
            "-21598920100594620349254704220011",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999809474295941335563310297139042039",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000190525704058664436689702860957961"
          ],
          [
            "-190525704058664436689702860957961",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999998320323659019271332702095175070704",
            "100000000000000000000000000000000000000000000000000000000000000000000000000001679676340980728667297904824929296"
          ],
          [
            "-1679676340980728667297904824929296",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999985199721765142990282982788996919405",
            "100000000000000000000000000000000000000000000000000000000000000000000000000014800278234857009717017211003080595"
          ],
          [
            "-14800278234857009717017211003080595",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999869651603971474019852841177796430788",
            "100000000000000000000000000000000000000000000000000000000000000000000000000130348396028525980147158822203569212"
          ],
          [
            "-130348396028525980147158822203569212",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999998852506565759889301258424909606490968",
            "100000000000000000000000000000000000000000000000000000000000000000000000001147493434240110698741575090393509032"
          ],
          [
            "-1147493434240110698741575090393509032",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999989902385988958537476052290435010179047",
            "100000000000000000000000000000000000000000000000000000000000000000000000010097614011041462523947709564989820953"
          ],
          [
            "-10097614011041462523947709564989820953",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999911177070200770401381320042022368321268",
            "100000000000000000000000000000000000000000000000000000000000000000000000088822929799229598618679957977631678732"
          ],
          [
            "-88822929799229598618679957977631678732",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999218945147636416356250313970615674093558",
            "100000000000000000000000000000000000000000000000000000000000000000000000781054852363583643749686029384325906442"
          ],
          [
            "-781054852363583643749686029384325906442",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999993134072630027182744185585434803164467459",
            "100000000000000000000000000000000000000000000000000000000000000000000006865927369972817255814414565196835532541"
          ],
          [
            "-6865927369972817255814414565196835532541",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999939662383814645346451178194365624923219639",
            "100000000000000000000000000000000000000000000000000000000000000000000060337616185354653548821805634375076780361"
          ],
          [
            "-60337616185354653548821805634375076780361",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999469900419930218475226667018272250280165977",
            "100000000000000000000000000000000000000000000000000000000000000000000530099580069781524773332981727749719834023"
          ],
          [
            "-530099580069781524773332981727749719834023",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999995343973973908296502255603209660924153773281",
            "100000000000000000000000000000000000000000000000000000000000000000004656026026091703497744396790339075846226719"
          ],
          [
            "-4656026026091703497744396790339075846226719",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999959114484337064624451997949750749332647940419",
            "100000000000000000000000000000000000000000000000000000000000000000040885515662935375548002050249250667352059581"
          ],
          [
            "-40885515662935375548002050249250667352059581",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999641056119310286748269434077026438590592271599",
            "100000000000000000000000000000000000000000000000000000000000000000358943880689713251730565922973561409407728401"
          ],
          [
            "-358943880689713251730565922973561409407728401",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999996849402789336337537081494392589769544341218541",
            "100000000000000000000000000000000000000000000000000000000000000003150597210663662462918505607410230455658781459"
          ],
          [
            "-3150597210663662462918505607410230455658781459",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999972351332564898178207967395894308666822881801689",
            "100000000000000000000000000000000000000000000000000000000000000027648667435101821792032604105691333177118198311"
          ],
          [
            "-27648667435101821792032604105691333177118198311",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999757408390367335666473711285101846463269740910858",
            "100000000000000000000000000000000000000000000000000000000000000242591609632664333526288714898153536730259089142"
          ],
          [
            "-242591609632664333526288714898153536730259089142",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999997871849030284407800730098705347713070472090893227",
            "100000000000000000000000000000000000000000000000000000000000002128150969715592199269901294652286929527909106773"
          ],
          [
            "-2128150969715592199269901294652286929527909106773",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999981333683388788859573831860725484227643855742428171",
            "100000000000000000000000000000000000000000000000000000000000018666316611211140426168139274515772356144257571829"
          ],
          [
            "-18666316611211140426168139274515772356144257571829",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999836300080658230921510489865924087276567340156019319",
            "100000000000000000000000000000000000000000000000000000000000163699919341769078489510134075912723432659843980681"
          ],
          [
            "-163699919341769078489510134075912723432659843980681",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999998564590757441504196994744626417572566281375669142485",
            "100000000000000000000000000000000000000000000000000000000001435409242558495803005255373582427433718624330857515"
          ],
          [
            "-1435409242558495803005255373582427433718624330857515",
            "1435409242558495803005255373582427433718624330857515"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999987415268468848868949059741392213128334684676343850572",
            "100000000000000000000000000000000000000000000000000000000012584731531151131050940258607786871665315323656149428"
          ],
          [
            "-12584731531151131050940258607786871665315323656149428",
            "12584731531151131050940258607786871665315323656149428"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999889679463015142602032706849789302026135719526073167886",
            "100000000000000000000000000000000000000000000000000000000110320536984857397967293150210697973864280473926832114"
          ],
          [
            "-110320536984857397967293150210697973864280473926832114",
            "110320536984857397967293150210697973864280473926832114"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999033023342578087181043303399173774989643260649126106858",
            "100000000000000000000000000000000000000000000000000000000966976657421912818956696600826225010356739350873893142"
          ],
          [
            "-966976657421912818956696600826225010356739350873893142",
            "966976657421912818956696600826225010356739350873893142"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999991525274734907526897912729425764729189246001311894228191",
            "100000000000000000000000000000000000000000000000000000008474725265092473102087270574235270810753998688105771809"
          ],
          [
            "-8474725265092473102087270574235270810753998688105771809",
            "8474725265092473102087270574235270810753998688105771809"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999925734366890977277713631628372366227952778605066053586054",
            "100000000000000000000000000000000000000000000000000000074265633109022722286368371627633772047221394933946413946"
          ],
          [
            "-74265633109022722286368371627633772047221394933946413946",
            "74265633109022722286368371627633772047221394933946413946"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999349263452612471101892562646500070816128353565852162011286",
            "100000000000000000000000000000000000000000000000000000650736547387528898107437353499929183871646434147837988714"
          ],
          [
            "-650736547387528898107437353499929183871646434147837988714",
            "650736547387528898107437353499929183871646434147837988714"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999994298622111450512306482865435313247189446152458272208498710",
            "100000000000000000000000000000000000000000000000000005701377888549487693517134564686752810553847541727791501290"
          ],
          [
            "-5701377888549487693517134564686752810553847541727791501290",
            "5701377888549487693517134564686752810553847541727791501290"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999950052484670005614017413043255305050277042162862045271055158",
            "100000000000000000000000000000000000000000000000000049947515329994385982586956744694949722957837137954728944842"
          ],
          [
            "-49947515329994385982586956744694949722957837137954728944842",
            "49947515329994385982586956744694949722957837137954728944842"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999562468462705336855395318062334535544947996070988861829377897",
            "100000000000000000000000000000000000000000000000000437531537294663144604681937665464455052003929011138170622103"
          ],
          [
            "-437531537294663144604681937665464455052003929011138170622103",
            "437531537294663144604681937665464455052003929011138170622103"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999996167624106758580843755796602708085736312699536065611709911161",
            "100000000000000000000000000000000000000000000000003832375893241419156244203397291914263687300463934388290088839"
          ],
          [
            "-3832375893241419156244203397291914263687300463934388290088839",
            "3832375893241419156244203397291914263687300463934388290088839"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999966434599341208162494843391480452219668493344496222326623731784",
            "100000000000000000000000000000000000000000000000033565400658791837505156608519547780331506655503777673376268216"
          ],
          [
            "-33565400658791837505156608519547780331506655503777673376268216",
            "33565400658791837505156608519547780331506655503777673376268216"
          ]
        ]
      ],
      "multipliers": [
        [
          [
            "0",
            "0"
          ],
          [
            "0",
            "0"
          ]
        ],
        [
          [
            "-20062213000136049800741304245659620302850848517914638729486767425506094605714134085089905311153992280896857859",
            "-20062213000136049800741304245659620302850848517914638729486767425240504412356313197961197478060385778654191170"
          ],
          [
            "10618942633168866571118193296108244886058347694676492958868346415885452601490871847373383061009194994897653347",
            "10618942633168866571118193296108244886058347694676492958868346416087521964867646806805730645908060684669418240"
          ]
        ],
        [
          [
            "-45523311733083781004033424138520618593861470936458422407483321260679228531457133826151945169383186826409605189",
            "-45523311733083781004033424138520618593861470936458422407483321259500726348322765173249733928115708804678648258"
          ],
          [
            "29451416302505860463874556155536852316382394980451429855163929475035100862233949502029887057418283009324846786",
            "29451416302505860463874556155536852316382394980451429855163929476020767396896735098452150316956021111159422153"
          ]
        ],
        [
          [
            "-60620204031460610802024988982880972603406338160756948628369324585913907849246033086317663208676235662884688392",
            "-60620204031460610802024988982880972603406338160756948628369324582787163573077533370061130976587458508382969490"
          ],
          [
            "32295551035256352208148233447556530760377218248482814759551338593887700249498342735584830027058892267133325676",
            "32295551035256352208148233447556530760377218248482814759551338596443896634149481625979124767942619476644154664"
          ]
        ],
        [
          [
            "-16675064555129953441031032221449999720601102572575009396034273714700616980861159941834099374393653155714577702",
            "-16675064555129953441031032221449999720601102572575009396034273712973155427937150764480199667027333411545430570"
          ],
          [
            "31730135707147157895061753182171857772422035135176485838607199480069981595609051739001087231849506936931222188",
            "31730135707147157895061753182171857772422035135176485838607199482476196205106980845569420891844828725843162488"
          ]
        ],
        [
          [
            "-81216016212248901983580514239267895738629634438051036874146043168297230196898690470137384985676599822034733",
            "-81216016212248901983580514239267895738629634438051036874146043155498693710435135218197676880927677680840978"
          ],
          [
            "2368993693127385676252186960150888729348740847318048162691598129022225237482623050814675328667961717944591968",
            "2368993693127385676252186960150888729348740847318048162691598129231059342400533317137166928612540133410621166"
          ]
        ],
        [
          [
            "-29949795305882091452959457252806079630067441200621707209867643290779387543100346757129147042746242163889",
            "-29949795305882091452959457252806079630067441200621707209867643283258051068902710634239205444602047160472"
          ],
          [
            "44280118103081079147399143132070386049624142602292393025713956952061711888430678114443110933346543454470195",
            "44280118103081079147399143132070386049624142602292393025713956958380467376906437993691447052964154469293832"
          ]
        ],
        [
          [
            "-2112575664988986669312499285481509518843403404349953291586457113225912440450419047790118635109892290",
            "-2112575664988986669312499285481509518843403404349953291586457112463831711135906918926812040723915910"
          ],
          [
            "372401716005941756742101544963674490561638838473658261577857570732202751093926297475251255162170138594912",
            "372401716005941756742101544963674490561638838473658261577857570806818778211590242120013654507354839665038"
          ]
        ],
        [
          [
            "-41819550347153471269172920757368863888260564214065809103669597674896469097927330958210237142265",
            "-41819550347153471269172920757368863888260564214065809103669597655154106626321637675040536508091"
          ],
          [
            "1663791816160027631558036531273168729384676593918405749347608537188602317888390811779086801505456476481",
            "1663791816160027631558036531273168729384676593918405749347608537617712347916120915862861555346362787370"
          ]
        ],
        [
          [
            "-284573311425240488930648564890207989315093204136207099015293794621107248632130451118550936",
            "-284573311425240488930648564890207989315093204136207099015293794455596857214329326076153696"
          ],
          [
            "4359239821262521880246793933844683288867075870431742991807658568022496503779396991568646985964370510",
            "4359239821262521880246793933844683288867075870431742991807658569390654551877553813636490926640160508"
          ]
        ],
        [
          [
            "-765647895611576557444542724581788995403437787879644171551492148127667252114404041951",
            "-765647895611576557444542724581788995403437787879644171551492147601499427768825691010"
          ],
          [
            "7179601567354229385726371969125117194321663999457658460100364470308194873081981390285541501747933",
            "7179601567354229385726371969125117194321663999457658460100364472945557704085490376608300817559076"
          ]
        ],
        [
          [
            "-904389021227934845711138136399034161533906537030997038595397175558591519138969",
            "-904389021227934845711138136399034161533906537030997038595397174846021627250935"
          ],
          [
            "7831688403727253652045731390271006066174884087247697939867103014072821904576078775416198564889",
            "7831688403727253652045731390271006066174884087247697939867103017346195653305196586915667666215"
          ]
        ],
        [
          [
            "-509103593737998787660626022022687457123495294800816505224520733153533278",
            "-509103593737998787660626022022687457123495294800816505224519049947614296"
          ],
          [
            "5895161163738186058377411726760740235532331297321527164000982445229160331046526071968894563",
            "5895161163738186058377411726760740235532331297321527164000982447973850732876837979844929265"
          ]
        ],
        [
          [
            "-145949934163891063213692892010720260357895076864388796908467878347",
            "-145949934163891063213692892010720260357895076864388781163161483761"
          ],
          [
            "3165554406264203932940252615124345278552636625125051796553374526907698184600379253059298",
            "3165554406264203932940252615124345278552636625125051796553374528522810917025684607819266"
          ]
        ],
        [
          [
            "-22512150908851535676411935072957064095098485683104304478048",
            "-22512150908851535676411935072957064095098485537291299109620"
          ],
          [
            "1246442261547534211179882222908414447175060082645032990551690574668442251730398973977",
            "1246442261547534211179882222908414447175060082645032990551690575356438505808769516580"
          ]
        ],
        [
          [
            "-1956945063767523583290615591597918550655252165825515",
            "-1956945063767523583290615591597918549315858752929519"
          ],
          [
            "368339659766387190453681463285455837672016571405712761565093157713688535873352646",
            "368339659766387190453681463285455837672016571405712761565093157932266903416936348"
          ]
        ],
        [
          [
            "-99752884091679330686870424509404000172638325",
            "-99752884091679330686870424497180808436262383"
          ],
          [
            "83332380437015856102664598027508362936492376296737072830713586375642176939822",
            "83332380437015856102664598027508362936492376296737072830713598633644439340349"
          ]
        ],
        [
          [
            "-3086006129445800340392516249731882828",
            "-3086006129445800340281560523283778272"
          ],
          [
            "14684259258382857052088905105067914340468704292154514884362063090555597756",
            "14684259258382857052088905105067914340468704292154514884473018823471681250"
          ]
        ],
        [
          [
            "-59713944728330044683922123757",
            "-59713944727327266144219902771"
          ],
          [
            "2046053172799932226709525630985433337390842174744169668635054818972033",
            "2046053172799932226709525630985433337390842174744170671413594522137796"
          ]
        ],
        [
          [
            "-750499823750407328805",
            "-741470324387217110526"
          ],
          [
            "228453866613399617787120031025517533290012080365648181468711035504",
            "228453866613399617787120031025517533290012080374677680831901253894"
          ]
        ],
        [
          [
            "-81053830394136757955",
            "-5851236692064"
          ],
          [
            "20684826548409747924552910052940956728566690361460534872020913",
            "20684826548409747924552910052940956728566771415285077772086805"
          ]
        ],
        [
          [
            "-725660370616658234932",
            "-32193"
          ],
          [
            "1534962562394194011494137214200288637664800566176060143687",
            "1534962562394194011494137214200288638390460936792718346426"
          ]
        ],
        [
          [
            "-6481936770420234162154",
            "0"
          ],
          [
            "94254680269103157373805247658198187415272474050511546",
            "94254680269103157373805247658204669352042894284673702"
          ]
        ],
        [
          [
            "-57785665665729322463346",
            "0"
          ],
          [
            "4831084794983564338142416398452905472623091416347",
            "4831084794983564338142416456238571138352413879696"
          ]
        ],
        [
          [
            "-514267548549610520042021",
            "0"
          ],
          [
            "208335780102959027885534952395066794921803178",
            "208335780102959027886049219943616405441845201"
          ]
        ],
        [
          [
            "-4569866059401021349751108",
            "0"
          ],
          [
            "7613923138027604135645919809976255773427",
            "7613923138027608705511979210997605524537"
          ]
        ],
        [
          [
            "-40554624712889839421840302",
            "0"
          ],
          [
            "237394071117469294600407148347783210",
            "237394071158023919313296987769623514"
          ]
        ],
        [
          [
            "-359472245678028796315692755",
            "0"
          ],
          [
            "6353312470113480946083553684063",
            "6353671942359158974879869376821"
          ]
        ],
        [
          [
            "-3182983108637352427571746793",
            "2"
          ],
          [
            "-2",
            "3182983108637352427571746793"
          ]
        ],
        [
          [
            "-28157581128819205159454864696",
            "2"
          ],
          [
            "-2",
            "28157581128819205159454864696"
          ]
        ],
        [
          [
            "-248879949087098749256370781410",
            "2"
          ],
          [
            "-2",
            "248879949087098749256370781410"
          ]
        ],
        [
          [
            "-2198133598519624395310734289088",
            "2198133598519624395310734289088"
          ],
          [
            "-2",
            "2198133598519624395310734289088"
          ]
        ],
        [
          [
            "-19400786502074995953943969930927",
            "19400786502074995953943969930927"
          ],
          [
            "-2",
            "19400786502074995953943969930927"
          ]
        ],
        [
          [
            "-171124917556589440735758891027038",
            "171124917556589440735758891027038"
          ],
          [
            "-2",
            "171124917556589440735758891027038"
          ]
        ],
        [
          [
            "-1508551423424139226562145933902262",
            "1508551423424139226562145933902262"
          ],
          [
            "-2",
            "1508551423424139226562145933902262"
          ]
        ],
        [
          [
            "-13291726811432870490455065069178337",
            "13291726811432870490455065069178337"
          ],
          [
            "-2",
            "13291726811432870490455065069178337"
          ]
        ],
        [
          [
            "-117056669217093109656703757134390879",
            "117056669217093109656703757134390879"
          ],
          [
            "-2",
            "117056669217093109656703757134390879"
          ]
        ],
        [
          [
            "-1030436765023017589084871333259118157",
            "1030436765023017589084871333259118157"
          ],
          [
            "-2",
            "1030436765023017589084871333259118157"
          ]
        ],
        [
          [
            "-9067177246018444934862838231730702800",
            "9067177246018444934862838231730702800"
          ],
          [
            "-2",
            "9067177246018444934862838231730702800"
          ]
        ],
        [
          [
            "-79755752553211153683817119745900975936",
            "79755752553211153683817119745900975936"
          ],
          [
            "-2",
            "79755752553211153683817119745900975936"
          ]
        ],
        [
          [
            "-701299099810372490065868909638424930510",
            "701299099810372490065868909638424930510"
          ],
          [
            "-2",
            "701299099810372490065868909638424930510"
          ]
        ],
        [
          [
            "-6164628270162444765748545655558410602035",
            "6164628270162444765748545655558410602035"
          ],
          [
            "-2",
            "6164628270162444765748545655558410602035"
          ]
        ],
        [
          [
            "-54172987915192208783073259978816666178330",
            "54172987915192208783073259978816666178330"
          ],
          [
            "-2",
            "54172987915192208783073259978816666178330"
          ]
        ],
        [
          [
            "-475926592154589315990259721748933053655697",
            "475926592154589315990259721748933053655697"
          ],
          [
            "-2",
            "475926592154589315990259721748933053655697"
          ]
        ],
        [
          [
            "-4180099433937114181754137068590142792571026",
            "4180099433937114181754137068590142792571026"
          ],
          [
            "-2",
            "4180099433937114181754137068590142792571026"
          ]
        ],
        [
          [
            "-36705416228998261366247913180660524559488559",
            "36705416228998261366247913180660524559488559"
          ],
          [
            "-2",
            "36705416228998261366247913180660524559488559"
          ]
        ],
        [
          [
            "-322238464460714990364318009792900884848239846",
            "322238464460714990364318009792900884848239846"
          ],
          [
            "-2",
            "322238464460714990364318009792900884848239846"
          ]
        ],
        [
          [
            "-2828358746202947472554187597617329570810541617",
            "2828358746202947472554187597617329570810541617"
          ],
          [
            "-2",
            "2828358746202947472554187597617329570810541617"
          ]
        ],
        [
          [
            "-24820308688898874319478416508074003606307656698",
            "24820308688898874319478416508074003606307656698"
          ],
          [
            "-2",
            "24820308688898874319478416508074003606307656698"
          ]
        ],
        [
          [
            "-217771300943765459206810298390079533123951432448",
            "217771300943765459206810298390079533123951432448"
          ],
          [
            "-2",
            "217771300943765459206810298390079533123951432448"
          ]
        ],
        [
          [
            "-1910379668771826740063090996262207396403957674329",
            "1910379668771826740063090996262207396403957674329"
          ],
          [
            "-2",
            "1910379668771826740063090996262207396403957674329"
          ]
        ],
        [
          [
            "-16755936942439313686105048278253564959740299897504",
            "16755936942439313686105048278253564959740299897504"
          ],
          [
            "-2",
            "16755936942439313686105048278253564959740299897504"
          ]
        ],
        [
          [
            "-146943982399329764803405085797659158472919544083181",
            "146943982399329764803405085797659158472919544083181"
          ],
          [
            "-2",
            "146943982399329764803405085797659158472919544083181"
          ]
        ],
        [
          [
            "-1288465260159166038201850287784768275245704786774338",
            "1288465260159166038201850287784768275245704786774338"
          ],
          [
            "-1288465260159166038201850287784768275245704786774338",
            "1288465260159166038201850287784768275245704786774338"
          ]
        ],
        [
          [
            "-11296266270991965012738408320002103390069618869375094",
            "11296266270991965012738408320002103390069618869375094"
          ],
          [
            "-11296266270991965012738408320002103390069618869375094",
            "11296266270991965012738408320002103390069618869375094"
          ]
        ],
        [
          [
            "-99024270713865432954554741890695870474210855057457024",
            "99024270713865432954554741890695870474210855057457024"
          ],
          [
            "-99024270713865432954554741890695870474210855057457024",
            "99024270713865432954554741890695870474210855057457024"
          ]
        ],
        [
          [
            "-867952386708047386002141858935529139882528495816436122",
            "867952386708047386002141858935529139882528495816436122"
          ],
          [
            "-867952386708047386002141858935529139882528495816436122",
            "867952386708047386002141858935529139882528495816436122"
          ]
        ],
        [
          [
            "-7606772878384425716085128715299741670871470192289335692",
            "7606772878384425716085128715299741670871470192289335692"
          ],
          [
            "-7606772878384425716085128715299741670871470192289335692",
            "7606772878384425716085128715299741670871470192289335692"
          ]
        ],
        [
          [
            "-66658860230638296570283242912334030376349924741657078456",
            "66658860230638296570283242912334030376349924741657078456"
          ],
          [
            "-66658860230638296570283242912334030376349924741657078456",
            "66658860230638296570283242912334030376349924741657078456"
          ]
        ],
        [
          [
            "-584077687156890601537154110587595153495296509406180925572",
            "584077687156890601537154110587595153495296509406180925572"
          ],
          [
            "-584077687156890601537154110587595153495296509406180925572",
            "584077687156890601537154110587595153495296509406180925572"
          ]
        ],
        [
          [
            "-5117300201392597091979980454099157657058551032321611751126",
            "5117300201392597091979980454099157657058551032321611751126"
          ],
          [
            "-5117300201392597091979980454099157657058551032321611751126",
            "5117300201392597091979980454099157657058551032321611751126"
          ]
        ],
        [
          [
            "-44830215128601788890606976290595792065899286105633207403324",
            "44830215128601788890606976290595792065899286105633207403324"
          ],
          [
            "-44830215128601788890606976290595792065899286105633207403324",
            "44830215128601788890606976290595792065899286105633207403324"
          ]
        ],
        [
          [
            "-392701322166061355714074961374868662986104642905511885358659",
            "392701322166061355714074961374868662986104642905511885358659"
          ],
          [
            "-392701322166061355714074961374868662986104642905511885358659",
            "392701322166061355714074961374868662986104642905511885358659"
          ]
        ],
        [
          [
            "-3439674571075357800530128435917045600701195821029407478248410",
            "3439674571075357800530128435917045600701195821029407478248410"
          ],
          [
            "-3439674571075357800530128435917045600701195821029407478248410",
            "3439674571075357800530128435917045600701195821029407478248410"
          ]
        ]
      ],
      "inverse_row_bound_numerators": [
        "310145091689215738577933570546713216630542711956942928607205227683977498616774957384045181010588251037531896031",
        "101873713453208656831809866260996913487248570586923146220125756524769631202080852618919631938293538192352836992",
        "114363978992007158679962214319155764220700997361879076641330435377602500372280153325034713832846237752853032362",
        "312113826401897500854192628723547207710800679533029616188538922445224944465918271330256645048421641581092010664",
        "243484303216623563948972055823279777419925097701015447733919632097106235389943485698774082478833794359736221972",
        "105881070687598193922387411282498603044059302766010935928535400002829573375638224415665608335007709716022752588",
        "100047401190275213248794274746528374869237058550869739511474042470010389379189858752666231170915639933285938860",
        "100000374879692063154689422418961272257811934816736080937525255428768755899235868909483903672104391293423627047",
        "100000001669831983146808897924215294677651144515410255934545030826224674505123443713834313434514669360929452163",
        "100000000004369172274092378474253068506251473375618121617055177428461753568014703372518165091536248008970037232",
        "100000000000007190424337555993690204397563518775836824015710146777192425599929228204129170986559527037126364007",
        "100000000000000007839824550313897112424205454564763191461619683998762655843882380738593199425949463625020516896",
        "100000000000000000005899524213793881381812653652100101904313707825249713147902646278768199797510973291805314830",
        "100000000000000000000003167270098491496874228992002274113165726483734970179834094390183683080558563905342022541",
        "100000000000000000000000001246948630518875753677759385621480524540162266575100960087245671530089221600658048542",
        "100000000000000000000000000000368454083155269286475953669739502143989377768655710894881886641204651838783371899",
        "100000000000000000000000000000000083352520855513842214775985238896301091766613294701057639061286949052748431729",
        "100000000000000000000000000000000000014687062635269356400101326117776319584840283550612344088239298131630501375",
        "100000000000000000000000000000000000000002046365883285278918522966371553397661680260163043974692089413412762380",
        "100000000000000000000000000000000000000000000228482154755024522252558573796082986967442499434482014531490095377",
        "100000000000000000000000000000000000000000000000020686923971272404175521110517977070977578019279048110585937524",
        "100000000000000000000000000000000000000000000000000001535091254440829738195050676351973797199536115016922052406",
        "100000000000000000000000000000000000000000000000000000000094261271656388731069861901415878865107010764584469974",
        "100000000000000000000000000000000000000000000000000000000000004831368848576427004567442449955109875385860057472",
        "100000000000000000000000000000000000000000000000000000000000000000208346154628463420794701324267288897386228340",
        "100000000000000000000000000000000000000000000000000000000000000000000007614246411744828647047262254135748676702",
        "100000000000000000000000000000000000000000000000000000000000000000000000000237402719556292902417006437607820010",
        "100000000000000000000000000000000000000000000000000000000000000000000000000000006367482291530742470979103442249",
        "100000000000000000000000000000000000000000000000000000000000000000000000000000000125362256949826230348106445952",
        "100000000000000000000000000000000000000000000000000000000000000000000000000000001108150120863671817663302584420",
        "100000000000000000000000000000000000000000000000000000000000000000000000000000014184321387466141368889888860158",
        "100000000000000000000000000000000000000000000000000000000000000000000000000000129593520603567722095528225320074",
        "100000000000000000000000000000000000000000000000000000000000000000000000000001143154224351986620138217165747774",
        "100000000000000000000000000000000000000000000000000000000000000000000000000010078058045884372003787428949575784",
        "100000000000000000000000000000000000000000000000000000000000000000000000000088801669409142058302103266018483578",
        "100000000000000000000000000000000000000000000000000000000000000000000000000782090376171155880882952933221415280",
        "100000000000000000000000000000000000000000000000000000000000000000000000006884960605440664192449450542361054200",
        "100000000000000000000000000000000000000000000000000000000000000000000000060585684066248775143686257389938925726",
        "100000000000000000000000000000000000000000000000000000000000000000000000532937578795377591712079747865790072400",
        "100000000000000000000000000000000000000000000000000000000000000000000004686329114181501862498116176305955438660",
        "100000000000000000000000000000000000000000000000000000000000000000000041195564219836903534886487391181013195254",
        "100000000000000000000000000000000000000000000000000000000000000000000362025697112127921292930833806250460682174",
        "100000000000000000000000000000000000000000000000000000000000000000003180597480418689148639997890366498319004146",
        "100000000000000000000000000000000000000000000000000000000000000000027936156156550220986466380742034455077360322",
        "100000000000000000000000000000000000000000000000000000000000000000245313093977612253288012301495504004112357494",
        "100000000000000000000000000000000000000000000000000000000000000002153663284138279510383395537841368456446370414",
        "100000000000000000000000000000000000000000000000000000000000000018903583263981974777511033644461382733952688762",
        "100000000000000000000000000000000000000000000000000000000000000165892004610610930752195624634147999062709189874",
        "100000000000000000000000000000000000000000000000000000000000001455549657795986001157732289388921220381554534860",
        "100000000000000000000000000000000000000000000000000000000000012768905818293553195619407767913721577167454640646",
        "100000000000000000000000000000000000000000000000000000000000111997899667266842557008835647094634136865545430982",
        "100000000000000000000000000000000000000000000000000000000000982199516050614470937060804455476340595959063884094",
        "100000000000000000000000000000000000000000000000000000000008612455455350974818031532241494564602311745985145098",
        "100000000000000000000000000000000000000000000000000000000075508389186906786305641551646721229991891941936896576",
        "100000000000000000000000000000000000000000000000000000000661923221909144387803758901264187843185682843560992692",
        "100000000000000000000000000000000000000000000000000000005801859944531476913740179604957350062140436105243358860",
        "100000000000000000000000000000000000000000000000000000050848351590554838612523623445411624864523992128634630939",
        "100000000000000000000000000000000000000000000000000000445593798654136333718210229765802632283328369603678489772",
        "100000000000000000000000000000000000000000000000000003904419284325173388644624120999575103229878604887028399887",
        "100000000000000000000000000000000000000000000000000034208267331296926161102807388120516863323085250366784898546",
        "100000000000000000000000000000000000000000000000000299685091979966315895521740468169698337747022827731127991836",
        "100000000000000000000000000000000000000000000000002625189223767978867628091625992786730312023574067040358556730",
        "100000000000000000000000000000000000000000000000022994255359448514937465220383751485582123802783618397537345595",
        "100000000000000000000000000000000000000000000000141140951777318065621686690950025212527429013657268929706279701"
      ]
    }
  ],
  "scope": "Exact finite inequalities for M02, M13, M24 or M35; uniform infinite-tail argument is separate proof text. No nonlinear pair, original alternative, or verifier acceptance."
}

```


# Complete accompanying file: BYTE_EXACT_SOURCE_APPENDIX.md

```text
# Optional M96 byte-exact source appendix — not submitted

This is the COMPLETE original certify_blocks.py, represented as base64 solely
to preserve its physical source bytes through a text transport. It is not a
new mathematical proof, altered program, certificate repair, verifier result,
or request to repeat a running verifier. Existing M96 inputs remain unchanged.

Decode the ASCII base64 payload below after removing ASCII whitespace, using
strict base64 validation. The result MUST have exactly 8666 bytes and SHA256
6b87f6a3826d6c89ca4783126378da1800156d758f099dda9c1921a654f0cf94.
Write these bytes in BINARY mode, with no text newline or encoding conversion,
to a NEW verifier-owned results/relay001/continuation_016_tail_attack/
certify_blocks.py. Create the matching logs/relay001/continuation_016_tail_attack
directory there before an independently authorized mathematical reproduction.
The source script writes its certificate relative to parents[3]. Do not
overwrite an author source, frozen certificate, old attempt, or existing run.

The base64 is canonical and represents the whole original file, not a patch.
The original uses 185 bare LF characters and ONE CRLF beginning at zero-based
byte offset 8664; it ends with LF CRLF. The existing submitter's universal-
newline decoding made the submitted code string 8665 UTF-8 bytes, SHA256
9c581a5a67e8e416a9cf21490e36b5bccff63644a8cba0f7e1874dab1dbecb20.
Converting every newline to CRLF also fails to recover the original bytes.
The mixed line-ending layout is additional information lost by the normalized
text alone. The raw program and normalized text have identical Python ASTs,
but the source computes its own physical file SHA for the output certificate;
therefore this byte distinction must not be hidden as an exact-source match.

The complete raw M02 certificate remains unchanged at SHA256
c5de86f8fd92cb81f6098a220d0b34c9ee13ebd0ea9713f9cb53aa033e55da8f,
and its source_sha256 field identifies the original 8666-byte source above.
Do not edit this embedded value or reserialize/repair that certificate to
fit a normalized-source run. Exact values and physical byte comparisons
must be reported separately.

The frozen current request SHA256 is
422db175e0ecf29ddd8e1a538e114da01d91b974784971f7948865164fcbf852.
It was inspected as an existing input only. No current verifier mathematical
output was read and no conclusion about its future verdict is asserted.
No POST, retry, duplicate candidate, or public write is performed here.

```base64
IiIiRXhhY3QtaW50ZWdlciBpbnRlcnZhbCBjZXJ0aWZpY2F0ZXMgZm9yIE0wMiwgTTEzLCBNMjQs
IGFuZCBNMzUuCgpFbmRwb2ludHMgYXJlIGludGVnZXJzIGRpdmlkZWQgYnkgUT0xMCoqMTEwLiBB
cml0aG1ldGljIHVzZXMgaW50ZWdlciBmbG9vci9jZWlsOwp0aGVyZSBpcyBubyBiaW5hcnkgb3Ig
RGVjaW1hbCBmbG9hdGluZy1wb2ludCBhcml0aG1ldGljIGluIHRoaXMgY2VydGlmaWNhdGUuClRo
ZSBpbmZpbml0ZSB0YWlsIGlzIGJvdW5kZWQgYnkgZXhwbGljaXQgcmF0aW9uYWwgaW5lcXVhbGl0
aWVzIGFsc28gY2hlY2tlZCBoZXJlLgoiIiIKZnJvbSBwYXRobGliIGltcG9ydCBQYXRoCmZyb20g
bWF0aCBpbXBvcnQgZmFjdG9yaWFsCmZyb20gZnJhY3Rpb25zIGltcG9ydCBGcmFjdGlvbgppbXBv
cnQganNvbgppbXBvcnQgaGFzaGxpYgppbXBvcnQgc3lzCnN5cy5kb250X3dyaXRlX2J5dGVjb2Rl
ID0gVHJ1ZQoKUT0xMCoqMTEwCmRlZiBjZWlsZGl2KGEsYik6IHJldHVybiAtKCgtYSkvL2IpCgpj
bGFzcyBJOgogICAgZGVmIF9faW5pdF9fKHNlbGYsYT0wLGI9Tm9uZSxyYXc9RmFsc2UpOgogICAg
ICAgIGlmIGlzaW5zdGFuY2UoYSxJKTogc2VsZi5sbyxzZWxmLmhpPWEubG8sYS5oaTsgcmV0dXJu
CiAgICAgICAgaWYgcmF3OiBzZWxmLmxvLHNlbGYuaGk9aW50KGEpLGludChiKTsgcmV0dXJuCiAg
ICAgICAgZj1GcmFjdGlvbihhKTsgc2VsZi5sbz0oZi5udW1lcmF0b3IqUSkvL2YuZGVub21pbmF0
b3I7IHNlbGYuaGk9Y2VpbGRpdihmLm51bWVyYXRvcipRLGYuZGVub21pbmF0b3IpCiAgICBkZWYg
X19hZGRfXyhzZWxmLHYpOgogICAgICAgIHY9SSh2KTsgcmV0dXJuIEkoc2VsZi5sbyt2LmxvLHNl
bGYuaGkrdi5oaSxUcnVlKQogICAgX19yYWRkX189X19hZGRfXwogICAgZGVmIF9fbmVnX18oc2Vs
Zik6IHJldHVybiBJKC1zZWxmLmhpLC1zZWxmLmxvLFRydWUpCiAgICBkZWYgX19zdWJfXyhzZWxm
LHYpOiByZXR1cm4gc2VsZistSSh2KQogICAgZGVmIF9fcnN1Yl9fKHNlbGYsdik6IHJldHVybiBJ
KHYpKy1zZWxmCiAgICBkZWYgX19tdWxfXyhzZWxmLHYpOgogICAgICAgIHY9SSh2KTsgdD1bYSpi
IGZvciBhIGluIChzZWxmLmxvLHNlbGYuaGkpIGZvciBiIGluICh2LmxvLHYuaGkpXQogICAgICAg
IHJldHVybiBJKG1pbih0KS8vUSxjZWlsZGl2KG1heCh0KSxRKSxUcnVlKQogICAgX19ybXVsX189
X19tdWxfXwogICAgZGVmIF9fdHJ1ZWRpdl9fKHNlbGYsdik6CiAgICAgICAgdj1JKHYpCiAgICAg
ICAgaWYgdi5sbzw9MDw9di5oaTogcmFpc2UgQXJpdGhtZXRpY0Vycm9yKCdJbnRlcnZhbCBkaXZp
c29yIGNvbnRhaW5zIHplcm8nKQogICAgICAgIGlmIHYuaGk8MDogcmV0dXJuICgtc2VsZikvKC12
KQogICAgICAgIGxvd3M9WyhhKlEpLy9iIGZvciBhIGluIChzZWxmLmxvLHNlbGYuaGkpIGZvciBi
IGluICh2LmxvLHYuaGkpXQogICAgICAgIGhpZ2hzPVtjZWlsZGl2KGEqUSxiKSBmb3IgYSBpbiAo
c2VsZi5sbyxzZWxmLmhpKSBmb3IgYiBpbiAodi5sbyx2LmhpKV0KICAgICAgICByZXR1cm4gSSht
aW4obG93cyksbWF4KGhpZ2hzKSxUcnVlKQogICAgZGVmIF9fcnRydWVkaXZfXyhzZWxmLHYpOiBy
ZXR1cm4gSSh2KS9zZWxmCiAgICBkZWYgX19wb3dfXyhzZWxmLG4pOgogICAgICAgIGlmIG48MDog
cmV0dXJuIEkoMSkvKHNlbGYqKigtbikpCiAgICAgICAgYW5zPUkoMSk7IGI9c2VsZgogICAgICAg
IHdoaWxlIG46CiAgICAgICAgICAgIGlmIG4mMTogYW5zPWFucypiCiAgICAgICAgICAgIGI9Yipi
OyBuLy89MgogICAgICAgIHJldHVybiBhbnMKICAgIGRlZiBtYWcoc2VsZik6IHJldHVybiBJKG1h
eChhYnMoc2VsZi5sbyksYWJzKHNlbGYuaGkpKSxtYXgoYWJzKHNlbGYubG8pLGFicyhzZWxmLmhp
KSksVHJ1ZSkKICAgIGRlZiBvdXQoc2VsZik6IHJldHVybiBbc3RyKHNlbGYubG8pLHN0cihzZWxm
LmhpKV0KCmNsYXNzIFo6CiAgICBkZWYgX19pbml0X18oc2VsZixyPTAsaT0wKToKICAgICAgICBp
ZiBpc2luc3RhbmNlKHIsWik6IHNlbGYucixzZWxmLmk9ci5yLHIuaQogICAgICAgIGVsc2U6IHNl
bGYucixzZWxmLmk9SShyKSxJKGkpCiAgICBkZWYgX19hZGRfXyhzZWxmLHYpOgogICAgICAgIHY9
Wih2KTsgcmV0dXJuIFooc2VsZi5yK3YucixzZWxmLmkrdi5pKQogICAgX19yYWRkX189X19hZGRf
XwogICAgZGVmIF9fbmVnX18oc2VsZik6IHJldHVybiBaKC1zZWxmLnIsLXNlbGYuaSkKICAgIGRl
ZiBfX3N1Yl9fKHNlbGYsdik6IHJldHVybiBzZWxmKy1aKHYpCiAgICBkZWYgX19yc3ViX18oc2Vs
Zix2KTogcmV0dXJuIFoodikrLXNlbGYKICAgIGRlZiBfX211bF9fKHNlbGYsdik6CiAgICAgICAg
dj1aKHYpOyByZXR1cm4gWihzZWxmLnIqdi5yLXNlbGYuaSp2Lmksc2VsZi5yKnYuaStzZWxmLmkq
di5yKQogICAgX19ybXVsX189X19tdWxfXwogICAgZGVmIGNvbmooc2VsZik6IHJldHVybiBaKHNl
bGYuciwtc2VsZi5pKQogICAgZGVmIF9fdHJ1ZWRpdl9fKHNlbGYsdik6CiAgICAgICAgdj1aKHYp
OyBkPXYucip2LnIrdi5pKnYuaQogICAgICAgICMgQ29tcG9uZW50IHNxdWFyaW5nIGJ5IGludGVy
dmFsIG11bHRpcGxpY2F0aW9uIGNhbiBvdmVyZXN0aW1hdGUgYXQgemVybywKICAgICAgICAjIGJ1
dCB0aGlzIGlzIGEgdmFsaWQgZW5jbG9zdXJlLiBSZXF1aXJlIHN0cmljdGx5IHBvc2l0aXZlIGxv
d2VyIGJvdW5kLgogICAgICAgIGlmIGQubG88PTA6IHJhaXNlIEFyaXRobWV0aWNFcnJvcignQ29t
cGxleCBkZW5vbWluYXRvciBub3QgY2VydGlmaWVkIG5vbnplcm8nKQogICAgICAgIG49c2VsZip2
LmNvbmooKTsgcmV0dXJuIFoobi5yL2Qsbi5pL2QpCiAgICBkZWYgbm9ybTEoc2VsZik6IHJldHVy
biBzZWxmLnIubWFnKCkrc2VsZi5pLm1hZygpCiAgICBkZWYgb3V0KHNlbGYpOiByZXR1cm4gW3Nl
bGYuci5vdXQoKSxzZWxmLmkub3V0KCldCgpkZWYgd2lkZW4oeCxib3VuZCk6CiAgICByZXR1cm4g
eCtJKC1ib3VuZC5oaSxib3VuZC5oaSxUcnVlKQoKZGVmIHNpbmNvcyh4KToKICAgIHNzPXN0PXg7
IGNjPWN0PUkoMSkKICAgIGZvciBuIGluIHJhbmdlKDEsMTgxKToKICAgICAgICBzdD1zdCooLXgq
eCkvSSgoMipuKSooMipuKzEpKQogICAgICAgIGN0PWN0KigteCp4KS9JKCgyKm4tMSkqKDIqbikp
CiAgICAgICAgc3M9c3Mrc3Q7IGNjPWNjK2N0CiAgICAjIEZvciB8eHw8PTggdGhlIHVucmV0YWlu
ZWQgYWJzb2x1dGUgdGVybXMgaGF2ZSByYXRpbyA8MS8yLgogICAgYXNzZXJ0IHgubWFnKCkuaGk8
PTgqUQogICAgc3I9SSgyKSpzdC5tYWcoKSpJKDY0KS9JKDM2MiozNjMpCiAgICBjcj1JKDIpKmN0
Lm1hZygpKkkoNjQpL0koMzYxKjM2MikKICAgIHJldHVybiB3aWRlbihzcyxzciksd2lkZW4oY2Ms
Y3IpCgpkZWYgcm9vdF9pbnRlcnZhbChwcmVmaXgpOgogICAgbG89RnJhY3Rpb24ocHJlZml4KTsg
c3RlcD1GcmFjdGlvbigxLDEwKipsZW4ocHJlZml4LnNwbGl0KCcuJylbMV0pKTsgaGk9bG8rc3Rl
cAogICAgZmw9W10KICAgIGZvciB4IGluIChsbyxoaSk6CiAgICAgICAgcyxjPXNpbmNvcyhJKHgp
KTsgZmwuYXBwZW5kKHMtSSh4KSpjKQogICAgYXNzZXJ0IGZsWzBdLmhpPDA8ZmxbMV0ubG8gb3Ig
ZmxbMV0uaGk8MDxmbFswXS5sbwogICAgcmV0dXJuIEkoSShsbykubG8sSShoaSkuaGksVHJ1ZSks
W3Yub3V0KCkgZm9yIHYgaW4gZmxdCgpkZWYgYmVzc2VsKHgsbm1heCk6CiAgICBzLGM9c2luY29z
KHgpCiAgICB5eT1bLWMveCwtYy8oeCp4KS1zL3hdCiAgICBmb3IgbCBpbiByYW5nZSgxLG5tYXgp
OiB5eS5hcHBlbmQoSSgyKmwrMSkqeXlbLTFdL3gteXlbLTJdKQogICAgamo9W107IGxlYWQ9SSgx
KQogICAgZm9yIGwgaW4gcmFuZ2Uobm1heCsxKToKICAgICAgICBpZiBsOiBsZWFkPWxlYWQqeC9J
KDIqbCsxKQogICAgICAgIHRlcm09dG90YWw9bGVhZAogICAgICAgIGZvciBtIGluIHJhbmdlKDEs
MTgxKToKICAgICAgICAgICAgdGVybT10ZXJtKigteCp4KS9JKDIqbSooMipsKzIqbSsxKSk7IHRv
dGFsPXRvdGFsK3Rlcm0KICAgICAgICByZW09SSgyKSp0ZXJtLm1hZygpKkkoNjQpL0koMzYyKigy
KmwrMzYzKSkKICAgICAgICBqai5hcHBlbmQod2lkZW4odG90YWwscmVtKSkKICAgIGpqWzFdPUko
MCkgICMgRXhhY3RseSB0aGUgZGVmaW5pbmcgZXF1YXRpb24gb2YgZWFjaCBpc29sYXRlZCByb290
LgogICAgcmV0dXJuIGpqLHl5LFtaKGoseSkgZm9yIGoseSBpbiB6aXAoamoseXkpXQoKZGVmIGRv
dWJsZWZhY3Qobik6CiAgICBwPTEKICAgIGZvciBqIGluIHJhbmdlKG4sMCwtMik6IHAqPWoKICAg
IHJldHVybiBwCgpkZWYgbWFpbigpOgogICAgYSxzYT1yb290X2ludGVydmFsKCc0LjQ5MzQwOTQ1
NzkwOTA2NDE3NTMwNzg4MDkyNzI4MDMyMjA4MjIxNTU4Mzg3MjI5MDA0MDgwMjg5NTgyMzk2MTky
Njk1MDMnKQogICAgYixzYj1yb290X2ludGVydmFsKCc3LjcyNTI1MTgzNjkzNzcwNzE2NDE5NTA2
ODkzMzA2Mjk4NjYyNjM3ODE1OTMwNDYxMDc5MTE4NjY0OTMyODIxNjcyOTY0NTAnKQogICAgYXNz
ZXJ0IGEubG8+NCpRIGFuZCBhLmhpPEZyYWN0aW9uKDksMikqUSBhbmQgYi5sbz5GcmFjdGlvbig3
NywxMCkqUSBhbmQgYi5oaTw4KlEKICAgIGphLHlhLGhhPWJlc3NlbChhLDEzMyk7IGpiLHliLGhi
PWJlc3NlbChiLDEzMykKICAgIHE9W2hiW2pdL2hhW2pdIGZvciBqIGluIHJhbmdlKDEzNCldCiAg
ICBkZWx0YT1bWigwLEkoMikqKHliW2pdKmphW2pdLWpiW2pdKnlhW2pdKS8oamFbal0qamFbal0r
eWFbal0qeWFbal0pKSBmb3IgaiBpbiByYW5nZSgxMzQpXQogICAgbW9kZSA9IHN5cy5hcmd2WzFd
IGlmIGxlbihzeXMuYXJndik+MSBlbHNlICcxMycKICAgIGFzc2VydCBtb2RlIGluICgnMDInLCcx
MycsJzI0JywnMzUnKQogICAgb3JkZXIgPSBpbnQobW9kZVswXSkKICAgIHN0YXJ0ID0gb3JkZXIr
MgogICAga2FwPVtJKEZyYWN0aW9uKChqLW9yZGVyKSooai1vcmRlci0xKSwyKihvcmRlcisxKSoo
MipqKzEpKSkgZm9yIGogaW4gcmFuZ2UoMTM0KV0KICAgIGRzPVtxW2orMl0uY29uaigpLXFbal0u
Y29uaigpIGZvciBqIGluIHJhbmdlKDEzMildCiAgICBwPVtkZWx0YVtqXSprYXBbal0vZHNbal0g
Zm9yIGogaW4gcmFuZ2UoMTMyKV0KICAgIHQ9Wy1kZWx0YVtqKzJdKihrYXBbaisyXStJKDEpKS9k
c1tqXSBmb3IgaiBpbiByYW5nZSgxMzIpXQogICAgIyBIZWFkIHN0YXJ0Li4xMjk7IHR3byBwYXJp
dHkgdHJpZGlhZ29uYWwgYmxvY2tzLiBWZXJpZmllZCBpbnRlcnZhbCBMVS4KICAgIGNlcnRpZmlj
YXRlcz1bXTsgaW52X2JvdW5kPUkoMCkKICAgIGZvciBwYXJpdHkgaW4gKDAsMSk6CiAgICAgICAg
bnM9bGlzdChyYW5nZShzdGFydCtwYXJpdHksMTMwLDIpKTsgcGl2PVtdOyBtdWx0PVtdOyB1cHBl
cj1bXQogICAgICAgIGZvciBpLG4gaW4gZW51bWVyYXRlKG5zKToKICAgICAgICAgICAgZGlhZz1a
KDEpLXRbbi0yXStwW25dCiAgICAgICAgICAgIHU9dFtuXSBpZiBpKzE8bGVuKG5zKSBlbHNlIFoo
MCkKICAgICAgICAgICAgbT0oLXBbbi0yXSkvcGl2Wy0xXSBpZiBpIGVsc2UgWigwKQogICAgICAg
ICAgICBwdj1kaWFnLW0qdXBwZXJbLTFdIGlmIGkgZWxzZSBkaWFnCiAgICAgICAgICAgICMgQWN0
dWFsbHkgZXhlY3V0ZSByZWNpcHJvY2FsIHRlc3QgZm9yIGV2ZXJ5IHBpdm90LCBpbmNsdWRpbmcg
bGFzdC4KICAgICAgICAgICAgXz1aKDEpL3B2CiAgICAgICAgICAgIHBpdi5hcHBlbmQocHYpO211
bHQuYXBwZW5kKG0pO3VwcGVyLmFwcGVuZCh1KQogICAgICAgIHlib3VuZD1bXQogICAgICAgIGZv
ciBpLG0gaW4gZW51bWVyYXRlKG11bHQpOiB5Ym91bmQuYXBwZW5kKEkoMSkrKG0ubm9ybTEoKSp5
Ym91bmRbLTFdIGlmIGkgZWxzZSBJKDApKSkKICAgICAgICB4Ym91bmQ9W0koMCkgZm9yIF8gaW4g
bnNdCiAgICAgICAgZm9yIGkgaW4gcmFuZ2UobGVuKG5zKS0xLC0xLC0xKToKICAgICAgICAgICAg
bnh0PXVwcGVyW2ldLm5vcm0xKCkqeGJvdW5kW2krMV0gaWYgaSsxPGxlbihucykgZWxzZSBJKDAp
CiAgICAgICAgICAgIHhib3VuZFtpXT0oWigxKS9waXZbaV0pLm5vcm0xKCkqKHlib3VuZFtpXStu
eHQpCiAgICAgICAgdG9wPW1heCh2LmhpIGZvciB2IGluIHhib3VuZCkKICAgICAgICBpbnZfYm91
bmQ9SShtYXgoaW52X2JvdW5kLmhpLHRvcCksbWF4KGludl9ib3VuZC5oaSx0b3ApLFRydWUpCiAg
ICAgICAgY2VydGlmaWNhdGVzLmFwcGVuZCh7J3Bhcml0eSc6cGFyaXR5LCdkZWdyZWVzJzpucywn
cGl2b3RzJzpbdi5vdXQoKSBmb3IgdiBpbiBwaXZdLCdtdWx0aXBsaWVycyc6W3Yub3V0KCkgZm9y
IHYgaW4gbXVsdF0sJ2ludmVyc2Vfcm93X2JvdW5kX251bWVyYXRvcnMnOltzdHIodi5oaSkgZm9y
IHYgaW4geGJvdW5kXX0pCiAgICBhc3NlcnQgaW52X2JvdW5kLmhpPDEwKio2KlEKICAgIHNoYXJw
X2JvdW5kPXsnMDInOkZyYWN0aW9uKDEzKSwnMTMnOkZyYWN0aW9uKDQxODQsMTAwMCksCiAgICAg
ICAgICAgICAgICAgJzI0JzpGcmFjdGlvbigxNzUwLDEwMDApLCczNSc6RnJhY3Rpb24oMTE3Mywx
MDAwKX1bbW9kZV0KICAgIGFzc2VydCBpbnZfYm91bmQuaGk8c2hhcnBfYm91bmQqUQogICAgIyBJ
bmZpbml0ZS10YWlsIHByb29mIHVzZXMgRV9qLCBub3QgbnVtZXJpY2FsbHkgc2FtcGxlZCBkZWdy
ZWVzLgogICAgRTEyOD1GcmFjdGlvbigyKjgqKjI1Nyxkb3VibGVmYWN0KDI1NSkqZG91YmxlZmFj
dCgyNTcpKQogICAgdGFpbF9ib3VuZD0xMCoqNSpFMTI4ICAjIEluY2x1ZGVzIGNvbnZlcnNpb24g
ZnJvbSBjb21wbGV4IG1vZHVsdXMgdG8gbDEgbm9ybS4KICAgIGFzc2VydCB0YWlsX2JvdW5kPEZy
YWN0aW9uKDEsMTAqKjEwMCkKICAgICMgfHFfKGorMikvcV9qfCA8IDMvNCBmb3IgYWxsIGo+PTEy
OCB2aWEgYW5hbHl0aWMgcHJvb2YuCiAgICBhc3NlcnQgRnJhY3Rpb24oNjQsMTMwKStGcmFjdGlv
big4MSw1MTIpPEZyYWN0aW9uKDIsMykKICAgIGFzc2VydCBGcmFjdGlvbigxOCwyNSk8RnJhY3Rp
b24oMyw0KQogICAgIyBFXyhqKzEpL0VfaiBkZWNyZWFzZXMgYW5kIGlzIDwxLzEwMDAgc3RhcnRp
bmcgYXQgaj0xMjguCiAgICBhc3NlcnQgRnJhY3Rpb24oNjQsMjU3KjI1OSk8RnJhY3Rpb24oMSwx
MDAwKQogICAgIyBUaGUgdHdvIGZpbml0ZS10by1pbmZpbml0ZSBjb3VwbGluZ3MgYXJlIGFsc28g
Y292ZXJlZCBhbmFseXRpY2FsbHkuCiAgICBhc3NlcnQgNCoxMzQqRTEyODxGcmFjdGlvbigxLDEw
KioxMDApCiAgICByZXBvcnQ9eydjZXJ0aWZpY2F0ZV9raW5kJzonRVhBQ1RfSU5URUdFUl9JTlRF
UlZBTF9GSU5JVEVfQkxPQ0tfUExVU19SQVRJT05BTF9UQUlMJywKICAgICAgICAgICAgJ3NvdXJj
ZV9zaGEyNTYnOmhhc2hsaWIuc2hhMjU2KFBhdGgoX19maWxlX18pLnJlYWRfYnl0ZXMoKSkuaGV4
ZGlnZXN0KCksCiAgICAgICAgICAgICdibG9jayc6bW9kZSwKICAgICAgICAgICAgJ2FyaXRobWV0
aWNfc2NhbGUnOnN0cihRKSwnZW5kcG9pbnRfaW50ZXJwcmV0YXRpb24nOidlYWNoIHN0b3JlZCBl
bmRwb2ludCBpbnRlZ2VyIGlzIGRpdmlkZWQgYnkgYXJpdGhtZXRpY19zY2FsZScsCiAgICAgICAg
ICAgICdweXRob24nOnN5cy52ZXJzaW9uLCdyb290X2ludGVydmFscyc6W2Eub3V0KCksYi5vdXQo
KV0sJ3Jvb3RfZW5kcG9pbnRfZnVuY3Rpb25faW50ZXJ2YWxzJzpbc2Esc2JdLAogICAgICAgICAg
ICAnYWxsX2RfMF90aHJvdWdoXzEzMV9jZXJ0aWZpZWRfbm9uemVybyc6VHJ1ZSwnZmluaXRlX2hl
YWRfZGVncmVlcyc6W3N0YXJ0LDEyOV0sCiAgICAgICAgICAgICdmaW5pdGVfaW52ZXJzZV9ub3Jt
X2JvdW5kJzonMTAwMDAwMCAoY29tcGxleCBsMSBjb2VmZmljaWVudCBub3JtKScsCiAgICAgICAg
ICAgICdzaGFycGVyX2ludmVyc2VfYm91bmRfcmF0aW9uYWwnOnN0cihzaGFycF9ib3VuZCksCiAg
ICAgICAgICAgICdjb21wdXRlZF9pbnZlcnNlX2JvdW5kX251bWVyYXRvcic6c3RyKGludl9ib3Vu
ZC5oaSksCiAgICAgICAgICAgICd0YWlsX29wZXJhdG9yX2JvdW5kJzonMWUtMTAwJywnbmV1bWFu
bl9wcm9kdWN0X2JvdW5kJzonMWUtOTQnLAogICAgICAgICAgICAndGFpbF9leGFjdF9yYXRpb25h
bCc6W3N0cih0YWlsX2JvdW5kLm51bWVyYXRvciksc3RyKHRhaWxfYm91bmQuZGVub21pbmF0b3Ip
XSwKICAgICAgICAgICAgJ2Jsb2Nrcyc6Y2VydGlmaWNhdGVzLAogICAgICAgICAgICAnc2NvcGUn
OidFeGFjdCBmaW5pdGUgaW5lcXVhbGl0aWVzIGZvciBNMDIsIE0xMywgTTI0IG9yIE0zNTsgdW5p
Zm9ybSBpbmZpbml0ZS10YWlsIGFyZ3VtZW50IGlzIHNlcGFyYXRlIHByb29mIHRleHQuIE5vIG5v
bmxpbmVhciBwYWlyLCBvcmlnaW5hbCBhbHRlcm5hdGl2ZSwgb3IgdmVyaWZpZXIgYWNjZXB0YW5j
ZS4nfQogICAgZGVzdD1QYXRoKF9fZmlsZV9fKS5yZXNvbHZlKCkucGFyZW50c1szXS8oJ2xvZ3Mv
cmVsYXkwMDEvY29udGludWF0aW9uXzAxNl90YWlsX2F0dGFjay9ibG9ja18nK21vZGUrJ19jZXJ0
aWZpY2F0ZS5qc29uJykKICAgIGRlc3Qud3JpdGVfdGV4dChqc29uLmR1bXBzKHJlcG9ydCxpbmRl
bnQ9MikrJ1xuJyxlbmNvZGluZz0ndXRmLTgnKQogICAgcHJpbnQoanNvbi5kdW1wcyh7azp2IGZv
ciBrLHYgaW4gcmVwb3J0Lml0ZW1zKCkgaWYgayBub3QgaW4gKCdibG9ja3MnLCd0YWlsX2V4YWN0
X3JhdGlvbmFsJyl9LGluZGVudD0yKSkKCmlmIF9fbmFtZV9fPT0nX19tYWluX18nOiBtYWluKCkK
DQo=
```

A standard-library decoding implementation is supplied as decode_source.py.
It checks canonical encoding, length and SHA before exclusive binary creation,
then reads the result back. Decoding does not run the source. Any later actual
execution must occur only under the controller's separate authorization and
must preserve the complete original mathematical statement and proof.

```


# Complete accompanying file: decode_source.py

```python
"""Decode a complete supplied source appendix to a new file; never execute it."""
from pathlib import Path
import argparse,base64,hashlib,json

ap=argparse.ArgumentParser(description=__doc__)
ap.add_argument('--base64',type=Path,required=True)
ap.add_argument('--destination',type=Path,required=True)
args=ap.parse_args()
# Only ASCII whitespace is permitted around canonical base64 characters.
text=args.base64.read_bytes().decode('ascii')
compact=''.join(text.split())
raw=base64.b64decode(compact,validate=True)
expected='6b87f6a3826d6c89ca4783126378da1800156d758f099dda9c1921a654f0cf94'
assert len(raw)==8666 and hashlib.sha256(raw).hexdigest()==expected
assert base64.b64encode(raw).decode('ascii')==compact
out=args.destination.resolve()
assert not out.exists(), 'Preserve existing files; destination must be new'
assert out.name=='certify_blocks.py', 'Use the original source filename'
out.parent.mkdir(parents=True,exist_ok=True)
# Exclusive binary creation preserves the lone CRLF and every original byte.
with out.open('xb') as f:
    f.write(raw)
assert out.read_bytes()==raw
print(json.dumps({'decoded_bytes':len(raw),'sha256':expected,'destination':str(out),'source_executed':False},indent=2))

```


# Complete accompanying file: BINDING.json

```text
{
  "scope": "PRIVATE_POSSIBLE_TRANSPORT_REPAIR_MATERIAL_ONLY_NOT_SUBMITTED",
  "observed_at_utc": "2026-09-10T13:25:53.235014+00:00",
  "actual_initial_read_tool": "9210d8",
  "source": {
    "path": "continuation_016/complete_tail_candidate/certify_blocks.py",
    "bytes": 8666,
    "sha256": "6b87f6a3826d6c89ca4783126378da1800156d758f099dda9c1921a654f0cf94"
  },
  "frozen_request": {
    "path": "continuation_016/verification/M96_complete_tail/request.json",
    "sha256": "422db175e0ecf29ddd8e1a538e114da01d91b974784971f7948865164fcbf852"
  },
  "submitter": {
    "path": ".runtime/submit_c016_complete.py",
    "sha256": "a16ab992955e92afd1602a0a1a91a07f8130194765118fb9c304f0bd3c3befde",
    "read_rule": "UTF-8-sig with universal-newline decoding"
  },
  "original_certificate": {
    "path": "continuation_016/complete_tail_candidate/evidence/block_02_certificate.json",
    "bytes": 125460,
    "sha256": "c5de86f8fd92cb81f6098a220d0b34c9ee13ebd0ea9713f9cb53aa033e55da8f",
    "embedded_source_sha256": "6b87f6a3826d6c89ca4783126378da1800156d758f099dda9c1921a654f0cf94"
  },
  "source_line_endings": {
    "CRLF_zero_based_start_offsets": [
      8664
    ],
    "bare_LF_zero_based_offsets": [
      66,
      67,
      148,
      225,
      307,
      311,
      336,
      363,
      394,
      406,
      421,
      432,
      463,
      464,
      474,
      510,
      511,
      520,
      565,
      627,
      681,
      789,
      814,
      871,
      892,
      948,
      991,
      1035,
      1060,
      1132,
      1183,
      1204,
      1233,
      1248,
      1330,
      1369,
      1441,
      1520,
      1564,
      1611,
      1636,
      1677,
      1702,
      1719,
      1749,
      1774,
      1793,
      1889,
      1943,
      1944,
      1953,
      1985,
      2035,
      2073,
      2098,
      2146,
      2167,
      2216,
      2259,
      2303,
      2328,
      2398,
      2419,
      2464,
      2493,
      2527,
      2609,
      2689,
      2776,
      2823,
      2877,
      2931,
      2932,
      2952,
      2992,
      2993,
      3008,
      3032,
      3059,
      3097,
      3135,
      3162,
      3226,
      3253,
      3291,
      3329,
      3366,
      3367,
      3394,
      3478,
      3488,
      3510,
      3556,
      3610,
      3669,
      3670,
      3690,
      3708,
      3735,
      3799,
      3820,
      3848,
      3883,
      3907,
      3938,
      4004,
      4055,
      4091,
      4162,
      4210,
      4211,
      4230,
      4238,
      4271,
      4284,
      4285,
      4297,
      4396,
      4495,
      4580,
      4631,
      4671,
      4765,
      4817,
      4858,
      4883,
      4903,
      4988,
      5043,
      5093,
      5155,
      5231,
      5267,
      5292,
      5362,
      5396,
      5430,
      5474,
      5521,
      5568,
      5648,
      5670,
      5728,
      5746,
      5840,
      5874,
      5915,
      5985,
      6045,
      6083,
      6153,
      6342,
      6374,
      6435,
      6509,
      6547,
      6616,
      6676,
      6758,
      6800,
      6861,
      6920,
      6961,
      7023,
      7072,
      7146,
      7188,
      7277,
      7362,
      7388,
      7515,
      7627,
      7719,
      7800,
      7863,
      7929,
      8005,
      8096,
      8131,
      8326,
      8450,
      8521,
      8630,
      8631,
      8663
    ],
    "bare_CR_zero_based_offsets": [],
    "BOM": false
  },
  "submitted_code": {
    "equals_actual_universal_newline_decode": true,
    "utf8_bytes": 8665,
    "utf8_sha256": "9c581a5a67e8e416a9cf21490e36b5bccff63644a8cba0f7e1874dab1dbecb20",
    "all_CRLF_utf8_bytes": 8851,
    "all_CRLF_utf8_sha256": "3926db247bbd888015ee79186501f84826451ace85f75e53915d8bf97012001d",
    "plain_UTF8_is_original": false,
    "all_CRLF_is_original": false,
    "Python_AST_equal": true,
    "exact_lost_byte": "one CR at original zero-based offset 8664 immediately before the final LF"
  },
  "base64": {
    "path": "certify_blocks.py.b64",
    "canonical_characters": 11556,
    "file_bytes": 11709,
    "file_sha256": "d67a84678ac34ad5448359e5755d61af91717d4091e4ec6baa02d97f86b14729",
    "decoded_bytes": 8666,
    "decoded_sha256": "6b87f6a3826d6c89ca4783126378da1800156d758f099dda9c1921a654f0cf94"
  },
  "appendix": {
    "path": "BYTE_EXACT_SOURCE_APPENDIX.md",
    "bytes": 14617,
    "sha256": "972d47779f4c0a8f76627a0f21c8927e48f420c2d35c7802bfc16c1d8093b473"
  },
  "decoder": {
    "path": "decode_source.py",
    "sha256": "80c350b0fbd171ae5bcb23deb5216785b6e5d71b770b1774168834a167ad3281"
  },
  "fresh_verifier_outputs_read": false,
  "fresh_verifier_intervened": false,
  "current_request_changed": false,
  "submitted": false,
  "mathematical_verdict": null
}

```


# Fresh complete verification boundary

Freshly audit the entire original target, every scoped assertion in the complete current PROOF, and all mathematical assertions or auxiliary inference counterexamples in METHOD. The exact author Definitions and six statement sections are in STATEMENT; every proof paragraph is supplied in full. Do not weaken a claim to obtain acceptance, import any prior PASS, or treat this package as a proposed solution of the original problem. M13/M24/M35 and M95 are explicitly not premises. Only the selected m=0/2 first field is used; its complete matching predecessor proof is included, and current Lemma 1 reconstructs every needed premise with the newly supplied exact M02 code/certificate. Historical references in that full predecessor text do not grant missing black-box dependencies: audit their mathematical contents as provided and use the current equivalent code/certificate to reconstruct all finite claims needed here.

Run the unchanged certify_blocks.py with argument 02 in a NEW verifier-owned root preserving results/relay001/continuation_016_tail_attack and logs/relay001/continuation_016_tail_attack. The script writes using parents[3]; never overwrite frozen author evidence. Use only the existing installed interpreter and no installation. Compare every exact interval, integer-as-string, rational, pivot, multiplier, row bound, source hash, and other certificate value against the full unmodified raw certificate. Explain interpreter metadata differences separately. The certificate's source_sha256 must identify the supplied unchanged source. Verify truly outward fixed-integer arithmetic, all Taylor remainders, root isolation and first-two-root uniqueness, nonzero divisors, the inverse bound <13 and conservative bounds, then separately reconstruct the full infinite operator and both joining directions, norm conversions, inverse, factorial forcing/solution bounds, equations at infinity including degrees 0/1, conjugations, whole-wall identities, smooth outgoing field convergence, and polar factors. No finite certificate alone proves the unsampled analytic tail.

Audit Lemma 2 and Proposition 3 for EVERY sufficiently large integer degree, with rigorous constants and thresholds, uniformity for r in [a,b], the finite reversed-Hankel product estimate (12), omitted exponential-series terms, the explicit bound (13), signs/nonvanishing of y, quotient expansions, and relative O(l^-2) forcing/solution errors. Check that the radial derivative remainder used in Proposition 5 is actually controlled by differentiating the finite sum and its majorants, not by formally differentiating a bare O-term. Reconstruct Proposition 4's exact q-Q identities, cubic-factorial bound, unique dominant term in (26), every relative error comparison and the nonzero complex leading coefficient, including propagation to each fixed radius.

The claimed correction has EXACT order 1/3 and type 3*(b^4/(4*r))^(1/3), with the claimed limit on z=iR. Audit the upper bound and the lower bound separately. Require a justified complex-direction saddle degree, all-degree coefficient control, Legendre derivative signs and leading monomial, control of the complete infinite remainder and finite head, and an actual noncancellation lower bound. A numerical fit at degrees <=240 or a formal asymptotic expansion does not establish any such statement. Do not confuse this first-field correction with the actual nonlinear mismatch.

Check the exact commutator (30), differentiating before wall restriction, its incident Wronskian contribution and radiation sign, angular parity operator, conjugation of entire functions, both asymptotics (32), and the exact source identity (31) at all real angles and poles, with the stated entire extension. For Proposition 6 independently justify factorial associated-Legendre coefficient bounds, finite exponential type, the scalar equations and all claimed nonzero denominators, including the distinction between the determinant and possible low-degree y divisors, the ground-state identity on H1_0 and degree-one shell flux normalization. Audit the precise rapid weighted bound (36) for every N and its implication for growth with constant sqrt(2*a*b). This is QTAIL => (36) => order/type bound only; no sufficiency is asserted. Treat the identically zero function and finite polynomials correctly. Actual QTAIL and QTAIL4 are undecided, and neither the auxiliary counterexamples in METHOD nor the nonzero radiation correction decides them.

N100/N160, radiation N240 and commutator diagnostics are explicit nonpremises, not omitted rigorous assumptions. METHOD retains their observed summaries and accuracy limitations; complete raw diagnostics will be retained in the separate native export. Do not use finite truncations, small residuals, decimal agreement or their termination as all-degree evidence. The selected first field is an auxiliary seed derivative and is not itself a physical obstacle counterpair; no endpoint zero-wall family or uniqueness for the original full obstacle class is claimed. The requested roles remain gpt-6-astra/ultra; effective backend identity is UNVERIFIED; there is no new Lean claim. Return actual mathematical gaps/errors if present, without inventing acceptance, source coverage, or a solution of the full original fixed-k,d coefficient-one single-plane problem.

BYTE-EXACT TRANSPORT REPAIR FOR A FRESH COMPLETE RESUBMISSION

The original M96 request and its actual wrong verdict are preserved, not overwritten or relabeled. This fresh submission retains the IDENTICAL original mathematical statement, IDENTICAL complete author proof, and EVERY prior complete appendix unchanged and in its original order. It additionally supplies the COMPLETE original executable source as a base64 appendix, a strict decoder, and exact byte bindings. This is only a source-byte transport repair. Do not import any prior correct mathematical check, prior helper argument, absence of other reported gaps, prior code run, or root review as a mathematical premise. Re-audit every original scoped statement and its full proof independently, not merely the source hash.

The current plain-code appendix is produced by the existing submitter's universal-newline text decoding. Its text is retained unchanged, but is not the authoritative physical-byte representation for self-hashing execution. The original source is exactly 8666 bytes with SHA256 6b87f6a3826d6c89ca4783126378da1800156d758f099dda9c1921a654f0cf94. It has 185 bare LF characters and a single terminal CRLF at zero-based byte offset 8664. Ordinary UTF-8 writing of the normalized code gives 8665 bytes with SHA256 9c581a5a67e8e416a9cf21490e36b5bccff63644a8cba0f7e1874dab1dbecb20; converting all line endings to CRLF also gives different bytes. Python AST equality does not imply identical physical source SHA, and this code reports that SHA in its certificate.

Extract the COMPLETE base64 block from BYTE_EXACT_SOURCE_APPENDIX.md. Remove ASCII whitespace only and decode with strict canonical base64 validation. Verify length 8666 and the original SHA above BEFORE writing. Use binary, exclusive file creation as in the full supplied decode_source.py. Under a NEW verifier-owned reproduction root preserve results/relay001/continuation_016_tail_attack/certify_blocks.py and the matching logs/relay001/continuation_016_tail_attack directory, because unchanged certify_blocks.py resolves output using parents[3]. Then run that decoded original source, with argument 02, using the existing installed interpreter; do not install anything and do not overwrite any frozen author file, previous request or old output.

The unchanged complete raw M02 certificate has SHA256 c5de86f8fd92cb81f6098a220d0b34c9ee13ebd0ea9713f9cb53aa033e55da8f and embeds the original 6b87f6... source SHA. Do NOT alter its embedded source_sha256, normalize the raw certificate to hide a difference, or compare only the nonhash arithmetic fields. Compare every exact source-hash, interval, integer-as-string, rational, LU, bound and other certificate field with the newly reproduced result; report genuine interpreter/output newline metadata separately if necessary. On the original interpreter and serialization, also check full original raw-byte equality.

The original full fresh_scope above remains in force verbatim. Specifically independently reconstruct all low-degree y_l(a) nonzero claims required by scalar divisions using a complete valid analytic recurrence or other rigorous proof, distinguish these from the nonzero two-wall determinant, and identify the actual s_l in the original second-order scalar equations (including its imaginary-coefficient meaning, reality/conjugation conventions and trace norm). This is renewed scrutiny of the existing complete statement/proof, not an added assumption or imported low-y lemma. Check the full m0 infinite inverse, both couplings and low modes, the all-degree O(l^-2) and differentiated remainder bounds, nonzero radiation leading coefficient, exact order/type saddle lower bound with infinite-tail noncancellation, full commutator and two-wall nonlinear source, and the one-way QTAIL implication. Audit all auxiliary inference counterexamples and their limits. Do not weaken a claim to obtain acceptance or restrict review to fixing one metadata hash.

Actual original quadratic QTAIL and the distinct fixed-I3 fourth-order QTAIL4 remain undecided. No equivalence between these two actual conditions, nonlinear wall family, inward extension, fixed-plane-wave endpoint, or original full-class uniqueness/counterexample is claimed. No new mathematical premise or low-y supplemental proof is added in this transport repair. Requested fresh roles remain gpt-6-astra/ultra, effective backend identity UNVERIFIED, with no new Lean claim. Return the actual complete findings and preserve any remaining mathematical or reproducibility gaps.


Use AGENTS.md to verify the above proof for the statement.