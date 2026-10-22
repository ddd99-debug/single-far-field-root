started_at_utc: 2026-10-11T18:24:49.121657+00:00
command: /home/ddd/src/Pharos/runtime/venv/bin/codex exec --model gpt-6-astra --config 'model_reasoning_effort="max"' -C /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier --skip-git-repo-check -c 'mcp_servers.pharos={command="python3",args=["-m","pharos.gateway"],env={PHAROS_ROLE="verifier"}}' --dangerously-bypass-approvals-and-sandbox -

OpenAI Codex v0.153.4
--------
workdir: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
model: gpt-6-astra
provider: openai
approval: never
sandbox: danger-full-access
reasoning effort: max
reasoning summaries: none
session id: 01a12c35-ded8-7963-8298-c212135fa3a0
--------
user
Run_id: 20261011T182449Z_20ac981c6ff9. Statement: # Complete right reduction, its cubic method obstruction, and exact scalar branch organization

Let k,kappa>0, alpha in {pi/3,2pi/3}, eta=cos(3alpha),
zeta=sin(alpha)=sqrt(3)/2, omega=exp(-2i alpha). Let a,a2,epsilon
be real numbers, r>=1 an integer, theta in R/(2pi Z), and put

    D=a2-eta a<0, b=-8D/(kappa^3 zeta)>0,
    g(theta)=epsilon cos(r theta),
    L=kappa^2(partial_theta^2+1/4),
    mu(x)=sqrt(1/4+b(x+1)(x+2)),
    lambda_p=-kappa^2 b(p+1)(p+2), T_p=L-lambda_p.

Assume an EXISTING positive integer n divisible by3 has mu(n) a positive
integer, and mu'(x)>=r/3+delta for every real x>=n, for some delta>0.
Let A_n={q>=n:q is divisible by3 and mu(q) is a positive integer}.
An origin is (q,sigma) with q in A_n and sigma in {+1,-1}.
No infinitude of A_n is assumed.

Here is the complete formal model and the operators used in the conclusion.
For independent complex transverse variables z,w, consider

    4 V_zw+[k^2+(1-kappa(z+w)/2)^(-2)L]V=0,
    V(theta,t+i a t^4,t-i a t^4)=0,
    V(theta,e^(i alpha)(t+i a2 t^4+i g(theta)t^5),
             e^(-i alpha)(t-i a2 t^4-i g(theta)t^5))=0.

Every solution in the statement vanishes in total transverse degree below n.
Define Phi_+(x)=x+i a x^4 and Phi_-(y)=y-i a y^4, with inverse germs
Psi_+,Psi_-. Write

    Acal=k^2 Phi_+'(x)Phi_-'(y),
    Bcal=Phi_+'(x)Phi_-'(y)[1-kappa(Phi_+(x)+Phi_-(y))/2]^(-2),
    R0 F=(1/4) integral_y^x ds integral_0^y dt F(theta,s,t),
    S h=sum_(j>=0)[-R0(Acal+Bcal L)]^j[h(theta,x)-h(theta,y)],
    xi2(theta,t)=Psi_+(e^(i alpha)(t+i a2 t^4+i g(theta)t^5)),
    ups2(theta,t)=Psi_-(e^(-i alpha)(t-i a2 t^4-i g(theta)t^5)),
    beta_wall(theta,z)=ups2(theta,xi2(theta,.)^(-1)(z)),
    Cwall h=h(theta,beta_wall(theta,z)),
    Jwall h=[R0(Acal+Bcal L)S h](theta,z,beta_wall(theta,z)),
    E=I-Cwall-Jwall.

All angular derivatives act BEFORE wall evaluation; the entire potential
and wall series are used. Every formal inverse and sum below is
coefficientwise finite. P keeps axis degrees divisible by3, Q=I-P keeps
BOTH other degree characters, and

    U=(QEQ)^(-1)Q, H=P-UEP, Gamma=P-PEU, Sigma=PEH,
    gind_p=i eta kappa zeta p/[4(p+1)(p+2)],
    N=-gind(z partial_z)^(-1)z^(-3),
    N^(-1)=-z^3 gind(z partial_z).

The inverse of QEQ is the triangular inverse with nonzero diagonal
1-omega^p on Q. N is only defined on the resonant range shifted upward
by three degrees. Define the accepted common joint change (fact
11da2d95328e9c19)

    C0=kappa^3(b-1)/8-20eta zeta a,
    u(theta)=-C0/6-2epsilon(6b-r^2)cos(r theta)
                              /[kappa eta zeta(9b-r^2)],
    v(theta)=2epsilon r sin(r theta)/[kappa eta zeta(9b-r^2)],
    phi(theta,z)=(theta+v(theta)z^3,z+u(theta)z^4),
    T h=h composed with phi, T_P=T restricted to P,
    E'=TET^(-1), U'=TUT^(-1), H'=THT_P^(-1),
    Gamma'=T_P Gamma T^(-1), Sigma'=T_P Sigma T_P^(-1),
    Dcal=diag(T_p), Dcal-Braw'=N Sigma'.

The slope assumption gives 9b-r^2>0. The last equation defines the strictly
lower differential matrix Braw'. These maps and the canonical columns
are the full maps of accepted facts652aba28e912217b,c3b12ad171482057,
11da2d95328e9c19. The canonical plus-axis column h^(q,sigma) of E has
leading z^q exp(i sigma mu(q)theta)/(2i), and all later independent kernel
coordinates zero. Its primed version is h'^(q,sigma)=T h^(q,sigma).
All canonical columns have degree-d frequency support
|ell-sigma mu(q)|<=r floor((d-q)/3). In the complete solution space BOTH
kernel coordinates at every later admissible degree remain independent
inputs.

For a Fourier series F, define ||F||_tau=sum_ell |Fhat(ell)|exp(tau|ell|),
tau>=0. For an axis series h=sum h_d z^d put
||h||_(rho,tau)=sum rho^d||h_d||_tau. For a scalar series in two transverse
variables use the sum of absolute coefficients times rho^(total degree).

Then the following is one proposition about the exact reduced system.

1. **All-gap differential right reduction with the full forcing.**
For W=sum_(m=0)^M w_m(theta)partial_theta^m define

    Rem_p W=sum_j(-mu(p)^2)^j w_(2j)
              +[sum_j(-mu(p)^2)^j w_(2j+1)]partial_theta,
    Quo_p W=kappa^(-2)sum_(m>=2)w_m
              sum_(j=0)^(floor(m/2)-1)
                    (-mu(p)^2)^j partial_theta^(m-2-2j).

At each finite cutoff and in decreasing p<d, all indices divisible by3,
define, with products meaning ordered differential composition,

    W_(d,p)=Braw'_(d,p)+sum_(p<s<d)Z'_(d,s)R'_(s,p),
    Z'_(d,p)=Quo_p W_(d,p), R'_(d,p)=Rem_p W_(d,p).

Then Dcal-Braw'=(I-Z')(Dcal-R'). R' is the unique strictly lower
matrix with angular order at most1 in every entry that occurs with a
unit lower differential left factor and diagonal Dcal. Thus it is
unchanged if the complete residual and its forcing are multiplied on
the left by any unit lower differential matrix. A state change still
has to be conjugated and right-reduced. Every derivative of every
lower coefficient in the displayed ordered products is retained.

For arbitrary complete forcing f' vanishing below n, the equation
E'h'=f' is exactly equivalent to the following conditions. Every
coefficient of Gamma'f' below n+3 vanishes; and, with Pi_shift keeping
resonant degrees at least n+3 and F'=N Pi_shift Gamma'f',

    (Dcal-R')a'=(I-Z')^(-1)F',
    h'=H'a'+U'f', a'=Ph'.

Forcing below n, if initially supplied, must vanish separately.
A normalized final row of degree M requires the unnormalized residual
through M+3. No last compatibility condition or source is dropped.

For an origin let d_j=q+3j, e_(q,sigma) have sole degree-q coefficient
exp(i sigma mu(q)theta)/(2i), and let
K_red'_(j,i)=T_(d_j)^(-1)R'_(d_j,d_i), j>i, only on its cone.
Define K_raw' with Braw' in place of R'. Then

    h'^(q,sigma)=H'(I-K_red')^(-1)e_(q,sigma)
               =H'(I-K_raw')^(-1)e_(q,sigma).

The inverse is never taken at an origin or on a later actual kernel.

2. **A cubic obstruction in the ACTUAL right-reduced rows.**
In the subfamily a=0, alpha=2pi/3, retain arbitrary fixed k,kappa>0,
b,r,n,delta satisfying the preceding existing-origin and slope hypotheses,
and set a2=-kappa^3 zeta b/8. At epsilon=0 the entries are scalar and

    R'_(p+9,p)=-9 kappa^11 b^3(b-1)p^3/64+O_(k,kappa,b)(p^2),
    R'_(p+3,p)=kappa^5 p b[12pb+20b+16+3(k/kappa)^2]/[8(p+3)]>0

as p tends to infinity through positive multiples of3.
An existing origin implies b!=1. The fixed-frequency cubic coefficient
therefore contradicts any all-gap estimate

    ||R'_(p+3h,p)F||_tau <= C A^h(p+1)^2 ||F||_tau

with fixed C,A for every h>=1 and every input F in the corresponding
origin cone. One may hold F=exp(i sigma mu(q)theta) fixed at ANY existing
origin and let p=q+3i increase. No new periodic origin is asserted.

More generally, at every fixed set of these parameters the same-frequency
gap9 coefficient is a rational function of p of the form
A0(p)+epsilon^2 A2(p), independent of the input frequency. Its Laurent
coefficient of p^3 is
-9 kappa^11 b^3(b-1)/64+epsilon^2 c(k,kappa,b,r)
for some finite real c. Thus for all but at most TWO real epsilon the
quadratic bound fails. Higher powers of p are permitted in this generic
statement. No classification or success assertion is made for the
exceptional epsilon values.

For each such nonexceptional epsilon, including epsilon=0, and each
existing origin of either sign, the absolute sum of reduced path weights
diverges at every positive transverse radius. More precisely, there is a
finite nonzero bridge of gap3, zero-frequency-shift edges from q to some
p0=q+3i0, followed by repeated zero-shift gap9 edges, whose absolute weight
after j gap9 steps is at least c0 c1^j j!, with c0,c1>0 depending on
the fixed data and origin. A path is the product of the corresponding
Fourier coefficients of T_d^(-1)R'_(d,p). All other paths remain in the
system. This is NOT divergence of a signed canonical column: it takes
absolute values before summing paths with the same endpoint.

3. **The finite complete-column cancellation and the exact scalar log.**
In the same subfamily with epsilon=0 put Z=kappa z,W=kappa w,
K=(k/kappa)^2, G(Z,W)=(1-(Z+W)/2)^(-2), and
u0=-(b-1)/48. Normalize the leading coefficient of one scalar plus-axis
column to Z^p. For symbolic p with the angular eigenvalue substituted
as -b(p+1)(p+2), let the complete primed scalar axis after
Z->Z+u0 Z^4 be Z^p(1+sum_(s>=1)c_s(p)Z^s).
This is an algebraic coefficient calculation; at an existing origin
p=q it is the actual normalized canonical column. Both nonresonant
characters are included. For arbitrary fixed K>0 its coefficients obey

    c1=c2=0, c3=b/4+O(1/p), c4=(b/8)p+O(1),
    c5=-b(b-1)p/16+O(1),
    c6=-(108b^3+11b^2-382b+5)p/9216+O(1),
    c7=b(15b^2-43b+7)p/384+O(1),
    c8=b^2 p^2/128+O(p), c9=-b^2(b-1)p^2/128+O(p).

Consequently the formal scalar logarithm has
[Z^8]Log(1+sum c_s Z^s)=c8-c3c5-c4^2/2=O(p) and
[Z^9]Log(1+sum c_s Z^s)=c9-c3c6-c4c5+c3^3/3=O(p).
The degree4 and5 terms belong to the two different nonresonant
characters; their product is part of this complete calculation.

For each EXISTING q and either sign, rescale the entire original column
by kappa^q, use Z=kappa z,W=kappa w, and remove the factor
exp(i sigma mu(q)theta)/(2i). Call the resulting dimensionless UNPRIMED
plus axis h_q(Z)=Z^q+... . Let lambda_hat_q=-b(q+1)(q+2) and define

    I0 B=(1/4) integral_0^Z ds integral_0^W dt B(s,t),
    Y_q=sum_(j>=0)[-I0(K+lambda_hat_q G)]^j h_q(Z),
    chi_q=q^(-1)Log(Y_q/Z^q).

The logarithm is the formal series Log(1+B)=sum_(j>=1)(-1)^(j+1)B^j/j
for a positive-degree B. The quotient is a formal unit and chi_q(0,W)=0.
The ENTIRE dimensionless canonical field is exactly

    exp(i sigma mu(q)theta)/(2i)
       [Z^q exp(q chi_q(Z,W))-W^q exp(q chi_q(W,Z))].

With t now the dimensionless wall parameter, set
a20=-zeta b/8,
Z(t)=e^(2pi i/3)t(1+i a20 t^3),
W(t)=e^(-2pi i/3)t(1-i a20 t^3).
The exact finite-q PDE and full second-wall identity are

    4(1+Z chi_Z)chi_W-bZG
      +(4Z/q)chi_ZW-(3b/q)ZG+(Z/q^2)(K-2bG)=0,
    Log[(1+i a20 t^3)/(1-i a20 t^3)]
       +chi_q(Z(t),W(t))-chi_q(W(t),Z(t))=0.

No finite-q term is omitted. In particular
[ZW]chi_q=[b(q+1)(q+2)-K]/[4q(q+1)].
This log organization is formal and asserts no common analytic
zero-free branch, q-independent phase, or convergence.

4. **The exact analytic target remains conditional.**
If fixed R>0,M<infinity bound the COMPLETE scalar axis logs
||chi_q(Z,0)||_R<=M uniformly over all existing q, then
||h_q||_R<=R^q exp(qM). This alone, using the accepted first-wall and
inverse-coordinate estimates, implies the complete canonical bound

    sum_(d=q)^Mcut s0^d
       ||[H'(I-K_red')^(-1)e_(q,sigma)]_d||_(tau')
         <= C R0^q exp(tau mu(q))

for suitable fixed s0,R0>0, tau>=tau'>=0, C<infinity, uniformly in q,
both signs and every finite cutoff Mcut, in this scalar subfamily.
A separate bulk-log bound is unnecessary. The uniform axis-log premise
is sufficient, not asserted necessary and NOT proved here. In the full
cosine model the same displayed complete signed-column norm is still
the unresolved target; all paths must be summed BEFORE its norms.
The full forcing uses assertion1, not a homogeneous source deletion.

This proposition is confined to the stated exact circular model. It
constructs no scattering field, obstacle pair, new origin, frequency,
radius, donor or physical incident wave. It proves neither convergence
nor divergence of an individual canonical column and no general
N/X/CB/SC uniqueness theorem.
. Proof:
# Whole proof of the complete right-reduction proposition

This submission has only the three predecessors
652aba28e912217b, c3b12ad171482057, 11da2d95328e9c19.
All new claims in this proof are proved internally as parts of this ONE
proposition. There is no external theorem dependency.

The following complete original manuscript is preserved byte for byte.
Its author-status and round-allocation sentences describe the historical
round19 source, before this newly authorized whole round20 submission.
They are not an assertion about the verdict of the current submission.
Section12 is the fixed-k refinement of every scalar conclusion originally
displayed at k=kappa=1 in sections3--8 and11. It is part of the proof,
not optional advice. The exact fixed-K data and its finite algorithm are
included below; neither a program exit status nor a boolean check is
used as a mathematical premise.

BEGIN COMPLETE ORIGINAL MATHEMATICAL MANUSCRIPT

# All-gap right reduction: a new cubic obstruction and the complete-column remainder

Author max2, controlled round19, stage20261011T164627Z.
NEW MATHEMATICS BELOW IS AN AUTHOR PROOF ATTEMPT, UNVERIFIED.
The only round19 native submission was the unchanged whole round18 candidate.
It is now accepted as fact11da2d95328e9c19. No result in this file was
included in that payload, and no second submission is authorized.

Accepted mathematical inputs: facts652aba28e912217b,
c3b12ad171482057 and11da2d95328e9c19. All supporting claims below
are internal to this one manuscript; they are not new graph predecessors.

## 1. The full system and the actual closure question

Use all hypotheses and definitions of fact11da2d95328e9c19: the exact
circular two-wall Helmholtz model with k,kappa>0,
alpha in{pi/3,2pi/3}, eta=cos(3alpha), zeta=sin(alpha),
a,a2,epsilon real, g(theta)=epsilon cos(r theta), integer r>=1,
D=a2-eta a<0, b=-8D/(kappa^3 zeta)>0,
mu(p)^2=1/4+b(p+1)(p+2), lambda_p=-kappa^2b(p+1)(p+2),
T_p=kappa^2(partial_theta^2+mu(p)^2).
An existing q in3N with mu(q) a positive integer is retained, together
with both signs and every later independent periodic kernel. The common
strict slope mu'(x)>=r/3+delta holds for x>=n, delta>0, and q>=n.

Let E,S,P,Q,U,H,Gamma,Sigma,N,Tphi and the exact primed conjugates be
those in the accepted fact. In particular E contains the complete
wall substitution and the entire Jwall, not just its geometric part.
Work in the coefficient space of degrees at least n; any forcing below n
must separately vanish. For arbitrary remaining complete forcing f',
retain every coefficient of Gamma'f'
below degree n+3 as a separate compatibility condition: it must vanish
because Sigma' raises the lowest resonant degree n by three. Let Pi_shift
retain resonant degrees at least n+3. Apply N only to that shifted range.
With those bottom conditions retained, the exact normalized system is

  h'=H'a'+U'f',
  (Dcal-Braw')a'=F', Dcal=diag(T_p), F'=N Pi_shift Gamma'f',
  E'=Tphi E Tphi^(-1),  h'=Tphi h.                         (1)

Here Braw' is the accepted Bscr', and the normalized last row needs
the unnormalized residual three degrees higher. The residual conjugacy
is (N T_P N^(-1))(Dcal-Braw)T_P^(-1), not T_P on the left.

Write, at any finite cutoff,

  Dcal-Braw'=(I-Z')(Dcal-R'),      R'=Bred'.                (2)

Every entry R'_(d,p), d>p in3N, has angular differential order at most1.
For a general source with these bottom conditions retained, the reduced
equation and reconstruction are

  (Dcal-R')a'=(I-Z')^(-1)F',
  h'=H'a'+U'f'.                                          (3)

Thus Z' is not discarded, and neither nonresonant character disappears.
For a canonical zero-source column, define K_red'_(j,i)=
T_(q+3j)^(-1)R'_(q+3j,q+3i) on the accepted origin cone, j>i. Then

  h'^(q,sigma)=H'(I-K_red')^(-1)e_(q,sigma)
             =H'(I-K_raw')^(-1)e_(q,sigma).               (4)

All sums in these identities are coefficientwise finite. Equation(4)
does not assert that either factor is bounded on arbitrary analytic data.

The tested sufficient strategy was an ALL-GAP bound
||R'_(p+3h,p)||<=C A^h(p+1)^2 on the complete cones, supplemented
by a genuine estimate of the full h' in(4). Sections4--8 show that
the row bound itself fails in an allowed exact subcase, and generically
in epsilon in the stated subfamily. This is a reduced-row obstruction,
distinct from the already accepted raw-row obstruction.

## 2. The exact noncommutative recursion, at every gap

Put Dtheta=partial_theta. For a finite angular differential operator
W=sum_(m=0)^M w_m(theta)Dtheta^m in left-coefficient form, let

  Rem_p W = sum_j(-mu(p)^2)^j w_(2j)
          +[sum_j(-mu(p)^2)^j w_(2j+1)]Dtheta,           (5)

where absent indices have coefficient zero. Its right quotient is

  Quo_p W =kappa^(-2)sum_(m>=2)w_m
             sum_(j=0)^(floor(m/2)-1)
                 (-mu(p)^2)^j Dtheta^(m-2-2j).           (6)

These finite formulas give W=(Quo_p W)T_p+Rem_p W. Their use involves
no angular inverse and no assumption that a later amplitude solves
T_p a_p=0.

For each row d, in DECREASING order of p<d, define

  W_(d,p)=Braw'_(d,p)+sum_(p<r<d)Z'_(d,r)R'_(r,p),
  Z'_(d,p)=Quo_p W_(d,p),  R'_(d,p)=Rem_p W_(d,p).       (7)

This is the exact all-gap closure recursion. Multiplication in(7)
is operator composition, not scalar multiplication. In particular,

  Dtheta^m(c+d Dtheta)
     =sum_(nu=0)^m binom(m,nu)
           [c^(nu)Dtheta^(m-nu)+d^(nu)Dtheta^(m-nu+1)]. (8)

Thus all derivatives of all previous rows occur, including derivatives
of g and of the coordinate coefficients. Equations(5)--(8) retain them.

To verify(2), the (d,p) entry of its right side is
-R'_(d,p)-Z'_(d,p)T_p+sum_(p<r<d)Z'_(d,r)R'_(r,p).
By(7) it equals -Braw'_(d,p). Diagonal entries are T_p.
Strict triangularity makes (I-Z')^(-1) a finite sum at each cutoff,
which proves the full forcing statement(3).

There is a useful uniqueness statement. If two unit lower differential
matrices times two systems with the same diagonal T_p and remainders
of order<=1 give the same operator, compare the first differing
off-diagonal gap. Its equality says that a differential operator of
order<=1 is Q T_p. If Q is nonzero, its top angular derivative times
the nonzero scalar kappa^2 has order ord(Q)+2>=2, a contradiction.
The gap induction therefore proves equality of the two remainder
systems. Consequently multiplying the ENTIRE normalized residual and
its forcing by any unit lower differential matrix does not change R'.

A state change T_P does change R'. It can be computed, without any
loss of source information, by applying(5)--(8) to
T_P(Dcal-R)T_P^(-1): the other left factors are unit lower and have
just been shown irrelevant to the unique right normal form. They
remain necessary when reconstructing a nonzero source by(3).

This also explains the permissible use of the original linear wall
parameter in the calculation below. If E_t=W E_z with W a tangent-
to-identity output substitution, and their Schur maps use the SAME
resonant state P h, then their Schur residuals differ by a unit lower
left factor. Indeed E_z H_z=P Sigma_z, and

  H_t=H_z-U_t W P Sigma_z,
  Sigma_t=Gamma_t W P Sigma_z.                           (9)

The factor Gamma_t W P has identity diagonal on P; after normalization
the factor is N(Gamma_t W P)N^(-1), again unit lower. This proof
retains the full U_t source correction, rather than identifying
off-shell nonresonant states. Uniqueness of the right normal form
then permits the alternative exact extraction.

## 3. Scope of the scalar test

Specialize ONLY for this test to

  k=kappa=1, alpha=2pi/3, eta=1, zeta=sqrt(3)/2,
  a=0, a2=-zeta b/8, epsilon=0, b>0.                    (10)

The same r,n,delta and all existing admissible origins are retained.
No root, physical field, radius or new mode is selected or searched.
The question is whether the proposed row law can be a theorem for the
whole model class. A necessary subcase is(10).

Write L as a commuting indeterminate xi. Set lambda_p=-b(p+1)(p+2).
Every coefficient is theta independent. The actual joint map becomes

  phi(theta,z)=(theta,z+u z^4),  u=-(b-1)/48.           (11)

Since the first wall is straight, the entire first-wall solution is
antisymmetric in z,w. Its pure part at EVERY degree is A_d H_d,
H_d=(z^d-w^d)/(2i); no cosine coefficient occurs. Therefore its
resonant plus trace is exactly A_p/(2i) for every p. Both angular
signs give the same scalar system, and right reduction has scalar
remainders R_h(p), independent of xi.

The unique right-reduced matrix in these amplitude coordinates is
the same as the Schur right normal form, by(9) and the uniqueness
argument. Thus this calculation is for the ACTUAL R', not for a
clean origin substituted into a later inhomogeneous row.

## 4. Finite exact coefficient prescription for the first superquadratic row

Here is a written finite coefficient identity that fixes every
contribution through the row p+9, including the required wall degree
p+12. It is also a reproducible proof prescription for the scalar
formula below; the machine output is supplementary evidence only.

For a base P=p+t, where t is an integer between0 and12, let
V_s(P;xi) be the coefficient of excess degree s in the full first-wall
solution with pure input H_P. Represent it in the antisymmetric pairs

  (z^(P+a)w^e-z^e w^(P+a))/(2i),   a+e=s,

and write its pair coefficient v_(s;a,e)(P;xi). Set v_(0;0,0)=1,
V_1=0, and coefficients with invalid indices equal zero. Positive-excess
pure coefficients v_(s;a,0) are zero. For s=2,...,12-t and e>=1 use

  v_(s;a,e)=
   -1/[4(P+a)e] sum_(h=0)^(s-2)
      sum_(j=0)^h binom(h,j) Q_h(xi)
             v_(s-2-h; a-j-1,e-h+j-1),                 (12)

where Q_0=1+xi and Q_h=(h+1)xi/2^h for h>=1.
This is exactly the accepted canonical transverse inverse applied
to k^2+(1-(z+w)/2)^(-2)L, with no series omitted.

For j>=0 put

  A_j(P,a,e)=sum_(v=0)^j(-1)^(j-v)binom(P+a,v)binom(e,j-v),
  s_c=sin(2pi c/3)/zeta in{0,1,-1},
  c_c=cos(2pi c/3) in{1,-1/2}.

The coefficient of the wall trace, divided by zeta, at excess
degree s from pure input P=p+t is

  W_(t+s,t)(xi)=sum_(j=0)^floor(s/3)
                    sum_(a+e=s-3j) v_(s-3j;a,e)(P;xi)
                         A_j(P,a,e) M_j(t+a-e),        (13)

where

  M_(2j)(c)=(-1)^j(-b/8)^(2j)(3/4)^j s_c,
  M_(2j+1)(c)=(-1)^j(-b/8)^(2j+1)(3/4)^j c_c.         (14)

To check(13), substitute z=e^(2pi i/3)t(1+i a2 t^3),
w=e^(-2pi i/3)t(1-i a2 t^3) into each antisymmetric pair. Expand
the two units by the binomial theorem. Since p is a multiple of3,
exp(2pi i p/3)=1. Even j selects the sine difference; odd j selects
the cosine sum. Using a2=-zeta b/8 and zeta^2=3/4 gives(14).

Eliminate BOTH nonresonant characters by

  H_(3i,i)=1 and other resonant H entries zero,
  H_(t,i)=-s_t^(-1)sum_(v<t)W_(t,v)H_(v,i),   3 does not divide t.
                                                               (15)

Let kappa_p=p/[8(p+1)(p+2)] denote K_p/zeta in this scalar paragraph.
At resonant row d=p+3j, its complete raw older coefficient is

  Braw_(p+3j,p+3i)(xi)
    =kappa_(p+3j)^(-1)
       sum_(v=3i)^(3j+2)W_(3j+3,v)(xi)H_(v,i)(xi), i<j.
                                                               (16)

The diagonal is the NEGATIVE of this trace divided by kappa_p and
equals xi-lambda_p. This sign follows because the original residual
is required wall value minus actual wall value. It is also checked
directly from(12)--(16) at every one of the four diagonal rows.
For j=1,2,3 apply the scalar specialization of(7): polynomial division
by xi-lambda_(p+3i). This completes the exact finite definition.

The first two reduced scalar rows obtained from(12)--(16) agree with
the accepted first and second rows of652aba:

  R_1(p)=p b[(b-1)p^2+(18b-6)p+29b+10]/[8(p+3)],
  R_2(p)=-b^2(18b^2+b-62)p^2/128+O(p).                 (17)

For the THIRD row the exact rational identity is

  R_3(p)=N(p,b)/[1024 product_(j=1)^9(p+j)],            (18)

where N=sum_(j=1)^12 n_j(b)p^j and the complete coefficient table is

 j | n_j(b)
---|---
12 | -144b^4+144b^3
11 | 308b^5-6615b^4+5523b^3+108b^2
10 | 9522b^5-123273b^4+87750b^3+4923b^2
9 | 129170b^5-1267832b^4+737860b^3+100263b^2+36b
8 | 1013940b^5-7958736b^4+3147903b^3+1176363b^2+1296b
7 | 5117048b^5-31129999b^4+2105783b^3+8490726b^2+13266b
6 | 17432442b^5-72499581b^4-46553220b^3+38796093b^2+9936b
5 | 40790482b^5-80538726b^4-251256258b^3+113722339b^2-353374b
4 | 64867536b^5+25884918b^4-643352409b^3+209388933b^2-934092b
3 | 66934960b^5+186413732b^4-917557108b^3+223380292b^2+1276148b
2 | 40174992b^5+200245392b^4-693348552b^3+116209800b^2+5446008b
1 | 10526464b^5+72078016b^4-214054184b^3+19816864b^2+3597872b

For a smaller check of the cancellations carrying the conclusion,
write Q1(p;xi)=-3p(p+7)xi/[16(p+1)(p+2)(p+3)]+s_p, with
s_p=-p[(b-1)p^2+(18b-6)p+29b+10]/[8(p+3)(p+1)(p+2)].
This is the full first quotient, not a remainder. Let Q2(p;xi)
be the quotient of Braw_2(p;xi)+Q1(p+3;xi)R1(p) by xi-lambda_p.
Then(7) says EXACTLY

  R3(p)=Braw_3(p;lambda_p)
       +Q1(p+6;lambda_p)R2(p)+Q2(p+3;lambda_p)R1(p).    (19)

The contributions of the three terms to powers >=3 are:

 term | p^5 | p^4 | p^3
---|---|---|---
Braw_3(p;lambda_p) | b^4(b-1)/3072 | b^3(25b-9)/4096 | b^2(84b^3-901b^2+250b-12)/6144
Q1(p+6;lambda_p)R2(p) | 0 | 0 | -3b^3(18b^2+b-62)/2048
Q2(p+3;lambda_p)R1(p) | -b^4(b-1)/3072 | -b^3(25b-9)/4096 | b^2(39b^3+23b^2+28b+6)/3072

These are finite rational coefficient identities determined by
(12)--(16) and ordinary synthetic division
q_(m-1)=a_m, q_(j-1)=a_j+lambda_p q_j,
remainder=a_0+lambda_p q_0 for sum a_j xi^j.
Multiplication by the denominators reduces them to polynomial
identities. Their sum has p^3 coefficient
[ -864b^4+864b^3 ]/6144. This supplies the particular cancellation
check missing if one merely evaluated a clean raw column. The
p^5 and p^4 contributions are retained and cancel only after
BOTH complete earlier-quotient terms are included. Equivalently,
(18) has leading numerator -144b^3(b-1)p^12. Therefore

             R3(p)=-9b^3(b-1)p^3/64+O(p^2).           (20)

## 5. Why the actual analytic normalization does not remove this term

In the scalar test the state substitution T_P has exact entries
t_j(p)=binom(p,j)u^j from p to p+3j. Its inverse has entries

  tbar_j(p)=p/(p+3j) binom(p+4j-1,j)(-u)^j.

The reduced system is already scalar in theta. Thus conjugating it
introduces no positive angular differential orders to be reduced.
Put M=diag(lambda_p)+R. The new right normal form is
Dcal-R'=L I-T_P M T_P^(-1).

The contribution of R2 to R3'-R3 is

  u[(p+6)R2(p)-p R2(p+3)],

which is O(p^2), because R2 is a rational function with expansion
c2 p^2+c1 p+O(1). The contribution of R1 is

  (u^2/2)[(p+3)(p+2)R1(p)
          -2p(p+6)R1(p+3)+p(p+7)R1(p+6)],             (21)

also O(p^2). Substitute R1=c2 p^2+c1 p+c0+O(1/p):
the p^4 and p^3 coefficients cancel; the shifted remainder terms
give at most O(p).

For the diagonal, let D_z=z partial_z, w=u z^3 and
a_z=(1+w)/(1+4w). Since T_P D_z T_P^(-1)=a_z D_z,
conjugating lambda(D_z)=-b(D_z^2+3D_z+2) gives at gap9 exactly

                  b u^3(168p^2+900p),                (22)

because [w^3]a_z^2=-168 and [w^3](a_z D_z a_z+3a_z)=-900.
This term is again quadratic. Equations(20)--(22) prove

        R'_(p+9,p)=-9b^3(b-1)p^3/64+O(p^2).          (23)

The first row, including its lower terms, is

  R'_(p+3,p)=p b(12pb+20b+19)/[8(p+3)]>0.             (24)

Its O(p) bound agrees with accepted11da2. The second row remains
quadratic, with leading coefficient
-b(108b^3+11b^2-382b+5)/768. Thus the positive first-row result and
the present cubic third row are consistent statements about the
same fully reduced system.

If an actual origin exists, b cannot equal1: at b=1,
mu(q)=q+3/2 is not an integer for any integer q. Since b>0, the
coefficient in(23) is nonzero under all the hypotheses of(10).
Consequently no fixed C,A can give C A^h(p+1)^2 for EVERY h,p,
even in this allowed exact subfamily: h=3 and p->infinity already
contradict it. The test frequency may remain either frequency
of ANY one existing origin. No infinite set of origins is used.

## 6. This is an obstruction to a genuinely reachable absolute path sum

Fix one existing(q,sigma), set ell=sigma mu(q), and use the exact
canonical reduced recurrence from(4) in the scalar case(10).
The first-neighbor zero-shift coefficient(24) never vanishes and
every relevant T_(q+3j)(ell) is positive. Hence finitely many such
edges give a nonzero bridge from q to p0=q+3i0 as large as needed.

By(23), for p>=p0 we have |R'_(p+9,p)|>=c p^3 for some c>0.
At the unchanged frequency ell,

  0<T_(p+9)(ell)
    =b[(p+10)(p+11)-(q+1)(q+2)]<=C_b p^2

for p>=max(p0,3). Along p_j=p0+9j the absolute weight of a
gap9 edge is therefore >=c1 p_j. The path consisting of the
nonzero finite bridge followed by j such edges has absolute
weight at least c2 c3^j j!. For every rho>0 its radius-weighted
terms contain the factor (c3 rho^9)^j j!, which is unbounded.

Therefore the positive majorant obtained by summing absolute
weights of the COMPLETE reduced path family diverges at every
positive radius for that existing origin. Both angular signs work.
All later actual zero modes remain outside its constant-frequency
path by the accepted strict slope; none is inverted or removed.

This is NOT a lower bound for the signed canonical coefficient:
other paths reaching the same coefficient have not been summed
in this lower bound. It does not establish divergence of the
actual column in(4), and it does not address any physical pair.

## 7. Generic nonzero cosine coefficients: an exact degree/parity extension

Keep k=kappa=1, alpha=2pi/3, a=0, b,r,n,delta and the SAME admissible
origin set fixed, but now let epsilon be arbitrary real. The complete
row R'_(p+3h,p), computed by(5)--(8), has coefficients polynomial
in epsilon of degree at most h. This follows as a graded statement:

* An unnormalized Schur coefficient of gap3s contains at most s-1
  factors of epsilon. Each original g factor costs at least4
  transverse degrees; pure quartic terms cost multiples of3.
  The diagonal s=1 is independent of epsilon.
* A degree3j coefficient of Tphi or its inverse has epsilon degree
  at most j. The inverse recurrence has the same additive grading.
  Thus the conjugated normalized raw row of gap3h has epsilon degree
  at most h.
* Quotient/remainder formulas(5)--(6) do not change epsilon degree.
  The products in(7) add gaps and degrees, preserving this bound.

Every epsilon factor carries exactly one angular Fourier step
+r or-r, including the u and v contributions and all differentiated
coefficients. Thus the zero Fourier coefficient for h=3 is an EVEN
polynomial of degree at most2 in epsilon.

Moreover the full system commutes with theta->-theta:
g and u are even, v is odd, and L commutes with this reflection.
The analytic substitution, Schur maps and unique right normal form
inherit this symmetry. Writing R'=a(theta)+b1(theta)Dtheta, it
forces a to be even and b1 to be odd. Hence the zero Fourier
coefficient of b1 is zero. The same-frequency coefficient of the
third reduced row is a scalar rational function of p, independent
of the input ell, of the form

                 A0(p)+epsilon^2 A2(p).               (25)

Its coefficients are rational in p because all finite transverse
integrations, gind normalizations and right divisions have that
property; their denominators are independent of epsilon.
The Laurent coefficient of p^3 at infinity in(25) is

       -9b^3(b-1)/64 + epsilon^2 c2(b,r),              (26)

where c2(b,r) is a well-defined finite real number. Its explicit
value is not needed for the argument. The possible denominators
9b-r^2 in phi are nonzero by the strict slope. Since b!=1 for the
fixed existing origin, (26) can vanish for at most TWO real values
of epsilon.

It follows that, for all but at most two real epsilon in this
subfamily, the actual same-frequency third reduced row grows with
a power >=3 of p. A nonzero p^3 Laurent coefficient guarantees a
polynomial part of degree at least3, even if higher powers occur.
This refutes the quadratic all-gap envelope for these models too.

The zero-shift first-row bridge(24) is unchanged by epsilon.
The same-frequency gap9 path from section6 therefore still gives
a factorial absolute-path lower bound for all these nonexceptional
epsilon. Nonzero shifted paths and both nonresonant characters
remain in the full system; they are not deleted from the signed
column. The at-most-two exceptional values are NOT investigated,
and are NOT asserted to satisfy any analytic bound. No change of
b, no resonance search and no new physical mode is involved.

## 8. Why the signed full-column route remains credible

A separate compatible-column check exposes where cancellation may
occur. In the scalar case(10), for a symbolic input degree p
satisfying L=lambda_p, compute the ENTIRE canonical column from the
full equations(12)--(16), including the nonresonant pure coefficients.
This is a local algebraic test of the row identities, not a claim
of a new periodic origin at arbitrary p.

Write h'=z^p F/(2i) [1+sum_(s>=1)c_s(p)z^s],
where F has either angular sign when p is an existing origin.
The exact finite recurrence yields the following asymptotic terms:

 s | c_s(p)
---|---
1,2 | 0
3 | b/4+O(1/p)
4 | (b/8)p+O(1)
5 | -b(b-1)p/16+O(1)
6 | -(108b^3+11b^2-382b+5)p/9216+O(1)
7 | b(15b^2-43b+7)p/384+O(1)
8 | b^2 p^2/128+O(p)
9 | -b^2(b-1)p^2/128+O(p)

For an independent finite check, obtain nonresonant c_d directly
from the wall row at degree p+d. At a resonant d>0 use the row at
p+d+3, first computing its degree d+1 nonresonant coefficient;
that coefficient is independent of the degree d amplitude because
the gap1 wall entry vanishes. No later clean-origin approximation
is made. Before phi, the resulting amplitudes satisfy exactly

  R3(p)=(lambda_p-lambda_(p+9))A9
                  -R1(p+6)A6-R2(p+3)A3,

which reproduces(18). Thus the cubic reduced row has also been
checked by full compatible reconstruction, without polynomial
right division.

Put f4=b/8 and f5=-b(b-1)/16. The leading terms at degrees8 and9
are precisely (f4^2/2)p^2 and f4 f5 p^2. In the FORMAL SCALAR
logarithm of this one complete column they cancel:

  [z^8]log(1+sum c_s z^s)=c8-c3c5-c4^2/2=O(p),
  [z^9]log(1+sum c_s z^s)=c9-c3c6-c4c5+c3^3/3=O(p).    (27)

Both nonresonant residues are indispensable in the second identity:
degrees4 and5 sum to the resonant degree9. Omitting their product
leaves exactly the apparently excessive p^2 coefficient associated
with(23). This provides a concrete reason NOT to infer a signed-
column obstruction from the reduced positive-path obstruction.

Equation(27) is only a finite compatible diagnostic. It does not
prove an analytic phase, a two-branch representation, a convergent
operator logarithm, or an all-gap O(p) bound for these scalar log
coefficients. The full theta-dependent problem also requires
noncommuting derivatives and all mixed J words. No such theorem
has been assumed.

## 9. Exact current frontier

The proposed quadratic all-gap RIGHT-reduced-row strategy is refuted
by the author calculation above in the specified subfamily, generically
including nonzero epsilon. The previously accepted raw-row obstruction
alone did not give this conclusion. The full signed criterion remains

  sum_(d=q)^N s0^d ||[H'(I-K_red')^(-1)e_(q,sigma)]_d||_(tau')
             <=C R^q exp(tau mu(q)),                    (28)

uniformly over all EXISTING origins, both signs and every cutoff.
Once(28) holds, accepted11da2 and652aba already pay Tphi^(-1),
the entire first-wall S, both original pure axes, inverse transverse
coordinates and the physical factor. No further synthesis theorem
is inserted after(28).

Worth continuing: YES for a direct complete signed-column organization
that retains both nonresonant characters; NO for the tested universal
quadratic reduced-row envelope or an unsigned path estimate. The
concrete next question is a genuinely uniform all-gap analogue of(27)
with the actual complete field and transformed source retained, not
another isolated coefficient or an assertion that a formal log converges.

The current native turn is already used. All new claims in this
manuscript remain author-unverified pending a later explicit main decision.

## 10. Computation and literature ledger

One framed symbolic test was performed via pharos compute DEFAULT,
script computation/max2_round19_scalar_closure.py. The first invocation
failed before doing mathematics because FracField.convert is not an API.
After replacing it with ground_new, the full h=3 calculation completed;
a third DEFAULT invocation added the independent canonical-column
reconstruction and the full quotient cancellation audit. Both successful
runs took about two seconds. There was no parameter sweep and no
numerical evidence used as proof. The final JSON contains exact rational
functions and both independent checks. This is a test of a quantified
operator claim, not a physical counterexample construction.

Section12 subsequently records a fourth DEFAULT invocation of the SAME
test with K=(k/kappa)^2 symbolic, to resolve the fixed-wavenumber scope.

The focused literature check read Costabel--Dauge--Nicaise,
Analytic Regularity for Linear Elliptic Systems in Polygons and Polyhedra,
arXiv1002.1772v3, latest28Oct2011, author-hosted primary PDF:
https://dauge.pages.math.cnrs.fr/publis/CoDaNi_2011_analytic.pdf.
Definition3.1,Theorem3.2 with its full dyadic proof, definitions4.6/4.8,
Theorem4.4 with its proof, and sections8.1--8.3 were read, with the
introduction. Their starting hypothesis is an existing solution in a
weighted Sobolev space; their analytic seminorms carry powers of the
distance to the corner and admit singular terms. This supplies neither
existence of our formal column nor its unweighted Taylor radius with
uniform origin constants. The paper is an applicability check, not a
premise of any assertion here or of the accepted round18 payload.

## 11. An exact all-order full-branch logarithmic equation in the scalar subcase

This is a direct compatible-column reorganization, not an assumed
two-branch WKB representation. It applies to the SAME scalar subcase
(10), for each existing q and either sigma. No independent new origin
is asserted.

Remove the scalar angular factor F=exp(i sigma mu(q)theta)/(2i).
Write the unprimed canonical plus-axis series as F h_q(z), with
h_q(z)=z^q+... . Let

  G(z,w)=(1-(z+w)/2)^(-2),
  I0 B=(1/4)int_0^z ds int_0^w dt B(s,t),
  Y_q=sum_(j>=0)[-I0(1+lambda_q G)]^j h_q(z).           (29)

Every coefficient is a finite sum. Direct differentiation verifies

  4(Y_q)_(zw)+(1+lambda_q G)Y_q=0,
  Y_q(z,0)=h_q(z),    Y_q(0,w)=0.                      (30)

The coefficientwise uniqueness follows because a zero Goursat
solution must satisfy Y=-I0(1+lambda_q G)Y and the right side
raises total degree by2. Since G is symmetric in z,w,

  V^(q,sigma)(theta,z,w)
       =F [Y_q(z,w)-Y_q(w,z)]                          (31)

has the full PDE, the exact first wall z=w, and the prescribed
plus axis. By accepted first-wall uniqueness it is the entire
canonical field, including all mixed coefficients. The second
wall of the original canonical field says exactly
Y_q(z(t),w(t))=Y_q(w(t),z(t)).

Each term in(29) is divisible by z^q, since I0 increases both
nonnegative exponents. Its quotient has constant term1. Define
the formal scalar logarithm

  chi_q(z,w)=(1/q)Log(Y_q(z,w)/z^q),     chi_q(0,w)=0.   (32)

Log here is the coefficientwise finite scalar series
Log(1+B)=sum_(j>=1)(-1)^(j+1)B^j/j for B of positive degree.
It is not an operator logarithm or a convergence assertion.
Thus (31) is exactly

  V^(q,sigma)=F [
      z^q exp(q chi_q(z,w))-w^q exp(q chi_q(w,z))].      (33)

Formula(33) was derived from the complete Goursat recurrence; no
q-independent phase or analytic amplitude has been assumed.

Substitute Y_q=z^q exp(q chi_q) into(30), using
lambda_q=-b(q+1)(q+2). Multiplying the result by z/q^2 gives the
EXACT nonlinear equation

  4(1+z(chi_q)_z)(chi_q)_w -b zG
    +(4z/q)(chi_q)_(zw) -(3b/q)zG
    +(z/q^2)(1-2bG)=0.                                (34)

Every k^2, curvature and finite-q term is retained. In particular,
the coefficient of zw in chi_q is exactly

  [b(q+1)(q+2)-1]/[4q(q+1)],

which tends to b/4 and agrees with the full PDE's eikonal test.
Deleting the last three terms of(34) gives a necessary candidate
large-q eikonal equation only; it is not our equation for a finite
existing origin.

Put a2=-zeta b/8 and
z(t)=exp(2pi i/3)t(1+i a2 t^3),
w(t)=exp(-2pi i/3)t(1-i a2 t^3).
Using q in3N in the second-wall equality from(31), the constant
factor exp(4pi i q/3) is1. The remaining factors have constant
term1, so the injectivity of the formal logarithm on such units gives

  Log[(1+i a2 t^3)/(1-i a2 t^3)]
       +chi_q(z(t),w(t))-chi_q(w(t),z(t))=0.             (35)

The first wall in(33) is identically zero; (35) is the entire
second wall, not a truncated jet condition. Equations(34)--(35)
and the Goursat boundary in(32) therefore present an exact
all-order scalar compatible test. Every nonresonant coefficient
of h_q is inside chi_q(z,0). In particular the degree4/5 product
in(27) cannot be omitted in this organization.

Here is a precise sufficient analytic target. If there exist
rho>0 and M<infinity independent of all EXISTING q such that

                 ||chi_q||_rho <= M,                  (36)

in the two-variable coefficient l1 algebra, then by its
submultiplicativity

  ||Y_q||_rho<=rho^q exp(q M),
  ||V^(q,sigma)||_(rho,tau)
        <=rho^q exp(q M+tau mu(q))                     (37)

for every tau>=0. The factors2 in(31) cancel |1/(2i)|=1/2.
The accepted fixed-loss Tphi map then bounds the COMPLETE h'
columns, so(37) implies criterion(28), including both angular
signs and every finite array of the independent kernel inputs.
The physical multiplier is handled by the already accepted
reconstruction. There is no additional unpaid synthesis after
(36).

Condition(36) is ONLY sufficient; it is not claimed necessary
for the column norm. Uniform zero-free Goursat branches could
be stronger than analytic column convergence. In particular
neither the algebraic definition(32) nor the finite cancellations
in(27) prove (36).

An even smaller sufficient target is a uniform norm of the COMPLETE
axis logarithm f_q(z)=chi_q(z,0): if ||f_q||_R<=M uniformly, then
||h_q||_R<=R^q exp(qM) directly from h_q=z^q exp(q f_q).
This already gives the complete axis norm and accepted S pays the
whole field, with the fixed-loss Tphi map paying the primed column.
No additional bulk logarithm bound is required after this axis bound.
The two-variable presentation(34)--(35) is a way to determine f_q
from the whole PDE and both walls, not a new synthesis obligation.

Two attempted closures stop at specific places. First, treating
(34) as a Cauchy equation in w leaves the entire unknown boundary
function chi_q(z,0); (35), whose linear leading rotation has
resonant degrees in3N, must still determine it with uniform
analytic bounds. Cauchy estimates for chosen analytic data do
not bound this data. Second, dropping the O(1/q) terms and solving
a limiting phase would leave both the finite-q transport and
the complete two-wall condition uncontrolled. For even one
fixed origin those terms are nonzero; no infinite origin set
is assumed. Thus neither attempt closes(36). This is the exact
next analytic question exposed by the complete scalar field,
not a claim that a convenient asymptotic ansatz already solves it.


## 12. The obstruction holds for every fixed k,kappa>0 in this subfamily

The specialization k=kappa=1 above was only a convenient table.
There is no need to select a new frequency. For arbitrary fixed
k,kappa>0 set Z=kappa z, W=kappa w and K=(k/kappa)^2>0.
In these coordinates the scalar PDE is exactly

  4 V_(ZW)+[K+(1-(Z+W)/2)^(-2)(partial_theta^2+1/4)]V=0,

and the second-wall coefficient is -zeta b/8. The actual phi has
the same dimensionless coefficient u=-(b-1)/48. Thus redo the
SAME finite identities(12)--(16), replacing only Q0=1+xi by K+xi.
The first row becomes

  R1(p)=p b[(b-1)p^2+(18b-6)p+29b+7+3K]/[8(p+3)],
  R1'(p)=p b[12pb+20b+16+3K]/[8(p+3)]>0.               (38)

The p5 and p4 entries of the cancellation table(19) are unchanged.
The p3 entry in its first row is now

  b^2(6Kb+84b^3-901b^2+244b-12)/6144,

and that in its third row is now

  b^2(-3Kb+39b^3+23b^2+31b+6)/3072.

The middle entry is unchanged. The K terms CANCEL in their sum.
Hence(20) and(23) hold for EVERY K>0 with the same leading cubic
coefficient; their O(p2) terms can depend on K. These identities
were checked symbolically with K an indeterminate, through the
same complete recurrence and independent full-column recovery,
not by a frequency sweep. This was the fourth DEFAULT compute
invocation, about two seconds, with script
computation/max2_round19_scalar_closure_k2.py.

Returning to the original variables gives

  R'_(p+9,p)=-9 kappa^11 b^3(b-1)p^3/64+O_(k,kappa,b)(p^2),
  R'_(p+3,p)
    =kappa^5 p b[12pb+20b+16+3(k/kappa)^2]/[8(p+3)]>0.  (39)

Indeed normalized amplitudes scale by kappa^(-p), while the
indicial operator gains kappa^2; a gap3h coefficient therefore
gains kappa^(3h+2). The absolute-path argument in section6 now
holds with those fixed k,kappa. The epsilon grading and parity
argument in section7 also applies unchanged, with
epsilon_hat=epsilon/kappa^4. Thus for ANY fixed k,kappa>0,
a=0,alpha=2pi/3 and a fixed b,r admitting the prescribed origin
and slope, all but at most two epsilon violate the quadratic
all-gap envelope and the corresponding absolute-path bound.

The scalar full-branch equation(34) in the normalized variables
retains its exact form with the final term
(Z/q^2)(K-2bG) in place of (z/q^2)(1-2bG).
Its zw coefficient becomes [b(q+1)(q+2)-K]/[4q(q+1)].
The leading complete-column coefficients displayed in section8
are unchanged. This gives the same surviving signed cancellation
mechanism without changing the original fixed wavenumber.


END COMPLETE ORIGINAL MATHEMATICAL MANUSCRIPT

## Submission clarifications and checkable finite arithmetic

A. The full source conditions in section1 include EVERY coefficient of
Gamma'f' below n+3 before applying N. The inverse (I-Z')^-1 multiplies
the complete normalized forcing, not just its resonant leading term.
The canonical recurrence is homogeneous only after the forcing is zero;
the general forced assertion retains H'a'+U'f'.

B. For the original linear second-wall parameter in the scalar calculation,
its leading plus coordinate is exp(2pi i/3)t. Rescale the parameter by
this constant rotation before the tangent-to-identity part of (9). On
resonant degree p in3N the diagonal rotation exp(2pi i p/3) is exactly1.
The diagonal nonresonant wall trace is sin(2pi t/3)/zeta=s_t after
extracting the harmonic amplitude, as in (13)--(15). Both such diagonals
are nonzero. Therefore their elimination and the unit resonant left
factor in (9) are legitimate; the scalar amplitude is 2i times the
resonant plus-axis coefficient at EVERY degree. Division of the
resonant wall trace by K_p/zeta yields (16) and the displayed diagonal
xi-lambda_p. The factor 2i is constant on all resonant state coordinates
and hence leaves every reduced row unchanged.

C. In section12 the dimensionless field is kappa^q times the original
canonical field expressed at z=Z/kappa,w=W/kappa. After removing
exp(i sigma mu(q)theta)/(2i), its plus axis is h_q(Z)=Z^q+... .
This harmless leading normalization is explicit here; returning to the
original field multiplies its column by kappa^(-q), a fixed exponential
origin weight. It changes none of the row/path assertions or the
conditional complete-column criterion. The coefficient of the quartic
dimensionless wall is a20=a2/kappa^3=-zeta b/8. The actual full cosine
coefficient would be epsilon_hat=epsilon/kappa^4.

D. The following finite recipe makes every scalar number in sections4,
8 and12 a specified rational identity, independent of software:
work in the field Q(p,b,K); treat xi as a polynomial indeterminate.
Set top=12. For each t=0,...,12 use P=p+t and compute (12) only to
s=12-t, taking Q0=K+xi and Qh=(h+1)xi/2^h for h>=1.
Use generalized binomial coefficients
binom(x,j)=product_(i=0)^(j-1)(x-i)/j!, with binom(x,0)=1.
Form every W_(t+s,t) by (13)--(14), and then every H_(t,i) by (15).
For j=0,1,2,3 form its full residual at degree p+3j+3 by (16);
the diagonal coefficient is checked as the polynomial
xi+b(p+3j+1)(p+3j+2). For decreasing i<j divide
raw_(j,i)+sum_(i<l<j)Z_(j,l)R_(l,i) by
xi+b(p+3i+1)(p+3i+2). Polynomial division is the finite synthetic
recurrence printed just after (19). This produces all three R rows.
There are no other wall/PDE terms at this degree, since each excluded
term has strictly larger total degree. In each integration the
coefficient denominator 4(P+a)e in (12) is nonzero for p>=3.

For conjugacy set u=-(b-1)/48,
T_(j,i)=binom(p+3i,j-i)u^(j-i), and obtain its finite inverse by
Tinv_(j,j)=1,
Tinv_(j,i)=-sum_(i<=l<j)T_(j,l)Tinv_(l,i).
Let M_(j,j)=-b(p+3j+1)(p+3j+2), M_(j,i)=R_(j,i) for i<j.
The complete primed rows are the entries of T M Tinv below its
diagonal. This is exactly the conjugacy in section5, not a new row
approximation.

For independent compatible coefficients set lambda=-b(p+1)(p+2),
A0=1. For d=1,...,9 not divisible by3 put
A_d=-sum_(j<d) W_(d,j)(lambda)A_j/s_d.
For d>0 divisible by3, first put
Aextra=-sum_(j<d)W_(d+1,j)(lambda)A_j/s_(d+1), and then
A_d=-[sum_(j<d)W_(d+3,j)(lambda)A_j+
                 W_(d+3,d+1)(lambda)Aextra]/W_(d+3,d)(lambda).
The missing degree-d term in Aextra has zero coefficient because the
wall gap1 coefficient vanishes. The degree d+2 term also has wall gap1
in the delayed row, and the degree d+3 diagonal is zero. These are all
possible omitted indices. The displayed denominator is the nonzero
indicial difference for the higher degree, supplied by b>0.
The full transformed scalar coefficients are
c_d=sum_(j=0)^floor(d/3) A_(d-3j)binom(p+d-3j,j)u^j.
Their polynomial parts give the complete table in section8.

For clarity on extracting asymptotic coefficients of any resulting
rational expression N(p)/D(p), collect N=sum N_a p^a,
D=sum D_a p^a, with highest denominator index d and D_d!=0.
Compute its polynomial part downward, starting at e=deg(N)-d, by
c_e=[N_(d+e)-sum_(j>e)c_j D_(d+e-j)]/D_d.
Apply this to each of the three terms in (19). The three p5/p4/p3
rows for arbitrary K are exactly the cubic_audit table printed next.
The p5 and p4 entries cancel. At p3 the common numerator over6144
is the sum
b^2(6Kb+84b^3-901b^2+244b-12)
-9b^3(18b^2+b-62)
+2b^2(-3Kb+39b^3+23b^2+31b+6)
=-864b^3(b-1).
The K terms cancel here as well. This gives -9b^3(b-1)/64.
Every rational equality in the following full data can also be checked
by multiplying by its displayed denominators and using these finite
recurrences. No numerical approximation or parameter sample is used.

The complete finite data are printed rather than outsourced to a file.
The entries called old_exact and new_exact are rational functions;
double asterisks denote powers. The elapsed time and final boolean
describe supplementary computation only. The proof is the exact
coefficient prescription and rational identities above; it does not
ask the reader to trust that boolean or rerun a tool. The author does
not claim to have independently hand-recomputed every long numerator.

### Complete arbitrary-fixed-K rational data

```json
{
  "scope": "exact scalar a=epsilon=0,kappa=1,k^2=K symbolic,alpha=2pi/3; b symbolic",
  "cutoff_gap": 9,
  "elapsed": 2.2419272870001805,
  "rows": [
    {
      "gap": 3,
      "old": {
        "degree": 2,
        "coefficient": "b*(b - 1)/8"
      },
      "new": {
        "degree": 1,
        "coefficient": "3*b**2/2"
      },
      "old_exact": "(p**3*b**2 - p**3*b + 18*p**2*b**2 - 6*p**2*b + 29*p*b**2 + 3*p*b*K + 7*p*b)/(8*p + 24)",
      "new_exact": "(12*p**2*b**2 + 20*p*b**2 + 3*p*b*K + 16*p*b)/(8*p + 24)"
    },
    {
      "gap": 6,
      "old": {
        "degree": 2,
        "coefficient": "-b**2*(18*b**2 + b - 62)/128"
      },
      "new": {
        "degree": 2,
        "coefficient": "-b*(108*b**3 + 11*b**2 - 382*b + 5)/768"
      },
      "old_exact": "(-18*p**8*b**4 - p**8*b**3 + 62*p**8*b**2 - 228*p**7*b**4 - 420*p**7*b**3 + 1386*p**7*b**2 - 1188*p**6*b**4 + 54*p**6*b**3*K - 5406*p**6*b**3 - 42*p**6*b**2*K + 12000*p**6*b**2 - 36*p**6*b - 3312*p**5*b**4 + 522*p**5*b**3*K - 29832*p**5*b**3 - 468*p**5*b**2*K + 56064*p**5*b**2 - 540*p**5*b - 5346*p**4*b**4 + 1890*p**4*b**3*K - 88833*p**4*b**3 - 54*p**4*b**2*K**2 - 2544*p**4*b**2*K + 153114*p**4*b**2 + 90*p**4*b*K - 1404*p**4*b - 5004*p**3*b**4 + 3222*p**3*b**3*K - 147228*p**3*b**3 - 360*p**3*b**2*K**2 - 7632*p**3*b**2*K + 238350*p**3*b**2 + 540*p**3*b*K + 1836*p**3*b - 2520*p**2*b**4 + 2592*p**2*b**3*K - 126080*p**2*b**3 - 702*p**2*b**2*K**2 - 10806*p**2*b**2*K + 191656*p**2*b**2 + 18*p**2*b*K**3 + 990*p**2*b*K + 8352*p**2*b - 528*p*b**4 + 792*p*b**3*K - 42840*p*b**3 - 396*p*b**2*K**2 - 5292*p*b**2*K + 61032*p*b**2 + 66*p*b*K**3 + 540*p*b*K + 5616*p*b)/(128*p**6 + 2688*p**5 + 22400*p**4 + 94080*p**3 + 207872*p**2 + 225792*p + 92160)",
      "new_exact": "(-108*p**8*b**4 - 11*p**8*b**3 + 382*p**8*b**2 - 5*p**8*b - 1368*p**7*b**4 - 2652*p**7*b**3 + 8580*p**7*b**2 - 132*p**7*b - 7128*p**6*b**4 + 324*p**6*b**3*K - 33782*p**6*b**3 - 270*p**6*b**2*K + 74692*p**6*b**2 + 18*p**6*b*K - 1562*p**6*b - 19872*p**5*b**4 + 3132*p**5*b**3*K - 185952*p**5*b**3 - 3078*p**5*b**2*K + 350304*p**5*b**2 + 270*p**5*b*K - 10200*p**5*b - 32076*p**4*b**4 + 11340*p**4*b**3*K - 552803*p**4*b**3 - 324*p**4*b**2*K**2 - 16794*p**4*b**2*K + 958294*p**4*b**2 + 2070*p**4*b*K - 28229*p**4*b - 30024*p**3*b**4 + 19332*p**3*b**3*K - 914436*p**3*b**3 - 2160*p**3*b**2*K**2 - 49842*p**3*b**2*K + 1492236*p**3*b**2 + 7290*p**3*b*K - 20052*p**3*b - 15120*p**2*b**4 + 15552*p**2*b**3*K - 781404*p**2*b**3 - 4212*p**2*b**2*K**2 - 69768*p**2*b**2*K + 1199784*p**2*b**2 + 108*p**2*b*K**3 + 10872*p**2*b*K + 25188*p**2*b - 3168*p*b**4 + 4752*p*b**3*K - 264960*p*b**3 - 2376*p*b**2*K**2 - 33912*p*b**2*K + 382032*p*b**2 + 396*p*b*K**3 + 5400*p*b*K + 25776*p*b)/(768*p**6 + 16128*p**5 + 134400*p**4 + 564480*p**3 + 1247232*p**2 + 1354752*p + 552960)"
    },
    {
      "gap": 9,
      "old": {
        "degree": 3,
        "coefficient": "-9*b**3*(b - 1)/64"
      },
      "new": {
        "degree": 3,
        "coefficient": "-9*b**3*(b - 1)/64"
      },
      "old_exact": "(-144*p**12*b**4 + 144*p**12*b**3 + 308*p**11*b**5 - 6615*p**11*b**4 + 5523*p**11*b**3 + 108*p**11*b**2 + 9522*p**10*b**5 - 123273*p**10*b**4 + 144*p**10*b**3*K + 87606*p**10*b**3 + 4923*p**10*b**2 + 129170*p**9*b**5 - 648*p**9*b**4*K - 1267184*p**9*b**4 + 6759*p**9*b**3*K + 731101*p**9*b**3 - 30*p**9*b**2*K + 100293*p**9*b**2 + 36*p**9*b + 1013940*p**8*b**5 - 18252*p**8*b**4*K - 7940484*p**8*b**4 + 124011*p**8*b**3*K + 3023892*p**8*b**3 - 1917*p**8*b**2*K + 1178280*p**8*b**2 + 1296*p**8*b + 5117048*p**7*b**5 - 212004*p**7*b**4*K - 30917995*p**7*b**4 + 312*p**7*b**3*K**2 + 1239150*p**7*b**3*K + 866321*p**7*b**3 - 288*p**7*b**2*K**2 - 47712*p**7*b**2*K + 8538726*p**7*b**2 - 198*p**7*b*K + 13464*p**7*b + 17432442*p**6*b**5 - 1319976*p**6*b**4*K - 71179605*p**6*b**4 + 9990*p**6*b**3*K**2 + 7523280*p**6*b**3*K - 54086490*p**6*b**3 - 6336*p**6*b**2*K**2 - 534978*p**6*b**2*K + 39337407*p**6*b**2 - 4752*p**6*b*K + 14688*p**6*b + 40790482*p**5*b**5 - 4794120*p**5*b**4*K - 75744606*p**5*b**4 + 111978*p**5*b**3*K**2 + 28679337*p**5*b**3*K - 280047573*p**5*b**3 + 88*p**5*b**2*K**3 - 58260*p**5*b**2*K**2 - 3218238*p**5*b**2*K + 116998749*p**5*b**2 + 20*p**5*b*K**3 + 270*p**5*b*K**2 - 30276*p**5*b*K - 323388*p**5*b + 64867536*p**4*b**5 - 10352772*p**4*b**4*K + 36237690*p**4*b**4 + 588006*p**4*b**3*K**2 + 68344065*p**4*b**3*K - 712284480*p**4*b**3 - 720*p**4*b**2*K**3 - 282348*p**4*b**2*K**2 - 11353797*p**4*b**2*K + 221025798*p**4*b**2 + 540*p**4*b*K**3 + 3240*p**4*b*K**2 - 35424*p**4*b*K - 902448*p**4*b + 66934960*p**3*b**5 - 12941100*p**3*b**4*K + 199354832*p**3*b**4 + 1544094*p**3*b**3*K**2 + 98070426*p**3*b**3*K - 1017171628*p**3*b**3 - 19520*p**3*b**2*K**3 - 733620*p**3*b**2*K**2 - 23400852*p**3*b**2*K + 247534284*p**3*b**2 - 60*p**3*b*K**4 + 4940*p**3*b*K**3 + 12690*p**3*b*K**2 + 176274*p**3*b*K + 1082304*p**3*b + 40174992*p**2*b**5 - 8549928*p**2*b**4*K + 208795320*p**2*b**4 + 1905876*p**2*b**3*K**2 + 76738212*p**2*b**3*K - 771992640*p**2*b**3 - 96480*p**2*b**2*K**3 - 920052*p**2*b**2*K**2 - 25185276*p**2*b**2*K + 142411608*p**2*b**2 - 540*p**2*b*K**4 + 18900*p**2*b*K**3 + 19440*p**2*b*K**2 + 457488*p**2*b*K + 4950720*p**2*b + 10526464*p*b**5 - 2293056*p*b**4*K + 74371072*p*b**4 + 847488*p*b**3*K**2 + 24734040*p*b**3*K - 239635712*p*b**3 - 143288*p*b**2*K**3 - 416568*p*b**2*K**2 - 10409136*p*b**2*K + 30785856*p*b**2 - 1200*p*b*K**4 + 26000*p*b*K**3 + 9720*p*b*K**2 + 271512*p*b*K + 3291840*p*b)/(1024*p**9 + 46080*p**8 + 890880*p**7 + 9676800*p**6 + 64791552*p**5 + 275788800*p**4 + 741048320*p**3 + 1200844800*p**2 + 1051213824*p + 371589120)",
      "new_exact": "(-2592*p**12*b**4 + 2592*p**12*b**3 + 5544*p**11*b**5 - 119080*p**11*b**4 + 99444*p**11*b**3 + 1914*p**11*b**2 + 10*p**11*b + 169560*p**10*b**5 - 2213952*p**10*b**4 + 2592*p**10*b**3*K + 1575648*p**10*b**3 + 86238*p**10*b**2 + 510*p**10*b + 2263824*p**9*b**5 - 12636*p**9*b**4*K - 22652568*p**9*b**4 + 123399*p**9*b**3*K + 13136328*p**9*b**3 - 1314*p**9*b**2*K + 1722456*p**9*b**2 + 9*p**9*b*K + 11448*p**9*b + 17383248*p**8*b**5 - 355752*p**8*b**4*K - 140910768*p**8*b**4 + 2282580*p**8*b**3*K + 54575424*p**8*b**3 - 57996*p**8*b**2*K + 19788300*p**8*b**2 + 324*p**8*b*K + 148428*p**8*b + 85263336*p**7*b**5 - 4125168*p**7*b**4*K - 542465256*p**7*b**4 + 7560*p**7*b**3*K**2 + 22924566*p**7*b**3*K + 21154356*p**7*b**3 - 7128*p**7*b**2*K**2 - 1177740*p**7*b**2*K + 139989618*p**7*b**2 + 4590*p**7*b*K + 1174098*p**7*b + 280674072*p**6*b**5 - 25584984*p**6*b**4*K - 1222962480*p**6*b**4 + 228096*p**6*b**3*K**2 + 139698108*p**6*b**3*K - 923035392*p**6*b**3 - 162324*p**6*b**2*K**2 - 12201840*p**6*b**2*K + 627192558*p**6*b**2 + 33048*p**6*b*K + 5463198*p**6*b + 632173536*p**5*b**5 - 92269044*p**5*b**4*K - 1215486296*p**5*b**4 + 2490912*p**5*b**3*K**2 + 534728331*p**5*b**3*K - 4803831120*p**5*b**3 + 612*p**5*b**2*K**3 - 1523988*p**5*b**2*K**2 - 71394426*p**5*b**2*K + 1799571468*p**5*b**2 + 1332*p**5*b*K**3 + 4860*p**5*b*K**2 + 395793*p**5*b*K + 17698364*p**5*b + 966824640*p**4*b**5 - 197004960*p**4*b**4*K + 876975936*p**4*b**4 + 12925008*p**4*b**3*K**2 + 1282344048*p**4*b**3*K - 12165403968*p**4*b**3 - 32184*p**4*b**2*K**3 - 7423164*p**4*b**2*K**2 - 249968916*p**4*b**2*K + 3219678504*p**4*b**2 + 28944*p**4*b*K**3 + 58320*p**4*b*K**2 + 3467124*p**4*b*K + 62918616*p**4*b + 961463808*p**3*b**5 - 242175744*p**3*b**4*K + 3771910272*p**3*b**4 + 33754968*p**3*b**3*K**2 + 1858006152*p**3*b**3*K - 17225656992*p**3*b**3 - 494244*p**3*b**2*K**3 - 19166436*p**3*b**2*K**2 - 514331352*p**3*b**2*K + 3264946992*p**3*b**2 - 1080*p**3*b*K**4 + 231804*p**3*b*K**3 + 228420*p**3*b*K**2 + 12786408*p**3*b*K + 186561456*p**3*b + 558544896*p**2*b**5 - 156320928*p**2*b**4*K + 3815209728*p**2*b**4 + 41558832*p**2*b**3*K**2 + 1472395968*p**2*b**3*K - 12919834368*p**2*b**3 - 2211624*p**2*b**2*K**3 - 23814000*p**2*b**2*K**2 - 553038192*p**2*b**2*K + 1511042688*p**2*b**2 - 9720*p**2*b*K**4 + 815184*p**2*b*K**3 + 349920*p**2*b*K**2 + 19252080*p**2*b*K + 273157056*p**2*b + 142426368*p*b**5 - 40684032*p*b**4*K + 1334908800*p*b**4 + 18458496*p*b**3*K**2 + 480940848*p*b**3*K - 3957022080*p*b**3 - 3171456*p*b**2*K**3 - 10701936*p*b**2*K**2 - 228362112*p*b**2*K + 171555840*p*b**2 - 21600*p*b*K**4 + 1060272*p*b*K**3 + 174960*p*b*K**2 + 9565776*p*b*K + 136242432*p*b)/(18432*p**9 + 829440*p**8 + 16035840*p**7 + 174182400*p**6 + 1166247936*p**5 + 4964198400*p**4 + 13338869760*p**3 + 21615206400*p**2 + 18921848832*p + 6688604160)"
    }
  ],
  "cubic_audit": {
    "raw3_at_lambda": {
      "5": "b**4*(b - 1)/3072",
      "4": "b**3*(25*b - 9)/4096",
      "3": "b**2*(6*K*b + 84*b**3 - 901*b**2 + 244*b - 12)/6144"
    },
    "quotient1_times_R2": {
      "3": "-3*b**3*(18*b**2 + b - 62)/2048"
    },
    "quotient2_times_R1": {
      "5": "-b**4*(b - 1)/3072",
      "4": "-b**3*(25*b - 9)/4096",
      "3": "b**2*(-3*K*b + 39*b**3 + 23*b**2 + 31*b + 6)/3072"
    }
  },
  "canonical_leading": {
    "1": {
      "old": {
        "degree": null,
        "coefficient": "0"
      },
      "new": {
        "degree": null,
        "coefficient": "0"
      }
    },
    "2": {
      "old": {
        "degree": null,
        "coefficient": "0"
      },
      "new": {
        "degree": null,
        "coefficient": "0"
      }
    },
    "3": {
      "old": {
        "degree": 1,
        "coefficient": "(b - 1)/48"
      },
      "new": {
        "degree": 0,
        "coefficient": "b/4"
      }
    },
    "4": {
      "old": {
        "degree": 1,
        "coefficient": "b/8"
      },
      "new": {
        "degree": 1,
        "coefficient": "b/8"
      }
    },
    "5": {
      "old": {
        "degree": 1,
        "coefficient": "-b*(b - 1)/16"
      },
      "new": {
        "degree": 1,
        "coefficient": "-b*(b - 1)/16"
      }
    },
    "6": {
      "old": {
        "degree": 2,
        "coefficient": "(b - 1)**2/4608"
      },
      "new": {
        "degree": 1,
        "coefficient": "-(108*b**3 + 11*b**2 - 382*b + 5)/9216"
      }
    },
    "7": {
      "old": {
        "degree": 2,
        "coefficient": "b*(b - 1)/384"
      },
      "new": {
        "degree": 1,
        "coefficient": "b*(15*b**2 - 43*b + 7)/384"
      }
    },
    "8": {
      "old": {
        "degree": 2,
        "coefficient": "-b*(b**2 - 8*b + 1)/768"
      },
      "new": {
        "degree": 2,
        "coefficient": "b**2/128"
      }
    },
    "9": {
      "old": {
        "degree": 3,
        "coefficient": "(b - 1)**3/663552"
      },
      "new": {
        "degree": 2,
        "coefficient": "-b**2*(b - 1)/128"
      }
    }
  },
  "independent_column_recovery_R3": true
}
```

### Supplementary implementation of that finite recipe

The script is included for a fully specified audit trail. It uses exact
rational arithmetic and does no root search or parameter sweep.
The local variable named K is rebound to the row normalizer only AFTER
all wall-polynomial entries containing the independent symbol K were
formed. Subsequent rational functions retain that symbol; the output
does not replace the frequency parameter by the row normalizer.

```python
"""Exact scalar test of the actual fully reduced system; evidence, not proof.
Question: does the proposed all-gap O(p^2) law survive the full a=epsilon=0,
kappa=1,k^2=K symbolic, alpha=2pi/3 subcase after the actual phi?
No parameter/root/physical-mode search. b stays symbolic. Every PDE and wall
term through the selected cutoff and both nonresonant characters are retained.
"""
import sys,time,json
from pathlib import Path
import sympy as sp
from sympy.polys.rings import ring
from sympy.polys.domains import QQ
N=int(sys.argv[1]) if len(sys.argv)>1 else 3
R,p,b,K=ring("p,b,K",QQ)
F=R.to_field()
p,b,K=F.gens
zero,one=F.zero,F.one
t0=time.monotonic()
def c(x): return F.ground_new(QQ.convert(x))
def trim(a):
    while len(a)>1 and not a[-1]: a.pop()
    return a
def add(a,z):
    out=[zero]*max(len(a),len(z))
    for i,v in enumerate(a): out[i]+=v
    for i,v in enumerate(z): out[i]+=v
    return trim(out)
def scale(a,s): return trim([v*s for v in a])
def mul(a,z):
    out=[zero]*(len(a)+len(z)-1)
    for i,v in enumerate(a):
        for j,w in enumerate(z): out[i+j]+=v*w
    return trim(out)
def ev(a,x):
    out=zero
    for v in reversed(a): out=out*x+v
    return out
def div(a,x): # a = quotient*(L-x)+remainder
    if len(a)==1:return [zero],a[0]
    q=[zero]*(len(a)-1)
    q[-1]=a[-1]
    for j in range(len(q)-2,-1,-1):q[j]=a[j+1]+x*q[j+1]
    return trim(q),a[0]+x*q[0]
def binom(x,j):
    out=one
    for i in range(j):out=out*(x-i)/(i+1)
    return out
def sine(n): return [0,1,-1][n%3] # divided by zeta
def cosine(n): return [c(1),c(-1)/2,c(-1)/2][n%3]
def traceweight(P,t,a,e,j):
    alt=sum(((-1)**(j-v))*binom(P+a,v)*binom(c(e),j-v)
            for v in range(j+1))
    if j%2==0:
        fac=(-1)**(j//2)*(-b/8)**j*c(QQ(3,4))**(j//2)*sine(t+a-e)
    else:
        fac=(-1)**((j-1)//2)*(-b/8)**j*c(QQ(3,4))**((j-1)//2)*cosine(t+a-e)
    return fac*alt
top=3*(N+1)
W=[[ [zero] for j in range(top+1)] for i in range(top+1)]
for t in range(top+1):
    P=p+t
    V=[{} for _ in range(top-t+1)]
    V[0][0,0]=[one]
    for s in range(2,top-t+1):
        out={}
        for h in range(s-1):
            Q=[K,one] if h==0 else [zero,c(h+1)/2**h]
            for (a,e),v in V[s-2-h].items():
                for j in range(h+1):
                    aa,ee=a+j+1,e+h-j+1
                    val=scale(mul(Q,v),-c(sp.binomial(h,j))/(4*(P+aa)*ee))
                    out[aa,ee]=add(out.get((aa,ee),[zero]),val)
        V[s]=out
    for s in range(top-t+1):
        val=[zero]
        for j in range(s//3+1):
            for (a,e),v in V[s-3*j].items():
                val=add(val,scale(v,traceweight(P,t,a,e,j)))
        W[t+s][t]=val
    print("wall_column",t,"elapsed",round(time.monotonic()-t0,3),flush=True)
H=[[ [zero] for i in range(N+2)] for t in range(top+1)]
for t in range(top+1):
    if t%3==0:H[t][t//3]=[one]
    else:
        for i in range(t//3+1):
            total=[zero]
            for u in range(3*i,t):total=add(total,mul(W[t][u],H[u][i]))
            H[t][i]=scale(total,-c(1)/sine(t))
raw=[[ [zero] for i in range(N+1)] for j in range(N+1)]
for j in range(N+1):
    d=3*j+3
    K=(p+3*j)/(8*(p+3*j+1)*(p+3*j+2))
    for i in range(j+1):
        total=[zero]
        for u in range(3*i,d):total=add(total,mul(W[d][u],H[u][i]))
        if i==j:
            diag=scale(total,-1/K)
            expected=[b*(p+3*j+1)*(p+3*j+2),one]
            assert trim(add(diag,scale(expected,-1)))==[zero],("diag",j)
        else:raw[j][i]=scale(total,1/K)
    print("raw_row",j,"elapsed",round(time.monotonic()-t0,3),flush=True)
red=[[zero]*(N+1) for j in range(N+1)]
Z=[[ [zero] for i in range(N+1)] for j in range(N+1)]
for j in range(1,N+1):
    for i in range(j-1,-1,-1):
        total=raw[j][i]
        for k in range(i+1,j):total=add(total,scale(Z[j][k],red[k][i]))
        lam=-b*(p+3*i+1)*(p+3*i+2)
        Z[j][i],red[j][i]=div(total,lam)
    print("reduced_row",j,"elapsed",round(time.monotonic()-t0,3),flush=True)
u=-(b-1)/48
T=[[zero]*(N+1) for j in range(N+1)]
Ti=[[zero]*(N+1) for j in range(N+1)]
for j in range(N+1):
    for i in range(j+1):T[j][i]=binom(p+3*i,j-i)*u**(j-i)
    Ti[j][j]=one
    for i in range(j-1,-1,-1):
        Ti[j][i]=-sum(T[j][k]*Ti[k][i] for k in range(i,j))
M=[[zero]*(N+1) for j in range(N+1)]
for j in range(N+1):
    for i in range(j):M[j][i]=red[j][i]
    M[j][j]=-b*(p+3*j+1)*(p+3*j+2)
Mp=[[zero]*(N+1) for j in range(N+1)]
for j in range(N+1):
    for i in range(j+1):
        Mp[j][i]=sum(T[j][k]*M[k][l]*Ti[l][i]
                     for k in range(i,j+1) for l in range(i,k+1))
def lead(x):
    if not x:return {"degree":None,"coefficient":"0"}
    nd=max(a[0] for a in x.numer.keys());dd=max(a[0] for a in x.denom.keys())
    nn=sum(sp.Rational(v.numerator,v.denominator)*sp.Symbol("b")**a[1]*sp.Symbol("K")**a[2]
           for a,v in x.numer.items() if a[0]==nd)
    de=sum(sp.Rational(v.numerator,v.denominator)*sp.Symbol("b")**a[1]*sp.Symbol("K")**a[2]
           for a,v in x.denom.items() if a[0]==dd)
    return {"degree":nd-dd,"coefficient":str(sp.factor(nn/de))}
report={"scope":"exact scalar a=epsilon=0,kappa=1,k^2=K symbolic,alpha=2pi/3; b symbolic",
        "cutoff_gap":3*N,"elapsed":time.monotonic()-t0,"rows":[]}
for j in range(1,N+1):
    item={"gap":3*j,"old":lead(red[j][0]),"new":lead(Mp[j][0]),
          "old_exact":str(red[j][0]),"new_exact":str(Mp[j][0])}
    report["rows"].append(item)
    print({k:v for k,v in item.items() if not k.endswith("_exact")},flush=True)
def high_coefficients(x,minimum=3):
    if not x:return {}
    bs=sp.Symbol("b")
    nd=max(a[0] for a in x.numer.keys());dd=max(a[0] for a in x.denom.keys())
    def collect(poly):
        ans={}
        for a,v in poly.items():
            ans[a[0]]=ans.get(a[0],0)+sp.Rational(v.numerator,v.denominator)*bs**a[1]*sp.Symbol("K")**a[2]
        return ans
    nn,de=collect(x.numer),collect(x.denom)
    ans={}
    for e in range(nd-dd,minimum-1,-1):
        val=nn.get(dd+e,0)-sum(v*de.get(dd+e-j,0) for j,v in ans.items())
        ans[e]=sp.factor(val/de[dd])
    return {str(e):str(v) for e,v in ans.items()}
lam=-b*(p+1)*(p+2)
if N>=3:
    pieces={"raw3_at_lambda":ev(raw[3][0],lam),
            "quotient1_times_R2":ev(Z[3][2],lam)*red[2][0],
            "quotient2_times_R1":ev(Z[3][1],lam)*red[1][0]}
    assert sum(pieces.values())==red[3][0]
    report["cubic_audit"]={name:high_coefficients(v,3) for name,v in pieces.items()}
    print("cubic_audit",report["cubic_audit"],flush=True)
# Independent full canonical-column recurrence, before any polynomial right division.
canon=[zero]*(3*N+1);canon[0]=one
for d in range(1,3*N+1):
    if d%3:
        canon[d]=-sum(ev(W[d][j],lam)*canon[j] for j in range(d))/sine(d)
    else:
        t=d+3
        # degree d+1 may enter t through a PDE step2; it is independent of canon[d].
        hp1=-sum(ev(W[d+1][j],lam)*canon[j] for j in range(d))/sine(d+1)
        known=sum(ev(W[t][j],lam)*canon[j] for j in range(d))
        known+=ev(W[t][d+1],lam)*hp1
        denom=ev(W[t][d],lam)
        assert denom
        canon[d]=-known/denom
cp=[zero]*(3*N+1)
for d in range(3*N+1):
    cp[d]=sum(canon[d-3*j]*binom(p+d-3*j,j)*u**j for j in range(d//3+1))
report["canonical_leading"]={str(d):{"old":lead(canon[d]),"new":lead(cp[d])}
                                for d in range(1,3*N+1)}
print("canonical_leading",report["canonical_leading"],flush=True)
if N>=3:
    recovered=(-b*(p+1)*(p+2)+b*(p+10)*(p+11))*canon[9]
    recovered-=red[3][2]*canon[6]+red[3][1]*canon[3]
    assert recovered==red[3][0],"independent full-column recovery failed"
    report["independent_column_recovery_R3"]=True
out=Path(__file__).with_name("max2_round19_scalar_closure_k2_h%d.json"%N)
out.write_text(json.dumps(report,indent=2)+"\n")
print("output",out,flush=True)
```

No result from the literature applicability discussion is imported.
The final conditional analytic assertion follows directly from the
coefficient l1 algebra inequality ||exp(q f)||<=exp(q||f||), and the
already verified reconstruction and coordinate estimates in the cited
predecessors. Formal definition of f supplies no analytic bound on f.


Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T182449Z_20ac981c6ff9/verification.json.
codex
I’ll use the three required verification skills in order, check the cited facts, and review the proof using text-only reasoning before writing the verdict JSON.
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
/bin/bash -lc 'cat ../fact_graph/facts/652aba28e912217b.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: 652aba28e912217b
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: [9186596065d1c965, c3b12ad171482057]
glossary_introduces: {}
external_refs: []
---

## statement
# Analytic first-wall reduction and the complete second-wall operator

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

## proof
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

## intuition
Straightening the existing first wall preserves both pure axes and reveals signed source covariance. A positive triangular integral controls the full first-wall solution. Exact three-character elimination identifies the remaining joint indicial operator and an all-order obstruction to quadratic raw-row majorants, while retaining the unresolved complete signed canonical-column norm.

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
/bin/bash -lc 'cat ../fact_graph/facts/11da2d95328e9c19.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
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

exec
/bin/bash -lc 'cat ../expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
# Current human-authorized STAGE04 — 20261011T164627Z

The human explicitly authorized this NEW four-hour stage on the SAME original
main/thread/Goal/project. LIVE_STAGE.json and stage control/STAGE04_MAIN_INSTRUCTIONS.md
are authoritative. T0=2026-10-11T16:50:15.982444+00:00;
reserve20:47:15.982444UTC; absolute stop20:50:15.982444UTC;
no new long round after20:35:15.982444UTC. Stage03 is CLOSED; its deadline and
stop instructions below are historical, not current controls. No clock/budget reset.
Task commit5f44b92d484bd55c9767bfe890c8a58299c46727 is fully locally available.
Main read TASK, REVIEW, NEXT_STAGE_PLAN, HISTORY_AND_COVERAGE, all SOURCE_INDEX,
both complete specialist reviews, mandatory prior-final status/interface/handoff,
and historical FOUNDATIONS/COVERAGE. Proof reading is individually ledgered.
X is prioritized: genuine joint angle/transverse analytic normalization, both signs,
full source/PDE/J/nonresonant and later kernels, full signed column bound.
N first60–90minutes must target fixed ORIGINAL PAIR=>P and a new physical estimate=>notP;
H0/derivative rigidity is not global uniqueness. R may be empty. Reuse C006 periods/Haar.
One newly authorized whole N16 retry only after old interrupted run/free queue check.
Fifteen existing accepted facts were freshly fetched with proof by main and exact
S/P/predecessors match stage baseline. No resubmission of those facts.
Current18:14UTC: N16 accepted184062570f94c998 and whole X18 accepted11da2d95328e9c19,
with independent main native proof/receipt/full-log binding. Current total17.
The full NEW N19 cap source proof and X19 cubic RIGHT-row/log diagnostic are
AUTHOR-UNVERIFIED. Main read both complete bodies and ops1751 relay; ACK saved.
N19 stream failure preserved; same-task max20 recovery returned genuine natural
report180634, fully read before max21. max21 tests actual-source separation
against the complete evanescent cancellation; zero calls. max2_19 naturally returned181242, fully read before existing max2_20 was
assigned one WHOLE new method-result review plus full angular-dependent log work. Native source helper sub15 completed
before18:15; actual18:10 snapshot has no helper model/process. Source advice
published to GM35f1f8616d4473c9 by main, never a fresh final review. Fourth slot
reserved for the explicitly allocated X20 verifier; no other call authorized.
No further universal quadratic reduced-row attempt: complete signed columns,
all nonresonant reconstruction, both signs and full sources remain the X target.
MAIN06 gives an unproved full-column logarithmic estimate; MAIN07 checks the
actual q/r insertion's exact Green cancellation. Neither supplies a bridge.
Four model actors/one call maximum; preserve models/current desktop account.
Main synthesizes actual original-pair/geometry consumers. Ops owns existing independent
watchdog and stage04rootbranch publication/readback; no duplicate controls. Every formal
mathematical report links fixed published bodies/receipt first. No next stage.

---
# Historical stage03 guidance (preserved verbatim below)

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
/bin/bash -lc "sed -n '1,255p' ../fact_graph/facts/11da2d95328e9c19.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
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

exec
/bin/bash -lc "sed -n '1,280p' ../fact_graph/facts/c3b12ad171482057.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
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

exec
/bin/bash -lc "rg -n '"'^## |''^# |unproven|Assume.*reduc|Suppose.*reduc|standard.*hypothes'"' ../fact_graph/facts/652aba28e912217b.md ../fact_graph/facts/c3b12ad171482057.md ../fact_graph/facts/11da2d95328e9c19.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
../fact_graph/facts/c3b12ad171482057.md:10:## statement
../fact_graph/facts/c3b12ad171482057.md:11:# Complete formal solution space above a separated resonance
../fact_graph/facts/c3b12ad171482057.md:123:## proof
../fact_graph/facts/c3b12ad171482057.md:124:# Complete formal construction and its growth estimate
../fact_graph/facts/c3b12ad171482057.md:126:## 1. Canonical transverse inversion and both wall equations
../fact_graph/facts/c3b12ad171482057.md:162:## 2. The complete triangular block
../fact_graph/facts/c3b12ad171482057.md:215:## 3. Support induction and all actual kernels
../fact_graph/facts/c3b12ad171482057.md:266:## 4. A simultaneous coefficient majorant
../fact_graph/facts/c3b12ad171482057.md:318:## 5. Closing a factorial bound
../fact_graph/facts/c3b12ad171482057.md:421:## 6. Completeness of the formal seed family and a conditional divergence
../fact_graph/facts/c3b12ad171482057.md:486:## 7. Scope and the formal conditional consequence
../fact_graph/facts/c3b12ad171482057.md:505:## intuition
../fact_graph/facts/11da2d95328e9c19.md:10:## statement
../fact_graph/facts/11da2d95328e9c19.md:11:# Joint analytic normalization and an invariant obstruction in the full Schur rows
../fact_graph/facts/11da2d95328e9c19.md:19:## Definitions and hypotheses
../fact_graph/facts/11da2d95328e9c19.md:97:## Proposed conclusion
../fact_graph/facts/11da2d95328e9c19.md:273:## proof
../fact_graph/facts/11da2d95328e9c19.md:274:# Joint axis normalization with a fixed analytic inverse
../fact_graph/facts/11da2d95328e9c19.md:282:## 1. Fixed model and the assertion being audited
../fact_graph/facts/11da2d95328e9c19.md:310:## 2. Exact first row, including background and g''
../fact_graph/facts/11da2d95328e9c19.md:356:## 3. Uniform leading coefficient and signs
../fact_graph/facts/11da2d95328e9c19.md:420:## 4. The original amplitude is not initially the straightened axis
../fact_graph/facts/11da2d95328e9c19.md:445:## 5. A real analytic joint map and an explicit inverse estimate
../fact_graph/facts/11da2d95328e9c19.md:544:## 6. Grading, rotation, and all later true kernels
../fact_graph/facts/11da2d95328e9c19.md:578:## 7. Zero input strip is treated by bandwidth, not negative widths
../fact_graph/facts/11da2d95328e9c19.md:594:## 8. Exact scope of the first cancellation
../fact_graph/facts/11da2d95328e9c19.md:620:# Complete conjugacy and an all-gap obstruction that it preserves
../fact_graph/facts/11da2d95328e9c19.md:635:## 1. Complete objects and exact direction
../fact_graph/facts/11da2d95328e9c19.md:697:## 2. Exact forced Schur covariance, including both nonresonant characters
../fact_graph/facts/11da2d95328e9c19.md:754:## 3. The all-gap statement
../fact_graph/facts/11da2d95328e9c19.md:780:## 4. Proof of the full principal coefficient before conjugacy
../fact_graph/facts/11da2d95328e9c19.md:832:## 5. The substitution's principal coefficients and their cancellation
../fact_graph/facts/11da2d95328e9c19.md:903:## 5a. The obstruction persists under higher analytic coordinate corrections
../fact_graph/facts/11da2d95328e9c19.md:948:## 6. Cones, actual kernels, and what the obstruction does not say
../fact_graph/facts/11da2d95328e9c19.md:995:## 6a. A positive joint-order result on the complete first reduced row
../fact_graph/facts/11da2d95328e9c19.md:1135:## 7. Exact analytic target and already-paid field reconstruction
../fact_graph/facts/11da2d95328e9c19.md:1174:## 8. Result of the proposed normalization test
../fact_graph/facts/11da2d95328e9c19.md:1190:## intuition
../fact_graph/facts/652aba28e912217b.md:10:## statement
../fact_graph/facts/652aba28e912217b.md:11:# Analytic first-wall reduction and the complete second-wall operator
../fact_graph/facts/652aba28e912217b.md:338:## proof
../fact_graph/facts/652aba28e912217b.md:339:# Proof of the integrated first-wall and second-wall theorem
../fact_graph/facts/652aba28e912217b.md:373:# Part A. Exact finite residual extraction
../fact_graph/facts/652aba28e912217b.md:375:## 1. Definitions and the complete finite state
../fact_graph/facts/652aba28e912217b.md:439:## 2. Direct off-compatibility check of the clean column
../fact_graph/facts/652aba28e912217b.md:556:## 3. The two actual rows and exactly what their transform cancels
../fact_graph/facts/652aba28e912217b.md:620:## 4. Every older harmonic column, with its actual coefficient
../fact_graph/facts/652aba28e912217b.md:705:# Part B. Complete scalar coefficient table
../fact_graph/facts/652aba28e912217b.md:817:# Part C. Whole-state right reduction and reconstruction
../fact_graph/facts/652aba28e912217b.md:819:## 1. Direct proof of the eighth-derivative inherited term
../fact_graph/facts/652aba28e912217b.md:884:## 2. Direct proof of all three highest fifth-wall words
../fact_graph/facts/652aba28e912217b.md:934:## 3. Elimination on the WHOLE inherited compatible state
../fact_graph/facts/652aba28e912217b.md:1035:## 4. The first surviving geometry-jet coefficient and reconstruction
../fact_graph/facts/652aba28e912217b.md:1077:## 5. Actual compatible background: two further high-degree cancellations
../fact_graph/facts/652aba28e912217b.md:1154:## 6. Finite reconstruction estimates in the actual coefficient norm
../fact_graph/facts/652aba28e912217b.md:1261:# Part D0. The complete first-row coefficient norm
../fact_graph/facts/652aba28e912217b.md:1270:## 4. A coefficient estimate that closes on the first-neighbor strip
../fact_graph/facts/652aba28e912217b.md:1326:# Part D. The complete next cosine row
../fact_graph/facts/652aba28e912217b.md:1361:## Five exact Fourier shifts
../fact_graph/facts/652aba28e912217b.md:1413:## A full-row norm with a singled-out cubic scalar term
../fact_graph/facts/652aba28e912217b.md:1486:# Part E. Correlated older loads and retained residual coordinates
../fact_graph/facts/652aba28e912217b.md:1512:## Reusing the actual first row
../fact_graph/facts/652aba28e912217b.md:1537:## Keeping the residual as a coordinate
../fact_graph/facts/652aba28e912217b.md:1586:# Part F. Signed analytic coordinate and first-wall reduction
../fact_graph/facts/652aba28e912217b.md:1588:## 1. Fixed objects and the complete two-residual block
../fact_graph/facts/652aba28e912217b.md:1706:## 2. An exact analytic change of the EXISTING walls
../fact_graph/facts/652aba28e912217b.md:1795:## 3. Exact all-order signed binomial coefficients
../fact_graph/facts/652aba28e912217b.md:1829:## 4. The exact cancellation of the cubic gap-six term
../fact_graph/facts/652aba28e912217b.md:1911:## 5. A full first-wall solution operator with a signed integral estimate
../fact_graph/facts/652aba28e912217b.md:2053:## 6. One exact scalar second-wall equation and the remaining columns
../fact_graph/facts/652aba28e912217b.md:2148:## 8. The exact threefold wall return and a limit of conformal straightening
../fact_graph/facts/652aba28e912217b.md:2254:# Part G. Complete character Schur operator and all-order obstruction
../fact_graph/facts/652aba28e912217b.md:2256:## 1. Exact objects and the question
../fact_graph/facts/652aba28e912217b.md:2323:## 2. Exact elimination, including an arbitrary complete forcing
../fact_graph/facts/652aba28e912217b.md:2357:## 3. The leading joint Euler/angular indicial operator
../fact_graph/facts/652aba28e912217b.md:2412:## 4. The complete cone and later kernel coordinates
../fact_graph/facts/652aba28e912217b.md:2459:## 5. An all-order obstruction to a quadratic raw Schur-row majorant
../fact_graph/facts/652aba28e912217b.md:2611:## 6. Why residual covariance still matters after Schur elimination
../fact_graph/facts/652aba28e912217b.md:2638:## 7. The exact remaining signed column norm
../fact_graph/facts/652aba28e912217b.md:2676:# Part H. Independent algebraic check inside this author proof
../fact_graph/facts/652aba28e912217b.md:2678:## Independent handwritten check of the a1-squared cubic coefficient
../fact_graph/facts/652aba28e912217b.md:2718:# Completion of the norm equivalence in the statement
../fact_graph/facts/652aba28e912217b.md:2756:## intuition

exec
/bin/bash -lc "sed -n '250,273p' ../fact_graph/facts/11da2d95328e9c19.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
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

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
exec
/bin/bash -lc "sed -n '995,1065p' ../fact_graph/facts/11da2d95328e9c19.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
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

 succeeded in 0ms:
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

codex
The three cited facts support the formal solution space, Schur reduction, coordinate change, and reconstruction estimates. I’ve also checked that the new right-division recursion retains the forcing; the main remaining work is the scalar coefficient calculation behind the cubic obstruction.
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
web search: 
web search: Costabel Dauge Nicaise Analytic Regularity for Linear Elliptic Systems in Polygons and Polyhedra Theorem 3.2 4.4 weighted Sobolev analytic regularity
web search: 
web search: https://arxiv.org/abs/1002.1772v3
web search: 
web search: 
codex
The logarithmic PDE and wall identity check out, including the finite-\(q\) terms. The weighted-regularity paper is also described accurately and is not used to claim convergence. I’m finishing the audit of the finite scalar recurrence and its coefficient tables without running the supplied code.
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
The finite recurrence includes all terms through the required wall degree. The written cubic audit cancels the \(p^5\), \(p^4\), and \(K\)-dependent contributions, leaving the stated nonzero cubic term. The path-growth argument and conditional axis-log estimate preserve their stated limits. I’m preparing the verification report.
apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T182449Z_20ac981c6ff9/verification.json
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T182449Z_20ac981c6ff9/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T182449Z_20ac981c6ff9/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..9043672ad8adc5a8221ce2d1d3c4bde843e07e86
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T182449Z_20ac981c6ff9/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof passes sequential verification under the stated existing-origin and strict-slope hypotheses. The statement is self-contained. The statements of facts 652aba28e912217b, c3b12ad171482057, and 11da2d95328e9c19 support the cited formal constructions, cone inverses, coordinate changes, and reconstruction estimates; no prohibited conditional narrowing is inherited. Sections 1–2 establish the ordered right-division identity, uniqueness under unit lower left multiplication, and exact forced Schur equivalence, including the bottom compatibility conditions and shifted cutoff. Sections 3–8, Section 12, and clarification D provide the complete finite scalar recurrence, both nonresonant eliminations, and rational identities needed for the cubic obstruction. The displayed quotient audit cancels the fifth and fourth powers of p and the K-dependent cubic contributions, leaving the stated cubic coefficient; scalar conjugacy adds only quadratic terms. The epsilon grading and reflection symmetry justify the quadratic exceptional-value polynomial, and the nonzero first-row bridge gives the claimed factorial lower bound for absolute path weights without implying signed-column divergence. The complete-column logarithm cancellations, Goursat construction, finite-q logarithmic PDE, and full wall identity are consistent. The uniform axis-log hypothesis implies the stated conditional column estimate by the coefficient norm inequality and fixed coordinate losses. The nonessential literature discussion was checked through theorem search followed by the primary source: [Costabel–Dauge–Nicaise, Theorems 3.2 and 4.4](https://dauge.pages.math.cnrs.fr/publis/CoDaNi_2011_analytic.pdf) concern weighted regularity of existing solutions, as described. No mathematical computation was executed; the supplied implementation and boolean output were not used as premises. No critical errors, gaps, or hard-prohibition violations were found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T182449Z_20ac981c6ff9/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T182449Z_20ac981c6ff9/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..9043672ad8adc5a8221ce2d1d3c4bde843e07e86
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T182449Z_20ac981c6ff9/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof passes sequential verification under the stated existing-origin and strict-slope hypotheses. The statement is self-contained. The statements of facts 652aba28e912217b, c3b12ad171482057, and 11da2d95328e9c19 support the cited formal constructions, cone inverses, coordinate changes, and reconstruction estimates; no prohibited conditional narrowing is inherited. Sections 1–2 establish the ordered right-division identity, uniqueness under unit lower left multiplication, and exact forced Schur equivalence, including the bottom compatibility conditions and shifted cutoff. Sections 3–8, Section 12, and clarification D provide the complete finite scalar recurrence, both nonresonant eliminations, and rational identities needed for the cubic obstruction. The displayed quotient audit cancels the fifth and fourth powers of p and the K-dependent cubic contributions, leaving the stated cubic coefficient; scalar conjugacy adds only quadratic terms. The epsilon grading and reflection symmetry justify the quadratic exceptional-value polynomial, and the nonzero first-row bridge gives the claimed factorial lower bound for absolute path weights without implying signed-column divergence. The complete-column logarithm cancellations, Goursat construction, finite-q logarithmic PDE, and full wall identity are consistent. The uniform axis-log hypothesis implies the stated conditional column estimate by the coefficient norm inequality and fixed coordinate losses. The nonessential literature discussion was checked through theorem search followed by the primary source: [Costabel–Dauge–Nicaise, Theorems 3.2 and 4.4](https://dauge.pages.math.cnrs.fr/publis/CoDaNi_2011_analytic.pdf) concern weighted regularity of existing solutions, as described. No mathematical computation was executed; the supplied implementation and boolean output were not used as premises. No critical errors, gaps, or hard-prohibition violations were found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T182449Z_20ac981c6ff9/verification.json' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "The proof passes sequential verification under the stated existing-origin and strict-slope hypotheses. The statement is self-contained. The statements of facts 652aba28e912217b, c3b12ad171482057, and 11da2d95328e9c19 support the cited formal constructions, cone inverses, coordinate changes, and reconstruction estimates; no prohibited conditional narrowing is inherited. Sections 1–2 establish the ordered right-division identity, uniqueness under unit lower left multiplication, and exact forced Schur equivalence, including the bottom compatibility conditions and shifted cutoff. Sections 3–8, Section 12, and clarification D provide the complete finite scalar recurrence, both nonresonant eliminations, and rational identities needed for the cubic obstruction. The displayed quotient audit cancels the fifth and fourth powers of p and the K-dependent cubic contributions, leaving the stated cubic coefficient; scalar conjugacy adds only quadratic terms. The epsilon grading and reflection symmetry justify the quadratic exceptional-value polynomial, and the nonzero first-row bridge gives the claimed factorial lower bound for absolute path weights without implying signed-column divergence. The complete-column logarithm cancellations, Goursat construction, finite-q logarithmic PDE, and full wall identity are consistent. The uniform axis-log hypothesis implies the stated conditional column estimate by the coefficient norm inequality and fixed coordinate losses. The nonessential literature discussion was checked through theorem search followed by the primary source: [Costabel–Dauge–Nicaise, Theorems 3.2 and 4.4](https://dauge.pages.math.cnrs.fr/publis/CoDaNi_2011_analytic.pdf) concern weighted regularity of existing solutions, as described. No mathematical computation was executed; the supplied implementation and boolean output were not used as premises. No critical errors, gaps, or hard-prohibition violations were found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T182449Z_20ac981c6ff9/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T182449Z_20ac981c6ff9/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..9043672ad8adc5a8221ce2d1d3c4bde843e07e86
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T182449Z_20ac981c6ff9/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof passes sequential verification under the stated existing-origin and strict-slope hypotheses. The statement is self-contained. The statements of facts 652aba28e912217b, c3b12ad171482057, and 11da2d95328e9c19 support the cited formal constructions, cone inverses, coordinate changes, and reconstruction estimates; no prohibited conditional narrowing is inherited. Sections 1–2 establish the ordered right-division identity, uniqueness under unit lower left multiplication, and exact forced Schur equivalence, including the bottom compatibility conditions and shifted cutoff. Sections 3–8, Section 12, and clarification D provide the complete finite scalar recurrence, both nonresonant eliminations, and rational identities needed for the cubic obstruction. The displayed quotient audit cancels the fifth and fourth powers of p and the K-dependent cubic contributions, leaving the stated cubic coefficient; scalar conjugacy adds only quadratic terms. The epsilon grading and reflection symmetry justify the quadratic exceptional-value polynomial, and the nonzero first-row bridge gives the claimed factorial lower bound for absolute path weights without implying signed-column divergence. The complete-column logarithm cancellations, Goursat construction, finite-q logarithmic PDE, and full wall identity are consistent. The uniform axis-log hypothesis implies the stated conditional column estimate by the coefficient norm inequality and fixed coordinate losses. The nonessential literature discussion was checked through theorem search followed by the primary source: [Costabel–Dauge–Nicaise, Theorems 3.2 and 4.4](https://dauge.pages.math.cnrs.fr/publis/CoDaNi_2011_analytic.pdf) concern weighted regularity of existing solutions, as described. No mathematical computation was executed; the supplied implementation and boolean output were not used as premises. No critical errors, gaps, or hard-prohibition violations were found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

codex
{
  "verification_report": {
    "summary": "The proof passes sequential verification under the stated existing-origin and strict-slope hypotheses. The statement is self-contained. The statements of facts 652aba28e912217b, c3b12ad171482057, and 11da2d95328e9c19 support the cited formal constructions, cone inverses, coordinate changes, and reconstruction estimates; no prohibited conditional narrowing is inherited. Sections 1–2 establish the ordered right-division identity, uniqueness under unit lower left multiplication, and exact forced Schur equivalence, including the bottom compatibility conditions and shifted cutoff. Sections 3–8, Section 12, and clarification D provide the complete finite scalar recurrence, both nonresonant eliminations, and rational identities needed for the cubic obstruction. The displayed quotient audit cancels the fifth and fourth powers of p and the K-dependent cubic contributions, leaving the stated cubic coefficient; scalar conjugacy adds only quadratic terms. The epsilon grading and reflection symmetry justify the quadratic exceptional-value polynomial, and the nonzero first-row bridge gives the claimed factorial lower bound for absolute path weights without implying signed-column divergence. The complete-column logarithm cancellations, Goursat construction, finite-q logarithmic PDE, and full wall identity are consistent. The uniform axis-log hypothesis implies the stated conditional column estimate by the coefficient norm inequality and fixed coordinate losses. The nonessential literature discussion was checked through theorem search followed by the primary source: [Costabel–Dauge–Nicaise, Theorems 3.2 and 4.4](https://dauge.pages.math.cnrs.fr/publis/CoDaNi_2011_analytic.pdf) concern weighted regularity of existing solutions, as described. No mathematical computation was executed; the supplied implementation and boolean output were not used as premises. No critical errors, gaps, or hard-prohibition violations were found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T182449Z_20ac981c6ff9/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T182449Z_20ac981c6ff9/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..9043672ad8adc5a8221ce2d1d3c4bde843e07e86
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T182449Z_20ac981c6ff9/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof passes sequential verification under the stated existing-origin and strict-slope hypotheses. The statement is self-contained. The statements of facts 652aba28e912217b, c3b12ad171482057, and 11da2d95328e9c19 support the cited formal constructions, cone inverses, coordinate changes, and reconstruction estimates; no prohibited conditional narrowing is inherited. Sections 1–2 establish the ordered right-division identity, uniqueness under unit lower left multiplication, and exact forced Schur equivalence, including the bottom compatibility conditions and shifted cutoff. Sections 3–8, Section 12, and clarification D provide the complete finite scalar recurrence, both nonresonant eliminations, and rational identities needed for the cubic obstruction. The displayed quotient audit cancels the fifth and fourth powers of p and the K-dependent cubic contributions, leaving the stated cubic coefficient; scalar conjugacy adds only quadratic terms. The epsilon grading and reflection symmetry justify the quadratic exceptional-value polynomial, and the nonzero first-row bridge gives the claimed factorial lower bound for absolute path weights without implying signed-column divergence. The complete-column logarithm cancellations, Goursat construction, finite-q logarithmic PDE, and full wall identity are consistent. The uniform axis-log hypothesis implies the stated conditional column estimate by the coefficient norm inequality and fixed coordinate losses. The nonessential literature discussion was checked through theorem search followed by the primary source: [Costabel–Dauge–Nicaise, Theorems 3.2 and 4.4](https://dauge.pages.math.cnrs.fr/publis/CoDaNi_2011_analytic.pdf) concern weighted regularity of existing solutions, as described. No mathematical computation was executed; the supplied implementation and boolean output were not used as premises. No critical errors, gaps, or hard-prohibition violations were found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

tokens used
121,626
{
  "verification_report": {
    "summary": "The proof passes sequential verification under the stated existing-origin and strict-slope hypotheses. The statement is self-contained. The statements of facts 652aba28e912217b, c3b12ad171482057, and 11da2d95328e9c19 support the cited formal constructions, cone inverses, coordinate changes, and reconstruction estimates; no prohibited conditional narrowing is inherited. Sections 1–2 establish the ordered right-division identity, uniqueness under unit lower left multiplication, and exact forced Schur equivalence, including the bottom compatibility conditions and shifted cutoff. Sections 3–8, Section 12, and clarification D provide the complete finite scalar recurrence, both nonresonant eliminations, and rational identities needed for the cubic obstruction. The displayed quotient audit cancels the fifth and fourth powers of p and the K-dependent cubic contributions, leaving the stated cubic coefficient; scalar conjugacy adds only quadratic terms. The epsilon grading and reflection symmetry justify the quadratic exceptional-value polynomial, and the nonzero first-row bridge gives the claimed factorial lower bound for absolute path weights without implying signed-column divergence. The complete-column logarithm cancellations, Goursat construction, finite-q logarithmic PDE, and full wall identity are consistent. The uniform axis-log hypothesis implies the stated conditional column estimate by the coefficient norm inequality and fixed coordinate losses. The nonessential literature discussion was checked through theorem search followed by the primary source: [Costabel–Dauge–Nicaise, Theorems 3.2 and 4.4](https://dauge.pages.math.cnrs.fr/publis/CoDaNi_2011_analytic.pdf) concern weighted regularity of existing solutions, as described. No mathematical computation was executed; the supplied implementation and boolean output were not used as premises. No critical errors, gaps, or hard-prohibition violations were found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
