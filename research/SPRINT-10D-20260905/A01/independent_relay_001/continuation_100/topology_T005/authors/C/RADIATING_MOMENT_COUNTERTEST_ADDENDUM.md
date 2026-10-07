# Exact endpoint moment countertest for the specified Q1,Q2 and real R

The lead supplied this candidate algebraic countertest after reading C's full radiating-pairing note. C independently checks its normalization, signs and exact scope here. It is an author-side calculation, not an independent nonauthor audit. No assertion of boundary realizability is made.

## Exact densities and conventions

Continue at k=1,d=e3, with `B(omega)=overline(F^-(-omega))` denoting the incident-pairing function from (A4)–(A5), not the outer material. Put mu=omega3 and

`D=-i e^{i chi} H0(a) != 0`, `c_*=1/D`,

`a0(omega)=e^{i chi}/(4pi)[-iH0(a)+zeta H3(a)P3(mu)]`.

The density sign is checked directly from `H[P_l/(4pi i^l)]=J_l`: for l=3, `1/i^3=i`, which changes the incident coefficient `-i e^{i chi}zeta H3(a)` into `+e^{i chi}zeta H3(a)` in a0. The exact finite Q1,Q2 have Herglotz densities proportional to P1,P2, respectively, with their read C095 complex constants unchanged.

For the lead's added control `R=(partial_3-i)q0`, its density is `i(mu-1)a0`. This is the negative of the Kq0 convention used in TRANSLATION_GAUGE_CHECK.md, where K=i-partial_3. Thus `Jv=(1-t)MR` has the same sign as that note's `Jv=-(1-t)M Kq0`.

## Countertest and complete moment table

Choose the nonzero analytic angular function

`B(omega)=c_* [P0(mu)-P6(mu)]`.

Its value at d is zero. Legendre orthogonality gives

| Exact functional | Value |
|---|---:|
| B(d) | 0 |
| `int_S2 a0 B` | 1 |
| `int_S2 density(Q1) B` | 0 |
| `int_S2 density(Q2) B` | 0 |
| `int_S2 mu a0 B` | 0 |
| `int_S2 density(R) B` | -i |

For the second row, the l=3 term is orthogonal to P0 and P6, while `int_S2(P0-P6)=4pi`; the result is c_*D=1. The Q rows vanish by degrees. For the fifth row, mu P0=P1 and `mu P3=(3/7)P2+(4/7)P4`, each orthogonal to P0,P6. Therefore the R row is `i(0-1)=-i`, and its **real** pairing is zero.

Thus this function obeys the endpoint plane directional zero, annihilates both old controls even as complex moments, and annihilates the added R in the required real pairing. Nonetheless the q0 forcing has real pairing +1, and the fixed-lambda affine slope p-q0 has real pairing -1. Reversing R's sign changes -i to +i and leaves the real conclusion unchanged.

## Exact limitation

This establishes only that these finite algebraic restrictions do not entail the actual slope's real compatibility. It does **not** construct an incoming Green source psi satisfying the full real boundary constraints (A1), identify an actual adjoint, or prove a geometric obstruction. Analyticity and moment conditions alone do not supply that boundary realizability.

It is specifically an endpoint countertest. At an interior exact affine state 0<t<1, the additional complex identity `tP+(1-t)H=0` would be violated by P=0,H=1. Hence this same angular function is not proposed as an adjoint at those intermediate states. It cannot be transported backwards by assumption.

The R control is real. If an additional independent real control iR were introduced, its real pairing here would be +1, so this particular countertest would no longer annihilate all controls. No claim against arbitrary finite control enlargements is made; any enlargement needs its actual full equation, endpoint disappearance and range proof.

Reproduction uses only the displayed spherical Herglotz normalization, Legendre orthogonality and mu P3 recurrence. The companion small integer moment check verifies the relevant exact polynomial integrals without a scattering calculation.
