# F1 continuation02 — one complete nonselfconjugate character

AUTHOR-UNVERIFIED working derivation. No native submission, descendants,
or physical construction. Same Stage08 and quota continuation; all earlier
F1 bodies are preserved. This file is the single principal mathematical body.

## 1. Exact telescoping identity comes first

Use the exact cosine geometry and strict-slope hypotheses of accepted
24e75b775030b033 and c3b12ad171482057. Write

    P=Delta_perp+a(X)partial_theta^2+c(X),
    a=kappa^2/(1-kappa X)^2, c=k^2+a/4,
    f_1=a_1 t^4, f_2=a_2 t^4+g(theta)t^5,
    g=epsilon cos(r theta).

Let Z be an EXISTING analytic solution of PZ=0 with both full zero walls,
in character j: Z(theta+2pi/r)=exp(2pi i j/r)Z(theta), 2j!=0 mod r.
Its character contains every Fourier index ell=j+r h, h in Z; no sign
projection is made. This is a local component of an existing field, not
a separately illuminated obstacle field.

On the designated common-fluid sector let delta=s_2 sign(t_2), where
s_2 is its second-wall outward orientation, and put Q=w_2.grad_perp Z
on that wall and beta=1+f_(2,t)^2+a f_(2,theta)^2. For 0<lambda<rho,
both cuts inside the same analytic collar, define

    H(rho)=integral_(wall2 below rho) (g')^2 |t|^5 beta |Q|^2,
    B_f(lambda,rho)=integral_(sector annulus)
                            a[2f'|Z_theta|^2-f'''|Z|^2/2],
    M_f(rho)=rho integral_(complete cut)
                  [2f Re(conj(Z_theta)Z_rho)
                                  +f' Re(conj(Z)Z_rho)].

For f=-g' the COMPLETE telescope is

    H(rho)-H(lambda)
      =delta [B_f(lambda,rho)-M_f(rho)+M_f(lambda)].       (2.1)

All angular integrations here are over 0<=theta<=2pi. The same equation
holds over a single character period 2pi/r, with every term divided by r.
Quasiperiodicity cancels the angular caps because every product is
Hermitian. Both full walls and both radial cuts have been retained.

Proof: apply Green's identity to Z and D_f Z=f Z_theta+f'Z/2,
take the real part, and use the full commutator

    P D_f Z=a(2f'Z_theta theta+2f''Z_theta+f'''Z/2).

Integrating its f'' terms in theta gives B_f. The zero-wall trace of
D_f Z is -f f_(i,theta)Q_i, and the true conormal of Z is s_i beta_i Q_i.
The first wall has f_(1,theta)=0. The second wall with f=-g' gives
delta times the positive density defining H. At a radial cut the
theta integration converts the raw Green flux to M_f; its moving-end
terms vanish because Z=0 at both actual endpoints. The inner cut has
the opposite orientation. This proves (2.1), without a source deletion.

As lambda tends to zero, H(lambda) and M_f(lambda) tend to zero by the
positive actual vanishing order. Hence H=delta(B_f-M_f), but neither
B_f nor M_f has been set to zero.

## 2. Complete character phase determinant

Let u=Re Z, v=Im Z and G_ab=integral (g')^2|t|^5 beta Q_(u_a)Q_(u_b).
The geometry, integration domain and weight are invariant under T:
theta->theta+2pi/r. Since Q transforms by the same character,

    integral (g')^2|t|^5 beta Q^2
      =exp(4pi i j/r) integral (g')^2|t|^5 beta Q^2=0.

Therefore the ENTIRE matrix, not just its leading row, satisfies

    G(rho)=H(rho) I_2/2,       det G(rho)=H(rho)^2/4.       (2.2)

Strict positivity of H for nonzero existing Z follows from the zero
Dirichlet trace and analytic Cauchy uniqueness on any open wall piece
where g'!=0. Formula (2.1) thus pays the full nonzero character determinant.
It does not yet exclude Z. The coupled row and residual analysis follows.

## 3. The whole recurrence and an analytic norm retaining both signs

Here are the actual, ungraded equations. They will not be replaced by the
principal subsystem introduced below. Put z=X+iY, w=X-iY and

    I_d(z^a w^b)=z^(a+1)w^(b+1)/[4(a+1)(b+1)],
    P_d=I_d[-k^2 Z_(d-2)
           -sum_(h>=0)(h+1)kappa^h X^h L Z_(d-2-h)],
    L=kappa^2(partial_theta^2+1/4),
    b_(i,d)=-[t^d]sum_(e<d)Z_e(theta,t v_i+f_i w_i),
    c_d=b_(1,d)-P_d(v_1).

Indices below the actual first degree are zero. Every displayed sum at a
fixed d is finite. If sin(d alpha)!=0, the ENTIRE row is

    Z_d=P_d+c_d C_d+
      [b_(2,d)-P_d(v_2)-c_d cos(d alpha)]H_d/sin(d alpha). (2.3)

For l in 3N its harmonic amplitude A_l is instead fixed by

    K_l kappa^2(partial_theta^2+mu(l)^2)A_l=-R_l^0,
    K_l=cos(l alpha)kappa zeta l/[8(l+1)(l+2)].           (2.4)

R_l^0 is the COMPLETE degree-l+3 compatibility calculated by (2.3) with
the current A_l set to zero, all lower actual coefficients unchanged.
In particular K_l~1/l has NOT been absorbed into an O(1) constant.
For every ell congruent to j modulo r,

    A_(l,ell)=-R_(l,ell)^0/[K_l kappa^2(mu(l)^2-ell^2)]   (2.5)

off the kernel. At ell=+/-mu(l), if integral and in this character,
R_(l,ell)^0=0 is retained and A_(l,ell)=c_(l,+/-) is retained.
Both signs at every later admissible origin remain in the full field.
No R_l^0 is a freely supplied source.

Use the coefficient norm on an actual smaller analytic domain

    ||Z||_(R,tau)=sum_(d,a+b=d,ell) |Z_(a,b,ell)|R^d exp(tau|ell|).

Let P_+ and P_- retain respectively ell>0 and ell<0. There is no ell=0
in this nonselfconjugate character. They are norm-one projections; P,
the first wall and the first-wall reconstruction commute with them.
The second wall does not. If h is the actual first-axis data, its exact
analytic wall equations are the two coupled rows

    B_(++)h_+ +B_(+-)h_-=0,
    B_(-+)h_+ +B_(--)h_-=0,
    B_(ab)=P_a Bwall P_b.                                (2.6)

All Taylor degrees are retained in the output of (2.6). Bwall is the
bounded full reconstruction-and-wall map in 24e75b775030b033. Equations
(2.3)–(2.6) are two presentations of the SAME existing field equations;
neither asserts an inverse bound for a diagonal block.

An explicit complete analytic estimate for the off-diagonal wall terms
is possible. At the unperturbed second wall gamma_0=t v_2+a_2t^4w_2,

    Bwall h=sum_(a>=0) g(theta)^a T_a Z,
    T_a Z=t^(5a)/a! (partial_(w_2)^a Z)(theta,gamma_0).    (2.7)

Each T_a preserves Fourier frequency. With gamma=epsilon/2,

    (g^a)hat_( (a-2b)r )=gamma^a binom(a,b), 0<=b<=a.    (2.8)

Thus (2.7)–(2.8) are the full signed convolution, not a one-sided path
recurrence. They include every repeated quintic and quartic wall word.
Let T=s+|a_2|s^4<R, Delta=R-T, E_tau=|epsilon|exp(r tau), and
chi=E_tau s^5/Delta<1. A monomial of total degree d gives

    binom(d,a)T^(d-a)Delta^a <= (T+Delta)^d <= R^d,

so ||T_a Z||_(s,tau)<= (s^5/Delta)^a||Z||_(R,tau).
Consequently, for an input with positive frequencies ell>=M>0,

    ||P_- Bwall h_+||_(s,tau)
       <=chi^ceil(M/r)/(1-chi) ||Z_+||_(R,tau).           (2.9)

For a single frequency ell>0 not divisible by r the first possible
negative output is at a=floor(ell/r)+1 and ell-ar; its coefficient is
exactly gamma^a T_a Z_ell. The analogous negative-to-positive formula
holds with signs reversed. This is a bound for the actual wall residual,
not a bound for Z_-. Kernel inversion of (2.6) remains unpaid.

## 4. Both signed edges, before isolating them in the actual field

Fix an existing origin q, m=mu(q), and its normalized positive FORMAL
column solely as a coefficient device from c3b12ad171482057. Set

    p_j=q+3j, nu_j^s=m+s j r, s in {+1,-1},
    tau_j^s=k^2+kappa^2(1/4-(nu_j^s)^2),
    t_j^s=kappa^2(mu(p_j)^2-(nu_j^s)^2).

The full coefficient extraction on either extreme edge gives

    [Z_(p_j)]_(nu_j^s)=u_j^s H_(p_j),
    [Z_(p_j+1)]_(nu_j^s)=B_j^s H_(p_j+1),
    [Z_(p_j+2)]_(nu_j^s)=
      -tau_j^s u_j^s (X^2+Y^2)H_(p_j)/[4(p_j+1)]
                                      +C_j^s H_(p_j+2),
    B_j^s=-eta(p_j-3)gamma u_(j-1)^s/zeta,
    C_j^s=(p_j-2)(p_j-6)gamma^2 u_(j-2)^s/(2zeta^2).     (2.10)

With u_0^s=1 and negative indices zero, its complete compatibility is

    t_j^s u_j^s=F_j^s u_(j-1)^s+G_j u_(j-3)^s,          (2.11)
    F_j^s=2eta gamma(p-3)(p+1)/[kappa zeta p(p-2)]
                    [(p-2)tau_j^s-(p+2)tau_(j-1)^s],
    G_j=-40eta gamma^3(p-9)(p+1)(p+2)/(kappa zeta p),
    p=p_j.

The s=+1 formulas are the exact signed calculation in accepted X25 §7.
The s=-1 extraction is obtained by selecting the opposite cosine factor
at EACH extreme step; theta derivatives then use nu_j^-=m-jr. The same
degree counting proves exhaustiveness: any nonextreme choice loses two
shift units, and cannot reach that extreme. The three cubic wall words
still cancel to -5 after division by eta cos(p alpha)gamma^3(p-9),
not to zero. Thus no unsigned estimate is being substituted in (2.11).

In particular

    t_j^s/kappa^2
      =j[3b(2q+3)-2s m r+(9b-r^2)j]>0,                  (2.12)

and t_j^s>=3kappa^2 delta_slope j mu(p_j). Every denominator in (2.11)
comes from the true K_(p_j) in (2.4). No resonance kernel is divided.

## 5. An isolated, compulsory opposite-sign packet of the ACTUAL field

Now q is the least occupied origin of Z. Conjugate this LOCAL character
if necessary to write its leading row c exp(i m theta)H_q, c!=0, m>0.
This does not introduce a physical reflected or conjugate exterior field.
Since 2j!=0 mod r, m is not divisible by r and only this one leading sign
is in the character. Write

    J=floor(m/r)+1, a=Jr-m in (0,r), p=q+3J.             (2.13)

The strict slope implies m>r, so J>=2. For each d in {p,p+1,p+2},
the Fourier coefficient at -a is EXACTLY c times the s=-1 packet (2.10).
This includes all later origins, rather than assuming them absent.

Proof of isolation. A later origin has degree q+3t, t>=1, and carrier
m_t=mu(q+3t)>m+rt. Its positive cone at any of these three degrees has
lower endpoint m_t-r(J-t)>-a+2rt>-a. Its negative cone has upper endpoint
-m_t+r(J-t)<a-2rt<-a, since a<r. Neither sign can contribute at -a.
Origins later than d have not yet entered. Earlier origins than q are
zero by the actual first order. The opposite sign at q belongs to the
other character and is absent. The remaining coefficient of the same
q column is exactly its lower edge. This proves the claim using the
FULL formal classification of the already analytic field.

The three packet coefficients cannot all vanish. For j>=3, G_j!=0.
Three consecutive zeros in u_j^- propagated backward by (2.11) would
give u_0^-=0. Since B_J^- is a nonzero multiple of u_(J-1)^- and C_J^-
is a nonzero multiple of u_(J-2)^-, all three rows vanishing would give
such a triple (for J=2 it would directly include u_0^-=1).
The mixed polynomial (X^2+Y^2)H_p has no pure z^(p+2) or w^(p+2)
coefficient, so it cannot cancel C_J^-H_(p+2).

Thus EVERY nonzero existing nonselfconjugate character contains BOTH
Fourier signs. This is the first sign crossing of its initial carrier;
a later negative origin may have introduced other negative frequencies
earlier, which are retained. The statement is not that all negative
coefficients first occur at p.

For the particularly short crossing r<m<2r, J=2 and the unavoidable
pure H_(q+8) coefficient at frequency m-2r is

    c q(q+4)gamma^2/(2zeta^2).                           (2.14)

It stays nonzero even when the resonant u_2^- coefficient and the
intervening u_1^- coefficient both vanish. No later kernel can cancel it.

This compulsory sign coupling is compatible with (2.1)–(2.2). It
refutes a positive-Fourier-only simplification for this actual character;
it does not refute existence of the full character or the physical pair.

## 6. Quantitative bounds for that first signed residual

The following constants are deliberately generous and explicit. Put

    B_b=sqrt(b+1/4), M_v=max(5B_b/3,r),
    Q_*=k^2+kappa^2(1/4+M_v^2),
    D_*=3kappa^2 delta_slope sqrt(b),
    C_F(E)=4E/[kappa zeta]
                    [3kappa^2(r^2+2rM_v)+4Q_*],
    C_G(E)=640E^3/[kappa zeta],
    C_0(E)=[C_F(E)+C_G(E)]/D_*, B(E)=2[C_0(E)+1].

For S=q+j, p=q+3j, one has |nu_j^s|<=M_v S and
t_j^s>=D_*j S. Write the numerator bracket in F_j as

    (p-2)tau_j-(p+2)tau_(j-1)
       =-4tau_(j-1)-kappa^2(p-2)(2s r nu_(j-1)+r^2).

Its absolute value is at most
[3kappa^2(r^2+2rM_v)+4Q_*]S^2. The rational prefactor has absolute
value at most 4|gamma|/(kappa zeta). Also |G_j|<=C_G(|gamma|)S^2
when j>=3; earlier G_j multiply zero negative-index entries. Thus

    |u_j^s|<=C_0(|gamma|)(1+q/j)
                          (|u_(j-1)^s|+|u_(j-3)^s|),
    |u_j^s|<=B(|gamma|)^j binom(q+j,j).                  (2.15)

The second line follows by induction: multiplication by (1+q/j)
converts binom(q+j-1,j-1) exactly to binom(q+j,j), and the j-3 term
has two further factors >=1 available. The choice of B makes
C_0(B^-1+B^-3)<1. This estimates the SIGNED recurrence only after its
complete cancellations; it does not estimate its original unsigned paths.

There is a lower bound as well. For j>=3, p>=12 and
(p-9)/p>=1/4, so

    |G_j|>=10|gamma|^3 S^2/(kappa zeta),
    t_j^s<=16kappa^2 B_b^2 S^2.

Define

    L_*=max(1, kappa zeta[16kappa^2B_b^2+C_F(|gamma|)]
                                                   /(10|gamma|^3)).

Let M_j=max(|u_j^-|,|u_(j-1)^-|,|u_(j-2)^-|). Solving (2.11)
backward gives M_(j-1)<=L_*M_j. Since M_2>=|u_0^-|=1,

    M_J>=L_*^(-(J-2)).                                  (2.16)

Set b_J=(p-3)|gamma|/zeta and
c_J=(p-2)(p-6)|gamma|^2/(2zeta^2). The pure z and w coefficients
of the isolated packet give the ACTUAL full negative-part estimate

    ||P_-Z||_(rho,tau)
      >= |c| rho^p exp(tau a) min(1,b_J rho,c_J rho^2)
                                            L_*^(-(J-2)). (2.17)

Only three actual degrees were used on the right; all other negative
coefficients are still on the left. If Delta_q=m|c|^2 is the first
real-phase Wronskian defect, the square of (2.17) has |c|^2=Delta_q/m.
This is a quantitative compulsory residual in terms of that defect.

The same three pure-coefficient contributions have the upper bound

    |c|rho^p exp(tau a)
       [E_J+b_J rho E_(J-1)+c_J rho^2 E_(J-2)],
    E_j=B(|gamma|)^j binom(q+j,j).                       (2.18)

The possible mixed QH_p term at degree p+2 additionally costs at most
|c|rho^(p+2)exp(tau a)|tau_J^-| E_J/[4(p+1)]. These estimates are
finite, nonzero, and compatible with analytic growth. They do not
produce convergence exclusion: the forced sign change is quantitatively
paid by the true no-free-source row, not by an impossible sign.

To connect Delta_q to the requested Gram detector, its exact leading term is

    H(rho)=pi epsilon^2 r^2 q^2 Delta_q/[m(2q+4)]
                                      rho^(2q+4)+O(rho^(2q+6)),
    det G(rho)=H(rho)^2/4.                                (2.18a)

This follows from Q=q cos(q alpha)c exp(i m theta)t^(q-1)+O(t^(q+1)),
beta=1+O(t^6), and integral_0^(2pi)(g')^2=pi epsilon^2r^2.
The remainder is for this actual field on a fixed smaller domain. The
whole cut in (2.1) pays that coefficient; the sign split supplies no
contradictory zero boundary value for it.

## 7. A convergent whole-frequency principal cosine subsystem

The two extreme edges have a useful extension retaining ALL intermediate
Fourier signs. This is a graded part of the full recurrence, not a
replacement for it. Introduce a FORMAL scalar lambda in g->lambda g in
the normalized q column. At each fixed Taylor degree the coefficients
are polynomials in lambda, because (2.3)–(2.5) only divide the
lambda-independent separated multipliers. This is bookkeeping; no
physical family or analytic dependence of an actual field on epsilon
is assumed. Actual seed coefficients remain fixed numbers.

At degrees p_j+s, s=0,1,2, the polynomial degree in lambda is at most j.
Let scriptA_j be the coefficient of lambda^j in the harmonic amplitude
at p_j, with scriptA_0=exp(i m theta). Then the FULL maximal-grade rows
are exactly

    scriptV_(p_j)=scriptA_j H_(p_j),
    scriptV_(p_j+1)=scriptB_j H_(p_j+1),
    scriptV_(p_j+2)=-(k^2+L)scriptA_j (X^2+Y^2)H_(p_j)
                         /[4(p_j+1)]+scriptC_j H_(p_j+2),
    scriptB_j=-eta(p_j-3)g scriptA_(j-1)/zeta,
    scriptC_j=(p_j-2)(p_j-6)g^2 scriptA_(j-2)/(2zeta^2).  (2.19)

For j>=1 their entire signed angular recurrence is

    T_p scriptA_j = a_p[(p-2)(k^2+L)(g scriptA_(j-1))
                         -(p+2)g(k^2+L)scriptA_(j-1)]
                                      +b_p g^3 scriptA_(j-3),
    a_p=2eta(p-3)(p+1)/[kappa zeta p(p-2)],
    b_p=-40eta(p-9)(p+1)(p+2)/[kappa zeta p].            (2.20)

All negative j indices are zero. In particular the first bracket is

    (p-2)[L,g]scriptA_(j-1)-4g(k^2+L)scriptA_(j-1),
    [L,g]=kappa^2(g''+2g'partial_theta).                  (2.21)

Every derivative is taken before multiplication/substitution, as in the
full problem. Omitting the commutator changes (2.20).

Here is a derivation of completeness beyond just the two edges. At
degree q+3j+s the highest lambda degree is j. Transverse PDE inversion
preserves that grading. At s=0 only the harmonic coefficient can have
degree j. At s=1 the only new degree-j wall term is one quintic factor
applied to scriptA_(j-1). At s=2 the PDE uses scriptA_j and the wall
uses one quintic factor on scriptB_(j-1); the possible double quintic
derivative of H_(p-6) is zero on the second tangent ray. At the degree
p+3 compatibility the only degree-j sources are the constant potential
on scriptB_j, the first curvature coefficient on scriptA_j, the one
quartic displacement of scriptA_j, and respectively one, two and three
quintic displacements of the three preceding states in (2.19).
The linear-in-g terms produce the first bracket of (2.20). The three
cubic terms, BEFORE any Fourier splitting, have common factor
eta cos(p alpha)(p-9)g^3 scriptA_(j-3) and polynomial bracket

    -(p-1)(p-5)/3 +(p-5)(p-6)/2 -(p-10)(p-11)/6 = -5.

Division by the exact K_p yields b_p. This proves (2.20) for the
entire trigonometric polynomial, including all backward cosine choices.
Its support is {m+(j-2h)r:0<=h<=j}. The strict slope keeps that entire
set away from both actual periodic kernels of T_p.

For clarity, the grading bound is an induction independent of a Fourier
support estimate. A displaced degree q+3i+s state using A quintic and B
quartic factors has degree q+3i+s+4A+3B and at most i+A powers of lambda.
To reach grade j at the degree q+3j+3 compatibility requires
s+A+3B=3 when the input has maximal grade; an input of deficit h>=1
instead requires 3h+s+A+3B=3. No genuinely displaced term can satisfy
the latter. These equations give exactly the source list used above.
The undetermined harmonic term at the current tangent-ray evaluation
vanishes on both rays and is not an omitted source.

For a centered strip norm ||A||_(tau,m)=sum |Ahat_ell|exp(tau|ell-m|)
put U_j=||scriptA_j||_(tau,m). Multiplication by g costs at most E_tau,
and (2.21) gives exactly the C_F(E_tau) estimate used in §6. Therefore

    U_j<=B(E_tau)^j binom(q+j,j),
    sum_(j>=0)U_j rho^(3j)
       <=[1-B(E_tau)rho^3]^(-(q+1))                     (2.22)

whenever x=B(E_tau)rho^3<1. This is an ALL-j analytic majorant for the
entire signed maximal-cosine-grade recurrence, not merely a fixed-gap
or fixed-frequency asymptotic.

It also includes its two intervening rows. Let scriptV_q^top be the sum
of all rows in (2.19). Using ||H_d||=||(X^2+Y^2)H_d||=1 in the
z,w coefficient norm, differentiating the binomial generating series
to sum the factors p and p^2 gives the explicit bound

    ||scriptV_q^top||_(rho,tau)
      <= C_(rho,tau) exp(tau m) rho^q (q+2)^2/(1-x)^(q+3),
    C_(rho,tau)=1+Q_*rho^2/2+4E_tau rho^4/zeta
                                  +45E_tau^2 rho^8/(2zeta^2). (2.23)

For example the B rows sum q+3j factors by x partial_x, the mixed
rows sum q+j, and the C rows use
sum(q+j+2)^2 binom(q+j,j)x^j<=5(q+2)^2/(1-x)^(q+3).
These bounds explain the constants in (2.23).

Every later origin is retained in the principal sum as well. The
accepted actual coefficient identification gives

    S_seed(R,tau)=sum_(q,sigma)|c_(q,sigma)|R^q exp(tau mu(q))
                                           <=||Z||_(R,tau). (2.24)

Only signs whose characters equal j occur, but both positive and negative
carriers are permitted at different q. For rho small enough that
theta_*=rho/[R(1-x)]<1, (2.23) bounds their FULL principal sum by

    C_(rho,tau)/(1-x)^3
      sup_(q>=3)[(q+2)^2 theta_*^q] S_seed(R,tau)<infinity. (2.25)

The series in (2.25) is a convergent analytic part extracted from all
actual coefficients. It is not asserted to solve the original PDE and
both walls by itself. The omitted lower cosine grades, already present
when g=0, constitute the explicit remainder addressed next.

## 8. The FIRST omitted correlated source, with its exact sign and size

Let q,c,m be the actual leading data, put lambda_q=-kappa^2 b(q+1)(q+2)
and J_q=k^2+lambda_q. Define the fixed homogeneous polynomial

    P3=-kappa lambda_q[(X^2+Y^2)H_(q+1)/[4(q+2)]
                     +(X^2+Y^2)^2 H_(q-1)/[8(q+1)]]
                                                   -q a_1 C_(q+3).

The accepted complete first block gives, at the very next harmonic
degree, the exact difference between the actual state and (2.19):

    Z_(q+3)-c scriptV_(q+3)^top
       =c exp(i m theta)[P3+beta_0 H_(q+3)]
          +sum_(sigma mu(q+3)=j mod r)
                  c_(q+3,sigma)exp(i sigma mu(q+3)theta)H_(q+3). (2.26)

The sum is present only if q+3 is an existing origin. Nothing about
analyticity forces these actual seed coefficients to vanish.

Here beta_0 is the complete SAME-CARRIER background coefficient; the
exact-cosine walls have no sixth or seventh Taylor coefficient. Substituting
a_2=eta a_1-kappa^3 zeta b/8 into the background in accepted 918659 gives

    beta_0=-q/[48eta zeta(q+3)^2]
       {24a_1(5q^2+30q+37)
        +eta zeta kappa^3[(1-b)q^2+(6-18b)q
                              -(7+29b)-3(k/kappa)^2]}.       (2.27)

This is not a free source or a new hypothesis. For a direct check, the
complete old background residual simplifies to

    R0=kappa^3 b q/[64(q+4)(q+5)]
       {24a_1(5q^2+30q+37)
        +eta zeta kappa^3[(1-b)q^2+(6-18b)q
                              -(7+29b)-3(k/kappa)^2]},
    F0=-8(q+4)(q+5)R0/[eta kappa zeta(q+3)],
    beta_0=F0/[6kappa^2 b(q+3)].                          (2.28)

In particular, after P3 and ALL intervening actual PDE/wall rows have
been restored, keeping only the cosine part of A_(q+3) leaves the
signed degree-q+6 compatibility residual

    -K_(q+3) F0 c exp(i m theta).                         (2.29)

The first error of treating the principal graded system as the whole
one is precisely (2.26)/(2.29), not an unspecified analytic tail.
The factor K_(q+3) remains its true signed O(1/q) factor.

There is a uniform-in-q estimate for this forced first remainder. Put

    C_bg=5|a_1|/(2zeta)
       +kappa^3/48[|1-b|+b+(16+20b+3(k/kappa)^2)/36],
    C_rem=|a_1|+13kappa^3 b/24+C_bg.

Then |beta_0|<=q C_bg, ||P3||<=q[|a_1|+13kappa^3b/24], and

    ||c exp(i m theta)(P3+beta_0 H_(q+3))||_(rho,tau)
       <=q C_rem rho^(q+3)exp(tau m) sqrt(Delta_q/m).     (2.30)

Indeed (5q^2+30q+37)/(q+3)^2<=5,
q/(q+3)^2<=1/12 and 1/(q+3)^2<=1/36 for q>=3. Also
the second polynomial divided by (q+3)^2 equals
(1-b)-(12bq+16+20b+3(k/kappa)^2)/(q+3)^2. These yield (2.30).
The extra later-origin term in (2.26) costs exactly its actual seed
norm at this degree and is not included in the right side of (2.30).

The complete uncorrected wall row (2.29) itself has the bound

    ||-K_(q+3)F0 c exp(i m theta)t^(q+6)||_(rho,tau)
      <=(3/4)kappa^3 zeta b q C_bg rho^(q+6)
                                      exp(tau m)sqrt(Delta_q/m). (2.31)

Indeed |K_l|6kappa^2 b l=(3/4)kappa^3 zeta b
l^2/[(l+1)(l+2)] for l=q+3. This explicitly keeps the 1/l
normalization rather than hiding it in the source estimate.

The signed coefficient beta_0 can vanish for special fixed parameters;
no claim of universal nonvanishing is made. Even then P3 and the full
subsequent lower-grade residuals must be restored through (2.3)–(2.5).
A fixed-gap asymptotic or the estimate of this one remainder is not a
bound for their iterated response.

## 9. Current boundary and concrete next input

The full character equations force a quantitative opposite-sign packet,
and their entire maximal-cosine-grade part has the convergent majorant
(2.22)–(2.25). This is a real signed gain over a factorial path majorant
for that precisely identified part. It proves neither convergence of a
canonical full column nor a bound for the full analytic kernel in terms
of its first phase defect. All such claims would have to control the
remainder whose first coefficient and complete row source are (2.26)–(2.29),
as well as EVERY later occupied seed.

FIRST UNPAID IMPLICATION: the actual no-free-source system (2.3)–(2.6),
with the complete lower-grade residual retained, gives an all-degree
analytic remainder bound relative to Delta_q (or an original-source
constraint contradicting the compulsory packet). The leading Gram
determinant and the first signed coupling do not pay this implication.
In fact (2.1) continues to pay det G=H^2/4 through its full cut term.

CONCRETE UNUSED NEXT INPUT: extract the cosine-grade j-1 coefficient
at every p_j from the exact formulas (2.3)–(2.5), starting from the
explicit P3 and beta_0 in (2.26). This next coupled inhomogeneous system
must keep [L,g] acting on the already forced lower state, the full
background source (2.29), and the later-origin kernel coordinates.
Determine whether its analytic bound has the same binomial growth as
(2.22) or a genuine larger term. This is a specific next graded recurrence,
not a request to repeat the maximal-grade identity or an arbitrary-source
inverse. The physical consumer still must use the complete original
unit-plane plus outgoing source; a local character projection is not a
global scattering symmetry of the original obstacles.

General N/X/CB/SC remain OPEN. All new deductions in this file are
author-unverified until an actual native acceptance; no submission has
been made and the pending max2/34 packet has not been touched.
