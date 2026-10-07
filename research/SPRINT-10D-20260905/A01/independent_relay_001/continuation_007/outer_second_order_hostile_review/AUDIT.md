# Independent hostile audit of the complete paired block

Scope: the entire eight-section candidate
`COMPLETE_PAIRED_BLOCK_AND_TWO_JET.md`, SHA256
`7a11257a9980e1b00b8c399862ffac52d79043117e75b58e414c0d12e4bf3c3c`,
its new certificate source, full output, and stated first-order application.
This is an independent mathematical review with an actual certificate replay;
it is not a native-verifier verdict. No original-goal conclusion is made.

Finding: no substantive error or missing implication was found in the stated
formal outgoing range theorem. No mandatory mathematical repair is requested.
One optional clarification would be to state explicitly in Section 1 that
the equation is `(Delta+1)Z=0`, rather than leaving k=1 implicit in the
outgoing convention and unscaled spherical functions. The formulas and the
application consistently use k=1 and, for the plane direction, d=e_z.

## 1. Scope and angular identity

The theorem quantifies over six entire scalar functions A_R,B_R,M_R and over
smooth outgoing Z on the closed exterior r>=a. The real displacements may be
arbitrary smooth functions on the sphere. The asserted equivalence is a
linear range statement for the displayed complete Taylor boundary equations.
It does not claim that the actual C_l satisfy the remaining condition.

With T_l=sP_l' and H_l=s^3P_l''', the derivative of the Legendre ODE gives
`(1-t^2)P_l'''=4tP_l''-(l-1)(l+2)P_l'`. Differentiating
`tP_l'=lP_l+P_(l-1)'` and using the telescoping derivative expansion gives

`(1-t^2)P_l'''=-(l-1)(l-2)P_l'+4 sum_(j<l,j=l mod 2)(2j+1)P_j'`.

The j=0 term vanishes. Multiplication by s proves (5) at every degree,
including l=3, where the quotient identity is
`15(1-t^2)=-2P_3'+12P_1'`. Thus E's factor 4 and diagonal
`-(j-1)(j-2)` are correct. Both T and H have the same sign relative to
the Condon--Shortley Ferrers functions, so using these positive derivative
conventions in both amplitudes introduces no relative sign change.

The derivative-Legendre expansion is the orthogonal expansion in weight
1-t^2. The preceding Taylor polynomial has degree l-2 and is orthogonal to
P_l'. Its approximation error and polynomial normalization give decay
faster than every geometric sequence for entire input. Conversely the
finite polynomial coefficient bounds imply local uniform convergence with
all complex derivatives. The parity-tail operator E preserves this decay.

## 2. Conjugation and the new tridiagonal system

Put U_R=sum tau_R,l X_l P_l' and V_R^out=sum tau_R,l Y_l P_l'''. Away
from the poles, division of the paired trace by Psi gives

`exp(-2i phi)(U_R+A_R)+s^2 exp(2i phi)(V_R^out+B_R)`.

Reality is equivalent to
`U_R+A_R=s^2(V_R^out+B_R)#`. This yields
`X=E bar(Y)-f_a` and `diag(tau)X-E diag(bar(tau))bar(Y)=-f_b`.
Eliminating X and conjugating reverses both sides, giving exactly (8),
including its right-hand side `bar(f_b)-diag(bar(tau))bar(f_a)`.

For the residual difference, before collecting S coefficients one gets

`L_(j-2)-L_j=(e_j+d_j delta_j)Y_j-d_(j-2)delta_(j-2)Y_(j-2)`
` +(bar(tau_j)-bar(tau_(j-2)))S_(j+2)-(R_(j-2)-R_j)`.

Substitution of Y_j=S_j-S_(j+2) gives the three coefficients of e_j H:

- at S_j: `e_j+d_j delta_j+d_(j-2)delta_(j-2)`;
- at S_(j-2): `-d_(j-2)delta_(j-2)`;
- at S_(j+2): `-(1+d_j)delta_j`.

This independently verifies (9)--(10). At j=3 and j=4 the previous d is
zero, but R_1 and R_2 remain in the right-hand side. Consequently no lowest
boundary row is lost. HS=q only makes residuals constant within each
parity; the separately proved L_j->0 is essential and correctly supplied.

## 3. Entire-tail estimates and the new interface indices

The positive spherical square identity gives the lower Hankel bound from
its last term. In the normalized successive-term estimate, writing
m=l-p+1 shows that the required inequality reduces to
`(2m-1)(l+m)-m(l+1)=(m-1)(l+2m)>=0`.
The exponential majorant and square root therefore give exactly (12).
The integral representation gives the stated regular-Bessel bound without
a large-order asymptotic assumption.

The reverse triangle inequality, the two Hankel bounds and xi<3/5 give
the displayed lower bound for e_j for all j>=128. Directly taking the
imaginary part of h_l(b)/h_l(a) gives the two terms in the delta estimate;
division by e_j gives constants 15 and 40. These bounds depend on positive
real a,b, as required. They do not silently apply a real-radius modulus
identity at complex radii.

For H-I, the absolute row sum is bounded by
`(1+2d_j)|delta_j/e_j|+2d_(j-2)|delta_(j-2)/e_j|`.
Using d_j<=j/4 gives (15). The exact ratio of H_l^* implies that
`j H_(j-2)^*` decreases for every j>=130. This is an all-tail assertion,
not a finite sampling conclusion.

The new finite blocks are precisely 3,5,...,129 and 4,6,...,130; each
has dimension 64. The remaining rows begin at 131. They are all bounded
by the conservative value `30*130*H_128^*`. Tail-to-finite couplings are
already included in those rows. The only omitted finite-to-tail entries
are in rows 129 and 130. Their respective bounds
`15(1+j/4)H_j^*` are below `503 H_128^*`, hence below `3900 H_128^*`.
No interface row has been omitted by shifting the old index sets.

H_0 is the two new finite blocks plus the infinite identity. The finite
inverse bound and complete interface/tail bound give
`||H_0^(-1)(H-H_0)||<10^-197`. Factoring H on ell-infinity and summing
the Neumann series proves the asserted full inverse bound <2000. Finite
nonzero e_j covers 3 through 130; the analytic tail overlaps it at 128.

## 4. Reconstruction, outgoing condition and pair uniqueness

Entire F_R gives supergeometric f_R,j. Multiplication by tau or division
by the geometric e lower bound preserves that decay. Bounded S followed
by its exact tail equation gives supergeometric S and Y; this argument
does not infer pointwise decay merely from bounded invertibility. E and
the inner equation then give supergeometric X. The residuals tend to zero,
so both original low rows and all high rows hold.

For a<=r<=M, (12) bounds h_l(r)/h_l(a), and the derivative recurrence
adds only polynomial degree factors for each fixed derivative order.
The spherical harmonic polynomial representation handles angular poles.
The resulting series agrees mode by mode with the outgoing solution of
its smooth inner trace. This identifies radiation without an unjustified
exchange of the infinite series and the large-r limit.

The exact trace identity is

`bar(Psi)|Psi|^2 V_R#+Psi^3 V_R=2 Psi Re(Psi^2 V_R)`.

Hence `h_R,pair=-2 Re(Psi^2 V_R)/kappa_R` is a real analytic function
of Cartesian angular coordinates, with valid complete traces at both
poles. No division by a vanishing normal derivative is left unresolved.

For a smooth homogeneous solution restricted to these two sectors,
harmonic coefficients are rapidly decreasing after polynomial changes of
normalization. Their parity tails are bounded, so H injectivity applies
and gives Y=0 and X=0. This proves the claimed pair-sector uniqueness,
without asserting uniqueness of the full central solution.

## 5. Central block and necessity for an arbitrary smooth solution

The phase equations are exactly
`Im c_l=-q_a,l`, `Im(tau_l c_l)=-q_b,l`. Writing c_l=C_l-iq_a,l
gives the sign in (3). At l=1, tau_1 is nonzero real; its sign is not
assumed positive. Thus the scalar condition is precisely the one stated.

If Im tau_l vanished for l>=2, the real cross-product radial solution
would be a nonzero two-endpoint Dirichlet solution. Its derivative at a
has nonzero magnitude 1/a^2 by the Wronskian. The positive function
phi=-rj_1(r) on the interval of consecutive roots gives the nonnegative
l=1 quadratic form first on compactly supported functions and then on
H_0^1 by density. Adding the strictly positive angular-potential term
excludes that solution. The proof does not extend a differential equation
across an endpoint using a merely H_0^1 extension.

Necessity of rapid C_l follows from smooth spherical harmonic traces.
Conversely rapid C_l and supergeometric q_a,l give rapid c_l and a
smooth outgoing field. All fixed derivatives of P_l' are polynomially
bounded on [-1,1], so the quotient series by Psi has a smooth extension
in t to both endpoints and yields a smooth zonal function on the sphere.
The coefficient phase equations make it real there.

In an unrestricted smooth solution, averaging h in phi gives a real
smooth zonal function. The m=1 equation depends only on this component;
other sectors cannot change the central phase equations or hide slow
central coefficients. For sufficiency, the central solution plus the
uniquely constructed pair solves all three forced sectors. No forcing
remains elsewhere. This establishes the full stated equivalence, including
smooth divisibility, rather than only a necessary central projection.

## 6. Actual first-order application and interpolation

The complete frozen first-order construction was reread, not replaced by
its old native verdict. It supplies the actual supergeometric angular
solution, entire K_R, the complete boundary identity
`W_p=-kappa_R Psi f_R`, and the two-sector radial derivative.
The new application follows by exact multiplication:

`A_R=-K_R# P_R/kappa_R`, `B_R=-K_R L_R/kappa_R`,
`M_R=-[K_RP_R+(1-t^2)K_R#L_R]/kappa_R`.

The complete fixed first-order dependency has SHA256
`7981c6d507e0aaf211ca8a2c865c645b4a330a121b1cffbcf8759c93f9504b11`.
Only the new outer-block certificate was replayed in this audit; no claim
of a new replay of the old first-order certificate is made. The complete
first-order construction and its finite computation remain explicit
carrying input to the controller's forthcoming full native submission.

Current conservation applied to W_p in the annulus gives the displayed
shell flux identity with b^2 and a^2 surface factors and opposite inner
normal. Angular integration against bar(Psi) kills the paired sectors
and all derivative-Legendre coefficients except l=1. The Wronskian gives
`kappa_R y_1(R)=-1/R^2`, hence
`tau_1=a^2 kappa_a/(b^2 kappa_b)`. This proves exactly the scalar
compatibility, not rapid decrease of the remaining C_l.

The coefficient of epsilon^2 in a radial Taylor boundary evaluation is
`Z+f_R partial_r W_p+kappa_R Psi g_R+(1/2)j_1''(R)Psi f_R^2`.
Since `j_1''=-2kappa_R/R`, h_R=g_R-f_R^2/R is correct. Replacing W_p
by W_p-U_0 changes Q by `-kappa_R Psi f_R`. Choosing
`h_R,new=h_R+f_R` cancels that term exactly without changing Z.
These extra terms have azimuthal orders 0 and 2; they are absorbed by the
real displacement, not discarded from a three-sector projection. They
cannot alter the central coefficient condition.

## 7. Actual new certificate replay

All four initial author files were snapshotted before replay. The new
source SHA256 is
`0553c85cee90766e9ffe2fdb8b3ba1efc53b6d54f4be3202a49852ed9399ec57`.
It uses the new d_j=(j-1)(j-2)/(4(2j+1)) and the new index sets.
Its Acb matrices match (9) entry for entry. Exact fmpq bisections and strict
Arb signs preserve both root enclosures; unresolved signs would raise.
The Hankel recurrence includes every needed coefficient and denominator.

The independent replay used the existing Python 3.12.14 interpreter and
python-flint, with precision 768 bits. It exited zero, stderr empty.
The complete fresh JSON is 18,471 bytes and is byte-identical to the
author's output, SHA256
`a2da94b4588c6ba84f4da152c71a65c2580f767595344facbf3738dc3f628de5`.
Every one of the 128 saved inverse row-sum enclosures was produced by
the new program. Full source, output and command metadata are in
`input_snapshots/` and `replay/`. This finite certificate supports the
finite step only; Sections 3--5 above verify the infinite bridge.

## 8. Primary-source checks and conclusion

The cited identities were checked again against the public primary DLMF
pages during this audit. The exact spherical square coefficients and
finite sum match [10.49.17--18](https://dlmf.nist.gov/10.49#iv).
The initial outgoing convention agrees with
[10.49.6](https://dlmf.nist.gov/10.49.E6), and the derivative recurrence
agrees with [10.51.1--2](https://dlmf.nist.gov/10.51).
The Wronskian sign agrees with [10.50.1](https://dlmf.nist.gov/10.50.E1).
The angular conventions agree with the real-argument Ferrers formula
[14.7.8](https://dlmf.nist.gov/14.7.E8). These sources are used only for
those standard formulas; none supplies the new inverse or range theorem.

All necessary hypotheses used here are in the stated auxiliary problem:
the fixed positive consecutive j_1 roots, k=1, entire scalar loads,
smooth real displacements, and a common smooth outgoing field. The
application retains the exact specified first derivative. The proof
does not claim convergence of a Taylor series, a nonlinear family, actual
central decay or nondecay, the coefficient-one plane endpoint, an original
uniqueness theorem, or an admissible same-data counterexample.

No native call, package installation, extra model, B action, Git operation,
external publication, or Goal-status modification was performed.
