started_at_utc: 2026-10-11T09:17:00.293289+00:00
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
session id: 01a12a40-53ed-7f70-a2b1-882203eff448
--------
user
Run_id: 20261011T091700Z_a931dff247be. Statement: # Complete formal solution space above a separated resonance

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
. Proof:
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


Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T091700Z_a931dff247be/verification.json.
codex
I’ll use the three required verification skills in order, check the cited fact, and write the verdict JSON to the specified path.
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
/bin/bash -lc "pwd; rg --files -g 'AGENTS.md' -g 'GUIDANCE.md' -g '9186596065d1c965.md' -g 'glossary.json' -g 'SKILL.md' . ../fact_graph ../expert_guidance .agents /home/ddd/src/Pharos/agents/skills/verify" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
../fact_graph/facts/9186596065d1c965.md
/home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md
/home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md
/home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md
../expert_guidance/GUIDANCE.md

exec
/bin/bash -lc 'cat ../fact_graph/facts/9186596065d1c965.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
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
/bin/bash -lc "rg --files -g 'AGENTS.md' -g 'verifier.md' /home/ddd/src/Pharos/agents /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
/home/ddd/src/Pharos/agents/contracts/verifier.md

codex
The cited fact provides the required recurrence and conditional compactness result, with matching hypotheses. The resonance calculation and Fourier support argument check out so far; I’m now checking the factorial estimate and the completeness claim.
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/contracts/verifier.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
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
The checks are complete. The factorial estimate closes with a constant independent of the leading degree, and successive leading-term subtraction accounts for every formal solution. I found no errors or gaps and am writing the verification JSON.
apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T091700Z_a931dff247be/verification.json
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T091700Z_a931dff247be/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T091700Z_a931dff247be/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..f7511c1a0fee96e7d7a8f0c351a40f3fc6a7681f
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T091700Z_a931dff247be/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the proof sequentially through all seven sections. The canonical inversion, wall compatibility calculation, triangular construction, Fourier support induction, and spectral multiplier estimate establish existence and uniqueness within the stated cone while retaining all actual periodic kernels. The coefficient majorants close the stated Gevrey-one bound with constants independent of n for fixed data and delta. Successive leading-term subtraction proves completeness and uniqueness of the seed expansion, and the isolated seed frequencies justify the conditional divergence example. Native fact 9186596065d1c965 was read: its recurrence and conditional compact-space obstruction apply with matching hypotheses, and its statement introduces no prohibited unproven narrowing. No external-paper citations require checking. The statement is self-contained, and the conclusions respect the distinctions between formal solutions, convergence, actual germs, and physical scattering. No critical errors, gaps, or hard-prohibition violations were found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T091700Z_a931dff247be/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T091700Z_a931dff247be/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..f7511c1a0fee96e7d7a8f0c351a40f3fc6a7681f
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T091700Z_a931dff247be/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the proof sequentially through all seven sections. The canonical inversion, wall compatibility calculation, triangular construction, Fourier support induction, and spectral multiplier estimate establish existence and uniqueness within the stated cone while retaining all actual periodic kernels. The coefficient majorants close the stated Gevrey-one bound with constants independent of n for fixed data and delta. Successive leading-term subtraction proves completeness and uniqueness of the seed expansion, and the isolated seed frequencies justify the conditional divergence example. Native fact 9186596065d1c965 was read: its recurrence and conditional compact-space obstruction apply with matching hypotheses, and its statement introduces no prohibited unproven narrowing. No external-paper citations require checking. The statement is self-contained, and the conclusions respect the distinctions between formal solutions, convergence, actual germs, and physical scattering. No critical errors, gaps, or hard-prohibition violations were found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T091700Z_a931dff247be/verification.json' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "Verified the proof sequentially through all seven sections. The canonical inversion, wall compatibility calculation, triangular construction, Fourier support induction, and spectral multiplier estimate establish existence and uniqueness within the stated cone while retaining all actual periodic kernels. The coefficient majorants close the stated Gevrey-one bound with constants independent of n for fixed data and delta. Successive leading-term subtraction proves completeness and uniqueness of the seed expansion, and the isolated seed frequencies justify the conditional divergence example. Native fact 9186596065d1c965 was read: its recurrence and conditional compact-space obstruction apply with matching hypotheses, and its statement introduces no prohibited unproven narrowing. No external-paper citations require checking. The statement is self-contained, and the conclusions respect the distinctions between formal solutions, convergence, actual germs, and physical scattering. No critical errors, gaps, or hard-prohibition violations were found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T091700Z_a931dff247be/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T091700Z_a931dff247be/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..f7511c1a0fee96e7d7a8f0c351a40f3fc6a7681f
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T091700Z_a931dff247be/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the proof sequentially through all seven sections. The canonical inversion, wall compatibility calculation, triangular construction, Fourier support induction, and spectral multiplier estimate establish existence and uniqueness within the stated cone while retaining all actual periodic kernels. The coefficient majorants close the stated Gevrey-one bound with constants independent of n for fixed data and delta. Successive leading-term subtraction proves completeness and uniqueness of the seed expansion, and the isolated seed frequencies justify the conditional divergence example. Native fact 9186596065d1c965 was read: its recurrence and conditional compact-space obstruction apply with matching hypotheses, and its statement introduces no prohibited unproven narrowing. No external-paper citations require checking. The statement is self-contained, and the conclusions respect the distinctions between formal solutions, convergence, actual germs, and physical scattering. No critical errors, gaps, or hard-prohibition violations were found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

codex
{
  "verification_report": {
    "summary": "Verified the proof sequentially through all seven sections. The canonical inversion, wall compatibility calculation, triangular construction, Fourier support induction, and spectral multiplier estimate establish existence and uniqueness within the stated cone while retaining all actual periodic kernels. The coefficient majorants close the stated Gevrey-one bound with constants independent of n for fixed data and delta. Successive leading-term subtraction proves completeness and uniqueness of the seed expansion, and the isolated seed frequencies justify the conditional divergence example. Native fact 9186596065d1c965 was read: its recurrence and conditional compact-space obstruction apply with matching hypotheses, and its statement introduces no prohibited unproven narrowing. No external-paper citations require checking. The statement is self-contained, and the conclusions respect the distinctions between formal solutions, convergence, actual germs, and physical scattering. No critical errors, gaps, or hard-prohibition violations were found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T091700Z_a931dff247be/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T091700Z_a931dff247be/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..f7511c1a0fee96e7d7a8f0c351a40f3fc6a7681f
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T091700Z_a931dff247be/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the proof sequentially through all seven sections. The canonical inversion, wall compatibility calculation, triangular construction, Fourier support induction, and spectral multiplier estimate establish existence and uniqueness within the stated cone while retaining all actual periodic kernels. The coefficient majorants close the stated Gevrey-one bound with constants independent of n for fixed data and delta. Successive leading-term subtraction proves completeness and uniqueness of the seed expansion, and the isolated seed frequencies justify the conditional divergence example. Native fact 9186596065d1c965 was read: its recurrence and conditional compact-space obstruction apply with matching hypotheses, and its statement introduces no prohibited unproven narrowing. No external-paper citations require checking. The statement is self-contained, and the conclusions respect the distinctions between formal solutions, convergence, actual germs, and physical scattering. No critical errors, gaps, or hard-prohibition violations were found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

tokens used
46,710
{
  "verification_report": {
    "summary": "Verified the proof sequentially through all seven sections. The canonical inversion, wall compatibility calculation, triangular construction, Fourier support induction, and spectral multiplier estimate establish existence and uniqueness within the stated cone while retaining all actual periodic kernels. The coefficient majorants close the stated Gevrey-one bound with constants independent of n for fixed data and delta. Successive leading-term subtraction proves completeness and uniqueness of the seed expansion, and the isolated seed frequencies justify the conditional divergence example. Native fact 9186596065d1c965 was read: its recurrence and conditional compact-space obstruction apply with matching hypotheses, and its statement introduces no prohibited unproven narrowing. No external-paper citations require checking. The statement is self-contained, and the conclusions respect the distinctions between formal solutions, convergence, actual germs, and physical scattering. No critical errors, gaps, or hard-prohibition violations were found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
