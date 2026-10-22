---
fact_id: 11da2d95328e9c19
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: [652aba28e912217b, c3b12ad171482057]
glossary_introduces: {}
external_refs: []
---

## statement
# Joint analytic normalization and an invariant obstruction in the full Schur rows

Author max2, controlled round18. WHOLE AUTHOR CANDIDATE, UNVERIFIED.
This statement and CANDIDATE_PROOF.md form one proposed intermediate
result. They have not been submitted. Their only proposed predecessors
are accepted facts 652aba28e912217b and c3b12ad171482057; there are no
external theorem dependencies. This is not the project's target theorem.

## Definitions and hypotheses

Let k,kappa>0, alpha in {pi/3,2pi/3}, eta=cos(3alpha),
zeta=sin(alpha)=sqrt(3)/2, and omega=exp(-2i alpha). Let a,a2,epsilon
be real and r>=1 an integer. Define

    D=a2-eta a<0, b=-8D/(kappa^3 zeta), beta=sqrt(b),
    g(theta)=epsilon cos(r theta), theta in R/(2pi Z),
    L=kappa^2(partial_theta^2+1/4),
    mu(x)=sqrt(1/4+b(x+1)(x+2)),
    lambda_p=-kappa^2 b(p+1)(p+2), T_p=L-lambda_p.

Assume that an integer n>=3 divisible by3 satisfies mu(n) in the
positive integers, and that mu'(x)>=r/3+delta for all real x>=n,
where delta>0. Set

    A_n={q>=n: q is divisible by3 and mu(q) is an integer}.

This set is not assumed infinite. An origin is (q,sigma), where
q belongs to A_n and sigma is either 1 or -1. In the physical
reconstruction X,Y denote the original real transverse coordinates.
The variable z below denotes the straightened plus-axis coordinate;
x,y are the two independent straightened complex transverse coordinates.

Define analytic local maps Phi_+(x)=x+i a x^4 and
Phi_-(y)=y-i a y^4, with their inverse germs Psi_+,Psi_-. Put

    xi2(theta,t)=Psi_+(exp(i alpha)(t+i a2 t^4+i g(theta)t^5)),
    ups2(theta,t)=Psi_-(exp(-i alpha)(t-i a2 t^4-i g(theta)t^5)),
    beta_wall(theta,z)=ups2(theta,xi2(theta,.)^(-1)(z)),
    Acal(x,y)=k^2 Phi_+'(x)Phi_-'(y),
    Bcal(x,y)=Phi_+'(x)Phi_-'(y)
                  [1-kappa(Phi_+(x)+Phi_-(y))/2]^(-2),
    R F=(1/4) integral_y^x ds integral_0^y dt F(theta,s,t).

All inverses have nonzero linear coefficient. On formal positive-degree
axis series define the complete first-wall solution and wall operator

    S h=sum_(j>=0)[-R(Acal+Bcal L)]^j[h(theta,x)-h(theta,y)],
    Cwall h=h(theta,beta_wall(theta,z)),
    Jwall h=[R(Acal+Bcal L)S h](theta,z,beta_wall(theta,z)),
    E=I-Cwall-Jwall.

Angular derivatives inside Jwall act before the wall evaluation. These
are the full operators, with no truncated potential or wall series.

Let Pi_c retain transverse degrees congruent to c modulo3, for
c=0,1,2, and set P=Pi_0, Q=Pi_1+Pi_2. The inverse of QEQ below is
the coefficientwise finite triangular inverse on Q, whose diagonal
at degree p is 1-omega^p. Define

    U=(QEQ)^(-1)Q, H=P-UEP, Gamma=P-PEU, Sigma=PEH,
    gind_p=i eta kappa zeta p/[4(p+1)(p+2)],
    D_z=z partial_z,
    N=-gind(D_z)^(-1)z^(-3), N^(-1)=-z^3 gind(D_z),
    Tcal=N Sigma=diag(T_p)-Bscr.

N acts on the three-degree-shifted positive resonant range. The rows
Bscr_(d,p), d>p, are consequently defined without angular kernel
division. A normalized cutoff Ncut always requires Sigma through
degree Ncut+3.

For an origin (q,sigma), let h^(q,sigma) be the canonical formal
solution of E h=0, with coefficient exp(i sigma mu(q)theta)/(2i) at
degree q, zero lower coefficients and zero later independent kernel
parameters. Existence and uniqueness with frequency cone

    |ell-sigma mu(q)|<=r floor((d-q)/3)

at degree d are supplied by the proposed predecessors. The two kernel
coordinates at each later admissible degree are both retained.

For t>=0 use the Fourier coefficient norm
||F||_t=sum_ell |F_hat(ell)|exp(t|ell|), and for an axis series define
||h||_(R,t)=sum_(p,ell)|h_(p,ell)|R^p exp(t|ell|).
A centered angular norm replaces |ell| by |ell-c| for a specified
real center c.

## Proposed conclusion

The following assertions hold as one normalization-and-obstruction
proposition for this complete model.

**1. One common analytic change removes the leading first-gap response
for both signs.** Define the real trigonometric polynomials

    C0=kappa^3(b-1)/8-20eta zeta a,
    B_R=C0/6+2epsilon(6b-r^2)cos(r theta)
                              /[kappa eta zeta(9b-r^2)],
    B_I=-2epsilon beta r sin(r theta)
                              /[kappa eta zeta(9b-r^2)],
    u=-B_R, v=-B_I/beta,
    phi(theta,z)=(theta+v(theta)z^3,z+u(theta)z^4),
    Tphi h=h composed with phi.

Here 9b-r^2>0 follows from the slope assumption. For every t>0 and
0<s<=min(t,1), set

    K=1+||u||_t+||v||_t+||u'||_t+||v'||_t.

If rho^3 K<=s/64, then phi has a genuine periodic analytic inverse
germ, and both substitution maps satisfy

    ||Tphi h||_(rho,t-s)<=||h||_(5rho/4,t),
    ||Tphi^(-1)h||_(rho,t-s)<=||h||_(5rho/4,t).

These fixed-loss estimates are uniform in the origin and Taylor cutoff.
The maps commute with every Pi_c, preserve all the displayed origin
cones, and preserve the values of both independent kernel coordinates
at every admissible degree. For banded data |ell|<=mu(d), zero-strip
input is covered by the additional bound

    ||h||_(R exp(-beta t),t)
          <=exp((3beta/2+1/2)t)||h||_(R,0).

For every existing origin, write h'=Tphi h^(q,sigma). Then
h'_q=exp(i sigma mu(q)theta)/(2i), h'_(q+1)=h'_(q+2)=0 and

    ||h'_(q+3)/h'_q||_t<=C_t

with C_t independent of q and sigma. Put F=exp(i sigma mu(q)theta).
The proof gives the exact
three-mode response before this cancellation, including g'', the full
background, and strictly positive denominators. It also checks exactly
the -a q F/2,+a q F/2 conversion from the original harmonic amplitude
to the straightened plus axis; no amplitude-coordinate identity is
assumed off its proved range.

**2. This is a conjugacy of the full forced equation.** With T=Tphi,
for arbitrary full formal axis series h and f put h'=Th,
E'=TET^(-1), f'=Tf and a'=P h'. Its exact Schur objects are

    U'=TUT^(-1), H'=THT_P^(-1),
    Gamma'=T_P Gamma T^(-1), Sigma'=T_P Sigma T_P^(-1),

where T_P denotes T restricted to P. Thus E h=f is equivalent to

    h'=H'a'+U'f', Sigma'a'=Gamma'f'.

If Tcal'=N Sigma'=diag(T_p)-Bscr', then

    Tcal'=(N T_P N^(-1)) Tcal T_P^(-1).

The residual factor is N T_P N^(-1), not T_P. These identities keep
the full integral operator, both nonresonant characters and every source.
The field is recovered as W=S T^(-1)h', followed by the accepted
inverse transverse coordinates and physical factor (1-kappa X)^(-1/2).

**3. The raw all-gap obstruction is invariant under analytic coordinate
corrections.** More generally let chi be any fixed invertible periodic
jointly analytic germ of the form

    chi(theta,z)=(theta+sum_(j>=1)v_j(theta)z^(3j),
                  z[1+sum_(j>=1)u_j(theta)z^(3j)]).

No coefficient depends on the input degree. Form Echi=Tchi E Tchi^(-1),
where Tchi is substitution by chi, and form its complete Schur operator
and its normalization by the SAME N; write the result
diag(T_p)-Bscr_chi. Put A=-2i eta D, which is nonzero. For every fixed
integer ell and fixed integer h>=1,

    [exp(iell theta)] Bscr_chi_(p+3h,p)exp(iell theta)
      =-4 A^(h+1)p^(h+2)/[i eta kappa zeta(h+1)!]
                                   +O_(h,ell,chi)(p^(h+1))

as p tends to infinity through positive multiples of3. The notation
[exp(iell theta)] means the indicated Fourier coefficient. No constant
uniform in h is asserted.

In particular there are no fixed B0,A0>0 with

    ||Bscr_chi_(p+3h,p)F||_t
                      <=B0 A0^h(p+1)^2||F||_t

for every p,h and every trigonometric F with |ell|<=mu(p), on any fixed
common analytic strip of the coefficients. The same fixed-frequency
test lies in the input cone of any one existing origin as p=q+3i
increases. This is not an assertion that these test vectors are
independently attainable compatible states. The natural normalized
operator cannot itself be a fixed finite-order differential operator
with analytic coefficients. Arbitrary chi need not preserve the
Fourier cones; that preservation is asserted above for the actual phi.

**4. The first fully right-reduced transformed row nevertheless has
linear cone growth.** For the actual phi, let Rem_p mean right remainder
under division by T_p in the finite angular differential algebra. Put

    c_p=2p(p+4)/[kappa eta zeta(p+3)], gamma_p=4c_p/(p+1),
    s_p=3a p(5p^2+30p+37)/[eta zeta(p+3)(p+1)(p+2)]
       -kappa p{3k^2+kappa^2[(b-1)p^2+(18b-6)p+29b+7]}
                                   /[8(p+3)(p+1)(p+2)],
    f_p=lambda_p s_p,
    Hcal_p=f_p+c_p[L,g]-gamma_p(k^2+lambda_p)g,
    X_p=p u+v partial_theta, Delta_p=6kappa^2 b(p+3).

The exact first raw row and its right remainder are

    Bscr'_(p+3,p)=Bscr_(p+3,p)+T_(p+3)X_p
                         -(gind_p/gind_(p+3))X_(p+3)T_p,
    Rem_p Bscr_(p+3,p)=Hcal_p,
    R1_p=Rem_p Bscr'_(p+3,p)
        =Hcal_p+Rem_p([L,X_p]+Delta_p X_p)
        =a_p(theta)+b_p(theta)partial_theta,

where

    a_p=f_p+c_p kappa^2 g''-gamma_p(k^2+lambda_p)g
        +kappa^2[p u''-2mu(p)^2 v'+6b p(p+3)u],
    b_p=2c_p kappa^2 g'
        +kappa^2[2p u'+v''+6b(p+3)v].

For each fixed strip t, ||a_p||_t<=C_a(t)(p+1) and
||b_p||_t<=C_b(t), uniformly for positive p divisible by3. Therefore

    ||R1_p F||_(t,center)<=C1(t)(p+1)||F||_(t,center)

on |ell|<=mu(p), with the same constant for every angular center.
The cancellations occur as coefficient identities before choosing F.

At every finite cutoff, descending right division, passing each quotient
through the ENTIRE earlier row including its forcing, gives

    Tcal'=(I-Z')[diag(T_p)-Bred'],
    Bred'_(p+3,p)=R1_p,

for a strictly lower quotient matrix Z'. No analytic bounds for Z'
or higher rows are included. On an origin cone p=q+3i, the first
neighbor operator has norm at most c1/(i+1), where
c1=C1/(3kappa^2 delta beta). Its isolated positive path majorant is
exp(c1 rho^3), uniformly in q.

**5. The complete signed-column bound is not proved or disproved.**
For d_j=q+3j define K'_(j,i)=T_(d_j)^(-1)Bscr'_(d_j,d_i) on the
accepted cone for j>i, with no inverse at the origin. Then

    H'(I-K')^(-1)e_(q,sigma)
      =Tphi H(I-K)^(-1)e_(q,sigma),
    e_(q,sigma)=z^q exp(i sigma mu(q)theta)/(2i),

where K is defined from the old Bscr in the same way. A uniform estimate

    sum_(d=q)^Ncut s0^d
       ||[H'(I-K')^(-1)e_(q,sigma)]_d||_(tau')
          <=C R^q exp(tau mu(q))

with fixed positive s0,R, tau>=tau'>=0 and C, for every existing origin,
both signs and every finite cutoff, is equivalent up to fixed losses
to accepted criterion(21). It includes the complete nonresonant trace
and sums signed paths before taking norms. No such estimate follows
from assertions1--4 alone. Once it is available, the accepted first-wall
and inverse-coordinate estimates already reconstruct the entire local
field. No convergence failure, physical counterpair, general geometry
statement, or general N/X/CB/SC uniqueness conclusion is asserted.

## proof
# Joint axis normalization with a fixed analytic inverse

Author max2, round18, stage20261011T164627Z.
Status: COMPLETE AUTHOR DERIVATION, UNVERIFIED, NOT SUBMITTED.
The only accepted mathematical inputs are facts 652aba28e912217b and
c3b12ad171482057. All new supporting arguments are internal to this
manuscript and its companion FULL_SYSTEM.md; none is a graph predecessor.

## 1. Fixed model and the assertion being audited

Fix k,kappa>0, alpha in {pi/3,2pi/3}, eta=cos(3alpha),
zeta=sin(alpha)=sqrt(3)/2, real a,a2,epsilon, and an integer r>=1.
Put D=a2-eta a<0, b=-8D/(kappa^3 zeta)>0, beta=sqrt(b),
g(theta)=epsilon cos(r theta), and

    L=kappa^2(partial_theta^2+1/4),
    mu(x)=sqrt(1/4+b(x+1)(x+2)),
    lambda_q=-kappa^2 b(q+1)(q+2), T_q=L-lambda_q.

Assume an EXISTING n in {3,6,...} has mu(n) a positive integer and
mu'(x)>=r/3+delta for every x>=n, with delta>0. Let

    A_n={q>=n: q in3N and mu(q) is a positive integer}.

No infinitude of A_n is assumed. For q in A_n and sigma=+1 or -1,
write m=mu(q), F=exp(i sigma m theta), and let V be the corresponding
canonical formal column of c3b12ad171482057 with leading term F H_q,
H_q=(z^q-w^q)/(2i). Let h be its plus axis after the accepted first-wall
substitution Phi_+(z)=z+i a z^4, Phi_-(w)=w-i a w^4.

We prove internally: the exact three-mode formula below; a uniform
first-gap remainder for all these origins; a genuine analytic inverse
for one common joint coordinate map; its two-sided coefficient norm
bounds and grading; the exact first-gap cancellation for both signs.
FULL_SYSTEM.md treats the complete residual, not a truncated recurrence.

## 2. Exact first row, including background and g''

The complete leading-origin specialization of 652aba, Part D0 and
statement(11), is

    T_(q+3) A_(q+3)=Hcal_q F,
    Hcal_q=f_q+c_q[L,g]-gamma_q(k^2+lambda_q)g,
    c_q=2q(q+4)/[kappa eta zeta(q+3)],
    gamma_q=4c_q/(q+1), f_q=lambda_q s_q,
    s_q=3a q(5q^2+30q+37)/[eta zeta(q+3)(q+1)(q+2)]
       -kappa q{3k^2+kappa^2[(b-1)q^2+(18b-6)q+29b+7]}
                                   /[8(q+3)(q+1)(q+2)].        (1)

Only for this least nonzero origin are the inherited residuals R,C zero.
They are not set to zero on later amplitude rows.

Because LF=lambda_q F,

    [L,g]F=kappa^2(g''+2i sigma m g')F.

Define, for s in {r,-r},

    Delta_(q,s)=kappa^2[6b(q+3)-2sigma m s-s^2],
    N_(q,s)=c_q kappa^2(-s^2-2sigma m s)
                              -gamma_q(k^2+lambda_q).

Diagonal Fourier division gives the EXACT formula

    A_(q+3)/F = f_q/[6kappa^2 b(q+3)]
       +(epsilon/2) sum_(s=r,-r) N_(q,s)/Delta_(q,s) exp(is theta).
                                                               (2)

The -s^2 term is g'', and both k^2 and the entire s_q are retained.
There is no unspecified background remainder in (2).

All three denominators are legitimate. Integrating the slope gives
mu(q+3)>=mu(q)+r+3delta. Hence, for s=+/-r,

    Delta_(q,s)
      =kappa^2[mu(q+3)^2-(sigma mu(q)+s)^2]
      >=3kappa^2 delta mu(q+3)
      >=3kappa^2 delta beta(q+4)>0.                         (3)

The zero-shift denominator is exactly 6kappa^2b(q+3)>0. This verifies
both signs including q=n, without deleting any later periodic kernel.

## 3. Uniform leading coefficient and signs

Set

    C0=kappa^3(b-1)/8-20eta zeta a.

The identity eta^2=1 and zeta^2=3/4 gives
15/(eta zeta)=20eta zeta. Direct expansion of the full (1) therefore
gives, for real q tending to infinity,

    mu(q)=beta q+O(1),
    s_q=-C0+O(1/q), f_q=b kappa^2 C0 q^2+O(q),
    N_(q,s)=4kappa(2b-sigma beta s)q^2/(eta zeta)+O(q),
    Delta_(q,s)=2kappa^2(3b-sigma beta s)q+O(1).          (4)

The limit of mu'(x) is beta, so the assumption implies
beta>=r/3+delta and 3beta>r. In particular 9b-r^2>0.

For s=+/-r the coefficient of q exp(is theta) in (2) is

    epsilon(2b-sigma beta s)/[kappa eta zeta(3b-sigma beta s)].

Adding and subtracting the two coefficients yields

    B_sigma=B_R+i sigma B_I,
    B_R=C0/6+
        2epsilon(6b-r^2)cos(r theta)/[kappa eta zeta(9b-r^2)],
    B_I=-2epsilon beta r sin(r theta)/[kappa eta zeta(9b-r^2)].
                                                               (5)

Thus, on every fixed Fourier strip t>=0,

    ||A_(q+3)/F-q B_sigma||_t <= C_t                    (6)

for ALL q in A_n, with C_t finite and independent of q and sigma.
Here the norm is applied to the finite three-mode quotient, equivalently
the centered Fourier norm of A_(q+3).

For precision, uniformity does not require a sequence of origins going
to infinity. Substitute x=1/q into each coefficient in (2), subtract
the coefficient qB_sigma from (5), and simplify the removable x=0
singularity using (4). The resulting functions extend continuously to
[0,1/n]. Their square roots have positive arguments; (3) prevents any
other denominator zero. They have finite maxima on this compact interval.
There are only two signs and three modes. Multiplying their maxima by
1 or exp(tr) proves (6). This also states the meaningful uniform bound
when A_n is finite. Asymptotic interpretations apply only along an
unbounded subset if one exists.

An independent sign check is

    (6b+2i sigma beta partial_theta)B_sigma
       =b C0+[4i sigma beta g'+8b g]/(kappa eta zeta).    (7)

On exp(is theta) its left multiplier is 6b-2sigma beta s, the same
sign as (4). The g'' contribution is lower order in (4), but remains
exact in (2) and in the uniform remainder.

If b=r^2/6 and mu(q)=m is an integer, then
12m^2=3+2r^2(q+1)(q+2) is 3 modulo4, since (q+1)(q+2) is even.
The left side is 0 modulo4, a contradiction. Thus an existing origin
and epsilon!=0 exclude the vanishing of the nonconstant coefficient
in B_R. This arithmetic check is only a diagnostic of (5).

## 4. The original amplitude is not initially the straightened axis

At the least origin the accepted complete recurrence gives no pure
coefficient at q+1 or q+2. The particular PDE inverse at q+3 has both
transverse exponents positive. The first wall fixes the harmonic cosine
coefficient at -aq F. Therefore the ORIGINAL plus pure coefficient is

    h^+_q=F/(2i),
    h^+_(q+3)=A_(q+3)/(2i)-aq F/2.

The accepted plus substitution contributes at degree q+3 from degree q

    (F/(2i)) [z^(q+3)](z+i a z^4)^q = aq F/2.

These two terms cancel EXACTLY. Mixed terms stay mixed under the
separate-variable first-wall substitution. Thus its complete plus axis h
satisfies

    h_q=F/(2i), h_(q+1)=h_(q+2)=0,
    h_(q+3)=A_(q+3)/(2i).                               (8)

This calculation applies to sigma=-1 with the same 1/(2i) convention:
complex conjugation of the real polynomial H_q does not replace H_q
by its negative.

## 5. A real analytic joint map and an explicit inverse estimate

Define fixed real trigonometric polynomials, independent of q and sigma,

    u=-B_R,
    v=-B_I/beta=2epsilon r sin(r theta)/[kappa eta zeta(9b-r^2)],
    phi(theta,z)=(theta+v(theta)z^3, z+u(theta)z^4),
    Tphi h=h composed with phi.                         (9)

For a series h=sum h_(p,ell)z^p exp(iell theta), define

    ||h||_(R,t)=sum_(p>=0,ell in Z)|h_(p,ell)|R^p exp(t|ell|).

This is a Banach algebra. If U=||u||_t' and V=||v||_t', the direct
monomial expansion gives

    ||Tphi h||_(rho,t')<=||h||_(rho+U rho^4,t'+V rho^3).
                                                               (10)

Indeed the image of exp(iell theta)z^p has norm at most
exp(|ell|(t'+Vrho^3))(rho+U rho^4)^p. Absolute summation proves (10).
At any finite cutoff it suffices to extend the input polynomial,
apply (10), and project the output: degree never decreases.

Here is a constructive inverse, not merely a formal inverse assertion.
Choose t>0 and 0<s<=min(t,1), put t'=t-s, and define

    U=||u||_t, V=||v||_t, U1=||u'||_t, V1=||v'||_t,
    K=1+U+V+U1+V1.

Choose rho>0 with

                       rho^3 K <= s/64.               (11)

In the coefficient Banach algebra at (rho,t'), seek

    psi(theta,z)=(theta+A(theta,z), z(1+B(theta,z))),
    A=-z^3 v(theta+A)(1+B)^3,
    B=-z^3 u(theta+A)(1+B)^4.                           (12)

Restrict to A,B with transverse degree at least3, and the closed ball
||A||<=s, ||B||<=1/4, equipped with distance
max(||Delta A||/s,4||Delta B||). A periodic coefficient composed with
theta+A is defined by its Fourier exponential series. On this ball

    ||u(theta+A)||<=U, ||v(theta+A)||<=V,
    ||u(theta+A1)-u(theta+A2)||<=U1||A1-A2||,
    ||v(theta+A1)-v(theta+A2)||<=V1||A1-A2||.

For the differences integrate the derivative along the line segment
between A1 and A2 and expand Fourier exponentials; its norm is bounded
by the displayed derivative norm at the input strip t. No loss is
iterated here.

The two self-map bounds are rho^3 V(5/4)^3 and rho^3 U(5/4)^4.
Condition (11) makes these at most s/32 and 5s/128, respectively,
hence inside the indicated ball. The Lipschitz row bounds in its
weighted distance are

    rho^3[V1(5/4)^3+3V(5/4)^2/(4s)],
    4rho^3[s U1(5/4)^4+U(5/4)^3].                      (13)

Using s<=1, (5/4)^3<2 and (5/4)^4<5/2, these are bounded above by
(2s+75/64)/64 and (10s^2+8s)/64, both strictly below1/2.

Starting at A=B=0, iteration of (12) is Cauchy with geometric error
in this complete algebra, so has a unique fixed point there. This
argument proves the contraction assertion directly. The resulting
series converge absolutely, hence define jointly holomorphic functions
in |z|<rho, |Im theta|<t'; at t'=0 they still define convergent transverse
series with absolutely summable periodic coefficients. A positive output
strip is obtained by choosing s<t. Every coefficient is real on real
theta,z and is 2pi-periodic, because the iteration has those properties.

Equations (12) are exactly phi composed with psi=identity. Their unique
formal solution has A=O(z^3), B=O(z^3). Formal substitution by a map
with identity first jet is invertible degree by degree: at the first
degree where two inverse candidates differ, their difference is
unchanged by composing with phi. This proves psi composed with phi
is also identity. These formal identities are analytic identities on
smaller domains where the compositions converge. Thus psi is a TRUE
near-identity analytic inverse germ, uniform along the compact circle.

The same monomial proof as (10) gives

    ||Tphi^(-1)h||_(rho,t')<=||h||_(5rho/4,t).

Condition (11) also gives rho+||u||_t' rho^4<=5rho/4 and
t'+||v||_t' rho^3<=t. Consequently BOTH maps satisfy

    ||Tphi h||_(rho,t-s)<=||h||_(5rho/4,t),
    ||Tphi^(-1)h||_(rho,t-s)<=||h||_(5rho/4,t).          (14)

All constants and choices depend only on the fixed model and selected
strip margin, never on q, sigma, or a Taylor cutoff. Each inequality
also holds after truncating both sides to the same output/input degree.
They are estimates between smaller domains, not a same-domain bounded
inverse claim.

## 6. Grading, rotation, and all later true kernels

In (9) every added factor costs three degrees and shifts angular
frequency by one of 0,+r,-r. Thus a coefficient from p to p+3j in
Tphi shifts frequency by at most jr. The inverse has the same property.
To prove the latter directly, in (12) expand u(theta+A),v(theta+A) in
powers of A. Inductively an A or B coefficient at degree3j has frequency
in {tr: |t|<=j}; the initial u or v contributes at most r and the
initial z^3 pays that one shift. Products add both budgets. This
proves the assertion at each degree, and then for substitution into
arbitrary exp(iell theta)z^p.

The factors in (9) therefore commute exactly with
R0 h(theta,z)=h(theta,omega z), omega=exp(-2i alpha), since omega^3=1.
The inverse commutes as well. In particular Tphi commutes with all
three degree-character projections Pi_c.

For an existing origin(q,sigma), every input coefficient at degree d
lies in |ell-sigma mu(q)|<=r floor((d-q)/3). Both maps preserve this
entire cone by the preceding grading. At any later admissible p>q,

    mu(p)>mu(q)+r(p-q)/3.

So neither sign +/-mu(p) can be produced by that lower origin in
degree p. The map is identity at the initial degree. Hence the two
kernel parameters at EVERY admissible degree retain exactly their
original values. This also holds for an arbitrary coefficientwise
sum over all origins; only finitely many contribute at a fixed degree.
No assumed infinite origin family, division at an origin, or deletion
of a later zero mode occurs.

For arbitrary data with degree-d band |ell|<=mu(d), d>=n, the same
grading and slope show that both transformed data retain this band.

## 7. Zero input strip is treated by bandwidth, not negative widths

On the band |ell|<=mu(d)<=beta d+c_b, c_b=3beta/2+1/2, one has for
every t>=0

    ||h||_(R exp(-beta t),t)<=exp(c_b t)||h||_(R,0).    (15)

This is the termwise inequality exp(t|ell|)<=exp(c_b t)exp(beta td).
For given R>0, choose any small positive t and 0<s<t, then rho>0
so that (11) and 5rho/4<=R exp(-beta t) hold. Apply (15) followed by
(14). This supplies a positive output strip and radius from a zero-strip
banded norm, with one fixed constant exp(c_b t), independent of the
origin and cutoff. The argument applies to the inverse too, because
the inverse preserves the band. No positive-strip estimate is used
with a negative output strip.

## 8. Exact scope of the first cancellation

In (9), only h_q can contribute a new term to degree q+3. By (8),

    h'_q=F/(2i), h'_(q+1)=h'_(q+2)=0,
    h'_(q+3)/h_q=A_(q+3)/F+q u+i sigma mu(q)v.          (16)

Equations (5),(6) and mu(q)-beta q=O(1) imply

    ||h'_(q+3)/h_q||_t <= C'_t,

uniformly on the existing origins and both signs, since
B_sigma+u+i sigma beta v=0. In detail,

    h'_(q+3)/h_q=
       [A_(q+3)/F-qB_sigma]+i sigma[mu(q)-beta q]v.

The last difference is bounded, for example by c_b from (15).
This completes the audit of appendix A1--A9 at the first-gap scope.
It is not an estimate for a complete later inhomogeneous row or column.

The new result in FULL_SYSTEM.md explains why the same coordinate
change, despite this exact useful cancellation, leaves a specific
all-order raw-row obstruction. The full signed canonical norm remains
unproved. All statements in this file remain author derivations until
an authorized whole native submission is accepted.
# Complete conjugacy and an all-gap obstruction that it preserves

Author max2, round18, stage20261011T164627Z.
Status: COMPLETE AUTHOR DERIVATION, UNVERIFIED, NOT SUBMITTED.

This is the substantive continuation of JOINT_NORMALIZATION.md. Its new
conclusion concerns the COMPLETE Schur operator after the proposed
analytic joint coordinate change. It is not a repetition of the accepted
obstruction for the old raw rows, and is not a compatible-column
divergence assertion. Native submission is not authorized in this round.

All new statements below belong to one internal proof. The accepted
inputs are 652aba28e912217b (full E, S, forced Schur, finite-word
expansion) and c3b12ad171482057 (formal product and cone uniqueness).

## 1. Complete objects and exact direction

Use the fixed parameters and origins of JOINT_NORMALIZATION.md. Let
theta be periodic and z the plus axis coordinate after the accepted
first-wall straightening. Set omega=exp(-2i alpha),

    R0 h(theta,z)=h(theta,omega z), P=Pi_0, Q=Pi_1+Pi_2.

Here Pi_c keeps powers of z congruent to c modulo3. The complete
first-wall field and wall equation from 652aba are

    S h=sum_(j>=0)[-R(Acal+Bcal L)]^j[h(x)-h(y)],
    R F=(1/4) integral_y^x ds integral_0^y dt F(s,t),
    Acal=k^2 Phi_+'(x)Phi_-'(y),
    Bcal=Phi_+'(x)Phi_-'(y)
        [1-kappa(Phi_+(x)+Phi_-(y))/2]^(-2),
    Phi_+(x)=x+i a x^4, Phi_-(y)=y-i a y^4,
    xi2=Psi_+(exp(i alpha)(t+i a2 t^4+i g t^5)),
    ups2=Psi_-(exp(-i alpha)(t-i a2 t^4-i g t^5)),
    beta_wall=ups2 composed with xi2^(-1),
    Cwall h=h(theta,beta_wall(theta,z)),
    Jwall h=[R(Acal+Bcal L)S h](theta,z,beta_wall(theta,z)),
    E=I-Cwall-Jwall.                                    (1)

The variables x,y in the integrals are independent; every angular
derivative acts BEFORE evaluating y=beta_wall(theta,z). The wall
inverse and every series in (1) retain all degrees and all g factors.

Let T=Tphi for the map proved in JOINT_NORMALIZATION.md. The complete
new equation is, with EXACT orientation,

    h'=T h, f'=T f, E'=T E T^(-1),
    E h=f  if and only if  E'h'=f'.                     (2)

No approximation of Jwall is implicit. With the two-variable map
B(theta,z)=(theta,beta_wall(theta,z)),

    E'=I-C_(phi^(-1) composed with B composed with phi)-T Jwall T^(-1).
                                                               (3)

In general the new composition in (3) moves BOTH theta and z. It is
not composition at a fixed theta with a guessed modified wall graph.

For an explicit chain-rule check, put

    a0=1+v'(theta)z^3, b0=3v(theta)z^2,
    c0=u'(theta)z^4, d0=1+4u(theta)z^3,
    Delta=a0 d0-b0 c0.

On a small domain Delta is nonzero, and

    T partial_theta T^(-1)=(d0 partial_theta-c0 partial_z)/Delta,
    T partial_z T^(-1)=(-b0 partial_theta+a0 partial_z)/Delta,
    T L T^(-1)=kappa^2[((d0 partial_theta-c0 partial_z)/Delta)^2+1/4].
                                                               (4)

The square in (4) differentiates its coefficients as well as the input.
Also T M_c T^(-1)=M_(c composed with phi) for multiplication operators.
Formula (3), not an informal substitution into a scalar row, defines
the full transformed integral operator. Thus every chain derivative,
potential, old residual and nonresonant component remains present.

## 2. Exact forced Schur covariance, including both nonresonant characters

Use the accepted equivalent Schur notation

    U=(Q E Q)^(-1) Q,
    H=P-U E P,
    Gamma=P-P E U,
    Sigma=P E H.                                      (5)

The inverse is coefficientwise finite after the nonzero character
diagonal 1-omega^d is inverted. It has not been estimated analytically.
The full accepted identities are

    h=H P h+U E h,  Gamma E h=Sigma P h,
    E h=f iff h=H a+U f and Sigma a=Gamma f,
    a=P h.                                           (6)

The preceding manuscript proves [T,Pi_c]=0. Denote its restrictions to
P and Q by T_P and T_Q. Then the EXACT Schur objects of E' are

    U'=T U T^(-1), H'=T H T_P^(-1),
    Gamma'=T_P Gamma T^(-1), Sigma'=T_P Sigma T_P^(-1).
                                                               (7)

Here H and H' are understood as maps from the resonant subspace; U
acts on the full forcing. Indeed Q E' Q=T_Q(Q E Q)T_Q^(-1), so its
inverse conjugates in this order. Substitution into (5) proves every
formula in (7). Thus the new complete equation is

    h'=H'a'+U'f', Sigma'a'=Gamma'f', a'=P h'=T_P a.     (8)

All three forcing characters survive. The boundedness of T is not
used to assert analytic bounds for U,H, or their conjugates.

For positive resonant degrees define the same normalizing map as in
652aba,

    gind_p=i eta kappa zeta p/[4(p+1)(p+2)],
    N=-gind(D_z)^(-1) z^(-3), D_z=z partial_z,
    N^(-1)=-z^3 gind(D_z).

The inverse here is only on the positive-degree resonant domain and
its three-degree-shifted range; it does not divide an angular kernel.
The normalized old and new equations are

    Tcal=N Sigma=T(D_z,L)-Bscr,
    Tcal'=N Sigma'=T(D_z,L)-Bscr',
    T(D_z,L)=L+kappa^2 b(D_z+1)(D_z+2),
    Tcal'=C Tcal T_P^(-1), C=N T_P N^(-1).              (9)

In particular C is NOT silently replaced by T_P. Normalization by
z^(-3) shifts a degree and gind depends on degree, so residual and
state transformations differ. The diagonal of Tcal' is still T_p:
Sigma starts three degrees above its input and T has identity diagonal.
For any desired normalized cutoff Ncut one must first form Sigma'
through Ncut+3. This keeps the final delayed compatibility equation.

## 3. The all-gap statement

Write A=-2i eta D, which is nonzero. For every fixed h>=1 and fixed
integer ell, the new complete normalized raw row obeys

    [exp(iell theta)] Bscr'_(p+3h,p) exp(iell theta)
      =-4 A^(h+1) p^(h+2)/[i eta kappa zeta(h+1)!]
                                     +O_(h,ell)(p^(h+1))       (10)

as p tends to infinity through positive multiples of3. The leading
coefficient is EXACTLY the old one, despite the joint angular change.
Every g, Jwall and character-feedback term is included in the remainder.
No constant uniform in h is claimed or needed.

Consequently the proposed coordinate conjugacy, by itself, does NOT
give a quadratic all-gap row envelope for its natural COMPLETE Schur
system. There are no fixed B0,A0>0 with

    ||Bscr'_(p+3h,p)F||_t <=B0 A0^h(p+1)^2 ||F||_t    (11)

for all these p,h and all trigonometric F with |ell|<=mu(p).
The same conclusion holds on every single existing-origin sequence
of full cone spaces, keeping that origin's frequency fixed while the
older index p increases. It still does not assert that such test
vectors are independently attainable compatible old states.

## 4. Proof of the full principal coefficient before conjugacy

This section expands the accepted Part G finite-word argument to the
operator-valued form needed under angularly varying substitutions.
For M>=0 let P_M be the finite-dimensional space of trigonometric
polynomials supported in |ell|<=M. Fix an integer s>=1 and strip t>=0.
Let Sigma_s(p)F be the coefficient of z^(p+3s) in Sigma(z^p F).
Then, as maps from P_M to a fixed finite Fourier space,

    Sigma_s(p)=-A^s p^s/s! I+O_(s,M,t)(p^(s-1)).       (12)

The O means its Fourier coefficient norm is bounded by that constant
times p^(s-1)||F||_t. The finite output frequency range depends on s
and M, not p. This is stronger notation for the same word estimate,
and we give its justification to ensure that off-diagonal Fourier
terms are not being omitted.

At total gap e, (1) and (5) involve finitely many coefficient words.
An analytic multiplier's fixed-degree coefficient is independent of p.
Selecting j nonconstant factors in a wall unit contributes a falling
factorial polynomial of degree at most j in p. Each factor costs at
least3 degrees; if it contains g it costs at least4. A higher quartic
unit coefficient costs at least6 but contributes only one selected
factor. Each R integration costs at least2 degrees and a factor O(1/p).
Indeed integrating a monomial x^u y^v, including its moving-limit term,
has denominator 4(u+1)(v+1), with
(u+1)(v+1)>=u+v+1=p+O_e(1). At fixed gap the number of such monomials
is bounded independently of p. All intermediate angular frequencies
lie in a fixed bounded set, so every L or angular derivative is bounded
by a constant depending on e,M. Differentiating g or the Fourier
coefficients changes this constant, not its power of p.

At gap3s, any word containing an integration has at most s-1 wall
selections and at least one inverse p, hence is O(p^(s-2)). A geometric
word with a g selection or a higher-cost unit coefficient loses at
least one possible selection, hence is O(p^(s-1)). A pure quartic
geometric word preserves degree modulo3 and cannot leave P for Q.
Therefore every nonresonant Schur feedback word loses at least one
power: either it contains one of the preceding terms, or its degree
increments not divisible by3 have floor-sum at most s-1. All inverse
character diagonals have fixed modulus 1/sqrt3. No integral or feedback
word has been dropped; these bounds classify every word.

The only p^s term is the direct composition -h(beta_wall). Since

    beta_wall=omega z(1+A z^3)+O(z^5), omega^p=1,

its contribution is -binom(p,s)A^s F. Its leading term is precisely
the scalar in (12), with no angular shift. The remaining words and
the lower powers in binom(p,s) satisfy the indicated remainder bound.
This proves (12) uniformly on each P_M by finite absolute summation.

## 5. The substitution's principal coefficients and their cancellation

Define T_j(p)F=[z^(p+3j)]T(z^p F). For the specific polynomial phi,
Taylor expansion gives the exact finite differential operator

    T_j(p)F=sum_(a+b=j) binom(p,a) u^a v^b partial_theta^b F/b!.
                                                               (13)

Hence, on a fixed finite Fourier space,

    T_j(p)=p^j u^j/j! I+O_(j,M,t)(p^(j-1)), j>=1,
    T_0(p)=I.                                          (14)

Here I indicates multiplication by the printed scalar function, not
evaluation of u at a point. The angular derivatives in (13) have no
factor of p when the angular frequency is held fixed.

For the analytic inverse psi=(theta+Ainv,z(1+Binv)) constructed in
JOINT_NORMALIZATION.md,

    Ainv=-v z^3+O(z^6), Binv=-u z^3+O(z^6).

At gap3j, degree j in p can only arise by selecting j copies of the
first Binv coefficient. A higher Binv coefficient or any angular
Taylor term uses degree without that number of radial selections.
Thus, with Tbar=T^(-1),

    Tbar_j(p)=p^j(-u)^j/j! I+O_(j,M,t)(p^(j-1)),
    Tbar_0(p)=I.                                       (15)

All coefficients of Ainv,Binv at a fixed gap are trigonometric
polynomials independent of p by the inverse recurrence. This justifies
the finite Fourier spaces and derivative estimates in (15).

Using Sigma'=T_P Sigma T_P^(-1), the coefficient at gap3s is exactly

    Sigma'_s(p)=sum_(a+b+c=s, b>=1)
        T_a(p+3b+3c) Sigma_b(p+3c) Tbar_c(p).            (16)

Every factor acts on the output of its right neighbor, including all
theta derivatives. Since s is fixed, their intermediate Fourier spaces
are finite and independent of p. Replacing p+O_s(1) by p in the
leading powers affects only O(p^(s-1)). In the leading coefficient
all three factors are multiplication operators, so (12),(14),(15)
give

    [p^s]Sigma'_s(p)
      =sum_(b=1)^s [-A^b/b!]
          sum_(a+c=s-b) u^a(-u)^c/(a!c!).               (17)

For m=s-b>0 the inner sum is (u-u)^m/m!=0; for m=0 it is1.
Consequently (17) equals -A^s/s! I, exactly as in (12). Derivatives
of u and v enter the lower powers, where the proof has bounded them;
none is assumed zero. This proves

    Sigma'_s(p)=-A^s p^s/s! I+O_(s,M,t)(p^(s-1)).       (18)

Finally apply N. The new output degree is d=p+3(s-1), and

    -gind_d^(-1)=-4p/(i eta kappa zeta)+O_s(1).

Multiplying (18), and using the minus sign in
Tcal'=T(D_z,L)-Bscr', proves (10) with s=h+1. This is an ALL-GAP
proof; no finite-strip extrapolation or mathematical computation is
used.

The argument also shows why angular shearing does not change this
particular principal coefficient: at fixed ell its angular derivatives
have lower radial order. This does not apply on ell proportional to p,
which is the different scale at the origin cancellation.

## 5a. The obstruction persists under higher analytic coordinate corrections

There is a stronger useful scope to the same proof. Replace the specific
polynomial phi by ANY fixed invertible jointly analytic periodic germ

    chi(theta,z)=(theta+sum_(j>=1)v_j(theta)z^(3j),
                  z[1+sum_(j>=1)u_j(theta)z^(3j)]).     (18a)

Both components are tangent to the identity along z=0. The displayed
form is precisely the required commutation with the cubic rotation,
with that identity normalization. Put Tchi h=h composed with chi and
form Echi=Tchi E Tchi^(-1), its complete Schur operator, and its same
normalization N. Then (10) holds UNCHANGED for Bscr_chi at every gap.

Here is the detail needed when the u_j,v_j are not trigonometric
polynomials. The word proof of (12) also writes the remainder as a
finite sum of angular differential operators of finite order. At a
fixed gap, every coefficient and each of its fixed finite number of
theta derivatives is O(p^(s-1)). The integration denominator argument
does not use a bound on an arbitrary frequency to prove these scalar
coefficient estimates; it leaves the finite angular differential word
unapplied. Thus (12) is valid on each fixed smooth F in every fixed
C^k seminorm, with finitely many higher seminorms of F on the right.
For analytic F this also gives a finite Fourier norm after any fixed
positive strip margin, by integrating its Fourier coefficient on a
larger strip. No estimate uniform in s is claimed.

At gap3j the only p^j term of Tchi is u_1^j p^j/j!: all higher u_l,
l>=2, consume at least six degrees per selection; all angular Taylor
terms consume positive degree without a radial power of p. The inverse
has first radial coefficient -u_1, and its principal coefficient is
(-u_1)^j p^j/j!. This holds in the just described smooth seminorms, so
all intermediate derivatives of analytic u_l,v_l are controlled at
each fixed gap. Equations (16)--(18) follow word for word with u=u_1.
In particular higher transverse/angle corrections cannot change the
leading coefficient at ANY gap.

This strengthens the method obstruction: adding more analytic terms to
the same class of coordinate maps cannot produce the raw quadratic
envelope. It does not rule out an analytic phase/transport argument
that estimates complete columns without such an envelope. Cone and
kernel preservation for a general chi additionally require the Fourier
grading of its coefficients; these were proved for the actual phi and
are not asserted for arbitrary functions in (18a).

## 6. Cones, actual kernels, and what the obstruction does not say

For Sigma_b at gap3b, the accepted grading gives frequency shift at
most (b-1)r. For b=1 it is the angular diagonal operator with zero
shift; for b>=2 this follows from the old Bscr_(p+3(b-1),p).
In (16) the two coordinate factors add at most (a+c)r. Thus Bscr'
at gap3h=s-1 shifts by at most hr. H' preserves the full origin cone
as well. The same positive denominators from 652aba(20) therefore
apply to all later cone inversions in the new system:

    T_(q+3j)(ell)>=3kappa^2 delta beta j(q+3j+1), j>=1.

At j=0 the kernel coefficient is retained, never inverted. The
grading proof in JOINT_NORMALIZATION.md preserves both signs at every
later actual origin. Define K'_(j,i)=T_(q+3j)^(-1)
Bscr'_(q+3j,q+3i) only on those cone spaces. Then the exact canonical
column is

    h'^(q,sigma)=H'(I-K')^(-1)e_(q,sigma)
               =T H(I-K)^(-1)e_(q,sigma),
    e_(q,sigma)=z^q exp(i sigma mu(q)theta)/(2i).         (19)

The equality follows by (7)--(9), cone preservation, the identical
origin convention, and accepted formal uniqueness. It retains all
nonresonant components and all intermediate signed Fourier paths.

To refute (11), fix any existing q and either ell=sigma mu(q), and
put p=q+3i with i tending to infinity. The input exp(iell theta)
belongs to that origin's cone at every such p. The whole output norm
dominates its same-frequency coefficient. Taking h=1 already gives a
nonzero p^3 term in (10), incompatible with a fixed multiple of p^2.
Formula (10) gives the obstruction at every gap, not only that test.
A fixed angular strip loss cannot cure this fixed-frequency test.

These test states are cone elements, not claimed to occur independently
inside a compatible canonical column. Full right division by T_p may
pass their contributions to complete earlier residuals and change the
row system. The theorem does NOT refute a quadratic envelope for such
a further, genuinely reduced state, and does NOT lower-bound (19).

Likewise Tcal' cannot itself be a fixed finite-order differential
operator with analytic coefficients: its coefficient at gap3h and
fixed frequency would be a polynomial in p of bounded degree, contrary
to (10). This statement concerns the natural normalized Schur operator;
additional row operations or a full noncommutative logarithm are separate
operations with their own costs.

## 6a. A positive joint-order result on the complete first reduced row

The raw obstruction and the origin cancellation do not exhaust the
effect of the coordinate change. At the FIRST gap, full right reduction
gives a stronger statement on every cone input, not only on the two
origin frequencies. This section proves it internally, preserving the
older residual into which each quotient is passed.

Write Dtheta=partial_theta, mu_p=mu(p),

    X_p=p u+v Dtheta,
    Delta_p=T_(p+3)-T_p=6kappa^2 b(p+3).

From (13), X_p is the exact first off-diagonal coefficient of T.
Using Sigma_1(p)=-gind_p T_p in (16) gives the EXACT first raw row

    Bscr'_(p+3,p)=Bscr_(p+3,p)+T_(p+3)X_p
                  -(gind_p/gind_(p+3))X_(p+3)T_p.     (19a)

This identity includes its full last term; it is not set to zero
on a later amplitude.

Let Rem_p denote right remainder on division by T_p, of angular order
at most one. The accepted complete finite row implies

                 Rem_p Bscr_(p+3,p)=Hcal_p.            (19b)

Here is a precise check of the interface in (19b). In the finite
angular differential algebra, test the first row on symbolic solutions
F''=-mu_p^2 F. The accepted Part A clean response then has first
compatibility zero, and its next compatibility is
T_(p+3)A_(p+3)=Hcal_p F. Both pure coordinates agree with the harmonic
amplitude at these first two resonant degrees by the exact cancellation
in JOINT_NORMALIZATION.md(8). Nonresonant Schur elimination through
the required next row imposes those same nonresonant wall coefficients.
Changing the wall parameter adds at that row only a multiple of the
earlier, zero, residual. The normalizing factor can be checked exactly:
put chi_p=cos(p alpha) and
K_p=chi_p kappa zeta p/[8(p+1)(p+2)], as in accepted Part A(5).
The physical residual is required wall value minus actual wall value.
At degree p+6, the change from t to the straightened plus parameter
has leading factor exp(-i(p+6)alpha)=chi_p. Since
chi_(p+3)=eta chi_p, the actual wall trace is multiplied by

    -chi_p K_(p+3)=-gind_(p+3)/(2i).

Consequently the physical next equation
T_(p+3)A_(p+3)-Hcal_p F and the Schur next equation
T_(p+3)A_(p+3)-Bscr_(p+3,p)F have EXACTLY the same factor.
This proves Bscr_(p+3,p)F=Hcal_p F under the symbolic test, with no
unidentified scalar or sign. If the right remainder of their difference
is a0(theta)+a1(theta)Dtheta, evaluation on exp(+i mu_p theta) and
exp(-i mu_p theta) gives a0+/-i mu_p a1=0.
Since mu_p>0, both coefficients vanish. This is polynomial right
division, not the assertion of a new periodic origin. Equivalently,
one may test smooth periodic functions having either indicated local
jet near an arbitrary angle; all finite operators involved are local.

Apply right division to (19a). Commuting T_(p+3) past X_p, and keeping
the quotient on the full earlier row, yields the first fully reduced
coefficient

    R1_p=Hcal_p+Rem_p([L,X_p]+Delta_p X_p)
        =a_p(theta)+b_p(theta)Dtheta,                  (19c)

where the coefficients are explicitly

    a_p=f_p+c_p kappa^2 g''-gamma_p(k^2+lambda_p)g
        +kappa^2[p u''-2mu_p^2 v'+6b p(p+3)u],
    b_p=2c_p kappa^2 g'
        +kappa^2[2p u'+v''+6b(p+3)v].                 (19d)

Indeed [Dtheta^2,p u]=p(u''+2u'Dtheta) and
[Dtheta^2,v Dtheta]=v''Dtheta+2v'Dtheta^2. Right division replaces
Dtheta^2 by -mu_p^2 in the REMAINDER and retains its full quotient.
This verifies every angular chain derivative in (19d).

Equations JOINT_NORMALIZATION.md(5),(7) are equivalent to the TWO real
identities

    b[C0+8g/(kappa eta zeta)+6u-2v']=0,
    4g'/(kappa eta zeta)+2u'+6b v=0.                   (19e)

The first cancels the entire p^2 coefficient of a_p. The second
cancels the entire p coefficient of b_p, before any input frequency
is substituted. To bound what remains, use the exact rational identities

    c_p-2p/(kappa eta zeta)=2p/[kappa eta zeta(p+3)],
    gamma_p-8/(kappa eta zeta)
             =-24/[kappa eta zeta(p+1)(p+3)],
    mu_p^2-bp^2=3bp+2b+1/4,
    f_p-bkappa^2 C0 p^2=O(p).                         (19f)

The last assertion follows from the COMPLETE printed rational f_p;
its quotient by p+1 is continuous and bounded on p>=3, including its
finite limit at infinity. With fixed parameters and strip t, (19d)--(19f)
give constants C_a(t),C_b(t), independent of p, such that

    ||a_p||_t<=C_a(t)(p+1), ||b_p||_t<=C_b(t).

Since ||Dtheta F||_t<=mu(p)||F||_t<=M_b(p+1)||F||_t on
|ell|<=mu(p), M_b=sqrt(5b/4+1/64), we obtain the full cone estimate

    ||R1_p F||_(t,center)<=C1(t)(p+1)||F||_(t,center).   (19g)

The multiplication coefficients have shifts 0,+r,-r, so the same
constant works in the centered norm of any origin. This is genuinely
linear, rather than quadratic, growth for the complete first reduced
row, with both angular derivatives and the full background retained.

For clarity about compatibility, write the full right division

    Bscr'_(p+3,p)=Q_p T_p+R1_p.

In the equation for a'_(p+3), replace Q_p T_p a'_p by Q_p times
the ENTIRE earlier row for a'_p, including its normalized forcing.
These terms enter strictly earlier columns and that transformed forcing.
They are not discarded. Descending right division at every finite row
therefore gives a matrix identity

    Tcal'=(I-Z') [diag(T_p)-Bred'],
    Bred'_(p+3,p)=R1_p,                                (19h)

for its actual strictly lower quotient matrix Z'. No analytic bound
for Z' or the other rows Bred' is asserted. Formula (19h) is precisely
the accepted complete finite row-operation algorithm, applied to the
new, fully specified operator; it retains all sources and all kernels.

One transparent consequence is limited to the first-neighbor path.
For an origin q, p=q+3i, divide (19g) by the accepted cone gap at
degree p+3. With c1=C1/(3kappa^2 delta beta),

    ||T_(p+3)^(-1)R1_p||<=c1/(i+1).                   (19i)

Thus the positive path sum retaining only this strip is at most
sum_j c1^j rho^(3j)/j!=exp(c1 rho^3), independent of q. This improves
the former first-strip exponential-in-q cost, but still omits every
longer gap and does not establish (20). No bound for a reduced amplitude
is substituted for the complete h' in that target.

## 7. Exact analytic target and already-paid field reconstruction

The fixed-loss bounds (14),(15) in JOINT_NORMALIZATION.md imply that
the following estimate for the COMPLETE new columns is equivalent,
up to fixed positive radius/strip losses, to accepted criterion(21):

    sum_(d=q)^N s0^d ||[H'(I-K')^(-1)e_(q,sigma)]_d||_(tau')
        <=C R^q exp(tau mu(q)),                        (20)

with fixed s0,R>0 and tau>=tau'>=0, uniformly over all existing q,
both signs and finite cutoffs. Signed sums are taken before the norm.
Kernel input weights and values are unchanged. Finite-array operator
norm equality follows by testing individual columns and the triangle
inequality, including all origins that actually exist.

If (20) holds, first use the proved inverse T^(-1) with one fixed loss
to bound h. At zero output strip, use its band to obtain a small
positive strip as explicitly proved in (15); no negative width occurs.
Then use the ALREADY ACCEPTED 652aba first-wall estimate

    ||S h||_(rho,t)<=exp(D_rho+c_b t)
         ||h||_(3rho exp(chi_rho+beta t),0),

choosing rho so the input radius fits the available one. This gives
W=S T^(-1)h' with both axes and every mixed PDE coefficient included.
Next set V(theta,z,w)=W(theta,Psi_+(z),Psi_-(w)) and use the accepted
inverse-coordinate estimate. Finally the original physical field is

    U_phys(theta,X,Y)=(1-kappa X)^(-1/2)
           W(theta,Psi_+(X+iY),Psi_-(X-iY)).             (21)

On a sufficiently small transverse radius the last multiplier has
finite coefficient norm, bounded by (1-kappa s)^(-1/2). All losses
are chosen once, independently of origin, sign and cutoff.

Thus there is no second unpaid first-wall or second-axis synthesis
step after (20). What remains unpaid is (20) itself, then an actual
relation/propagation/source consumer and the general-geometry extension.

## 8. Result of the proposed normalization test

The joint map is a valid fixed-loss analytic change of the complete
axis problem. It simultaneously removes the two leading first-gap
origin terms. However its natural full Schur rows retain the same
nonzero p^(h+2) principal coefficient at EVERY gap. Coordinate conjugacy
alone therefore cannot establish the suggested quadratic row-envelope
strategy. A useful continuation must perform a genuine compatible
all-order reorganization, not assume the displayed new raw rows are
already of order two.

No claim about convergence or divergence of a canonical column, no
new seed, and no general X/CB/SC theorem follows. The present complete
derivation is unverified until an authorized whole native review accepts
it. Its all-gap obstruction is a method result within the exact model.

## intuition
A single analytic angle/transverse substitution normalizes the first compatible response for both angular signs while preserving the complete forced Schur problem. Its fixed-frequency raw all-gap leading coefficients are coordinate invariants, but the first fully right-reduced row improves to linear cone growth. The complete signed canonical-column estimate remains explicitly unpaid.
