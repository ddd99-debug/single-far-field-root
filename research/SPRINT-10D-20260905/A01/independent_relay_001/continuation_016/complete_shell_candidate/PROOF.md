# Complete shell and mismatch research candidate M94

All claims below are scoped. No complete original uniqueness proof or physical counterpair is claimed.

# Complete bound source: .runtime\generation\results\relay001\continuation_016\PROOF.md

# Incoming-spectrum construction attempt and its exact scope

RH_MODE=RETHLAS_ONLY. History visibility: current input; selected complete
references exposed only after the timestamped native preliminary judgment;
public primary literature; fresh work in this lane. Requested mathematical
roles: gpt-6-astra / ultra. Effective backend identity: UNVERIFIED.

This is an author research checkpoint, not a proof of either original
alternative. The main target is reproduced verbatim at the end of blueprint.md.
The controller owns separate fresh verification; no verifier acceptance is
asserted here. Priority is not claimed for the spectral observations.

# Definitions and foundational dependencies

Throughout, k and d are precisely the prescribed positive real number and
unit direction. Write p(x)=exp(ik d·x), U_D=p+s_D, and normalize
s_D(r theta)=exp(ikr)F_D(theta)/r+O(r^-2). The error is uniform in real theta.
An obstacle always has the original smooth one-sided boundary and connected
individual exterior; it and its boundary need not be connected.

The following standard foundations are used with these exact scopes.

* Exterior Rellich uniqueness: an outgoing Helmholtz solution outside a ball
  with zero far field vanishes outside that ball. Unique continuation then
  gives equality on the connected component under consideration, and only
  on that component. A direct proof projects onto orthonormal spherical
  harmonics: radiation selects h_l^(1)(kr); its nonzero leading coefficient
  makes every radial coefficient zero. The full statement and this proof
  were read in David Colton, *Inverse Acoustic and Electromagnetic Scattering
  Theory*, MSRI Publications 47 (2003), Theorem 3.1,
  paper_id=Colton-MSRI47-2003, arXiv id=not applicable. Its connected-exterior
  conclusion is instantiated separately on the unbounded common component.
* A distributional solution of Delta+k^2 on an open set is analytic; on a
  connected open set, vanishing on a nonempty open subset implies vanishing
  everywhere. The assertions apply to real and imaginary components.
* Smooth exterior Dirichlet solutions have continuous zero trace and smooth
  Cauchy data on each original smooth boundary. Zero extension across that
  boundary lies in H1 locally. We use the Sobolev chain rule, approximation
  in H1_0, Plancherel, Bessel's inequality, and the variational min-max
  definition of Dirichlet eigenvalues on bounded open sets. No smooth trace
  theorem on a possibly irregular mismatch boundary is assumed.

The selected local_fiber and data_radius proofs supplied a useful complete
restriction argument; it is restated below. Their verdicts and their proposed
compactness conclusions are not premises. The spatial_boundary package
disclosed that the independently chosen stress approach was duplicate work.
That route was closed rather than promoted or reaudited.

# Lemma 1: a plane-wave total field cannot have constant complex phase locally

## statement

Let G be a connected exterior open set containing the complement of a ball.
Suppose U solves Helmholtz in G and
U(x)=c exp(ik d·x)+O(1/|x|), uniformly at infinity, where c is a nonzero
complex constant. Then Re U and Im U are linearly independent over R on
every nonempty open subset of G.

## proof

A nontrivial real linear relation would say Im(z U)=0 on that subset for
some nonzero complex z. This real Helmholtz solution vanishes throughout G
by unique continuation. But along x=r d it equals
Im(z c exp(ikr))+O(1/r). There is a sequence r tending to infinity along
which the first term equals |zc|, a contradiction. In particular no
constant-phase interior eigenfunction can agree with a physical total field
on an exterior open set. This argument also applies to an incident field
c p plus any fixed finite spherical standing-wave sum, since the latter
is O(1/r). It does not say that that modified incidence is the original one.

# Lemma 2: two independent eigenfunctions on every nonempty filled mismatch

## statement

For an original equal-data pair, let E be the unbounded component of
G_1 intersect G_2 and set C_j=G_j\closure(E). Every nonempty connected
component Q of either C_j is bounded and carries at least two linearly
independent real H1_0(Q) eigenfunctions of -Delta at eigenvalue k^2.
For a distinct pair at least one such Q exists. No regularity of partial Q
is asserted.

## proof

Outside a ball containing both obstacles, the common exterior is connected
and its scattered fields agree by Rellich. Continuation gives U_1=U_2 on E.
The boundary of E is contained in the union of the two original boundaries:
away from that union, a small ball is either within an obstacle or within
one common-exterior component, so cannot cross partial E.

Extend U_j by zero into closure(D_j), obtaining continuous local H1 V_j.
On partial E its value is zero: on its own boundary this is the prescribed
trace; at a point on the other boundary in G_j, take limits from E and
use U_1=U_2. Hence V_j vanishes on partial C_j and on partial Q.
Also Q is bounded since all sufficiently distant points belong to E.

Here is the full restriction justification. For epsilon>0 the set
{x in Q: |V_j(x)|>=epsilon} is compactly contained in Q, by boundedness,
continuity and the zero boundary value. The truncation
(1-epsilon/|V_j|)_+ V_j on Q, extended by zero, can be multiplied by a
smooth cutoff in Q equal to one on that set. It is therefore in H1_0(Q).
Its gradients converge to those of V_j on Q, by the Lipschitz chain rule
and dominated convergence; the gradient of each real component of an H1
function is zero almost everywhere on its zero level set. Thus these
truncations converge in H1 to U_j on Q extended by zero. This establishes
H1_0 membership without a trace theorem for Q.

Both real components satisfy the weak Helmholtz equation on Q. They are
independent there by Lemma 1 applied in the original connected G_j. They
are therefore two independent real Dirichlet eigenfunctions. Finally,
D_other\closure(D_j) is contained in C_j. Distinct smooth one-sided
obstacles, being regular open, have at least one nonempty such difference.
This proves the last assertion. Bounded common-exterior cavities may be
part of Q; Q is not silently replaced by a symmetric difference.

# Proposition 3: an original-class spectral volume obstruction

## statement

Each Q in Lemma 2 satisfies

    |Q| >= C_k := 12 pi^2 (3/5)^(3/2) / k^3.

More generally, a bounded open Q carrying m real orthonormal H1_0(Q)
eigenfunctions at the same eigenvalue k^2 has volume at least
6 pi^2 m (3/5)^(3/2)/k^3. This is a nonsharp necessary condition, not a
uniqueness conclusion or a volume estimate on arbitrary symmetric differences.

## proof

Orthonormalize the eigenfunctions and extend each by zero. With the unitary
Fourier transform define g(xi)=sum_{j=1}^m |hat w_j(xi)|^2. Plancherel and
the weak energy identity give integral g=m and integral |xi|^2 g=m k^2.
Bessel's inequality in L2(Q), applied to exp(i xi·x), gives the pointwise cap

    0 <= g(xi) <= c := |Q|/(2 pi)^3.

Choose R so c |B_R|=m. Put g_0=c 1_(B_R). Inside the ball both
(|xi|^2-R^2) and g-g_0 are nonpositive; outside both are nonnegative.
Consequently integral (|xi|^2-R^2)(g-g_0)>=0. Their equal masses imply

    m k^2 >= integral |xi|^2 g_0 = (3/5) m R^2.

Since R^3=6 pi^2 m/|Q|, rearranging proves the general assertion. Lemma 2
permits m=2. No numerical computation or imported sharp spectral inequality
is needed. Two eigenfunctions, rather than merely one complex function,
are crucial to this factor of two.

# Lemma 4: exact radial counterpair under an auxiliary incident wave

## statement

Use dimensionless radial coordinate r=k|x| and let a>0, b=a+pi. For the
incident standing wave j_0(r)=sin(r)/r, the balls of radii a/k and b/k
have exactly the same outgoing scattered field. Their common total field
outside the smaller ball is

    U_0(r)=exp(-ia) sin(r-a)/r,
    s_0(r)=-sin(a) exp(i(r-a))/r.

These are legitimate scattering solutions on the complete individual
exteriors, but their incident wave is not p. They are not alternative B.

## proof

The radial Helmholtz equation is u''+2u'/r+u=0 in dimensionless variables.
Both displayed terms solve it for r>0, and subtraction gives
U_0-j_0=s_0 by the addition formula for sin. The scattered term is a
single outgoing spherical wave. Both boundary values are zero, and the
two balls are bounded, open, smooth, with connected exteriors. Exterior
uniqueness identifies the fields. At fixed physical k the far field is
-sin(a)exp(-ia)/k for both balls. The singularity at the origin lies
inside both obstacles, so no incorrect PDE domain is being substituted.
The sole terminal admissibility failure is the prescribed illumination.

# Proposition 5: the radial seed cannot be smoothly turned into the plane wave

## statement

Take a=pi/2 and b=3pi/2 in Lemma 4. There is a C1 geometric neighbourhood
of this ordered pair of strictly nested balls such that no pair in that
neighbourhood has equal far fields for the incidence

    I_epsilon=(1-epsilon)j_0(k|x|)+epsilon p(x),  real epsilon != 0.

In particular this construction cannot start a smooth homotopy to the
original incidence. No neighbourhood uniform over arbitrary geometries
or eigenvalue multiplicities is asserted.

## proof

On the shell a<r<b, separate spherical harmonics and put z=r u_l. Its
radial operator is -z''+l(l+1)z/r^2 on (a,b), with zero endpoints.
For l=0 the first eigenvalue is 1 and the next is 4. For l>=1,
one-dimensional Poincare and r<=b give a first eigenvalue at least
1+2/b^2. Thus the physical shell has first eigenvalue k^2, simple, and
second eigenvalue at least k^2+8k^2/(9pi^2).

Small C1 diffeomorphisms T of the closed shell preserve a strict lower
bound lambda_2(T shell)>k^2. Explicitly, if ||DT-I||<=delta<1, pullback
of Rayleigh quotients bounds every eigenvalue from below by
(1-delta)^3/(1+delta)^5 times the original eigenvalue. This follows from
the determinant bounds and the singular-value bounds on DT and its inverse;
min-max transfers the estimate to lambda_2. Choose delta small enough
that the displayed second-eigenvalue gap remains positive. Close smooth
normal graphs of the two separate spheres admit such a shell map and
remain strictly nested.

If their far fields agreed for I_epsilon, the smaller obstacle's total
field would be a nonzero Dirichlet eigenfunction on the intervening shell.
It has asymptotic epsilon p+O(1/|x|). Lemma 1 would give two independent
real eigenfunctions at k^2, implying lambda_2<=k^2. This contradicts the
gap. This proof uses the actual physical PDE on each exterior for the
stated modified incidence, not a generic interior eigenfunction.

# Proposition 6: the explicit infinite-mode failure of the same radial homotopy

## statement

Even a formal first derivative of that radial construction toward p forces
nonsmooth wall heights. Every isolated angular mode can be matched, but
the height coefficients grow faster than any polynomial in the degree.
Therefore the modewise solution is not a distribution on the sphere.

## proof

All heights below are dimensionless: a perturbed physical radius is
(a+epsilon H_a(theta))/k. A hypothetical derivative W has m=0 component

    W(r,t)=sum_l [B_l j_l(r)+c_l h_l^(1)(r)] P_l(t),
    B_l=(2l+1)i^l,   l>=1,   t=theta·d.

The degree-zero difference p-j_0 has no bearing on the argument. Possible
nonaxisymmetric heights have separate homogeneous angular equations; their
addition cannot alter these necessary axisymmetric coefficients.

Taylor expansion of the two moving zero boundary values gives
W(a)=-exp(-ia)H_a/a and W(b)=exp(-ia)H_b/b. Thus Im(exp(ia)W) is zero
on both spheres. In every degree l>=1 the shell has no eigenvalue 1, by
the preceding radial estimate, so this imaginary component is identically
zero in that sector. Writing h_l=j_l+i y_l and
alpha_l=Re(exp(ia)B_l), beta_l=Im(exp(ia)B_l) forces

    c_l=-i exp(-ia) beta_l,
    exp(ia)W_l=alpha_l j_l+beta_l y_l,
    H_(a,l)=-a[alpha_l j_l(a)+beta_l y_l(a)],
    H_(b,l)= b[alpha_l j_l(b)+beta_l y_l(b)].

These equations solve each fixed degree exactly. At a=pi/2 and even l,
alpha_l=0 and |beta_l|=2l+1. In this case y_0(a)=0, y_1(a)=-1/a,
y_2(a)=-3/a^2. The recurrence y_(l+1)=(2l+1)y_l/a-y_(l-1) shows
inductively for l>=2 that y_l<0, |y_l|>|y_(l-1)|, and
|y_(l+1)| >= (l/a)|y_l|, using a<2. Therefore

    |H_(a,l)| >= 3(2l+1)(l-1)! / a^(l-1),  even l>=2.

Spherical harmonic coefficients of a distribution on a compact sphere
grow at most polynomially; this follows directly from finite distributional
order and the polynomial derivative bounds for the harmonics. The
Legendre normalization changes these bounds only by polynomial factors.
Hence no smooth real height, or even distributional height, has the
required coefficients. Also c_l=-B_l on even degrees, so the corresponding
outgoing far-field coefficients do not belong to L2. No convergent physical
outgoing derivative is hidden in this formal series.

The executable Decimal calculation reproduces the factorial growth, but
the recurrence inequality is the proof. It is false to infer a smooth
all-mode solution merely from solvability in every finite collection of
degrees. That is the exact implication this construction refutes.

# Lemma 7: changing only the radii cannot solve the original problem

## statement

Two concentric nonempty balls have identical full complex far fields for
the original p only if their radii are equal.

## proof

The plane-wave expansion has nonzero degree-zero and degree-one
coefficients. For a dimensionless sphere radius x, each scattered
coefficient is -B_l j_l(x)/h_l(x). Since h_l has no positive real zero,
equality of the original far fields forces equality of these ratios for
l=0,1. For real x, 2j_l/h_l=1+bar h_l/h_l. The exact formulas

    h_0(x)=-i exp(ix)/x,
    h_1(x)=-exp(ix)(1+i/x)/x

give bar h_0/h_0=-exp(-2ix) and
bar h_1/h_1=exp(-2ix)(x-i)/(x+i). Degree zero fixes exp(-2ix);
degree one then fixes (x-i)/(x+i), an injective function of positive
real x by cross multiplication. Thus the radii are equal. This is a
scoped physical obstruction, not a reduction of the original class to balls.

# Lemma 8: an exact seed that survives the multiplicity countertest

## statement

Let alpha and beta be the first two positive roots of j_1(r), equivalently
tan(r)=r in (pi,3pi/2) and (2pi,5pi/2). Choose real unit vectors e_1,e_2
perpendicular to the fixed d and to each other, and define

    I_0(x)=j_1(k|x|) [(x·e_1)+i(x·e_2)]/|x|.

This is an entire Helmholtz field. Both balls of radii alpha/k and beta/k
have exactly zero scattered field for this same incident wave. Their
intervening shell has eigenvalue k^2 of multiplicity three. I_0 does not
have constant complex phase there. Again this is an auxiliary incident
wave and is not a counterexample to the original target.

## proof

The identity I_0=-k^-1(partial_(e1)+i partial_(e2))j_0(k|x|) proves the
PDE and the removable value at the origin. On each sphere the radial
factor is zero, so the scattered field is identically zero on its full
connected exterior. Smoothness, boundedness and both complete boundary
conditions hold exactly.

The roots exist and are unique in the stated intervals since tan(r)-r
is strictly increasing there, with negative value at the left endpoint
and tending to infinity at the right endpoint. No positive j_1 zero
precedes alpha or lies between alpha and beta. At a root j_1'=cos(r)!=0.
Also beta-alpha=pi+arctan(beta)-arctan(alpha) lies in (pi,2pi).

In the separated shell operator -z''+l(l+1)z/r^2, the l=1 solution
z=r j_1(r) has no interior zero, so it is a first radial eigenfunction
at 1. For example, the identity
integral [|f'|^2+(2/r^2-1)|f|^2]=integral z^2 |(f/z)'|^2
first for compact tests and then by density proves its ground-state
property; the equality case is one-dimensional. For l>=2 the potential
increases by a strictly positive quantity, so no eigenvalue there equals
1. In l=0, the first eigenvalue (pi/(beta-alpha))^2 is below 1 and the
second is above 1. The l=1 harmonic space has dimension three. Thus the
multiplicity is exactly three. Values on the e_1 and e_2 axes exhibit
independent real and imaginary parts of I_0.

This explicitly defeats an attempted repair based only on excluding
constant-phase or simple eigenfields. It does not satisfy the original
incoming-wave hypothesis: I_0=O(1/|x|) and contains incoming spherical
components as well as outgoing ones.

# Construction attempt 9: the multiple-eigenshell all-mode problem

## hypotheses and exact necessary equations

Try to deform both real smooth spherical walls while changing illumination
by I_epsilon=(1-epsilon)I_0+epsilon p. Only epsilon=1 would recover the
original incident field; the incoming part of I_0 cannot be absorbed into
an outgoing scattered field. All k values stay fixed. Coordinates here
are merely the orthonormal basis (e_1,e_2,d) at that prescribed d and the
dimensionless r=k|x|; a dimensionless height H corresponds to H/k physically.

Suppose a differentiable equal-data family of this form exists near zero,
with dimensionless real wall heights H_alpha,H_beta and differentiable
outgoing scattered fields. Their derivatives have the same far field,
so Rellich makes the outgoing derivative common for r>beta. Continuation
on the nested base exteriors gives one W=p-I_0+s^(1) for r>alpha. Taylor
expansion at the two zero walls requires

    W(r,theta,phi)=-j_1'(r) sin(theta) exp(i phi) H_r(theta,phi),
    r=alpha,beta.                                      (T)

No sufficiency or nonlinear existence theorem is hidden in this Taylor
statement. It is necessary for the particular C1 construction attempted.

Let W_0 be the m=0 azimuthal component and W_2 exp(2i phi) its m=2
component. Since H_r is real and j_1'(r) is real, (T) implies

    W_2(r,t)=conjugate(W_0(r,t)),  r=alpha,beta,  t=cos(theta).  (C)

The actual plane forcing is entirely in m=0; the term -I_0 is in m=1
and vanishes on both base walls. Consequently put

    W_0(r,t)=exp(irt)+sum_(l>=0) c_l h_l(r)P_l(t),
    W_2(r,t)=sum_(l>=2) e_l h_l(r)P_l^2(t),
    P_l^2(t)=(1-t^2)P_l''(t).                           (S)

Here h_l is the outgoing spherical Hankel function, and the superscript
2 on P_l^2 means associated Legendre order, not a square. The superscript
on W_2 labels the azimuthal mode. No finite expansion is an original plane
wave or a full solution of (C).

The exact polynomial identity

    P_l^2=-l(l-1)P_l+2 sum_(j<=l-2, l-j even)(2j+1)P_j    (L)

follows from the Legendre ODE and the telescoping derivative recurrence
P'_(l+1)-P'_(l-1)=(2l+1)P_l. It is also checked with Fraction arithmetic
for degrees 2 through 30 in the source code; the recurrence proves all
degrees. Under rapid coefficient decay, substituting (S) into (C) gives
for EVERY j>=0 and for BOTH r=alpha,beta

    -j(j-1)e_j h_j(r)
       +2(2j+1) sum_(l>=j+2, l-j even) e_l h_l(r)
    =(2j+1)(-i)^j j_j(r)+conjugate(c_j)conjugate(h_j(r)).   (M)

Set e_0=e_1=0. A sufficient smooth-trace condition is

    for every integer M>=0,
    sum_l (1+l)^M (|e_l h_l(alpha)|+|c_l h_l(alpha)|)<infinity. (R)

Together with the exact equations, this condition gives smooth traces
and the corresponding outgoing exterior fields. Condition (C), with
smooth m=2 data, ensures that W_0 vanishes to the required second angular
order at the poles. One can then recover smooth real heights by writing
H_r=H_-(t)exp(-i phi)+conjugate(H_-(t))exp(i phi), where
H_-=-W_0/(j_1'(r)sqrt(1-t^2)). The division is justified by the smooth
m=2 vanishing; it is not justified for arbitrary finite residual data.
Other azimuthal modes can be zero apart from the already included -I_0.
Thus (M),(R), not a formal mode count, are a concrete linear construction
target with the correct first-order outgoing and real-height requirements.

## actual countertests and repairs

The first test set every coefficient above N to zero and also truncated
the incident plane expansion. Equations j=N down to 2 give two-by-two
systems for e_j and conjugate(c_j). The remaining j=0,1 equations are
compatibility conditions and generally fail. At N=24 the exploratory
inner-wall coefficient magnitude was about 1.03e64. This hard cutoff
does not disprove (M),(R); it imposes an unjustified terminal condition
on the tail. It was preserved as version 1 and not called a no-go theorem.

The repair retained two free m=2 traces in degrees N+1,N+2 while enforcing
all equations j=0,...,N at both walls. The two free complex tail values
were chosen to cancel the two low-degree compatibility residuals. This
produces a different finite problem; its first unenforced modes and the
entire omitted plane-wave tail are still present. At 480 Decimal digits,
the first unenforced inner-wall coefficient residual for N=20,24,28,32,36
was approximately 1.001, 0.01512, 1.029e-4, 3.634e-7, 7.330e-10.
The low coefficient e_2 stabilized in these runs near
0.4734368352062741446+0.1171464738477140559 i. These are numerical
observations, not enclosures, convergence proofs, or far-field certificates.
The maximum recorded inner m=2 trace coefficient near 1.855 does not
bound any Sobolev norm or the infinite tail.

Both directions were actually tested: the simple-seed failure led to the
multiple-eigenvalue object, and the hard-cutoff failure led to a materially
different free-tail solve. No monotonicity in N is asserted from the
early values. Reducing a residual on a growing finite set is insufficient
to establish (R), and convergence of a few low coefficients is insufficient
to pass an infinite equation to the limit.

An equivalent exact recurrence can aid a continuation of the attempt.
Subtract (M)/(2j+1) from the corresponding degree j+2 equation, with
z_j=conjugate(c_j)/(2j+1), to obtain the following orientation of the
difference (degree j minus degree j+2):

    -[j(j-1)/(2j+1)] e_j h_j(r)
    +[(j+3)(j+4)/(2j+5)] e_(j+2) h_(j+2)(r)
    =(-i)^j (2j+3)j_(j+1)(r)/r
       +z_j conjugate(h_j(r))-z_(j+2)conjugate(h_(j+2)(r)). (REC)

This uses j_j+j_(j+2)=(2j+3)j_(j+1)/r. Solving the two-radius recurrence
requires selecting a solution satisfying (R); a terminal zero condition
at an arbitrary degree is not that selection. No proof of existence,
uniqueness, or nonexistence of this admissible infinite solution has been
obtained here. In particular we have not shown that the promising free-tail
head is the trace of any actual smooth shape derivative.

## first unresolved implication and terminal boundary

The one first open arrow for the selected construction is:

    The exact degree-one seed and prescribed plane forcing in (M)
    imply an all-degree solution (c_l,e_l) satisfying (R).

It is neither proved nor refuted. A proof would still be a linear result.
Integrating it into exact nonlinear zero walls and continuing the
illumination to epsilon=1 while preserving smoothness, nestedness,
distinctness, the full physical exterior domains and outgoing radiation
would still be required. No local lemma, eigenfunction, interpolating
illumination, or rounded finite-mode match is presented as alternative B.
None of the arguments excludes all arbitrary original equal-data pairs,
so alternative A also remains unproved.

# Special-function conventions used in the equations and code

For integer l>=0 and real r>0 the regular solution is

    j_l(r)=r^l sum_(m>=0) (-r^2/2)^m / [m! (2l+2m+1)!!].

The other real solution starts with y_0=-cos(r)/r and
y_1=-cos(r)/r^2-sin(r)/r, and obeys
y_(l+1)=(2l+1)y_l/r-y_(l-1). Set h_l=j_l+i y_l. Its exact outgoing form is

    h_l(r)=(-i)^(l+1) exp(ir)/r
           sum_(m=0)^l (l+m)!/[m!(l-m)!] (i/(2r))^m.

The power series and finite expression solve
r^2 f''+2r f'+[r^2-l(l+1)]f=0 by substitution and adjacent-coefficient
cancellation. Their normalizations agree with l=0,1 above and the
three-term recurrence; this specifies the functions without a numerical
special-function library. The Wronskian j_l y_l'-j_l' y_l=1/r^2 follows
from the ODE and these normalizations, so h_l has no positive real zero.
Legendre polynomials have P_0=1,P_1=t and
(l+1)P_(l+1)=(2l+1)tP_l-lP_(l-1). Rodrigues' formula followed by l
integrations by parts gives integral_(-1)^1 exp(irt)P_l(t)dt=2 i^l j_l(r).
Legendre orthogonality therefore yields the complete plane expansion
exp(irt)=sum_(l>=0)(2l+1)i^l j_l(r)P_l(t), with smooth convergence at
each bounded real r. These derivations also specify all phases in (M).

# Reproducibility

Run, from this generation workspace, the already installed interpreter:

    & 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' results/relay001/continuation_016/spectral_diagnostics.py

It uses only Python standard-library Decimal, Fraction, pathlib, json and
sys. The current precision is 480 decimal digits; pi is computed by ten
Gauss-Legendre iterations and the two roots by Newton iteration using
Decimal sine/cosine series. These operations round and are not interval
arithmetic. The code writes raw JSON to this lane's logs. Versions 1 and 2,
their actual outputs, and the final stdout are retained. Reproduction of
finite polynomial identities is exact; the decimal diagnostics are not.
No package or runtime was installed or replaced.

# Complete bound source: continuation_016\mismatch_volume_sharpening\PROOF.md

# Complete applicability proof

All measures are three-dimensional Lebesgue measure. All Sobolev spaces
and weak tests in this proof are real unless stated otherwise. "Domain"
means a nonempty connected open set; a general open set may be disconnected.
An equality assertion below explicitly says whether it is pointwise,
almost everywhere, or an equality of sets modulo measure zero.

## 1. The precise standard spectral input

For a bounded nonempty open set O define

    lambda_1(O) =
        inf { integral_O |grad f|^2 / integral_O f^2 :
              0 != f in H^1_0(O) }.

The Faber–Krahn inequality says that lambda_1(O) is no smaller than the
first Dirichlet eigenvalue of a ball having volume |O|. We use its standard
equality implication for a bounded connected open O:

    equality implies |O symmetric_difference B|=0
    for some ball B of volume |O|.                              (FK-eq)

These are Theorem 5.1.2 and Remark 5.1.14 of Levitin–Mangoubi–Polterovich,
*Topics in Spectral Geometry*, the author-hosted version TSG230529.pdf,
printed pp.152 and 159. The full intervening proof, including its
coarea/rearrangement steps and the critical-set warning, was actually read.
The stronger capacity characterization is not needed here.

For clarity about rough boundaries, even the inequality on smooth bounded
domains suffices to deduce the following variational version:

    integral_O |grad f|^2 >=
        pi^2 (4 pi/(3 |O|))^(2/3) integral_O f^2,
        f in H^1_0(O).                                         (FK)

Here O is any nonempty bounded open set, with no boundary assumption.
Indeed, first take f in C^\infty_c(O). There is a bounded smooth open
set S compactly contained in O and containing supp f. One construction
takes a compactly supported smooth bump in O equal to one near supp f,
and a regular superlevel between zero and one. Its boundary is a compact
smooth manifold; S has finitely many components. Apply the smooth-domain
inequality to each component of S. Every component has volume at most
|O|, so adding the resulting energy inequalities proves (FK) for f.
For arbitrary f in H^1_0(O), take C^\infty_c(O) approximants and pass to
the limit in the H^1 and L^2 norms. This argument uses neither a trace
operator on partial O nor approximation of the boundary of O.

The value of the constant can be checked independently. On B_a in R^3,
the function

    phi(x) = sin(pi |x|/a)/|x|,
    phi(0) = pi/a,

is positive inside, smooth at zero, zero at the sphere, and satisfies
-Delta phi=(pi/a)^2 phi. It is in H^1_0(B_a). For compact smooth f inside
the ball, integration by parts gives the ground-state identity

    integral |grad f|^2 - (pi/a)^2 integral f^2
       = integral phi^2 |grad(f/phi)|^2 >= 0.

Density, together with the admissible test phi, proves
lambda_1(B_a)=pi^2/a^2. Since |B_a|=4 pi a^3/3, this gives (FK) exactly.
The use of the standard trace characterization on the smooth ball is
harmless; no such characterization is used on O.

The input (FK-eq) concerns the variational eigenvalue on a possibly rough
bounded connected domain. This is not a claim about a classical trace.
A first variational eigenfunction exists there: extend a normalized
minimizing sequence by zero into a containing ball, use weak H^1
compactness and the compact H^1_0(ball) to L^2(ball) embedding, and use
closedness of the zero-extension image of H^1_0(O). Absolute value yields
a nonnegative minimizer. Interior elliptic regularity and the strong
maximum principle make it positive on connected O. This is precisely
the Dirichlet setting to which the source's Faber–Krahn equality discussion
applies. We import its equality implication as a standard theorem; we
do not claim to have re-proved the Euclidean isoperimetric rigidity
underlying that implication.

## 2. Sobolev facts needed at zero sets

If f_n tends to f in H^1, then |f_n| tends to |f| in H^1. Here is a useful
justification of the only subtle gradient step. After passing to an
almost-everywhere convergent subsequence,

    grad |f_n| - grad |f|
      = sign(f_n)(grad f_n-grad f)
        + (sign(f_n)-sign(f)) grad f

almost everywhere, with sign(0)=0. The first term tends to zero in L^2.
In the second, signs converge where f is nonzero; where f=0, grad f=0
almost everywhere. Dominated convergence applies to |grad f|^2.
Every subsequence has such a further subsequence, so convergence holds
for the original sequence. The identity grad f=0 almost everywhere on
{f=0} is the Sobolev level-set chain rule.

Consequently positive part, negative part and the operation
min(a,b)=(a+b-|a-b|)/2 are continuous in H^1. Positive and negative parts
of an H^1_0 function remain in H^1_0, by approximation and this continuity.
Also (v-epsilon)_+ tends to v in H^1 as epsilon decreases to zero when
v is nonnegative. Its gradient is 1_{v>epsilon} grad v, and the same
zero-level-set fact justifies dominated convergence.

We need the following restriction fact without assuming continuity at
the outer boundary. If v is nonnegative, v in H^1_0(Q), and v is continuous
inside Q, put O={x in Q:v(x)>0}. Then the restriction v|O belongs to
H^1_0(O), and its zero extension back to Q is v.

To prove this, choose phi_n in C^\infty_c(Q) tending to v in H^1(Q), and
put b_n=min(v,(phi_n)_+). These are nonnegative H^1 functions supported
in the compact set supp phi_n, and b_n tends to v in H^1(Q). For fixed
n and epsilon>0, (b_n-epsilon)_+ has compact support in

    supp phi_n intersect {v>=epsilon},

which is compactly contained in O, because v is continuous inside Q.
A compactly supported H^1 function in O is in H^1_0(O): extend it by
zero where it already vanishes near the complement and mollify inside
O. Thus (b_n-epsilon)_+ is in H^1_0(O). First let epsilon decrease to
zero and then let n tend to infinity. The zero extensions are Cauchy
in H^1(Q), and hence their restrictions are Cauchy in H^1(O).
Closedness of H^1_0(O) proves the assertion. No assertion about the
regularity or the number of components of partial O is involved.

## 3. Zero-mean eigenfunction and its two signs: proof of T1

Let W be the real span of the independent u_1,u_2. Integration
I(w)=integral_Q w is a well-defined real linear functional on W:
boundedness of Q and Cauchy–Schwarz give

    |I(w)| <= |Q|^(1/2) ||w||_L2(Q).

Since dim W=2 and the codomain has dimension one, its kernel contains
a nonzero w. Every such w is still an eigenfunction at k^2. Its integral
is zero. It cannot be nonnegative or nonpositive almost everywhere unless
it is zero, so both

    w_+=max(w,0),  w_-=max(-w,0)

are nonzero in L^2(Q). Interior Helmholtz regularity supplies a smooth
representative of w on Q. Therefore O_+={w>0} and O_-={w<0} are bounded
nonempty open sets. Section 2 proves w_+ in H^1_0(O_+) and
w_- in H^1_0(O_-), without requiring a classical trace on either.

They are also admissible tests in the weak equation for w on Q. Testing
with w_+ gives

    integral_{O_+} |grad w_+|^2 = k^2 integral_{O_+} w_+^2.        (3)

Testing with w_- gives the same identity with minus signs on both sides,
which cancel:

    integral_{O_-} |grad w_-|^2 = k^2 integral_{O_-} w_-^2.        (4)

There is no integration by parts over a nodal boundary in this argument.
Applying (FK) to (3) and (4), and using the nonzero L^2 norms, yields

    k^2 >= pi^2 (4 pi/(3 |O_+|))^(2/3),
    k^2 >= pi^2 (4 pi/(3 |O_-|))^(2/3).

Thus each of the two sign sets has volume at least

    V_k := 4 pi^4/(3 k^3).

Because they are disjoint subsets of Q, |Q|>=|O_+|+|O_-|>=2V_k.
No estimate on the measure of the zero set was needed. In particular,
the proof does not assume it has measure zero and does not count
connected nodal components. This proves T1.

The constant is sharp for the abstract, possibly disconnected statement.
Take two disjoint balls of radius a=pi/k and the positive radial first
eigenfunction on each ball, extended by zero onto the other component.
These are two independent real H^1_0 eigenfunctions at k^2. Their
integrals agree by translation; their difference has mean zero.
The total volume is exactly 2V_k. This is solely an interior spectral
example. No physical exterior field, incident plane wave, or equal-data
obstacle pair is supplied by it.

## 4. Check of the native physical input, including all restriction steps

Write p(x)=exp(ik d·x). The full equal-far-field hypothesis makes the
outgoing difference s_1-s_2 zero outside a ball by exterior Rellich
uniqueness. Interior unique continuation then yields U_1=U_2 on E, the
unbounded connected component of the common exterior, and only on E.
Both uses are for the physical solutions in the original class.

The real and imaginary parts of each U_j are independent on every
nonempty open subset of its connected G_j. In fact, a nontrivial real
relation gives Im(z U_j)=0 there for a nonzero complex z. Unique
continuation for this real Helmholtz solution extends that relation to
all G_j. Along x=r d, however,

    Im(z U_j(r d)) = Im(z exp(ikr)) + O(1/r).

Choose r tending to infinity with arg z+kr=pi/2 modulo 2pi. The first
term is then |z|, a contradiction. The connectedness used here is that
of G_j, not of D_j, its boundary, or the whole common exterior.

All sufficiently distant points belong to E, so C_j=G_j\overline(E)
is bounded and open. Every nonempty component Q of C_j is open and
connected. The boundary of E is contained in partial D_1 union partial
D_2. To see this, a point away from those two boundaries has a small
connected ball either disjoint from the common exterior or contained
in one of its components; it cannot be a boundary point of E.

Let V_j equal U_j on G_j and zero on overline(D_j). Smooth original
boundaries and the zero Dirichlet condition give a continuous,
locally H^1 function V_j on R^3. On partial E it is zero: on its own
boundary this is the prescribed value; at a point on the other
boundary lying in G_j, take a sequence from E, use U_1=U_2 there,
and pass to the continuous boundary values. Points on both original
boundaries also have value zero.

For a component Q of an open set C_j one has partial Q subset partial
C_j. Indeed, a point of C_j has a connected ball in C_j, so cannot be
a limit point of a different component. In addition,

    partial C_j subset partial G_j union partial E.

It follows that V_j vanishes on partial Q.

Here is a detailed H^1_0(Q) argument. For epsilon>0, let

    K_epsilon={x in Q: |V_j(x)|>=epsilon}.

This set is compact in Q: it is bounded, and a convergent sequence
in it cannot have its limit on partial Q, where continuity forces
|V_j|=0. The radial truncation

    T_epsilon(z)=(1-epsilon/|z|)_+ z,   T_epsilon(0)=0,

is a Lipschitz map on R^2 identified with C. Choose a smooth cutoff
compact in Q which is one near K_epsilon. Multiplying
T_epsilon(V_j) by this cutoff yields the same function on Q and a
compactly supported H^1 function in Q, since V_j is locally H^1.
It therefore lies in H^1_0(Q). The differential of T_epsilon is uniformly
bounded, tends to the identity at every z!=0, and the two component
gradients of V_j vanish almost everywhere on {V_j=0}. The Sobolev
chain rule and dominated convergence show that these truncated
functions tend to U_j|Q in H^1(Q). Hence U_j|Q is in complex H^1_0(Q).
Its real components are in real H^1_0(Q).

The Helmholtz equation holds against compact tests in Q. By density,
continuity of the energy pairing and the L^2 pairing extends it to
all H^1_0(Q) tests. The independence already proved on every exterior
open subset applies to Q. This verifies all hypotheses of T1 and
recovers the non-strict bound for each physical Q.

For completeness, a distinct pair has such a Q. Smooth one-sided
obstacles are regular open: D_j=int(overline(D_j)). If both differences
D_2\overline(D_1) and D_1\overline(D_2) were empty, their closures
would agree, and regular openness would give D_1=D_2. Thus at least
one difference is a nonempty open set. It is contained in G_j and
disjoint from overline(E), since its points lie in the interior of the
other obstacle. It is consequently contained in C_j. This does not
assert that all of C_j is such a difference; filled cavities remain
included.

## 5. Equality is impossible for the physical connected Q: proof of T2

For the mean-zero w obtained from the real components of U_j, Section 4
gives a continuous global representative before restricting to Q. Its
restriction vanishes on partial Q. Choose any connected component
A of {x in Q:w(x)>0} and any connected component B of {x in Q:w(x)<0}.
Both exist by Section 3 and are nonempty bounded open sets.

The boundary of A can meet Q only where w=0. Indeed a boundary point
in Q with w>0 has a connected small ball in {w>0}, which would lie
in a single component, and could not be a boundary point of A.
Continuity excludes w<0 at such a boundary point. On partial Q
the value is also zero. Therefore w is continuous and zero on
partial A; the analogous statement holds on partial B.

The same compact-superlevel truncation argument from Section 4,
now for the real function w on A or B, proves

    w|A in H^1_0(A),    w|B in H^1_0(B).

Their weak equations and tests give Rayleigh quotient k^2 on each.
Applying (FK) shows |A|>=V_k and |B|>=V_k. This selects just one
component of each sign, and never assumes that there are only finitely
many components.

Suppose for contradiction that |Q|=2V_k. Since A and B are disjoint
subsets of Q, necessarily

    |A|=|B|=V_k,   |Q\(A union B)|=0.

Their test functions give lambda_1(A)<=k^2 and lambda_1(B)<=k^2.
Their exact volumes and Faber–Krahn give the reverse inequalities.
Thus both attain Faber–Krahn equality. By (FK-eq), there are equal
balls B_+ and B_- with

    |A symmetric_difference B_+|=0,
    |B symmetric_difference B_-|=0.

Their interiors must be disjoint: an intersection of two open balls,
if nonempty, has positive measure, contradicting A intersect B empty
and the two null symmetric differences.

It follows that Q is contained in overline(B_+) union overline(B_-).
If a point of the open set Q lay outside that closed union, a small
ball around it in Q would have positive measure outside A union B,
contradicting the displayed exhaustion up to measure zero.

For two balls with disjoint interiors, the interior of the union
of their closures is precisely the union of their open interiors.
When their closures touch, the only additional candidate is their
single point of tangency, but no full neighborhood of that point
is contained in the closed union (a perpendicular displacement leaves
both balls). Since Q is open, it is therefore contained in
B_+ union B_-. As Q meets both balls and is connected, this is
impossible. We have proved strict inequality (2).

This proof neither upgrades equality modulo a null set to literal
equality of A and a ball, nor imports a Lipschitz boundary for A.
Only the null-set rigidity of Faber–Krahn is required; capacity
theory is not used in the topological argument.

## 6. Comparison, independent cross-check, and limitations

The new lower constant 8 pi^4/3 exceeds the former
12 pi^2 (3/5)^(3/2). Their ratio is

    (2 pi^2/9) (5/3)^(3/2) > 1.

The calculation is exact and does not depend on a numerical scan.
For comparison only, two independent eigenfunctions at k^2 imply
lambda_2(Q)<=k^2 by min-max; the classical Krahn–Szego theorem
(source Theorem 5.1.20) gives the same non-strict volume constant.
Its Remark 5.1.21 also states nonattainment on connected domains.
The proof above does not use Courant's theorem or infer a finite
number of nodal components from that cross-check.

The inequality is a necessary condition on the full component Q.
It is not a lower bound on an arbitrary symmetric difference, does
not remove bounded cavities, and does not yield a contradiction for
all possible large or geometrically complicated competitors.
No quantitative gap above 2V_k is claimed for connected Q, and no
optimality claim is made for the physical multiplicity-constrained
class. The disconnected equality example is not a counterpair for
the prescribed plane-wave scattering problem.

No numerical or native verification was run in this independent
derivation. The candidate and its source interface remain subject
to fresh verification. The original alternatives remain unresolved.

# Complete bound source: continuation_016\mismatch_volume_sharpening\SOURCES_AND_SCOPE.md

# Sources, actual reads, and scope

## Primary spectral source

Michael Levitin, Dan Mangoubi and Iosif Polterovich,
*Topics in Spectral Geometry*, author-hosted version TSG230529.pdf:

[Author's complete PDF](https://www.michaellevitin.net/Book/TSG230529.pdf).

Actual retrieved bytes: 11,395,291.
SHA-256: b96684a73839c4a25f03f360213f64f88208ce95220cce243c51720e0993bf00.
PDF length: 348 pages. These facts describe the actual downloaded bytes,
not a claim to have read all pages.

The complete relevant passages actually read are printed pp.151–162,
PDF zero-based indices 158–169, including:

- Definition 5.1.1 and Theorem 5.1.2: exact volume normalization and
  Faber–Krahn for a bounded domain.
- Theorem 5.1.4, Remark 5.1.7, Definition 5.1.8 and Proposition 5.1.11:
  coarea, the critical-set qualification, rearrangement, and the complete
  stated Pólya–Szegő proof.
- The conclusion of the Faber–Krahn proof on pp.158–159, including why
  the rearrangement is an admissible Dirichlet test function.
- Remark 5.1.14: equality implies a ball up to a null set even without
  boundary regularity. The further capacity refinement is identified
  by the source but is not imported into the new argument.
- Theorem 5.1.20 and its complete proof, and Remark 5.1.21:
  Krahn–Szego permits disconnected domains; the source identifies the
  two-equal-ball optimizer and excludes connected-domain attainment.

The book's general W^{1,p} rearrangement statement in Remark 5.1.13
is read but is not silently used as a proved all-function lemma in this
package. The new non-strict argument instead gives an explicit extension
of smooth-domain Faber–Krahn to arbitrary bounded open sets using
H^1_0 density. Its equality step explicitly imports the standard
null-set equality implication described above.

The underlying Euclidean isoperimetric inequality and its rigidity,
Sobolev chain rule, compactness in a smooth containing ball, interior
elliptic regularity and unique continuation are standard foundations.
This package does not claim an independent reading of every reference
cited by the book, nor a derivation of those foundations from axioms.
The exact source proof interface and all new applications are explicit
in PROOF.md. The separate Krahn–Szego proof is a cross-check; the new
proof does not invoke Courant's nodal-domain theorem.

## Retrieval record

The built-in web fetch could not open this 11.4 MB PDF because of its
content-length limit. An initial Python urllib request returned HTTP 406
(tool e0045d, exit 1). The same public URL with a conventional browser
User-Agent and PDF Accept header succeeded; no environment was installed
or changed.

The existing bundled Python and pypdf read the remote PDF in memory.
No full third-party PDF or extracted page text was saved in the repository.
read_primary.py is the actual source-reading script. The
PRIMARY_READ_*.json receipts bind the complete downloaded byte hash and
the extracted-text hashes of the actual selected pages.

The first successful pagination probe (c12e9a, exit 0) inspected PDF
indices 150,153,163,173 to locate printed numbering. Its unrelated
pagination passages are not proof dependencies. The substantive read
(72e454, exit 0) extracted and displayed all of indices 158–169 with no
output truncation. Both successful downloads had the same complete PDF
SHA-256 stated above.

## Native input and independent coverage

INPUT_BINDING.json records the complete source-file bytes/SHA and exact
byte intervals copied as:

- NATIVE_LEMMAS_1_2.snapshot.md: complete definitions, foundations,
  Lemma 1 and Lemma 2, including their full proofs.
- ORIGINAL_CLASS.snapshot.md: the exact original-class target statement.

The actual native PROOF.md source hash is
2a3dfa59acae77dfe5010f34f7d81b85b7096c50b796380bbf2ec40e5ad110fb.
The source bytes belong to the explicitly recorded read version; this
does not freeze any later author edits.

The independent check reconstructs all of the following:

- constant-complex-phase exclusion using the prescribed coefficient-one
  plane wave at infinity and connected individual exterior;
- boundedness and openness of the filled mismatch, and its component
  boundary containment;
- zero values on those boundaries by equality on E;
- H^1_0 membership by compact-superlevel truncation, without a classical
  trace on an irregular mismatch;
- real linear independence, zero-mean selection, positive and negative
  energy identities, and sign-support H^1_0 membership;
- the exact ball eigenvalue and three-dimensional constants;
- equality exclusion for the actual connected physical Q, retaining the
  distinction between a ball and equality modulo a null set.

No material defect in the native Lemmas 1–2 was found in this check.
Their compressed zero-extension argument is expanded in the new proof.
The original nonsharp Proposition 3 is improved here, not declared false.
No later incoming-spectrum construction, numerical mode scan, or native
verification verdict is a premise of this result.

## Limits and novelty

The spectral estimate is classical Krahn–Szego in this dimension; the
new package supplies its precise application to the already constructed
physical filled-mismatch components and a direct two-sign derivation.
No priority claim is made. It does not estimate arbitrary symmetric
differences or establish a uniform excess over the threshold for the
physical class.

There was no numerical experiment, numerical certification, new native
request, helper model, network model API, Git operation or Lean run.
Only primary-source retrieval was performed. The new draft is a candidate
for fresh mathematical verification. Original problem UNRESOLVED;
effective backend identity UNVERIFIED.

# Complete bound source: .runtime\generation\results\relay001\continuation_016_all_mode\PROOF.md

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

# Complete bound source: .runtime\generation\results\relay001\continuation_016_all_mode\NONLINEAR.md

# The first nonlinear compatibility problem and a scoped repair

This continues the exact all-degree first derivative in `PROOF.md`. It fixes
the forced first derivative constructed there, with other homogeneous sectors
initially zero. Statements here are author claims pending the controller's
separate verification. The original endpoint is not resolved.

# Proposition 7: exact second-order equations, including the poles

## statement and hypotheses

Keep the notation and solution of Theorem 6. Suppose a twice differentiable
real-wall equal-data family exists for the affine illumination
I_epsilon=(1-epsilon)U0+epsilon p, and expand

    U_epsilon=U0+epsilon W+epsilon^2 Z/2+o(epsilon^2),
    r_epsilon=r+epsilon H_r+epsilon^2 K_r/2+o(epsilon^2).

The field Z must be outgoing. Set F=W+U0=p+s1, and L_r=K_r-2H_r.
At both r=a,b it must satisfy

    Z+2H_r partial_r F+H_r^2 j1''(r) q=-A_r q L_r,        (N)

where L_r is real and smooth. Write

    F=u+v exp(2i phi),  partial_r F=U+V exp(2i phi),
    H_r=h exp(-i phi)+conjugate(h)exp(i phi),
    h=-u/(A_r rho),  v=conjugate(u) at the wall.

It is sufficient to seek Z in azimuthal modes -1,1,3. Its necessary real-wall
conditions are

    z3-conjugate(z_minus1)=2 conjugate(h)(conjugate(U)-V),  (N13)
    Im z1=g_r(t),
    g_r=2 Im[partial_r(u v)]/(A_r rho).                   (N1)

Here u,v in partial_r(uv) are differentiated before restricting to the wall.
The boundary values of g_r are smooth m=1 scalar amplitudes: g_r=rho times
a smooth function of t. Every solution of (N1),(N13) with the indicated
smooth spherical mode behavior makes the quotient defining L_r in (N)
smooth at the poles as well as real.

## proof

Twice differentiating the zero wall trace gives
Z+2H_r partial_r W+H_r^2 j1''q=-A_r q K_r.
Since partial_r W=partial_r F-A_r q on the wall, this is (N).
The radial ODE at j1(r)=0 gives j1''=-2A_r/r, a real number.
The term H_r^2 j1''q divided by q is real and hence drops out of the
phase conditions. In the remaining terms, pairing modes -1 and 3 gives
(N13); taking the imaginary part of the m=1 coefficient gives

    Im z1=-2 Im[conjugate(h)U+hV]
          =2 Im[vU+uV]/(A_r rho),

which proves (N1). The factors u and v at either wall each contain rho^2,
so g_r/rho is smooth; the normal derivatives U and V are also smooth,
and V contains rho^2.

More explicitly, put B=Z+2H partial_r F+H^2j1''q. Its m=3 amplitude is
rho^3 times a smooth t function, as is required for a smooth m=3 field.
Equation (N13) makes B_minus1=conjugate(B3), so this coefficient has the
extra rho^3 factor, beyond the ordinary rho factor of an m=-1 field.
Thus B_minus1/q has the required rho^2 exp(-2i phi) smooth behavior.
The m=3 quotient similarly has rho^2 exp(2i phi). The m=1 quotient is a
smooth real axisymmetric function by (N1). These facts prove full pole
removability, rather than merely a phase identity away from the axis.

# Lemma 8: the scalar m=1 system separates an exact resonance from the tail

## statement

Let R_l(t)=rho P_l'(t), l>=1, with no Condon sign. Expand

    g_r(t)=sum_{l>=1}g_(r,l)R_l(t),   g_(r,l) real,
    z1(r,t)=sum_{l>=1}a_l h_l(r)R_l(t).

The degree-one solvability condition is

    b^2 A_b g_(b,1)=a^2 A_a g_(a,1).                     (COMP1)

It holds exactly for the first derivative of Theorem 6. For l>=2, define

    D_l=y_l(a)j_l(b)-y_l(b)j_l(a),
    r_l=[g_(a,l)j_l(b)-g_(b,l)j_l(a)]/D_l,
    s_l=[y_l(a)g_(b,l)-y_l(b)g_(a,l)]/D_l.                (RS)

Then D_l is nonzero and the unique modewise outgoing coefficient is
a_l=r_l+i s_l. The sequence r_l h_l(a) is rapidly decreasing.
Consequently (N1) has a smooth outgoing solution if and only if

    for every M>=0,
    sum_{l>=2}(1+l)^M |h_l(a)|
       *|y_l(a)g_(b,l)-y_l(b)g_(a,l)|/|D_l|<infinity.    (QTAIL)

The free degree-one imaginary coefficient does not affect this criterion.

## proof

For real r, Im[(r_l+i s_l)h_l]=r_l y_l+s_l j_l.
The two wall equations are a real two-by-two system, whose solution is
(RS). At l=1 both j1 values vanish. The Wronskian at a root is
-A_r y1(r)=1/r^2, so consistency of the two remaining equations is
(COMP1); Re a1=-a^2 A_a g_(a,1), while Im a1 is free.

To show D_l is nonzero for l>=2, consider z(r)=r j1(r) on (a,b).
It has no interior zero and solves -z''+2z/r^2=z. For any compactly
supported smooth f, integration by parts gives

    integral_a^b (|f'|^2+(2/r^2-1)|f|^2)
      =integral_a^b z^2 |(f/z)'|^2>=0.

By density the inequality holds for H1_0(a,b). Replacing 2 by l(l+1)
strictly increases the quadratic form, by at least
[l(l+1)-2]b^-2 ||f||^2. Thus no nonzero l>=2 radial solution at energy
one has zero endpoint values. Such a solution would exist if D_l=0.

For completeness, (COMP1) is not an unexplained favorable residual.
On the shell, F and U0 solve Helmholtz and F=-A_r q H on the walls.
The scalar source has

    Im[conjugate(q)H partial_r F]
      =-Im[conjugate(F)partial_r F]/A_r.

Let sigma_b=1 and sigma_a=-1. Green's identity gives
sum_r sigma_r r^2 Im integral_(S2) conjugate(F)partial_r F=0,
since the shell integral of |gradient F|^2-|F|^2 is real. The azimuthal
average of Im[conjugate(q)H partial_r F] is -rho g_r/2.
Orthogonality of the R_l, in particular R1=rho, turns
this exact flux identity into (COMP1). All integrations are on the smooth
fixed shell, and all series converge with derivatives by Theorem 6.

It remains to separate a true tail issue from a spurious one. For large l,
(JB) and its first-term alternating-series lower bound give

    j_l(r) >= (1/2)r^l/(2l+1)!!, r=a,b,
    |j_l(a)/j_l(b)|<=4(a/b)^l.

Also (HB),(E) give |y_l(r)| comparable to |h_l(r)|. Hence
|y_l(b)j_l(a)/(y_l(a)j_l(b))| tends to zero geometrically, and for all
sufficiently large l

    |D_l| >= (1/2)|y_l(a)j_l(b)|
            >= (1/4)|h_l(a)j_l(b)|.

The formula for r_l now implies

    |r_l h_l(a)|<=4|g_(a,l)|+16(a/b)^l |g_(b,l)|.

These are rapid sequences because the wall sources are smooth. The
finitely many remaining degrees do not matter. Finally
|a_l|=(r_l^2+s_l^2)^(1/2) for real r_l,s_l, so the full outgoing trace
is rapid exactly when the weighted s_l sequence is rapid. This is (QTAIL).

# Lemma 8a: an exact analytic-data counterexample to a sufficiency shortcut

## statement

There are real analytic auxiliary scalar wall data g_a,g_b satisfying
(COMP1) for which (N1) has no smooth outgoing solution, even though every
individual degree is solvable. These auxiliary data are not asserted to
equal the actual quadratic sources in (N1).

## proof

Fix s=1/2 and take

    g_a=0,
    g_b=rho[s(1-2st+s^2)^(-3/2)-s]
       =sum_{l>=2}s^l R_l(t).

The Legendre generating function follows by substituting its power series
into the Legendre recurrence; differentiation in t gives this identity.
The displayed functions times exp(i phi) are real analytic on the sphere,
and their degree-one coefficients vanish. Thus (COMP1) holds exactly.
Formula (RS) gives

    a_l h_l(a)=-s^l |h_l(a)|^2/D_l, l>=2.

The upper bounds (HB),(JB) show, for large l,
|D_l|<=C |h_l(a)| b^l/(2l+1)!! with fixed C. The lower bound (HB) then gives

    |a_l h_l(a)| >= C^-1 s^l
       (2l-1)!!(2l+1)!!/[a^(l+1)b^l].

Each double factorial dominates the corresponding ordinary factorial, so
this grows faster than every polynomial. It violates (QTAIL), indeed the
polynomial growth necessary for distributional angular traces. This proves
that even analytic forcing plus exact resonance compatibility is insufficient.
It does not decide (QTAIL) for the actual source from Theorem 6.

# Actual nonlinear countertest

`second_order_diagnostics.py` forms the actual quadratic sources from the
first derivative. It retains 480 Decimal digits, computes Legendre
polynomial products, and projects the source using exact polynomial
identities before the Decimal evaluation. Its source relation at each wall
uses the exact identity u=conjugate(v); finite mismatch is separately logged.
The runs at N=40,60,80 are retained in
`logs/relay001/continuation_016_all_mode/second_order_diagnostics_N40_60_80.json`;
the later N=100,120 runs are in `second_order_diagnostics.json` there.
These are rounded exploratory computations, not interval certificates.

For N=120 the necessary inner outgoing coefficient magnitudes are:

| l | Magnitude of a_l h_l(a), rounded |
|---|---:|
| 20 | 7.1502708185e14 |
| 40 | 2.5249724166e41 |
| 60 | 8.9992974297e70 |
| 80 | 3.6339874408e102 |
| 100 | 8.0110911370e135 |

N=100 and N=120 agree in the printed 30-digit degree-80 trace. At degree
100 their relative difference is about 1.8e-10. The N=120 degree-one
compatibility residual is about 1.66e-98; the finite outer-wall mismatch
is about 7.91e-100. The tiny resonance residual does not cancel the large
higher-degree trace. The r_l contribution is small; it is s_l h_l(a) that
dominates these values. For example at l=100 the computed s_l is about
9.2884685608e14, whereas r_l is about 1.1857675932e-183.

These data identify a concrete obstruction candidate, but they do not
prove failure of (QTAIL): any finite collection of large coefficients is
consistent with rapid eventual decay. There is no claimed infinite-growth
theorem, no claimed nonlinear no-go theorem, and no original counterpair.

# Proposition 9: the radial kernel does not alter this high-degree countertest

## statement

One unforced first-order kernel, at fixed auxiliary seed illumination, is

    F_rad=i tau h1(r)q,  H_rad,r=tau y1(r)/A_r, tau real.

Adding it to the constructed first derivative changes the scalar m=1
quadratic source only in degree one. It cannot cancel any l>=2 term in
(QTAIL). This statement does not classify other homogeneous sectors.

## proof

At either root, F_rad=-tau y1(r)q=-A_r q H_rad,r; it is outgoing.
Products of its m=1 field or m=0 height with the forced m=0,2 field or
m=±1 heights have azimuthal modes 0 or 2. They do not contribute to m=1.
The pure radial product contributes

    -2 Im[H_rad partial_r(i tau h1)]rho
       =-2 tau^2 y1(r)rho,

using j1'=A_r. This is solely R1=rho. The real radial Hessian term
divided by q remains real and cannot change the phase criterion.

# Proposition 10: an explicit entire-illumination repair of the scalar block

## statement and scope

For the particular first derivative of Theorem 6, all the quadratic source
coefficients g_(a,l),g_(b,l) obey a bound C K^l/l! after adjusting fixed C,K.
Define r_l,s_l by (RS), set s1=0, and use the compatible degree-one value
of r1. The regular field

    J(r,theta,phi)=i sum_{l>=2}s_l j_l(r)R_l(t)exp(i phi)  (J)

is an entire Helmholtz solution. The field

    Z1_repaired=J+sum_{l>=1}r_l h_l(r)R_l(t)exp(i phi)     (ZR)

has a smooth outgoing scattered part and satisfies the scalar condition
(N1) at both walls. This is an actual all-degree repair of that block if
the auxiliary illumination path is explicitly changed to

    I_tilde_epsilon=(1-epsilon)U0+epsilon p
                      +epsilon^2(1-epsilon)J/2.          (IP)

This path retains I_tilde_0=U0, I_tilde_0'=p-U0 and I_tilde_1=p, but has
I_tilde_0''=J. It changes the affine interpolation. It does not solve the
remaining second-order block, integrate zero walls, or construct an
epsilon=1 physical equal-data pair. No outgoing field is being substituted
for the incoming part of J.

## proof

The proof of Lemma 4 gives more than rapidity: its forcing is bounded by
an exponential in l divided by (2l-3)!!. The off-diagonal bounds are
superfactorial. The bounded solution's own recurrence therefore gives
|x_l|<=C K^l/l! after absorbing polynomial factors into K. Formula (C)
gives the same form for c_l h_l(a). Radial derivatives add only polynomial
factors. The corresponding estimates hold on the outer wall by (HB).

The elementary recurrence for P_l implies
|P_l(z)|<=[2(1+|z|)]^l; Cauchy's estimate on a circle of radius one
gives analogous bounds for each fixed derivative. Summing the factorial
coefficient bounds proves that u,v,U,V, and v/(1-t^2) on the walls
extend to entire functions of t with bounds C exp(T|t|), after enlarging
constants to absorb polynomial factors. Products preserve this property.
Complex conjugation of a real-axis analytic function here means conjugating
its Taylor coefficients, also an entire function with the same bound.
Thus g_r/rho is entire of finite exponential type, by the expression in (N1).

Here is a direct coefficient bound to avoid invoking a Paley-Wiener theorem.
Let B(t) be an entire antiderivative of g_r/rho. It has a bound
C exp(T|t|) with enlarged constants. Cauchy's derivative estimate on a
circle of radius l/max(T,1), and l!<=l^l, bounds |B^(l)(t)| on [-1,1]
by C K^l. Rodrigues' formula and integration by parts then bound the
Legendre coefficient b_l of B by C(2l+1)K^l/(2^l l!). Differentiation
shows g_(r,l)=b_l for l>=1, proving the stated factorial estimate.

The determinant bound in Lemma 8 and the lower j bound show

    |s_l|<=C [|g_(b,l)|+(a/b)^(l+1)|g_(a,l)|]/|j_l(b)|

for large l, with harmless fixed constants. Since
(2l+1)!!/l!<=(2l+1)2^l, the factorial estimate implies |s_l|<=C K1^l
after enlarging K1. The regular j series now proves uniform convergence
of (J), with all derivatives, on every bounded set. The origin is removable:
r^l R_l(t)exp(i phi) is a homogeneous harmonic polynomial, and j_l(r)/r^l
is an entire power series in r^2. Thus J is entire and solves Helmholtz.

Lemma 8 already proved that r_l h_l(a) is rapid, so the scattered part
in (ZR) is a genuine smooth outgoing field. Its imaginary wall coefficient
is r_l y_l+s_l j_l, exactly g_(r,l). The compatible l=1 component is
handled by r1 with s1=0. Finally twice differentiating the added term in
(IP) at zero gives J. It vanishes at epsilon=1. This proves precisely
the scoped repair claimed, with its incident-field change explicit.

# The remaining coupled block, written exactly

To retain the rest of the nonlinear problem, put T_l=rho^3 P_l''' for l>=3.
The exact identity

    T_l=-(l-1)(l-2)R_l
          +4 sum_{j<=l-2, l-j even}(2j+1)R_j              (L13)

follows by differentiating the telescoped Legendre identity and combining
it with the differentiated Legendre ODE. Write
z3=sum E_l h_l T_l, z_minus1=sum D_l^out h_l R_l, and expand the right
side of (N13) as sum S_(r,j)R_j. Then at both radii

    -(j-1)(j-2)E_j h_j(r)
       +4(2j+1)sum_{l>=j+2, l-j even}E_l h_l(r)
       -conjugate(D_j^out)conjugate(h_j(r))=S_(r,j), j>=1,
    E1=E2=0.                                            (M13)

This has the same tail-sum structure as (M), with shifted coefficient
kappa_j=(j-1)(j-2)/[4(2j+1)] and with a quadratic two-wall forcing.
Its smoothness, its low-mode conditions, and compatibility with full (N)
must be proved separately. The J repair changes only the scalar block,
so (M13) is unchanged by that repair at this order.

# First open arrow, limitations, and reproduction

For the selected original affine path and its constructed forced first
derivative, the one first open arrow is:

    The exact quadratic sources g_a,g_b satisfy (QTAIL).

The numerical countertest does not decide this arrow. The radial-kernel
repair does not change it. The explicit J repair changes the interpolation
and solves only its scalar second-order block. None of these statements
rules out other derivatives, other seeds, non-differentiable routes, or
arbitrary original equal-data pairs.

Reproduce the diagnostic with the permitted installed interpreter:

    & 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' results/relay001/continuation_016_all_mode/second_order_diagnostics.py 100,120 100

Its default output is the current lane's changing diagnostic log. Preserve
an existing log before rerunning with different arguments. The retained
scripts and raw outputs specify all normalizations and phases. No external
paper theorem is used in these nonlinear reductions or the scalar repair.

# Complete bound source: continuation_016\second_order_shell_probe\PROOF.md

# Proof of the scoped second-order statements

Status: CANDIDATE awaiting a fresh verifier. The exact implications below do not rely on the numerical tables. They do not assert existence or nonexistence of the original equal-far-field pair.

## 1. Geometric expansion and outgoing normalization

All coordinates are dimensionless, k=1. Let alpha,beta be consecutive first and second positive j_1 zeros. On a sphere r=r_i, U_0=0 and partial_r U_0=q_i s exp(i phi). The radial l=1 equation is

    j_1''+2 j_1'/r+(1-2/r^2)j_1=0.

Consequently partial_r^2 U_0=-2q_i s exp(i phi)/r_i on that sphere. Expanding U_epsilon at r_i+epsilon H_i+epsilon^2 K_i gives, in orders epsilon and epsilon^2,

    W_i+H_i partial_r U_0=0,
    V_i+H_i partial_r W_i+K_i partial_r U_0
                         +(H_i^2/2)partial_r^2 U_0=0.

This proves the two Taylor equations and the displayed G_i. There is no hidden factorial: the coefficients in the chosen expansions multiply epsilon^2 directly. Since the incidence is affine in epsilon, its second coefficient is zero. Thus an actual family's second coefficient V has no incoming component. The asserted smooth parameter dependence is needed here; no existence of such a family is inferred from a formal solution.

For any quantity Z let Z_1(t)=(2pi)^(-1) integral_0^(2pi) Z(t,phi) exp(-i phi) dphi. Multiplying the second Taylor equation by exp(-i phi) shows that its imaginary part vanishes pointwise because q_i,s,K_i are real. Averaging gives Im V_1=-Im G_{i,1}. This is only one necessary part of the real-height equation. Noncentral azimuthal equations and smooth division at the poles still have to hold.

Fix h_l=j_l+i y_l, the outgoing spherical Hankel function, and P_l^1=-s P_l'. Separation of the outgoing Helmholtz field gives V_1(r,t)=sum_{l>=1} v_l h_l(r)P_l^1(t). For a smooth trace at r=alpha these coefficients have rapid angular decay, and the trace and projections can be taken termwise. Legendre orthogonality and its differential equation give

    integral (1-t^2)P_l'P_m' dt
      =l(l+1) integral P_l P_m dt
      =2l(l+1)/(2l+1) if l=m, and zero otherwise.

Write this positive diagonal norm as N_l. Projecting Im V_1=-Im G_{i,1} gives Im(v_l h_l(r_i))=b_{i,l}. Since j_l,y_l are real at real radii, Im(v_l h_l)=y_l Re v_l+j_l Im v_l. This is exactly the real matrix in STATEMENT.md.

## 2. Nonresonant degrees and the l=1 equation

The Wronskian j_l y_l'-j_l' y_l=1/r^2 follows either from the radial ODE and the l=0 normalization or the explicit Hankel formula. It implies that j_l,y_l are independent and h_l has no positive real zero. At a j_1 zero,

    y_1(r_i)=-1/(r_i^2 q_i),   q_i!=0.

The l=1 matrix therefore has rank one; the compatibility b_alpha,1/y_1(alpha)=b_beta,1/y_1(beta) is precisely the oriented r_i^2 q_i b_i,1 identity in the statement. When it holds, Re v_1 is fixed and Im v_1 is free in this central equation. Dividing a tiny rounded numerical determinant at l=1 would be invalid; the code does not do so.

For completeness, D_l cannot vanish for l>=2. Put z=r j_1(r). It has no zero in (alpha,beta) and solves

    -z''+2z/r^2=z,  z(alpha)=z(beta)=0.

For a compactly supported test f, integration by parts gives

    integral [|f'|^2+(2/r^2-1)|f|^2] dr
        =integral z^2 |(f/z)'|^2 dr >=0.

By density the left side is nonnegative for every f in H_0^1(alpha,beta). For l>=2, increasing the potential adds

    [l(l+1)-2] integral |f|^2/r^2 dr
        >=[l(l+1)-2]/beta^2 integral |f|^2 dr.

Hence no nonzero l>=2 radial solution of eigenvalue 1 can have both zero endpoint values. If D_l vanished, independence of j_l,y_l would produce just such a solution r(A j_l+B y_l), a contradiction. This also explains why modal inversion at l>=2 is mathematically legitimate, although its numerical conditioning becomes severe.

## 3. The l=1 compatibility is automatic for an exact first derivative

This argument does not need the restricted m=0,1,2 ansatz or outgoing radiation. It holds for any smooth Helmholtz W on the closed shell that satisfies W_i=-q_i s exp(i phi)H_i with real H_i.

Because the Helmholtz equation has real coefficients,

    div Im(conjugate(W) grad W)=0.

The divergence theorem, with the minus radial normal on the shell's inner boundary, gives

    0=beta^2 integral_S2 Im(conjugate(W) W_r)(beta)
       -alpha^2 integral_S2 Im(conjugate(W) W_r)(alpha).

On each wall, substitute W=-q_i s exp(i phi)H_i. The term subtracted in G_i is a real multiple of exp(i phi), so

    Im(conjugate(W)W_r)=-q_i s Im(exp(-i phi)G_i).

Its spherical integral is -2pi q_i integral s Im G_{i,1} dt. By P_1^1=-s and N_1=4/3,

    b_{i,1}=(3/4) integral s Im G_{i,1} dt.

The two boundary fluxes are therefore -8pi q_i b_{i,1}/3. The oriented flux identity gives exactly beta^2 q_beta b_beta,1-alpha^2 q_alpha b_alpha,1=0. Thus this resonant compatibility cannot be promoted into an independent obstruction against a genuine smooth first derivative.

## 4. Central forcing for the selected ansatz and its finite defect

Write W=W_0+W_1 exp(i phi)+W_2 exp(2i phi), with W_1=-j_1 s. Let E=sum e_l h_l P_l'', E_rad=sum e_l h_l'P_l'', W_2=s^2 E, and W_r2=s^2 E_rad. The first-order boundary matching W_0=conjugate(W_2)=s^2 conjugate(E) leads to

    H_-= -s conjugate(E)/q_i,
    H=H_- exp(-i phi)+conjugate(H_-) exp(i phi).

For finite E this is smooth at both poles: s exp(plus/minus i phi) is the smooth coordinate x plus/minus i y on the unit sphere, while E is a polynomial in t. For infinite series, the assertion requires the corresponding smooth coefficient convergence; it is not licensed merely by matching finitely many degrees.

The central coefficient of H W_r is

    H_- W_r2+conjugate(H_-)W_r0
       =-s/q_i [s^2 conjugate(E)E_rad+E W_r0].

The W_r1 term contributes only azimuthal modes 0 and 2 and hence does not enter this expression. The central coefficient of H^2 q_i s exp(i phi)/r_i is 2s^3 |E|^2/(q_i r_i), which is real. Taking -Im G_1/s proves the stated F formula. Since -Im G_1=s F and P_l^1=-s P_l', projection gives b_l=-N_l^(-1) integral s^2 F P_l' dt, including its minus sign.

For any finite approximation define delta=W_0-s^2 conjugate(E). The azimuthal average of the boundary current is

    C_i:=integral Im(conjugate(W_0)W_r0+conjugate(W_2)W_r2) dt
        =q_i integral s^2 F_i dt
           +integral Im(conjugate(delta_i)W_r0) dt
        =-(4/3)q_i b_{i,1}+D_i,

where D_i is the latter defect integral. W_1 contributes zero radial current, since its radial factor is real, so the full shell current identity still yields beta^2 C_beta-alpha^2 C_alpha=0. Rearrangement proves

    beta^2 q_beta b_beta,1-alpha^2 q_alpha b_alpha,1
        =(3/4)(beta^2 D_beta-alpha^2 D_alpha).

The finite approximation's resonant residual is therefore explained by its actual first-order boundary defect. Small resonant residual alone does not certify small boundary defect or a physical derivative.

## 5. Exact amplification formula and the missing tail bridge

For l>=2 abbreviate j_l(alpha),y_l(alpha),j_l(beta),y_l(beta) as j_a,y_a,j_b,y_b. Solving the real matrix gives

    Re v=(b_a j_b-b_b j_a)/D,
    Im v=(y_a b_b-y_b b_a)/D,
    D=y_a j_b-y_b j_a.

Therefore

    Re(v h_a)=j_a Re v-y_a Im v
      =[(j_a j_b+y_a y_b)b_a-(j_a^2+y_a^2)b_b]/D
      =-|h_a|^2 (b_b-R b_a)/D.

This proves the exact eta formula. Smoothness on the inner sphere makes the spherical harmonic coefficients rapidly decreasing. The squared norm of P_l^1 exp(i phi) is 2pi N_l, which grows only polynomially in l. Repeated integration by parts with the spherical Laplacian then implies that v_l h_l(alpha), and hence A_l eta_l in absolute value, decays faster than every inverse power. There is no assertion here that eta fails that requirement for the genuine unknown infinite solution.

For an approximation eta_N=b_b,N-R b_a,N, the triangle inequality gives

    |eta| >= (|eta_N|-epsilon_b-|R|epsilon_a)_+.

Multiplication by A proves the conditional trace lower bound. With ||F-F_N||_infinity<=e, weighted Cauchy-Schwarz gives

    |b_l-b_l,N|
       <=N_l^(-1) e integral (1-t^2)|P_l'| dt
       <=e sqrt[(integral (1-t^2)dt)/N_l]
       =e sqrt[2(2l+1)/(3l(l+1))].

Here is an explicit route from first-order tails to such an e. Suppose, on either fixed wall,

    ||E-E_N||_infinity<=a_E,
    ||E_rad-E_rad,N||_infinity<=a_R,
    ||W_r0-W_r0,N||_infinity<=a_0.

Let M_E=||E_N||_infinity, M_R=||E_rad,N||_infinity, M_0=||W_r0,N||_infinity. Subtract the two quadratic expressions for F and use 0<=1-t^2<=1. The product identity (E_N+delta_E)(R_N+delta_R)-E_N R_N, also with conjugation on the first factor, yields

    ||F-F_N||_infinity
       <= [a_E(M_R+M_0)+(M_E+a_E)(a_R+a_0)]/|q_i|.

This bound is valid for actual uniform errors in the exciting polynomial factors and normal derivatives. A small L2 Dirichlet mismatch cannot replace a_E,a_R,a_0, and no normal-derivative error has been inferred from a trace residual in this package. If these errors and the finite eta_N arithmetic were enclosed rigorously, the displayed lower bound would transfer one finite computation to the whole physical derivative. To refute smoothness, one would additionally need control for an unbounded sequence l, not only a large finite number of modes. Both requirements remain open.

## 6. Exact identities used for the finite projection

The code uses rational Legendre coefficients. The identity

    U_l(t):=(1-t^2)P_l'(t)=l(l+1)/(2l+1)[P_{l-1}(t)-P_{l+1}(t)]

is checked independently against exact polynomial differentiation in every required degree. Rodrigues' formula and integration by parts give

    integral t^m P_n(t) dt = 0, if m<n or m-n is odd;
    integral t^m P_n(t) dt = 2 m!/[(m-n)!!(m+n+1)!!], otherwise.

Thus the polynomial part of integral U_l F is projected with exact rational monomial moments before Decimal coefficients are inserted. For the plane part write

    W_r0=it exp(irt)+S_r(t),
    Q(t)=(1-t^2)conjugate(E)E_rad+E S_r.

The real polynomial contribution is Im integral U_l Q, and the plane contribution is Im[i integral U_l t E exp(irt)]. Exponential moments are computed by the absolutely convergent Taylor formula

    I_m(r)=integral t^m exp(irt)dt
          =sum_(n>=0,m+n even) (ir)^n/n! *2/(m+n+1).

Uniform absolute convergence on [-1,1] justifies integration termwise. An independently evaluated integration-by-parts recurrence,

    I_0=2 sin(r)/r,
    I_m=[exp(ir)-(-1)^m exp(-ir)]/(ir)-m I_(m-1)/(ir),

checks the result but is not used as the primary numerical method because it amplifies roundoff at high m. A second independent audit expands the polynomial U_l t E in ordinary Legendre polynomials by exact rational moments and then uses integral exp(irt)P_n=2 i^n j_n(r). It agrees numerically with the monomial-Taylor projection, with maximum discrepancy about 2.14e-603 in the selected 640-digit checks. These agreements check implementation; they are not interval error bounds.

The normal derivatives in the code use h_0'=-h_1 and h_l'=h_(l-1)-(l+1)h_l/r for l>=1. These follow directly from the normalized spherical Bessel recurrences. The original 480-digit free-tail source is not otherwise altered: its exposed copy adds two raw-array return values. Every e_l,c_l from each run is retained in the output, including the two free tail entries.

## 7. Scope of the actual numerical evidence

The runs at N=16,24,32,36 solve only the original finite first-order equations through degree N. Their real heights are constructed from E, so they are smooth finite polynomials, but the complete plane trace is not matched. The first-order normalized inner L2 mismatch decreases from about 4.49 at N16 to 8.62e-11 at N36. This is not an inverse estimate for the missing infinite system.

At fixed degrees 12,16,20,24, the inner second-order outgoing trace magnitudes at N36 are approximately 9.8994e4, 3.1483e9, 3.5751e14, 2.6742e19. Their relative changes from N32 are respectively 1.19e-9, 2.24e-8, 3.17e-7, 2.50e-7. Degree 32 gives about 5.4128e29 with relative change 1.21e-4. Degree 36 changes by about 5%, and degree 40 and higher are not stabilized by this comparison. All degrees are retained in the raw files, including those unstable values; the latter are not evidence of an infinite obstruction.

Repeating N36 at 640 digits yields agreement in all 79 degrees l=2..80 at the 45-decimal scientific output precision in rhs, v, both complex traces, both trace magnitudes, determinant and condition number. This makes an ordinary floating-point noise explanation of the finite computations implausible, but it does not remove the finite-cutoff modeling error or prove a whole-system lower bound. The stable large coefficients are substantive diagnostics for the candidate first-order sequence, not a proof of nonsmoothness. Other first-order choices or azimuthal components have not been excluded.

No mathematical source beyond the two explicitly bound local native files was consulted for this task. No all_mode files were read, no package was installed, and no solver/verifier session was launched. Fresh verification of these scoped exact implications is still required.
