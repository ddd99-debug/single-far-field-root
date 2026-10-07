# Independent carrying-dependency audit

Run: `20260908T220432Z_588a8c1209c3`.

Role: independent carrying-proof reviewer, inherited GPT-6 Astra/ultra.
`RH_MODE=AUDIT_RH`. Allowed history: the supplied packet and current isolated
verification workspace. No earlier author/reviewer verdict was a premise.

The exact implication checked here is

\[
\text{replayed M33 finite inverse plus analytic tail}
\Longrightarrow HS=q\text{ has its exact bounded solution}
\Longrightarrow s-s^0\in A_3
\Longrightarrow \Re s-s^0\in A_5,\quad\Im s-I\in A_7
\Longrightarrow W_R-W_R^0\in E_7.
\]

No substantive error or gap was found in this implication. There is no first
unsupported implication in the audited chain. The main symbol/sector proof
and primary-source checks are assigned to the root and the other reviewer;
this report does not issue their final verification verdict.

## Hypotheses and scope

The radii are the first two positive roots of `j_1`, and all quantities refer
to the coefficient-one-plane first-order construction supplied in full.
The actual solution is the bounded solution of the exact two-parity infinite
operator `H`, with `Y_l=S_l-S_(l+2)`. The standing quotient formulas are used
only in the sufficiently large tail where their denominators are nonzero.
All fixed finite conventions are real; their differences yield finite
angular polynomials. Constants in factorial bounds may change between uses.

The proof needs ordinary complex conjugation of real-argument radial data,
the phase factor `p_l=(-i)^l`, and the supplied convention `h_l=j_l+i y_l`.
Changing an incidence path or angular phase would require redoing the signs;
no such change was made here.

## Sequential checks of the supplied first-radiation proof

1. In Section 1, `p_(l-2)=p_(l+2)=-p_l`. Multiplying the original `HS=q`
   equation by its complex diagonal and dividing by `p_l` gives positive
   off-diagonal coefficients, exactly as in (1.3). The normalized right-hand
   side is `-(R_(l-2)+R_l)`.
2. The identity `tau=nu+eta+i t` gives
   `e=e0+eta_l-eta_(l-2)+i(t_l+t_(l-2))` and `delta=2i t`.
   The coefficient of the imaginary local operator is therefore exactly
   `Q_t` in (1.5), including the different upper coefficient `2(1+d_l)`.
   Separating real and imaginary parts gives both equations (1.6), with
   the displayed signs of the source terms.
3. In Section 2, multiplication by the complex conjugate denominator gives
   `eta=Delta*j_a/|h_a|^2` and
   `t=-Delta*y_a/|h_a|^2=v/[1+(j_a/y_a)^2]`.
   Thus `eta in A4`, `v,t in A2`, and `t-v in A6`. The denominator
   `1+(j_a/y_a)^2` is real and at least one in the relevant tail.
4. The explicit `I` is `A3`, since its products have one `A2` and one `A1`
   factor and `1/e0` is only geometric. The M35 comparison gives initially
   `x in A1`, `z in A3`, and `s0 in A1`. The first equation of (1.6), minus
   the standing equation, gives exactly terms of types `eta*j`, `eta*x`,
   and `Q_t z`; they are respectively `A4*A1`, `A4*A1`, `A2*A3`.
   Consequently `x-s0 in A5`.
5. Subtracting the formula for `I` from the imaginary equation leaves
   precisely the four terms in (2.4). Their classes are `A2*A5`, `A6*A1`,
   `A6*A1`, and `A4*A3`. Division by `e0` preserves `A7`. There is no
   unestimated inverse of the infinite operator at this stage.
6. The inner field has real and imaginary normalized coefficients
   `x_l+x_(l+2)` and `z_l+z_(l+2)`. Multiplication by `tau` for the outer
   field gives the exact imaginary-error terms `nu*A7`, `eta*A3`,
   `t*A5`, and `(t-v)*A1`; all are `A7`. The corresponding real error
   is `A5`. This proves (2.6) and (2.7).
7. An `A7` coefficient sequence multiplied by the complete `P_l''` has
   a globally convergent entire sum bounded by
   `C exp(A(1+|t|)^(1/7))`. The sum of absolute polynomial coefficients
   of `P_l` is at most geometric, and differentiation only contributes a
   polynomial in `l`. The exponential-series bound used in M35 then proves
   the assertion for every complex argument and all angular terms.
8. Section 4 uses the correct Wronskian signs:
   `C-mu=-j/(R^2 y |h|^2)`, `J=1/(R^2|h|^2)`, and
   `-i/h=(-y-i j)/|h|^2`. Hence the real/imaginary radial errors are
   `A4`/`A6`, and the plane-field errors are `E5`/`E7`.
9. The identity `H=D K# + i Q K# + G` yields
   `H_F=D F# + Q W# + Fp` and
   `H_W=-D W# + Q F# + Wp`. Applying the even imaginary projection to
   `(F+iW)(H_F+iH_W)` gives the exact six terms in (4.7).
10. In Theorem 4.1, products `E5*E3` are `E3` as bounds on whole functions.
    The factors `standing E1 * E7` are expressly retained. The difference
    of the real radial operators contributes `A4`, and that of the
    imaginary radial operators contributes `A6`; all claimed smoothed
    classes follow. The completed output transfer remains applied to the
    whole products in (4.9), so the proof does not commute it through
    either factor.

## Reconstruction of M35 and M33 dependencies

In the supplied standing/actual proof, finite changes, fixed shifts,
polynomial/geometric multipliers and parity-tail summation preserve `A_s`.
For the tail assertion, `l!/(l+m)! <= 1/m!` provides a summable
majorant. This also proves preservation under the displayed triangular
operator `B`.

The all-order radial bounds imply that the high-degree Neumann functions
are negative and nonzero on both radii. Their normalized values tend to
one; the neighboring difference therefore has magnitude bounded below by
`c xi^(l-1)`. The exact identities
`rho=tau-nu=Delta/h_a` and
`Re rho=Delta*j_a/|h_a|^2` give `A2` and `A4` respectively.

For the exact bounded solution, each row of `H-I` has three `A2`
entries. The first substitution gives `S-q in A2` and therefore `S in A1`;
the second gives `S-q in A3`. Comparing the actual and standing forcings,
including both reciprocals of geometric diagonals, gives `q-S0 in A3`.
This proves the starting `s-s0 in A3` estimate without a truncated solution.

For M33 itself, the angular identity for `B` and the residual subtraction
give exactly (4.5). The cases `j=2,3` retain the original rows `0,1`:
the missing `S_0,S_1` coefficients vanish because `d_0=d_1=0`.
Supergeometric decay later makes both residual parity constants zero.

The Hankel-square identity gives the upper and lower radial bounds.
With `xi<3/5`, the tail ratio bound implies
`|e_j|>xi^(j-1)/5` for `j>=128`. The subsequent bounds
`|delta_j/e_j|<15 H_j*`, `|delta_(j-2)/e_j|<40 H_(j-2)*`
give a row bound `30j H_(j-2)*` by the ordinary row triangle inequality.
The ratio `H_(l+1)*/H_l*=64/((2l+1)(2l+3))` controls all later rows.

The finite blocks are the even indices `2,...,128` and the odd indices
`3,...,129`. Extending them by the identity includes all their discarded
finite-to-tail upper entries in `H-H0`, as required. The fresh finite
inverse and the analytic bound give
`||H0^-1||<1000`, `||H-H0||<10^-200`, and hence
`||H^-1||<2000` by a convergent Neumann series on `ell-infinity`.
The actual `q` is supergeometrically decreasing; the exact row identity
then gives the same decay for `S,Y,BY,X`, proving the full boundary
series and pole reconstruction. No finite row test stands in for the
infinite inverse.

## Fresh replay and source binding

The supplied `certify_complex_dipole.py` code block was reconstructed
inside `carrying_replay/`, retaining its mathematical algorithm. It ran
with the sole installed interpreter authorized by the user:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' -X utf8 `
  'results/20260908T220432Z_588a8c1209c3/carrying_replay/certify_complex_dipole.py' `
  --output 'results/20260908T220432Z_588a8c1209c3/carrying_replay/complex_dipole_certificate.replay.json'
```

The process exited zero. Runtime: Python 3.12.14, python-flint 0.7.1,
768-bit Arb/Acb arithmetic. Both 64-row blocks passed; full row-sum balls,
root brackets, raw stdout/stderr and the exit code are retained.

Source SHA-256:
`43b9a184bff93eaf9b9305b1c1b50efc4f88727cb90b9b930415dd3c27532e00`.

Fresh certificate SHA-256:
`ddcd76c83290d9040506a19e98b72643d9a229f7ca634112bdfb5500b83f3436`.

`replay_manifest.json` records these bindings and runtime details.
The source hash is for the locally reconstructed code block, not a
claimed byte identity to an unavailable original source file.

## Consequence and limits

The independently reconstructed `E7` remainder has logarithm
`o(r^(1/3))` uniformly in angle. Thus, once the main reflected upper
bound for `W_R^0` is established, its strictly positive exponential
coefficient allows the same bound for `W_R` by the triangle inequality.
Under the separately stated positive lower bound for the ideal kernel,
the same remainder divided by that kernel is exponentially small.

No lower bound for the actual completed contrast, actual second-order
nonrange, nonlinear continuation, original coefficient-one-plane pair,
or unrestricted obstacle uniqueness follows from this audit. The older
second-order range/kernel/load countertests are not premises of the
`A5/A7` bootstrap. The external primary-source verification is recorded
by the root rather than claimed as a separate source audit here.

Structured records `carry-01` through `carry-06` were persisted in
`statement_checks` before this report was delivered.

The root subsequently requested the wider auxiliary audit and two further
exact rational replays. They are completed in `carrying_auxiliary_audit.md`,
with records `carry-07` through `carry-12` and the separate
`carrying_replay/exact_replay_manifest.json`. They found no additional gap
or error. All new replay artifacts are covered by the updated replay
checksums.
