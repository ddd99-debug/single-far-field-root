# Exact Cauchy criterion for realizing the repaired shell field globally

RH_MODE=RETHLAS_ONLY; problem_id=`relay001/continuation_009_third_pass`.
This is a complete scoped reduction and range countertest. It is not an original-target proof and has no whole-original verifier verdict.

## Definitions and dependencies

Fix the original k>0. Let D_a and D_b be bounded smooth admissible obstacles with closure(D_a) contained in D_b and connected shell Omega=D_b\closure(D_a). On Gamma=boundary(D_b), use the unit normal pointing out of D_b. Let T_b be the exterior outgoing Dirichlet-to-Neumann map: for a smooth boundary function g, solve the unique outgoing Helmholtz exterior problem with trace g, and put T_b g equal to its normal derivative. Smooth boundary regularity and exterior Dirichlet well-posedness make this a continuous map C-infinity(Gamma) to itself, with the usual one-derivative loss in Sobolev estimates.

For a globally smooth entire Helmholtz incident v, define

`C_b v=partial_nu v-T_b(v|Gamma)`.

This is exactly the normal derivative of its physical total field on Gamma: its scattered trace is -v, so the scattered normal derivative is -T_b v. No far-field normalization enters this map. The exterior well-posedness and dependence on smooth boundaries are the direct-problem dependencies stated in full in `BOREL_FLAT_FAMILY.md`. The sphere calculations below use the regular-wave/distribution coefficient identities proved there and in `FLAT_CORRECTION_ATTACK.md`; they are also explicitly derived below.

# theorem thm:cauchy_realization_criterion

## statement

Let W be a smooth Helmholtz field on the closed shell, with W=0 on both boundary components, and q=partial_nu W on Gamma, using the outward radial side of the shell at Gamma. Then W admits a common entire-incident plus outgoing realization on the exterior of D_a, and hence equal scattered far fields for D_a,D_b, if and only if

`q belongs to range(C_b)`

on the chosen class of entire incidents. The same equivalence holds after restricting that class to distribution-Herglotz fields, or to the single specified plane p_d. The realizing incident, if it exists, is unique. If W is nonzero, that incident is nonzero.

## proof

If W is the shell restriction of a common physical total field with incident v, its outer Cauchy data give q=C_b v by definition. Conversely suppose q=C_b v. Let U_b=v+s_b be the physical total field exterior to D_b. Its trace is zero and its normal derivative on Gamma is q. Glue U_b outside D_b to W in the shell. Their Dirichlet and normal traces agree. Green's identity against test functions crossing Gamma shows that the glued function solves Helmholtz weakly across that interface: the possible interface terms cancel exactly. Local elliptic regularity then gives a smooth Helmholtz function on the full connected exterior of D_a. The boundary condition on D_a is zero. Its difference from v is outgoing at infinity because it agrees there with s_b. Exterior uniqueness therefore identifies it with the physical field for D_a. Its outgoing far field is the same as for D_b.

If C_b v=0, the corresponding exterior total field has zero Dirichlet and Neumann traces. Extend by zero across a boundary patch; Green's identity and unique continuation give zero total field throughout the exterior. The entire v then equals an outgoing field outside a ball and must vanish. To see the last assertion, the imaginary part of the whole-ball Green identity has zero flux; the outgoing far-field identity forces zero far field, and Rellich and unique continuation give v=0. Thus C_b is injective. If W is nonzero, an incident zero would instead give the zero outgoing Dirichlet solution and then zero W by Cauchy uniqueness, a contradiction. ∎

The plane endpoint is therefore the exact equality `q=C_b p_d`, not just unrestricted range membership. One cannot replace it by an arbitrary entire incident and call the original problem solved.

# lemma lem:spherical_cauchy_range

## statement

At normalized k=1 with D_b=B_R, expand a smooth q on the sphere as `sum q_lm Y_lm(theta)` in an orthonormal basis. The unique possible entire incident has regular coefficients

`c_lm=i R^2 h_l(R) q_lm`, where `h_l=j_l+i y_l`.

An entire realization exists if and only if q's coefficients are supergeometric:

`for every A>0, sup_(l,m) A^l |q_lm| < infinity`.

A distribution-Herglotz realization exists if and only if `h_l(R)q_lm` is polynomially bounded in l uniformly in m. These are different conditions.

## proof

For regular incident coefficient c_lm, the outgoing spherical Dirichlet multiplier is h_l'(R)/h_l(R), so the normal total-field coefficient is

`c_lm [j_l'(R)-j_l(R)h_l'(R)/h_l(R)]`

`= -i c_lm/[R^2 h_l(R)]`.

Here the Wronskian `j_l y_l'-j_l' y_l=1/R^2` fixes the sign. h_l(R) never vanishes for positive real R. Solving gives the displayed forced coefficients.

Put E_l=(2l+1)!! and D_l=(2l-1)!!. For a global smooth Helmholtz field, regularity at the origin eliminates y_l. At every positive real radius M, the fixed-radius estimate `j_l(M) ~ M^l/E_l` then forces `|c_lm|/E_l` to decrease faster than every geometric sequence. Conversely that condition and the solid-harmonic regular-series bound prove normal convergence on every complex compact, with all derivatives. The detailed regular-series proof is Lemma finite_regular_approximation of the Borel packet: its extra geometric factor from complex solid harmonics is absorbed by the quantifier 'every'.

The full finite Hankel polynomial, or the fixed-radius limits proved in the retained allorder proof, gives

`|h_l(R)|=(1+o(1))D_l R^(-l-1)`.

Since E_l=(2l+1)D_l,

`|c_lm|/E_l=(1+o(1)) R^(1-l)|q_lm|/(2l+1)`.

Multiplication by a fixed geometric sequence and a polynomial does not change supergeometric decay. This proves the first criterion.

Finally `E_1 mu=sum 4pi i^l mu_lm j_l(r)Y_lm` under the fixed convention. A distribution on the compact sphere has polynomially bounded harmonic coefficients, and every polynomially bounded coefficient sequence defines a distribution: repeated spherical-Laplacian integration by parts makes coefficients of a smooth test function decrease faster than every power, giving a continuous pairing. Thus distribution-Herglotz incidence is equivalent to polynomial growth of c_lm. The forced formula proves the second criterion. ∎

# lemma lem:local_analytic_cauchy_data_are_insufficient

## statement

There are real-analytic q on a sphere for which the zero-Dirichlet Cauchy problem has a Helmholtz solution on a real annular neighborhood of the sphere but no global entire-incident plus outgoing realization. There are also q satisfying the entire-realization criterion but not the distribution-Herglotz criterion.

## proof

Choose one normalized real zonal harmonic Y_l at each degree. For the first assertion fix 0<eta<1 and let `q=sum_(l>=2) eta^l Y_l`. The geometric decay gives a real-analytic sphere function. The explicit local field

`W(r,theta)=R^2 sum_(l>=2) eta^l [j_l(R)y_l(r)-y_l(R)j_l(r)]Y_l(theta)`

has W(R)=0 and partial_r W(R)=q. The fixed-radius estimates give locally uniform convergence with all derivatives for `eta R<r<R/eta`, shrinking the annulus slightly to control any fixed derivatives. Thus it is an actual smooth Helmholtz Cauchy solution near the sphere. Its q coefficients are not supergeometric, so the preceding lemma forbids entire realization.

For the second assertion put `q_l=(2R)^l/D_l`, l>=2, on those same harmonics. The factorial denominator gives supergeometric decay. But `|h_l(R)q_l|=(1+o(1))2^l/R`, which is not polynomially bounded. It therefore has an entire realization and no distribution-Herglotz realization. Both conclusions concern exact infinite series, not finite-mode tests. ∎

These hostile Cauchy data do not include a second zero boundary, so they are not counterexamples to the global realization of the specific shell eigenfield constructed by spectral repair. They demonstrate the genuine missing range condition. Likewise the parameter-flat range countertest in `FLAT_CORRECTION_ATTACK.md` does not automatically apply to that correlated eigenfield.

## Original-target boundary and reproduction

The combined constructive route now reaches an exact bounded-shell eigenfield after flat shape changes. Its first open arrow is specifically membership of its outer normal derivative in `range(C_b)` with the required global incidence control. No proof or counterexample for that particular membership has been obtained. Reaching `C_b p_d` at a parameter endpoint, with two distinct admissible obstacles, is a further original condition. The positive spectral result is not substituted for that condition.

All calculations above are analytic and reproducible from the displayed radial Wronskian, regular series, Hankel asymptotics and gluing argument. No numerical data, exterior runtime modification, formal build or whole-original verification is claimed. The original alternatives remain unresolved.

Terminal verdict: **CHECKPOINT**.
