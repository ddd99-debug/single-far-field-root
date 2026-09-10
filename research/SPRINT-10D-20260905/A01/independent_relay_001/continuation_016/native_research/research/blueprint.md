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

# theorem thm:original_target_unresolved

## statement

# A fixed-incidence inverse obstacle problem

Fix the already specified real number k > 0 and direction d in S^2. Work in R^3.

An admissible obstacle is a bounded open set D with C-infinity boundary and connected exterior G_D = R^3 \ closure(D). Do not assume that D itself or its boundary is connected. There is no convexity, analyticity, star-shapedness, symmetry, nesting, diameter, spectral-multiplicity or finite-parameter restriction.

The incident field is exactly p_d(x) = exp(i k x dot d), with coefficient one. For each admissible D, let U_D = p_d + u_D^s be the physical sound-soft solution: (Delta + k^2)u_D^s = 0 in G_D, U_D = 0 on boundary(D), and u_D^s satisfies the outgoing Sommerfeld radiation condition. Use the same far-field normalization for every obstacle. The measured data are the full complex function U_D^infinity(hat_x; d, k) for every observation direction hat_x in S^2.

Resolve either of these exact alternatives:

A. For every admissible D1,D2 at these fixed k,d, equality of their full complex far-field functions implies D1 = D2.

B. Construct two distinct admissible D1,D2 for these same fixed k,d and this same coefficient-one plane wave with exactly identical full complex far fields.

A real-analytic counterexample is acceptable because it belongs to the stated smooth class. A theorem restricted to a special class is only a scoped result, not alternative A. Coordinate rotations or scaling may be auxiliary normalizations only if their exact transformation back to the fixed target, including incident amplitude and far-field equality, is proved.

No replacement by a different incident field, several incidences, several frequencies, arbitrary boundary data, near-field measurements, intensity-only data, approximate equality, finite-mode matching or floating-point residual is a terminal solution. Auxiliary models may be used to test a mechanism but must be labeled as auxiliary and not substituted for the physical problem.

## proof

No proof of alternative A or exact construction for alternative B has been obtained. The selected construction first requires an all-degree solution of (M) satisfying (R); this is unproved. Nonlinear continuation to pure coefficient-one plane incidence is also not established. All preceding claims are scoped author work. No terminal verification or success is claimed.
