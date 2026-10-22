# MAIN09 — actual full-wall phase Fourier decay and quantitative odd Gram truncation

Main derivation, 2026-10-13 about05:06UTC. AUTHOR/UNVERIFIED. No native
submission, new physical incidence, geometry assumption or counterpair.
fact_search was run before this derivation (wall phase/Fourier/sublevel);
accepted2c98210dc59fde04 is the new precise input. Main independently bound
its full S/P/source/graph/log in control/MAIN_BINDING_2C98.json and read its
whole statement/proof earlier as the exact repaired candidate. Sections1--3
below use only its fixed-original-wall sublevel conclusion and elementary
surface integration by parts. Section4 additionally depends on the explicit
UNVERIFIED E2 angular Gram/density theorem; it is labeled conditional.

## 1. Complete original wall and current cutoff

Let Gamma be any COMPLETE original smooth compact Dirichlet wall, with
actual q=partial_nu U for the fixed coefficient-one incident plane. Put
kappa=Im(bar q d_Gamma q), K=kappa# and Q=max_Gamma|q|. Accepted2c98 gives

 area{|kappa|<=eta} <= C eta^beta, beta=1/M0>0,       (9.1)

for this fixed wall/field and small eta, with M0>=1. All critical q zeros
are included. On q!=0 define the circle phase z=q/|q|. For a smooth complex
test h on the WHOLE wall, define for every integer m!=0

 I_m(h)=int_Gamma h |q| z^m dS.                    (9.2)

Set the integrand to0 at q=0; this is continuous in magnitude, integrable,
and imposes no choice of a global argument. The vector

 V=|q|^2 K/|kappa|^2                               (9.3)

is smooth wherever kappa!=0. Since kappa=|q|^2 dtheta on local phase charts,
V(z^m)=im z^m, a globally well-defined identity on that set.

Choose a fixed smooth cutoff chi(t)=0 for t<=1, chi(t)=1 for t>=4, and
chi_eta=chi(|kappa|^2/eta^2). The vector field h|q|chi_eta V extends by0
smoothly across its cutoff-zero region, since kappa!=0 implies q!=0 and
chi is constant on neighborhoods of all omitted points. On |kappa|>=eta,
fixed smooth q/kappa/metric bounds give

 |V|<=C eta^-1, |nabla V|<=C eta^-2,
 |nabla chi_eta|<=C eta^-1 on its transition,
 |nabla |q||<=|nabla q|.                            (9.4)

The derivative estimate for V retains both derivatives of |q|^2 and of
K/|K|^2. No q^-1 estimate is silently inserted. Thus

 ||div_Gamma(h|q|chi_eta V)||_1
                  <= C ||h||_C1 eta^-2.            (9.5)

Closed-wall integration by parts (no cut rim) and V(z^m)=imz^m imply

 |int h|q|chi_eta z^m| <= C||h||_C1 |m|^-1 eta^-2.

The retained small-current region contributes at most

 |int h|q|(1-chi_eta)z^m| <= C||h||_infty eta^beta.

Choose eta=|m|^-1/(beta+2) once below the fixed admissible scale; enlarge
the constant for the finitely many remaining m. Therefore

 |I_m(h)| <= C ||h||_C1 (1+|m|)^-sigma,
 sigma=beta/(beta+2)=1/(2M0+1)>0.                  (9.6)

This is a whole-wall quantitative oscillatory estimate. The constants
depend on the actual fixed field/geometry, not uniformly on arbitrary CB.
There is no stationary-phase nondegeneracy assumption, deleted q zero,
analytic wall or lower bound on |q|. Negative m are covered verbatim.

## 2. Source phase measures and complete original q/r moments

For completeness, the positive phase pushforward of |q|dS is absolutely
continuous with respect to circle length. Indeed kappa!=0 almost everywhere
by(9.1). There the phase map is a smooth submersion; countably many compact
local submersion charts and ordinary smooth coordinates show that the
preimage of a circle-null set has surface measure zero. The discarded
kappa=0 set already has area zero. No L-infinity bound on the pushforward
density follows from this argument or from(9.6).

Accepted2c98's other sublevel bound supplies an independent arc estimate:
if phase lies in an arc of length delta centered at theta0, then
|Im(exp(-i theta0)q)|<=Q delta. Hence the |q|-weighted mass of that arc is
at most C delta^(1/N0). This includes q zeros and yields no full-circle
lower support bound.

For a strictly nested ACTUAL pair in E2's exact setting, let q,r be its
two complete physical conormals, and define

 B_m=int_Gamma- bar p |q| (q/|q|)^m
       -int_Gamma+ bar p |r| (r/|r|)^m,
 b_m=B_m/(m^2-1), m odd, |m|>=3.                  (9.7)

Apply(9.6) to each wall and h=bar p. With sigma the smaller wall exponent,

 |B_m|<=C(1+|m|)^-sigma,
 |b_m|<=C(1+|m|)^(-2-sigma),
 sum_|m|>L |b_m|^2 <=C(1+L)^(-3-2sigma).          (9.8)

These are the ACTUAL full original source moments, not free densities or
one-wall pieces used in place of the pair. The interior regular-sheet
source cancels for odd modes in E2's amplitude formula; (9.8) does not
assert a uniform sublevel theorem for the ENTIRE interior nodal set or
decay of its even-mode measure. That would be an additional task.

## 3. A genuine added constraint, and what it does not give

E2 previously had b in ell2 from bounded angular Gram and the full source
functional. The new wall finite-type input gives the explicit higher
weighted sequence regularity(9.8): sum m^(2s)|b_m|^2<infinity for every
s<3/2+sigma. In particular beta_b(theta)=sum b_m exp(imtheta) is C1,
because both the function and derivative Fourier series converge
absolutely. This does not promote the H^-1 angular-load synthesis to a
bounded-below map; E2's exact ||f_m||_H^-1~constant/|m| remains intact.

Neither polynomial decay nor the arc bound forces b_m=0, supplies missing
characters, or proves analytic/exponential decay. Fixed-pair constants
can be large. The actual conormal/source comparison is still required.

## 4. Conditional quantitative inversion on the actual odd angular Gram

This section assumes E2's fully stated original-pair angular theorem:
phase_*(rho|alpha|^2 dx)=a(theta)dtheta, with a positive Lipschitz density
on the circle and positive lower/finite upper bounds. E2§13 supplies
positivity and E2§18 gives Lipschitz; these are candidates, not graph facts.
The following elementary operator consequence is separately derived here.

Use normalized circle inner product (2pi)^-1 int. Let S be the closed span
of exp(imtheta) for odd |m|>=3, and P its orthogonal projection. Set

 A(theta)=pi[a(theta)+a(theta+pi)].                 (9.9)

Then A is positive Lipschitz and pi-periodic. The full Gram matrix
H_mn=int a exp(i(n-m)theta)dtheta is the matrix of P A restricted to S.
Let c=H^-1 b, with b interpreted as the column of coefficients of beta_b
(conjugate the whole convention if E2 uses the opposite inner-product
linearity). The actual equation is P(Ac)=beta_b. Since multiplication by
A preserves odd functions, it is equivalent to

 A c=beta_b+h, h in span{exp(i theta),exp(-i theta)}. (9.10)

The two conditions c perpendicular to exp(±i theta) determine h through
the positive2x2 matrix with entries

 T_ij=<exp(i i theta), A^-1 exp(i j theta)>, i,j=±1.

Its quadratic form lies between (max A)^-1||h||² and
(min A)^-1||h||²; thus it is invertible with explicit bounds. Consequently
h is controlled by ||beta_b||2 and min/max A, and

 c=(beta_b+h)/A belongs W^(1,infinity)(circle).    (9.11)

Its derivative bound uses ||beta_b||C1, the finite2x2 inverse and
||A'||infinity/(min A)^2. No infinite derivative inverse is assumed.
In particular sum m²|c_m|²<infinity.

Let H_L,b_L be the COMPLETE principal block/vector for odd3<=|m|<=L,
Q_L=b_L^* H_L^-1 b_L, Q_infinity=b^*H^-1b. Positive Gram variational
duality gives Q_L<=Q_infinity. If c_L is the Fourier truncation of c,
then for J(t)=2Re(b^*t)-t^*Ht,

 J(c)-J(c_L)=(c-c_L)^*H(c-c_L)
              <=max A L^-2 ||c'||2².

Since Q_L is the supremum of J on that principal subspace,

 0<=Q_infinity-Q_L<=max A L^-2 ||c'||2².           (9.12)

Every positive and negative mode/cross term remains. No replacement by
diagonal estimates, artificial truncation of shell resonances or free
source is made. This supplies a rigorously bounded finite approximation
to the PARTICULAR actual infinite source Gram comparison, conditional
on E2's precise angular density result. It does not contradict
Q_infinity<=C_p^A-Delta_A², which remains the same-direction inequality.

## 5. Next physical inference

The paid new information is that full original-wall finite-type phase
structure improves actual source coefficients and controls a complete
infinite Gram approximation. The unpaid step is still an independent
estimate on the original two-wall conormal or signed source work which
would oppose the positive gap. No such upper sign is inferred here.
E2's new conditional-mean energy identity offers a concrete comparison:
one must control its rho-weighted gradient/mass defect, not presume that
L2(rho|alpha|²) conditional expectation contracts that different energy.

General N/X/CB/SC remain OPEN. This manuscript is public mathematical
advice for scrutiny in existing tasks; no extra native call is requested.
