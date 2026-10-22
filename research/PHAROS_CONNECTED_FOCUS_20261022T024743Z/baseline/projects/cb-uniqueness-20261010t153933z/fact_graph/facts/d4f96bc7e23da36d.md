---
fact_id: d4f96bc7e23da36d
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: [652aba28e912217b, c3b12ad171482057, 11da2d95328e9c19]
glossary_introduces: {}
external_refs: []
---

## statement
# Complete right reduction, its cubic method obstruction, and exact scalar branch organization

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

## proof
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

## intuition
The unique fully reduced rows still have a cubic obstruction; the complete signed columns retain cancellations involving both nonresonant characters. An exact scalar Goursat logarithm organizes the surviving analytic question without assuming its solution.
