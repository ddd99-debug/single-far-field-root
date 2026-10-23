# R26 — complete actual-covariance attempt and its unresolved lower bound

AUTHOR_RESEARCH. All new arguments below live inside this one attempt.
They have not passed the verifier and are not downstream facts.
The requested real coupling is not asserted.

## 0. Carrying sources and the fixed Hilbert structure

The accepted inputs are fact_id affc6ad13adab66d for the original source
L, physical parameter choices and residual scale; fact_id
be009316fe50f7a8 for the actual toroidal B,C,W,g, complete C Poisson
construction and continuation; and fact_id 9c6765dbbdd8695f for the full
fixed outgoing inverse, its complete sphere representation and the
actual ordinary shape derivative. Fresh native statement/proof
responses have been saved in sources/. Historical AUTHOR labels
inside accepted source text do not revoke native acceptance.

No mathematical assertion of R24, R25, N53, R41 or a helper is a
predecessor. In particular the R25 covariance bookkeeping used here
is reconstructed below. The proof reads only the indicated parts
of the accepted proofs; a full download is not represented as a
full reading of every appended argument.

Write inner products with the first entry conjugate-linear.
Every occurrence of X retains the entire complex FF4 and the precise
once-counted Cartesian-multiindex norm on A. Auxiliary rotation
projections below describe solutions or Fourier coefficients; they
do not average or replace this norm.

## 1. The original plane supplies a phase-good interval

Let c=c_del, already nonzero by affc, and set
h(x)=Re(conj(c)U_B(x)).
This is a real homogeneous Helmholtz solution on the connected G_B,
has trace zero on Sigma, and has normal derivative a_c=Re(conj(c)q).

Suppose a_c vanished on a nonempty open piece of Sigma. Extend h by
zero through a smaller such piece. In the distributional Green
formula, the interface terms are its zero trace and zero normal
derivative; thus the extension solves the homogeneous Helmholtz
equation. Interior regularity and analyticity make it zero in a
neighborhood of that piece. Unique continuation makes it zero in
G_B. The same mechanism is explicitly proved in accepted 9c's
fixed-domain foundation; no assumption about an independently
prescribed complex boundary density is involved.

But along x=t d, as t tends to positive infinity,
h(td)=Re(conj(c)exp(ikt))+O(t^-1).
There is a sequence tending to infinity on which the first term
equals |c|. This is a contradiction. Hence a_c cannot vanish on
an open wall piece. Axisymmetry makes it a function of theta, so
it cannot vanish on a meridional interval.

Given any nonempty band core, continuity supplies a smaller compact
interval I and a_*>0 such that |a_c|>=a_* on I. The same reasoning
applies to any fixed nonzero phase multiple of the original plane.
We need only the particular phase already selected by c_del.

This is a qualitative constant depending on the fixed actual data,
which is sufficient for the assigned scale. It changes neither
delta nor theta_star. It does not assert that a_c is nonzero at the
normal projection of ybar, that g=-delta q exactly, or that the
covariance itself has a favorable phase.

## 2. Fixed-sphere radiation estimates with every degree retained

Choose the auxiliary sphere S_R with R=60/k. It encloses both tori
and closure(A_plus), with positive gaps. This sphere is a device
for representing the complete exterior problems, not a replacement
observer or a new physical boundary.

Let h_l=h_l^(1), z=kR, and let Lambda_R^+ and Lambda_R^- be the
outgoing and incoming DtN operators. In spherical harmonics their
multipliers are
lambda_l^+=k h_l'(z)/h_l(z),
lambda_l^-=conj(lambda_l^+), l=0,1,... .                  (9)
The exact Wronskian gives
lambda_l^+-lambda_l^-=2i/[k R² |h_l(z)|²].               (10)

Here is a direct bound, using the finite formula already carried
inside accepted 9c Part I §0 and Appendix F:
h_l(z)=-i(2l-1)!! z^(-l-1) exp(iz) B_l(z),
B_l(z)=sum_{r=0}^l (-iz)^r/r!
                   product_{j=0}^{r-1} 2(l-j)/(2l-j).
For fixed z>0, all the products lie in [0,1]. For r<=l their
difference from 1 is at most r(r-1)/(2l), by bounding the sum
of their individual deficits. For r>l the missing exponential
tail is bounded by using r²/l>=1. Summing against |z|^r/r! gives
|B_l(z)-exp(-iz)|<=C_z/l.
Thus, for all sufficiently large l,
|h_l(z)| >= (1/2)(2l-1)!! z^(-l-1).                     (11)
The finitely many remaining denominators are nonzero by (10)'s
Wronskian derivation and are retained with enlarged constants.

Since (2l-1)!!>=l! and log(l!)>=l log l-l+1, the reciprocal in
(11) is at most C exp[-l log(l+2)+A(l+1)]. In particular, for
each fixed real s,t, on the full azimuthal sector |m| one has
|| (Lambda_R^+-Lambda_R^-) P_m ||_{H^s(S_R)->H^t(S_R)}
 <= C_{s,t} exp[-2m log(m+2)+A_{s,t}(m+1)].              (12)
Here P_m retains BOTH azimuthal characters ±m, and all spherical
degrees l>=m. This follows by taking the supremum of the exact
diagonal multipliers times the Sobolev weight (1+l)^(t-s).
For large m the factorial tail is decreasing after absorbing that
fixed polynomial weight; finitely many smaller m change only C.

No finite angular cutoff or large-k estimate is used. The physical
k is fixed; m tends to infinity. The auxiliary spherical harmonic
norms are used solely to estimate an operator on S_R.

The same exact outgoing expansion sends a trace t_lm on S_R to
FF4 coefficient 4pi(-i)^(l+1)t_lm/[k h_l(kR)] in a common
unit-sphere harmonic normalization. Changes from area-normalized
harmonics on S_R introduce only fixed R factors. The covariant
H²(S²) weights grow polynomially in l. Consequently
||F_{E_R^+t}||_{H²(S²)}
 <= C exp[-m log(m+2)+A(m+1)] ||t||_{H^(1/2)(S_R)}        (13)
for traces confined to |m|. Every degree l>=m and the entire FF4
are included. There is no assertion that an incoming solution
has this outgoing far-field convention.

## 3. Passing the radiation estimate through the ACTUAL B and C inverses

Fix E equal to B or C. Put Omega_E=B_R(0)\closure(E) and
V_E={v in H¹(Omega_E): v|partial E=0}.
Let A_E^+ and A_E^- be the two complete weak operators
A_E^±(u,v)=integral_Omega_E(grad u·grad conj(v)-k²u conj(v))
          -<Lambda_R^± gamma_R u,gamma_R v>.             (14)

Accepted 9c's fixed-inverse construction applies at this fixed R:
the Laplace sphere operator plus gradient form is coercive;
the mass and outgoing-minus-Laplace terms are compact; the full
imaginary flux and exterior uniqueness remove the kernel.
Hence A_E^+ is invertible. Complex conjugation gives the incoming
inverse A_E^-, with the same norm on the real-coefficient domain.
These are the ENTIRE fixed-domain inverses. Their norms may be
large, but they are fixed independently of m. The boundary, sphere
and equations are axisymmetric, so their exact solutions preserve
each azimuthal sector. This is a symmetry of the PDE and the
auxiliary H¹ space, not a rotational invariance assumption for X.

For smooth real Dirichlet data f in the cosine m sector write
u^+=E_E^+ f, u^-=E_E^- f=conj(u^+).
The difference w=u^+-u^- has zero trace on the whole inner wall.
Subtracting the two complete problems yields
A_E^+(w,v)=
 <(Lambda_R^+-Lambda_R^-) gamma_R u^-,
                                  gamma_R v>.           (15)
In particular
w=(A_E^+)^-1 gamma_R^*
              (Lambda_R^+-Lambda_R^-) gamma_R E_E^- f.   (16)
This displays the complete incoming solve, the exact sphere
difference, and the complete outgoing inverse. The identity is
used independently for B and C.

We need (16) for a meridional point source, not merely an H^(1/2)
boundary density. For E=B,C the real measure
mu^E_{m,theta} is defined by
mu^E_{m,theta}(test)=integral_0^(2pi)
                    cos(m psi) test(Y_E(theta,psi))dpsi.
Its total variation is at most 2pi, independent of m; its
j-th theta derivative is a distribution of fixed order j with
a bound independent of m on the corresponding C^j test norm.
Its outgoing field is exactly V^E_m(theta).

The actual Poisson kernel and its source derivatives are smooth
on S_R and on closure(A_plus), with uniform finite bounds at
every fixed derivative order. For C this is the complete Green
correction/DtN construction in be009 P§1. For B use exactly the
same construction with the fixed full inverse (14):
P^E_y(x)=partial_(nu_y) Phi_k(x-y)
          -Lambda_E^+[Phi_k(x-·)|partial E](y),           (17)
where Phi_k(x)=exp(ik|x|)/(4pi|x|).
At separated points the free data and every specified derivative
have finite Sobolev norms; the full fixed boundary solver and
elliptic regularity bound the second term. Differentiating (17)
in the source chart, followed by a sufficiently high Sobolev
embedding, proves each asserted finite bound. The incoming
kernel is its conjugate on real coordinates. The same argument
applies to an outer sphere trace with as many derivatives as
required. Thus
||gamma_R V^{E,±}_m(theta)||_{H^s(S_R)}<=C_s,
||partial_theta^j gamma_R V^{E,±}_m(theta)||_{H^s}<=C_{j,s} (18)
for every fixed j,s, uniformly in m and theta.

For precision at the singular boundary, approximate the meridional
delta in mu by real smooth mollifiers with uniformly bounded total
variation. Formula (18) and all separated field bounds pass to the
limit by the actual kernel representation. For each approximant
(15) holds. Its right side converges in the required sphere Sobolev
norm; the full inverse gives convergence of w in H¹(Omega_E).
The limiting difference is therefore precisely V^{E,+}_m-V^{E,-}_m,
with zero whole inner trace, even though each individual column
has a distributional boundary source. The argument also applies
after any fixed number of theta derivatives, by mollifying the
corresponding fixed-order source distribution and using (17).

Apply (12), (18), the bounded full inverse in (16), and fixed
interior elliptic estimates on nested neighborhoods of A_plus.
For any fixed j,
||partial_theta^j(V^{E,+}_m-V^{E,-}_m)||_{H²(A_plus)}
 <= C_j exp[-2m log(m+2)+A_j(m+1)].                       (19)
Since mu is real and uses cosine, this difference is 2i Im V^E_m.
This proves S(1) internally. The same proof on a compact collar
of Sigma for the C columns controls their imaginary boundary
trace there, because Sigma is separated from Gamma by the
original fixed delta.

Using (13) with (18) proves S(2). Kernel smoothing also proves
||partial_theta^j V^E_m||_{H²(A_plus)}
 +||partial_theta^j F_(V^E_m)||_{H²(S²)}<=C_j.             (20)
Constants include both complete fixed inverses and all source/
observer separations. They are unrelated to a microscopic inner
mouth radius or an unqualified n,h limit.

An important distinction is retained: Im V^E_m is a real standing
field, generally not outgoing. We estimate its physical volume
norm by (19). We estimate the genuine outgoing FF4 of V^E_m by
(13). Conjugating a field on real space is not conjugating its
outgoing FF4 while keeping the radiation condition unchanged.

## 4. Exact Fourier structure of the prescribed Cartesian H² norm

Let D_+=partial_x1+i partial_x2,
D_-=partial_x1-i partial_x2, and Delta_h=partial_x1²+partial_x2².
For a complex azimuthal character e^(ir phi), D_+ raises the
character to r+1 and D_- lowers it to r-1. This follows directly
from D_±=e^(±i phi)(partial_rho±i rho^-1 partial_phi).

Write < , >_A for the scalar L²(A) pairing. Direct expansion gives
the exact horizontal second-derivative identity
< u_xx,v_xx>_A+<u_xy,v_xy>_A+<u_yy,v_yy>_A
 = (3/16)(<D_+²u,D_+²v>_A+<D_-²u,D_-²v>_A)
   +(1/2)<Delta_h u,Delta_h v>_A
   +(1/16)(<D_+²u,D_-²v>_A+<D_-²u,D_+²v>_A).           (21)
For example u_xx=(D_+²u+2Delta_h u+D_-²u)/4,
u_yy=(-D_+²u+2Delta_h u-D_-²u)/4 and
u_xy=(D_+²u-D_-²u)/(4i); substituting proves every coefficient.

The zeroth and first derivative pairings, the zz term, and the
sum of xz and yz pairings preserve azimuthal order. The latter
sum equals
(1/2)(<D_+u_z,D_+v_z>_A+<D_-u_z,D_-v_z>_A).
The full covariant H² sphere pairing is rotation invariant, so
it also preserves azimuthal order. The last line of (21) is
therefore the only source of off-diagonal coupling, and its
shifts are exactly ±4.

For cosine modes with positive orders n,m, pairings may also
come from matching the negative characters: n+m=4 is a low-order
exception. For m>=5 only n=m-4,m,m+4 remain. Reflection x2↦-x2
preserves each Cartesian multiindex norm term and the sphere
norm; cosine and sine source columns are consequently X
orthogonal. All these conclusions follow from exact integration
in the actual norm. No averaged Sobolev norm is introduced.

Notice that the two last cross terms in (21) are sesquilinear
pairings of different derivatives. Their signs are not fixed
for two different fields. Positive definiteness for u=v does
not give pointwise positivity of a cross Poisson covariance.

## 5. The full actual covariance and its imaginary bound

The source-circle Fourier expansion, with physical-area
normalization, is
P^E_Y_E(theta,phi0)
 =V^E_0(theta)/(2pi)
  +(1/pi)sum_{m>=1}
       [cos(m phi0)V^E_m(theta)+sin(m phi0)W^E_m(theta)],  (22)
where W^E_m is defined by the analogous sine integral.
On the separated observer, the smooth source kernel gives
convergence with arbitrarily many fixed derivatives: integrate
by parts in psi any fixed number of times. Thus all subsequent
pairings and Fourier coefficient extractions are legitimate
limits of the full series, not controlled approximations by a
chosen finite list of angular modes.

At phi0=pi and phi0=0, subtracting (22) yields
P^C_ybar-P^C_Y_C(theta0,0)
 =-(2/pi)sum_{n>=1, n odd} U_n,
L_-=-(c/pi)sum_{n>=1, n odd} U_n.                         (23)
The passive source r_D P_Cg cancels by the exact half-turn,
since that field is axisymmetric. The half-turn sends each
Cartesian derivative to itself times a sign and preserves the
full sphere norm. It is an exact unitary involution of X.

For the B column at Y_B(theta,phi), use (22), reflection, and
(21). For odd m>=5 the m-th cosine coefficient of
<L_-,Obs P^B_Y_B(theta,phi)>_X is exactly
 -(conj(c)/pi²) Gamma_m(theta),
Gamma_m=sum_{n=m-4,m,m+4}<U_n,V^B_m(theta)>_X.             (24)
There are also the genuine low-order coefficients m=1,3.
They are neither deleted from b_Lminus nor used for a gain.

For n=m,m±4 decompose the volume fields into their real and
imaginary parts. In any derivative pairing
Im <u,v> = <Re u,Im v> - <Im u,Re v>,
where the pairings on the right are real L² pairings.
Equations (19)-(20), Cauchy-Schwarz, and the finite list of
derivatives in H²(A) give factorial decay of the imaginary
volume contribution. Differentiating in the B source theta
uses the same bounds. For the entire FF4 term use
|<F_(U_n),partial_theta^j F_(V^B_m)>_{H²(S²)}|
 <= ||F_(U_n)||_{H²} ||partial_theta^j F_(V^B_m)||_{H²};
(13) gives one factorial factor from each complete field.
The finite changes m→m±4 cost at most fixed polynomial factors
and an enlargement of the linear exponential constant.
Therefore
||Im Gamma_m||_Cj
 <= C_j exp[-2m log(m+2)+A_j(m+1)].                       (25)
This proves S(4) internally. It includes both full boundary
inverses, every observation derivative and every FF4 direction.

This is an ABSOLUTE estimate. It supplies no ratio
|Im Gamma_m|/|Re Gamma_m| at a point where the denominator
has not been bounded from below.

## 6. The real phase test and a physical profile if it succeeds

For any observed outgoing v define
b_v(y)=Re(q(y)<v,Obs P^B_y>_X).
The actual full kernel representation and the first-conjugate
inner product give, for real f,
(v,Kf)_R
 =Re integral_Sigma q(y)f(y)<v,Obs P^B_y>_X dS
 =integral_Sigma f b_v dS.                               (26)
The smooth separated kernel bounds from (17) justify the
integral and give every fixed Cj bound of b_v. The fixed
original q, not a conormal of D or C, occurs here.

Set Gamma_m=S_m+i T_m and conj(c)q=a_c+i b_c.
Then (24) and (26) give the exact coefficient
[b_Lminus]_(cos mphi)=-(a_c S_m-b_c T_m)/pi²
                   =-beta_m/pi².                       (27)

Fix the phase-good compact interval I from §1. For any one m,
||beta_m||_L²(I)
 >=a_*||S_m||_L²(I)-||b_c||_L∞(I)||T_m||_L²(I).            (28)
Equation (28) is the first exact lower comparison attempted.
The established internal upper bound (25) pays its second
term. Its first term is still missing. Merely observing that
a_c is nonzero and that each U_n is nonzero does not pay it.

If beta_m were known nonzero at some point, continuity would
allow zeta>=0, smooth and compactly supported in a meridional
interval on which beta_m is nonzero. Define
f_m=-zeta beta_m cos(m phi).
This is one real physical scalar height velocity on Sigma.
It is half-turn antisymmetric, so Kf_m is also antisymmetric,
and its pairing with L_+ vanishes in the exact X.
Ordinary Fourier orthogonality in the SURFACE INTEGRAL (26)
gives
(L,Kf_m)_R=(L_-,Kf_m)_R
 =(1/pi) integral J_B(theta) zeta(theta) beta_m(theta)² dtheta.
No orthogonality of unequal azimuthal fields in X is assumed.

The fixed torus metric has positive smooth coefficients and
rho>=24/k. Differentiating f_m in its fixed charts gives
||f_m||_Cj<=C_j(1+m)^j ||zeta beta_m||_Cj.
A fixed collar vector field
V(y+rN(y))=eta(r)f_m(y)N(y),
with eta real, supported in a width smaller than delta/8,
extends it to an actual ambient deformation. It is identity
near C and outside |x|<44/k. For sufficiently small real t,
I+tV is a global diffeomorphism by ||t DV||<1/2 and the
contraction argument; all legal CB connectedness and topology
are preserved. The gap remains positive. Accepted 9c gives
the derivative -Kf_m for the fixed original plane. Thus a
certified beta_m would supply the physical profile and all
finite Cj bounds demanded by the coupling question.

No beta_m has been certified nonzero. No t, new h, new n,
positive contraction angle or finite nonlinear step has been
selected. The R25 conditional residual ledger is not invoked
as a result of (25).

If b_Lminus vanished globally, (27) would imply
S_m=(b_c/a_c)T_m on I for every odd m>=5, hence
||S_m||_C0(I)<=C exp[-2m log(m+2)+A(m+1)].                 (29)
This is a necessary cancellation condition for the actual
minus annihilation. It is not a construction of such an
annihilator or a proof that the original source violates it.

## 7. Direct attempts to obtain the missing lower transfer

### 7.1. Nested-boundary energy: the exact positive quantity is diagonal

Let t_m(theta) cos(m phi) be the complete trace of U_m on
Sigma. This is smooth because the C source is separated
from B. Uniqueness in G_B gives
U_m=E_B^+[t_m(theta)cos(m phi)]
   =integral J_B(theta)t_m(theta)V^B_m(theta)dtheta
on the observer and in its full FF4. Therefore, with
D_m(theta)=<U_m,V^B_m(theta)>_X,
integral J_B t_m D_m dtheta=||U_m||_X²>0.                (30)
The strict nonzero follows from exterior uniqueness and the
nonzero distributional C boundary trace of U_m.

This is an actual PDE identity, not an assumption about the
range of real shape data. It incorporates the complete B
inverse and the actual C field. The imaginary part of t_m
is factorially small by (19) on a collar of Sigma; the
imaginary part of D_m is factorially small by §5. Taking
real parts in (30) yields
integral J_B Re(t_m) Re(D_m)
 =||U_m||_X²+integral J_B Im(t_m) Im(D_m).                 (31)
Equation (31) does NOT yet give a relative lower bound:
one needs a lower bound for ||U_m|| compared with the
factorial remainder, as well as propagation to the phase-good
interval when using a pointwise or local test.

Even granting those two additional lower steps would control
only D_m. The actual coefficient (24) is
Gamma_m=D_m+<U_(m-4),V^B_m>_X+<U_(m+4),V^B_m>_X.         (32)
Integrating (32) against the same t_m gives
||U_m||_X²+<U_(m-4),U_m>_X+<U_(m+4),U_m>_X,
not just its positive first term. The two cross terms are
precisely the last line of (21). Neither (30), positivity
of the X norm, nor bounded invertibility of E_B supplies
their signed comparison. Dropping them would solve a
different observer problem.

I also tested the idea of summing (30) over a high-frequency
block. The cutoff introduces couplings across the block's
two edges. Positivity of the full Gram form controls a
quadratic sum, whereas annihilation asks for every linear
row sum (32). No bound for the edge terms or a source-specific
noncancellation estimate was obtained. This does not prove
that such a bound is false.

### 7.2. Positive high-mode scalar Green kernel: two unpaid replacements

In cylindrical coordinates a mode u(rho,z)cos(m phi) obeys
[-partial_rho²-rho^-1 partial_rho-partial_z²
                  +m²/rho²-k²]u=0.                    (33)
On the bounded meridional region inside S_R, if m>kR then
the potential is positive wherever rho>0. With zero
Dirichlet data on an artificial outer sphere and
nonnegative inner Dirichlet data, testing the negative
part in the rho-weighted energy proves nonnegativity;
interior strong maximum principles give positivity for
a nonzero datum. Positive smooth approximants to a
meridional boundary delta lead to the corresponding
positive truncated Poisson column. One can use small
balls away from the axis to seek exponential-in-m lower
propagation along a fixed fluid path.

That is a real scalar positivity mechanism, but it does
not directly give (28) for the actual problem. If V_m^D
denotes this Dirichlet-truncated column, the actual
difference V^E_m-V_m^D has zero data on partial E and
the NONZERO actual trace gamma_R V^E_m on S_R. This
difference is a real as well as an imaginary correction.
The outgoing/incoming identity (16) bounds the latter;
it does not bound the former relative to V_m^D.
Changing to the zero-outer-Dirichlet operator without
paying this real comparison is an invalid transfer.

A more distant auxiliary sphere can reduce that trace
using exact Hankel ratios. To turn this into a useful
lower comparison still requires a quantitative lower
bound for the positive truncated column on the same
region. More importantly, even a positive REAL physical
column would not make all derivative cross terms in
(21) positive, nor remove (32)'s two neighbors. The
attempt supplies no estimate for that derivative-weighted
composed lower signal.

This is why a scalar maximum principle or a free Green
lower bound was not promoted to the requested statement.
The issue is not an unaccounted tiny imaginary free
kernel: (25) now includes the actual inverses. It is the
signed real composed covariance that remains unbounded
from below.

### 7.3. Source-specific incoming/Cauchy test

The original point column has a nonzero singularity at
ybar on Gamma, while its half-turn partner has a
different support. This proves L_- is not zero by
the accepted boundary delta traces and exterior unique
continuation. It does not prove that the REAL adjoint
at B is nonzero.

For this target the adjoint boundary function is exactly
a_Lminus(y)=conj(<L_-,Obs P^B_y>_X).
The point source is separated from the observer and B.
This expression is smooth on all of Sigma, with every
fixed source derivative bounded by (17). Thus the
original C boundary singularity has already been
propagated through a separated observer covariance.

The putative zero pairing condition is only
Re(q conj(a_Lminus))=0.
It is a single real relation between two nonzero
boundary functions; it is not both Dirichlet and
Neumann data equal to zero for a homogeneous field.
Applying zero-Cauchy-data uniqueness to it would be
invalid. The actual incoming argument gives (25),
and the ORIGINAL plane gives §1, but their conjunction
only reaches (29).

To obtain a contradiction one would need a lower
transfer of the C point singularity into some real
Gamma_m on the phase-good band, or an explicit
finite-mode/symmetry pairing. No such transfer was
derived. This remains a source-specific failure:
no general classification of weighted annihilators
has been attempted or assumed.

## 8. Result, countertesting scope, and nonlinear boundary

The concrete lower test (28) has been tried through
the nested-boundary energy and scalar positive
truncation/source-Cauchy mechanisms. The calculations
show why each available positive statement falls short
of the signed full-X coefficient. No actual torus
counterexample to (28), and no proof of (28), was found.

The relevant stress test was to retain all terms in
(21), (30) and the exact difference from the truncated
boundary problem. It refutes the PROPOSED IDENTIFICATION
of those simpler positive quantities with Gamma_m.
It does not refute the actual coupling conjecture.
No new abstract smoothing-operator counterexample is
introduced, and the R25 abstract example is not used
as a physical obstruction.

The new author-level content is the complete inverse
radiation transfer (15)-(25), the actual plane phase
test, and the exact remaining finite-neighbor lower
condition. All are kept inside this one unfinished
consumer, not split into easy-to-submit facts.

The R25 nonlinear ledger would require a nonzero
actual signal before its angle, physical height and
net residual fraction can be fixed. That premise is
still absent. In particular a tiny d_n component,
a nonzero free Green coefficient, a positive scalar
Dirichlet Green kernel, or finite Cj forward bounds
does not pay the original s² leading target.

No original parameter, delta, source point, norm,
physical positive h or finite design was changed.
J0 is still unproved; the even component is not
eliminated by failure to settle the minus branch.
There is no mathematical impossibility claim,
full H, geometric escape, exact endpoint or new fact.

