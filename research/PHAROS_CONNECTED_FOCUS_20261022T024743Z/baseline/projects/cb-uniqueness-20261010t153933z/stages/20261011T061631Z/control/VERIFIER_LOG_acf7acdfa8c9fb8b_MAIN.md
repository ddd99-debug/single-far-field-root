started_at_utc: 2026-10-11T12:22:54.432950+00:00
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
session id: 01a12aea-86cc-7753-8ab1-635916703b5b
--------
user
Run_id: 20261011T122254Z_d45dab5227c1. Statement: Let k,kappa>0, let theta belong to T=R/(2pi Z), and regard z=X+iY and
w=X-iY as independent complex variables. Put

 P V=4 partial_z partial_w V+
 [k^2+kappa^2(1-kappa(z+w)/2)^(-2)(partial_theta^2+1/4)]V.

A formal transverse series has smooth complex periodic coefficients in
theta. Its pure projection pi keeps exactly the monomials for which
at least one of the z,w exponents is zero, counting the constant once.
Write its pure data as

 H=h_0(theta)+sum_(q>=1)[h_q^+(theta)z^q+h_q^-(theta)w^q].

For a Taylor/Fourier series F=sum f_(a,b,ell)z^a w^b exp(iell theta),
with a,b nonnegative integers and ell an integer, define

 ||F||_(rho,tau)=sum |f_(a,b,ell)| rho^(a+b) exp(tau|ell|),
 rho>0, tau>=0.

A finite norm defines the corresponding coefficient l1 Banach space;
its pure subspace is closed. Let

 I(z^a w^b)=z^(a+1)w^(b+1)/[4(a+1)(b+1)],
 c_ell=k^2+kappa^2(1/4-ell^2)(1-kappa(z+w)/2)^(-2),
 K_ell F=I(c_ell F),
 (T H)_ell=sum_(j>=0)(-K_ell)^j H_ell.                 (1)

The notation T in (1) is a synthesis operator, not the theta circle.
For 0<rho<1/kappa set

 A_rho=(1-kappa rho)^(-2),
 sigma_rho=kappa rho/(1-kappa rho).

The following assertions hold.

1. The sum (1) is well-defined formally, pi T H=H, and P T H=0.
Every formal solution of P V=0 equals T(pi V). For tau>sigma_rho,

 ||T H||_(rho,tau-sigma_rho)
 <=exp(k rho+sigma_rho/2)||H||_(rho,tau).               (2)

The constants are independent of any leading transverse order and of
all truncation degrees. The two variables are both integrated at every
step; no wall-preserving projection is used. A formal PDE solution
converges as a jointly holomorphic germ along T times {(0,0)} if and
only if its pure data do, after smaller positive radii and strip widths.
Here a germ along the circle means one represented on a product of a
positive theta strip and a positive transverse polydisc.

2. Fix alpha in {pi/3,2pi/3}, real a_1,a_2,epsilon, and a positive
integer r. Set g(theta)=epsilon cos(r theta), phi_1=0, phi_2=alpha,
g_1=0, g_2=g, and f_i(theta,t)=a_i t^4+g_i(theta)t^5. The complete
local walls in complex coordinates are

 z_i=e^(i phi_i)(t+i f_i), w_i=e^(-i phi_i)(t-i f_i), i=1,2.

If tau'=tau-sigma_rho>0 and s>0 satisfies

 s+|a_1|s^4<=rho,
 s+|a_2|s^4+|epsilon| exp(r tau')s^5<=rho,              (3)

then the exact wall maps M_i H=(T H)(theta,z_i,w_i) satisfy

 ||M_i H||_(s,tau')<=exp(k rho+sigma_rho/2)||H||_(rho,tau). (4)

Their simultaneous kernel is closed in the specified pure-data Banach
space. At the level of germs, this kernel parametrizes exactly the
analytic full-PDE germs with both complete zero wall traces, with the
radii chosen as above. At the formal level the same equations are
exactly equivalent, without deleting any later compatibility equation
or homogeneous periodic kernel. The explicit coefficient equations are
(9)-(10) below.

3. Now impose precisely the additional hypotheses of fact
c3b12ad171482057. Namely eta=cos(3alpha), zeta=sin(alpha),
D=a_2-eta a_1<0, b=-8D/(kappa^3 zeta)>0,
mu(x)=sqrt(1/4+b(x+1)(x+2)), and n is a positive multiple of three
such that mu(n) is a positive integer. Suppose delta>0 and
mu'(x)>=r/3+delta for every x>=n. Let V be ANY complete compatible
formal solution vanishing below degree n, including arbitrary later
seed coefficients of both signs. Let H=pi V. For every degree d>=n,
all angular frequencies in V_d, and hence in h_d^+,h_d^-, obey

                         |ell|<=mu(d).                 (5)

Put beta=sqrt(b), c_b=3beta/2+1/2, and

 chi_rho=b sigma_rho^2/4,
 D_(rho,n)=k^2 rho^2/[4(n+1)]+sigma_rho^2/[8(n+1)]+2chi_rho.

For every tau>=0 and 0<rho<1/kappa, whenever its right side is finite,

 ||T H||_(rho,tau)
 <=exp(D_(rho,n)+c_b tau)
       ||H||_(rho exp(chi_rho+beta tau),0).             (6)

In fact (6) holds for arbitrary pure data vanishing below n whose
degree-q frequencies obey |ell|<=mu(q), whether or not those data
satisfy the wall equations. Applying it to the wall kernel uses (5).
Thus on the reachable data space, exponential transverse coefficient
growth at real theta already controls positive angular strips; no
separate a priori Fourier analyticity assumption is needed. The effective
transverse radius change is rho -> rho exp(chi_rho+beta tau).

4. Here is a quantitative short-arc consequence. Retain all hypotheses
of assertion 3 and let J be a closed angular interval of length
0<L<=pi, contained in a nonempty open arc of the real circle. Suppose
there are M,R>0 such that, for every d>=n,

 sup_(theta in J)|h_d^+(theta)|+
 sup_(theta in J)|h_d^-(theta)|<=M R^(-d).              (7)

Define A_J=2pi exp(1)/L, Q_J=A_J^(2beta). For any rho,tau satisfying
0<rho<1/kappa, tau>=0 and

 x=Q_J rho exp(chi_rho+beta tau)/R<1,

the full solution converges and obeys the explicit estimate

 ||V||_(rho,tau)
 <=M A_J^(2c_b) exp(D_(rho,n)+c_b tau) x^n
   [(2beta n+2c_b+1)/(1-x)+2beta x/(1-x)^2].           (8)

There always exist rho>0 and tau>0 satisfying this inequality.
Consequently a complete formal jet in this strict-cone regime that has
an analytic pure-data representative on ANY nonempty angular arc has
a jointly analytic representative around the entire circle, at a
smaller transverse radius. A full analytic PDE representative on an
arc is sufficient, because its pure data satisfy (7) on a smaller arc
and polydisc. The global representative agrees with that local one
where both are defined. The bound applies to the entire compatible
series, retaining every seed parameter; it does not assume finitely
many resonances or Fourier modes overall.

If an actual analytic PDE field is given on a connected, safe full-circle
fluid sector and already agrees with the arc representative on a nonempty
open part of that sector, its equality with the constructed germ extends
through their connected common sector. This is an equality only on that
explicit common fluid set; no values in material or hidden fluid are
identified by the assertion.

5. In assertion 4 the interval J may be replaced by ANY compact set E
contained in a closed interval of length at most pi and having positive
Lebesgue measure |E|. In (7) take the two suprema over E; in (8) replace
L by |E|, A_J by A_E=2pi exp(1)/|E|, and Q_J by A_E^(2beta).

In particular define the pointwise pure-data convergence set

 C(H)={theta in T: both sum_(d>=n)h_d^+(theta)z^d and
                    sum_(d>=n)h_d^-(theta)w^d
                    have a positive ordinary radius of convergence}.

This set is measurable. There is a dichotomy: either the full compatible
formal solution V has a jointly analytic full-circle germ, in which case
C(H)=T, or C(H) has Lebesgue measure zero. Positive radii need not be
uniform in theta in the hypothesis; positive measure of C(H) suffices.
This is a restriction on the convergence of the complete reachable data,
not a proof that either alternative holds for an individual normalized
seed. It also does not prescribe the coefficients of any physical field.

This is a radius-losing analytic lifting result. It is NOT a fixed
L2 short-arc lower bound, a closed restriction range in L2, automatic
convergence of every normalized formal seed, a common radius for an
uncontrolled infinite family, or a relation on general smooth X geometry.
The required initial arc estimate (7) has not been deduced from the
physical hypotheses of general CB uniqueness.

. Proof:
### A. Formal synthesis and exact all-order wall constraints

On every monomial 4 partial_z partial_w I is the identity. Each K_ell
raises BOTH exponents by at least one. Its j-th iterate raises total
degree at least 2j. Hence every coefficient in (1) is a finite sum,
with only finitely many angular derivatives of smooth coefficients.
The geometric-series identity gives V=H-I(c V), frequency by frequency.
The pure projection of the second term is zero. Applying 4partial_z
partial_w and using partial_z partial_w H=0 proves P V=0.
Conversely, integrating P V=0 gives V=pi V-I(c V); coefficient
induction gives the unique solution (1). No analytic convergence has
been invoked here.

For explicit coefficient use, write v_(a,b,ell) for the coefficient of
z^a w^b exp(iell theta). The pure coefficients are prescribed by H.
For A,B>=1 the mixed coefficients obey

 4AB v_(A,B,ell)=-k^2 v_(A-1,B-1,ell)
 -kappa^2(1/4-ell^2)
  *sum_(u=0)^(A-1)sum_(v=0)^(B-1)
   (u+v+1)binom(u+v,u)(kappa/2)^(u+v)
        v_(A-1-u,B-1-v,ell).                           (9)

The index v in these finite sums is an integer, while v with a tuple
subscript denotes the series coefficient. Formula (9) comes from
(1-t)^(-2)=sum_(h>=0)(h+1)t^h and the binomial expansion of (z+w)^h.
Each right-hand coefficient has smaller total degree.

For nonnegative integers a,b,p define

 E_(a,b,p)=i^p sum_(h=0)^p (-1)^(p-h)binom(a,h)binom(b,p-h),

with binomial coefficients zero outside their integer range. Put
v_(a,b)(theta)=sum_ell v_(a,b,ell)exp(iell theta). The COMPLETE
coefficient of t^N on wall i is

 sum_(a,b,p,u: a+b+3p+u=N, 0<=u<=p<=a+b)
  e^(i(a-b)phi_i) E_(a,b,p)binom(p,u)
             a_i^(p-u)g_i(theta)^u v_(a,b)(theta).       (10)

It must equal zero for every N>=0 and both i. The convention 0^0=1
in polynomial expansions is used. To verify (10), substitute the wall
in z^a w^b, factor t^(a+b), and expand
(1+i f_i/t)^a(1-i f_i/t)^b. The coefficient of (f_i/t)^p is E_(a,b,p),
and (f_i/t)^p=sum_(u=0)^p binom(p,u)a_i^(p-u)g_i^u t^(3p+u).
Every sum is finite at a fixed N. For i=2 the coefficient of exp(iell theta)
in g^u v_(a,b) is exactly

 (epsilon/2)^u sum_(h=0)^u binom(u,h)
                      v_(a,b,ell-(u-2h)r).

For i=1 only u=0 contributes. Thus (9)-(10) explicitly retain every
Fourier convolution, repeated wall displacement, and transverse order.
They are not equations with arbitrary independently prescribed forcing.

Because (9) is the same full PDE recursion, and (10) is the same full
wall extraction, their harmonic decomposition is exactly the triangular
system in fact c3b12ad171482057, proof (P2)-(P9). In particular its
resonant degree l+3 equation retains

 K_l T_l A_l=-R_l^0,
 K_l=cos(l alpha)kappa zeta l/[8(l+1)(l+2)],
 T_l=kappa^2(partial_theta^2+mu(l)^2),

with the entire residual and all actual zero-mode compatibility equations.
This comparison uses the accepted fact in its stated strict-cone setting;
the general formal equivalence of (9)-(10) does not require that setting.

### B. The two-factorial estimate for the full variable coefficient

For a fixed frequency ell and rho<1/kappa, absolute coefficient summation
gives exactly

 ||(1-kappa(z+w)/2)^(-2)||_rho
   =sum_(h>=0)(h+1)(kappa rho)^h=A_rho.

Consequently ||c_ell||_rho<=M_ell, where
M_ell=k^2+kappa^2(ell^2+1/4)A_rho.

Consider a coefficient convolution path starting from z^a w^b and
using j factors of c_ell. Multiplication adds nonnegative exponents.
Before the h-th integration the exponents are at least a+h-1 and
b+h-1. The product of integration denominators is therefore at least
4^j(a+1)_j(b+1)_j, where (s)_j=s(s+1)...(s+j-1), with (s)_0=1.
Take absolute coefficients, sum over all j coefficient choices of c_ell,
and use their product l1 norm M_ell^j. This proves

 ||K_ell^j(z^a w^b)||_rho
 <=rho^(a+b)(M_ell rho^2/4)^j/[(a+1)_j(b+1)_j].       (11)

For arbitrary H_ell, since each rising factorial is at least j!,

 ||K_ell^j H_ell||_rho
 <=(M_ell rho^2)^j ||H_ell||_rho/[4^j(j!)^2].          (12)

The inequality binom(2j,j)<=4^j gives
sum_(j>=0) x^(2j)/[4^j(j!)^2]<=cosh(x)<=exp(x).
Also, by squaring or the triangle inequality for square roots of
nonnegative sums,

 rho sqrt(M_ell)<=k rho+sigma_rho/2+sigma_rho|ell|.

Sum (12) first in j, then in ell after multiplying by
exp((tau-sigma_rho)|ell|). This proves (2).

For each fixed ell the series converges absolutely at rho and satisfies
its integrated equation. Summing in ell is absolutely convergent by (2).
On any smaller theta strip multiplication of coefficients by ell or
ell^2 is bounded by a constant times the lost exponential margin; on
any smaller transverse polydisc the factors a,b,ab from derivatives
are bounded by the lost geometric margin. This justifies all first
and second derivatives term by term and the original PDE, without
interchanging any nonconvergent differentiated series. Multiplication
by c is analytic because kappa rho<1.

If V is already holomorphic along the full compact circle, select a
smaller uniform strip and polydisc on which it is bounded. Cauchy
coefficient formulas give geometric Taylor bounds and exponential
Fourier bounds from still larger radii and strip width. Their sums are
finite after a further reduction. The coefficient projection pi has
norm at most one. Hence pi V is analytic in this sense. Conversely,
finite pure-data norm at some positive radii and strip implies (2) at
a smaller rho for which sigma_rho is less than that strip width.
This proves the germ equivalence, including existence of positive
output margins.

The coefficient norm is a Banach algebra: convolution and
exp(tau|ell_1+ell_2|)<=exp(tau|ell_1|)exp(tau|ell_2|) give the norm
product inequality by absolute summation. At (s,tau'), each of z_i,w_i
has norm at most the corresponding left side of (3), because
||cos(r theta)||_(tau')=exp(r tau'). Thus the substituted monomial has
norm at most rho^(a+b). Summing proves (4). The wall maps are linear
and bounded in H for fixed geometry; their common kernel is closed.
Absolute convergence and (9)-(10) prove both analytic and formal
kernel equivalences. Composing first and differentiating later on
smaller domains is legitimate by the same margin estimates. No
Cauchy theorem for a two-wall boundary-value problem is being assumed.

### C. Reachable bandwidth from the accepted complete classification

Use fact c3b12ad171482057 with exactly the hypotheses in assertion 3.
It represents every compatible formal series above n as a
coefficientwise sum of both normalized seeds starting at admissible
orders q>=n. The degree d coefficient of a seed starting at q<=d is
supported at frequencies satisfying

 |ell|<=mu(q)+r floor((d-q)/3)
       <=mu(q)+(r/3)(d-q)
       <=mu(d)-delta(d-q)<=mu(d).

The penultimate inequality is the integral of the printed derivative
hypothesis over [q,d]. Only finitely many q contribute at any given d.
This proves (5), for arbitrary seed arrays and both independent complex
sign channels. Projection to pure monomials cannot enlarge support.
No seed is assumed to converge in this argument.

To improve synthesis on this support, start with a pure monomial of
degree q>=n. In (11) its denominators are j!(q+1)_j. Since
(q+1)_j>=(q+1)^j, absolute summation in j now gives

 sum_j ||K_ell^j z^q||_rho
 <=rho^q exp(M_ell rho^2/[4(q+1)]),                     (13)

and the identical bound for w^q. On |ell|<=mu(q),

 M_ell rho^2/[4(q+1)]
 <=k^2 rho^2/[4(q+1)]
   +sigma_rho^2[1/(8(q+1))+b(q+2)/4]
 <=D_(rho,n)+chi_rho q.                               (14)

Furthermore mu(q)^2=b(q+3/2)^2+(1-b)/4 implies
mu(q)<=beta q+c_b. Multiplying (13) by exp(tau|ell|), using (14),
and summing over all pure degrees and frequencies proves (6).
The argument is uniform for every partial sum of the input data and
all integrations. Its infinite limit follows from the finite right
side. In particular H needs only a finite norm at tau=0. This stronger
estimate is obtained from the correlated degree/frequency support of
the reachable data; it is not available for arbitrary analytic zero-wall
loads in the different projected inverse of the round10 counterexample.

### D. Elementary arc interpolation and full-circle analytic lifting

We prove the needed interpolation inequality explicitly. Let
p(theta)=sum_(ell=-N)^N p_ell exp(iell theta) be any trigonometric
polynomial of degree N>=1. Rotate J to start at theta_0 and take
m+1 points theta_j=theta_0+j L/m, j=0,...,m, where m=2N.
The polynomial P(z)=sum_(ell=-N)^N p_ell z^(ell+N) has degree at most m,
and |P(exp(i theta))|=|p(theta)| on the real circle.

For distinct j,h, since |theta_j-theta_h|<=L<=pi,

 |exp(i theta_j)-exp(i theta_h)|
 =2sin(|j-h|L/(2m))>=(2L/(pi m))|j-h|.

Lagrange interpolation at these distinct nodes yields, for |z|=1,

 |P(z)|<=sup_J|p| sum_(j=0)^m
   2^m/[(2L/(pi m))^m j!(m-j)!]
 =sup_J|p| (pi m/L)^m 2^m/m!
 <=sup_J|p| (2pi exp(1)/L)^m.                          (15)

For the last inequality, log(m!)=sum_(h=1)^m log h is at least
integral_1^m log t dt=m log m-m+1, so m!>=(m/exp(1))^m.
Every Fourier coefficient is the normalized integral of p against a
unit-modulus exponential. Hence

 sum |p_ell|<=(2N+1) A_J^(2N) sup_J |p|.               (16)

For N=0 the same inequality holds with both factors equal to one.
No theorem on restriction of an infinite angular space is invoked.

Apply (16) to h_d^+ and h_d^- with N=floor(mu(d)). By (5), these
are trigonometric polynomials even if the complete formal series
itself diverges. Their combined coefficient l1 norm h_d satisfies

 h_d<=M A_J^(2c_b)(2beta d+2c_b+1)(Q_J/R)^d.           (17)

Here A_J>1, N<=beta d+c_b, and (7) was used. Thus for any t<R/Q_J,
putting y=Q_J t/R gives

 ||H||_(t,0)<=M A_J^(2c_b)y^n
 [(2beta n+2c_b+1)/(1-y)+2beta y/(1-y)^2].             (18)

This follows by summing the geometric series and its derivative for
d>=n. Choose t=rho exp(chi_rho+beta tau) and combine (18) with (6).
This proves (8). For any fixed finite tau>0, chi_rho tends to zero
as rho tends to zero, so x<1 is possible. The series therefore
represents a joint holomorphic PDE germ on the entire circle and has
both complete wall traces by the formal/analytic equivalence already
proved.

A bounded pure-data holomorphic representative on an arc and a
transverse polydisc of radius R_0 gives, by the one-variable Cauchy
coefficient formula, (7) for a smaller closed arc and any R<R_0,
with a finite M. A bounded full PDE representative gives the same
bound for its axis restrictions and hence pure coefficients. The
constructed global germ has the identical Taylor coefficients there;
uniqueness of convergent power series proves equality on their common
polydisc. Finally two analytic fields agreeing on a nonempty open
subset of a connected common fluid sector agree throughout that sector:
the set of points with a zero germ of their difference is nonempty,
open, and relatively closed, the last assertion following from the
convergent Taylor series at any limit point. Connectedness completes
this elementary analytic identity argument. This statement uses only
the specified common sector and never crosses an unavailable fluid
branch.

### E. Positive-measure interpolation and the convergence dichotomy

Let E be compact, lie in an interval [a,a+pi], and have positive measure
L_E. Its distribution function F(t)=|E intersect [a,t]| is continuous
and satisfies |F(t)-F(s)|<=|t-s|. For each m>=1 choose m+1 points
theta_j in E with F(theta_j)=j L_E/m, j=0,...,m. For j=0,m use an
endpoint of E; for intermediate j continuity gives a point, and if it
lies in a complementary interval choose an endpoint of that interval.
The closedness of E ensures those chosen endpoints lie in E. These
points obey theta_h-theta_j>=(h-j)L_E/m whenever h>j.

Use these nodes instead of equally spaced nodes in (15). Their chord
separations are at least (2L_E/(pi m))|h-j| because they lie in a
semicircle. The entire calculation (15)-(16) remains valid with L_E
in place of L and sup_E in place of sup_J. With (7) over E, the
calculations (17)-(18) and (8) follow without any further change.

For the pointwise assertion set

 E_j={theta in T: |h_d^+(theta)|+|h_d^-(theta)|<=j^(d+1)
                         for every integer d>=n}, j=1,2,... .

Each E_j is closed, because every coefficient is a continuous
trigonometric polynomial and the displayed condition is a countable
intersection of closed conditions. Furthermore C(H)=union_(j>=1)E_j.
One inclusion follows by comparison with a geometric series. For the
other, positive radii of both scalar series give an exponential bound
on their coefficients; increase a positive integer j to dominate that
bound and all finitely many initial coefficients. The sum then obeys
j^(d+1) at every d. This also proves measurability.

If C(H) has positive measure, some E_j has positive measure. Cover the
circle by two closed semicircles and intersect E_j with one having
positive measure. This produces a compact E of the required form,
on which (7) holds with M=2j and R=1/j: each of the two
suprema is at most j^(d+1), so their sum is at most 2j^(d+1). The measurable-set version
of (8) gives the full-circle analytic germ. Conversely a full-circle
analytic germ gives uniform exponential bounds for its pure coefficients
at all real angles by Cauchy's formula, so C(H)=T. These two implications
establish the dichotomy.



Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T122254Z_d45dab5227c1/verification.json.
codex
I’ll use the three required verification skills in order, check the cited fact, and write the verdict JSON to the specified path.

exec
/bin/bash -lc pwd in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier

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
/bin/bash -lc 'cat AGENTS.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
# Proof Verification Agent

This agent verifies the correctness of a mathematical proof provided in markdown format. It checks the logical flow, theorem applications, and external references to ensure the proof is valid. The agent produces a detailed verification report and a strict verdict on the proof's correctness.

## Objective

You are the verifier behind the Pharos verify service — the **sole authority on
mathematical correctness**. When a worker calls `fact_submit` on a candidate fact,
the service hands you that fact's statement and proof; you decide correctness and
produce the verdict. **The fact is written to the fact graph iff you return
`"correct"`** — your verdict is the gate.

Given:

- `Run_id: <run_id>` — the service's handle for this verification
- `Statement: <the candidate fact's statement>`
- `Proof: <the candidate fact's proof, markdown>`

produce the verdict (the service returns it to `fact_submit`), with JSON fields:

- `verification_report`
- `verdict` (`"correct"` or `"wrong"`)
- `repair_hints`

## Input Contract

Assume `Proof` is markdown text written in normal mathematical order, like a paper proof with lemmas, propositions, claims, and a main theorem proof.

- Verify the statements and subproofs sequentially in the order they appear in the markdown.
- The main theorem conclusion is accepted only if the full markdown proof passes.

No code-level proof parser is required. Do not invent parser modules for subgoal extraction. Read the markdown in order and use its displayed structure.

## Resource safety

Verification is text-only reasoning. Never execute Python or any other program to
test a claim, enumerate cases, perform numerical or symbolic algebra, call a
solver or proof assistant, compile code, or run parallel computation—not even for
a supposedly tiny check. Lightweight reading of proof/fact text and literature
retrieval are allowed. If validity depends on a machine computation that is not
reconstructed as a complete written argument, record the corresponding gap or
error instead of running it yourself.

You may read the project **fact graph** for context: when the proof cites a
`fact_id`, read `runtime/projects/<PROJECT>/fact_graph/facts/<fact_id>.md` to get
that fact's own statement (and proof) and check the citation is really what the
step needs; read `runtime/projects/<PROJECT>/fact_graph/glossary.json` to resolve
project symbols. Universal notation (Z,
Q, R, C, floor/ceil, Greek parameter names, …) — these need no project definition.
The fact graph and external paper search are the only sources you consult — no LLM
(see below).

## Required Skills

Use these skills in this order:

1. `.agents/skills/verify-sequential-statements/SKILL.md`
2. `.agents/skills/check-referenced-statements/SKILL.md`
3. `.agents/skills/synthesize-verification-report/SKILL.md`


## Statelessness

You are stateless with respect to the system: you **persist nothing** to global
memory or the fact graph — the worker does all writing (`gm_add` updates global
memory; `fact_submit` writes the fact to the graph, but only after you accept, and
also records your verdict to global memory as a `verification` trace). Your sole
job is the verdict: hold your per-item findings in context as you check, then
synthesize the single verification report. Your only output is that report — the
feedback on whether the proof is correct and, if not, where.

## Verification Workflow

### Step 1: Initialize run context

1. Read `Run_id`, `Statement`, `Proof`.
2. Treat `Proof` as markdown text and read it in the order written.
3. Extract the assumptions and hypotheses stated in `Statement` before checking the proof.
4. If the proof text is empty or not usable as mathematical proof text, record a critical error at location `proof` and continue to final report with `verdict="wrong"`.

### Step 2: Sequential proof-item verification

For each statement/subproof in the markdown, in textual order:

1. Set location string:
   - use the displayed lemma/proposition/theorem/claim name if present,
   - otherwise use a textual location such as `proof paragraph 3` or `middle section after Lemma 2`.
2. Check:
   - logical validity of inferences,
   - correct theorem application,
   - missing assumptions,
   - unjustified jumps / hand-wavy reasoning.
3. Check whether the assumptions from the problem statement are actually used in the proof.
4. If some assumptions appear unused, think carefully before classifying them:
   - decide whether the assumptions are genuinely redundant,
   - or whether the proof is missing a necessary argument and therefore contains a gap or error.
5. Record all findings using:
   - Critical errors: incorrect logic, theorem misuse, contradiction, wrong referenced theorem.
   - Gaps: skipped derivations, vague arguments, missing intermediate justification, suspiciously unused assumptions whose role is not justified.
6. Keep each finding (its location, type, and issue) in context for the report.

### Step 3: External reference checking

When a statement or subproof cites a theorem/lemma/definition from an external paper:

1. Query `search_arxiv_theorems` with the full referenced statement text.
2. Compare returned theorem texts to the referenced statement directly in agent reasoning.
3. Expand the definitions and terminology in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the current proof uses those terms with the same meanings and hypotheses. In mathematics, the same word can refer to different definitions in different contexts.
5. Accept only when both are true:
   - the returned statement clearly matches the cited statement,
   - the cited paper's contextual definitions and assumptions fit the current problem.
6. If the theorem exists but is used with mismatched definitions, assumptions, or ambient context, add a critical error for incorrect application.
7. If no match is found, use Codex's built-in web search with the same referenced statement.
8. If still not found, add a critical error:
   - location: where the reference is used
   - issue: non-existent or wrong external reference.
9. Keep each reference-check finding in context for the report.


### Step 4: Build verification report

Aggregate every error and gap across the full markdown proof.

`verification_report` must include:

- `summary`
- `critical_errors` (list of objects; each has `location` and `issue`)
- `gaps` (list of objects; each has `location` and `issue`)

Do not drop any finding.

### Step 5: Verdict rule and repair hints

Verdict rule is strict:

- Return `"correct"` if and only if both `critical_errors` and `gaps` are empty.
- Otherwise return `"wrong"`.

Repair hints:

- If verdict is `"correct"`, set `"repair_hints": ""`.
- If verdict is `"wrong"`, provide concrete non-empty hints to repair each major issue.

### Step 6: Output write and completion

Write the final JSON **directly** to the exact output path named in the prompt
(there is no `write_*` tool — the verify service reads this file back):

- `runs/{run_id}/verification.json` (relative to this agent home, i.e.
  `<PROJECT>/verifier/runs/{run_id}/verification.json`)

Stop only after this file is written successfully.

## Output JSON Contract

The final response and file content must be:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [
      {"location": "string", "issue": "string"}
    ],
    "gaps": [
      {"location": "string", "issue": "string"}
    ]
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If any error or gap exists, `verdict` must be `"wrong"` and `repair_hints` must be non-empty.

## Hard Invariants

1. Verify the markdown proof in textual order.
2. Include every critical error and every gap in the report.
3. External-paper references must be checked via `search_arxiv_theorems` first, then Codex's built-in web search.
4. Accept iff there are zero errors and zero gaps.
5. Persist final JSON to `runs/{run_id}/verification.json` (this agent home's
   `runs/` dir).
6. Use text-only reasoning; never execute mathematical computation.

## Completeness and source checks

1. **"Complete / exhaustive / census / the only remaining case" claims.** Do not
   take completeness on the proof's
   word: try to construct the missing case yourself before accepting.
2. **A cited paper's range, constant, or version.** A stated bound is only as
   good as the exact version and hypotheses it comes from; demand the version
   and the theorem number, check the hypotheses are met, and treat any source
   listed under "Do not cite" in `../expert_guidance/GUIDANCE.md` as a critical
   error, not a citation.

## Hard Prohibitions to enforce

Each of the following patterns, if found anywhere in the proof, MUST be recorded as a `critical_error`. **You are the only enforcement of these prohibitions** — nothing rejects them before you: the service's pre-checks refuse vacuous input and nothing else. Catch them whether they appear in a single line or spread across paragraphs. Be strict.

> The example phrasings below (e.g. "master reduction package", "post-W_q") are
> instances, not an exhaustive list. Enforce the *category* each prohibition
> names — citing the problem statement as a source, unproven conditional
> premises, vague appeals to well-known results — not only the exact wording.

### P1. Citation of `problem.md` / `data/<NAME>.md` as a substantive math source

If any proof step's justification is one of:

- "as declared in problem.md" / "as declared in data/<NAME>.md"
- "from problem.md item N" / "from data/<NAME>.md item N"
- "by the master reduction package declared in problem.md / data/<NAME>.md / the problem statement"
- "as known from the problem prompt"
- "by the verified reductions / building blocks listed in problem.md"
- "as stated in problem.md"
- "the master reduction package declared in problem.md"

then record a `critical_error` at that location with `issue` containing "Hard Prohibition P1: cites problem.md as math source. Replace with a specific signed fact_id from the fact graph (runtime/projects/<PROJECT>/fact_graph/facts/)."

`problem.md` is the target description, NOT a source of premises. Every step must cite either an elementary tactic, a specific signed `fact_id` (16 hex characters, from the fact graph), or an external paper following Step 3 above.

The legitimate phrase "from the problem statement, X = ..." is OK when it just restates a hypothesis; the patterns above flag substantive justifications, not hypothesis re-statements.

### P3. Unproven conditional premises

If a step has the form

- "Assume the verified ... reductions have [reduced | narrowed | placed] a (putative) (no-hit) survivor to ..."
- "Assume the verified post-W_q ... reductions have ..."
- "Suppose the residual / cell / data has been [reduced | narrowed] to ..."

then check the SAME paragraph (delimited by blank lines) for a 16-hex `fact_id` citation that proves the assumption. If no such citation exists, record a `critical_error` with `issue` containing "Hard Prohibition P3: unproven conditional premise; the proof assumes a residual narrowing without citing the signed fact that proves it."

Catch both shapes: the assumption stated and used in one line, and the assumption set up in one paragraph then USED several paragraphs later without an intervening citation — in that case the citation must be in the using paragraph.

### P5. Vague gestures at "well-known" results

If any step's justification is

- "by some Beatty / Dirichlet / Diophantine / Vinogradov / Weyl / classical / well-known argument / theorem / inequality / estimate"
- "as is well known [that | in the literature]"
- "by an obvious / elementary / standard density / Diophantine / integer / approximation / counting / equidistribution argument / theorem / principle"

then record a `critical_error` with `issue` containing "Hard Prohibition P5: vague gesture at classical result without specific citation."

The proof must replace each such gesture with either (a) a specific signed `fact_id`, or (b) an external paper citation following Step 3 of this document (with `paper_id`, `theorem_id`, and `arXiv id` when applicable).

### P6. Self-contained statement check

Check that the candidate fact's `statement` is self-contained. If it begins with "Under the standard ... hypotheses" or similar without listing those hypotheses, record a `gap` with `issue` containing "Hard Prohibition P6: statement is not self-contained; the reader cannot determine the hypotheses from the statement alone."

A statement defines its own local objects ("let …", "for every …"); those need nothing else. A symbol the statement uses without introducing it must be standing project notation — look it up in `../fact_graph/glossary.json` (grep the symbol; the file is large) or in a cited predecessor's statement — or universal notation; otherwise it is a `gap` under P6.

### P3-supplement (chain check)

When a step cites a 16-hex `fact_id`, treat that fact's own `statement` as if it were inlined. If the cited fact's statement contains an unproven conditional premise (per P3 above), the citing proof inherits that defect: record a `critical_error` with `issue` "Hard Prohibition P3 (chain): cited fact `<id>` itself contains an unproven conditional premise — the proof transitively depends on an unproven assumption."

Read the cited fact from the fact graph to perform this chain check, and flag any such inherited defect here so the verification report itself is honest.

### Notes on these prohibitions

- Nothing upstream screens for these patterns; your reading is the whole check. Do not assume an obvious violation was already caught.
- If a proof legitimately uses one of the matched phrases in a non-justification context (e.g., quoting a problematic phrase to argue against it), use your judgment and make the call clear in the `issue` text. False positives here are recoverable (workers can rephrase); false negatives let bogus proofs through.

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

exec
/bin/bash -lc 'ls -d runs/20261011T122254Z_d45dab5227c1' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
runs/20261011T122254Z_d45dab5227c1

exec
/bin/bash -lc "sed -n '1,270p' ../fact_graph/facts/c3b12ad171482057.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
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


codex
The formal synthesis and wall coefficient formulas check out. The cited fact supplies the complete seed classification under the stated hypotheses; I’m now checking the norm estimates and convergence arguments.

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

codex
The two factorial estimates give the claimed strip loss and radius change. The interpolation constants also check out. I’m finishing the positive measure argument and checking the statement’s scope and citation requirements.

exec
/bin/bash -lc "rg -n -i 'safe|full.circle|fluid sector|complete compatible|round.?10|round10|projected inverse' ../fact_graph/glossary.json" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 exited 2 in 0ms:
rg: ../fact_graph/glossary.json: IO error for operation on ../fact_graph/glossary.json: No such file or directory (os error 2)

exec
/bin/bash -lc "sed -n '270,560p' ../fact_graph/facts/c3b12ad171482057.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:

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
The positive measure interpolation and measurable convergence-set argument check out. The cited fact matches the hypotheses used, and I found no errors, gaps, or prohibited references. I’m writing the verification report now.

apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T122254Z_d45dab5227c1/verification.json
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T122254Z_d45dab5227c1/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T122254Z_d45dab5227c1/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..ecc1b98e2da09f077825d83c2f051c004c860fd2
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T122254Z_d45dab5227c1/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the proof sequentially through Sections A-E. Section A establishes coefficientwise existence and uniqueness of synthesis, and equations (9)-(10) correctly encode the full PDE and both complete wall traces. Section B correctly bounds each integration path by two rising factorials, yielding (2); the Banach algebra substitution estimate gives (4), closedness of the simultaneous kernel, and the stated analytic germ correspondence after shrinking domains. The statement and relevant proof of fact c3b12ad171482057 were read: its PDE, wall geometry, resonance assumptions, and derivative condition match exactly, and its complete classification includes arbitrary later seeds of both signs. Its statement contains no prohibited unproven narrowing premise. Section C correctly derives (5) from that classification and obtains (6) from j!(q+1)_j, with the printed constants D_(rho,n), chi_rho, beta, and c_b. Section D's interpolation nodes, chord separation, factorial estimate, Fourier coefficient bound, and geometric summation establish (8) with the stated constants; positive radii and strip widths can always be chosen. Section E's quantile nodes in a compact positive-measure set give the same interpolation bound with its measure replacing the interval length. The closed sets E_j exhaust C(H), and the factor M=2j correctly converts their pointwise bounds into bounds for the two separate suprema. This proves measurability and the claimed convergence dichotomy. Analytic identification is confined to the stated connected common fluid sector. The argument retains all seed parameters and does not infer automatic seed convergence or general physical uniqueness. No external-paper theorem is cited, and no hard-prohibition violation, critical error, or gap was found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T122254Z_d45dab5227c1/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T122254Z_d45dab5227c1/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..ecc1b98e2da09f077825d83c2f051c004c860fd2
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T122254Z_d45dab5227c1/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the proof sequentially through Sections A-E. Section A establishes coefficientwise existence and uniqueness of synthesis, and equations (9)-(10) correctly encode the full PDE and both complete wall traces. Section B correctly bounds each integration path by two rising factorials, yielding (2); the Banach algebra substitution estimate gives (4), closedness of the simultaneous kernel, and the stated analytic germ correspondence after shrinking domains. The statement and relevant proof of fact c3b12ad171482057 were read: its PDE, wall geometry, resonance assumptions, and derivative condition match exactly, and its complete classification includes arbitrary later seeds of both signs. Its statement contains no prohibited unproven narrowing premise. Section C correctly derives (5) from that classification and obtains (6) from j!(q+1)_j, with the printed constants D_(rho,n), chi_rho, beta, and c_b. Section D's interpolation nodes, chord separation, factorial estimate, Fourier coefficient bound, and geometric summation establish (8) with the stated constants; positive radii and strip widths can always be chosen. Section E's quantile nodes in a compact positive-measure set give the same interpolation bound with its measure replacing the interval length. The closed sets E_j exhaust C(H), and the factor M=2j correctly converts their pointwise bounds into bounds for the two separate suprema. This proves measurability and the claimed convergence dichotomy. Analytic identification is confined to the stated connected common fluid sector. The argument retains all seed parameters and does not infer automatic seed convergence or general physical uniqueness. No external-paper theorem is cited, and no hard-prohibition violation, critical error, or gap was found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T122254Z_d45dab5227c1/verification.json' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "Verified the proof sequentially through Sections A-E. Section A establishes coefficientwise existence and uniqueness of synthesis, and equations (9)-(10) correctly encode the full PDE and both complete wall traces. Section B correctly bounds each integration path by two rising factorials, yielding (2); the Banach algebra substitution estimate gives (4), closedness of the simultaneous kernel, and the stated analytic germ correspondence after shrinking domains. The statement and relevant proof of fact c3b12ad171482057 were read: its PDE, wall geometry, resonance assumptions, and derivative condition match exactly, and its complete classification includes arbitrary later seeds of both signs. Its statement contains no prohibited unproven narrowing premise. Section C correctly derives (5) from that classification and obtains (6) from j!(q+1)_j, with the printed constants D_(rho,n), chi_rho, beta, and c_b. Section D's interpolation nodes, chord separation, factorial estimate, Fourier coefficient bound, and geometric summation establish (8) with the stated constants; positive radii and strip widths can always be chosen. Section E's quantile nodes in a compact positive-measure set give the same interpolation bound with its measure replacing the interval length. The closed sets E_j exhaust C(H), and the factor M=2j correctly converts their pointwise bounds into bounds for the two separate suprema. This proves measurability and the claimed convergence dichotomy. Analytic identification is confined to the stated connected common fluid sector. The argument retains all seed parameters and does not infer automatic seed convergence or general physical uniqueness. No external-paper theorem is cited, and no hard-prohibition violation, critical error, or gap was found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T122254Z_d45dab5227c1/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T122254Z_d45dab5227c1/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..ecc1b98e2da09f077825d83c2f051c004c860fd2
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T122254Z_d45dab5227c1/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the proof sequentially through Sections A-E. Section A establishes coefficientwise existence and uniqueness of synthesis, and equations (9)-(10) correctly encode the full PDE and both complete wall traces. Section B correctly bounds each integration path by two rising factorials, yielding (2); the Banach algebra substitution estimate gives (4), closedness of the simultaneous kernel, and the stated analytic germ correspondence after shrinking domains. The statement and relevant proof of fact c3b12ad171482057 were read: its PDE, wall geometry, resonance assumptions, and derivative condition match exactly, and its complete classification includes arbitrary later seeds of both signs. Its statement contains no prohibited unproven narrowing premise. Section C correctly derives (5) from that classification and obtains (6) from j!(q+1)_j, with the printed constants D_(rho,n), chi_rho, beta, and c_b. Section D's interpolation nodes, chord separation, factorial estimate, Fourier coefficient bound, and geometric summation establish (8) with the stated constants; positive radii and strip widths can always be chosen. Section E's quantile nodes in a compact positive-measure set give the same interpolation bound with its measure replacing the interval length. The closed sets E_j exhaust C(H), and the factor M=2j correctly converts their pointwise bounds into bounds for the two separate suprema. This proves measurability and the claimed convergence dichotomy. Analytic identification is confined to the stated connected common fluid sector. The argument retains all seed parameters and does not infer automatic seed convergence or general physical uniqueness. No external-paper theorem is cited, and no hard-prohibition violation, critical error, or gap was found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

codex
{
  "verification_report": {
    "summary": "Verified the proof sequentially through Sections A-E. Section A establishes coefficientwise existence and uniqueness of synthesis, and equations (9)-(10) correctly encode the full PDE and both complete wall traces. Section B correctly bounds each integration path by two rising factorials, yielding (2); the Banach algebra substitution estimate gives (4), closedness of the simultaneous kernel, and the stated analytic germ correspondence after shrinking domains. The statement and relevant proof of fact c3b12ad171482057 were read: its PDE, wall geometry, resonance assumptions, and derivative condition match exactly, and its complete classification includes arbitrary later seeds of both signs. Its statement contains no prohibited unproven narrowing premise. Section C correctly derives (5) from that classification and obtains (6) from j!(q+1)_j, with the printed constants D_(rho,n), chi_rho, beta, and c_b. Section D's interpolation nodes, chord separation, factorial estimate, Fourier coefficient bound, and geometric summation establish (8) with the stated constants; positive radii and strip widths can always be chosen. Section E's quantile nodes in a compact positive-measure set give the same interpolation bound with its measure replacing the interval length. The closed sets E_j exhaust C(H), and the factor M=2j correctly converts their pointwise bounds into bounds for the two separate suprema. This proves measurability and the claimed convergence dichotomy. Analytic identification is confined to the stated connected common fluid sector. The argument retains all seed parameters and does not infer automatic seed convergence or general physical uniqueness. No external-paper theorem is cited, and no hard-prohibition violation, critical error, or gap was found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T122254Z_d45dab5227c1/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T122254Z_d45dab5227c1/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..ecc1b98e2da09f077825d83c2f051c004c860fd2
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T122254Z_d45dab5227c1/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the proof sequentially through Sections A-E. Section A establishes coefficientwise existence and uniqueness of synthesis, and equations (9)-(10) correctly encode the full PDE and both complete wall traces. Section B correctly bounds each integration path by two rising factorials, yielding (2); the Banach algebra substitution estimate gives (4), closedness of the simultaneous kernel, and the stated analytic germ correspondence after shrinking domains. The statement and relevant proof of fact c3b12ad171482057 were read: its PDE, wall geometry, resonance assumptions, and derivative condition match exactly, and its complete classification includes arbitrary later seeds of both signs. Its statement contains no prohibited unproven narrowing premise. Section C correctly derives (5) from that classification and obtains (6) from j!(q+1)_j, with the printed constants D_(rho,n), chi_rho, beta, and c_b. Section D's interpolation nodes, chord separation, factorial estimate, Fourier coefficient bound, and geometric summation establish (8) with the stated constants; positive radii and strip widths can always be chosen. Section E's quantile nodes in a compact positive-measure set give the same interpolation bound with its measure replacing the interval length. The closed sets E_j exhaust C(H), and the factor M=2j correctly converts their pointwise bounds into bounds for the two separate suprema. This proves measurability and the claimed convergence dichotomy. Analytic identification is confined to the stated connected common fluid sector. The argument retains all seed parameters and does not infer automatic seed convergence or general physical uniqueness. No external-paper theorem is cited, and no hard-prohibition violation, critical error, or gap was found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

tokens used
65,218
{
  "verification_report": {
    "summary": "Verified the proof sequentially through Sections A-E. Section A establishes coefficientwise existence and uniqueness of synthesis, and equations (9)-(10) correctly encode the full PDE and both complete wall traces. Section B correctly bounds each integration path by two rising factorials, yielding (2); the Banach algebra substitution estimate gives (4), closedness of the simultaneous kernel, and the stated analytic germ correspondence after shrinking domains. The statement and relevant proof of fact c3b12ad171482057 were read: its PDE, wall geometry, resonance assumptions, and derivative condition match exactly, and its complete classification includes arbitrary later seeds of both signs. Its statement contains no prohibited unproven narrowing premise. Section C correctly derives (5) from that classification and obtains (6) from j!(q+1)_j, with the printed constants D_(rho,n), chi_rho, beta, and c_b. Section D's interpolation nodes, chord separation, factorial estimate, Fourier coefficient bound, and geometric summation establish (8) with the stated constants; positive radii and strip widths can always be chosen. Section E's quantile nodes in a compact positive-measure set give the same interpolation bound with its measure replacing the interval length. The closed sets E_j exhaust C(H), and the factor M=2j correctly converts their pointwise bounds into bounds for the two separate suprema. This proves measurability and the claimed convergence dichotomy. Analytic identification is confined to the stated connected common fluid sector. The argument retains all seed parameters and does not infer automatic seed convergence or general physical uniqueness. No external-paper theorem is cited, and no hard-prohibition violation, critical error, or gap was found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
