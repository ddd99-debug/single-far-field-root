# A author additions after the non-contributing audit freeze

This proof is scoped by SCOPED_STATEMENT.md. Its complete native packet includes
the unchanged frozen proofs in audit/SCOPED_PROOF_001.md first. The elementary
arguments below are new A work. They do not assert a terminal scattering pair.

# definition def:spaces-and-outgoing-functions

## statement

Use the notation of SCOPED_STATEMENT.md. H^s_sigma is the Hilbert space of
coefficient sequences with the displayed weighted l2 norm. Positive sigma
implies smooth angular traces. Finite harmonic sums are dense in each space.
Write E_A f for the outgoing extension with radial factors h_l(r)/h_l(A).
For finite f this is an actual outgoing Helmholtz solution for r>0. Let
d_l^0=(2l-1)!!, including d_0^0=1. The finite outgoing formula is

h_l(r)=(-i)^(l+1)e^(ir)/r sum_(m=0)^l (l+m)!/[m!(l-m)!] (i/(2r))^m.

## proof

The displayed formula satisfies the spherical radial equation by direct
substitution or its three-term recurrence, and has outgoing asymptotic
(-i)^(l+1)e^(ir)/r. The conserved radial flux is
r^2 Im(conj(h_l) h_l')=1. It follows by evaluating it at infinity, since the
real radial equation makes it constant. In particular h_l has no positive
real zero, and all transfers below are defined. The normalized formula

h_l(r)=-i*d_l^0*r^(-l-1)*z_l(r),
z_l(r)=e^(ir) sum_(j=0)^l alpha_(l,j)(-ir)^j/j!,
alpha_(l,j)=product_(u=0)^(j-1) 2(l-u)/(2l-u),

follows by reversing that finite sum. Each alpha is in [0,1] and tends to
one for fixed j. Extending it by zero for j>l and comparing with the absolute
exponential series proves z_l->1 locally uniformly on the complex plane.
Cauchy estimates prove convergence of each fixed derivative as well.
These are elementary identities; DLMF 10.49 is a normalization comparison,
not an unproved research-theorem dependency.

# lemma lem:positive-hankel-magnitude-polynomial

## statement

For r>0 and l>=0,

|h_l(r)|^2 = r^(-2) sum_(m=0)^l C_(l,m) r^(-2m),
C_(l,m)=(2m)!(l+m)!/[2^(2m)(m!)^2(l-m)!].

Consequently 1<=|z_l(r)|^2<=exp(r^2), for all l and r>0.

## proof

Put w=r h_l and H=|w|^2 on the real axis. Since
w''+(1-l(l+1)/r^2)w=0, differentiating H three times gives

H'''+4(1-l(l+1)/r^2)H'+4l(l+1)r^(-3)H=0.

The finite formula for w is e^(ir) times a polynomial in i/r with real
coefficients times a unit constant. Its squared modulus is therefore an
even polynomial in 1/r with constant term 1 and degree at most 2l.
Substitution H=sum C_m r^(-2m) into the differential identity gives

C_(m+1)=[(2m+1)(l-m)(l+m+1)/(2(m+1))] C_m,
C_0=1.

Iteration yields the stated formula, with C_l=(d_l^0)^2. All coefficients
are positive. In the reversed normalized sum, the ratio of the coefficient
of r^(2j) to the coefficient of r^(2j-2), with m=l-j+1, is

C_(l,m-1)/C_(l,m)=2m/[(2m-1)(l+m)(l-m+1)] <= 1/j.

The inequality uses l+m>=2m and 2m-1>=1. Thus the j-th coefficient is at
most 1/j!, while the constant is 1. Summation proves both bounds. For l=0
the normalized sum is identically 1 and the same conclusion holds.

# lemma lem:sharp-diagonal-width-and-root-R1

## statement

For 0<A<B, P_(A,B):H^s_sigma -> H^s_(sigma+log(B/A)) is a bounded
isomorphism. It is the outgoing physical trace map on its positive-width
traces. If an entire reduced bounded operator into an infinite-dimensional
Banach space is compact, adjoining finitely many finite-rank control columns
does not give a bounded right inverse.

## proof

The l-th propagation magnitude equals
(A/B)^(l+1)|z_l(B)|/|z_l(A)|. The preceding lemma bounds its last ratio
between exp(-A^2/2) and exp(B^2/2); hence termwise weighted l2 comparison
gives two-sided norm bounds and the coefficientwise inverse. This also
checks R1 independently, including its lower bound. For positive input
width, the series for E_A f is smooth up to r=A; outward propagation only
improves convergence. The finite Hankel formula gives, for r>=A,
r|h_l(r)/h_l(A)|<=A e^A and
r|(partial_r-i)h_l(r)/h_l(A)|<=A e^A(l+1)/r,
using |z_l(A)|>=1 and reversing the positive absolute coefficients.
These estimates and exponential coefficient decay justify the uniform
Sommerfeld condition. Uniqueness follows by spherical harmonic separation.

For the right-inverse assertion, a finite-rank extension remains compact.
If K R=I for bounded R, the identity on the infinite-dimensional output
would be compact. This is impossible: the unit ball of an infinite-dimensional
Banach space is not relatively compact (successively choose unit vectors
at distance at least 1/2 from the preceding finite-dimensional spans).
Only the whole specified operator K is covered. Compactness of its
restriction to a chosen direction subspace does not suffice.

# lemma lem:critical-coupled-band-realization

## statement

For s real, sigma>=0 and v>0, L_v:H^s_sigma(real) ->
H^s_(sigma+eta)(real) is bounded Fredholm with index -3.

## proof

Conjugate the domain and range to unweighted l2 by their exact norm
isometries. Multiplication by Y=P_3 has only offsets q=l-m in {-3,-1,1,3},
with limiting coefficients m_(+/-3)=5/16 and m_(+/-1)=3/16. This follows
from the Legendre recurrence: multiplication by mu has adjacent entries
(l+1)/sqrt((2l+1)(2l+3))->1/2, and Y=(5mu^3-3mu)/2.

The conjugated operator has bandwidth six. The imaginary propagation
bands tend to zero because I_l/rho^(l+1)->0. Its real bands have limits

b_q(sigma)=v*rho*m_q*exp(sigma*q)*(1+kappa*exp(eta*q)).

The polynomial weight ratios tend to one on a fixed band, so these limits
do not depend on s. They imply boundedness. At sigma_0=-eta/2 these are
v times C7's four positive limiting bands. Their largest band is q=3, and

[b_(-3)+b_(-1)+b_1]/b_3 < 1/3.

For completeness, C7's inequality uses only 0<rho<1/6 and 1/kappa<rho:
divide by the lower bound (5rho/16)kappa*rho^(-3/2); the resulting sum is
less than (8/5)rho+(6/5)rho^2+(8/5)rho^3<83/270<1/3.
For q<3, the ratio b_q(sigma)/b_3(sigma) equals its value at sigma_0
times exp((q-3)(sigma-sigma_0)). It can only decrease as sigma increases.
Thus the same strict dominant-band bound holds for every sigma>=0.

Split input at N and output at N+3. After shifting indices, the high block
has main diagonal tending uniformly to b_3 and all remaining diagonal norms
with total limiting bound less than b_3/3. Its vanishing imaginary bands
do not change this. For sufficiently large N (depending on s,sigma,v) it
is invertible by a Neumann series. Bounded block elimination leaves an
(N+3)-by-N finite matrix and that invertible high block. Its range is
closed; subtracting finite kernel and cokernel dimensions gives index -3.
This proves the claim directly in the positive-width realization, rather
than identifying it with C7's nonphysical input width by an unbounded map.

# lemma lem:critical-augmented-seed-inverse

## statement

At the frozen transverse seed, the augmented map in item 1 of
SCOPED_STATEMENT.md is a bounded isomorphism onto the mean-zero output.

## proof

The full frozen C7/C8 proof is included before this lemma in the native
verification packet. Precisely the facts used are: A_v=W L_v W is injective
on real l2 throughout J=[5.8658,5.8660]; there is an entire-angular solution
h_* of L_(v_*)h_*=F(v_*,theta_*); and the derivatives of the two exact
compatibility conditions in v,theta have independent images at that solution.
The h_* here is the C7 shape multiplied by its nonzero real c_a if necessary;
this is the explicit normalization Lh=F. The C7 integer certificate, its
infinite Schur bound and its tail realization, and the C8 differentiated
Schur argument establish these statements. None is an added bridge hypothesis.

The embedding H^s_sigma -> H^0_(-eta/2) is continuous for sigma>=0 and
arbitrary finite s: exponential decay dominates every polynomial weight.
Also H^s_(sigma+eta) embeds continuously in H^0_(eta/2). Consequently a
kernel vector of the positive-width L_(v_*) would be a kernel vector of
the original C7 realization, hence zero. By the preceding lemma the
positive-width range has codimension three.

Row zero of L_v is exactly zero. In detail I_0=I_3=0, M has a degree-zero
row only at column 3, and R_0+kappa R_3=0, so each possible contribution
vanishes. The forcing T has zero degrees 0 and 3 by the annular resonances;
therefore F and both c_v,c_theta have zero mean. These columns are entire:
h_* and F are entire, fixed finite-band operations and propagation preserve
faster-than-every-exponential coefficient decay.

Differentiate L_v h-F(v,theta)=0 at its solution. Modulo the range of L,
the two new columns are exactly c_v and c_theta as defined in the statement.
The compatibility functions from C8 vanish on precisely the original
weighted range; their nonsingular Jacobian says these columns are independent
modulo that range. They are therefore independent modulo the smaller
positive-width range too, since any dependence there would embed into the
original one. Adjoining two independent quotient columns to the index -3
injective operator gives an injective closed-range operator with codimension
one in the full output. Its image is contained in the mean-zero subspace,
which also has codimension one, so the two coincide. It is bounded and
bijective between Banach spaces; the bounded inverse theorem gives its
bounded inverse. No bound uniform in sigma or in moving geometry is claimed.

# lemma lem:actual-moving-geometry-defect

## statement

The transfer ratios and cutoff necessary conditions in item 2 hold.

## proof

Direct multiplication of diagonal entries, with the inverse on the right,
gives

d_l=[h_l(B)h_l(a)]/[h_l(A)h_l(b)]
    =exp((l+1)delta) z_l(B)z_l(a)/[z_l(A)z_l(b)].

The last factor tends to one, uniformly for A,B in a sufficiently small
compact positive-radius neighborhood, by uniform convergence of z_l and
the nonzero limits of their denominators. A unit vector in any H^s_tau
supported in degree l is multiplied by d_l. If delta>0 its output norm,
and that under I-D, diverges. If delta<0, d_l->0, so D is a diagonal
compact operator and |1-d_l|->1. This prohibits any fixed q<1 bound on
all finite harmonic residuals, including finite resolved residuals.

If ||(I-D)g||<=q||g|| on all degrees <=N, its degree-N test gives
|1-d_N|<=q, hence 1-q<=|d_N|<=1+q. The uniform logarithmic asymptotic
log|d_N|=(N+1)delta+o(1) gives the two asserted necessary inequalities.
They apply to geometry varying with N as well, with the same uniform
o(1). They are necessary, not sufficient: phase and lower modes still
matter. In particular a fixed nonzero radius-ratio error is incompatible
with a uniform contracting seed-based corrector as N->infinity.

These are physical transfer operators on smooth concentric spheres; the
unit tests are exact finite outgoing fields. The test does not assume
that the entire nonlinear coupled phase derivative equals this block.

# lemma lem:geometry-dependent-transfer-solve

## statement

The geometry-dependent analytic inversion assertion in item 2 holds.

## proof

The stated J_t is an exact norm isometry from the moving output Hilbert
space to H^s_sigma. The conjugated physical transfer has diagonal entries

beta_l(t)=[A(t)/B(t)] z_l(B(t))/z_l(A(t)).

Real analytic A,B extend holomorphically to a small complex t disk, where
their values stay away from zero. Uniform convergence z_l->1 on those
compact radial images makes z_l(A(t)) and z_l(B(t)) uniformly bounded
above and away from zero for all sufficiently large l on a smaller disk.
For the finitely many remaining l, nonvanishing at the positive seed radii
and continuity allow another common smaller disk with the same property.
Thus beta_l and beta_l^(-1) are holomorphic and uniformly bounded there,
over all l. Cauchy's estimate gives uniform bounds for every Taylor
coefficient on a smaller disk. The resulting series converges in the
operator norm of diagonal multipliers on H^s_sigma. This proves analytic
dependence and locally uniform bounded inversion.

In particular a transported data curve J_t g(t) of a given smoothness
class has the unique solution f(t)=beta(t)^(-1)J_t g(t) of that class.
This is a fully specified solvable moving-radius trace problem; it does
not assert that the full phase residual admits the same identifications
or that its nonlinear outputs belong to this range at every step.

# lemma lem:all-width-flat-physical-correction-counterexample

## statement

The curve, exact solution and divergence asserted in item 3 exist.

## proof

First note that a<5/6: the increasing polynomial
2P^2+15P+75-20pi^2 is positive at P=5 because pi^2<10, so P<5;
and a=P/b with b>6. Thus A(t)=a(1+t)<1 for |t|<1/6, and these
inner spheres stay positive and strictly inside b.

Choose one real C-infinity bump chi supported in [-1,1] with chi(0)=1.
For n>=10 put t_n=1/n, epsilon_n=1/(10n^2), and N_n=n^2. The closed
support intervals are disjoint: their adjacent half-width sum is less
than 1/(5n^2), while t_n-t_(n+1)=1/[n(n+1)]>=1/(2n^2).
Define r(0)=0 and, for all other sufficiently small real t,

r(t)=sum_(n>=10) exp(-n^4) chi((t-t_n)/epsilon_n) psi_(n^2).

At most one term is nonzero at any t. Its j-th parameter derivative has
H^s_sigma norm at most
C_j*(10n^2)^j*(1+n^2)^s*exp(sigma*n^2-n^4).
This tends to zero faster than every power of 1/n. On each support t is
comparable with 1/n. Extending every derivative by zero at zero therefore
gives a smooth flat curve in every H^s_sigma. For explicit justification
of differentiability at zero, each extended j-th derivative is o(t), so
its difference quotient at zero equals zero and matches the next extended
derivative. Induction proves the assertion for all j. Legendre recurrence
bounds psi_(n^2) on every fixed complex disk by a polynomial times
exp(C*n^2). The identical estimate proves smooth flatness in the Frechet
space of entire functions, not just in one Hilbert space.

For each nonzero term set f_*(t)=P_(A(t),b)^(-1)r(t). This is a single
harmonic with multiplier h_(n^2)(A(t))/h_(n^2)(b). On a fixed complex
t-neighborhood of zero where A(t) is bounded away from zero, the finite
Hankel formula and its normalized form bound this multiplier and each
fixed t-derivative by C_j exp(C_j n^2). Cauchy estimates on a slightly
larger t-neighborhood justify the derivative bounds. Multiplication by
exp(-n^4), the bump derivatives and the angular disk bound still tends
to zero faster than every power of t. Hence f_* is also an entire-angular
smooth flat curve and solves the equation exactly.

E_(A(t)) f_* is an actual outgoing Helmholtz field whose outer trace is
r(t). The seed corrector E_(A(t)) P_(a,b)^(-1)r(t) is likewise an exact
outgoing field. At each t these are finite single-mode solutions; no
truncation error is hidden. As parameter curves on every compact punctured
radial/angular collar they are smooth and flat by the same bounds. They
are auxiliary Dirichlet error fields, not prescribed-incidence obstacle
total fields.

At t=t_n, the right-corrector multiplier simplifies to
d_(n^2)(t_n)=h_(n^2)(a)/h_(n^2)(a(1+1/n)). Its magnitude is at least

(1+1/n)^(n^2+1) exp(-A(t_n)^2/2)
  > (1/2)(1+1/n)^(n^2+1) >= 2^(n-1).

Here the magnitude lemma supplies the lower bound, A(t_n)<1 and e<4
give exp(-A(t_n)^2/2)>1/2, and the binomial theorem gives
(1+1/n)^n>=2. Therefore |1-d_(n^2)(t_n)|>=2^(n-1)-1. A single harmonic
has the same scalar norm ratio in every H^s_sigma, proving the displayed
bound in item 3.

For the affine map F_t, the derivative with respect to f is exactly P_t.
Writing e_m=P_t f_m-r, the iteration has the exact residual identity
e_(m+1)=(I-P_t P_0^(-1))e_m. Initially e_0=-r(t_n), a nonzero multiple
of the same harmonic, so ||e_m||=|1-d_(n^2)|^m||r(t_n)|| diverges.
The unique solution f_* is nevertheless arbitrarily small along t_n.
A cutoff >=n^2 does not change any of these identities. This is an exact
failed correction algorithm, stronger than a failure to prove contraction.

# lemma lem:root-R2-fixed-width-flatness

## statement

For every fixed finite complex angular neighborhood on which C10's
compositions are defined on a small parameter interval, its explicit
approximate traces are smooth and flat in the bounded holomorphic norm.
If a function is bounded by M on a closed Bernstein ellipse with parameter
exp(tau)>1 and holomorphic on a neighborhood, then for every sigma<tau
and finite s its H^s_sigma norm is at most C_(s,sigma,tau)M.

## proof

C10 realizes X(t) as a smooth curve in the entire-angular Frechet space.
On any prescribed compact radial collar away from zero and bounded angular
set, the Hankel quotient, all fixed radial derivatives and the angular
basis grow at most exponentially with degree. A stronger entire-angular
seminorm dominates that growth. Outgoing extension is therefore continuous
into bounded holomorphic fields on these fixed collars. On the prescribed
angular set, t z_j(t) tends to zero in sup norm; after restricting the
parameter interval the complex graphs remain in the collars. Composition
is smooth in that norm, by Cauchy derivative estimates on a larger collar.
Its parameter jets coincide with the formal zero traces of C9. Taylor's
integral remainder in this Banach space proves ||e_j(t)||<=C_N |t|^N.

For the coefficient bound, let R=exp(tau) and pull f back by
z -> (z+z^(-1))/2. This is holomorphic on the closed annulus
R^(-1)<=|z|<=R and symmetric under z->1/z. Laurent coefficient estimates
give its j-th coefficients bounded by M R^(-|j|). Pairing positive and
negative indices gives the Chebyshev expansion. Truncating at degree l-1
approximates f on [-1,1] with sup error <=2M R^(-l)/(1-R^(-1)), for l>=1.
Its inner product with psi_l is unchanged by subtracting that polynomial,
and Cauchy-Schwarz for normalized measure bounds |f_l| by the same error.
The l=0 coefficient is bounded by M. Summing the squared coefficient
bounds times (1+l)^(2s)exp(2sigma*l) proves the asserted norm estimate.

Apply this to any fixed ellipse compactly contained in the chosen angular
neighborhood. This yields flatness in each strictly smaller exponential
Legendre width. Neither the time interval nor the constants are uniform
as the ellipse grows. The conclusion is for each finite width on an
appropriate interval, not one nonzero parameter in all widths at once.

# lemma lem:root-R3-R4-and-total-width

## statement

R3, R4 and the analytic-scale bookkeeping claims hold in their explicit
abstract scopes.

## proof

For R3 take 0<sigma<eta and r_l(t)=exp(-1/t^2)exp(-sigma*l) for t!=0,
with zero at t=0. The scalar factor is smooth and flat; the fixed sequence
belongs to every H^s_tau for tau<sigma, because exponential decay dominates
polynomial weights. Thus r is smooth flat in all those spaces. Solving
exp(-eta*l)x_l=r_l determines x_l=exp(-1/t^2)exp((eta-sigma)l), which
is not in l2 at any nonzero t. This diagnoses a linear range cost only.
The stronger all-width counterexample above concerns instability of a
fixed geometric corrector, not nonmembership in the actual range.

For R4 let F:O subset X->Y be a continuously differentiable map between
Banach spaces, and suppose each segment x_n+s h_n lies in O. Integration
of the derivative along that segment, with h_n=-R_n F(x_n), gives exactly

r_(n+1)=(I-DF(x_n)R_n)r_n
 + integral_0^1 [DF(x_n+s h_n)-DF(x_n)]h_n ds.

No projection or commutation has been assumed. If DF is Lipschitz with
constant K on these segments, ||R_n r_n||<=M_n||r_n|| and the first
term is bounded by q_n||r_n||, integration gives the bound
q_n||r_n||+(K/2)M_n^2||r_n||^2. If its coefficient is <=q<1,
the residuals decay geometrically. Summability of M_n||r_n|| makes the
iterates Cauchy in complete X. If their limit belongs to O and F is
continuous there, it is a zero. Admissibility of a physical chart limit
must be proved separately; the abstract estimate cannot supply it.

Finally sigma_n=sigma_0-sum_(j<n)eta_j for nonnegative width losses.
A positive limiting width requires sum eta_j<sigma_0. Spending the same
eta=log(b/a)>0 infinitely often is impossible from finite sigma_0.
This excludes that bookkeeping scheme only. The quantifier distinction
in R2 is logical: statements on successively smaller parameter intervals
do not assert that their intersection contains a nonzero parameter.

# lemma lem:literal-physical-residual-divergence

## statement

Use the same fixed k,d and annular seed constants a,b,v_*,gamma as C7/C8.
Let q_0 be the finite entire incident part of
gamma(f_0+i v_* f_3 P_3). Put lambda(t)=exp(-1/t^2) for t!=0 and lambda(0)=0,
A(t)=a(1+lambda(t)), and I_t(x)=(1-lambda(t))q_0(kx)+lambda(t)p_d(x).
For sufficiently small real t define the genuine physical total field
U_t=U_(B_(A(t)/k),I_t), and its literal outer trace
r(t)=U_t|_(|x|=b/k), pulled back by x=(b/k)omega.

Then r(t) is an entire-angular C-infinity curve flat at zero in every H^s_sigma.
It is nonzero at each nonzero t, and every degree l>=7 is nonzero. The inner
and outer balls remain distinct smooth admissible strictly nested obstacles.
For each fixed nonzero small t, apply the fixed seed transfer correction to
the actual outer residual, using the exact affine outgoing error equation

F_t(f)=r(t)+P_(A(t),b)f,
f_0=0,
f_(m+1)=f_m-P_(a,b)^(-1)F_t(f_m).

Every finite iterate is an entire-angular trace and gives an actual outgoing
Helmholtz correction in the inner sphere exterior. Nevertheless
||F_t(f_m)||_(H^s_sigma)->infinity as m->infinity, for every fixed real s,sigma.
The same holds for any fixed spectral cutoff sufficiently large (depending
on t). The correctly geometry-adapted inverse gives a smooth entire-flat
exact solution f_*=-P_(A(t),b)^(-1)r(t) of the affine outer equation.

At every fixed A>a sufficiently near a, the same divergence holds when r is
the literal coefficient-one pure-plane residual U_(B_(A/k),p_d)|_(b/k),
without any flatness claim for that pure-plane residual.

The conclusion is a residual-specific obstruction to this fixed-seed
outgoing correction substep. It is not divergence of every coupled shape
scheme. A nonzero correction changes the inner Dirichlet trace and still
requires a real inner-boundary repair. The exact affine root alone is not
an obstacle collision. The incidence here is the explicit mixed incidence
I_t, not the terminal coefficient-one plane; restoring its plane coefficient
gives the same auxiliary floor already checked in the audit.
The spherical family used here is explicitly specified and is not C10's
realized radial-graph curve. The flat reparameterization is a hostile test
of the correction, not new evidence toward a terminal collision.

## proof

First use y=kx. Write the regular spherical expansion of an entire incident
field as sum c_l j_l(r) psi_l(mu). For a ball of dimensionless radius A its
physical total field has, in its exterior, the exact expansion

sum c_l [j_l(r)-j_l(A)h_l(r)/h_l(A)] psi_l(mu).

Each term has zero trace at A, the scattered terms are outgoing, and the
series converges smoothly for r>=A for the plane plus finite regular
incidence considered here. Outgoing uniqueness identifies it with the
physical sound-soft solution. In the plane expansion c_l=i^l sqrt(2l+1),
as already established in the complete frozen proof.

Only degrees 0 and 3 occur in q_0. Hence the literal outer residual is

r_l(t)=c_l(t)[j_l(b)-h_l(b)j_l(A(t))/h_l(A(t))],
c_l(t)=lambda(t)i^l sqrt(2l+1), for l outside {0,3}.

At lambda=0, A=a and the degree-0/3 seed vanishes on both spheres, so
r=0 exactly. For any A in a small real neighborhood of a, the bracket
cannot vanish if l(l+1)>b^2. Indeed the bracket vanishes exactly when the
degree-l radial equation has a nonzero Dirichlet solution on (A,b): multiply
by h_l(A), expand h=j+iy and use the nonzero Wronskian. Such a radial solution,
after multiplication by r, would satisfy

integral_A^b (|v'|^2 + l(l+1)r^(-2)|v|^2) dr
       = integral_A^b |v|^2 dr.

The left side is strictly larger than the right side when l(l+1)>b^2,
a contradiction. Since b<7, every l>=7 satisfies this inequality. Thus,
for every nonzero t, lambda(t)>0 makes all those residual coefficients nonzero.

The residual is holomorphic as a function of lambda near zero into every
entire-angular seminorm. Here is a uniform estimate to justify the assertion.
Extend A=a(1+lambda) to a small complex disk where it stays away from zero.
The normalized Hankel argument already proved gives a uniform exponential
bound |h_l(b)/h_l(A)|<=C C_1^l there; its denominator has no zero on one
common small disk, by z_l->1 for large l and positive-radius nonvanishing
for the finitely many smaller l. The regular spherical Bessel series gives

|j_l(z)| <= |z|^l exp(|z|^2/2)/(2l+1)!!

on each fixed complex disk. To check it directly, factor z^l/(2l+1)!!
out of its convergent regular power series; the absolute coefficient at
order z^(2m) is at most 1/(2^m m!), since all remaining odd-denominator
factors are at least one. Thus the bracket coefficients are bounded by
C C_2^l/(2l+1)!! uniformly in lambda, up to sqrt(2l+1). The finite q_0
coefficients do not affect the high-degree estimate. This is faster than
every exponential. On any fixed angular disk the Legendre polynomials
grow at most exponentially, so the series converges normally there and
on the lambda disk. Cauchy estimates give the same uniform convergence for
all fixed lambda derivatives. Hence r(lambda) is holomorphic into each
entire-angular seminorm and vanishes at zero.

Composition with the real smooth flat lambda(t) gives the claimed smooth
flatness in every seminorm and H^s_sigma. Geometries remain positive and
nested since A(t)->a and b>a. All their exteriors are connected.

For fixed nonzero t, define d_l(t)=h_l(a)/h_l(A(t)). The exact residual
recurrence is e_(m+1)=(I-P_t P_0^(-1))e_m, with e_0=r(t), so
e_(m,l)=(1-d_l(t))^m r_l(t). Since A(t)>a, the previously proved asymptotic
gives d_l(t)=(A(t)/a)^(l+1)(1+o(1)), and |1-d_l(t)|->infinity.
Choose one l>=7 with |1-d_l(t)|>1; its residual coefficient is nonzero
by the radial energy argument. The norm of e_m in any fixed H^s_sigma is
at least the positive norm weight of that coefficient times
|1-d_l(t)|^m |r_l(t)|, which tends to infinity. For any cutoff N containing
that l, the same exact coefficient recurrence holds and gives the same
conclusion, regardless of the untouched tail.

For the fixed-radius pure-plane assertion replace c_l(t) by
i^l sqrt(2l+1) in every degree. The same radial energy argument makes all
l>=7 residual coefficients nonzero, and the same multiplier has modulus
greater than one at all sufficiently large degrees when A>a. The identical
one-coefficient lower bound proves divergence. The seed pure-data gap is
fully consistent with this assertion; no smallness or flatness of the pure
residual was needed.

For every finite m, the coefficient multiplier introduced by the iteration
grows at most exponentially with l (with constants depending on m,t).
The original factorial decay therefore makes f_m and e_m entire-angular.
Their outgoing extensions are actual solutions, by the already proved
entire-trace extension estimates. Thus divergence is not inferred from an
undefined iterate or an illicit formal preimage.

Finally f_*(t)=-P_t^(-1)r(t) exists. Its inverse multiplier grows at most
exponentially uniformly on a common complex lambda disk, so the same
factorial estimates prove holomorphy into every entire-angular seminorm.
At lambda=0 it is zero; composing with lambda(t) proves smooth flatness.
Adding this outgoing correction makes the field zero on the outer sphere,
but generally changes its trace on the inner sphere to f_*. No equality
of physical far fields of the two fixed obstacles is deduced. This last
distinction preserves the scope of the tested correction failure.

Pullback by y=kx restores the prescribed k,d and the exact incidence
(1-lambda)q_0(kx)+lambda exp(ikx.d); no phase or plane amplitude is silently
changed. The ratio and recurrence are unchanged by this positive dilation.

# theorem thm:critical-seed-inverse-and-moving-geometry-failure

## statement

Fix k>0 and the original direction d. In dimensionless coordinates y=kx,
let a,b,rho,kappa be the exact degree-0/3 annular constants from frozen C7:

P=(-15+sqrt(160*pi^2-375))/4,
a=-pi+sqrt(pi^2+P), b=a+2*pi, rho=a/b, eta=log(b/a),
kappa=-rho/Re(h_3(b)/h_3(a)).

Use the real normalized zonal basis psi_l=sqrt(2l+1)P_l(omega.d) and the
complex or real sequence Hilbert spaces H^s_sigma with squared norm
sum_(l>=0) (1+l)^(2s) exp(2*sigma*l)|f_l|^2. Let M multiply by P_3,
D_R,D_I be the real and imaginary diagonal parts of h_l(b)/h_l(a), and

L_v=D_I-kappa*v^2*M*D_I*M+v*(D_R*M+kappa*M*D_R).

The following statements are asserted together with their full scoped proofs.

1. For every s in R, sigma>=0 and v>0, L_v:H^s_sigma(real) ->
   H^s_(sigma+eta)(real) is bounded Fredholm of index -3. At C8's transverse
   amplitude v_* it has zero kernel. Let h_* be the entire solution of
   L_(v_*) h_*=F(v_*,theta_*), where
   T_l=i^l sqrt(2l+1)[j_l(b)-h_l(b)j_l(a)/h_l(a)] and
   F(v,theta)=cos(theta)(Im T+kappa*v*M Re T)
                +sin(theta)(-Re T+kappa*v*M Im T).
   Define c_v=(partial_v L_v)h_*-partial_v F and
   c_theta=-partial_theta F at (v_*,theta_*).
   Then (h,alpha,beta) -> L_(v_*)h+alpha*c_v+beta*c_theta is a bounded
   isomorphism H^s_sigma(real) x R^2 -> {g in H^s_(sigma+eta)(real):g_0=0}.
   Constants may depend on s,sigma and the fixed seed. This is a seed
   linear theorem; no moving-geometry inverse estimate follows from it.

2. For any 0<A<B let P_(A,B) be the exact outgoing Dirichlet trace transfer
   between centered spheres A/k and B/k. It is an isomorphism
   H^s_sigma -> H^s_(sigma+log(B/A)). For the reference a,b and nearby
   A,B, put D=P_(A,B)P_(a,b)^(-1), initially on finite sequences, and
   delta=log((A/B)/(a/b)). Its diagonal multiplier satisfies
   d_l=exp((l+1)*delta)(1+o(1)). If delta>0, D and I-D are unbounded on
   every fixed H^s_tau. If delta<0, D is compact and there is no uniform
   bound ||(I-D)g||<=q||g|| with q<1, even for resolved finite polynomials.
   On degrees <=N any such q bound implies
   (N+1)*delta <= log(1+q)+o(1) when delta>0, and
   (N+1)*(-delta) <= -log(1-q)+o(1) when delta<0.
   Here the o(1) is uniform for A,B in a fixed sufficiently small compact
   neighborhood of a,b; the inequalities apply also to varying A_N,B_N.
   In contrast, for real analytic positive radii A(t),B(t) near a,b, put
   eta(t)=log(B(t)/A(t)). After the explicit output identification
   J_t g=(exp(eta(t)*l)g_l)_l from H^s_(sigma+eta(t)) to H^s_sigma,
   J_t P_(A(t),B(t)) and its inverse are bounded operator-valued analytic
   functions of t on a fixed neighborhood. This is a geometry-dependent
   inverse for the diagonal physical block only.

3. Let A(t)=a(1+t), B=b. There is a C-infinity curve r(t) in the Frechet
   space of entire angular functions, flat at t=0 in every H^s_sigma,
   consisting of at most one polynomial harmonic at each nonzero t, such
   that the exact outgoing trace-correction equation
   F_t(f)=P_(A(t),b)f-r(t)=0 has an entire-angular solution f_*(t) which is
   also C-infinity and flat at zero, but the correction using the fixed
   seed inverse fails as follows. At t_n=1/n (n>=10) the nonzero residual
   is supported in degree n^2, and

   ||(I-P_(A(t_n),b)P_(a,b)^(-1))r(t_n)|| / ||r(t_n)||
       >= 2^(n-1)-1.

   The ratio holds in every H^s_sigma. Starting at f=0, undamped Richardson
   correction f <- f+P_(a,b)^(-1)(r-P_(A(t),b)f) therefore diverges at
   each t_n. A spectral cutoff that contains that degree gives the same
   divergence. The residual and all correction fields are exact outgoing
   Helmholtz trace data, not a finite-mode approximation to an asserted
   obstacle collision. The two spheres stay smooth, bounded, strictly
   nested and have connected exteriors. Their radii tend to the frozen
   seed radii as t_n->0. This refutes a fixed-seed correction estimate even
   under flatness in every finite angular width; it does not refute a
   geometry-adapted inverse or the actual C10 residual-specific mechanism.

4. R1–R4 and the analytic-scale addendum hold with their stated scopes:
   sharp diagonal width, fixed-finite-domain flatness of C10's explicit
   approximate traces (including a proved Legendre coefficient bound),
   the diagonal flat-data range counterexample, and the actual-derivative
   Banach correction identity and sufficient convergence criterion. The
   compact right-inverse obstruction requires the full augmented reduced
   derivative to be compact into its actual infinite-dimensional output.
   Repeated full positive width loss cannot preserve positive limiting
   width from a finite initial width. No all-width/nonzero-parameter
   exchange is justified.

5. In addition, the following literal physical residual assertion holds.

Use the same fixed k,d and annular seed constants a,b,v_*,gamma as C7/C8.
Let q_0 be the finite entire incident part of
gamma(f_0+i v_* f_3 P_3). Put lambda(t)=exp(-1/t^2) for t!=0 and lambda(0)=0,
A(t)=a(1+lambda(t)), and I_t(x)=(1-lambda(t))q_0(kx)+lambda(t)p_d(x).
For sufficiently small real t define the genuine physical total field
U_t=U_(B_(A(t)/k),I_t), and its literal outer trace
r(t)=U_t|_(|x|=b/k), pulled back by x=(b/k)omega.

Then r(t) is an entire-angular C-infinity curve flat at zero in every H^s_sigma.
It is nonzero at each nonzero t, and every degree l>=7 is nonzero. The inner
and outer balls remain distinct smooth admissible strictly nested obstacles.
For each fixed nonzero small t, apply the fixed seed transfer correction to
the actual outer residual, using the exact affine outgoing error equation

F_t(f)=r(t)+P_(A(t),b)f,
f_0=0,
f_(m+1)=f_m-P_(a,b)^(-1)F_t(f_m).

Every finite iterate is an entire-angular trace and gives an actual outgoing
Helmholtz correction in the inner sphere exterior. Nevertheless
||F_t(f_m)||_(H^s_sigma)->infinity as m->infinity, for every fixed real s,sigma.
The same holds for any fixed spectral cutoff sufficiently large (depending
on t). The correctly geometry-adapted inverse gives a smooth entire-flat
exact solution f_*=-P_(A(t),b)^(-1)r(t) of the affine outer equation.

At every fixed A>a sufficiently near a, the same divergence holds when r is
the literal coefficient-one pure-plane residual U_(B_(A/k),p_d)|_(b/k),
without any flatness claim for that pure-plane residual.

The conclusion is a residual-specific obstruction to this fixed-seed
outgoing correction substep. It is not divergence of every coupled shape
scheme. A nonzero correction changes the inner Dirichlet trace and still
requires a real inner-boundary repair. The exact affine root alone is not
an obstacle collision. The incidence here is the explicit mixed incidence
I_t, not the terminal coefficient-one plane; restoring its plane coefficient
gives the same auxiliary floor already checked in the audit.
The spherical family used here is explicitly specified and is not C10's
realized radial-graph curve. The flat reparameterization is a hostile test
of the correction, not new evidence toward a terminal collision.

The tested failure in item 3 is an auxiliary physical trace-correction
problem with freely specified boundary error. It is not the physical
coefficient-one pure-plane map R_p(D_-,Gamma_+) and does not establish either
original terminal alternative. Its use in the campaign is to exclude this
specific correction strategy unless further residual-specific structure is
proved. E1 still needs auxiliary-free global continuation; E2 still needs
vanishing auxiliary incidence and two distinct admissible smooth limits.

## proof

The positive-width band argument and the C7/C8-based quotient argument
prove item 1. Sharp diagonal transfer and the exact multiplier of the
moving derivative times the seed right corrector prove item 2. The explicit
smooth bump construction, positive Hankel magnitude bounds and exact
Richardson recurrence prove item 3. The literal physical residual lemma establishes item 5,
including the pure-plane version and its precise correction-substep scope.
The three root-check lemmas establish
item 4, including the coefficient estimate and all scope qualifications.

All scattered fields and outgoing correction fields used in the new hostile
test are outgoing Helmholtz solutions in their respective exteriors. The
physical total fields are the prescribed incident fields plus outgoing
scattered remainders. The spheres at radii
A(t)/k and b/k are smooth bounded obstacles with connected exteriors and
remain strictly nested. Under y=kx, the transfer entries are unchanged;
partial_(r_x)=k partial_(r_y) preserves the Sommerfeld condition. The
harmonic variable remains omega.d. No change in k or d is made, and no
auxiliary field is identified with the coefficient-one plane.

This gives a specific failed estimate and divergent correction at the
actual spherical propagation block; it does not give a nonlinear theorem
for the full moving phase residual. A viable E1 construction must still
prove moving-range stability and continue until the auxiliary incidence
vanishes. A viable E2 construction must still produce small auxiliary
incidence, small full discrepancy, and two distinct admissible smooth
limits. The local purity bounds in the separately supplied frozen proof
exclude obtaining either exit simply by taking C10's parameter to zero.
