started_at_utc: 2026-10-11T13:36:44.004578+00:00
command: /home/ddd/.local/bin/codex exec --model gpt-6-astra --config 'model_reasoning_effort="max"' -C /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier --skip-git-repo-check -c 'mcp_servers.pharos={command="python3",args=["-m","pharos.gateway"],env={PHAROS_ROLE="verifier"}}' --dangerously-bypass-approvals-and-sandbox -

OpenAI Codex v0.155.0
--------
workdir: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
model: gpt-6-astra
provider: openai
approval: never
sandbox: danger-full-access
reasoning effort: max
reasoning summaries: none
session id: 01a12b2e-1dde-74d2-b835-05bcd459aa51
--------
user
Run_id: 20261011T133644Z_fd42d244b739. Statement: # Analytic first-wall reduction and the complete second-wall operator

Let k,kappa>0, alpha in {pi/3,2pi/3}, eta=cos(3alpha),
zeta=sin(alpha), and theta in T=R/(2pi Z). Let a,a2,epsilon be real
and r a positive integer. Put

    g(theta)=epsilon cos(r theta), D=a2-eta a<0,
    b=-8D/(kappa^3 zeta)>0, L=kappa^2(partial_theta^2+1/4),
    mu(x)=sqrt(1/4+b(x+1)(x+2)),
    lambda_p=-kappa^2 b(p+1)(p+2), T_p=L-lambda_p.

Let z=X+iY,w=X-iY be independent complex variables, and let
H_p=(z^p-w^p)/(2i), C_p=(z^p+w^p)/2. Consider the coefficientwise
system for a formal series V with smooth complex periodic coefficients,

    4 V_zw+[k^2+(1-kappa(z+w)/2)^(-2)L]V=0,
    V(theta,t+i a t^4,t-i a t^4)=0,
    V(theta,e^(i alpha)(t+i a2 t^4+i g t^5),
             e^(-i alpha)(t-i a2 t^4-i g t^5))=0.       (1)

Fix an EXISTING n in3N={3,6,9,...} with mu(n) a positive integer,
and suppose mu'(x)>=r/3+delta for all x>=n, for a fixed delta>0.
All full solutions discussed below vanish in degrees below n. Let
A_n={q>=n:q in3N,mu(q) is a positive integer}. The canonical columns
V^(q,sigma), q in A_n, sigma in {+1,-1}, are the formal columns of
fact c3b12ad171482057: leading term exp(i sigma mu(q)theta)H_q,
with degree-d support in |ell-sigma mu(q)|<=r floor((d-q)/3).
Every later kernel parameter of both signs is retained in their full
coefficientwise product. No infinitude of A_n is assumed.

For F=sum F_(u,v,ell)z^u w^v exp(i ell theta), define

    ||F||_(rho,tau)=sum |F_(u,v,ell)|rho^(u+v)exp(tau|ell|).

For a scalar theta function use ||F||_tau=sum|Fhat(ell)|exp(tau|ell|).
The same coefficient norms are used in every transverse coordinate.
The pure projection pi keeps z-only and w-only monomials; since all
series here vanish below n>=3, there is no constant to count twice.

The following is one reduction theorem for this exact local model.

**1. Both pure coordinates and the complete first-wall inverse.**
Define Phi_+(xi)=xi+i a xi^4, Phi_-(ups)=ups-i a ups^4 and their
inverse germs Psi_+,Psi_-. Then

    W(theta,xi,ups)=V(theta,Phi_+(xi),Phi_-(ups))

straightens the first wall exactly to xi=ups. The full transformed
PDE is

    4 W_(xi ups)+(Acal+Bcal L)W=0,
    JPhi=Phi_+'(xi)Phi_-'(ups), Acal=k^2 JPhi,
    Bcal=JPhi[1-kappa(Phi_+(xi)+Phi_-(ups))/2]^(-2).     (2)

Its exact second wall is

    xi2=Psi_+(e^(i alpha)(t+i a2 t^4+i g t^5)),
    ups2=Psi_-(e^(-i alpha)(t-i a2 t^4-i g t^5)).        (3)

If pi V=sum_p(h_p^+ z^p+h_p^- w^p), the two pure outputs satisfy

    tilde h_d^+=sum_(p+3j=d)binom(p,j)(i a)^j h_p^+,
    tilde h_d^-=sum_(p+3j=d)binom(p,j)(-i a)^j h_p^-,
    h_d^+=sum_(p+3j=d)(p/d)binom(d+j-1,j)(-i a)^j tilde h_p^+,
    h_d^-=sum_(p+3j=d)(p/d)binom(d+j-1,j)( i a)^j tilde h_p^-.
                                                               (4)

At every finite cutoff the forward substitution is bounded by the
radius change s->s+|a|s^4. If |a|u^3<1/4 and 0<s<=u-|a|u^4,
the inverse substitution has norm at most1 from radius u to radius s.
These bounds hold for the full series and both pure outputs separately,
with constants independent of the cutoff or origin degree. The maps
preserve every origin cone and all its independent kernel coordinates.

For h(theta,xi) vanishing at xi=0 define, coefficientwise,

    R F=(1/4)int_ups^xi ds int_0^ups dt F(s,t),
    S h=sum_(j>=0)(-R(Acal+Bcal L))^j[h(xi)-h(ups)].     (5)

This is the unique full formal solution of (2) with W(xi,0)=h(xi)
and W(t,t)=0. It determines the other pure axis as well. For rho>0
so small that kappa(4rho+|a|(4rho)^4)<1 put

    J_rho=(1+4|a|(4rho)^3)^2,
    B_rho=[1-kappa(4rho+|a|(4rho)^4)]^(-2),
    M_ell=J_rho[k^2+kappa^2 B_rho(ell^2+1/4)],
    Sigma_rho=sqrt(3)rho kappa sqrt(J_rho B_rho),
    C_rho=exp(sqrt(3)rho k sqrt(J_rho)+Sigma_rho/2).

For each Fourier mode and for tau>Sigma_rho, respectively,

    ||S_ell h_ell||_rho <=sum_p |h_(p,ell)|(3rho)^p
       sum_(j>=0)(3M_ell rho^2/4)^j/[j!(p+1)_j],
    ||S h||_(rho,tau-Sigma_rho)<=C_rho||h||_(3rho,tau).  (6)

Here (p+1)_j=(p+1)...(p+j), with value1 at j=0. Both estimates are
uniform at finite cutoffs. On data with |ell|<=mu(p) in degree p>=n,
set beta0=sqrt(b), c_b=3beta0/2+1/2,

    chi=3rho^2 J_rho kappa^2 B_rho b/4,
    D_rho=3rho^2 J_rho[k^2+kappa^2 B_rho/2]/[4(n+1)]+2chi.

Then for every tau>=0,

    ||S h||_(rho,tau)<=exp(D_rho+c_b tau)
                  ||h||_(3rho exp(chi+beta0 tau),0).    (7)

Thus the estimate starts with one full pure axis and controls the
entire field, including the other pure axis, after fixed losses.

**2. The actual residuals transform with the state.**
The finite residuals in this assertion are defined by the complete
recurrence of fact9186596065d1c965, with its canonical inverse
I(z^u w^v)=z^(u+1)w^(v+1)/[4(u+1)(v+1)]. At nonresonant degrees
both wall values fix the two harmonic coefficients. At a degree p
in3N the first wall fixes the C_p coefficient, the A_p H_p coefficient
is retained as an amplitude, and the entire second-wall residual is
retained. In particular no PDE source is projected out.

Let U_(d,p) be the response to A_p=F and all other resonant amplitudes
zero under that recurrence, without imposing the retained resonant
residuals. It gives V_d=sum_(p<=d)U_(d,p)A_p. Normalize the residual
at degree p+3 by

    K_p=cos(p alpha)kappa zeta p/[8(p+1)(p+2)],

to write Eraw=(diag(T)-Braw)A. Right-divide each current older column
by T_p and replace its quotient times T_p A_p by the ENTIRE earlier
row, in decreasing order of p. This finite algorithm defines Bred
and a strictly lower triangular quotient matrix Qres, with

    Eraw=(I-Qres)Ered, Ered=(diag(T)-Bred)A.            (8)

No angular inverse or kernel deletion occurs in this operation. Every
forcing transforms by the same matrix I-Qres.

The pure-coordinate change(4) defines a finite lower triangular
matrix M by tilde A=M A, where tilde A_d=i(tilde h_d^+-tilde h_d^-)
at resonant degrees. It has diagonal I and

    M_(p+3,p)=0, M_(p+6,p)=a^2 p(p+7)I/2.

Transforming the ENTIRE residual gives

    tilde E=M Ered=(diag(T)-Bstar)tilde A,
    Bstar=([diag(T),M]+M Bred)M^(-1),
    Eraw=(I-Qres)M^(-1)tilde E.                         (9)

In the full cosine model, on inputs supported in |ell|<=mu(p),

    Bred_(p+6,p)=-6a^2 b kappa^2 p^3 I+O_op((p+1)^2),
    Bstar_(p+6,p)=Bred_(p+6,p)
                    +3a^2 kappa^2 b p(p+7)(2p+9)I.     (10)

The O_op notation means that for each fixed tau its Fourier l1
operator norm is bounded by C_tau(p+1)^2 after subtracting the
displayed cubic scalar, with C_tau independent of p. All five cosine
shifts0,+/-r,+/-2r are included. The entire cubic scalar cancels in
Bstar. Also Bstar_(p+3,p)=Bred_(p+3,p) has the same quadratic bound.
These are statements about those two strips, not all later gaps.

For completeness, the exact older-source identity retained inside
(8)--(10) is as follows. For q in3N, put A=A_q, B=A_(q+3). Let R,C
be respectively the degree q+3 and q+6 residuals of the SAME inherited
state with these two amplitudes zero. Set

    a_q=3kappa q(q+7)/[16(q+1)(q+2)(q+3)],
    c_q=2q(q+4)/[kappa eta zeta(q+3)], gamma_q=4c_q/(q+1),
    s_q=3a q(5q^2+30q+37)/[eta zeta(q+3)(q+1)(q+2)]
       -kappa q{3k^2+kappa^2[(b-1)q^2+(18b-6)q+29b+7]}
                                         /[8(q+3)(q+1)(q+2)],
    f_q=lambda_q s_q,
    Scal_q=-a_q L+s_q-gamma_q g,
    Hcal_q=f_q+c_q[L,g]-gamma_q(k^2+lambda_q)g,
    Delta_q=T_(q+3)-T_q=6kappa^2 b(q+3).

Then

    T_q A=-R/K_q,
    T_(q+3)B=Hcal_q A-Scal_q R/K_q-C/K_(q+3).         (11)

For Btilde=B-Scal_q A the correlated remaining old load is

    Chat=C+beta_q R,
    beta_q=eta 9kappa^3 b(q+3)(q+7)/[8(q+4)(q+5)],
    T_(q+3)Btilde=
      [f_q-Delta_q s_q+a_q Delta_q lambda_q]A
      +(c_q+gamma_q)[L,g]A
      +gamma_q(Delta_q-k^2-lambda_q)gA-Chat/K_(q+3).     (12)

Equivalently, with alpha_q=a_q/K_q and Bhat=B-alpha_q R,

    T_(q+3)Bhat=Hcal_q A-Cbar/K_(q+3),
    Cbar=C+(K_(q+3)/K_q)(s_q-gamma_q g-a_q lambda_(q+3))R.
                                                               (13)

The maps (B,R)<->(Bhat,R) in the sum norm have norm at most
1+5/(2zeta). In contrast, Scal_q on |ell| of order q can be of
order q. No bound for Btilde is substituted for reconstruction of B,
R or the full coefficients V_d. On the accepted bandwidth, for s>rho,

    sum_q rho^(q+3)||R_q||_tau
      <=[kappa^3 zeta(b+1/80)/8]
         rho^3/[e log(s/rho)] sum_q s^q||A_q||_tau.      (14)

This last estimate is conditional on the actual amplitudes; it is
not an input-to-state estimate and is not iterated at every row.

**3. The exact unaveraged second-wall equation.**
Define beta_wall=ups2 o xi2^(-1) at fixed theta,
Cwall h=h(theta,beta_wall(theta,xi)), and
Jwall h=[R((Acal+Bcal L)S h)](theta,xi,beta_wall(theta,xi)). Then

    (I-Cwall)h=Jwall h                                  (15)

is equivalent to the entire formal two-wall problem(1) by(2)--(5).
It keeps every angular derivative before evaluation. The original
wall trace Bwall h=(S h)(theta,xi2,ups2) is a bounded analytic map:
if tau'=tau-Sigma_rho>0, |a|rho^3<1/4 and

    s+|a2|s^4+|epsilon|exp(r tau')s^5<=rho-|a|rho^4,

then ||Bwall h||_(s,tau')<=C_rho||h||_(3rho,tau). Its kernel in
that input Banach space is closed. This forward bound is not a
bound for the canonical parametrization of that kernel.

Let omega=e^(-2i alpha) and Fwall=beta_wall o beta_wall o beta_wall.
The full return and its first nonzero term are

    (I-Cwall^3)h=(I+Cwall+Cwall^2)Jwall h,
    beta_wall=omega xi-2i eta D omega xi^4-2i g xi^5+O(xi^7),
    Fwall=xi-6i eta D xi^4+O(xi^7).                     (16)

The return equation is only a necessary consequence of(15); the two
other characters are not deleted. Since D<0, no invertible conformal
transverse germ preserving the real first wall can simultaneously
send this second wall to its straight tangent ray. General real
analytic changes of two transverse coordinates are not excluded.

**4. Exact character Schur reduction and its all-order obstruction.**
Let Eop=I-Cwall-Jwall, C0 h=h(theta,omega xi), A0=I-C0 and F=A0-Eop.
Let Pi_c keep degrees c modulo3, Pi_perp=Pi_1+Pi_2, and let Aperp^-1
divide a nonresonant degree d by 1-omega^d. Define formally

    N=Aperp^-1 Pi_perp F Pi_perp,
    Qchar=(I-N)^(-1)Aperp^-1 Pi_perp F Pi_0,
    Uchar=(I-N)^(-1)Aperp^-1 Pi_perp, Hchar=Pi_0+Qchar.

Each inverse is the coefficientwise finite Neumann sum because F
raises degree by at least2. No analytic boundedness of these inverses
is asserted. For EVERY complete formal forcing f,

    Eop h=f iff h=Hchar a0+Uchar f,
    ScrE a0=Pi_0 f+Pi_0 F Uchar f,
    a0=Pi_0 h, ScrE=Pi_0 Eop Hchar.                    (17)

Thus all three character equations and the transformed forcing are
preserved. On positive resonant powers put D_xi=xi partial_xi,
gind_p=i eta kappa zeta p/[4(p+1)(p+2)] and

    ScrT=-gind(D_xi)^(-1)xi^(-3)ScrE
        =L+kappa^2 b(D_xi+1)(D_xi+2)-Bscr.              (18)

Here Bscr is strictly lower triangular on degrees in3N and its entries
are defined to all orders by(2)--(5),(15),(17)--(18). The entry
Bscr_(p+3h,p) shifts angular frequency by at most hr.

For EVERY fixed integer h>=1 and fixed integer ell, its same-frequency
Fourier coefficient satisfies, as p tends to infinity through3N,

    [e^(i ell theta)]Bscr_(p+3h,p)e^(i ell theta)
       =-4(-2i eta D)^(h+1)p^(h+2)
                       /[i eta kappa zeta(h+1)!]
                           +O_(h,ell)(p^(h+1)).         (19)

The full potential, full g and all character-feedback terms remain in
the remainder. No uniformity in h is asserted or needed. Thus no
constants B,A give ||Bscr_(p+3h,p)F||_tau<=B A^h(p+1)^2||F||_tau
for every h,p on the degree bandwidth |ell|<=mu(p). In fact the
fixed test frequency can be either frequency of any existing origin,
so it belongs to that origin's reachable cone at all subsequent p.
This is an operator-norm obstruction, not a lower bound on a compatible
column. Right reduction can pass these terms to older actual equations
and must pass their forcing too.

Moreover ScrT itself cannot equal any fixed finite-order differential
operator sum_(u+v<=M)a_(u,v)(theta,xi)D_xi^u partial_theta^v with
coefficients analytic in xi at zero. Its fixed-frequency degree-gap
coefficients would be polynomials in p of degree at most M, contradicting
(19) for h+2>M. This does not exclude a further transformation.

**5. The remaining canonical criterion, including all kernels.**
For q in A_n and sigma in {+1,-1}, put d_j=q+3j,
Omega_j={sigma mu(q)+tr: t integer, |t|<=j}. On Omega_j for j>=1,

    kappa^2(mu(d_j)^2-ell^2)
       >=3kappa^2 delta sqrt(b)j(d_j+1).                (20)

Define K_(j,i)=T_(d_j)^(-1)Bscr_(d_j,d_i) only on those cones, for
0<=i<j. At the origin retain e_(q,sigma), whose only coefficient is
exp(i sigma mu(q)theta)/(2i). Then at every finite cutoff the exact
plus-axis column is Hchar(I-K)^(-1)e_(q,sigma). Neither the origin
nor any later true zero mode is divided. All later independent kernels
remain the other origin inputs in the full product.

The following uniform estimate is equivalent, up to fixed positive
radius/strip losses, to a uniform analytic estimate for BOTH original
pure columns, and hence for their full PDE reconstruction:

    sum_(d=q)^N s0^d
       ||[Hchar(I-K)^(-1)e_(q,sigma)]_d||_(tau')
                 <=C R^q exp(tau mu(q))                (21)

for fixed s0,R>0,tau>=tau'>=0,C<infinity, independently of q,sigma,N.
For all finite arrays of kernel inputs the corresponding weighted l1
operator norm equals the supremum of these weighted complete column
norms. The signed sums and all intermediate Fourier indices in(21)
are taken before the norm. Assertions(1)--(20) do NOT establish(21),
its failure, or convergence/divergence of a canonical column. They
establish the exact reduction, the forward estimates, and the specified
all-order obstruction to a raw-row proof of(21).

These are local statements under the precise analytic wall and strict
slope assumptions printed above. They produce no physical scattering
field, new seed, root, incident wave, obstacle pair, open-fluid relation,
or general N/X/CB/SC uniqueness result.
. Proof:
# Proof of the integrated first-wall and second-wall theorem

This is one self-contained author proof. Its only mathematical
predecessors are facts 9186596065d1c965 (complete coefficient recurrence)
and c3b12ad171482057 (the complete formal cone product and its gap).
No finding, operator note, historical audit, or author manuscript is
an accepted premise. All further algebra and estimates are proved
within the parts below. No external theorem is used.

The finite coefficient expansions are included in full because the
residual covariance and cubic cancellation depend on their complete
older sources. Equation numbers restart in each part. Internal names
Hcal, Scal, H_q for an operator, and H_q for a harmonic polynomial
are distinguished by their definitions in the relevant part; they
are respectively Hcal_q, Scal_q, and the polynomial H_q in the statement.

Proof organization:
- Parts A--C derive the complete residual blocks and ninth residual,
  including the explicit coefficient table and right reduction.
- Part D0 bounds the first row; Part D bounds all five shifts of the
  next row. Part E derives Chat=C+beta R and both reconstruction identities.
- Part F proves the coordinate maps, finite covariance, cubic cancellation,
  full first-wall integral estimate, exact scalar wall equation and return.
- Part G proves the unaveraged character Schur equivalence, joint indicial
  operator, all-order raw-row obstruction and complete signed criterion.
- Part H supplies a second handwritten derivation of the cubic coefficient.

All computations displayed here are finite algebra or written all-order
arguments. Historical finite software checks are not invoked as proof.
No estimate for the canonical columns is inferred from an upper bound
for a forward trace map. The statement's final limitation is part of
the theorem's scope.


# Part A. Exact finite residual extraction

## 1. Definitions and the complete finite state

Let k,kappa>0, alpha in {pi/3,2pi/3}, eta=cos(3alpha),
zeta=sin(alpha)=sqrt(3)/2, theta in R/(2pi Z), and

    L=kappa^2(partial_theta^2+1/4), J=k^2+L,
    v1=(1,0), v2=(cos alpha,sin alpha), wi=rotation_pi/2(vi),
    f1=a1 t^4, f2=a2 t^4+g(theta)t^5,
    D=a2-eta a1=-kappa^3 zeta b/8, b>0.

The numbers a1,a2 are real constants; g is real smooth periodic. The prescribed
cosine model is obtained by g=epsilon cos(r theta). For the finite
algebra no strict slope, infinite resonance family, or existence of a
new seed is needed. Exact fourth/fifth walls are MODEL assumptions.
Put z=X+iY,w=X-iY,T=X^2+Y^2 and
C_d=(z^d+w^d)/2,H_d=(z^d-w^d)/(2i). All amplitudes below are the
coefficients of the SAME actual compatible formal jet V, not independent
loads. This includes the Taylor jet of any actual field satisfying this
local model; no germ or physical field is constructed here.

The PDE is Delta_perp V+k^2 V+(1-kappa X)^(-2)LV=0. For a finite list Z
put negative-degree terms equal to zero, and define

    b_(i,d)[Z]=-
      sum_{h>=1,0<=u<=h, j=d-3h-u>=0}
      binom(h,u)/h! a_i^(h-u) g_i^u (partial_wi^h Z_j)(vi),       (1)
    g1=0, g2=g,
    F_d[Z]=-J Z_(d-2)
      -sum_{h=1}^{d-2}(h+1)kappa^h X^h L Z_(d-2-h),              (2)
    I_d(z^a w^c)=z^(a+1)w^(c+1)/[4(a+1)(c+1)],
    P_d=I_d F_d, c_d=b_(1,d)-P_d(v1).

Every sum is finite and transverse derivatives of excessive order are
zero. In (1) the theta multiplication by g_i^u occurs AFTER transverse
differentiation. Both monomial exponents are kept by I_d. Formula (1)
follows by expanding (a_i t^4+g_i t^5)^h and the degree-j Taylor
polynomial at t vi: the resulting exponent is j-h+4h+u=j+3h+u.
Thus repeated quartic and fifth displacements and all mixtures occur.

For sin(d alpha)!=0 use

    Z_d=P_d+c_d C_d+
       [b_(2,d)-P_d(v2)-c_d cos(d alpha)]H_d/sin(d alpha).        (3)

For d in3N use Z_d=P_d+c_d C_d+A_d H_d and retain

    E_d[Z]=b_(2,d)-cos(d alpha)b_(1,d)
                      -P_d(v2)+cos(d alpha)P_d(v1).             (4)

The sign in (4) is required value MINUS particular value. A compatible
jet has E_d=0. This continuation solves the full PDE and the first wall
even if an intermediate E_d is not zero; it does not project the PDE
source. Consequently it is not the arbitrary-input projected inverse
refuted by fact f86e3c9327b099ee.

For q in3N write

    sigma_q=cos(q alpha), U_q=(q+1)(q+2), Q_q=(q+4)(q+5),
    lambda_q=-kappa^2 b U_q, T_q=L-lambda_q,
    K_q=sigma_q kappa zeta q/(8U_q).                            (5)

In particular |K_q|~kappa zeta/(8q); normalizing a residual costs
8U_q/(kappa zeta q), not a constant.

## 2. Direct off-compatibility check of the clean column

Switch on A_q=F, keeping all earlier coefficients and all other resonant
amplitudes fixed. By linearity its increment has zero coefficients below
q. No equation T_qF=0 is used in this section. Denote its coefficients
by B_j, where the actual degree is q+j and B_0=F H_q. Equations (1)--(4)
give

    B_1=0,
    B_2=-JF T H_q/[4(q+1)],
    B_3=-kappa LF[T H_(q+1)/4(q+2)+T^2 H_(q-1)/8(q+1)]
                                          -q a1 F C_(q+3),     (6)
    B_4=J^2F T^2 H_q/[32(q+1)(q+2)]
      -3kappa^2 LF[T H_(q+2)/16(q+3)+T^2 H_q/16(q+2)
                                      +T^3 H_(q-2)/48(q+1)]
      -kappa^2 q LF H_(q+4)/[8(q+1)(q+3)]
      -q gF H_(q+4)/(eta zeta).                               (7)

Each displayed nonharmonic term is the canonical I inverse: its two
complex exponents are positive. The formulas follow from

    2XH_j=H_(j+1)+T H_(j-1),
    Delta_perp(T^a H_j)=4a(j+a)T^(a-1)H_j.                     (8)

At q+3 the particular second-ray value is
-sigma_q kappa zeta q LF/(8U_q), the required difference is
-sigma_q q D F, and therefore E_(q+3)=K_q T_qF. This residual is retained.
At q+4 the first three terms of (7), including its harmonic correction,
have zero values at both rays. To check the second ray use
sin(2alpha)=-eta zeta and sin((q+4)alpha)=sigma_q eta zeta.
The g term has exactly the remaining value -q sigma_q gF. No value
at q+3 was set to zero in obtaining (7).

Degree q+5 cannot enter E_(q+6): (2) uses degree at most q+4, and (1)
costs at least three degrees. The q+6 source is exactly

    -J B_4-2kappa XL B_3-3kappa^2 X^2L B_2-5kappa^4 X^4L B_0.  (9)

The required boundary values are

    b1=-a1 t1(L)F,
    b2=-a2 sigma_q cos(alpha)t1(L)F
                                  +q sigma_q gJF/[4(q+1)],
    t1(L)=-kappa q(3q+5)L/(8U_q).                             (10)

Two quartic displacements of H_q give zero here because its second
normal derivative on either ray is zero. The C_(q+3) term also has
zero first normal derivative on both rays.

For the background of (9), the coefficients of
T H_(q+2),T^3 H_(q-2),H_(q+4),T^4 H_(q-4) are, respectively,

    u2=3kappa^2 LJ/[16(q+3)]+kappa^2 L^2/[4(q+2)]
                              +3kappa^2 LJ/[16(q+1)]-5kappa^4 L/4,
    u_2=kappa^2 LJ/[4(q+1)]+kappa^2 L^2/[8(q+1)]-5kappa^4 L/4,
    u4=kappa^2 q LJ/[8(q+1)(q+3)]-5kappa^4 L/16,
    u_4=-5kappa^4 L/16.

Here subscripts _2,_4 denote the negative offsets. Apply (8) to each.
The H_q part, including J^3F, has zero ray difference. The remaining
difference divided by sigma_q eta zeta is

    Z_q(L)=-u2/[8(q+4)]+u_2/[16(q+2)]
                          +u4/[4(q+5)]-u_4/[20(q+1)]
      =kappa^2 q L[-6k^2+2kappa^2(q^2+6q-7)-3L(q+7)]
                                                       /(128U_q Q_q). (11)

For example, before J=k^2+L is substituted, the coefficients after
division by kappa^2 L and multiplication by 128U_q Q_q are
-6q for J, -3q(q+5) for the additional L, and
2q(q^2+6q-7) for kappa^2. These three scalar equalities verify (11)
without substituting lambda_q for L. At q=3 the entire polynomial
T^4 H_-1 means -T^3 H_1; its canonical inverse is -T^4 H_1/80.
It is kept in the last term of (11). Negative-index harmonics are not
being introduced as standalone polynomials.

The C source in (9) has particular ray difference
-3sigma_q kappa q a1(3q+13)LF/(16Q_q). Combining with (10) gives
sigma_q R_q(L)F, where

    R_q(xi)=-kappa q(3q+5)(a1+eta a2/2)xi/(8U_q)
      -eta zeta kappa^2 q xi[-6k^2+2kappa^2(q^2+6q-7)-3xi(q+7)]
                                                       /(128U_q Q_q)
      +3kappa q a1(3q+13)xi/(16Q_q).                         (12)

If optional seventh wall constants were present one would add
-q(d2-d1). They are zero in the EXACT model under examination.

The complete fifth-wall residual is

    sigma_q q/4 [gJF/(q+1)-J(gF)/(q+5)].                     (13)

Indeed the changed harmonic term in (7) contributes the particular
value sigma_q q J(gF)/[4(q+5)] and (10) contributes the first term.
This checks operator ordering rather than promoting an on-eigenvalue
formula to a polynomial by guesswork.

Write R_q(xi)=r2_q xi^2+r1_q xi+r0_q and set

    c_q=2q(q+4)/[kappa eta zeta(q+3)],
    f_q=-8Q_q R_q(lambda_q)/[eta kappa zeta(q+3)],
    Hcal_q=f_q I+c_q([L,g]-4(k^2+lambda_q)g/(q+1)),
    Scal_q=-8Q_q[r2_q(L+lambda_q)+r1_q]/[eta kappa zeta(q+3)]
                                                  -4c_q g/(q+1). (14)

Here [L,g]=kappa^2(g''+2g' partial_theta), with theta derivatives.
Polynomial division of R_q(L) by L-lambda_q, and
J(gF)-gJF=[L,g]F, now give

    E_(q+6)[clean F]=-K_(q+3)(Hcal_q+Scal_q T_q)F.             (15)

The separate clean increment with leading B H_(q+3) contributes
K_(q+3)T_(q+3)B. Thus both clean responses, their signs, the q=3
endpoint, and the complement normalization in the exposed note are
confirmed. No correction to its formulas (1)--(20) was found at this
scope. They do not yet describe cancellation on all older columns.

## 3. The two actual rows and exactly what their transform cancels

Fix the actual coefficients below q. Continue them by (1)--(4), with
A_q=A_(q+3)=0, through degree q+4; call this list barV. In particular
barV_q=W_q need not vanish. Define

    R_q^0=E_(q+3)[barV], C_q^old=E_(q+6)[barV].               (16)

An entirely explicit full-list form of the second quantity is

    C_q^old=b_(2,q+6)[barV]-sigma_q b_(1,q+6)[barV]
      +D_(q+6)[J barV_(q+4)
       +sum_{h=1}^{q+4}(h+1)kappa^h X^hL barV_(q+4-h)],
    D_dF=(I_dF)(v2)-cos(d alpha)(I_dF)(v1).                  (17)

All terms of barV are computed by (1)--(3); this is a finite expression
in actual lower coefficients, not independently prescribed forcing.
Adding (15) and the independent next-amplitude response gives

    K_q T_q A_q+R_q^0=0,
    K_(q+3)[T_(q+3)A_(q+3)
                    -(Hcal_q+Scal_q T_q)A_q]+C_q^old=0.     (18)

In particular the normalized equations, with the 1/q factor retained,
are

    T_q A_q=-R_q^0/K_q,
    T_(q+3)A_(q+3)=Hcal_q A_q
                       -Scal_q R_q^0/K_q-C_q^old/K_(q+3).   (19)

Let Delta_q=6kappa^2b(q+3)=T_(q+3)-T_q and
Atilde_(q+3)=A_(q+3)-Scal_q A_q. Since

    T_(q+3)Scal_q=Scal_q T_q+[L,Scal_q]+Delta_q Scal_q,

the WHOLE term -Scal_q R_q^0/K_q, with every older source inside it,
cancels. The exact remaining equation is

    T_(q+3)Atilde_(q+3)=Pcal_q A_q-C_q^old/K_(q+3),
    Pcal_q=Hcal_q-[L,Scal_q]-Delta_q Scal_q.                 (20)

For explicit coefficients write

    Scal_q=-a_q L+s_q I-gamma_q g,
    a_q=3kappa q(q+7)/[16(q+1)(q+2)(q+3)],
    gamma_q=4c_q/(q+1),
    s_q=3a1 q(5q^2+30q+37)/[eta zeta(q+3)(q+1)(q+2)]
     -kappa q{3k^2+kappa^2[(b-1)q^2+(18b-6)q+29b+7]}
                                         /[8(q+3)(q+1)(q+2)]. (21)

Then

    Pcal_q=a_q Delta_q L+(f_q-Delta_q s_q)I
       +(c_q+gamma_q)[L,g]
       +gamma_q[Delta_q-(k^2+lambda_q)]g.                    (22)

Its coefficient of partial_theta^2 is exactly

    9kappa^5 b q(q+7)/[8(q+1)(q+2)] ->9kappa^5 b/8.          (23)

Equation (23) is correct as an operator on the displayed new amplitude.
It is not yet the principal operator of a fully reduced older state.
The next sections expand that state rather than setting (17) to zero.

## 4. Every older harmonic column, with its actual coefficient

For each p in3N define U_(d,p) as follows: it is zero for d<p,
U_(p,p)F=F H_p, and for d>p it is continued by (1)--(4), setting all
later resonant harmonic amplitudes to zero while RETAINING their
residuals. This is a definition by a finite matrix of differential
operators at each cutoff. It uses no division by a Fourier multiplier.
Since I has no pure monomials, the resonant convention is exactly the
same as that of the actual A_d. Induction on degree gives the identity

    V_d=sum_{p in3N,p<=d} U_(d,p)A_p.                        (24)

For r,p in3N with p<=r put M_(r,p)=E_(r+3)[U_(.,p)]. Then

    M_(r,r)=K_r T_r,
    M_(r,r-3)=-K_r(Hcal_(r-3)+Scal_(r-3)T_(r-3)),
    R_q^0=sum_{p<q}M_(q,p)A_p,
    C_q^old=sum_{p<q}M_(q+3,p)A_p.                          (25)

These are identities in the ACTUAL amplitudes. In particular the
nearest inherited column p=q-3 is not an arbitrary H_(q-3) load.
It obeys K_pT_pA_p=-R_p^0 with every still earlier column present.
Equations (24)--(25) also retain every later periodic kernel parameter.
Linearity is used to compute coefficients of a state, not to declare
those coefficients independently compatible fields.

When q=3 the older sums are empty, since all degrees below3 vanish.
For q>=6, put p=q-3; the previously unexpanded coefficient in (25) is

    M_(p+6,p)=sigma_p Ncal_p.                               (26)

The following complete finite formulas specify Ncal_p and exhibit its
first surviving parts. They apply for every p in3N, including p=3.

Let B_0,...,B_4 be (6)--(7) with q=p. Define, for any polynomial P,

    e_i(P)=P(vi), d_i^j(P)=(partial_wi^j P)(vi).

The next needed particular polynomials and boundary values are

    P5=I[-J B3-2kappa XL B2-4kappa^3 X^3 L B0],
    b_i5=-a_i d_i^1(B2),
    B5=P5+(b_15-e1(P5))C_(p+5)
           +[b_25-e2(P5)-cos((p+5)alpha)(b_15-e1(P5))]
                                                   H_(p+5)/sin((p+5)alpha),

    P6=I[-J B4-2kappa XL B3-3kappa^2 X^2 L B2
                                             -5kappa^4 X^4 L B0],
    b_i6=-a_i d_i^1(B3)-g_i d_i^1(B2),
    B6=P6+(b_16-e1(P6))C_(p+6),

    P7=I[-J B5-2kappa XL B4-3kappa^2 X^2 L B3
                         -4kappa^3 X^3 L B2-6kappa^5 X^5 L B0],
    b_i7=-a_i d_i^1(B4)-g_i d_i^1(B3),
    B7=P7+(b_17-e1(P7))C_(p+7)
           +[b_27-e2(P7)-cos((p+7)alpha)(b_17-e1(P7))]
                                                   H_(p+7)/sin((p+7)alpha). (27)

The subscripts on I are the output degrees p+5,p+6,p+7. The omitted
repeated-displacement terms in b_i6,b_i7 are exactly zero:
d_i^2(H_p)=0 and B1=0. No resonant residual was imposed when defining B6.
Now set

    F9=-J B7-2kappa XL B6-3kappa^2 X^2 L B5
       -4kappa^3 X^3 L B4-5kappa^4 X^4 L B3
       -6kappa^5 X^5 L B2-8kappa^7 X^7 L B0,
    b_i9=-a_i d_i^1(B6)-g_i d_i^1(B5)
          -a_i^2 d_i^2(B3)/2-a_i g_i d_i^2(B2)
          -a_i^3 d_i^3(B0)/6,
    sigma_p Ncal_p F=b_29-eta sigma_p b_19
                       -(I_(p+9)F9)(v2)+eta sigma_p(I_(p+9)F9)(v1). (28)

The factor is cos((p+9)alpha)=eta sigma_p, not sigma_p. In contrast,
cos((q+6)alpha)=sigma_q=eta sigma_p when q=p+3; the conventions agree.
The source (28) keeps curvature indices 0,1,2,3,4,5,7; index6 multiplies
B1=0. The boundary terms exhaust one displacement, two displacements
and three displacements. Two fifth displacements multiply B1=0. Thus
(27)--(28), combined with (6)--(7), are a complete explicit expansion
of the nearest actual inherited column, including all older radial and
harmonic contributions of that column. There is no unspecified source.

Further scalar expansion, direct principal-term proofs, the complete
compatible-state elimination, and finite reconstruction estimates are
continued in Parts B and C of this same proof.

# Part B. Complete scalar coefficient table

Here p is a positive multiple of three, t=k^2, P_j=p+j, and

    W=P1 P2 P3 P4 P5 P7 P8,
    R=P1 P2 P4 P5 P7 P8=W/P3,
    Z=P1 P2 P3 P7 P8,
    D=a2-eta a1, zeta=sqrt(3)/2, eta^2=1.

Multiplication by g is denoted by the letter g inside an operator word;
the rightmost letter acts first. Thus LgL means F -> L(g LF), and
L^2g means F -> L^2(gF). The NORMALIZED ninth residual is

    Ncal_p=B_p(L)+m20 L^2g+m11 LgL+m02 gL^2
                         +m10 Lg+m01 gL+m00 g,
    B_p(xi)=beta4 xi^4+beta3 xi^3+beta2 xi^2+beta1 xi+beta0.   (C1)

Its actual contribution is sigma_p Ncal_p A_p, with
sigma_p=cos(p alpha). The absence of g^2 follows from degree counting:
two fifth displacements cost eight degrees and can only act on B1=0
at relative degree9; no PDE step costs one degree. No term is deleted
using compatibility.

The six variable-wall coefficients are

    m20=-3eta kappa p/[32 P5 P7 P8],
    m11=-eta kappa p(3p+5)/[64 P1 P2 P8],
    m02=eta kappa p/[16 P1 P2],

    m10=eta kappa p[kappa^2 P4 P11-3t]/[32 P5 P7 P8]
                        +zeta p P4(2a1+eta a2)/[2P5 P8],

    m01=-eta kappa^3 p(p-2)P5/[32 P1 P2 P4]
          +eta kappa t p(p+27)/[64 P1 P2 P8]
          +zeta a1 p(p-5)P5/[6P1 P4]-eta zeta a2 pP5/[6P1],

    m00=zeta p t a1(p^4+19p^3+69p^2-181p-904)/[6P1 P4 P5 P8]
             -eta zeta p t a2(p^3+15p^2+90p+188)/[6P1 P5 P8]. (C2)

The background coefficients are the following. The long numerators
listed below are only scalar polynomials, not additional operators.

    beta4=-zeta kappa p(p^2+6p+11)/(3072 W),

    beta3=zeta kappa^3 p(3p^3+68p^2+540p+1045)/(1536 W)
                            +3t beta4+pD(p^2+11)/(384 Z),

    beta2=-zeta kappa^5 p(p^4+39p^3+337p^2+465p-626)/(512 W)
       +zeta kappa^3 t p(5p^2+93p+226)/(512 W)
       +kappa^2 p(eta a1 F21-a2 F22)/(768 W)
                            +3t^2 beta4+pDt(p^2+11)/(128 Z),

    beta1=zeta kappa^7 p(p^4+18p^3+67p^2-126p+328)/(512 R)
       -3zeta kappa^5 t p(p^2+9p-1)/(256 R)
       +eta kappa^4 a1 p F11/(128 W)
       -kappa^4 a2 pP7(p^3+18p^2+79p+82)/(128 P1 P2 P3 P4 P5)
       +9zeta kappa^3 t^2 p/(512 R)
       +kappa^2 t p(eta a1 F12-a2 F13)/(128 W)+t^3 beta4
       +eta zeta kappa a1 a2 p(p^2+9p+22)/(8P4 P5)
       -zeta kappa a2^2 pP3/(16P1)+pDt^2(p^2+11)/(128 Z),

    beta0=pDt^3(p^2+11)/(384 Z)
       +eta pP1 P8 a1^3/3-eta pP2 P3 a1 a2^2/2
                                          +p(p-2)(p-1)a2^3/6, (C3)

where

    F21=9p^5+11p^4+615p^3+13409p^2+61944p+79532,
    F22=9p^5+227p^4+2253p^3+9953p^2+16134p-64,
    F11=p^6-227p^5-4971p^4-38969p^3-139710p^2-227492p-132088,
    F12=p^4+249p^3+2821p^2+10299p+11830,
    F13=p^4+42p^3+337p^2+732p-104.                          (C4)

The same finite calculation can be verified without Cartesian expansion
or software. In (27)--(28) use, for h=p+e and r>=0,

    I(T^r H_h)=T^(r+1)H_h/[4(r+1)(h+r+1)],
    I(T^r C_h)=T^(r+1)C_h/[4(r+1)(h+r+1)],

    d_i^m(T^r H_h)
       =m! sum_{j=0}^{floor(m/2)} binom(r,j) binom(h,m-2j)
                           sin(h phi_i+(m-2j)pi/2),
    d_i^m(T^r C_h)
       =m! sum_{j=0}^{floor(m/2)} binom(r,j) binom(h,m-2j)
                           cos(h phi_i+(m-2j)pi/2),             (C5)

where phi1=0,phi2=alpha. The binomial in h is the finite falling
factorial polynomial. Formula (C5) follows by differentiating
(1+u^2)^r(1+iu)^h at u=0. The identities for 2XH_h and 2XC_h
then specify every operation in (27)--(28), and collecting the eleven
operator words gives (C2)--(C4). In particular, t appears only from
the scalar part of J; each L stays in its original position relative
to g throughout this collection.

For the lowest p endpoints, any negative h occurs only in an entire
polynomial T^rH_h or T^rC_h with r+h>=0. If h=-m<0 these mean

    T^r H_-m=-T^(r-m)H_m,
    T^r C_-m= T^(r-m)C_m.

Both inversion and (C5) agree with these polynomial identities. This
retains the p=3 endpoint and all its denominators; no negative-index
standalone harmonic is assumed.

Two short checks of the full collection are useful. Its full indicated
J^3 contribution is beta4 L J^3+pD(p^2+11)J^3/(384Z). At
kappa=t=0 the only degree-nine terms are three quartic displacements
of H_p and two quartic displacements of -p a1 C_(p+3), giving precisely
the three cubic wall terms in beta0. The principal terms and their
compatible-state reductions are proved in detail in the companion
Part C of this proof.

# Part C. Whole-state right reduction and reconstruction

## 1. Direct proof of the eighth-derivative inherited term

Set p=q-3. In the complete normalized ninth residual Ncal_p, the
coefficient of L^4 is

    beta4=-kappa zeta p(p^2+6p+11)
        /[3072(p+1)(p+2)(p+3)(p+4)(p+5)(p+7)(p+8)].          (29)

Here is a short derivation independent of any eigenvalue substitution.
To have four L factors at relative degree9, there must be four PDE
inversions, of total minimum cost8, and one additional curvature power.
No wall displacement can occur: even a quartic displacement costs three.
Thus only the first-order kappa perturbation of the straight-wall radial
chain can contribute. The zero-curvature chain is

    (-L)^a T^a H_p/[4^a a!(p+1)_a].                         (30)

In this angular principal calculation the scalar k^2 does not affect
L^4. At relative degree2a+1 the kappa part before the later H_(p+5)
and H_(p+7) wall corrections and their radial descendants are added is

    kappa(-L)^a[u_a T^a H_(p+1)+v_a T^(a+1)H_(p-1)].

Put u0=v0=0 and r_j=1/[4^j j!(p+1)_j]. Its exact recurrence is

    u_a=(u_(a-1)+r_(a-1))/[4a(p+a+1)],
    v_a=(v_(a-1)+r_(a-1))/[4(a+1)(p+a)].                   (31)

The values needed in the ray differences are

    u2=(2p+3)/[32(p+1)(p+2)(p+3)],
    v2=1/[32(p+1)(p+2)],
    u3=1/[128(p+1)(p+3)(p+4)],
    v3=1/[256(p+1)(p+2)(p+3)],
    u4-v4=p/[3072(p+1)(p+2)(p+3)(p+4)(p+5)].              (32)

The canonical resonant continuation at degree p+3 adds no H amplitude.
The nonresonant second-wall corrections at p+5 and p+7 are, respectively,
kappa(-L)^2 h5 H_(p+5) and kappa(-L)^3 h7 H_(p+7), with

    h5=p/[32(p+1)(p+2)(p+3)],
    h7=p/[256(p+1)(p+3)(p+4)(p+6)].                       (33)

For h7, the term h5 propagated once has ray sine -zeta, whereas
H_(p+1) and H_(p-1) have sines zeta and -zeta after division by sigma_p.
Hence h7=h5/[4(p+6)]-(u3-v3), which verifies (33).
At p+9 the required wall value has no L^4 part. Its particular ray
difference therefore contributes the negative of

    kappa zeta L^4[
       p/(3072(p+1)(p+2)(p+3)(p+4)(p+5))
       -h5/(32(p+6)(p+7))+h7/(4(p+8))].                    (34)

After multiplication by 3072 product_{j=1}^8(p+j), the numerator
inside the brackets is

    p[(p+6)(p+7)(p+8)-3(p+4)(p+5)(p+8)
                                      +3(p+2)(p+5)(p+7)]
      =p(p+6)(p^2+6p+11).

This proves (29), including every nonresonant harmonic correction.
It is nonzero for p>=3. Thus the transform in equation (20) of the first
file does NOT by itself remove the eighth angular derivative of the
nearest older amplitude. No independent-input instability is inferred.

## 2. Direct proof of all three highest fifth-wall words

The fifth-wall part starts with

    B4^g=-p gF H_(p+4)/(eta zeta).

The portions of B6 and B7 containing L(gF), before any compatibility
is used, are

    B6^(Lg)=p L(gF)T H_(p+4)/[4eta zeta(p+5)],
    B7^(Lg)=p kappa L(gF)/(eta zeta)*[
       T H_(p+5)/4(p+6)+T^2 H_(p+3)/8(p+5)
                                             +H_(p+7)/4(p+6)]. (35)

The last harmonic term is forced by the nonresonant second wall.
Insert (35) into -J B7-2kappa XL B6, apply I and take the ray difference.
The H_(p+3) term has zero sine, and the two remaining terms give

    m20=-3kappa p/[32eta(p+5)(p+7)(p+8)]                   (36)

as the coefficient of L^2g. Explicitly the scalar bracket before the
last sign is

    -(2p+11)/[32(p+5)(p+6)(p+7)]
                         +1/[16(p+6)(p+8)]
      =-3/[32(p+5)(p+7)(p+8)].

For LgL, only the p+7 required value -g d_2(B3) contributes at the
highest order under discussion. Its extra H_(p+7) coefficient is
-eta kappa p(3p+5)gLF/[16zeta(p+1)(p+2)]. Propagating it once by
-L and I, then taking minus the particular ray value, gives

    m11=-eta kappa p(3p+5)/[64(p+1)(p+2)(p+8)].             (37)

For gL^2, the relevant term is the required value -g d_2(B5).
Its scalar normal derivative is determined by (32)--(33):

    (p+1)u2+(p-1)v2+(p+5)h5=p/[8(p+1)(p+2)].

Since cos(alpha)=cos(5alpha)=-eta/2, the extra minus sign in the
required value yields

    m02=eta kappa p/[16(p+1)(p+2)].                        (38)

This verifies all angular-order-four fifth-wall words individually.
Their lower words, the background polynomial and all wall cubic
terms are explicitly retained in coefficients (C1)--(C4). There are
no higher words involving g at this degree because a fifth displacement
already consumes four of the nine available degrees.

## 3. Elimination on the WHOLE inherited compatible state

This step distinguishes a raw column from a state satisfying earlier
rows. All finite eliminations below use the actual full residuals.
There is no replacement T_pA_p=0 for a nonleading amplitude.

For each r in3N write its exact normalized row from (25) as

    T_r A_r=sum_{p<r} Braw_(r,p) A_p,
    Braw_(r,p)=-M_(r,p)/K_r.                               (39)

Every Braw is an explicitly specified finite differential operator,
using (1)--(4),(24). Its angular order is finite. Since
T_p=kappa^2 partial_theta^2+kappa^2/4-lambda_p has a nonzero constant
leading coefficient, any such operator P has a unique RIGHT division

    P=Q T_p+Rem_p(P), ord Rem_p(P)<=1.                     (40)

To construct the completely reduced row (39), process its amplitude
indices in decreasing order. At index p, divide its current operator
by T_p as in (40), retain the remainder on A_p, and replace Q T_pA_p
by Q times the ENTIRE already reduced row for A_p. Add these terms
to the strictly smaller indices. Each replacement lowers the index,
so this procedure terminates at every finite cutoff. It yields exact
operators Bred_(r,p), each of angular order at most one, such that

    T_r A_r=sum_{p<r} Bred_(r,p) A_p.                       (41)

This is a full elimination prescription, not an existence statement
about unspecified coefficients: start with (1)--(4),(24),(39), perform
polynomial right division by the printed constant operator T_p, and
add its quotient times all smaller-index entries of the previously
constructed rows. Equivalence follows by induction using the earlier
equations. Conversely, reversing these substitutions recovers (39).
No T_p inverse, spectral gap, kernel quotient or compatibility deletion
occurs. In particular every actual periodic zero mode is retained.

The high angular derivatives have therefore been eliminated from ALL
amplitudes on the right side of any fixed finite subsystem. This fact
alone gives no estimate for the coefficients of that subsystem as its
cutoff tends to infinity. Differentiation of variable coefficients in
Q times an earlier row creates higher derivatives of g.

The first nontrivial entries of this complete reduction are explicit:

    Bred_(p+3,p)=Hcal_p,
    Bred_(p+6,p+3)=Hcal_(p+3),
    Bred_(p+6,p)=Rem_p[-sigma_p Ncal_p/K_(p+6)
                                             +Scal_(p+3)Hcal_p]. (42)

These formulas hold for a general older compatible state. The quotient
in (42) is applied to the full row for A_p and contributes to every
still earlier amplitude, according to (40)--(41). Thus nothing has
been discarded when A_p is nonleading. If p is the actual least degree,
that earlier row is zero; only in this special case T_pA_p=0.

In particular, for the first three amplitudes of a GIVEN actual jet
whose least degree is p, the complete equations are

    T_p A_p=0,
    T_(p+3)A_(p+3)=Hcal_p A_p,
    T_(p+6)A_(p+6)=Hcal_(p+3)A_(p+3)+Bred_(p+6,p)A_p.

All periodic kernels of the second and third equations are retained.
The second amplitude is inhomogeneous even in this simplest actual
state. For a general q, (41) adds every still earlier actual amplitude;
the displayed three-row specialization is not substituted for that
general state and is not an assertion that a new seed exists.

For an explicit evaluation of (42), put nu_p=lambda_p/kappa^2-1/4 and
write Dtheta=partial_theta. The remainders needed for (C1) are

    Rem_p(L^j)=lambda_p^j,
    Rem_p(Lg)=lambda_p g+kappa^2 g''+2kappa^2 g' Dtheta,
    Rem_p(gL)=lambda_p g,
    Rem_p(gL^2)=lambda_p^2 g,
    Rem_p(LgL)=lambda_p^2 g+lambda_p kappa^2 g''
                                        +2lambda_p kappa^2 g' Dtheta,
    Rem_p(L^2g)=lambda_p^2 g+(6lambda_p kappa^2-kappa^4)g''
            +kappa^4 g''''+(4lambda_p kappa^2 g'+4kappa^4 g''')Dtheta.
                                                                    (43)

For the last identity expand L^2(gF) and use F''=nu_p F ONLY to compute
the algebraic remainder in (40). The missing quotient is then restored
through the full earlier row; this is not a homogeneous assumption.

Let h0=f_p+c_p kappa^2 g''-gamma_p(k^2+lambda_p)g and
h1=2c_p kappa^2 g', so Hcal_p=h0+h1 Dtheta. With q=p+3, the other
remainder in (42) is

    Rem_p(Scal_q Hcal_p)=
      [(s_q-a_q lambda_p-gamma_q g)h0
                            -a_q kappa^2(h0''+2nu_p h1')]
     +[(s_q-a_q lambda_p-gamma_q g)h1
                            -a_q kappa^2(2h0'+h1'')]Dtheta.          (44)

Equations (C1)--(C4),(43)--(44) give the entire nearest inherited reduced
operator, including g^2 and gg' terms introduced by elimination, not
merely its principal coefficient. Equations (39)--(41) prescribe all
earlier entries and keep their actual sources.

## 4. The first surviving geometry-jet coefficient and reconstruction

In the transformed row (20), the contribution -C_q^old/K_(q+3) from
p=q-3 has, after its right division by T_p, the coefficient

    beta_tilde=3kappa^4 p/[4eta zeta(p+5)(p+6)]              (45)

on (g''''+4g'''Dtheta)A_p. It is obtained from (36) using

    K_(p+6)=sigma_p kappa zeta(p+6)/[8(p+7)(p+8)].

Other words in (C1) have at most two derivatives of g. If desired,
the remaining second derivative of A_q in Pcal_qA_q can also be
eliminated using its ENTIRE earlier row (41). This adds Hcal_pA_p
multiplied by a_q Delta_q to the nearest column, hence at most g'';
it does not change (45).

But the physical amplitude is A_(q+3)=Atilde_(q+3)+Scal_q A_q. In the
fully reduced physical row (42), the extra term Scal_q Hcal_p restores
the contribution -a_q c_p kappa^4(g''''+4g'''Dtheta)A_p. As

    a_(p+3)c_p=3p(p+10)/[8eta zeta(p+5)(p+6)],

the net coefficient for the ACTUAL amplitude A_(p+6) is

    beta_phys=-3kappa^4 p(p+8)/[8eta zeta(p+5)(p+6)]
                    ->-3kappa^4/(8eta zeta).               (46)

This nonzero coefficient is a concrete remaining part of the actual
earlier compatible state. It does not vanish under the previous
compatibility equation. For a nonleading p, all quotient contributions
go to smaller-index actual amplitudes; they cannot change the displayed
coefficient of A_p in the reduced triangular matrix. They may of course
cancel its VALUE for a particular field. No universal nonvanishing of
the total residual is asserted.

For g=epsilon cos(r theta), g''''=r^4g and g'''=-r^2g'. One must combine
(46) with all the other g and g' terms in (43)--(44). A nonzero
coefficient of a formal g jet does not by itself prove a nonzero Fourier
response at any special r or field. No arithmetic or root instance is
needed here.

## 5. Actual compatible background: two further high-degree cancellations

The scalar background also changes substantially when actual earlier
compatibility is kept. Define the exact rational functions

    Cnorm_p=-8(p+7)(p+8) B_p(lambda_p)
                                     /[kappa zeta(p+6)],
    Gphys_p=Cnorm_p+(s_(p+3)-a_(p+3)lambda_p)f_p.             (47)

The second is the g-independent coefficient of A_p in (42). Formulas
(C3)--(C4) are a complete closed expression for both functions.
They use D=-kappa^3 zeta b/8 and lambda_p=-kappa^2b(p+1)(p+2).

There is a particularly transparent cancellation in the highest
background words. Put cD=pD(p^2+11)/(384Z), with W,Z as in the coefficient
file. The part beta4 L J^3+cD J^3, evaluated on the right remainder, is

    (beta4 lambda_p+cD)(k^2+lambda_p)^3,
    beta4 lambda_p+cD=-3zeta kappa^3 b p(3p+11)/(512W).      (48)

To verify (48), multiply by 3072W/(zeta kappa^3 bp). The numerator is

    (p^2+6p+11)(p+1)(p+2)-(p^2+11)(p+4)(p+5)
        =-18(3p+11).

Thus a raw normalized O(p^5) term from L^4 does not survive on the
earlier compatible amplitude. This entire pair is only O(p^2) after
normalization. The remaining raw O(p^3) terms in B_p(lambda_p), which
would produce normalized p^4 growth, have the following coefficients:

    kappa^3 L^3 background:                 4D^3/3,
    kappa^2 (linear wall) L^2 background: -D^3,
    (quadratic wall) L plus cubic wall:   -D^3/3.

Their sum is zero. These coefficients follow from the leading
numerators of (C3); for the last entry the respective contributions
are D(a1^2-D^2)/2 and (D^3-3a1^2D)/6. This checks the second
cancellation on the WHOLE background at this inherited column.

The first remaining normalized coefficient, obtained from the next
terms of those same explicit rational expressions, is

    [p^2]B_p(lambda_p)=-6Da1^2-30eta a1D^2-2D^3
                                             -3kappa^3D^2/(16zeta).

Here [p^2] denotes the coefficient in the polynomial part at infinity;
the p^4 and p^3 coefficients have just canceled. Multiplying by
-8(p+7)(p+8)/[kappa zeta(p+6)] and using D=-kappa^3 zeta b/8 gives

    Cnorm_p=-3b kappa^2/128 *
       [256a1^2-160eta zeta a1 b kappa^3+b(b-1)kappa^6]p^3
                                                          +O(p^2),
    f_p=b kappa^2[kappa^3(b-1)/8-20eta zeta a1]p^2+O(p),
    s_(p+3)-a_(p+3)lambda_p=3kappa^3 b p/16+O(1).          (49)

The last two terms in the square bracket cancel against the leading
product in (47). The complete physical row therefore has

    Gphys_p=-6a1^2 b kappa^2 p^3+O(p^2).                   (50)

This is a nonzero cubic growth coefficient whenever a1!=0. It is an
exact coefficient statement about the reduced triangular system,
not a divergence estimate. Further correlations with A_(p+3), and
all older amplitudes, still enter the actual row.

For completeness, the next coefficient, including the case a1=0, is

    [p^2]Gphys_p=-b kappa^2/128 *[
       45824a1^2+2eta zeta a1 kappa^3(1600b+1744)
                                 +kappa^6 b(18b^2+b-62)]. (51)

In particular when a1=0 it is -b^2 kappa^8(18b^2+b-62)/128. If this
also vanishes, the exact expression (47), not an assumed generic
coefficient, must be used. No special parameter search is made.
All asymptotic constants here hold with k,kappa,a1,b fixed; they do
not claim uniformity in geometry.

## 6. Finite reconstruction estimates in the actual coefficient norm

Use the Fourier l1 norm for the scalar amplitudes, and the sum of its
values over z,w monomial coefficients for a homogeneous polynomial.
In this norm H_d,C_d,T^aH_d,T^aC_d have norm one whenever the displayed
entire polynomial is nonzero, and multiplication by X has norm at most
one. For an amplitude F supported in |ell|<=M put

    Lambda_M=kappa^2(M^2+1/4), J_M=k^2+Lambda_M.

Equations (6)--(7) give the explicit finite bounds

    ||B0||<=||F||,
    ||B2||<=J_M||F||/[4(q+1)],
    ||B3||<=[kappa Lambda_M(1/4(q+2)+1/8(q+1))+q|a1|]||F||,
    ||B4||<=[J_M^2/[32(q+1)(q+2)]
       +3kappa^2 Lambda_M(1/16(q+3)+1/16(q+2)+1/48(q+1))
       +kappa^2 q Lambda_M/[8(q+1)(q+3)]
                                      +q||g||/zeta]||F||. (52)

The fractions 1/4(q+2) etc in this display mean 1/[4(q+2)].
Every barV term, the actual A_(q+3)H_(q+3), and the later independent
harmonic coefficients must be added back. In particular

    V_q=barV_q+A_q H_q,
    V_(q+1)=barV_(q+1),
    V_(q+2)=barV_(q+2)+B2[A_q],
    V_(q+3)=barV_(q+3)+B3[A_q]+A_(q+3)H_(q+3),
    V_(q+4)=barV_(q+4)+B4[A_q].                             (53)

The subsequent two coefficients are reconstructed by the SAME full
recurrence, with the clean p+3 response and the new A_(q+6)H_(q+6)
retained; equivalently use the exact finite sum (24). There is no
projection of actual polynomials or slices in this reconstruction.
If the original physical chart coefficient is U rather than its
conjugate V, its finite jet reconstruction is also explicit:

    U_d=sum_{j=0}^d binom(2j,j)(kappa X)^j V_(d-j)/4^j,
    ||U_d||<=sum_{j=0}^d kappa^j ||V_(d-j)||.

This follows by the Taylor coefficients of (1-kappa X)^(-1/2). It is
a finite identity and does not assert convergence of the whole V jet.

The transformed amplitude obeys only

    ||A_(q+3)||<=||Atilde_(q+3)||
          +[a_q Lambda_M+|s_q|+|gamma_q| ||g||]||A_q||.     (54)

For M<=Cq and fixed geometry the bracket is O(q), with
a_q~3kappa/(16q). Hence (54) is not a uniform-in-q equivalence of
states. On an angular Fourier strip of width tau, a loss h>0 gives
instead

    ||Scal_q A||_(tau-h)
      <=[a_q kappa^2(1/4+4h^(-2))+|s_q|
                              +|gamma_q| ||g||_tau]||A||_tau. (55)

This follows from |ell|^2 exp(-h|ell|)<=4h^(-2). Iterating fixed strip
losses indefinitely is not authorized by this finite estimate.

The complete nearest older column also has a directly usable finite
bound. If g is supported in |ell|<=r, then

    ||Ncal_p A|| <= [sum_{j=0}^4 |beta_j| Lambda_M^j
       +||g|| sum_{i+j<=2}|m_ij| Lambda_(M+r)^i Lambda_M^j]||A||, (56)

where only the six pairs in (C2) occur. Division by |K_(p+6)| costs
8(p+7)(p+8)/[kappa zeta(p+6)]. For general smooth g, the same finite
statement uses the corresponding finitely many Fourier derivative
norms. Older columns are summed with their actual amplitudes as in
(25); no bound on their total size has been supplied here.

For the cosine model, bandwidth O(d) for the finite actual coefficient
state does not itself require the strict-slope condition. To see this,
retain all possible seed indices s in3N with mu(s)^2=1/4+b(s+1)(s+2)
an integer square. At degree d the support is contained in the union
of intervals

    |ell|<=mu(s)+r floor((d-s)/3), s<=d.                    (57)

This follows by the same degree bookkeeping as the accepted recurrence:
a wall term with h displacements, u fifth factors, comes from degree
j=d-3h-u and shifts frequency by at most ur. Its total excess is
bounded by floor((d-s)/3), since u-h-ceil(u/3)<=0. In the delayed
compatibility row d=l+3, every displacement has h>=1, and when u>=1
the same difference is at most -1; the quartic u=0 case also saves
one block. PDE terms have degree at most l+1 and no shift. The new
kernel of T_l has only the frequencies +/-mu(l), which are added as
new indices s=l, not deleted. Fourier coefficients outside the finite
forcing and this kernel are zero by the actual equation T_lA_l=forcing.
Thus induction proves (57), whenever that finite compatible jet exists.
For a truncated jet this assertion requires its relevant delayed
compatibility rows through degree d+3, not merely its wall equations
through d; a free A_d before that delayed row can be any smooth function.
Since mu(s)<=sqrt(b)(s+3/2)+sqrt(max(1-b,0))/2, the right side is
at most max(sqrt(b),r/3)d+O(1). This provides the frequency scale used
in (54), not a bound on the amplitudes and not a convergence theorem.

The exact radial chain with J restored is

    sum_{a>=0}(-1)^a J^a F T^aH_p/[4^a a!(p+1)_a].         (58)

The denominators in (30),(52),(58) retain both radial exponents. Equation
(58) solves only the Delta_perp+J part. Full curvature, every wall
composition and all free kernels remain in (1)--(4); no Goursat or
arbitrary-input G estimate has been substituted for them.

# Part D0. The complete first-row coefficient norm

Fix an existing origin(q,sigma). Write d_i=q+3i and use the centered
Fourier norm ||F||_(tau,center)=sum_ell|Fhat(ell)|
exp(tau|ell-sigma mu(q)|). In this part K_(i+1,i) denotes the
cone-restricted operator T_(d_(i+1))^(-1) Hcal_(d_i).
The accepted c3b12ad171482057 cone gap is at least
3kappa^2 delta sqrt(b)(i+1)(d_(i+1)+1), as in statement(20).

## 4. A coefficient estimate that closes on the first-neighbor strip

Write Hcal_p=f_p+c_p[L,g]-gamma_p(k^2+lambda_p)g,
lambda_p=-kappa^2b(p+1)(p+2),
c_p=2p(p+4)/[kappa eta zeta(p+3)], gamma_p=4c_p/(p+1).
In this exact model the constant term of R_p(xi) is zero, so the full
background satisfies f_p=lambda_p s_p, where

    s_p=3a1 p(5p^2+30p+37)/[eta zeta(p+3)(p+1)(p+2)]
       -kappa p{3k^2+kappa^2[(b-1)p^2+(18b-6)p+29b+7]}
                                 /[8(p+3)(p+1)(p+2)].

This identity follows by R_p(lambda)=lambda(r2_p lambda+r1_p);
it is not a homogeneous equation for a later amplitude. For p>=3 set

    S_*=27|a1|/zeta+(kappa/8)[k^2/3+kappa^2(
                  |b-1|+|18b-6|/3+(29b+7)/9)],
    M_b=sqrt(5b/4+1/64), E=|epsilon|exp(tau' r),
    H_*=(5/4)kappa^2 b S_*
       +(2kappa E/zeta)(r^2/4+2r M_b)
       +(8E/(kappa zeta))(k^2/16+5kappa^2 b/4),
    C1=H_*/[3kappa^2 delta sqrt(b)].

The elementary inequalities used here are

    |s_p|<=S_*, |c_p|<=2(p+1)/(kappa zeta),
    |gamma_p|<=8/(kappa zeta), mu(p)<=M_b(p+1).

For the first bound, (5p^2+30p+37)/[(p+1)(p+2)]<=9 for p>=3;
the remaining terms follow from p/(p+3)<=1 and p>=3.
In the Fourier norm centered at the seed frequency, multiplication by
g costs E. The full commutator costs
kappa^2 E[r^2+2r M_b(p+1)]. Consequently

    ||Hcal_p F||_(tau',center)<=H_*(p+1)^2||F||_(tau',center). (12)

This includes f_p and ALL fifth-wall terms. By that cone gap, the first-neighbor
edge p=d_i to d_(i+1) obeys

    ||K_(i+1,i)||<=C1(q+3i+1)/(i+1).                    (13)

Retaining this strip alone in the positive path sum gives coefficients
bounded by

    (3C1)^j ((q+1)/3)_j/j!.

Its radius-weighted sum is therefore at most

    (1-3C1 rho^3)^(-(q+1)/3), 3C1 rho^3<1.            (14)

This is exponential in q, so a fixed input-radius/strip margin can
absorb it. It proves that the familiar O(q) first transfer is NOT by
itself an obstruction: the origin-dependent j denominator is essential.
Equation (14) estimates a component of the full path sum. It is not
asserted for the complete system after omitting the other strips.

# Part D. The complete next cosine row

Use the notation of Parts A--C, p in3N, g=epsilon cos(r theta), and write
lambda=lambda_p, J=k^2+lambda, nu=lambda/kappa^2-1/4.
The input to the reduced operator is exp(iell theta); ell is NOT
replaced by +/-mu(p). Right division, not a homogeneous assumption,
has already reduced the amplitude derivative order to one.

Let zeta=sin(alpha), eta=cos(3alpha), P_j=p+j and

    c_p=2pP4/(kappa eta zeta P3), gamma_p=4c_p/P1,
    a_u=3kappa u(u+7)/[16(u+1)(u+2)(u+3)],
    f_p=lambda_p s_p.

The complete s_p is printed in the first-row estimate in Part D0 of this proof. Define the six
coefficients, with a2=eta a1-kappa^3 zeta b/8,

    m20=-3eta kappa p/(32P5 P7 P8),
    m11=-eta kappa p(3p+5)/(64P1 P2 P8),
    m02= eta kappa p/(16P1 P2),

    m10=eta kappa p[kappa^2 P4 P11-3k^2]/(32P5 P7 P8)
                       +zeta pP4(2a1+eta a2)/(2P5 P8),

    m01=-eta kappa^3 p(p-2)P5/(32P1 P2 P4)
       +eta kappa k^2p(p+27)/(64P1 P2 P8)
       +zeta a1p(p-5)P5/(6P1 P4)-eta zeta a2pP5/(6P1),

    m00=zeta p k^2a1(p^4+19p^3+69p^2-181p-904)/(6P1 P4 P5 P8)
       -eta zeta p k^2a2(p^3+15p^2+90p+188)/(6P1 P5 P8).       (C1)

They multiply L^2g,LgL,gL^2,Lg,gL,g respectively in the full Ncal_p.
The background B_p(lambda) is the polynomial in Part B(C3)--(C4),
and its exact finite extractor is Part A(27)--(28).

## Five exact Fourier shifts

Write Bred_(p+6,p) exp(iell theta)
=sum_(h=-2)^2 Z_(p,h)(ell) exp(i(ell+hr)theta).

The zero shift is

    Z_(p,0)(ell)=Gphys_p+
       8epsilon^2 pP7/(zeta^2 P6)
          [r^2+4k^2/(kappa^2P1)-4bP2],                         (C2)

where Gphys_p is the full rational expression in Part C(47).
There is no ell term in (C2). The two quadratic shifts are

    Z_(p,+/-2)(ell)=4epsilon^2 pP7/(zeta^2 P6)
         [r^2+4k^2/(kappa^2P1)-4bP2+/-2r ell].                 (C3)

For h=+/-1 put s=hr and define

    U_s=lambda-kappa^2s^2-2kappa^2s ell,
    W_s=lambda^2-(6lambda kappa^2-kappa^4)s^2+kappa^4s^4
                                +(-4lambda kappa^2s+4kappa^4s^3)ell,
    N_s=m20 W_s+(m11 lambda+m10)U_s
                                   +m02 lambda^2+m01 lambda+m00,
    u_s=-c_p kappa^2s^2-gamma_p J,
    v_s=2i c_p kappa^2s,
    S_s=(s_(p+3)-a_(p+3)lambda)(u_s+iell v_s)
      -a_(p+3)kappa^2[-s^2u_s+2i nu s v_s
                                  +iell(2i s u_s-s^2v_s)]
      -gamma_(p+3)f_p.

Then the complete linear shifts are

    Z_(p,h)(ell)=(epsilon/2)
          [-8P7 P8 N_s/(kappa zeta P6)+S_s], h=+/-1.           (C4)

These formulas preserve all six noncommuting words. To derive them,
apply the explicit right remainders

    Rem_p(Lg) -> U_s,
    Rem_p(LgL) -> lambda U_s,
    Rem_p(L^2g) -> W_s,
    Rem_p(gL) -> lambda, Rem_p(gL^2) -> lambda^2

to exp(iell theta), after stripping off the factor epsilon/2 and the
frequency shift. For Scal_(p+3) Hcal_p use h0+h1 d_theta and its
complete right-remainder formula(44). On the linear shift its two
coefficient functions become u_s exp(is theta), v_s exp(is theta),
which gives S_s. The term -gamma_(p+3) f_p is retained. The only
quadratic part is -gamma_(p+3)g Hcal_p^g; expanding g^2 and gg' gives
(C2)--(C3). Thus no g'', g''', g'''' or g^2 term has been omitted.

## A full-row norm with a singled-out cubic scalar term

Write Z_(p,h)(ell)=u_h(p)+ell v_h(p). Let D6(p)=P1 P2 P3 P4 P5 P6.
The exact expressions above have the following degree properties:

    D6[p] [u_0(p)+6a1^2 b kappa^2p^3] has degree <=8,
    v_0=0,
    D6[p] u_h(p) has degree <=8 and D6[p] v_h(p) degree <=7
                                               for h=+/-1,+/-2. (C5)

Here D6[p] means multiplication by D6(p). This is a statement about
explicit scalar polynomials, after a2 has its actual value. A compact
check of the highest surviving powers is the following table. For
h=+/-1 or +/-2 the two columns are [p^2]u_h and [p]v_h, respectively:

    h=+/-1:
      b epsilon kappa[2544a1-eta sqrt(3)kappa^3(39b+12r^2-14)]/24,
      -h epsilon kappa r[336a1-25eta sqrt(3)b kappa^3]/12;

    h=+/-2:
      -16b epsilon^2/zeta^2,
       4h epsilon^2r/zeta^2.                                (C6)

For h=0, the cubic coefficient is -6a1^2 b kappa^2, and its quadratic
coefficient is

    -b kappa^2[45824a1^2+2eta zeta a1 kappa^3(1600b+1744)
                         +kappa^6 b(18b^2+b-62)]/128
                         -32epsilon^2b/zeta^2.               (C7)

For checking (C5) without an asymptotic convention: multiply (C4) by
D6, insert (C1), lambda=-kappa^2bP1P2, and the printed s_p. Every
denominator in p cancels. The coefficients above degree8 in its
ell-constant part and degree7 in its ell-linear part are zero; the
top remaining coefficients are (C6). For h=0 this cancellation is
the background computation(48)--(51) plus the exact polynomial(C2).
For h=+/-2 it follows directly by multiplying(C3). These finite
polynomial identities, together with the full formulas(C1)--(C4),
specify the coefficient identities in written form for both eta signs.

Let U_h and V_h be the sums of absolute coefficients of the polynomials
in (C5), with the cubic scalar subtracted for h=0. These are explicit
finite constants in the fixed geometry, r,epsilon,k,kappa. Put

    M_b=sqrt(5b/4+1/64),
    B2=sum_(h=-2)^2 exp(tau'|h|r)[U_h+M_b V_h].              (C8)

Because D6(p)>=p^6 for p>=1, the constant and ell-linear remainders
are bounded by U_h p^2 and V_h p. For |ell|<=mu(p)<=M_b(p+1), this
gives the full operator estimate

    ||[Bred_(p+6,p)+6a1^2 b kappa^2p^3 I]F||_(tau',center)
           <=B2(p+1)^2||F||_(tau',center).                 (C9)

All FIVE shifts are included. This singles out the exact cubic scalar
family responsible for the absolute-path obstruction; it does not
claim that family is a lower bound on actual solutions.

When a1=0, define C2=B2/[3kappa^2 delta sqrt(b)] and use C1 from
Part D0. The positive path sum retaining the h=1 and h=2
INHERITED-DEGREE strips then has generating majorant

    exp{(q+1) integral_0^z
             (C1+C2t)/(1-3C1t-3C2t^2) dt},
                 3(C1 z+C2 z^2)<1.                       (C10)

The integral identity follows by multiplying the exact positive
recurrence by z^j: zU'=(C1z+C2z^2)[(q+1)U+3zU']. This yields an
exponential-in-q estimate for those two strips with the full cosine
model. It says nothing yet about degree gaps >=9 or reconstruction
of nonresonant pure coefficients. The uniform full canonical column
bound remains unproved even in this subcase.

# Part E. Correlated older loads and retained residual coordinates

For q a positive multiple of three, use L=kappa^2(d_theta^2+1/4),
lambda_q=-kappa^2 b(q+1)(q+2), T_q=L-lambda_q,
sigma_q=cos(q alpha), eta=cos(3alpha), zeta=sin(alpha), and

    K_q=sigma_q kappa zeta q/[8(q+1)(q+2)],
    Delta_q=lambda_q-lambda_(q+3)=6kappa^2 b(q+3),
    S_q=-a_q L+s_q-gamma_q g,
    a_q=3kappa q(q+7)/[16(q+1)(q+2)(q+3)],
    c_q=2q(q+4)/[kappa eta zeta(q+3)], gamma_q=4c_q/(q+1),
    H_q=f_q+c_q[L,g]-gamma_q(k^2+lambda_q)g.

Here a_q is an operator coefficient and is unrelated to the constant
first-wall coefficient a1. The scalar s_q and f_q are the complete
finite-algebra expressions. R=R_q^0 and C=C_q^old are the exact residuals of
the same inherited state, not separately chosen loads. Write A=A_q,
B=A_(q+3), K=K_q, K+=K_(q+3). The two complete rows are

    T_q A=-R/K,
    T_(q+3)B=H_q A-S_q R/K-C/K+.

These include the entire earlier radial, harmonic, curvature and wall
composition state through the finite source extractor. For q=3 that
earlier sum is empty; for later q it is not replaced by zero.

## Reusing the actual first row

The prior transform Btilde=B-S_q A gives

    T_(q+3)Btilde=
      [a_q Delta_q L+(f_q-Delta_q s_q)
       +(c_q+gamma_q)[L,g]
       +gamma_q(Delta_q-k^2-lambda_q)g]A-C/K+.

Substitute the ACTUAL equation LA=lambda_q A-R/K. The result is

    T_(q+3)Btilde=
      [f_q-Delta_q s_q+a_q Delta_q lambda_q]A
      +(c_q+gamma_q)[L,g]A
      +gamma_q(Delta_q-k^2-lambda_q)gA-Chat/K+,

    Chat=C+beta_q R,
    beta_q=(K+/K)a_q Delta_q
      =eta 9kappa^3 b(q+3)(q+7)/[8(q+4)(q+5)].

The ratio uses sigma_(q+3)=eta sigma_q, so both signs are retained.
The factor beta_q has limit eta 9kappa^3 b/8. The operation moves a
derivative into a correlated old residual; it does not annihilate it.
This proves the displayed source identity directly.

## Keeping the residual as a coordinate

Set alpha_q=a_q/K=3(q+7)/[2sigma_q zeta(q+3)] and Bhat=B-alpha_q R.
Since alpha_q is independent of theta,

    T_(q+3)Bhat=H_q A-Cbar/K+,
    Cbar=C+(K+/K)(s_q-gamma_q g-a_q lambda_(q+3))R.

Indeed S_q+a_q T_(q+3)=s_q-gamma_q g-a_q lambda_(q+3), so the
derivatives of R cancel exactly. The commutator remains inside H_q A.
For m_q=-a_q lambda_q+s_q-gamma_q g,

    Bhat=Btilde+m_q A,
    Cbar=Chat+(K+/K)m_q R.

The equality |alpha_q|<=5/(2zeta) follows from q>=3. For any scalar
norm, the sum-norm maps (B,R)<->(Bhat,R) therefore have norms at most
1+5/(2zeta), uniformly in q. This proves the displayed enlarged-pair reconstruction. It controls neither R nor Cbar nor
the other coefficients of V. In particular replacing R by zero would
invalidate the calculation for a general later amplitude.

At a weighted sequence level the same map remains bounded if B and
its paired R both carry the weight rho^(q+3). It still provides no
estimate from kernel inputs to that enlarged state. The full-cutoff
investigation below retains this unpaid map explicitly.

There is a useful conditional sequence bound once the actual amplitudes
are controlled. On the accepted strict-slope family the full degree-q
support has |ell|<=mu(q). Since R_q^0=-K_q T_q A_q, its multiplier obeys

    ||R_q^0||_tau<=C_R q ||A_q||_tau,
    C_R=kappa^3 zeta(b+1/80)/8, q>=3.                       (6)

Indeed |K_q| kappa^2 mu(q)^2
=kappa^3 zeta q[b+1/(4(q+1)(q+2))]/8, and
(q+1)(q+2)>=20. Thus for any s>rho>0,

    sum_q rho^(q+3)||R_q^0||_tau
      <=C_R rho^3/[exp(1)log(s/rho)]
                                *sum_q s^q||A_q||_tau.     (7)

For every q, q exp(-q log(s/rho))<=1/[exp(1)log(s/rho)]; summing
proves (7) with a constant independent of the cutoff. This pays one
fixed radius loss for the residual coordinate, conditional on an
analytic amplitude bound. It is not iterated at every row. The latter
amplitude bound from all kernel inputs, and all remaining pure
coefficients of V, are still unpaid. This neither treats R as free nor
declares it small; it quantifies its relation to the actual A state.

# Part F. Signed analytic coordinate and first-wall reduction

## 1. Fixed objects and the complete two-residual block

Let k,kappa>0, alpha in {pi/3,2pi/3}, eta=cos(3alpha),
zeta=sin(alpha), theta in R/(2pi Z), and g(theta)=epsilon cos(r theta),
where epsilon is real and r is a positive integer. Let a=a1 and a2 be
real, D=a2-eta a<0, b=-8D/(kappa^3 zeta),
mu(x)=sqrt(1/4+b(x+1)(x+2)), and

    L=kappa^2(partial_theta^2+1/4),
    lambda_p=-kappa^2 b(p+1)(p+2), T_p=L-lambda_p,
    K_p=cos(p alpha)kappa zeta p/[8(p+1)(p+2)].

All indices p,q in amplitude matrices are positive multiples of three.
The exact original transverse PDE and walls are

    4 V_zw+[k^2+(1-kappa(z+w)/2)^(-2)L]V=0,
    z_i=e^(i phi_i)(t+i f_i), w_i=e^(-i phi_i)(t-i f_i),
    phi_1=0, phi_2=alpha, f_1=a t^4, f_2=a2 t^4+g t^5.

The variables z,w are independent complex variables; on the real plane
they are X+iY,X-iY. Fix an EXISTING admissible origin
n in {3,6,9,...} with mu(n) a positive integer and the strict slope
mu'(x)>=r/3+delta, delta>0,
for all x>=n. Every later admissible kernel input of both signs stays
in the full product of fact c3b12ad171482057.

Write the pure part of a complete formal solution as

    H=pi V=sum_(d>=n)(h_d^+ z^d+h_d^- w^d),
    C_d=h_d^++h_d^-, A_d=i(h_d^+-h_d^-).

At resonant d, A_d is the canonical harmonic amplitude because the
mixed-monomial inverse has no pure terms. At nonresonant d these are
just defined pure coefficient functions. No constant is present since
n>=3. The notation C_d here denotes a coefficient, not the polynomial
(z^d+w^d)/2; write mathsf C_d=(z^d+w^d)/2 and
H_d=(z^d-w^d)/(2i) for the harmonic polynomials. For any series
F=sum f_(u,v,ell)z^u w^v exp(iell theta), the coefficient norm used
below is ||F||_(rho,tau)=sum |f_(u,v,ell)|rho^(u+v)exp(tau|ell|).
For a scalar theta function, ||.||_tau is its weighted Fourier l1 norm.
The same definitions apply in other displayed transverse variables.

For one actual residual block put A=A_q, B=A_(q+3),
R=R_q^0, C=C_q^old, with R and C extracted from the SAME complete
older polynomial list using both walls and the full PDE. The clean
column coefficients give

    T_q A=-R/K_q,
    T_(q+3) B=Hcal_q A-S_q R/K_q-C/K_(q+3),                (1)

where

    S_q=-a_q L+s_q-gamma_q g,
    a_q=3kappa q(q+7)/[16(q+1)(q+2)(q+3)],
    c_q=2q(q+4)/[kappa eta zeta(q+3)], gamma_q=4c_q/(q+1),
    Hcal_q=f_q+c_q[L,g]-gamma_q(k^2+lambda_q)g,
    f_q=lambda_q s_q,
    s_q=3a q(5q^2+30q+37)/[eta zeta(q+3)(q+1)(q+2)]
      -kappa q{3k^2+kappa^2[(b-1)q^2+(18b-6)q+29b+7]}
                                          /[8(q+3)(q+1)(q+2)].

These formulas, including their finite off-compatibility extraction,
are proved in Part A of this proof (1)--(19). They are proved in Parts A--E of this same proof.

On an origin cone at a later degree, write G_q for division by T_q
ONLY at its strictly positive cone multipliers. Substitution in (1),
BEFORE taking absolute values, gives the complete transfer

    B=-G_(q+3){(Hcal_q G_q+S_q)R/K_q+C/K_(q+3)}.          (2)

If a free homogeneous amplitude is present, its contribution to A and
G_(q+3)Hcal_q A is added explicitly; G_q is never applied at that zero
mode. Formula (2) displays the complete correlated pair (R,C), rather
than making them independent inputs. For a single origin column the
origin equation has R=0, T_q A=0 and A=e^(i sigma mu(q)theta),
sigma in {+1,-1}; no inverse at that origin is required.

Let Dcal=diag(T_p), and define the complete raw matrix Braw by the
finite clean response U_(d,p) from the accepted recurrence, with every
resonant harmonic amplitude except its initial A_p set to zero and
with resonant residuals RETAINED. Thus

    V_d=sum_(p<=d)U_(d,p)A_p,
    Eraw=(Dcal-Braw)A.

Descending right division and replacement of each quotient times
T_p A_p by its ENTIRE earlier residual gives Bred. If Q is the actual
strictly lower quotient matrix from those row operations, then

    Eraw=(I-Q)Ered, Ered=(Dcal-Bred)A.                   (3)

This follows by induction over each finite row operation and preserves
operator order. Hence raw forcing Fraw and reduced forcing Fred obey
Fraw=(I-Q)Fred. On future rows after a fixed origin is split off,

    (Dcal-Braw_+)^(-1)fraw
       =(Dcal-Bred_+)^(-1)fred,
    fraw=(I-Q_+)fred.                                  (4)

All inverses in (4) are finite triangular cone inverses. The origin
column is included in fraw and fred; any term proportional to its
residual is zero because T_q A_q=0. A norm bound for I-Q is not being
asserted. The identity does not allow one to keep fraw unchanged while
replacing Braw by Bred.

For two successive steps from an origin p, the complete signed
amplitude at p+6 is

    G_(p+6){Bred_(p+6,p)+Hcal_(p+3)G_(p+3)Hcal_p}A_p.    (5)

Indeed Braw_(p+3,p)=Hcal_p+S_p T_p. Substitution of the ENTIRE
p+3 equation in Braw_(p+6,p+3) supplies S_(p+3)Hcal_p and its
older-load companions. Right division modulo T_p supplies precisely
Bred_(p+6,p). This is the direct gap-six path plus the two gap-three
paths, with intermediate Fourier sums performed before the norm.
For a later actual A_p the terms containing T_p A_p become its full
older forcing; they are not set to zero.

## 2. An exact analytic change of the EXISTING walls

Define two one-variable polynomial maps and their inverse germs by

    Phi_+(xi)=xi+i a xi^4, Phi_-(upsilon)=upsilon-i a upsilon^4,
    Psi_+=Phi_+^(-1), Psi_-=Phi_-^(-1).

Set W(theta,xi,upsilon)=V(theta,Phi_+(xi),Phi_-(upsilon)).
The first original wall becomes xi=upsilon=t EXACTLY. This is a change
of coordinates on the same wall, not a new seed or a=0 model.
The second original wall is retained in the exact parametrization

    xi_2=Psi_+(e^(i alpha)(t+i a2 t^4+i g t^5)),
    upsilon_2=Psi_-(e^(-i alpha)(t-i a2 t^4-i g t^5)).     (6)

It has leading terms

    xi_2=e^(i alpha)[t+iD t^4+i g t^5]+O(t^7),
    upsilon_2=e^(-i alpha)[t-iD t^4-i g t^5]+O(t^7),

because e^(3i alpha)=eta. The O(t^7) terms are NOT dropped: (6)
defines them all, with every power of g and its Fourier shifts.

The chain rule gives the complete transformed PDE

    4 W_(xi upsilon)+[A(xi,upsilon)+B(xi,upsilon)L]W=0,   (7)
    J_Phi=Phi_+'(xi)Phi_-'(upsilon),
    A=k^2 J_Phi,
    B=J_Phi[1-kappa(Phi_+(xi)+Phi_-(upsilon))/2]^(-2).

There are no omitted theta derivatives of Phi: a is constant. In
particular neither B nor the complete second wall in (6) is the old
a=0 operator. Their higher coefficients keep all dependence on a.

Separate-variable substitution preserves the mixed ideal (zw): a
monomial with both exponents positive still has both positive. Thus

    pi W=h^+(theta,Phi_+(xi))+h^-(theta,Phi_-(upsilon)),  (8)

where h^+(theta,z)=sum h_d^+ z^d and similarly for h^-.
Both pure outputs are controlled; no bound on just their difference
is substituted for (8). At the full formal level the inverse is the
same separate-variable substitution by Psi_+,Psi_-.

For the coefficient l1 norm at transverse radius s and angular strip
tau, (8) and the full substitution satisfy, at every finite cutoff N,

    ||W_<=N||_(s,tau)<=||V_<=N||_(s+|a|s^4,tau),
    ||pi W_<=N||_(s,tau)<=||pi V_<=N||_(s+|a|s^4,tau).  (9)

This follows by binomial expansion and the Banach-algebra convolution
inequality; degree never decreases, so discarded higher coefficients
cannot contribute to the cutoff. The same proof handles each canonical
column separately, with no constant depending on its origin q.

For an explicit inverse bound, choose u>0 with |a|u^3<1/4 and
0<s<=u-|a|u^4. The inverse series have nonnegative absolute majorant
P(s) solving P=s+|a|P^4, with P(s)<=u. One can establish convergence
without assuming an inverse-series formula: start P_0=s and iterate
P_(j+1)=s+|a|P_j^4. These have nonnegative coefficients, increase
coefficientwise, and remain <=u at s by induction. Each coefficient
stabilizes to the unique formal fixed-point coefficient. Monotone
summation therefore yields the convergent fixed-point series with
norm <=u. The signed inverse equation Psi=z-(+/-i a)Psi^4 has
absolute coefficients bounded by this series. Consequently

    ||V_<=N||_(s,tau)<=||W_<=N||_(u,tau),
    ||pi V_<=N||_(s,tau)<=||pi W_<=N||_(u,tau).          (10)

The analytic inverse exists on these discs: its formal identity with
Phi becomes an identity of absolutely convergent series. Moreover
|Phi_+'-1|<=4|a|u^3<1 and likewise for Phi_- on the u-disc;
integrating the derivative along a segment proves injectivity there.
The real slice is preserved since Phi_- is the conjugate of Phi_+.

Equations (9)--(10) are fixed-radius, cutoff-independent estimates.
Thus the target bound for BOTH pure canonical columns holds after
some fixed positive radius loss in the original coordinates if and
only if it does in these transformed coordinates. The input kernel
weights R^q exp(tau mu(q)) are unchanged. This is an equivalence of
the estimates, not a proof that either holds.

The formal input array itself is unchanged: substitution has identity
linear part, changes transverse degree only by multiples of three,
and changes no theta frequency. Each accepted origin cone is preserved
both forwards and backwards. The Fourier modes +/-mu(q) at degree q
still receive no contribution from lower origins by strict separation.
Thus all independent kernel coordinates of both signs survive exactly.

## 3. Exact all-order signed binomial coefficients

Let tilde h_d^+,tilde h_d^- be the pure coefficients of W. Equation
(8) gives the finite formula

    tilde h_d^+ = sum_(p+3j=d) binom(p,j)(i a)^j h_p^+,
    tilde h_d^- = sum_(p+3j=d) binom(p,j)(-i a)^j h_p^- . (11)

Here p>=1,j>=0 and binom(p,j)=0 for j>p. The inverse formula is

    h_d^+ = sum_(p+3j=d) (p/d)binom(d+j-1,j)(-i a)^j tilde h_p^+,
    h_d^- = sum_(p+3j=d) (p/d)binom(d+j-1,j)( i a)^j tilde h_p^- . (12)

For completeness, for Phi(t)=t(1+c t^3) and Psi=Phi^(-1), the
coefficient identity follows by a formal residue substitution:

    [z^d]Psi(z)^p
      =Res_t t^p Phi'(t)Phi(t)^(-d-1)dt
      =(p/d)Res_t t^(p-1)Phi(t)^(-d)dt
      =(p/d)[t^(d-p)](1+c t^3)^(-d).

The middle equality is the fact that the residue of the derivative
of t^p Phi(t)^(-d) is zero. Expanding the negative integer power
gives (12). Formal residue substitution for a tangent-to-identity
series can be checked first on Laurent monomials: only exponent -1
has nonzero residue, and for other exponents the substituted form is
an exact derivative. Every required coefficient is a finite sum.

Hence (11) and (12) are mutual finite triangular inverses. Products
of individual quartic edges are not the coefficients of this inverse;
the binomial sums and their signs are essential. The radius bounds
(9)--(10) control these complete sums even though their individual
coefficients contain arbitrarily high powers of the starting degree.

## 4. The exact cancellation of the cubic gap-six term

Use the complete clean responses U_(d,p), including all mixed PDE
terms, to express the resonant amplitudes of W as

    tilde A=M A, M_(p,p)=I.

This is a finite lower triangular differential-operator matrix at each
cutoff. It is defined on the FULL coefficient state by (11); it is
not an arbitrary-load analytic inverse. The original clean p column
has pure coefficients C_p=0, A_p=F and

    C_(p+3)=-a p F, A_(p+3)=0.

The first equality at p+3 follows directly from the first wall:
the only shifted trace is a partial_Y(F H_p)=a p F. The PDE source
there is -2kappa X(LF)H_p, which is odd under Y->-Y. The canonical
mixed inverse I commutes with interchange z<->w, so its particular
solution is also odd in Y and has value zero at v1=(1,0). The first
wall therefore fixes its pure cosine coefficient at -a p F; the
particular solution itself has no pure terms. Formula (11) then gives

    M_(p+3,p)=0,
    M_(p+6,p)=m_p I, m_p=a^2 p(p+7)/2.                  (13)

Indeed the j=1 contribution to tilde A_(p+6) is
-a(p+3)C_(p+3)=a^2 p(p+3)F, and the j=2 contribution is
-a^2 binom(p,2)A_p. Their sum is exactly m_p F. No equation
T_p F=0 was used in deriving (13).

Transform both the amplitude state and its entire reduced residual:

    tilde A=M A, tilde E=M Ered, tilde F=M Fred,
    tilde E=(Dcal-Bstar)tilde A,
    Bstar=([Dcal,M]+M Bred)M^(-1).                     (14)

All matrices in (14) are finite at cutoff; products keep their order.
It follows simply by inserting A=M^(-1)tilde A. It is an ALL-ORDER
identity, including all older columns and all forcing transformations.
Together with (3), the original residual is

    Eraw=(I-Q)M^(-1)tilde E.                            (15)

Because the first off-diagonal of M is zero, (13)--(14) imply

    Bstar_(p+3,p)=Hcal_p,
    Bstar_(p+6,p)=Bred_(p+6,p)+m_p(T_(p+6)-T_p)
       =Bred_(p+6,p)+3a^2 kappa^2 b p(p+7)(2p+9)I.      (16)

The extra term containing T_p A_p is NOT discarded: it is already
in M Ered on the left of (14) and in M Fred for nonzero forcing.
This is why (16) is valid on every actual later state, not only at a
homogeneous origin. Treating it as a change of A alone would miss the
covariant old-source term m_p Ered_p.

The complete gap-six cosine row has five shifts -2r,-r,0,r,2r.
Its zero-shift scalar is

    Z_p=Gphys_p+8epsilon^2 p(p+7)/[zeta^2(p+6)]
         [r^2+4k^2/(kappa^2(p+1))-4b(p+2)],
    Gphys_p=-6a^2 b kappa^2 p^3+O(p^2).                (17)

Its complete nonzero shifts, not only their principal terms, are the
finite rational formulas in the this proof's
Part D of this proof (C1)--(C4); those derive from the full ninth
residual (27)--(28) and eleven words of finite-algebra. Equation (16) adds
only the displayed scalar zero shift. It retains all four other
shifts and all g terms. Since

    3a^2 kappa^2 b p(p+7)(2p+9)
      =a^2 kappa^2 b(6p^3+69p^2+189p),                 (18)

the ENTIRE cubic scalar in (17) cancels exactly. This identifies a
specific signed coordinate cancellation of the term underlying the
full-row factorial absolute-path subfamily. It does not supply an
actual-field lower bound or a full analytic estimate.

The all-order formula (14), rather than removing a1 from the model,
is essential: higher rows retain the transformed PDE and every term
of the second wall (6). Uniform bounds for those rows and for the
complete two-component pure transfer remain to be proved.

## 5. A full first-wall solution operator with a signed integral estimate

The straight first wall permits an all-order grouping of the two
diagonal integrals. This section proves the grouping and estimate
internally for the complete PDE and first wall.

For one theta frequency ell, let

    c_ell(xi,upsilon)=A(xi,upsilon)
                 +kappa^2(1/4-ell^2)B(xi,upsilon),
    (R F)(xi,upsilon)=1/4 int_(upsilon)^xi ds int_0^upsilon dt F(s,t).

Integrals are coefficientwise polynomial antiderivatives initially.
Given a pure function h(theta,xi) vanishing at xi=0, there is exactly
one formal solution of (7) with W(theta,xi,0)=h(theta,xi) and
W(theta,t,t)=0. It is

    S_ell h_ell=sum_(j>=0)(-R c_ell)^j
                                      [h_ell(xi)-h_ell(upsilon)]. (19)

Indeed integrating (7) gives W=h(xi)+k(upsilon)-I(c W).
The first wall implies k(upsilon)=-h(upsilon)+I(c W)(upsilon,upsilon).
Subtracting these integrals BEFORE absolute values gives exactly
W=h(xi)-h(upsilon)-R(c W). The operator R increases total degree
by two and multiplication by c does not decrease it, so the formal
solution is unique by induction. Conversely (19) has the specified
pure plus trace and diagonal trace; differentiating twice gives (7).
This explicitly determines the OTHER pure coefficient as well.

The following positivity argument controls the complete signed
integral, despite its moving lower limit. Put x=xi-upsilon,y=upsilon,
and F#(x,y)=F(x+y,y). For nonnegative integers A0,B0,

    (R[(xi-upsilon)^A0 upsilon^B0])#
      =sum_(v=0)^A0 binom(A0,v)(A0-v)!B0!
          *x^(v+1)y^(A0-v+B0+1)
                         /[4(v+1)(A0-v+B0+1)!].        (20)

To verify it, substitute s=y+u,t=v0 and expand
(u+y-v0)^A0. The integral in v0 is
int_0^y (y-v0)^(A0-v)v0^B0 dv0
 =(A0-v)!B0! y^(A0-v+B0+1)/(A0-v+B0+1)!.
This last equality follows by repeated integration by parts; it is
valid also when either exponent is zero. Integration of u^v gives
x^(v+1)/(v+1). All coefficients in (20) are nonnegative.

Consequently, in x,y coefficients, R is a positive operator, and
coefficientwise absolute values of each term of (19) are dominated
by iterating R against |c_ell#| and

    sum_(p>=1)|h_(p,ell)|[(x+y)^p-y^p].

Fix rho>0 so small that, with t0=4rho,

    kappa(t0+|a|t0^4)<1.

Set

    J_rho=(1+4|a|t0^3)^2,
    B_rho=[1-kappa(t0+|a|t0^4)]^(-2),
    M_ell=J_rho[k^2+kappa^2 B_rho(ell^2+1/4)].          (21)

At x-radius3rho,y-radius rho, xi=x+y has coefficient norm4rho
and upsilon=y has norm rho. The Banach-algebra bounds in (7) therefore
give ||c_ell#||_(3rho,rho)<=M_ell. In particular |c_ell#|(x,y)<=M_ell
whenever x,y>=0, x<=3rho,y<=rho.

Consider the real triangle 0<=upsilon<=xi<=3rho with upsilon<=rho.
Every point (s,t) in the integration rectangle defining R at a point
of this triangle remains in the same triangle. Since the coefficient
majorants in x,y and their integrals are nonnegative there, replacing
|c_ell#| by M_ell at EACH point bounds the j-fold iterate by
M_ell^j times the j-fold constant-coefficient operator. This is a
pointwise domination on that entire triangle, proved by induction
on j. It does not assert coefficientwise domination by a constant.

For the constant-coefficient operator, xi^p-upsilon^p is antisymmetric
under interchange of xi and upsilon. Its double integral over a square
is zero; its ordinary mixed double integral is still antisymmetric.
It follows at every iterate that R^j=I^j on this input. Thus

    R^j(xi^p-upsilon^p)
      =[xi^(p+j)upsilon^j-xi^j upsilon^(p+j)]
                                      /[4^j j!(p+1)_j]. (22)

Equation (22) also follows directly from the mixed-monomial inverse.
It is nonnegative on the triangle. Evaluate the preceding majorant
at xi=3rho,upsilon=rho, that is x=2rho,y=rho. Finally, substitution
x=xi-upsilon,y=upsilon bounds the coefficient norm at equal original
radii rho by the x,y coefficient norm at 2rho,rho. This proves

    ||S_ell h_ell||_rho
      <=sum_(p>=1)|h_(p,ell)|(3rho)^p
          sum_(j>=0)(3 M_ell rho^2/4)^j/[j!(p+1)_j].     (23)

Every step also applies to finite truncations. In that case extend
the finite input polynomial in (19), bound its full output, and keep
only output degrees <=N. Those degrees agree with the original formal
solution because R increases degree. No constant depends on N or p.

The two-factorial bound (p+1)_j>=j!, together with
binom(2j,j)<=4^j, implies

    sum_j X^j/[j!(p+1)_j]<=exp(2sqrt(X)).

Define

    Sigma_rho=sqrt(3)rho kappa sqrt(J_rho B_rho),
    C_rho=exp(sqrt(3)rho k sqrt(J_rho)+Sigma_rho/2).

The square-root triangle inequality in (21) gives, for tau>Sigma_rho,

    ||S h||_(rho,tau-Sigma_rho)
                        <=C_rho ||h||_(3rho,tau).       (24)

This is an all-frequency analytic first-wall solution estimate for
the FULL transformed coefficient. It bounds W, both pure outputs and
all mixed coefficients at once. Termwise derivatives are legitimate
on smaller polydiscs/strips by their geometric/exponential margins.
Its inverse on this solution space is restriction W->W(xi,0), whose
coefficient norm is at most one at a fixed radius and strip.

There is a sharper version on the actual degree-frequency bandwidth.
Suppose h vanishes below n and |ell|<=mu(p) in its coefficient of xi^p.
Put beta=sqrt(b), c_b=3beta/2+1/2 and

    chi1_rho=3rho^2 J_rho kappa^2 B_rho b/4,
    D1_(rho,n)=3rho^2 J_rho[k^2+kappa^2 B_rho/2]/[4(n+1)]
                                                        +2chi1_rho.

Using (p+1)_j>=(p+1)^j in (23) gives an exponential of
3 M_ell rho^2/[4(p+1)]. On the printed bandwidth this is at most
D1_(rho,n)+chi1_rho p. Also mu(p)<=beta p+c_b. Hence for tau>=0,

    ||S h||_(rho,tau)
      <=exp(D1_(rho,n)+c_b tau)
                  ||h||_(3rho exp(chi1_rho+beta tau),0). (25)

Thus a single pure axis function controls the entire first-wall/PDE
solution after one fixed radius loss. This does not say that the
canonical axis functions selected by the SECOND wall obey such a bound.

## 6. One exact scalar second-wall equation and the remaining columns

Keep the full parametrization (6) and define

    Bwall h=(S h)(theta,xi_2(theta,t),upsilon_2(theta,t)). (26)

Equations (19),(6),(26) define this operator to ALL orders. In expanded
form its first term is h(theta,xi_2)-h(theta,upsilon_2), and its remaining
terms are the entire signed sum

    sum_(j>=1)(-R c)^j[h(xi)-h(upsilon)]
                               evaluated at (xi_2,upsilon_2). (27)

In (27) each theta derivative acts before evaluation on the wall;
evaluation then contributes the exact g-dependent Fourier convolution.
No g coefficient, quotient, older column or residual has been removed.
The equation Bwall h=0 is equivalent to the original full two-wall
formal system via W=S h and V=W(Psi_+(z),Psi_-(w)). In particular
its complete formal kernel, with origin cones, is still parametrized
by every accepted kernel coordinate of both signs. This is a scalar
trace equation, not replacement of the two physical walls by one wall.

It is also a bounded analytic trace map with explicit losses. With
tau'=tau-Sigma_rho>0, require |a|rho^3<1/4 and choose s>0 such that

    s+|a2|s^4+|epsilon|exp(r tau')s^5<=rho-|a|rho^4.     (28)

The inverse-composition majorant from section2 gives
||xi_2||_(s,tau'),||upsilon_2||_(s,tau')<=rho. Substituting in (24)
therefore yields

    ||Bwall h||_(s,tau')<=C_rho ||h||_(3rho,tau).         (29)

The kernel of this bounded map in that input Banach space is closed.
This is a statement about a space of analytic axis data, not a fixed
L2 angular restriction bound and not surjectivity of its canonical
kernel-coordinate map.

Here is the precise unbounded/unknown family left by this reduction.
For each EXISTING admissible q and sigma in {+1,-1}, let

    h^(q,sigma)(theta,xi)
      =sum_(d>=q) tilde h_(d;q,sigma)^+(theta) xi^d

be the plus pure trace of the transformed ACCEPTED formal canonical
column. Equivalently it is the unique origin-cone solution of
Bwall h=0 with leading coefficient e^(i sigma mu(q)theta)/(2i), using
the normalized convention e^(i sigma mu(q)theta)H_q for each sign.
If the negative column is defined literally as the complex conjugate
of the positive column, the same real-polynomial H_q convention gives
the same displayed plus coefficient. Both sign channels are retained.
Its explicit original-coordinate coefficients are

    tilde h_(d;q,sigma)^+
       =sum_(p+3j=d)binom(p,j)(i a)^j h_(p;q,sigma)^+ .  (30)

The remaining target is fixed s0,R>0, tau>=tau'>=0 and C<infinity
such that, independently of q,sigma,N,

    sum_(d=q)^N s0^d ||tilde h_(d;q,sigma)^+||_(tau')
                            <=C R^q exp(tau mu(q)).      (31)

The exact one-wall estimate (24), or (25) on the bandwidth, and the
two-sided composition bounds (9)--(10) turn (31), with a sufficiently
small final output radius, into the requested bound for BOTH original
pure coefficients and the complete PDE/chart reconstruction. Conversely
the requested two-pure bound implies (31) after the forward loss in (9).
Therefore (31) is an equivalent, completely specified remaining column
problem up to fixed radius/strip losses. Boundedness of Bwall itself
does not prove (31); a bound on its kernel parametrization is needed.

At the finite reduced-state level, the gap-three and gap-six rows of
Bstar can both be bounded by constants times (p+1)^2 with all cosine
shifts, using (16)--(18) and Part D's full-row coefficient
bound. For example, if B2 is its explicit coefficient-sum constant,
the second-row constant may be increased to

    B2star=B2+258 a^2 kappa^2 b,

since 69p^2+189p<=258(p+1)^2. Its complete origin-cone two-strip
positive majorant consequently has generating function

    exp{(q+1) int_0^z
               (C1+C2star t)/(1-3C1 t-3C2star t^2) dt},
    C2star=B2star/[3kappa^2 delta sqrt(b)],
    3(C1 z+C2star z^2)<1.                              (32)

Here C1 is the first-row constant defined in Part D0.
Multiplying the comparison recurrence by z^j gives
zU'=(C1z+C2star z^2)[(q+1)U+3zU'], which verifies (32).
This two-strip estimate now permits GENERAL a1, not only a1=0.
It is still not the full operator: the rows Bstar_(p+3h,p), h>=3,
and their signed interaction in (26)--(31) have no uniform bound here.
No conclusion about actual seed convergence or divergence follows.

## 8. The exact threefold wall return and a limit of conformal straightening

There is a second useful all-order form of the remaining signed
operator. For fixed theta let t=t(theta,xi) be the formal/analytic
inverse of xi_2(theta,t) in (6), and put

    beta_wall(theta,xi)=upsilon_2(theta,t(theta,xi)),
    lambda_rot=e^(-2i alpha),
    (Cwall h)(theta,xi)=h(theta,beta_wall(theta,xi)).

The inverse t exists because partial_t xi_2(theta,0)=e^(i alpha)
is nonzero. It can also be obtained by contraction of its analytic
remainder, uniformly on any fixed smaller theta strip; this is a
reparametrization of the same second wall. Let

    Jwall h=[R(c S h)](theta,xi,beta_wall(theta,xi)),

where c=A+B L acts before evaluation, with exactly the ordering in
(19). The boundary equation is

    (I-Cwall)h=Jwall h.                                  (33)

Multiplying this entire operator equation by I+Cwall+Cwall^2 gives

    h(theta,xi)-h(theta,F_wall(theta,xi))
             =(I+Cwall+Cwall^2)Jwall h,
    F_wall=beta_wall o beta_wall o beta_wall.             (34)

Every composition is at the SAME theta, and the order of Jwall versus
Cwall is as printed. They are not commuted through theta derivatives
or through g. Thus (34) retains the full forcing transform. It is a
necessary consequence of (33); (33), not (34) alone, is the exact
scalar equation used in section6. Averaging can lose the two other
rotation characters, so no converse of this implication is asserted.

The leading geometry can be computed without truncating the definition
of either operator. Inverting the leading expansion in (6) gives

    beta_wall(theta,xi)
       =lambda_rot xi-2i eta D lambda_rot xi^4
                                      -2i g(theta)xi^5+O(xi^7),
    F_wall(theta,xi)=xi-6i eta D xi^4+O(xi^7).             (35)

For the cubic-root multiplier, the degree-four coefficient in the
third iterate is three times the degree-four coefficient times
lambda_rot^2. The degree-five contribution is multiplied by the sum
of the three cubic roots of unity and is zero. There is no degree-six
coefficient in beta_wall, and nonlinear interaction of two degree-four
terms first occurs at degree seven. These facts prove both formulas
in (35). In particular D<0 makes this return map nonidentity for
EVERY theta, with the full cosine wall still present in higher terms.

As a direct check against the accepted first-resonance equation, take
h=h_q(theta)xi^q+O(xi^(q+1)), q a positive multiple of three, and
assume it is the first nonzero coefficient of a compatible formal
solution. In (34) its first possible return term is

    6i eta D q h_q xi^(q+3).

Through degree q+3, the coefficient c is k^2+L+kappa(xi+upsilon)L
and the seed is h_q(xi^q-upsilon^q). The constant-potential integral
has zero trace on upsilon=lambda_rot xi because lambda_rot^q=1.
The curvature part of its trace is

    kappa(lambda_rot-lambda_rot^2)q Lh_q
                                     /[8(q+1)(q+2)] xi^(q+3).

This follows by integrating the four monomials of
(xi+upsilon)(xi^q-upsilon^q): their denominators are
4(q+2),8(q+1),8(q+1),4(q+2). The diagonal integral is zero
by antisymmetry. Since lambda_rot-lambda_rot^2=2i eta zeta, applying
I+Cwall+Cwall^2 at this degree multiplies the coefficient by three.
The resulting equality is

    L h_q=8D(q+1)(q+2)/(kappa zeta) h_q=lambda_q h_q.     (36)

Terms h_(q+1),h_(q+2) of a first compatible column are zero or the
already determined lower-order PDE correction as specified by the
accepted recurrence; more directly the pure coefficients at q+1 and
q+2 are zero by that recurrence. They cannot supply a missing term
to the displayed first return calculation. Thus (36) is consistent
with, and does not replace, all the other character equations in (33).

Formula (35) also refutes a tempting further coordinate shortcut.
There is NO invertible holomorphic transverse change preserving the
straight real first wall that sends this exact second wall to its
straight ray. To prove this, any such plus-coordinate germ chi can
be taken with real coefficients because it maps the first real wall
to itself; its minus-coordinate germ is then the same chi. The second
wall condition would imply

    chi(beta_wall(xi))=lambda_rot chi(xi).

Iterating three times gives chi(F_wall(xi))=chi(xi), so invertibility
would force F_wall=identity, contradicting its nonzero fourth-order
coefficient in (35). A simultaneous straightening by a general real
analytic map is not excluded; it would introduce mixed coordinate
derivatives and would need new control of both pure outputs.

The exact surviving question can therefore also be phrased as control
of the canonical solutions of the analytic composition/integral
equation (33) with the nontrivial return (34)--(35). Analyticity of its
coefficients and the bounded forward trace (29) alone do not bound
that formal kernel. Neither the parabolic return nor the prior
unsigned factorial path is used to claim actual divergence.

# Part G. Complete character Schur operator and all-order obstruction

## 1. Exact objects and the question

Let k,kappa>0, alpha in {pi/3,2pi/3}, eta=cos(3alpha),
zeta=sin(alpha), a,a2,epsilon real, r a positive integer, and

    g(theta)=epsilon cos(r theta), theta in R/(2pi Z),
    D=a2-eta a<0, b=-8D/(kappa^3 zeta)>0,
    L=kappa^2(partial_theta^2+1/4),
    mu(x)=sqrt(1/4+b(x+1)(x+2)), lambda=e^(-2i alpha).

Thus lambda is a primitive cube root of unity. The original equation is

    4 V_zw+[k^2+(1-kappa(z+w)/2)^(-2)L]V=0,

with the two entire wall germs

    (z1,w1)=(t+i a t^4,t-i a t^4),
    (z2,w2)=(e^(i alpha)(t+i a2 t^4+i g t^5),
             e^(-i alpha)(t-i a2 t^4-i g t^5)).

All series below vanish at transverse degree zero. Define

    Phi_+(x)=x+i a x^4, Phi_-(y)=y-i a y^4,
    Psi_+=Phi_+^(-1), Psi_-=Phi_-^(-1),
    c=A+B L,
    A=k^2 Phi_+'(x)Phi_-'(y),
    B=Phi_+'(x)Phi_-'(y)
                [1-kappa(Phi_+(x)+Phi_-(y))/2]^(-2),
    R F=(1/4) int_y^x ds int_0^y dt F(s,t),
    S h=sum_(j>=0)(-R c)^j[h(x)-h(y)].                  (1)

Part F of this proof establishes formal uniqueness,
the analytic estimate and both pure-coordinate bounds for (1). In
particular S h is the full first-wall solution, not a projected PDE
inverse. Each L in (1) acts before a wall evaluation.

For the exact second wall put

    xi2(t)=Psi_+(e^(i alpha)(t+i a2 t^4+i g t^5)),
    ups2(t)=Psi_-(e^(-i alpha)(t-i a2 t^4-i g t^5)),
    beta=ups2 o xi2^(-1),
    E h=(S h)(theta,z,beta(theta,z))
       =h(theta,z)-h(theta,beta(theta,z))
                     -[R(c S h)](theta,z,beta(theta,z)). (2)

The inverse of xi2 exists because xi2'(0)=e^(i alpha). Compositions
are at fixed theta; no theta derivative is commuted past an evaluation.
These are complete analytic formulas. Their lowest expansion is

    beta=lambda z-2i eta D lambda z^4-2i g z^5+O(z^7).  (3)

Thus E is EXACTLY the operator I-Cwall-Jwall in first-wall, with the
first coordinate parametrizing the same second wall. No averaged
return equation or altered residual is substituted for it. A check
with the original linear parameter is included at the end of section5.

For any degree p, let Pi_c retain its powers z^p with p=c modulo3,
c=0,1,2. Write Pi_perp=Pi_1+Pi_2 and

    C0 h=h(theta,lambda z), A0=I-C0, F=A0-E,
    A_perp^(-1) z^p=(1-lambda^p)^(-1)z^p, p notin3Z.

Every positive-degree coefficient of F comes from an integral of
degree cost at least2 or a wall displacement of degree cost at least3.
Thus F raises degree by at least2. A_perp^(-1) is only applied on the
two indicated characters; its multipliers have absolute value1/sqrt3.

## 2. Exact elimination, including an arbitrary complete forcing

Define the degree-raising formal operators

    N=A_perp^(-1) Pi_perp F Pi_perp,
    Q=sum_(j>=0)N^j A_perp^(-1) Pi_perp F Pi_0,
    U=sum_(j>=0)N^j A_perp^(-1) Pi_perp,
    H=Pi_0+Q.                                           (4)

Every coefficient in (4) is a finite sum: N raises degree by at least2.
The sums are formal identities, not assertions of bounded analytic
inverses. The range of Q and U is the nonresonant character subspace.

For the complete inhomogeneous equation E h=f, put a0=Pi_0 h.
Its two nonresonant equations have the unique solution

    Pi_perp h=Q a0+U f, h=H a0+U f.                      (5)

Indeed projection of (A0-F)h=f gives

    (I-N)Pi_perp h=A_perp^(-1)Pi_perp(F a0+f),

which has the finite triangular inverse in (4). Its remaining
equation is exactly

    ScrE a0=Pi_0 f+Pi_0 F U f,
    ScrE=Pi_0 E H=-Pi_0 F H.                            (6)

Conversely (5)--(6) imply all three projections of E h=f, hence that
entire equation. This is a full Schur equivalence, not a necessary
averaged equation. In particular the term Pi_0 F U f cannot be
deleted when an inherited residual is present. No angular inverse
or actual periodic kernel is divided in this character elimination.

## 3. The leading joint Euler/angular indicial operator

Let p be a positive multiple of3 and let v(theta) be arbitrary.
The degree-(p+2) term of R(k^2+L)[v(x^p-y^p)] at y=lambda x is

    (k^2+L)v *lambda(1-lambda^p)z^(p+2)/[4(p+1)]=0.

The degree-(p+3) term of the wall part of E(v z^p) is
2i eta D p v z^(p+3). The degree-one coefficient of c is
kappa(x+y)L. Integrating its four monomials gives the trace

    kappa(lambda-lambda^2)p Lv/[8(p+1)(p+2)] z^(p+3)
      =i eta kappa zeta p Lv/[4(p+1)(p+2)] z^(p+3).

For clarity, the four denominators are 4(p+2),8(p+1),8(p+1),
4(p+2); the square integral is zero because its integrand is
antisymmetric. The fourth-degree terms of Phi do not enter c below
degree3. There is no degree-one integral term or second integral
below degree4. Therefore

    [z^(p+3)]E(vz^p)=-gind_p T_p v,
    gind_p=i eta kappa zeta p/[4(p+1)(p+2)],
    T_p=L+kappa^2 b(p+1)(p+2).                          (7)

At degrees p+1 and p+2 the nonresonant forcing is zero; at p+3 the
output is resonant. Consequently Q(z^p v) begins at degree p+4.
Since F raises degree by at least2, Pi_0 F Q cannot alter (7).

Let D_z=z partial_z. On positive resonant powers define the exact
normalized operator

    ScrT=-gind(D_z)^(-1) z^(-3) ScrE,
    gind(D_z)z^p=gind_p z^p.                          (8)

The division z^(-3) is legitimate because ScrE on a resonant input
raises degree at least3. Its diagonal is the JOINT operator

    T(D_z,L)=L+kappa^2 b(D_z+1)(D_z+2).

Thus write

    ScrT=T(D_z,L)-Bscr,
    (Bscr a0)_d=sum_(p<d, p,d in3N)Bscr_(d,p)a0_p.      (9)

Equations (1)--(4),(6),(8) are a finite coefficient prescription for
EVERY entry in (9). They keep the complete transformed potential,
the full cosine wall, and all inherited terms of both characters.

On z^p exp(i ell theta), the diagonal multiplier is

    kappa^2[1/4+b(p+1)(p+2)-ell^2].                    (10)

It is not a scalar polynomial in p independent of the angular operator.
The angular second derivative survives in (10) at leading order.

## 4. The complete cone and later kernel coordinates

Now impose exactly the strict-slope assumptions of accepted fact
c3b12ad171482057: an existing n in3N, mu(n) a positive integer,
and mu'(x)>=r/3+delta for x>=n with delta>0. Let q>=n be ANY existing
admissible degree, with either sign sigma in {+1,-1}.

Every theta frequency shift comes from a factor of g in a wall map.
Counting one g factor with degree cost4 is valid in the full inverse
maps in (2): the inverse-series equation preserves this grading.
The factors involving a and a2 cost multiples of3. Integrations cost
at least2; theta differentiation changes no frequency. Composing
finite entries in (4) adds these costs. Thus an entry of ScrE with
total gap3(h+1) has at most floor(3(h+1)/4)<=h factors of g.
It follows that Bscr_(p+3h,p) shifts frequency by at most hr, h>=1.
The entry of H from degree p to degree d shifts by at most
r floor((d-p)/4), which is within r floor((d-p)/3).

The actual canonical columns and their cone uniqueness can be invoked
directly from c3b12ad171482057, after the invertible coordinate and
character transformations proved above. At d_j=q+3j, the resonant
column a_j has frequencies

    Omega_j={sigma mu(q)+t r: t integer, |t|<=j}.

For j>=1 every denominator that is actually inverted obeys

    kappa^2(mu(d_j)^2-ell^2)
        >=3kappa^2 delta j mu(d_j)
        >=3kappa^2 delta sqrt(b) j(d_j+1), ell in Omega_j. (11)

At the origin there is no inverse: T_q annihilates the leading
coefficient exp(i sigma mu(q)theta)/(2i). At a later admissible degree,
the two periodic zero modes lie outside every lower origin's cone.
Their forcing is zero before a canonical column sets their amplitudes
to zero. In the complete formal family their two coefficients are
independent parameters. Equation (5) never deletes either of them.
Since H has identity resonant part and Phi has identity linear part,
those origin coefficients retain exactly the convention of the
accepted formal product, with the displayed factor1/(2i) for a pure
plus trace.

The proof of (11) is also immediate from the accepted hypothesis:
mu(d_j)>=mu(q)+rj+3delta j while |ell|<=mu(q)+rj. The second factor
of the difference of squares is at least mu(d_j). The dependence on
j, the distance from the selected origin, is retained throughout.

## 5. An all-order obstruction to a quadratic raw Schur-row majorant

This is an obstruction for the EXACT operator (9), not for its
individual solutions. Fix any integer ell once and for all. For every
integer h>=1, as p tends to infinity through positive multiples of3,
the coefficient of exp(i ell theta) in
Bscr_(p+3h,p) exp(i ell theta) satisfies

    [same frequency] Bscr_(p+3h,p)
       =-4(-2i eta D)^(h+1)/[i eta kappa zeta(h+1)!]
                          *p^(h+2)+O_(h,ell)(p^(h+1)). (12)

All parameters, including the actual epsilon,r,a,a2,k,kappa, are
fixed in this limit. The constant may depend on h and ell. In
particular (12) is NOT a bound uniform as h grows, and no exchange
of the h and p limits is used. Its leading coefficient is nonzero
because D<0. Both full wall and PDE sources are still present.

Here is a finite-word proof that controls the whole coefficient,
including every nonresonant feedback path. Fix a total gap e. At
this gap, all expansions of (1)--(4) contain finitely many words.
Every coefficient of a transverse analytic multiplier is independent
of p. Every wall substitution uses a power of a germ z times a unit;
choosing v nonconstant factors from that unit contributes a falling
factorial polynomial of degree at most v in p. Each chosen factor
costs at least3 degrees. Its cost is at least4 if it contains g.
Higher quartic inverse coefficients have cost at least6 and still
count as only one selected factor in this binomial expansion.

Every application of R costs at least2 degrees and introduces an
O(1/p) factor for a fixed gap and fixed input frequency. To check
this without a pointwise estimate, integrate a monomial x^u y^v:
R gives two monomials with common denominator4(u+1)(v+1).
Their total degree before integration is p+O_e(1), so
(u+1)(v+1)>=u+v+1>=p-O_e(1). This argument also covers the pure
term produced by the moving lower limit. The number of monomials
at fixed gap is bounded independently of p. At an intermediate
theta frequency only O_e(1) shifts of the fixed ell can have
occurred, so every L multiplier is O_(e,ell)(1). Theta derivatives
of wall coefficients introduce factors depending on e,r,ell, not p.
This proves the stated O(1/p) loss for each R in a finite word.

For a total gap3s, a word involving at least one R therefore has
at most floor((3s-2)/3)=s-1 selected wall factors and an additional
negative power of p. It is O_(s,ell)(p^(s-2)), or smaller. A
geometric word containing a g factor has at most s-1 selected
factors, because one factor costs at least4. A word containing a
higher-cost quartic unit coefficient likewise has at most s-1
factors unless some other portion of the word carries positive
degree; the bound only improves in that case.

It remains to exclude p^s contributions from Schur feedback. A
pure geometry operator built only from quartic coefficients preserves
degree modulo3. Thus a word passing from Pi_0 into Pi_perp and back
must contain either an integral, a g-dependent coefficient, or at
least two non-multiple-of3 degree increments. The first two cases
have already lost at least one power of p. In the last case, if
the increments are e_i with sum e_i=3s, then
sum_i floor(e_i/3)<=s-1. Each A_perp^(-1) is a fixed nonzero
character multiplier and adds no power of p. Hence EVERY Q-feedback
word in Pi_0 E H is O_(s,ell)(p^(s-1)). These estimates apply after
all operator products and theta derivatives are put in their actual
order. They do not discard any word.

The only possible p^s term of [z^(p+3s)]ScrE(z^p exp(i ell theta))
therefore comes from the direct geometry h(z)-h(beta), choosing s times
the first quartic coefficient in beta/(lambda z) from (3). Since
lambda^p=1, it is

    -binom(p,s)(-2i eta D)^s exp(i ell theta).

It equals -(-2i eta D)^s p^s/s!+O_s(p^(s-1)). This argument also
shows that the leading term has no
nonzero angular shift. Multiplying by -gind_(p+3(s-1))^(-1) as
in (8) gives the off-diagonal coefficient of ScrT

    4(-2i eta D)^s p^(s+1)/[i eta kappa zeta s!]
                                 +O_(s,ell)(p^s).

Set s=h+1. The sign change in (9) proves (12). No numerical asymptotics or
special parameter instance is used.

Consequently, for this exact raw Schur operator there are NO constants
B,A>0 for which, for every p in3N,h>=1 and all trigonometric F with
support |ell|<=mu(p),

    ||Bscr_(p+3h,p)F||_tau
                     <=B A^h(p+1)^2||F||_tau.           (13)

To prove the failure, fix any h>=1 and take F=exp(i ell theta)
with a single fixed ell, and let p grow. That input is in the printed
bandwidth for every sufficiently large p. The norm of the whole
output is at least its same-frequency coefficient times exp(tau|ell|).
The nonzero p^(h+2) term contradicts (13). This is an infinite
family of actual rows with increasing degree, not an extrapolation
from a finite number of strips. The test does not choose a new seed,
root or physical mode: one may keep ell=sigma mu(q) of ANY already
existing canonical origin fixed. It belongs to that origin's
reachable cone at every later resonant degree.

The conclusion does not say that these single-mode old states are
independently attainable by a compatible canonical column. It refutes
only the operator norm estimate (13) on the stated full cone spaces.
In particular (12) is not a lower bound for a canonical coefficient
and does not establish divergence of any seed.

For a useful residual-parameter check, set

    x_lin(z)=xi2(e^(-i alpha)z),
    y_lin(z)=ups2(e^(-i alpha)z),
    E_lin h=(S h)(theta,x_lin(z),y_lin(z)).

Then E_lin=C_(x_lin) E EXACTLY, where C_(x_lin) composes the entire
output, including any forcing, with x_lin. Both x_lin and its inverse
are analytic tangent-to-identity maps with fixed-radius composition
bounds. Their initial terms are

    x_lin=z+i eta D z^4+O(z^5),
    y_lin=lambda z-i eta D lambda z^4+O(z^5).

Repeat the same three-character elimination and normalization for
E_lin. At every gap6m, m>=1, its resulting Bscr_lin has

    [same frequency] Bscr_lin_(p+6m,p)
       =8(-1)^m D^(2m+1)p^(2m+2)/[kappa zeta(2m+1)!]
                                 +O_(m,ell)(p^(2m+1)). (12a)

The direct geometric highest term is now
binom(p,s)[(i eta D)^s-(-i eta D)^s]; it is nonzero for s=2m+1.
All the feedback bounds just proved are unchanged. Thus the raw
quadratic-row obstruction also survives the original LINEAR wall
parameter on an infinite family of gaps. Equations(12) and(12a)
are not equated: the full residual composition changes the operator
coefficients. Both leave the actual canonical kernel unchanged.

There is a further precise structural consequence. The normalized
ScrT itself cannot be represented as a finite sum

    sum_(u+v<=M) a_(u,v)(theta,z) D_z^u partial_theta^v,  (12b)

with a fixed finite M and coefficients analytic in z at zero (and
smooth in theta). To prove this, fix ell and compare a single output
Fourier coefficient at degree p+3h. In (12b) that coefficient is a
polynomial in p of degree at most M, because the z^(3h) coefficient
of each a_(u,v) is independent of p and partial_theta^v acts on the
fixed input frequency. Formula(12), for h+2>M, contradicts this.
The same conclusion holds if only powers of z^3 are used in the
coefficient functions. This rules out treating this exact Schur
operator as a finite-order analytic Fuchsian PDE without a further
operator transformation. It does not rule out such a transformation,
and supplies no information about its boundedness.

## 6. Why residual covariance still matters after Schur elimination

At every finite cutoff, each entry Bscr_(d,p) is a finite angular
differential operator. Right division by T_p gives

    P=Q_p T_p+Rem_p(P), order Rem_p(P)<=1,

because the leading coefficient of T_p in partial_theta is the
nonzero constant kappa^2. Descending substitution of Q_p times the
ENTIRE earlier equation gives a reduced triangular matrix Bscr_red.
Writing its actual quotient matrix as Z gives the exact identity

    (diag(T)-Bscr)a0=(I-Z)(diag(T)-Bscr_red)a0.          (14)

This identity follows from the finite row operations and can be
reversed. The forcing also transforms by I-Z. Neither Z nor its
inverse has been shown bounded on an analytic sequence space.
The high powers in (12) can move through (14) into correlated older
rows; (12) does not prove the same growth for Bscr_red.

There are now three distinct operations: first-wall coordinate change,
character Schur elimination, and residual row reduction. All are exact
formally. Only the first-wall coordinate change and the forward S map
currently have cutoff-independent analytic norm bounds. The raw
all-gap envelope(13) is false, whereas an appropriate fully reduced
envelope or a signed resolvent bound remains unproved.

## 7. The exact remaining signed column norm

For an existing origin(q,sigma), define on the accepted cones

    K_(j,i)=T_(q+3j)^(-1)Bscr_(q+3j,q+3i), 0<=i<j.

The inverse uses precisely (11). Let e_(q,sigma) have only its origin
coefficient exp(i sigma mu(q)theta)/(2i). At a finite cutoff the
complete plus-axis column is EXACTLY

    h^(q,sigma)=H (I-K)^(-1)e_(q,sigma).                (15)

The finite sum (I-K)^(-1 includes every inherited-degree path and
all intermediate Fourier indices. Its angular differential products
are ordered, and the two nonresonant character outputs in H remain.
There is no estimate of H on arbitrary resonant data in this proof.

With ||u||_tau=sum_ell|u_hat(ell)|exp(tau|ell|), the still-uncontrolled
bound is fixed s0,R>0, tau>=tau'>=0 and C<infinity such that

    sup_(q,sigma,N) [R^q exp(tau mu(q))]^(-1)
       sum_(d=q)^N s0^d
       ||[H(I-K)^(-1)e_(q,sigma)]_d||_(tau') <= C.       (16)

All suprema range only over EXISTING admissible q, both signs and
finite cutoffs. Equation(16) is exactly first-wall equation(31), now
with an explicit unaveraged all-character Schur representation. Its
validity would control both original pure traces and the full field
by the already proved first-wall synthesis and coordinate bounds.
Conversely those full pure bounds imply(16) after fixed radius loss.

The obstruction(12)--(13) explains why the diagonal spectrum plus
analyticity of the exact coefficients cannot close(16) by an unsigned
quadratic raw-row estimate. It does not settle(16), a reduced version
of(13), or actual-field convergence/divergence. A further all-order
signed cancellation or a bound for a genuinely adapted complete state
is the remaining requirement.

# Part H. Independent algebraic check inside this author proof

## Independent handwritten check of the a1-squared cubic coefficient

This checks the relevant part of this proof's finite background
formula without new computation. Put a=a1, a2=eta a+D,
D=-kappa^3 zeta b/8, P_j=p+j, U=P1 P2. In the complete ninth residual
B_p(lambda_p), the a^2 contribution in beta1 lambda_p is

    zeta kappa p lambda_p a^2
       [(p^2+9p+22)/(8P4 P5)-P3/(16P1)].

The a^2 contribution in beta0 is

    -D a^2 p(p^2+13p+10)/2.

The apparent a^3 coefficient vanishes exactly:
2P1 P8-3P2 P3+(p-2)(p-1)=0. No other beta coefficient has an a^2 term.
Substitute lambda_p=-kappa^2 b U, combine the two displayed a^2 terms,
and use p^2+9p+22=P4 P5+2. The exact result is

    [a^2]B_p(lambda_p)
      =zeta kappa^3 b p(p+1)/4 [3-P2/(P4 P5)].

Multiplication by -8P7 P8/(kappa zeta P6) gives

    -2kappa^2 b p(p+1)P7 P8/P6 [3-P2/(P4 P5)].

Its leading coefficient is -6kappa^2 b p^3, and its quadratic
coefficient is -58kappa^2 b p^2. The a^2 coefficient from the actual
reconstruction (s_(p+3)-a_(p+3)lambda_p) f_p is exactly

    -12kappa^2 b p(5p^2+30p+37)(5p^2+60p+172)/(P6 P4 P5).

It is O(p^2), with quadratic coefficient -300kappa^2 b. Thus the
whole a^2 scalar has cubic -6 and quadratic -358, agreeing with the
continuing complete-row formula(C7). The coordinate correction adds
6p^3+69p^2+189p and leaves quadratic -289, rather than setting the
whole background to zero. Constants/linear-a terms and all cosine
terms remain in the original full extractor and coefficient table;
no new finite computation was run or required for this check.

# Completion of the norm equivalence in the statement

The positive-degree full formal kernel is unchanged by the inverse
coordinate substitutions of Part F and by the exact character identities
of Part G. At an origin (q,sigma), the coefficient of the pure plus
axis is exp(i sigma mu(q)theta)/(2i). Lower origins cannot contribute
to either new periodic kernel frequency by fact c3b12ad171482057.
Thus Part G's formula (15) is the exact canonical column with this
normalization, including both later nonresonant pure components and
every signed inherited path.

If the bound in the statement's (21) holds, choose the output rho
small enough that Part F's (25) uses at most the available input
radius s0, with any smaller desired nonnegative output strip. It
bounds the entire W column. Apply the inverse composition bound
of Part F (10) to obtain the entire V column at a further fixed
positive radius. This also bounds both original pure axes.
Conversely a bound for both original pure columns gives the plus
trace of W by Part F (9). All radius and strip losses are chosen
once, independently of q,sigma and the finite cutoff. The same
argument applies when the starting output strip is zero, by using
the bandwidth version (25), not an invalid negative strip width.

For any finite array c_(q,sigma), the triangle inequality bounds
the output norm of the sum by the sum of the input weights times
the supremum of its normalized column norms. Testing one nonzero
input coordinate gives equality for the operator norm. Every
fixed output cutoff depends on only finitely many origins, so the
argument applies to the full coefficientwise product without
assuming A_n infinite or discarding either sign.

No uniform bound for that supremum has been established in this
proof. Part G disproves only its stated raw quadratic-row
sufficient estimate, and the first two transformed strips of
Part F do not bound the omitted higher gaps. All original
walls, PDE sources, angular equations and homogeneous kernels
remain present throughout.


Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T133644Z_fd42d244b739/verification.json.
codex
I’ll use the three required verification skills, check the proof in order and inspect its cited facts, then write the verdict JSON to the specified path.

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: verify-sequential-statements
description: Verify a markdown proof in the order it is written. Use when the task is to check local correctness, theorem applicability, and reasoning gaps statement by statement through a paper-style proof.
---

# Verify Sequential Statements

Check each statement and subproof in order and log all local issues.

## Input Contract

Assume:

- `Proof` is markdown text.
- The proof is written in good mathematical order.
- `Statement` contains the target theorem statement and its hypotheses.

Do not split the proof with utility code. Read the markdown in order and use its own structure.

## Procedure

1. Extract the assumptions and hypotheses from `Statement` before checking the proof.
2. Iterate through the statements/subproofs in the order they appear in the markdown.
3. For each item, determine a location key:
   - use the displayed theorem/lemma/claim heading if present,
   - otherwise use a local textual locator such as `proof paragraph 2`.
4. Check local reasoning:
   - Is the inference valid?
   - Are assumptions stated and sufficient?
   - Is each theorem application valid in context?
   - Are there skipped or hand-wavy steps?
5. Pay special attention to assumptions that an object exists or satisfies a property — sometimes such an object has not been constructed, or it exists but has not been proved to satisfy the claimed property.
6. Audit whether the assumptions from `Statement` are actually used in the proof.
7. If some assumptions seem unused, do not assume they are harmless. Reason carefully about whether:
   - the assumption is truly redundant, or
   - the proof is silently omitting a necessary use of it and therefore has a gap or error.
8. Classify findings:
   - `critical_error`: logical contradiction, invalid theorem use, false implication.
   - `gap`: missing derivation, vague justification, unsupported step, or suspiciously unused assumptions whose role is not justified.
9. Also apply the **Hard Prohibitions** defined in the verifier contract (`agents/contracts/verifier.md`, "Hard Prohibitions to enforce"): P1 (citing `problem.md` / `data/<NAME>.md` as a substantive math source), P3 (an unproven conditional premise with no same-paragraph `fact_id` citation), P5 (a vague gesture at a "well-known"/"classical" result without a specific citation), and P6 (a statement that is not self-contained). Do not restate or fork the prohibition wording here — read and apply it from the contract so there is a single source of truth. These prohibitions are strictly additive: they only ever add findings (reject more), never remove them.
10. Keep each checked item in context for the synthesis step. You persist nothing —
   the verifier is stateless; the worker does all writing.

## Output Contract

Produce one record per checked item, kept in context for synthesis:

```json
{
  "location": "Lemma 3",
  "status": "checked",
  "critical_errors": [
    {"location": "Lemma 3", "issue": "Incorrect implication from A to B."}
  ],
  "gaps": [
    {"location": "Lemma 3", "issue": "Missing justification of boundedness."}
  ]
}
```

## Tools

- None — pure reasoning over the proof; findings stay in context.

exec
/bin/bash -lc 'rg --files -g AGENTS.md -g GUIDANCE.md -g SKILL.md .agents ../expert_guidance /home/ddd/src/Pharos/agents/skills/verify' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
../expert_guidance/GUIDANCE.md
/home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md
/home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md
/home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md

exec
/bin/bash -lc 'cat ../fact_graph/facts/9186596065d1c965.md ../fact_graph/facts/c3b12ad171482057.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
exec
/bin/bash -lc 'cat ../expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
# Current authorized foundations continuation — 20261011T061631Z

The human explicitly authorizes exactly ONE eight-hour continuation stage under fixed task commit cb3d24a12ba770941f11dcb6dbf1c13a84d0815f. The complete binding execution packet is stages/20261011T061631Z/materials/task_packet/TASK.md. Fully read its four required companion files and appropriate history/catalog/original sources before mathematical use. This current instruction supersedes all old 90-minute gate, no-submission, early NO_MATURE_BRIDGE stop and old expiry instructions. Those were prior-stage controls only. All other genuine scope/protection rules remain.

Reuse project cb-uniqueness-20261010t153933z, native main thread 01a1267c-131b-7d33-9e53-147512812cca and existing sole Goal 3712c2c3-7ab1-4a24-b48a-c9389dbb0bdf. NEVER create another project/main/Goal. Do not alter PROBLEM.md. Actual launch times and identical absolute stop are in stages/20261011T061631Z/control/STAGE.json (also LIVE_STAGE.json). Follow the clock, never reset it. The independent project-scoped watchdog pauses through the tested native API and shuts down owned actors/services at cutoff, with a three-minute shutdown reserve.

General CB uniqueness is the main target. General N/X/CB/SC status stays separate. Full fixed arbitrary k,d, unit plane, complex far fields, all original walls and physical sources, hidden fluid and resonant kernels. Target counterexample construction, fixed-family optimization/new roots/donors, C064, other forks, canonical/control and PR91 remain protected. The old withdrew-paper warning remains: Liu arXiv1610.03237v8 is withdrawn; do not use v7 as a valid general uniqueness dependency.

Main must do actual mathematical synthesis, not only operational dispatch. Start N with complete two-wall P(E_C) and conjugation/radiation defect; start X with actual restriction/convergence/elimination propagation, inheriting C075 and learning precise C076/C084 mechanisms. No mature bridge is NOT a reason to stop exploration. If both choices stall, compare C029/C043/C054/C125 and select a concrete new object within this stage. No optional standalone spectral-lemma detour by default.

Native main plus all workers/helper/verifier at most FOUR active model tasks. Preserve current gpt-6-astra configuration (main ultra, workers/helpers/verifier max), and installed binaries. Only native pharos sub for helpers; no built-in collaboration agents. Only one fact_submit in flight; main explicitly allocates submission slots and releases helper capacity before verifier. Native main NEVER fact_submit. Existing verified scope-matching facts are reused directly. Historical accepted proofs without current IDs are submitted/imported only when actually needed.

Read latest completed native worker reports before any reassignment. Current latest before launch: max/20261010T200309Z.md and max2/20261010T200430Z.md. Use official pharos assign, finite per-round timeouts bounded by remaining time, .run_deadline, and pharos compute for mathematical computation. Every worker/helper/reviewer assignment includes identical absolute T_stop, this one-stage scope and explicit no-auto-continuation instruction. Workers may take meaningful follow-ups WITHIN this same remaining stage; no premature early-stage ending merely because a report finished. Main control beats at least every30min; global audit at4h; use actual clock.

Complete intermediate lemmas may enter native verifier immediately. Only a mature KEY new bridge requires two fresh nonauthor reconstructions: give statement and necessary accepted premises first; preserve reconstruction before author comparison. Save actual exposure limits. No ceremonial double full review without a complete candidate. Acceptance requires actual nonempty fact_id, correct response, successful graph write and fact_get proof readback. Service/approval/write errors are not mathematical wrong and not acceptance. No expert-final or formalized claim without actual evidence.

Write all new outputs under stages/20261011T061631Z/. Live ROUTES.md and guidance may update; frozen old snapshots/stages stay untouched. Save BASELINE_USE, both actual frontier derivations, exact scope/first unpaid arrow, candidates/reviews/readbacks if any, RESULT, STATE_DELTA, DEPENDENCY_GRAPH, immutable official checkpoint. Root existing FINAL_READY/delivery belong to earlier stages; create stage-local readiness only. Use official .agents/skills/operation/checkpoint/scripts/publish_checkpoint.py and copy new published snapshot into this stage. Save timely partial reasoning and actual native reports before cutoff.

Ops handles separate new branch/archive and remote publication/readback; main does not modify Git remotes/worktrees. At absolute cutoff pause the existing Goal (never mark general goal complete/blocked just for checkpoint) and stop this stage's work. Shutdown does NOT wait for readiness, theorem, expert audit or upload. No next stage is authorized.

## Actual interruption state
The first model request of stage20261011T061631Z failed with revoked original credentials. Goal was actually paused and project stopped at2026-10-11T06:32:37Z; eight-hour research was not completed. No current new fact or native author round. Account-specific recovery awaits the human choice; no automatic restart. Read this stage RESULT and latest checkpoint. Original cutoff remains2026-10-11T14:21:05.888300+00:00.

## Account choice resolved — same-stage recovery
User explicitly authorizes always using the desktop current account and retaining the model, without asking again. Shared Pharos auth now points to that current desktop credential; model/config bytes unchanged. Resume SAME stage, SAME Goal and native main. The interruption checkpoint is historical, not a new stop instruction. Original absolute cutoff remains2026-10-11T14:21:05.888300+00:00. No budget reset and no next stage. Finish required source-cone reading and actual N/X author probes now.

## Source correction received in resumed main, 2026-10-11
C087 has FOUR distinct correct packets; REQ3 statement/proof (especially §§2–5) is the complete-shell radical theorem. REQ4 is a distinct two-monopole/nonnested-spectrum diagnostic and does not supersede REQ3. Main has now read the REQ3 statement and §§1–5; its appendix is not yet newly read. Operator reports full C076 including appendices and MATH003/004; do not credit those reads to main. The same absolute cutoff remains binding.

## Response-commutator caution, 2026-10-11T06:53Z
Derivative closure of I=P(E_ent) gives an annihilator only of incident fields. A total-field relation additionally requires control of every physical-response commutator C_b=partial_b R-R partial_b. Its outgoing complete-wall trace is (b·nu)q; for a nonzero response it cannot vanish identically for nonzero real b. This is unverified operator/main algebra and not a new fact. MAIN_01 now records the additional unpaid transfer arrow explicitly.

## Delivery continuity and optional localization cost, 2026-10-11T07:05Z
Prepare this stage's delivery/RESULT.md, STATE_DELTA.json, BASELINE_USE.md, N_FRONTIER.md, X_FRONTIER.md, ROUTES.md, DEPENDENCY_GRAPH.mmd and actual candidate/receipt/checkpoint material. Names/readiness never trigger early stop. Native main owns mathematical beats and macro audit; ops owns stop audit, new-branch push and remote byte readback. Same absolute cutoff.
Operator's QUANTITATIVE_LOCALIZATION_COST note is an UNVERIFIED fixed-geometry consumer/method bound. It does not require C125 support connectedness, does not produce an N bridge, and should only be used if it sharpens a concrete localization proposal; search overlap before submission.

## Operator status steering07:32UTC
Continue same Goal/stage/cutoff. After max2's natural final report, assess its complete formal/local intermediate candidate for worker-native verification; no general bridge prerequisite. Release advice-helper capacity first, one in-flight submission. sub13 is author-exposed advice, not a fresh reconstruction. Operator's reading of round7 files is not main reading credit or acceptance.

## Same-stage supplement86c5e018 and authentication recovery — 10:44UTC
Main finished full TASK/MATH_REVIEW/N_AUDIT/X_AUDIT and operator two-block note reading. Latest natural reports max102718 and max2_102814 were fully read before reassignment; both released/no active call. Native assign/start launched existing max round10 and max2 round13 at10:43UTC with absolute round caps10/13 and hard timeout5400. Current native status confirms both working. No helper or fact_submit turn; fourth actor slot reserved. N9777 and Xc3b already accepted, no duplicate calls. Main get_goal confirms original thread Goal active after auth reload. The previous turn made progress by completing packet reading and issuing both actual assignments.
N10: actual complete-source primitive-factor remainders, both transpose conditions, separate global consumer. X13: directly check off-compatibility recurrence, two residual blocks with ALLlowerstate, expand first noncanceling old-state term and actual reconstruction. Existing analytic/cyclic candidates stay frozen whole/unverified. Operator note is exposed advice, not independent reconstruction.
Substantive macro completed10:21--10:24 and immutable checkpoint1023 retained. Next beat10:51:05.888300UTC; then each original half-hour boundary. Every substantive progress delivery first needs fixed GitHub bodies/dependencies/receipts/readback; unchanged archived bodies may be linked, new work gets an incremental snapshot by ops. Do not create a duplicate automation. T0 unchanged06:21:05.888300UTC, reserve14:18:05.888300UTC, STOP14:21:05.888300UTC, no next stage.

 succeeded in 0ms:
---
fact_id: 9186596065d1c965
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: []
glossary_introduces: {}
external_refs: []
---

## statement
# Exact fifth-wall coupling and a conditional obstruction to compact angular synthesis

This is a local formal-jet theorem. It is not general X, CB or SC uniqueness.

Let k>0, kappa>0, alpha in {pi/3,2pi/3}, eta=cos(3alpha),
zeta=sin(alpha), and theta in T=R/(2pi Z). Set s=theta/kappa,
v_1=(1,0), v_2=(cos(alpha),sin(alpha)), and let w_i be the rotation
of v_i by pi/2. Write T_0=X^2+Y^2,
H_j(X,Y)=Im(X+iY)^j and C_j(X,Y)=Re(X+iY)^j for nonnegative j.
Here X,Y are real transverse coordinates, Delta_perp=partial_X^2+partial_Y^2,
and 3N means {3,6,9,...}. Define
L=partial_s^2+kappa^2/4=kappa^2(partial_theta^2+1/4).

The two real smooth wall functions have Taylor expansions

    f_i(theta,t)=a_i t^4+g_i(theta)t^5+h_i t^6+d_i t^7+O(t^8),

where a_i,h_i,d_i are constants, g_i are smooth periodic functions, and
D=a_2-eta a_1<0. The remainder may depend on theta. Every coefficient
here is a Taylor coefficient, including its factorial denominator.

Let V=sum_(j>=0)V_j be a nonzero formal series, where V_j is homogeneous
of degree j in (X,Y) and has smooth complex periodic coefficients. Assume
that the following identities hold coefficient by coefficient:

    Delta_perp V+k^2 V+(1-kappa X)^(-2)L V=0,
    V(theta,t v_i+f_i(theta,t)w_i)=0,  i=1,2.                 (1)

No transverse convergence is assumed. Let n be the least degree with
V_n not identically zero. The conclusions below require only the
identities through degree n+6 in the walls and degree n+4 in the PDE.

1. The degree n is a positive multiple of three, and V_n=A H_n for a
nonzero smooth periodic A. Put sigma=cos(nalpha) and

    c_j=8(j+1)(j+2)/(kappa zeta),
    lambda=c_n D, J_n=k^2+lambda,
    b=-8D/(kappa^3 zeta)>0, T_j=L-c_j D.

Then LA=lambda A. In particular

    A=A_+ e^(im theta)+A_- e^(-im theta),
    m^2=1/4+b(n+1)(n+2), m a positive integer.              (2)

Define

    P_3=-kappa lambda [T_0 H_(n+1)/(4(n+2))
                 +T_0^2 H_(n-1)/(8(n+1))]-n a_1 C_(n+3).

The earlier coefficients are exactly

    V_(n+1)=0,
    V_(n+2)=-J_n A T_0 H_n/[4(n+1)],
    V_(n+3)=A P_3+B H_(n+3).                               (3)

Equation (3) fixes the convention for the smooth complex periodic
coefficient B. It is free at degree n+3 but is subject to assertion 3 below.

2. Put

    Q_4=J_n^2 T_0^2 H_n/[32(n+1)(n+2)]
       -3 kappa^2 lambda [T_0 H_(n+2)/(16(n+3))
             +T_0^2 H_n/(16(n+2))+T_0^3 H_(n-2)/(48(n+1))]
       -kappa^2 lambda n H_(n+4)/[8(n+1)(n+3)].

Then the first direct entry of the fifth wall coefficients is

    V_(n+4)=A Q_4-n A[g_1 C_(n+4)
                       +(g_2+g_1/2)H_(n+4)/(eta zeta)].    (4)

Both wall conditions are V_(n+4)(v_1)=-n g_1 A and
V_(n+4)(v_2)=-n sigma g_2 A. No B occurs in (4).

3. Write g=g_2-g_1, use primes for s derivatives, and define the
following completely explicit background quantities:

    t_1=-kappa lambda n(3n+5)/[8(n+1)(n+2)],

    Z=kappa^2 lambda n[-6k^2+2kappa^2(n^2+6n-7)-3lambda(n+7)]
                /[128(n+1)(n+2)(n+4)(n+5)],

    R_0=-n(d_2-d_1)+(a_1+eta a_2/2)t_1-eta zeta Z
                   +3kappa lambda n a_1(3n+13)/[16(n+4)(n+5)],

    F_0=-8(n+4)(n+5)R_0/[eta kappa zeta(n+3)].

The complete next resonant condition is

    T_(n+3)B=F_0 A+
       2n(n+4)/[kappa eta zeta(n+3)]
       *[g'' A+2g'A'-4g J_n A/(n+1)].                      (5)

The sixth wall coefficients h_i do not enter (5), because the only
possible trace term at this degree multiplies V_(n+1)=0. Every seventh
coefficient is retained through d_2-d_1. Equation (5) retains all
homogeneous periodic solutions of T_(n+3)B=0. After (5) is satisfied,
degree n+6 has a new free term C(theta)H_(n+6), where C is smooth,
complex and periodic, constrained only by later equations. In particular B and C are not freely prescribed
loads for the complete formal or physical problem.

More explicitly, expand A and g in angular Fourier modes. Let mu be
either m or -m, and let A_mu denote the corresponding coefficient in (2).
Write g_hat_q for the Fourier coefficient of g at q in Z, to distinguish
it from the wall functions g_1 and g_2. For the product of
A_mu e^(i mu theta) and g_hat_q e^(iq theta), its contribution to B at
frequency mu+q is, when the denominator is nonzero,

    g_hat_q A_mu * 2n(n+4)/[kappa eta zeta(n+3)]
    *[-2mu q-q^2+4b(n+2)-4(k/kappa)^2/(n+1)]
    /[6b(n+3)-2mu q-q^2].                                  (6)

Contributions at coincident frequencies are added. The background
contribution is F_0 A/[6kappa^2 b(n+3)]. At a zero denominator the
total forcing coefficient must vanish; division is prohibited, and
the corresponding homogeneous amplitude is retained.

4. For the specific first resonance n=3, b=3/80, let
g_1=0 and g_2=epsilon cos(theta), epsilon a nonzero real number. Then
m=1, T_6 has no periodic kernel, and the coefficients of e^(+/-2i theta)
in B are exactly

    B_(+/-2)=35epsilon[9+4(k/kappa)^2]
                    A_(+/-1)/[66kappa eta zeta].           (7)

They cannot both vanish. Neither 2 nor -2 belongs to

    S_b={ell in Z: ell^2=1/4+b(j+1)(j+2), j in 3N}.        (8)

Thus the first leading-resonance equation (2) does not imply that
all coefficients remain supported in S_b. This statement
does not assert existence of a complete formal jet or an actual germ
for these perturbed walls. Any later obstruction may instead kill A.

5. A precise conditional limitation of a compact replacement is as
follows. Suppose g_1=0, g_2=epsilon cos(r theta), epsilon!=0 and r a
positive integer, and the other coefficients a_i,h_i,d_i are fixed.
Let H_(S_b) be the closed Fourier subspace of L2(T) supported in (8).
Suppose there exist formal jets as in (1) with infinitely many distinct
least degrees n. If a single closed complex linear space M in L2(T) contains
every angular coefficient of all these jets for the same two walls, then

    M != (inclusion+K)H_(S_b)

for every compact linear K:H_(S_b)->L2(T), where inclusion is the
natural inclusion of H_(S_b) into L2(T). In particular the compact
analytic-smoothing replacement cannot contain this entire collection.

The same conclusion holds if the stated jets are actual smooth
Helmholtz germs in the circular chart and M is instead assumed to
contain all their angular slices on a uniform smaller full-circle
fluid sector. This means that for some rho_0>0 and some nonempty open
interval I of transverse angles, each slice
(theta, rho cos(phi), rho sin(phi)), theta in T, lies in their fluid
domain and belongs to M whenever 0<rho<rho_0 and phi in I.
The germs have the stated smooth one-sided jets at X=Y=0.
That slice assumption implies membership of all normal Taylor
coefficients in M. Existence of infinitely many such actual
germs is an explicit extra hypothesis, not supplied by formal recursion.

For physical context only: this chart is the one about a circle of
radius 1/kappa with inward radial normal and fixed axial normal. If U
is an actual smooth Helmholtz field there, V=(1-kappa X)^(1/2)U satisfies
the PDE in (1). Only the local wall expansions and the explicitly stated hypotheses
are used. None of these conclusions supplies a relation on an arbitrary
open fluid box for general X, or removes any original wall or source.

## proof
# Proof

The finite coefficient algebra and the conditional compactness argument
are proved here. The symbols are defined in the statement.

## 1. Exact recurrence, the two zero walls, and the first resonance

The circular chart has metric diag((1-kappa X)^2,1,1) in (s,X,Y).
Its Laplacian on u is

    Delta_perp u-kappa(1-kappa X)^(-1)u_X
                    +(1-kappa X)^(-2)u_ss.

Substitute u=(1-kappa X)^(-1/2)V. Direct differentiation cancels
the first V_X terms and gives

    (Delta+k^2)u=(1-kappa X)^(-1/2)
       [Delta_perp V+k^2 V+(1-kappa X)^(-2)LV].

This also proves the claimed interpretation for actual fields. For
formal series expand (1-kappa X)^(-2)=sum_(ell>=0)(ell+1)kappa^ell X^ell.
At every j the full recursion is

    Delta_perp V_j=-k^2 V_(j-2)
       -sum_(ell=0)^(j-2-n)(ell+1)kappa^ell X^ell L V_(j-2-ell), (9)

and, for each i,

    V_j(v_i)=-[t^j]sum_(l<j)V_l(theta,t v_i+f_i(theta,t)w_i).    (10)

Every sum or coefficient extraction here is finite. A homogeneous
degree-j solution of a prescribed transverse Laplacian differs from a
particular solution by u(theta)C_j+v(theta)H_j. Its two values fix
both coefficients if sin(jalpha)!=0. If sin(jalpha)=0, the necessary
and sufficient compatibility condition is

    b_2-b_1 cos(jalpha)=P(v_2)-P(v_1)cos(jalpha),                (11)

where P is any particular solution and b_i are the required wall values.
One H_j coefficient then remains free. This proves directly the complete
polynomial-inversion/residual principle (9)-(11); no intermediate
forcing or kernel is discarded.

The first nonzero coefficient is harmonic and vanishes on both rays.
Degree zero is killed by a wall value. For positive degree, vanishing at
v_1 kills C_n and vanishing at v_2 forces sin(nalpha)=0. Hence n is a
positive multiple of three and V_n=A H_n. Since f_i starts at t^4,
the traces at degrees n+1 and n+2 are zero. Equation (9) gives
V_(n+1)=0 and V_(n+2)=-(k^2+L)A T_0 H_n/[4(n+1)]. Here

    Delta_perp(T_0^a H_j)=4a(j+a)T_0^(a-1)H_j,               (12)

and the same identity holds with C_j, by differentiating homogeneous
harmonic polynomials or by using polar coordinates.

At degree n+3 equation (9) has right side -2kappa(LA)XH_n. The identity
2XH_n=H_(n+1)+T_0 H_(n-1) gives the particular solution

    -kappa(LA)[T_0 H_(n+1)/(4(n+2))
                         +T_0^2 H_(n-1)/(8(n+1))].

It vanishes at v_1 and has value
-kappa(LA)sigma zeta n/[8(n+1)(n+2)] at v_2. The required values
are -n a_1 A and -n sigma a_2 A, because
partial_(w_i)H_n(v_i)=n cos(n arg(v_i)). Apply (11), where
cos((n+3)alpha)=eta sigma, to obtain LA=c_n D A. It also gives (3)
with exactly the specified convention for B. There is no relation
on B at this degree.

In theta the equation for A is A_(theta theta)+mu A=0 with
mu=1/4+b(n+1)(n+2)>0. Its general solution is a combination of
exp(+/-i sqrt(mu)theta). A nonzero 2pi-periodic solution requires
sqrt(mu) to be a positive integer. This proves (2), including all
real and complex phase combinations.

## 2. The first fifth-wall entry

A displacement f_i begins by increasing normal degree by three.
Its coefficient of t^5 increases degree by four, and therefore first
acts on V_n at degree n+4. It cannot enter any earlier PDE coefficient:
the PDE coefficients depend on the fixed circular metric, not on the
wall graphs. At n+4 the full PDE is

    Delta_perp V_(n+4)=J_n^2 A T_0 H_n/[4(n+1)]
                                      -3kappa^2 lambda A X^2 H_n. (13)

There is no B, since (9) uses degrees at most n+2. Use

    4X^2H_n=H_(n+2)+2T_0 H_n+T_0^2 H_(n-2)

and (12) to obtain the first two lines of Q_4 as a particular solution.
All its terms vanish at v_1. Its value at v_2 is
kappa^2 lambda sigma eta zeta n/[8(n+1)(n+3)], using
sin(2alpha)=-eta zeta. The last H_(n+4) term of Q_4 cancels this,
because sin((n+4)alpha)=sigma eta zeta. Thus Q_4 solves (13)/A
and has both ray values zero.

The only nonzero shifted lower trace at degree n+4 is
g_i partial_(w_i)(A H_n). A quartic displacement of V_(n+1)
is zero, and two displacements of V_n have degree at least n+6.
This proves the two printed ray conditions. The harmonic correction
in (4) has their values, since

    C_(n+4)(v_1)=1, H_(n+4)(v_1)=0,
    C_(n+4)(v_2)=-sigma/2, H_(n+4)(v_2)=sigma eta zeta.

The degree is nonresonant, so the correction is unique. This proves
(4) without any assignment of B or any series-convergence assumption.

## 3. Full degree n+6 equations and the free terms

Degree n+5 is nonresonant. Equations (9)-(10) therefore solve it
uniquely, including the sixth-order wall coefficients h_i. These are
distinct from the resonance constants c_j. It has no influence on degree n+6: the PDE
there uses degrees at most n+4, and a wall displacement costs at least
three degrees. This is a degree argument, not a truncation.

At degree n+6 the only possible lower trace terms are: the seventh
wall coefficient acting on V_n; the fifth coefficient acting on
V_(n+2); the quartic coefficient acting on V_(n+3); and two quartic
displacements of V_n. The sixth coefficient acting on V_(n+1) is
zero. The last of the listed terms also vanishes, since
partial_(w_i)^2 H_n(v_i)=-n(n-1)sin(n arg(v_i))=0.
Since partial_(w_i)T_0(v_i)=0, the two complete required values are

    b_1=-n d_1 A-a_1[t_1 A+(n+3)B]+n g_1 J_n A/[4(n+1)],
    b_2=-n sigma d_2 A
        -a_2[sigma cos(alpha)t_1 A+(n+3)eta sigma B]
        +n sigma g_2 J_n A/[4(n+1)].                       (14)

The derivative of P_3 at v_1 is

    -kappa lambda[(n+1)/(4(n+2))+(n-1)/(8(n+1))]=t_1.

At v_2 both cos((n+/-1)alpha)=sigma cos(alpha), and the normal
derivative of C_(n+3) vanishes at both rays. This proves the second
derivative value of P_3 used in (14).

The complete PDE right side at this degree is

    -(k^2+L)V_(n+4)-2kappa X L V_(n+3)
       -3kappa^2 X^2 L V_(n+2)-5kappa^4 X^4 L V_n.         (15)

The ell=3 term is zero because V_(n+1)=0; every other possible term
has been displayed. Split its residual (required boundary difference
minus the particular-solution difference) into B, g_i, and background.

For B the PDE right side is -2kappa(LB)XH_(n+3). The calculation in
section 1 applied with j=n+3 gives its particular-solution difference
-kappa(LB)eta sigma zeta(n+3)/[8(n+4)(n+5)]. The B part of
b_2-sigma b_1 is -(n+3)eta sigma D B. Thus the B residual is

    eta sigma(n+3)kappa zeta/[8(n+4)(n+5)] T_(n+3)B.       (16)

The changed part delta V_(n+4) in (4) is harmonic. Equation (12)
therefore gives the particular solution
-T_0(k^2+L)delta V_(n+4)/[4(n+5)] for its part of (15).
Its values at the two rays are respectively
n(k^2+L)(g_1 A)/[4(n+5)] and
n sigma(k^2+L)(g_2 A)/[4(n+5)]. Subtract these from the last terms
of (14). With g=g_2-g_1, the exact additional residual is

    R_g=n sigma/4[g J_n A/(n+1)-(k^2+L)(g A)/(n+5)].       (17)

This is where the tangential derivatives of the varying wall enter.
In particular they were not omitted by treating g as a constant.

For completeness the rotational background residual is evaluated next.
It is sigma R_0 A, with R_0 as printed in the statement. To check all
of it without a large Cartesian expansion, factor A symbolically from (15)'s background and substitute the
polynomial factors P_3, Q_4 and -J_n T_0 H_n/[4(n+1)]. This does
not divide by a value of A and is valid at its zeros:

    F_bg=-J_n Q_4-2kappa lambda X P_3
         +3kappa^2 lambda J_n X^2 T_0 H_n/[4(n+1)]
         -5kappa^4 lambda X^4 H_n.                         (18)

Only angular offsets +/-2,+/-4, and the C terms matter in the ray
difference of a particular solution. The H_n terms have zero
difference. The coefficients of T_0 H_(n+2), T_0^3 H_(n-2),
H_(n+4), and T_0^4 H_(n-4) in (18) are, respectively,

    u_2=3kappa^2 lambda J_n/[16(n+3)]
        +kappa^2 lambda^2/[4(n+2)]
        +3kappa^2 lambda J_n/[16(n+1)]-5kappa^4 lambda/4,
    u_-2=kappa^2 lambda J_n/[4(n+1)]
                          +kappa^2 lambda^2/[8(n+1)]-5kappa^4 lambda/4,
    u_4=kappa^2 lambda J_n n/[8(n+1)(n+3)]-5kappa^4 lambda/16,
    u_-4=-5kappa^4 lambda/16.

These follow from twice applying 2XH_j=H_(j+1)+T_0 H_(j-1).
At n=3 the notation T_0^4 H_-1 means -T_0^3 H_1, a polynomial;
a particular inverse under Delta_perp is
-T_0^4 H_1/[20(n+1)]=-T_0^4 H_1/80 at n=3, because
Delta_perp(T_0^4 H_1)=80 T_0^3 H_1. This is a convention for the
entire polynomial product, not a definition of a negative-index
harmonic polynomial. It retains the endpoint term.
By (12), and sin(2alpha)=-eta zeta, sin(4alpha)=eta zeta,
the ray difference of this H part, divided by sigma, is eta zeta Z,
where

    Z=-u_2/[8(n+4)]+u_-2/[16(n+2)]
                         +u_4/[4(n+5)]-u_-4/[20(n+1)].

For an explicit all-n denominator check, put
D_n=128(n+1)(n+2)(n+4)(n+5). In Z/(kappa^2 lambda), the
coefficients of J_n, the additional lambda, and kappa^2 are,
respectively, -6n/D_n, -3n(n+5)/D_n, and
2n(n^2+6n-7)/D_n. Substituting J_n=k^2+lambda gives precisely
the displayed expression for Z. Here lambda=c_n D is nonzero.
The C part of (18) is 2kappa lambda n a_1 X C_(n+3).
Its particular solution is

    kappa lambda n a_1[T_0 C_(n+4)/(4(n+5))
                                +T_0^2 C_(n+2)/(8(n+4))].

Both cos((n+4)alpha) and cos((n+2)alpha) equal -sigma/2.
Its ray difference is consequently
-3sigma kappa lambda n a_1(3n+13)/[16(n+4)(n+5)].
Finally, the background part of b_2-sigma b_1 in (14) is
sigma[-n(d_2-d_1)+(a_1+eta a_2/2)t_1]A. This proves the formula
sigma R_0 A for the full background residual.

Sum (16), (17), and sigma R_0 A and set the total equal to zero
as required by (11). Solving for T_(n+3)B gives (5), since

    (k^2+L)(gA)-gJ_n A=g''A+2g'A'.

After this scalar condition holds, the first wall fixes the C_(n+6)
correction; H_(n+6) remains free. This proves that all free resonant
coefficients named in the statement are retained.

## 4. Exact frequency coefficients and the diagnostic case

On e^(iell theta), T_(n+3) has multiplier

    kappa^2[1/4+b(n+4)(n+5)-ell^2].                       (19)

For mu in {m,-m}, the contribution of g_hat_q A_mu to the bracket
in (5) is

    kappa^2[-2mu q-q^2+4b(n+2)-4(k/kappa)^2/(n+1)]g_hat_q A_mu.

Use mu^2=m^2=1/4+b(n+1)(n+2) in (19) at ell=mu+q to obtain (6).
The background multiplier at ell=+/-m is 6kappa^2 b(n+3)>0.
If (19) is zero, the periodic Fourier equation requires zero total
forcing at that ell and leaves that homogeneous coefficient free.
All nonzero multipliers can be divided: for fixed n, their inverses
are bounded outside the finite kernel and decay like ell^(-2), so
the solution of (5) is smooth when the forcing is smooth. This is
solvability of this one equation, not convergence of the normal series.

For n=3 and b=3/80, (19) uses 1/4+b*7*8=47/20, not an integer
square, so B has no periodic homogeneous term. At mu=1,q=1 the
dimensionless numerator in (6) is -9/4-(k/kappa)^2 and the
denominator is -33/20. The prefactor is 7/(kappa eta zeta) and
g_hat_1=epsilon/2. This gives (7) at +2. At mu=-1,q=-1,
mu q=1 and q^2=1, while g_hat_-1=epsilon/2, giving exactly the
same multiplier at -2. At least one of A_(+/-1) is nonzero, and
9+4(k/kappa)^2>0. The condition 2 in S_(3/80) would require
(j+1)(j+2)=100, which lies strictly between 9*10 and 10*11 and
is not attained by any integer j. This proves assertion 4.

For example the zero-frequency term of B is also retained:

    B_0=35epsilon[7-4(k/kappa)^2](A_1+A_-1)
                                     /[94kappa eta zeta].

It may vanish, which is why the nonzero +/-2 coefficients, not a
presumed nonzero mean, are the robust diagnostic.

## 5. Conditional compact-space obstruction

We first prove the needed property of S_b rather than import it from
C076. If infinitely many positive m belong to S_b, their associated
n satisfies

    n+3/2=sqrt(m^2/b+(b-1)/(4b))
         =m/sqrt(b)+O(1/m).                               (20)

If 1/sqrt(b) is irrational and two distinct large admissible m,m'
had bounded positive difference infinitely often, pass to a subsequence
with m'-m=h a fixed positive integer. The integer n'-n is bounded;
pass again so it is constant. Equation (20) makes it tend to
h/sqrt(b), an irrational number, a contradiction.

If 1/sqrt(b)=u/v is a reduced positive rational, the defining equality
is

    (2um-v(2n+3))(2um+v(2n+3))=u^2-v^2.

For u!=v only finitely many integer factor pairs are possible. For
u=v reduction gives u=v=1 and 2m=2n+3, impossible by parity.
Thus S_b is finite in this case. Reflection to negative m shows in
all cases that after removing a finite set, its minimum pairwise
spacing is arbitrarily large.

Now suppose the infinite family in assertion 5 exists. Its leading
angular functions A_j have distinct positive frequencies m_j tending
to infinity, each supported in {m_j,-m_j}. Normalize their L2 norms
to one by scaling the corresponding formal jets; linearity preserves
every compatibility identity. If all their angular coefficients belong
to M, the leading equation gives A_j in M. From (4), taking any
coefficient or polynomial evaluation where H_(n+4) is nonzero, we
also obtain cos(r theta)A_j in M, because g_1=0, g_2=epsilon cos(r theta)
and Q_4 has constant coefficients.

After discarding finitely many j, spacing greater than 4r and m_j>2r
ensure that the four frequencies +/-m_j+/-r lie outside S_b and
that these four-element sets are disjoint for distinct j. The vectors
cos(r theta)A_j are therefore mutually orthogonal members of
M intersect H_(S_b)^perp, each with norm 1/sqrt(2). This intersection
is infinite dimensional.

For a compact K:H_(S_b)->L2(T), put S=inclusion+K and let P be
orthogonal projection onto H_(S_b). If Sh lies in H_(S_b)^perp,
then (I+PK)h=0. The kernel of I+PK is finite dimensional: otherwise
an orthonormal sequence h_j in the kernel would have PKh_j with a
convergent subsequence by compactness, but h_j=-PKh_j cannot have
such a subsequence. It follows that
S(H_(S_b)) intersect H_(S_b)^perp is contained in the image of that
finite-dimensional kernel and is finite dimensional. This contradicts
the preceding paragraph and proves assertion 5.

Finally, for actual smooth germs and each integer j>=0, pick j+1
fixed transverse directions strictly inside the sector with distinct
finite slopes. For sufficiently small positive
rho their entire theta circles are in the actual common fluid, uniformly
in theta. If all these slices lie in a closed M, Taylor's formula,
with uniform smooth remainder on the compact theta circle, shows
successively that every directional normal Taylor coefficient belongs
to M: subtract the lower coefficients, divide by rho^j and take its
L2 limit. On a direction with nonzero X component, dividing a homogeneous
degree-j polynomial evaluation by that component to power j gives a
polynomial of degree at most j in the slope. Its values at the j+1
distinct slopes determine its coefficients by the invertible Vandermonde
matrix. Thus all angular coefficients belong to M. The multiplier (1-kappa X)^(1/2) is theta independent on each
slice and does not change membership. No value through material is
used. This completes the proof of the stated conditional result.

## intuition
The fifth normal wall coefficient enters after the first third-angle resonance, forces shifted angular modes, and feeds back into the previously free amplitude at the next resonance. The conditional compact-space obstruction concerns a family of actual or formal germs and does not assume that infinitely many such germs exist.
---
fact_id: c3b12ad171482057
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: [9186596065d1c965]
glossary_introduces: {}
external_refs: []
---

## statement
# Complete formal solution space above a separated resonance

Let k,kappa>0, alpha in {pi/3,2pi/3}, eta=cos(3alpha),
zeta=sin(alpha), theta in T=R/(2pi Z), and let v_1=(1,0),
v_2=(cos(alpha),sin(alpha)). Let w_i be v_i rotated by pi/2.
Let a_1,a_2,epsilon be real constants and r a positive integer. Set

  f_1(theta,t)=a_1 t^4,
  f_2(theta,t)=a_2 t^4+epsilon cos(r theta)t^5,
  D=a_2-eta a_1<0,
  b=-8D/(kappa^3 zeta)>0,
  mu(x)=sqrt(1/4+b(x+1)(x+2)), x>=0,
  L=kappa^2(partial_theta^2+1/4).

Fix n in {3,6,9,...} such that m=mu(n) is a positive integer.
Suppose there is delta>0 such that mu'(x)>=r/3+delta for every x>=n.
Let X,Y be real transverse coordinates and t a real wall parameter.
For nonnegative integers d write H_d(X,Y)=Im(X+iY)^d and
C_d(X,Y)=Re(X+iY)^d.

Then the coefficientwise system

  (partial_X^2+partial_Y^2)V+k^2 V+(1-kappa X)^(-2)L V=0,
  V(theta,t v_i+f_i(theta,t)w_i)=0, i=1,2,

has exactly one formal solution V=sum_{d>=n}V_d satisfying

  V_n=e^(im theta)H_n,
  supp Fourier(V_{n+s}) subset {m+q r: q in Z, |q|<=floor(s/3)}
  for every integer s>=0.

Here V_d is a homogeneous polynomial of degree d in X,Y with smooth
complex periodic coefficients, and its Fourier support means the union
of the supports of those scalar coefficients. Uniqueness is within the
printed support cone. No uniqueness among formal series outside it is
asserted. Negative leading frequency gives the conjugate solution.

Every scalar coefficient is a trigonometric polynomial. The construction
retains every actual periodic kernel: at each later harmonic degree
l=n+3j, j>=1, the entire forcing lies in the stated cone, whereas all
periodic zero modes of

  T_l=L-8(l+1)(l+2)D/(kappa zeta)

lie outside it. Their forcing is identically zero before their amplitudes
are set to zero. On the retained frequencies ell the multiplier obeys

  kappa^2(mu(l)^2-ell^2)>=3 kappa^2 delta j mu(l).

There is also a complete, but nonanalytic, growth bound. Put z=X+iY,
w=X-iY. For a homogeneous polynomial
P=sum_{a+c=d,ell in Z}p_{a,c,ell}e^(iell theta)z^a w^c,
where a,c are nonnegative integers, define

  ||P||_{tau,m}=sum |p_{a,c,ell}| exp(tau |ell-m|), tau>=0.

For each tau>=0 there is C_tau>0, depending only on
k,kappa,a_1,a_2,epsilon,r,delta,tau (not on n when these data and delta
are fixed), such that

  ||V_{n+s}||_{tau,m} <= [C_tau (n+1)^2]^s s!, s>=0.

This is a Gevrey-one upper bound in excess transverse degree, in the
explicit coefficient convention just defined. It does NOT establish
either convergence or divergence of V. In particular it supplies no
positive transverse radius for an actual full-circle fluid sector.

The complete higher-order formal solution space can also be described.
For the same fixed data set

  A_n={q in {3,6,9,...}: q>=n and mu(q) is a positive integer}.

For each q in A_n, let V^{q,+} be the normalized solution just constructed
with leading degree q and positive leading frequency mu(q), and let
V^{q,-} be its conjugate. Then EVERY formal solution of the two-wall/PDE
system vanishing in degrees below n has the unique form

  sum_{q in A_n}(c_{q,+} V^{q,+}+c_{q,-} V^{q,-}),

where the complex numbers c_{q,+},c_{q,-} are arbitrary. This sum is
interpreted coefficientwise: only finitely many summands contribute at
any fixed transverse degree. In particular, all actual later periodic
kernels are retained as independent formal seed parameters. At degree q
the Fourier coefficient at +/-mu(q) is exactly c_{q,+/-}H_q; lower seeds
have no component at either frequency.

If A_n is infinite, some of these complete compatible formal series
diverge: choosing c_{n,+}=1 and, for q>n in A_n,
c_{q,+}=exp(q^2), with all c_{q,-}=0, gives no uniformly convergent normal Taylor
series on any positive-radius full-circle transverse sector. This does
not establish divergence of an individual normalized V^{q,+}.
Arithmetic infinitude is a separate hypothesis, not proved here.

Conditional consequence, using native fact 9186596065d1c965: define

  S_b={ell in Z: ell^2=1/4+b(q+1)(q+2) for some q in {3,6,9,...}},

and let H_{S_b} be the closed span in L2(T) of exp(iell theta), ell in S_b.
If A_n is infinite and epsilon!=0, no closed complex linear subspace M
of L2(T) containing every angular coefficient of all the normalized seeds
V^{q,+/-}, q in A_n, can have the form

  M=(iota+K)H_{S_b},

where iota is inclusion in L2(T) and K:H_{S_b}->L2(T) is a compact
linear operator. The actual-germ version of this obstruction still
requires actual germs and a common full-circle fluid sector.

These are local formal statements for the two exact analytic wall graphs.
They construct no physical scattering field, obstacle pair, additional
source, open-fluid relation, or general X/CB/SC uniqueness theorem.

## proof
# Complete formal construction and its growth estimate

## 1. Canonical transverse inversion and both wall equations

Use the notation of the statement. In independent complex polynomial
variables z=X+iY,w=X-iY, Delta_perp=4 partial_z partial_w. For a
homogeneous polynomial of degree d-2 define

  I_d(z^a w^c)=z^(a+1)w^(c+1)/[4(a+1)(c+1)].                 (P1)

Then Delta_perp I_d is the identity, and I_d has no pure z^d or w^d
monomials. All homogeneous solutions of the prescribed Laplacian differ
from I_d of the right-hand side by u C_d+v H_d. This follows by applying
partial_z partial_w to the monomial expansion: its kernel consists of
the two pure monomials. This also fixes a convention for every free
harmonic amplitude.

We use the exact recurrence (9)--(11) of fact 9186596065d1c965:

  P_d=I_d[-k^2 V_{d-2}
        -sum_{h=0}^{d-n-2}(h+1)kappa^h X^h L V_{d-2-h}],    (P2)
  b_{i,d}=-[t^d]sum_{q<d}V_q(theta,t v_i+f_i(theta,t)w_i).  (P3)

Set c=b_{1,d}-P_d(v_1). If sin(d alpha)!=0, then

  V_d=P_d+c C_d+
      [b_{2,d}-P_d(v_2)-c cos(d alpha)]H_d/sin(d alpha).    (P4)

The absolute value of the sine is zeta at every such degree. If d is
a positive multiple of three, define W_d=P_d+c C_d. The compatibility
condition is

  R_d=b_{2,d}-cos(d alpha)b_{1,d}
       -P_d(v_2)+cos(d alpha)P_d(v_1)=0.                  (P5)

When it holds, V_d=W_d+A_d H_d, where A_d is an as yet undetermined
smooth periodic function. No kernel has been divided in (P4) or (P5).

## 2. The complete triangular block

Set V_d=0 for d<n and V_n=e^(im theta)H_n. The accepted recurrence
gives V_{n+1}=0, V_{n+2}=-(k^2+L)e^(im theta)(X^2+Y^2)H_n/[4(n+1)].
At degree n+3, (P5) is zero precisely because m^2=mu(n)^2.

Now fix l=n+3j, j>=1. Suppose all coefficients below l have been fixed
and compatibility at degree l has already been satisfied by the preceding
block. Calculate W_l by (P2)--(P5) and leave V_l=W_l+A_l H_l.
The coefficient V_{l+1} is independent of A_l: its PDE uses degrees
at most l-1, and every nonconstant wall substitution costs at least
three degrees. Calculate it by (P4). The coefficient V_{l+2} can be
calculated after A_l is fixed. Its variation is

  delta V_{l+2}=-(k^2+L)A_l (X^2+Y^2)H_l/[4(l+1)].        (P6)

Indeed its changed wall values are zero, and this particular polynomial
also has zero values on both rays. Degree l+3 compatibility uses degrees
at most l+1 in the PDE and at most l in the wall values. Consequently
neither V_{l+2} nor any later free coefficient enters it.

Let sigma_l=cos(l alpha). Vary A_l alone, keeping lower coefficients
fixed. At degree l+3 the changed PDE right-hand side is
-2 kappa X(L A_l)H_l. Its canonical inverse is

  -kappa(L A_l)[(X^2+Y^2)H_{l+1}/(4(l+2))
            +(X^2+Y^2)^2 H_{l-1}/(8(l+1))].              (P7)

To verify (P7), use 2XH_l=H_{l+1}+(X^2+Y^2)H_{l-1} and
Delta_perp((X^2+Y^2)^a H_q)=4a(q+a)(X^2+Y^2)^(a-1)H_q.
At v_1 it is zero and at v_2 it is
-kappa sigma_l zeta l (L A_l)/[8(l+1)(l+2)]. The required wall
values vary by -l a_1 A_l and -l sigma_l a_2 A_l. Thus (P5) at l+3
changes by

  K_l T_l A_l,
  K_l=sigma_l kappa zeta l/[8(l+1)(l+2)].                (P8)

The fifth-wall term acts on V_l first at l+4. All higher powers of the
wall displacements cost still more. Let R_l^0 be the complete residual
(P5) at degree l+3 with A_l=0. Then its exact equation is

  K_l T_l A_l=-R_l^0.                                  (P9)

This defines R_l^0 by finite coefficient extraction and includes every
background, fifth-wall and nonlinear wall-substitution contribution.
It is not a prescribed independent forcing.

After solving (P9), fix V_l, compute V_{l+2}, and compute W_{l+3}.
The compatibility for W_{l+3} is now paid. This advances the induction
by three degrees. The described order verifies all PDE coefficients and
both complete formal wall identities, with no circular dependence.

## 3. Support induction and all actual kernels

Denote E_s={m+q r: |q|<=floor(s/3)}, for s>=0. All transverse inversions,
ray evaluations and theta derivatives preserve theta frequencies.

A contribution to a wall coefficient from V_{n+t} using p>=1 normal
displacements, of which a are fifth-wall factors, has degree
n+t+3p+a and shifts theta frequency by at most ar. Here 0<=a<=p;
on the first wall a=0. The binomial expansion of a homogeneous
polynomial gives exactly these possibilities and finitely many at each
degree, including mixed powers and repeated fifth coefficients.

If the final degree is n+s, the shift count from the leading m is at
most

  floor((s-3p-a)/3)+a=floor((s-a)/3)-p+a<=floor(s/3).      (P10)

At a resonant compatibility degree s=3j+3 it is at most j, because

  j+1-p-ceil(a/3)+a<=j.                                  (P11)

For a=0 this uses p>=1; for a>=1 use p>=a and ceil(a/3)>=1.
The PDE for degree l+3 uses coefficients of degree at most l+1,
which have shift count at most j. For W_l alone the count is at most
j-1, by the same calculation with s=3j. Formula (P4) consequently
also gives the required count for V_{l+1} before A_l has been fixed.
These observations prove inductively that the complete R_l^0 in (P9)
is supported in E_{3j}.

By integration of the derivative hypothesis,

  mu(l)>=m+rj+3delta j.

Every ell in E_{3j} satisfies |ell|<=m+rj. Hence

  kappa^2(mu(l)^2-ell^2)
    >=3kappa^2 delta j mu(l)>0.                          (P12)

Define A_l at each ell in E_{3j} by (P9) and set all its other Fourier
coefficients to zero. If mu(l) is an integer, both of the actual periodic
zero modes +/-mu(l) lie outside E_{3j}. The residual there is zero by
(P10)--(P11), before either free amplitude is set to zero. Thus (P9)
is solved at every Fourier frequency. This proves existence.

For uniqueness within the cone, the first degree at which two normalized
solutions differ is harmonic and has degree l in 3N. It has form A_l H_l;
the lower coefficients of the difference are zero. Its next resonant
compatibility is T_l A_l=0 by (P8). Its support is in E_{l-n}, on
which (P12) is nonzero. Therefore A_l=0, a contradiction. Real coefficients
in all equations prove the assertion about complex conjugation.

## 4. A simultaneous coefficient majorant

Write u_d=||V_d||_{tau,m}. Evaluation on either unit ray and multiplication
by X have norm at most one in this norm. From (P1),

  ||I_d F||_{tau,m} <= ||F||_{tau,m}/[4(d-1)],            (P13)

since (a+1)(c+1)>=a+c+1=d-1. For coefficients already inside the cone,

  ||L V_q||_{tau,m}<=M_q u_q,
  M_q=kappa^2[(m+r floor((q-n)/3))^2+1/4].               (P14)

The centered Fourier weights obey convolution estimates: multiplication
by a periodic scalar g costs its uncentered weighted Fourier l1 norm.
In particular cos(r theta) costs exp(tau r).

Put A=max(|a_1|,|a_2|), E=|epsilon|exp(tau r),
chi(t)=A t^3+E t^4. For any nonnegative coefficient list u, define

  p_d[u]=[k^2 u_{d-2}
       +sum_{h=0}^{d-n-2}(h+1)kappa^h M_{d-2-h}u_{d-2-h}]
       /[4(d-1)],                                      (P15)
  b_d[u]=sum_{q=n}^{d-3}u_q sum_{p=1}^{q}
                  binom(q,p)[t^(d-q)]chi(t)^p.           (P16)

Terms with an index below n are zero. Then ||P_d||<=p_d[u] and
both required wall norms are <=b_d[u]. To see (P16), write each monomial
on a displaced ray as e^(i(a-c)phi)t^q(1+i f/t)^a(1-i f/t)^c.
The sum of absolute coefficients with p factors f/t is at most
sum_{h=0}^p binom(a,h)binom(c,p-h)=binom(q,p). This proves the bound
for all nonlinear substitutions, with no omitted derivatives of the
wall function. Tangential derivatives of its coefficient products are
already accounted for by (P14) at subsequent PDE steps.

There is a constant C_alpha such that the norm of (P4), or the norm of
W_d at a compatible resonant degree, is at most

  C_alpha(p_d[u]+b_d[u]).                               (P17)

For example C_alpha=4+4/zeta suffices by the explicit formula (P4).
At l=n+3j form the list u^0 using the already known coefficients,
u_l^0=||W_l||, u_{l+1}^0=||V_{l+1}||. The exact residual bound and
(P12) give

  ||A_l|| <= B_*/j (p_{l+3}[u^0]+b_{l+3}[u^0]),         (P18)

where B_* depends only on kappa,zeta,b,delta. In fact one can use
B_*=16/(kappa^3 zeta delta sqrt(b)): (P5) costs at most twice the
sum, |K_l|^-1=8(l+1)(l+2)/(kappa zeta l), and
mu(l)>=sqrt(b)(l+1). Equations (P15)--(P18) control all four operations
in one triangular positive majorant.

## 5. Closing a factorial bound

We give the coefficient estimate without replacing (P18) by a generic
spectral-gap slogan. Constants in this paragraph may increase, but depend
only on the fixed data and tau, not on n,s, or the large parameter B.
Put N=n+1. Since m=mu(n)<=C N and M_q<=C(q+1)^2, (P15) implies

  p_{n+s}[u] <= C N(s+1) sum_{h=2}^s C_0^h u_{n+s-h}.    (P19)

Here C_0>=1 absorbs kappa^(h-2)(h-1); the k^2 term is also included.
The estimate (n+s+1)^2/(n+s-1)<=C N(s+1) proves the claim.
Each wall summand in (P16) is bounded by

  u_{n+s-h} [N(s-h+1)]^p binom(p,a) A^(p-a)E^a/p!,
  h=3p+a, 0<=a<=p.                                    (P20)

We use n+s-h<=N(s-h+1). All summands for which s-h<0 are absent.

Suppose inductively that u_{n+t}<=B^t t! for the already fixed t<s.
Take B>=C N^2 with a sufficiently large constant C. For any h>=p and
t>=0,

  (t+1)^p t! <= (t+h)!.                                 (P21)

This follows by keeping the first p factors in the product
(t+h)!/t!, each of which is at least t+1. If at least one further
factor is available it gives the corresponding additional denominator.
Combining (P19)--(P21), summing the geometric h-series in (P19), and
summing the wall series by

  sum_{p>=1} [N(A+E)/B^3]^p/p!
           =exp(N(A+E)/B^3)-1,                          (P22)

gives p_{n+s}[u]/(B^s s!)<=C N/B^2 for s>=2 and
b_{n+s}[u]/(B^s s!)<=C N/B^3 once B>=2C_0 and
B^3>=N(A+E). The first estimate uses
(s+1)(s-h)!/s!<=3/2 for h>=2 and s>=h. Thus ordinary
nonresonant steps are bounded by B^s s! once C is enlarged.
Formula (P22) is an upper bound since the additional a powers of
B^-1 are at most one. Retaining spare factorial factors gives the
following sharper bounds
at a resonant step s=3j>=3:

  ||W_{n+s}|| <= C N B^(s-2)(s-1)!,
  ||V_{n+s+1}|| <= C N B^(s-1)s!.                        (P23)

For the second line every input has excess degree <=s-1; its h=2
PDE term is at most C N(s+2)B^(s-1)(s-1)!, which is <=3 C N
B^(s-1)s!. Every other PDE term has an additional factor C_0/B.
The first wall displacement there has h>=3, hence has at least one
additional factorial factor compared with this h=2 term. For the
first line use (s+1)(s-2)!<=2(s-1)! for s>=3. For completeness,
divide a wall summand in (P20) by N B^(s-2)(s-1)! and put t=s-h.
Since h-1>=p, (P21) bounds the factorial ratio by one. Summing leaves
at most

  (B^2/N)[exp(N(A+E)/B^3)-1]<=C/B.

The same displayed inequality with s replaced by s+1 bounds the wall
sum for the second line of (P23); its inputs have index at most s-2.
This proves (P23) for every displacement multiplicity.

Insert (P23) into the residual at excess degree s+3 with A_{n+s}=0.
For its PDE part, separate h=2, h=3, and h>=4 in (P19). The h=2 term
uses V_{n+s+1}; the h=3 term uses W_{n+s}; the remaining terms use
indices at most s-1. This gives

  p_{n+s+3}[u^0] <= C N^2 B^(s-1)(s+1)!.                (P24)

For the wall part, the p=1,a=0 term uses W_{n+s}, and p=1,a=1 uses
V_{n+s-1}. For p>=2 the input index is t=s+3-h<=s-3 and
h-3>=p. Apply (P21) with h replaced by h-3; the finite sum is
controlled as in (P22). Consequently

  b_{n+s+3}[u^0] <= C N^2 B^(s-1)s!.                     (P25)

More explicitly, divide a p>=2 summand by N^2 B^(s-1)s! and put
t=s+3-h. The factorial ratio (t+1)^p t!/(t+h-3)! is at most one,
because h-3>=p. The remaining sum is bounded by

  sum_{p>=2} N^(p-2)(A+E)^p B^(4-3p)/p!,

which is bounded by a fixed constant when B^3>=N(A+E) and B>=1.
The two p=1 terms have
the claimed bound directly from (P23) and the induction hypothesis.

Since j=s/3, (P18), (P24) and (P25) yield

  ||A_{n+s}|| <= C N^2 B^(s-1)s!.                        (P26)

The ratio (s+1)/s in this estimate is bounded by 4/3. By taking the
constant in B=C_tau N^2 large enough, the sum of (P23)'s first bound
and (P26) is at most B^s s!. After fixing A_{n+s}, the ordinary
estimate handles V_{n+s+2}. The previously calculated V_{n+s+1}
also satisfies the ordinary bound. The base cases are V_n of norm
one, V_{n+1}=0, and the displayed formula for V_{n+2}, bounded by
C N<=2B^2. This closes the induction.

The bound in the statement follows. Without the centered norm, the
holomorphic theta-strip bound carries the additional factor exp(tau m).
The factorial normalization has a radius at least 1/[C_tau(n+1)^2];
this is a radius for the factorially divided series, not for V.

## 6. Completeness of the formal seed family and a conditional divergence

The same delta works for every q>=n, because the derivative hypothesis
holds on the entire interval [n,infinity). Thus each admissible degree
q in A_n has both normalized formal seeds V^{q,+},V^{q,-}. Any array
of complex seed coefficients defines a formal solution by their sum:
at any fixed degree only the finitely many q not exceeding that degree
contribute, and every PDE or wall coefficient extraction is finite.

Conversely, let W be any full formal solution with smooth periodic
coefficients, vanishing below n. Its first nonzero degree q is harmonic
and zero on the two rays, so it is a positive multiple of three and its
coefficient is A(theta)H_q. The first compatibility, using (P8) with
all lower coefficients zero, says T_q A=0. Expanding a smooth periodic
function in Fourier series gives A=c_+e^(i mu(q)theta)+c_-e^(-i mu(q)theta),
and nonzero A is possible only for q in A_n. Subtract the corresponding
two normalized seeds. The remainder is another full formal solution
with larger first nonzero degree. Repeating in increasing transverse
degree gives the asserted coefficientwise representation. At each
finite degree this uses only finitely many subtractions.

It is also useful to identify the seed parameters directly. For p<q
in A_n, the cone of either seed V^{p,+/-} at degree q obeys

  |ell|<=mu(p)+r(q-p)/3<mu(q),

by integration of the common strict derivative bound. Therefore all
lower seeds have zero Fourier coefficients at +/-mu(q) in degree q.
The two new seeds have precisely e^(+/-i mu(q)theta)H_q at that degree.
This proves that the degree-q coefficients at these two Fourier modes
are exactly c_{q,+/-}H_q. It proves uniqueness and explicitly retains
both periodic kernel parameters at every later admissible degree.
No assertion about a free parameter was obtained by dropping nonzero
kernel forcing: lower-seed forcing avoids these frequencies by section 3.

Suppose now that A_n is infinite. Choose c_{n,+}=1, c_{q,+}=exp(q^2)
for q>n, and all negative seed coefficients zero. The resulting full
formal solution still has leading coefficient e^(im theta)H_n. Its
degree-q Fourier coefficient at mu(q), for q>n, is exactly exp(q^2)H_q.
On a unit transverse ray of angle phi this is exp(q^2)sin(q phi).
For any nonempty open interval I of such angles, sup_{phi in I}
|sin(q phi)|=1 for all sufficiently large q. Consequently

  sup_{theta in T,phi in I}|V_q(theta,cos(phi),sin(phi))|
    >=exp(q^2)

for all sufficiently large q in A_n, since a Fourier coefficient is
bounded by the supremum norm of its periodic function. For any rho>0
the homogeneous series terms rho^q V_q therefore do not tend uniformly
to zero on T times I. This rules out uniform normal-series convergence
on every positive-radius full-circle sector. It is a counterexample
only to automatic convergence of ALL compatible formal series when
infinitely many independent seed parameters are present. It says
nothing about convergence of any one normalized seed and constructs
no solution to the physical scattering problem.

If an actual holomorphic germ on an angular strip of width tau and
a complex transverse polydisc of radius rho has coefficient bound M,
Cauchy's integral estimate and the pure z^q coefficient H_q=(z^q-w^q)/(2i)
give the necessary seed bound |c_{q,+/-}|<=2M rho^(-q)exp(-tau mu(q))
on smaller closed strips/polydiscs. This bound is necessary, not shown
sufficient: sufficiency also needs analytic estimates for the normalized
seed functions uniformly in q. This observation identifies the extra
family norm that cannot be inferred from individual formal existence.

## 7. Scope and the formal conditional consequence

If the fixed data admit infinitely many n obeying the two printed
conditions, sections 1--3 give the complete formal jets needed in
assertion 5 of fact 9186596065d1c965. That verified conditional result
then excludes a single compact perturbation of its old sparse angular
space containing all coefficients of these formal jets. The arithmetic
infinitude is not proved here, and no instance is sought.

The growth bound has an s! factor. It provides no ordinary transverse
radius, even for one n, and no genuine open full-circle fluid sector.
Sections 1--5 neither establish nor disprove actual analytic convergence
of a normalized seed. Section 6 only proves the stated conditional
divergence for an unrestricted infinite formal sum.
In particular they cannot be used to invoke the actual-germ version of
the compact-space obstruction, a restriction-closed relation on fluid
boxes, or a unit-plane-wave source consumer. The diagnostic
n=3,b=3/80,r=1 is outside the slope hypothesis and is not settled here.

## intuition
The strict Fourier cone stays below every later resonant frequency. The full three-degree residual therefore determines each normalized seed without discarding any forced kernel. All genuine later kernels survive as independent seeds. A complete factorial majorant controls the coefficients but leaves analytic convergence of a normalized seed unresolved.

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: check-referenced-statements
description: Validate externally referenced theorems by querying arXiv theorem search first and Codex's built-in web search second. Use when a markdown proof cites statements from external papers.
---

# Check Referenced Statements

Validate every external-paper reference used in the proof.

## Input Contract

For each cited external theorem/lemma/definition:

- location where it is used,
- the full referenced statement text.

## Procedure

1. Query `search_arxiv_theorems` using the full referenced statement as `query`.
2. Inspect returned results and compare theorem text directly to the referenced statement in reasoning.
3. Expand the definitions and terminology appearing in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the same words in the current proof mean the same thing as they do in the cited paper. In mathematics, identical words can carry different definitions in different contexts. Distinguish similar-looking definitions: compare their exact formulas, notation, and quantifiers; do not collapse two just because the names or formulas look close.
5. Accept as matched and applicable only when both are true:
   - the result clearly corresponds to the cited statement,
   - the contextual definitions and hypotheses align with the current problem.
6. If the theorem exists but the current proof uses different definitions, hypotheses, ambient objects, or a subtly different defining formula, record a critical error for incorrect application.
7. If the proof uses the cited statement to derive further conclusions, verify that transition too: a hand-wavy specialization or instantiation is a `gap`; a logically invalid transition is a `critical_error`; if it deduces one property from another, compare their exact defining formulas before accepting.
8. If no match is found, use Codex's built-in web search with the same statement text.
9. If still not found, emit a critical error:
   - location: where the citation is used,
   - issue: referenced theorem appears non-existent or incorrectly cited.
10. When a step cites an internal `fact_id` (16 hex characters) rather than an external paper, apply the verifier contract's P3-supplement **chain check** (`agents/contracts/verifier.md`): read the cited fact from the project fact graph and, if its own statement carries an unproven conditional premise, record the inherited defect as a `critical_error`. Read and apply the wording from the contract; do not fork it here.
11. Keep each reference check in context for the synthesis step (you persist nothing —
   the verifier is stateless).

Do not rely on dedicated comparison utility code; perform comparison through careful reasoning.

## Output Contract

Produce one record per reference check, kept in context for synthesis:

```json
{
  "location": "Lemma 2",
  "referenced_statement": "Exact statement text",
  "context_expansion": "In the cited paper, 'regular' means regular with respect to the valuation topology.",
  "arxiv_match_found": false,
  "web_match_found": false,
  "critical_error": {
    "location": "Lemma 2",
    "issue": "Referenced external theorem was not found in arXiv search or Codex built-in web search."
  }
}
```

## Tools

- `search_arxiv_theorems`
- Codex's built-in web search

(Findings stay in context for synthesis — nothing is persisted.)

exec
/bin/bash -lc 'cat ../fact_graph/facts/f86e3c9327b099ee.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: f86e3c9327b099ee
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: []
glossary_introduces: {}
external_refs: []
---

## statement
Let k,kappa>0, alpha in {pi/3,2pi/3}, eta=cos(3alpha), zeta=sin(alpha),
theta in R/(2pi Z), v_1=(1,0), v_2=(cos(alpha),sin(alpha)). Let x,y be
real transverse coordinates, z=x+iy, w=x-iy, T_0=x^2+y^2, and
C_d=(z^d+w^d)/2, H_d=(z^d-w^d)/(2i). These extend as polynomials in
independent complex z,w. Let Delta=partial_x^2+partial_y^2 and
J=k^2+kappa^2(partial_theta^2+1/4).

For d>=2 and a homogeneous polynomial F of degree d-2, define the
linear operator I_d by
I_d(z^a w^e)=z^(a+1)w^(e+1)/[4(a+1)(e+1)], a+e=d-2, and set
tau_d(F)=I_dF(v_2)-cos(d alpha)I_dF(v_1).
If d is not divisible by3, define
G_dF=I_dF-I_dF(v_1)C_d-tau_d(F)H_d/sin(d alpha).
If d is divisible by3, define
E_d=4(d-1)H_(d-2)/[cos(d alpha)eta zeta],
Q_dF=F-tau_d(F)E_d, and
G_dF=I_dQ_dF-I_dQ_dF(v_1)C_d.
For nonresonant d also write Q_d=I. On a formal series in x,y, let
(GF)_d=G_dF_(d-2), with degrees below2 zero. All these operators act
coefficientwise in theta and retain the stated projection at every
resonant degree.

Set P_4=(T_0 C_2-C_4)/12. Given tau>0, choose an integer L>=1 so that
k^2+kappa^2/4-kappa^2 ell^2<=-kappa^2 ell^2/2 for all ell>=L, and put
a(theta)=sum_(ell>=L)exp(-tau ell)exp(iell theta),
F(theta,x,y)=a(theta)P_4(x,y).
This input is periodic and holomorphic in theta on every closed strip
of width less than tau, polynomial in x,y, and zero on both complete
straight lines through v_1,v_2.

The unique formal solution of
(I+GJ)U=F is U=sum_(h>=0)(-GJ)^hF. Each coefficient is smooth periodic,
and every homogeneous coefficient has both zero wall values. However
U is NOT the Taylor series of a jointly holomorphic germ near
(theta,x,y)=(0,0,0). In particular no positive transverse and angular
radius loss makes this specified complement inverse an operator taking
arbitrary analytic zero-wall data to analytic germs.

More explicitly, let R=(Delta+J)U-a(theta)C_2 and evaluate it on the
second wall (x,y)=t v_2. Its degree-(6j+4) coefficient r_j(theta) is
(9/8)4^(-3j)v_j J^(3j+1)a(theta)/(6j+4)!, where the rational sequence
v_j is defined by
v_j+sum_(s=1)^j (6j-6s+5)_(3s)v_(j-s)/(3s+1)!=j+1.
Here (q)_h=q(q+1)...(q+h-1), (q)_0=1. It satisfies
6^j(j!)^3<=(-1)^jv_j<=11^j(j!)^3 for every j>=0.
For some c,A>0 and all sufficiently large j,
|r_j(0)|>=c A^j(j!)^3/(j+1)^2, so its ordinary normal Taylor series
diverges on every positive ray radius.

This statement concerns the specified projected inverse. The input is
not asserted to satisfy the remaining compatibility equations of the
full curved-wall Helmholtz problem, or to lie in its reachable forcing
range. It does not establish divergence of a normalized complete formal
seed, nonexistence of actual fluid germs, or a physical counterpair.

## proof
First verify the polynomial operators in the statement. One has
Delta=4partial_z partial_w, so Delta I_d=I. Its kernel on degree d
is span{C_d,H_d}. At d divisible by3,
sin((d-2)alpha)=cos(d alpha)eta zeta, and
I_d H_(d-2)=T_0 H_(d-2)/[4(d-1)], giving tau_d(E_d)=1.
Consequently G_d maps into the polynomials zero on both lines,
Delta G_d=Q_d, and at resonant d its pure H_d coefficient is zero.
At nonresonant d the displayed two-ray solve is unique. These statements
also prove that G raises degree by2 and that the formal inverse exists
and is unique coefficient by coefficient.

For a scalar lambda and a harmonic series K=sum_l K_l H_l, define
E_0 K=sum_(l,h>=0)(-lambda)^h K_l T_0^h H_l/[4^h h!(l+1)_h],
with the actually present positive l. The identity
Delta(T_0^h H_l)=4h(l+h)T_0^(h-1)H_l shows
(Delta+lambda)E_0K=0. Its pure harmonic coefficients are exactly K.
Conversely the equation determines every mixed z,w coefficient from
the pure coefficients, by applying partial_z partial_w, so these are
all formal odd solutions of the homogeneous equation. This is the
radial extension used below; no convergence theorem is needed.

Fix alpha=pi/3 and let lambda be a nonzero complex scalar. Use the
G_d,Q_d defined in the statement and write

  P_4=[(x^2+y^2)C_2-C_4]/12=G_4 C_2,
  U=(I+lambda G)^(-1)P_4.

All degrees of U are even and >=4; it has both straight-wall traces zero.
It is a formal series, with no convergence assumed. By applying Delta
to its defining equation,

  (Delta+lambda)U=C_2+R,
  R=(I-Q)lambda U.                                     (D1)

At resonant target degree d in 3N, (I-Q) has range H_(d-2).
Parity therefore implies

  R=sum_(j>=1) r_(6j-2) H_(6j-2).                       (D2)

Let U_e,U_o be the even and odd parts under y->-y. Then
(Delta+lambda)U_e=C_2, while (Delta+lambda)U_o=R. Both have zero trace
on y=0. The even part also has zero normal derivative there, so it is
uniquely given coefficientwise by its analytic Cauchy recursion. This
part is an entire function of x,y for each fixed lambda: a particular
solution is C_2/lambda, and the required homogeneous correction is the
even Cauchy solution with polynomial trace -x^2/lambda. Expanding
cos(y sqrt(partial_x^2+lambda)) on that degree-two polynomial shows
absolute convergence directly from the (2h)! denominator.
Explicitly, for either choice of sqrt(lambda),

  U_e=x^2(1-cos(sqrt(lambda)y))/lambda-y^2/lambda
                       +y sin(sqrt(lambda)y)/lambda^(3/2). (D1a)

The sine/cosine power series make this independent of the root choice;
the apparent negative powers also cancel at lambda=0. Direct
differentiation gives (Delta+lambda)U_e=C_2 and its two zero Cauchy
data at y=0. Thus no general Cauchy theorem is needed for this input.

## 2. The exact radial trace transform and its inverse

For a one-variable monomial t^l, l>=1, define the formal transform

  T_lambda(t^l)=sum_(h>=0) (-lambda/4)^h t^(l+2h)
                                    /[h!(l+1)_h].       (D3)

This is precisely the trace along any fixed ray of the harmonic-input
solution E_0 in just proved, with that ray's harmonic value factored out.
The inverse is

  T_lambda^(-1)(t^l)
    =sum_(h>=0) (lambda/4)^h t^(l+2h)/[h!(l+h)_h],       (D4)

with the h=0 denominator defined as1. To prove inversion rather than
assume it, the coefficient at excess2p in T_lambda T_lambda^(-1),
after extracting (lambda/4)^p, is

  sum_(h=0)^p (-1)^(p-h)(l+2h) Gamma(l+h)
                  /[h!(p-h)! Gamma(l+p+h+1)].

For p=0 it is1. For p>=1, express the Gamma ratio using the elementary
beta integral, obtained by p integrations by parts. The sum becomes

  (-1)^p/(p!)^2 integral_0^1
          t^(l-1)(1-t)^(2p-1)[l(1-t)-2pt] dt
   =(-1)^p/(p!)^2 [t^l(1-t)^(2p)]_0^1=0.

Each coefficient involves finitely many terms, so this proves the
formal inverse. It also gives explicit denominators for further
analytic estimates; no inverse theorem has been imported.

## 3. The residue's scalar projected equation

Because R is harmonic, every odd solution of its equation has the form

  U_o=R/lambda+E_0 K,

where K is an odd harmonic series. The H_(6j) coefficient of U is zero
by the chosen G complement; (D2) has no such coefficient. Hence K has
no degree divisible by6. Put

  r(t)=R(tc,t zeta), k(t)=K(tc,t zeta),
  v(t)=-U_e(tc,t zeta),

where now c=1/2 and zeta=sqrt(3)/2. The second zero wall is equivalent to

  T_lambda k+r/lambda=v.                               (D5)

The series r is supported in degrees4 modulo6, k in degrees2 or4
modulo6. The nonzero sine ray factors at these degrees let one recover
R and K uniquely from r and k. If P_0 denotes selection of degrees
divisible by6, (D4)--(D5) therefore give

  P_0 T_lambda^(-1)r=lambda P_0 T_lambda^(-1)v.           (D6)

This is a complete scalar equation for the unknown residue r. Once it
is solved, k=T_lambda^(-1)(v-r/lambda) reconstructs the odd part and
thus the original complement solution.
As a small exact check, (D1a) at x=t/2,y=sqrt(3)t/2 gives
v(t)=3lambda t^6/1280+O(t^8), with its t^4 coefficient zero.
The leading part of (D6) then gives r(t)=3lambda t^4/64+O(t^6),
which agrees with the explicit rank-one correction at d=6.

For r_l t^l with l=4 modulo6, only h=1+3s in (D4) enters P_0.
Let E=t partial_t, and let L_0(t^l)=t^(l+2)/(l+1). Its inverse on
these shifted series is t^(-2)(E-1). Applying (4/lambda)L_0^(-1)
to (D6) gives the exact equation

  A_lambda r=4L_0^(-1)P_0 T_lambda^(-1)v,
  A_lambda=I+sum_(s>=1) (lambda/4)^(3s) t^(6s)
                /[(3s+1)!(E+3s+1)_(3s)].               (D7)

The last denominator means its value on t^l is
(l+3s+1)...(l+6s), with3s factors. The cancellation producing (D7)
is explicit: L_0^(-1) contributes l+6s+1, canceling the final factor
of (l+3s+1)_(3s+1). In particular the first term after identity is

  (lambda/4)^3 t^6/[24(E+4)(E+5)(E+6)].                 (D8)

Equation (D7) is triangular and formally solvable. It exposes a
different balance from a harmonic Bessel chain: lambda^(3s) is paid
by3s Euler denominators while raising transverse degree by6s. This
observation is not an asymptotic lower bound, since ALL terms of
A_lambda participate in its inverse. The finite probe alone supplies
no such bound. Section5 supplies a written recurrence estimate instead.

The right-hand side can also be made entirely explicit. The even
homogeneous correction in (D1a) has harmonic trace
-T_lambda^(-1)(t^2)/lambda at y=0. Rotation to alpha multiplies its
degree-(2+2h) harmonic coefficient by cos((2+2h)alpha). Hence

 P_0 T_lambda^(-1)v
   =3/(2lambda) sum_(j>=1) (lambda/4)^(3j-1)
                              3j t^(6j)/(6j-1)!.

If

 r(t)=(9lambda/8) sum_(j>=0)(lambda/4)^(3j)u_j t^(6j+4),
 v_j=(6j+4)!u_j,

then (D7) is precisely the scalar recurrence

 v_j+sum_(s=1)^j
       (6j-6s+5)_(3s) v_(j-s)/(3s+1)!=j+1.             (D9)

For example v_0=1, v_1=-27/4, v_2=3645/8, v_3=-3287061/32.
These follow by finite rational substitutions in (D9). Section5 controls
the entire recurrence rather than extrapolate those finite values.

## 5. A rigorous factorial obstruction for arbitrary analytic input

For (D9) put w_j=(-1)^j v_j. Then w_0=1 and w_1=27/4. For j>=1 set

  a_(j,s)=(6j-6s+5)_(3s)/(3s+1)!, 1<=s<=j.

The recurrence is

 w_j=sum_(s=1)^j (-1)^(s+1)a_(j,s)w_(j-s)+(-1)^j(j+1). (D10)

We prove inductively, retaining every term, that

       6j^3 w_(j-1)<=w_j<=11j^3 w_(j-1), j>=1.         (D11)

The base is27/4. For j>=2, a_(j,1)=9j^3-j/4. To bound the entire
remainder, put k=j-s and group the3s numerator factors into s triples.
The q-th triple has center6k+3q+3, q=1,...,s. Its product is center^3
minus center, at most[6(k+q)]^3 because3q+3<=6q. Hence

  a_(j,s)<=216^s[j!/(j-s)!]^3/(3s+1)!.

The previously proved lower bounds for w_(j-1)/w_(j-s) yield, for s>=2,

 a_(j,s)w_(j-s)<=6j^3 w_(j-1)36^s/(3s+1)!.

The first term of sum_(s>=2)36^s/(3s+1)! is9/35, and each successive
ratio is at most36/(8*9*10)=1/20. Thus the sum is at most36/133;
six times that value is less than7/4. Also w_(j-1)>=6 and
(j+1)/j^3<=3/8, so (j+1)/(j^3w_(j-1))<=1/16. Even with the worst
sign on every remainder term, (D10) therefore gives

 w_j/(j^3w_(j-1))>=35/4-7/4-1/16=111/16>6,
 w_j/(j^3w_(j-1))<=9+7/4+1/16=173/16<11.

This proves positivity and both inequalities in (D11). Multiplication
gives the all-j bounds

             6^j(j!)^3<=(-1)^jv_j<=11^j(j!)^3.          (D12)

This proof uses no numerical asymptotic.

Now restore J=k^2+kappa^2(partial_theta^2+1/4), with k,kappa>0 fixed.
Choose tau>0 and an integer L large enough that

 J_ell=k^2+kappa^2/4-kappa^2ell^2<=-kappa^2ell^2/2
                                           for ell>=L.

This is a Fourier test of an operator, not a choice of physical modes.
Put

 a(theta)=sum_(ell>=L) exp(-tau ell)exp(iell theta),
 F(theta,x,y)=a(theta)P_4(x,y).

The input is holomorphic on every smaller closed theta strip, polynomial
in x,y, and zero on BOTH straight walls. The formal complement solution
U=(I+GJ)^(-1)F has smooth periodic coefficients. Its residual
R=(Delta+J)U-a C_2 has second-wall ray coefficient at degree6j+4

 r_j(theta)=(9/8)4^(-3j)v_j J^(3j+1)a(theta)/(6j+4)!.   (D13)

For ell>=L the sign of J_ell^(3j+1) is(-1)^(j+1), whereas that of
v_j is(-1)^j. Thus at theta=0 ALL Fourier summands in (D13) have the
same negative sign. Their absolute values add without cancellation.
For large j put p=6j+2 and ell_j=ceil(p/tau)>=L. Keeping this term gives

 |r_j(0)|>=(9/8)4^(-3j)w_j/(p+2)!
        *(kappa^2/2)^(3j+1)*(p/tau)^p exp(-p-tau).       (D14)

Since (p+2)!<=(p+2)^(p+2) and (p/(p+2))^p>=exp(-2), (D12) makes
the right side at least

                    c A^j(j!)^3/(j+1)^2               (D15)

for some fixed c,A>0. For example choose any positive A smaller than
6*4^(-3)*(kappa^2/2)^3*exp(-6)*tau^(-6), and reduce c to cover the
finite threshold. For EVERY rho>0, |r_j(0)|rho^(6j+4) fails to tend
to zero. The ordinary normal Taylor series of this residual therefore
diverges at theta=0 on every positive second-wall ray radius.

If U were a jointly holomorphic germ on any positive transverse
polydisc and positive theta strip, applying Delta+J, subtracting the
analytic a C_2, and restricting to this ray would produce a convergent
series for R. This contradicts (D15). Thus this chosen full constant
complement inverse does NOT send arbitrary analytic zero-wall input
to an analytic germ, even after shrinking to any positive radii.

This is NOT divergence of a normalized complete two-wall/PDE seed. P_4 a is
complementary input with an unfulfilled residual R, and is not a solution
of all Schur kernel equations. Membership in the full PDE's actual reachable forcing range has not
been shown. The example rejects only arbitrary-data
analytic elimination for this SPECIFIED projection G. A valid full
proof must use the coupled kernel equations, restrict to the genuine
correlated range, or choose and justify a different elimination.

The same counterexample applies at alpha=2pi/3. Reflection x->-x maps
the first pair of complete lines to the second pair, preserves Delta,J
and P_4, and sends H_d to -H_d for even d while fixing C_d. All degrees
used here are even. In the resonant G_d formula eta changes from-1 to+1, so its explicit
E_d and Q_d transform by exactly the same reflection; the zero H_d
complement is preserved. Thus the entire G recurrence is intertwined,
and the second-wall ray residue and its lower bound are identical.

## intuition
The specified zero-wall polynomial projection reintroduces resonant residuals. Its exact scalar recurrence grows like an exponential times (j!)^3; one-sign Fourier data turn that into divergence for an analytic input. This limits only this projected inverse, not actual complete seeds.

exec
/bin/bash -lc 'cat ../fact_graph/facts/c3b12ad171482057.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: c3b12ad171482057
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: [9186596065d1c965]
glossary_introduces: {}
external_refs: []
---

## statement
# Complete formal solution space above a separated resonance

Let k,kappa>0, alpha in {pi/3,2pi/3}, eta=cos(3alpha),
zeta=sin(alpha), theta in T=R/(2pi Z), and let v_1=(1,0),
v_2=(cos(alpha),sin(alpha)). Let w_i be v_i rotated by pi/2.
Let a_1,a_2,epsilon be real constants and r a positive integer. Set

  f_1(theta,t)=a_1 t^4,
  f_2(theta,t)=a_2 t^4+epsilon cos(r theta)t^5,
  D=a_2-eta a_1<0,
  b=-8D/(kappa^3 zeta)>0,
  mu(x)=sqrt(1/4+b(x+1)(x+2)), x>=0,
  L=kappa^2(partial_theta^2+1/4).

Fix n in {3,6,9,...} such that m=mu(n) is a positive integer.
Suppose there is delta>0 such that mu'(x)>=r/3+delta for every x>=n.
Let X,Y be real transverse coordinates and t a real wall parameter.
For nonnegative integers d write H_d(X,Y)=Im(X+iY)^d and
C_d(X,Y)=Re(X+iY)^d.

Then the coefficientwise system

  (partial_X^2+partial_Y^2)V+k^2 V+(1-kappa X)^(-2)L V=0,
  V(theta,t v_i+f_i(theta,t)w_i)=0, i=1,2,

has exactly one formal solution V=sum_{d>=n}V_d satisfying

  V_n=e^(im theta)H_n,
  supp Fourier(V_{n+s}) subset {m+q r: q in Z, |q|<=floor(s/3)}
  for every integer s>=0.

Here V_d is a homogeneous polynomial of degree d in X,Y with smooth
complex periodic coefficients, and its Fourier support means the union
of the supports of those scalar coefficients. Uniqueness is within the
printed support cone. No uniqueness among formal series outside it is
asserted. Negative leading frequency gives the conjugate solution.

Every scalar coefficient is a trigonometric polynomial. The construction
retains every actual periodic kernel: at each later harmonic degree
l=n+3j, j>=1, the entire forcing lies in the stated cone, whereas all
periodic zero modes of

  T_l=L-8(l+1)(l+2)D/(kappa zeta)

lie outside it. Their forcing is identically zero before their amplitudes
are set to zero. On the retained frequencies ell the multiplier obeys

  kappa^2(mu(l)^2-ell^2)>=3 kappa^2 delta j mu(l).

There is also a complete, but nonanalytic, growth bound. Put z=X+iY,
w=X-iY. For a homogeneous polynomial
P=sum_{a+c=d,ell in Z}p_{a,c,ell}e^(iell theta)z^a w^c,
where a,c are nonnegative integers, define

  ||P||_{tau,m}=sum |p_{a,c,ell}| exp(tau |ell-m|), tau>=0.

For each tau>=0 there is C_tau>0, depending only on
k,kappa,a_1,a_2,epsilon,r,delta,tau (not on n when these data and delta
are fixed), such that

  ||V_{n+s}||_{tau,m} <= [C_tau (n+1)^2]^s s!, s>=0.

This is a Gevrey-one upper bound in excess transverse degree, in the
explicit coefficient convention just defined. It does NOT establish
either convergence or divergence of V. In particular it supplies no
positive transverse radius for an actual full-circle fluid sector.

The complete higher-order formal solution space can also be described.
For the same fixed data set

  A_n={q in {3,6,9,...}: q>=n and mu(q) is a positive integer}.

For each q in A_n, let V^{q,+} be the normalized solution just constructed
with leading degree q and positive leading frequency mu(q), and let
V^{q,-} be its conjugate. Then EVERY formal solution of the two-wall/PDE
system vanishing in degrees below n has the unique form

  sum_{q in A_n}(c_{q,+} V^{q,+}+c_{q,-} V^{q,-}),

where the complex numbers c_{q,+},c_{q,-} are arbitrary. This sum is
interpreted coefficientwise: only finitely many summands contribute at
any fixed transverse degree. In particular, all actual later periodic
kernels are retained as independent formal seed parameters. At degree q
the Fourier coefficient at +/-mu(q) is exactly c_{q,+/-}H_q; lower seeds
have no component at either frequency.

If A_n is infinite, some of these complete compatible formal series
diverge: choosing c_{n,+}=1 and, for q>n in A_n,
c_{q,+}=exp(q^2), with all c_{q,-}=0, gives no uniformly convergent normal Taylor
series on any positive-radius full-circle transverse sector. This does
not establish divergence of an individual normalized V^{q,+}.
Arithmetic infinitude is a separate hypothesis, not proved here.

Conditional consequence, using native fact 9186596065d1c965: define

  S_b={ell in Z: ell^2=1/4+b(q+1)(q+2) for some q in {3,6,9,...}},

and let H_{S_b} be the closed span in L2(T) of exp(iell theta), ell in S_b.
If A_n is infinite and epsilon!=0, no closed complex linear subspace M
of L2(T) containing every angular coefficient of all the normalized seeds
V^{q,+/-}, q in A_n, can have the form

  M=(iota+K)H_{S_b},

where iota is inclusion in L2(T) and K:H_{S_b}->L2(T) is a compact
linear operator. The actual-germ version of this obstruction still
requires actual germs and a common full-circle fluid sector.

These are local formal statements for the two exact analytic wall graphs.
They construct no physical scattering field, obstacle pair, additional
source, open-fluid relation, or general X/CB/SC uniqueness theorem.

## proof
# Complete formal construction and its growth estimate

## 1. Canonical transverse inversion and both wall equations

Use the notation of the statement. In independent complex polynomial
variables z=X+iY,w=X-iY, Delta_perp=4 partial_z partial_w. For a
homogeneous polynomial of degree d-2 define

  I_d(z^a w^c)=z^(a+1)w^(c+1)/[4(a+1)(c+1)].                 (P1)

Then Delta_perp I_d is the identity, and I_d has no pure z^d or w^d
monomials. All homogeneous solutions of the prescribed Laplacian differ
from I_d of the right-hand side by u C_d+v H_d. This follows by applying
partial_z partial_w to the monomial expansion: its kernel consists of
the two pure monomials. This also fixes a convention for every free
harmonic amplitude.

We use the exact recurrence (9)--(11) of fact 9186596065d1c965:

  P_d=I_d[-k^2 V_{d-2}
        -sum_{h=0}^{d-n-2}(h+1)kappa^h X^h L V_{d-2-h}],    (P2)
  b_{i,d}=-[t^d]sum_{q<d}V_q(theta,t v_i+f_i(theta,t)w_i).  (P3)

Set c=b_{1,d}-P_d(v_1). If sin(d alpha)!=0, then

  V_d=P_d+c C_d+
      [b_{2,d}-P_d(v_2)-c cos(d alpha)]H_d/sin(d alpha).    (P4)

The absolute value of the sine is zeta at every such degree. If d is
a positive multiple of three, define W_d=P_d+c C_d. The compatibility
condition is

  R_d=b_{2,d}-cos(d alpha)b_{1,d}
       -P_d(v_2)+cos(d alpha)P_d(v_1)=0.                  (P5)

When it holds, V_d=W_d+A_d H_d, where A_d is an as yet undetermined
smooth periodic function. No kernel has been divided in (P4) or (P5).

## 2. The complete triangular block

Set V_d=0 for d<n and V_n=e^(im theta)H_n. The accepted recurrence
gives V_{n+1}=0, V_{n+2}=-(k^2+L)e^(im theta)(X^2+Y^2)H_n/[4(n+1)].
At degree n+3, (P5) is zero precisely because m^2=mu(n)^2.

Now fix l=n+3j, j>=1. Suppose all coefficients below l have been fixed
and compatibility at degree l has already been satisfied by the preceding
block. Calculate W_l by (P2)--(P5) and leave V_l=W_l+A_l H_l.
The coefficient V_{l+1} is independent of A_l: its PDE uses degrees
at most l-1, and every nonconstant wall substitution costs at least
three degrees. Calculate it by (P4). The coefficient V_{l+2} can be
calculated after A_l is fixed. Its variation is

  delta V_{l+2}=-(k^2+L)A_l (X^2+Y^2)H_l/[4(l+1)].        (P6)

Indeed its changed wall values are zero, and this particular polynomial
also has zero values on both rays. Degree l+3 compatibility uses degrees
at most l+1 in the PDE and at most l in the wall values. Consequently
neither V_{l+2} nor any later free coefficient enters it.

Let sigma_l=cos(l alpha). Vary A_l alone, keeping lower coefficients
fixed. At degree l+3 the changed PDE right-hand side is
-2 kappa X(L A_l)H_l. Its canonical inverse is

  -kappa(L A_l)[(X^2+Y^2)H_{l+1}/(4(l+2))
            +(X^2+Y^2)^2 H_{l-1}/(8(l+1))].              (P7)

To verify (P7), use 2XH_l=H_{l+1}+(X^2+Y^2)H_{l-1} and
Delta_perp((X^2+Y^2)^a H_q)=4a(q+a)(X^2+Y^2)^(a-1)H_q.
At v_1 it is zero and at v_2 it is
-kappa sigma_l zeta l (L A_l)/[8(l+1)(l+2)]. The required wall
values vary by -l a_1 A_l and -l sigma_l a_2 A_l. Thus (P5) at l+3
changes by

  K_l T_l A_l,
  K_l=sigma_l kappa zeta l/[8(l+1)(l+2)].                (P8)

The fifth-wall term acts on V_l first at l+4. All higher powers of the
wall displacements cost still more. Let R_l^0 be the complete residual
(P5) at degree l+3 with A_l=0. Then its exact equation is

  K_l T_l A_l=-R_l^0.                                  (P9)

This defines R_l^0 by finite coefficient extraction and includes every
background, fifth-wall and nonlinear wall-substitution contribution.
It is not a prescribed independent forcing.

After solving (P9), fix V_l, compute V_{l+2}, and compute W_{l+3}.
The compatibility for W_{l+3} is now paid. This advances the induction
by three degrees. The described order verifies all PDE coefficients and
both complete formal wall identities, with no circular dependence.

## 3. Support induction and all actual kernels

Denote E_s={m+q r: |q|<=floor(s/3)}, for s>=0. All transverse inversions,
ray evaluations and theta derivatives preserve theta frequencies.

A contribution to a wall coefficient from V_{n+t} using p>=1 normal
displacements, of which a are fifth-wall factors, has degree
n+t+3p+a and shifts theta frequency by at most ar. Here 0<=a<=p;
on the first wall a=0. The binomial expansion of a homogeneous
polynomial gives exactly these possibilities and finitely many at each
degree, including mixed powers and repeated fifth coefficients.

If the final degree is n+s, the shift count from the leading m is at
most

  floor((s-3p-a)/3)+a=floor((s-a)/3)-p+a<=floor(s/3).      (P10)

At a resonant compatibility degree s=3j+3 it is at most j, because

  j+1-p-ceil(a/3)+a<=j.                                  (P11)

For a=0 this uses p>=1; for a>=1 use p>=a and ceil(a/3)>=1.
The PDE for degree l+3 uses coefficients of degree at most l+1,
which have shift count at most j. For W_l alone the count is at most
j-1, by the same calculation with s=3j. Formula (P4) consequently
also gives the required count for V_{l+1} before A_l has been fixed.
These observations prove inductively that the complete R_l^0 in (P9)
is supported in E_{3j}.

By integration of the derivative hypothesis,

  mu(l)>=m+rj+3delta j.

Every ell in E_{3j} satisfies |ell|<=m+rj. Hence

  kappa^2(mu(l)^2-ell^2)
    >=3kappa^2 delta j mu(l)>0.                          (P12)

Define A_l at each ell in E_{3j} by (P9) and set all its other Fourier
coefficients to zero. If mu(l) is an integer, both of the actual periodic
zero modes +/-mu(l) lie outside E_{3j}. The residual there is zero by
(P10)--(P11), before either free amplitude is set to zero. Thus (P9)
is solved at every Fourier frequency. This proves existence.

For uniqueness within the cone, the first degree at which two normalized
solutions differ is harmonic and has degree l in 3N. It has form A_l H_l;
the lower coefficients of the difference are zero. Its next resonant
compatibility is T_l A_l=0 by (P8). Its support is in E_{l-n}, on
which (P12) is nonzero. Therefore A_l=0, a contradiction. Real coefficients
in all equations prove the assertion about complex conjugation.

## 4. A simultaneous coefficient majorant

Write u_d=||V_d||_{tau,m}. Evaluation on either unit ray and multiplication
by X have norm at most one in this norm. From (P1),

  ||I_d F||_{tau,m} <= ||F||_{tau,m}/[4(d-1)],            (P13)

since (a+1)(c+1)>=a+c+1=d-1. For coefficients already inside the cone,

  ||L V_q||_{tau,m}<=M_q u_q,
  M_q=kappa^2[(m+r floor((q-n)/3))^2+1/4].               (P14)

The centered Fourier weights obey convolution estimates: multiplication
by a periodic scalar g costs its uncentered weighted Fourier l1 norm.
In particular cos(r theta) costs exp(tau r).

Put A=max(|a_1|,|a_2|), E=|epsilon|exp(tau r),
chi(t)=A t^3+E t^4. For any nonnegative coefficient list u, define

  p_d[u]=[k^2 u_{d-2}
       +sum_{h=0}^{d-n-2}(h+1)kappa^h M_{d-2-h}u_{d-2-h}]
       /[4(d-1)],                                      (P15)
  b_d[u]=sum_{q=n}^{d-3}u_q sum_{p=1}^{q}
                  binom(q,p)[t^(d-q)]chi(t)^p.           (P16)

Terms with an index below n are zero. Then ||P_d||<=p_d[u] and
both required wall norms are <=b_d[u]. To see (P16), write each monomial
on a displaced ray as e^(i(a-c)phi)t^q(1+i f/t)^a(1-i f/t)^c.
The sum of absolute coefficients with p factors f/t is at most
sum_{h=0}^p binom(a,h)binom(c,p-h)=binom(q,p). This proves the bound
for all nonlinear substitutions, with no omitted derivatives of the
wall function. Tangential derivatives of its coefficient products are
already accounted for by (P14) at subsequent PDE steps.

There is a constant C_alpha such that the norm of (P4), or the norm of
W_d at a compatible resonant degree, is at most

  C_alpha(p_d[u]+b_d[u]).                               (P17)

For example C_alpha=4+4/zeta suffices by the explicit formula (P4).
At l=n+3j form the list u^0 using the already known coefficients,
u_l^0=||W_l||, u_{l+1}^0=||V_{l+1}||. The exact residual bound and
(P12) give

  ||A_l|| <= B_*/j (p_{l+3}[u^0]+b_{l+3}[u^0]),         (P18)

where B_* depends only on kappa,zeta,b,delta. In fact one can use
B_*=16/(kappa^3 zeta delta sqrt(b)): (P5) costs at most twice the
sum, |K_l|^-1=8(l+1)(l+2)/(kappa zeta l), and
mu(l)>=sqrt(b)(l+1). Equations (P15)--(P18) control all four operations
in one triangular positive majorant.

## 5. Closing a factorial bound

We give the coefficient estimate without replacing (P18) by a generic
spectral-gap slogan. Constants in this paragraph may increase, but depend
only on the fixed data and tau, not on n,s, or the large parameter B.
Put N=n+1. Since m=mu(n)<=C N and M_q<=C(q+1)^2, (P15) implies

  p_{n+s}[u] <= C N(s+1) sum_{h=2}^s C_0^h u_{n+s-h}.    (P19)

Here C_0>=1 absorbs kappa^(h-2)(h-1); the k^2 term is also included.
The estimate (n+s+1)^2/(n+s-1)<=C N(s+1) proves the claim.
Each wall summand in (P16) is bounded by

  u_{n+s-h} [N(s-h+1)]^p binom(p,a) A^(p-a)E^a/p!,
  h=3p+a, 0<=a<=p.                                    (P20)

We use n+s-h<=N(s-h+1). All summands for which s-h<0 are absent.

Suppose inductively that u_{n+t}<=B^t t! for the already fixed t<s.
Take B>=C N^2 with a sufficiently large constant C. For any h>=p and
t>=0,

  (t+1)^p t! <= (t+h)!.                                 (P21)

This follows by keeping the first p factors in the product
(t+h)!/t!, each of which is at least t+1. If at least one further
factor is available it gives the corresponding additional denominator.
Combining (P19)--(P21), summing the geometric h-series in (P19), and
summing the wall series by

  sum_{p>=1} [N(A+E)/B^3]^p/p!
           =exp(N(A+E)/B^3)-1,                          (P22)

gives p_{n+s}[u]/(B^s s!)<=C N/B^2 for s>=2 and
b_{n+s}[u]/(B^s s!)<=C N/B^3 once B>=2C_0 and
B^3>=N(A+E). The first estimate uses
(s+1)(s-h)!/s!<=3/2 for h>=2 and s>=h. Thus ordinary
nonresonant steps are bounded by B^s s! once C is enlarged.
Formula (P22) is an upper bound since the additional a powers of
B^-1 are at most one. Retaining spare factorial factors gives the
following sharper bounds
at a resonant step s=3j>=3:

  ||W_{n+s}|| <= C N B^(s-2)(s-1)!,
  ||V_{n+s+1}|| <= C N B^(s-1)s!.                        (P23)

For the second line every input has excess degree <=s-1; its h=2
PDE term is at most C N(s+2)B^(s-1)(s-1)!, which is <=3 C N
B^(s-1)s!. Every other PDE term has an additional factor C_0/B.
The first wall displacement there has h>=3, hence has at least one
additional factorial factor compared with this h=2 term. For the
first line use (s+1)(s-2)!<=2(s-1)! for s>=3. For completeness,
divide a wall summand in (P20) by N B^(s-2)(s-1)! and put t=s-h.
Since h-1>=p, (P21) bounds the factorial ratio by one. Summing leaves
at most

  (B^2/N)[exp(N(A+E)/B^3)-1]<=C/B.

The same displayed inequality with s replaced by s+1 bounds the wall
sum for the second line of (P23); its inputs have index at most s-2.
This proves (P23) for every displacement multiplicity.

Insert (P23) into the residual at excess degree s+3 with A_{n+s}=0.
For its PDE part, separate h=2, h=3, and h>=4 in (P19). The h=2 term
uses V_{n+s+1}; the h=3 term uses W_{n+s}; the remaining terms use
indices at most s-1. This gives

  p_{n+s+3}[u^0] <= C N^2 B^(s-1)(s+1)!.                (P24)

For the wall part, the p=1,a=0 term uses W_{n+s}, and p=1,a=1 uses
V_{n+s-1}. For p>=2 the input index is t=s+3-h<=s-3 and
h-3>=p. Apply (P21) with h replaced by h-3; the finite sum is
controlled as in (P22). Consequently

  b_{n+s+3}[u^0] <= C N^2 B^(s-1)s!.                     (P25)

More explicitly, divide a p>=2 summand by N^2 B^(s-1)s! and put
t=s+3-h. The factorial ratio (t+1)^p t!/(t+h-3)! is at most one,
because h-3>=p. The remaining sum is bounded by

  sum_{p>=2} N^(p-2)(A+E)^p B^(4-3p)/p!,

which is bounded by a fixed constant when B^3>=N(A+E) and B>=1.
The two p=1 terms have
the claimed bound directly from (P23) and the induction hypothesis.

Since j=s/3, (P18), (P24) and (P25) yield

  ||A_{n+s}|| <= C N^2 B^(s-1)s!.                        (P26)

The ratio (s+1)/s in this estimate is bounded by 4/3. By taking the
constant in B=C_tau N^2 large enough, the sum of (P23)'s first bound
and (P26) is at most B^s s!. After fixing A_{n+s}, the ordinary
estimate handles V_{n+s+2}. The previously calculated V_{n+s+1}
also satisfies the ordinary bound. The base cases are V_n of norm
one, V_{n+1}=0, and the displayed formula for V_{n+2}, bounded by
C N<=2B^2. This closes the induction.

The bound in the statement follows. Without the centered norm, the
holomorphic theta-strip bound carries the additional factor exp(tau m).
The factorial normalization has a radius at least 1/[C_tau(n+1)^2];
this is a radius for the factorially divided series, not for V.

## 6. Completeness of the formal seed family and a conditional divergence

The same delta works for every q>=n, because the derivative hypothesis
holds on the entire interval [n,infinity). Thus each admissible degree
q in A_n has both normalized formal seeds V^{q,+},V^{q,-}. Any array
of complex seed coefficients defines a formal solution by their sum:
at any fixed degree only the finitely many q not exceeding that degree
contribute, and every PDE or wall coefficient extraction is finite.

Conversely, let W be any full formal solution with smooth periodic
coefficients, vanishing below n. Its first nonzero degree q is harmonic
and zero on the two rays, so it is a positive multiple of three and its
coefficient is A(theta)H_q. The first compatibility, using (P8) with
all lower coefficients zero, says T_q A=0. Expanding a smooth periodic
function in Fourier series gives A=c_+e^(i mu(q)theta)+c_-e^(-i mu(q)theta),
and nonzero A is possible only for q in A_n. Subtract the corresponding
two normalized seeds. The remainder is another full formal solution
with larger first nonzero degree. Repeating in increasing transverse
degree gives the asserted coefficientwise representation. At each
finite degree this uses only finitely many subtractions.

It is also useful to identify the seed parameters directly. For p<q
in A_n, the cone of either seed V^{p,+/-} at degree q obeys

  |ell|<=mu(p)+r(q-p)/3<mu(q),

by integration of the common strict derivative bound. Therefore all
lower seeds have zero Fourier coefficients at +/-mu(q) in degree q.
The two new seeds have precisely e^(+/-i mu(q)theta)H_q at that degree.
This proves that the degree-q coefficients at these two Fourier modes
are exactly c_{q,+/-}H_q. It proves uniqueness and explicitly retains
both periodic kernel parameters at every later admissible degree.
No assertion about a free parameter was obtained by dropping nonzero
kernel forcing: lower-seed forcing avoids these frequencies by section 3.

Suppose now that A_n is infinite. Choose c_{n,+}=1, c_{q,+}=exp(q^2)
for q>n, and all negative seed coefficients zero. The resulting full
formal solution still has leading coefficient e^(im theta)H_n. Its
degree-q Fourier coefficient at mu(q), for q>n, is exactly exp(q^2)H_q.
On a unit transverse ray of angle phi this is exp(q^2)sin(q phi).
For any nonempty open interval I of such angles, sup_{phi in I}
|sin(q phi)|=1 for all sufficiently large q. Consequently

  sup_{theta in T,phi in I}|V_q(theta,cos(phi),sin(phi))|
    >=exp(q^2)

for all sufficiently large q in A_n, since a Fourier coefficient is
bounded by the supremum norm of its periodic function. For any rho>0
the homogeneous series terms rho^q V_q therefore do not tend uniformly
to zero on T times I. This rules out uniform normal-series convergence
on every positive-radius full-circle sector. It is a counterexample
only to automatic convergence of ALL compatible formal series when
infinitely many independent seed parameters are present. It says
nothing about convergence of any one normalized seed and constructs
no solution to the physical scattering problem.

If an actual holomorphic germ on an angular strip of width tau and
a complex transverse polydisc of radius rho has coefficient bound M,
Cauchy's integral estimate and the pure z^q coefficient H_q=(z^q-w^q)/(2i)
give the necessary seed bound |c_{q,+/-}|<=2M rho^(-q)exp(-tau mu(q))
on smaller closed strips/polydiscs. This bound is necessary, not shown
sufficient: sufficiency also needs analytic estimates for the normalized
seed functions uniformly in q. This observation identifies the extra
family norm that cannot be inferred from individual formal existence.

## 7. Scope and the formal conditional consequence

If the fixed data admit infinitely many n obeying the two printed
conditions, sections 1--3 give the complete formal jets needed in
assertion 5 of fact 9186596065d1c965. That verified conditional result
then excludes a single compact perturbation of its old sparse angular
space containing all coefficients of these formal jets. The arithmetic
infinitude is not proved here, and no instance is sought.

The growth bound has an s! factor. It provides no ordinary transverse
radius, even for one n, and no genuine open full-circle fluid sector.
Sections 1--5 neither establish nor disprove actual analytic convergence
of a normalized seed. Section 6 only proves the stated conditional
divergence for an unrestricted infinite formal sum.
In particular they cannot be used to invoke the actual-germ version of
the compact-space obstruction, a restriction-closed relation on fluid
boxes, or a unit-plane-wave source consumer. The diagnostic
n=3,b=3/80,r=1 is outside the slope hypothesis and is not settled here.

## intuition
The strict Fourier cone stays below every later resonant frequency. The full three-degree residual therefore determines each normalized seed without discarding any forced kernel. All genuine later kernels survive as independent seeds. A complete factorial majorant controls the coefficients but leaves analytic convergence of a normalized seed unresolved.

exec
/bin/bash -lc "rg -n -i -C 4 'do not cite|forbidden|verif|author|source' ../expert_guidance/GUIDANCE.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
1:# Current authorized foundations continuation — 20261011T061631Z
2-
3:The human explicitly authorizes exactly ONE eight-hour continuation stage under fixed task commit cb3d24a12ba770941f11dcb6dbf1c13a84d0815f. The complete binding execution packet is stages/20261011T061631Z/materials/task_packet/TASK.md. Fully read its four required companion files and appropriate history/catalog/original sources before mathematical use. This current instruction supersedes all old 90-minute gate, no-submission, early NO_MATURE_BRIDGE stop and old expiry instructions. Those were prior-stage controls only. All other genuine scope/protection rules remain.
4-
5-Reuse project cb-uniqueness-20261010t153933z, native main thread 01a1267c-131b-7d33-9e53-147512812cca and existing sole Goal 3712c2c3-7ab1-4a24-b48a-c9389dbb0bdf. NEVER create another project/main/Goal. Do not alter PROBLEM.md. Actual launch times and identical absolute stop are in stages/20261011T061631Z/control/STAGE.json (also LIVE_STAGE.json). Follow the clock, never reset it. The independent project-scoped watchdog pauses through the tested native API and shuts down owned actors/services at cutoff, with a three-minute shutdown reserve.
6-
7:General CB uniqueness is the main target. General N/X/CB/SC status stays separate. Full fixed arbitrary k,d, unit plane, complex far fields, all original walls and physical sources, hidden fluid and resonant kernels. Target counterexample construction, fixed-family optimization/new roots/donors, C064, other forks, canonical/control and PR91 remain protected. The old withdrew-paper warning remains: Liu arXiv1610.03237v8 is withdrawn; do not use v7 as a valid general uniqueness dependency.
8-
9-Main must do actual mathematical synthesis, not only operational dispatch. Start N with complete two-wall P(E_C) and conjugation/radiation defect; start X with actual restriction/convergence/elimination propagation, inheriting C075 and learning precise C076/C084 mechanisms. No mature bridge is NOT a reason to stop exploration. If both choices stall, compare C029/C043/C054/C125 and select a concrete new object within this stage. No optional standalone spectral-lemma detour by default.
10-
11:Native main plus all workers/helper/verifier at most FOUR active model tasks. Preserve current gpt-6-astra configuration (main ultra, workers/helpers/verifier max), and installed binaries. Only native pharos sub for helpers; no built-in collaboration agents. Only one fact_submit in flight; main explicitly allocates submission slots and releases helper capacity before verifier. Native main NEVER fact_submit. Existing verified scope-matching facts are reused directly. Historical accepted proofs without current IDs are submitted/imported only when actually needed.
12-
13-Read latest completed native worker reports before any reassignment. Current latest before launch: max/20261010T200309Z.md and max2/20261010T200430Z.md. Use official pharos assign, finite per-round timeouts bounded by remaining time, .run_deadline, and pharos compute for mathematical computation. Every worker/helper/reviewer assignment includes identical absolute T_stop, this one-stage scope and explicit no-auto-continuation instruction. Workers may take meaningful follow-ups WITHIN this same remaining stage; no premature early-stage ending merely because a report finished. Main control beats at least every30min; global audit at4h; use actual clock.
14-
15:Complete intermediate lemmas may enter native verifier immediately. Only a mature KEY new bridge requires two fresh nonauthor reconstructions: give statement and necessary accepted premises first; preserve reconstruction before author comparison. Save actual exposure limits. No ceremonial double full review without a complete candidate. Acceptance requires actual nonempty fact_id, correct response, successful graph write and fact_get proof readback. Service/approval/write errors are not mathematical wrong and not acceptance. No expert-final or formalized claim without actual evidence.
16-
17-Write all new outputs under stages/20261011T061631Z/. Live ROUTES.md and guidance may update; frozen old snapshots/stages stay untouched. Save BASELINE_USE, both actual frontier derivations, exact scope/first unpaid arrow, candidates/reviews/readbacks if any, RESULT, STATE_DELTA, DEPENDENCY_GRAPH, immutable official checkpoint. Root existing FINAL_READY/delivery belong to earlier stages; create stage-local readiness only. Use official .agents/skills/operation/checkpoint/scripts/publish_checkpoint.py and copy new published snapshot into this stage. Save timely partial reasoning and actual native reports before cutoff.
18-
19:Ops handles separate new branch/archive and remote publication/readback; main does not modify Git remotes/worktrees. At absolute cutoff pause the existing Goal (never mark general goal complete/blocked just for checkpoint) and stop this stage's work. Shutdown does NOT wait for readiness, theorem, expert audit or upload. No next stage is authorized.
20-
21-## Actual interruption state
22:The first model request of stage20261011T061631Z failed with revoked original credentials. Goal was actually paused and project stopped at2026-10-11T06:32:37Z; eight-hour research was not completed. No current new fact or native author round. Account-specific recovery awaits the human choice; no automatic restart. Read this stage RESULT and latest checkpoint. Original cutoff remains2026-10-11T14:21:05.888300+00:00.
23-
24-## Account choice resolved — same-stage recovery
25:User explicitly authorizes always using the desktop current account and retaining the model, without asking again. Shared Pharos auth now points to that current desktop credential; model/config bytes unchanged. Resume SAME stage, SAME Goal and native main. The interruption checkpoint is historical, not a new stop instruction. Original absolute cutoff remains2026-10-11T14:21:05.888300+00:00. No budget reset and no next stage. Finish required source-cone reading and actual N/X author probes now.
26-
27:## Source correction received in resumed main, 2026-10-11
28-C087 has FOUR distinct correct packets; REQ3 statement/proof (especially §§2–5) is the complete-shell radical theorem. REQ4 is a distinct two-monopole/nonnested-spectrum diagnostic and does not supersede REQ3. Main has now read the REQ3 statement and §§1–5; its appendix is not yet newly read. Operator reports full C076 including appendices and MATH003/004; do not credit those reads to main. The same absolute cutoff remains binding.
29-
30-## Response-commutator caution, 2026-10-11T06:53Z
31:Derivative closure of I=P(E_ent) gives an annihilator only of incident fields. A total-field relation additionally requires control of every physical-response commutator C_b=partial_b R-R partial_b. Its outgoing complete-wall trace is (b·nu)q; for a nonzero response it cannot vanish identically for nonzero real b. This is unverified operator/main algebra and not a new fact. MAIN_01 now records the additional unpaid transfer arrow explicitly.
32-
33-## Delivery continuity and optional localization cost, 2026-10-11T07:05Z
34-Prepare this stage's delivery/RESULT.md, STATE_DELTA.json, BASELINE_USE.md, N_FRONTIER.md, X_FRONTIER.md, ROUTES.md, DEPENDENCY_GRAPH.mmd and actual candidate/receipt/checkpoint material. Names/readiness never trigger early stop. Native main owns mathematical beats and macro audit; ops owns stop audit, new-branch push and remote byte readback. Same absolute cutoff.
35:Operator's QUANTITATIVE_LOCALIZATION_COST note is an UNVERIFIED fixed-geometry consumer/method bound. It does not require C125 support connectedness, does not produce an N bridge, and should only be used if it sharpens a concrete localization proposal; search overlap before submission.
36-
37-## Operator status steering07:32UTC
38:Continue same Goal/stage/cutoff. After max2's natural final report, assess its complete formal/local intermediate candidate for worker-native verification; no general bridge prerequisite. Release advice-helper capacity first, one in-flight submission. sub13 is author-exposed advice, not a fresh reconstruction. Operator's reading of round7 files is not main reading credit or acceptance.
39-
40-## Same-stage supplement86c5e018 and authentication recovery — 10:44UTC
41-Main finished full TASK/MATH_REVIEW/N_AUDIT/X_AUDIT and operator two-block note reading. Latest natural reports max102718 and max2_102814 were fully read before reassignment; both released/no active call. Native assign/start launched existing max round10 and max2 round13 at10:43UTC with absolute round caps10/13 and hard timeout5400. Current native status confirms both working. No helper or fact_submit turn; fourth actor slot reserved. N9777 and Xc3b already accepted, no duplicate calls. Main get_goal confirms original thread Goal active after auth reload. The previous turn made progress by completing packet reading and issuing both actual assignments.
42:N10: actual complete-source primitive-factor remainders, both transpose conditions, separate global consumer. X13: directly check off-compatibility recurrence, two residual blocks with ALLlowerstate, expand first noncanceling old-state term and actual reconstruction. Existing analytic/cyclic candidates stay frozen whole/unverified. Operator note is exposed advice, not independent reconstruction.
43-Substantive macro completed10:21--10:24 and immutable checkpoint1023 retained. Next beat10:51:05.888300UTC; then each original half-hour boundary. Every substantive progress delivery first needs fixed GitHub bodies/dependencies/receipts/readback; unchanged archived bodies may be linked, new work gets an incremental snapshot by ops. Do not create a duplicate automation. T0 unchanged06:21:05.888300UTC, reserve14:18:05.888300UTC, STOP14:21:05.888300UTC, no next stage.

codex
The two substantive predecessor facts match the recurrence and cone assumptions used here. I’m checking the finite residual algebra next, especially whether the coordinate changes preserve every source term.

codex
The residual transformations and the source-retaining reconstruction identities check out so far. I’m now checking the analytic estimates and the all-order Schur argument, including whether it supports only the stated operator bound obstruction.

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: synthesize-verification-report
description: Aggregate all detected errors and gaps into the final verification report, apply strict accept/reject logic, and produce repair hints when rejected.
---

# Synthesize Verification Report

Produce the final verification output JSON and verdict.

## Input Contract

Aggregate all findings you produced earlier in this verification session — the
per-item records from the sequential check and the reference check, held in
context. Each issue must include `location` and `issue`.

## Procedure

1. Collect all critical errors and all gaps from previous checks.
2. Build a complete `verification_report` object with:
   - `summary`
   - `critical_errors`
   - `gaps`
3. Apply strict verdict rule:
   - `correct` iff `critical_errors=[]` and `gaps=[]`.
   - otherwise `wrong`.
4. If verdict is `wrong`, produce concrete non-empty `repair_hints`.
5. Self-check the JSON against its schema before emitting — do this by reasoning, not by calling a tool:
   - `verdict` is exactly `"correct"` or `"wrong"`,
   - `repair_hints` is non-empty **iff** `verdict == "wrong"` (empty string when `"correct"`),
   - every entry of `critical_errors` and `gaps` has both `location` and `issue`,
   - the verdict is consistent with the rule in step 3 (any critical error or gap forces `"wrong"`).
   If the self-check fails, correct the object before continuing.
6. Write the final JSON to the run's result file and emit it as your final message.
   Use the exact absolute output path supplied in the launch prompt
   (by default `runs/{run_id}/verification.json` in the verifier home).
   The verify service reads this file
   back and returns it verbatim as the HTTP `/verify` response; you invoke no MCP
   tool to persist it. Stop only after the file is written and the same JSON is
   your final message.

## Output Contract

Final output JSON:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If there is any error or gap, verdict must be `"wrong"` and `repair_hints` must be non-empty.

## Tools

- None — you build, self-check, and write the report by reasoning. The final JSON
  is written to the output path supplied in the launch prompt; the verify service returns it
  as the `/verify` response.

(The verdict is the verifier's only output — no memory is written; the worker does
all writing to global memory and the fact graph.)

codex
The analytic estimates and Schur reduction check out. The proof preserves the later kernel parameters and limits its obstruction to operator norms; it does not claim to settle convergence. I found no errors or gaps and will write the “correct” verdict.

apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T133644Z_fd42d244b739/verification.json
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T133644Z_fd42d244b739/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T133644Z_fd42d244b739/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..e50a1ac0bd798faf8c5b59764b793c0d2c8a772f
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T133644Z_fd42d244b739/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified Parts A-H and the concluding norm equivalence in textual order using text-only reasoning. Facts 9186596065d1c965 and c3b12ad171482057 supply the cited complete recurrence and formal cone product under matching hypotheses; the auxiliary citation f86e3c9327b099ee is used within its stated scope. The finite residual extraction, right reduction, correlated-source identities, pure-coordinate transformations and cubic cancellation are consistent. The signed integral argument establishes the first-wall estimates, and the complete wall equation and character Schur reduction preserve all forcing terms. The degree and frequency bookkeeping supports the fixed-frequency asymptotic, its operator-norm obstruction and the finite-order differential-operator exclusion. The strict slope assumption supplies the claimed cone gap and preserves every later independent kernel. The final column criterion is proved equivalent to uniform analytic reconstruction after fixed losses; the proof correctly leaves that criterion's validity and individual-column convergence unresolved. No external-paper dependency, prohibited premise, critical error or reasoning gap was found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T133644Z_fd42d244b739/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T133644Z_fd42d244b739/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..e50a1ac0bd798faf8c5b59764b793c0d2c8a772f
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T133644Z_fd42d244b739/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified Parts A-H and the concluding norm equivalence in textual order using text-only reasoning. Facts 9186596065d1c965 and c3b12ad171482057 supply the cited complete recurrence and formal cone product under matching hypotheses; the auxiliary citation f86e3c9327b099ee is used within its stated scope. The finite residual extraction, right reduction, correlated-source identities, pure-coordinate transformations and cubic cancellation are consistent. The signed integral argument establishes the first-wall estimates, and the complete wall equation and character Schur reduction preserve all forcing terms. The degree and frequency bookkeeping supports the fixed-frequency asymptotic, its operator-norm obstruction and the finite-order differential-operator exclusion. The strict slope assumption supplies the claimed cone gap and preserves every later independent kernel. The final column criterion is proved equivalent to uniform analytic reconstruction after fixed losses; the proof correctly leaves that criterion's validity and individual-column convergence unresolved. No external-paper dependency, prohibited premise, critical error or reasoning gap was found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T133644Z_fd42d244b739/verification.json' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "Verified Parts A-H and the concluding norm equivalence in textual order using text-only reasoning. Facts 9186596065d1c965 and c3b12ad171482057 supply the cited complete recurrence and formal cone product under matching hypotheses; the auxiliary citation f86e3c9327b099ee is used within its stated scope. The finite residual extraction, right reduction, correlated-source identities, pure-coordinate transformations and cubic cancellation are consistent. The signed integral argument establishes the first-wall estimates, and the complete wall equation and character Schur reduction preserve all forcing terms. The degree and frequency bookkeeping supports the fixed-frequency asymptotic, its operator-norm obstruction and the finite-order differential-operator exclusion. The strict slope assumption supplies the claimed cone gap and preserves every later independent kernel. The final column criterion is proved equivalent to uniform analytic reconstruction after fixed losses; the proof correctly leaves that criterion's validity and individual-column convergence unresolved. No external-paper dependency, prohibited premise, critical error or reasoning gap was found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T133644Z_fd42d244b739/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T133644Z_fd42d244b739/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..e50a1ac0bd798faf8c5b59764b793c0d2c8a772f
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T133644Z_fd42d244b739/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified Parts A-H and the concluding norm equivalence in textual order using text-only reasoning. Facts 9186596065d1c965 and c3b12ad171482057 supply the cited complete recurrence and formal cone product under matching hypotheses; the auxiliary citation f86e3c9327b099ee is used within its stated scope. The finite residual extraction, right reduction, correlated-source identities, pure-coordinate transformations and cubic cancellation are consistent. The signed integral argument establishes the first-wall estimates, and the complete wall equation and character Schur reduction preserve all forcing terms. The degree and frequency bookkeeping supports the fixed-frequency asymptotic, its operator-norm obstruction and the finite-order differential-operator exclusion. The strict slope assumption supplies the claimed cone gap and preserves every later independent kernel. The final column criterion is proved equivalent to uniform analytic reconstruction after fixed losses; the proof correctly leaves that criterion's validity and individual-column convergence unresolved. No external-paper dependency, prohibited premise, critical error or reasoning gap was found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

codex
{
  "verification_report": {
    "summary": "Verified Parts A-H and the concluding norm equivalence in textual order using text-only reasoning. Facts 9186596065d1c965 and c3b12ad171482057 supply the cited complete recurrence and formal cone product under matching hypotheses; the auxiliary citation f86e3c9327b099ee is used within its stated scope. The finite residual extraction, right reduction, correlated-source identities, pure-coordinate transformations and cubic cancellation are consistent. The signed integral argument establishes the first-wall estimates, and the complete wall equation and character Schur reduction preserve all forcing terms. The degree and frequency bookkeeping supports the fixed-frequency asymptotic, its operator-norm obstruction and the finite-order differential-operator exclusion. The strict slope assumption supplies the claimed cone gap and preserves every later independent kernel. The final column criterion is proved equivalent to uniform analytic reconstruction after fixed losses; the proof correctly leaves that criterion's validity and individual-column convergence unresolved. No external-paper dependency, prohibited premise, critical error or reasoning gap was found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T133644Z_fd42d244b739/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T133644Z_fd42d244b739/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..e50a1ac0bd798faf8c5b59764b793c0d2c8a772f
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T133644Z_fd42d244b739/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified Parts A-H and the concluding norm equivalence in textual order using text-only reasoning. Facts 9186596065d1c965 and c3b12ad171482057 supply the cited complete recurrence and formal cone product under matching hypotheses; the auxiliary citation f86e3c9327b099ee is used within its stated scope. The finite residual extraction, right reduction, correlated-source identities, pure-coordinate transformations and cubic cancellation are consistent. The signed integral argument establishes the first-wall estimates, and the complete wall equation and character Schur reduction preserve all forcing terms. The degree and frequency bookkeeping supports the fixed-frequency asymptotic, its operator-norm obstruction and the finite-order differential-operator exclusion. The strict slope assumption supplies the claimed cone gap and preserves every later independent kernel. The final column criterion is proved equivalent to uniform analytic reconstruction after fixed losses; the proof correctly leaves that criterion's validity and individual-column convergence unresolved. No external-paper dependency, prohibited premise, critical error or reasoning gap was found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

tokens used
115,380
{
  "verification_report": {
    "summary": "Verified Parts A-H and the concluding norm equivalence in textual order using text-only reasoning. Facts 9186596065d1c965 and c3b12ad171482057 supply the cited complete recurrence and formal cone product under matching hypotheses; the auxiliary citation f86e3c9327b099ee is used within its stated scope. The finite residual extraction, right reduction, correlated-source identities, pure-coordinate transformations and cubic cancellation are consistent. The signed integral argument establishes the first-wall estimates, and the complete wall equation and character Schur reduction preserve all forcing terms. The degree and frequency bookkeeping supports the fixed-frequency asymptotic, its operator-norm obstruction and the finite-order differential-operator exclusion. The strict slope assumption supplies the claimed cone gap and preserves every later independent kernel. The final column criterion is proved equivalent to uniform analytic reconstruction after fixed losses; the proof correctly leaves that criterion's validity and individual-column convergence unresolved. No external-paper dependency, prohibited premise, critical error or reasoning gap was found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
