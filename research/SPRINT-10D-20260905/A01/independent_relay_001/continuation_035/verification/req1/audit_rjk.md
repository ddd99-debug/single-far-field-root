# Independent bounded audit: R, J, K

Run: `20260913T024138Z_4f2eb7d602ee`

RH_MODE: `AUDIT_RH`. Allowed history: the supplied proof and task instructions only. Model policy inherited: `gpt-6-astra`, `ultra`. No prior verdict was used. This note does not adjudicate carrying C or N independently, promote any repository claim, or supply a final original-target audit.

## Target and dependency boundary

The target is a uniform local family over the compact `(u, chi)` cylinder, retaining the precise affine coefficient of the full plane, with two actual whole zero walls, two real finite incidence coefficients, their stated first coefficient, and exact simultaneous coefficient removal by winding. It is not a plane endpoint theorem. The analysis below reads R, then J, then final K in that order. C's full inverse/certificate and N's actual exact-width propagation are antecedent dependencies requiring their own independent checks.

## Sequential findings

### R1: actual projections and normal factors

The decomposition `f = R f + zeta S f`, the formula for `J_b`, and its elimination of real multiples of `c_b` agree exactly. At the base, `R B = alpha` is a nonzero constant. The use of this real combination avoids a false division by the individual complex normal. The normal estimates claimed here rely on N and are strengthened at their terminal widths in J.

### R2: Hilbert completion

The conversion from unnormalized Legendre coefficients to orthonormal coefficients has the correct half-power: `s = p - 1/2 = -1/4`. A banded tail with row sum below `.1` and at most twelve off-diagonal entries per column has column sum below `1.2`; its Hilbert operator norm is consequently below `sqrt(.12) < 1/2`. Positive angular width embeds the weighted space into bounded sequences. Solving with the actual finite head, then using uniqueness of the bounded tail, legitimately identifies the weighted solution with C's bounded solution. This is not an unjustified inference from an infinity-norm inverse alone. Appending the two finite controls gives the stated isomorphism after omitting row zero.

### R3: varying modulus and deformed real operator

The row normalization `D_n(Q) = (Q/qbar)^(n+1) D_n` correctly accounts for the changed exponential width. The spherical multiplier satisfies

`partial_Q log[Q^(-l) H_l(b)/H_l(bQ)] = 1/Q + O(1/l)`.

Thus the radial comparison is in operator norm, rather than a comparison of two different unnormalized exponentials. Conditional on N's exact-width bound and the proved multiplier bounds, the output multiplication and coefficient reflection have the advertised fixed-space estimates. At the base, R7 gives exactly `A_t = A` and `G_j = P_j` with the normalization shown in the proof.

### R4: projected derivative

Let `V` be R10. The chosen outer velocity gives `R V = 0`. The projected equation gives `P_(>=1) J_b V = 0`; since `R V = 0`, this is `P_(>=1) S V = 0`. Hence `V = zeta c` for one real constant, exactly as asserted. The sign of the outgoing inner response is `-E(c_a h_a)`. The material derivative at the actual inner zero wall has no missing tangential boundary term, and the outer normal derivative in R10 has the correct sign.

### R5: real nonlinear remainder and flux

The separated walls allow the inner deformation map to be supported away from the outer wall. Its quadratic variational remainder can therefore be upgraded by constant-coefficient interior estimates in a fixed neighborhood of the outer wall, as described. The flux coefficient is

`integral Im(conjugate(zeta) B) dS = -4 pi b^2 v alpha`,

which is nonzero. Thus a residual of the form `zeta c + remainder` controls the scalar `c` by the remainder. This argument retains the actual normal derivative and actual surface measure. R6 properly states that this real-norm one-step estimate alone is not an iteration theorem.

### J1: terminal-width uniform estimates

The higher-weight rotation argument keeps the quarter-power normalization. Including the zero derivative, the rotated r-th derivative norm has the correct comparability with `(l+1)^(2r) exp(2 tau l)/(l+1)^(1/2)`. In the Laplace integral proof, the terms of an even total derivative order have an even number of odd derivatives of its positive factor, so the retained lower-bound term is legitimate for `l >= 2r`; finitely many lower degrees are covered by the zero derivative. Consequently the output index in J2 is `p+r-1`.

For `r=4`, differentiating the radial solution gives actual normal factors in `A_tau^(p+3)`. Their rotated functions are in `H^(7/2)(S2)`, which embeds in `C^2`. This supplies the multiplier regularity actually used by R. The final K's fixed pole-disk explanation supports the endpoint divided-difference estimates without a false raw-mu derivative count. Endpoint limits can be taken from smaller widths using the uniform bounds and Fatou. No additional issue was identified in these estimates locally, conditional on N's base variational/propagation construction.

### J2: conformal realization and losses

The full Laurent solution J3 solves both equations

`f_n + f_-n = 2 B_n`,

`Q^n f_n + Q^(-n) f_-n = 2 A_n`.

The mean increment `dQ = Q(A_0-B_0)` is correct. The normal component of `w Phi'(w) f(w)` is `r sqrt(J_r) Re f`, and changing the inner radius contributes `dQ sqrt(J_Q)`. Therefore the constructed map increment has precisely the prescribed two normal velocities. The extra outer material derivative is `Im f * partial_theta F`; its factors are respectively odd and even in the angular parameter, giving the claimed regular analytic product at both axes.

The expressly corrected derivative domain is essential: the twelve-derivative estimate is used on `H-3 delta`, not on `H-2 delta`. A sup estimate of size `delta^(-3) e`, followed by twelve Cauchy derivatives, gives `delta^(-15) e`. This correction is present in the supplied proof and is used again in K.

### J3: complex modulus and actual analytic remainder

On a small complex neighborhood of the positive modulus interval, the radial series provide the same high-degree estimates in terms of real parts of logarithmic distances; finitely many low Hankel denominators remain separated from zero. Conjugation by `Q^(-xN)` cancels the increasing weight in the forward Green factor, leaving a bounded reverse factor. The fixed input choice

`sigma0 = h-delta-min Re log(1/Q)`

has output width at least `h-delta`; the largest geometry width is at most `h-delta + 2c delta`, as required. The uniform bounded operator estimates and holomorphic finite harmonic matrix elements give the stated local operator holomorphy on the smaller parameter disk. More explicitly, scalar Cauchy estimates give Taylor coefficient operator bounds `M/R^n`, and thus an operator-norm convergent series. On `C([0,1], A_sigma0^p)`, apply these estimates to finite harmonic inputs and evaluation at each `x`; the scalar Cauchy remainders are uniform in `x`, so their derivative limits remain continuous. Finite harmonic inputs are dense uniformly on the compact image of a continuous Hilbert-valued function. Complex arguments of Q only rotate the annular source arguments, leaving the displayed modulus bounds unchanged. I found no sign reversal or unresolved norm-holomorphy issue in these comparisons.

If the increment norm is `B <= C delta^(-15) e`, a parameter disk of radius `c delta/B` gives a quadratic Cauchy remainder of size `C delta^(-32) e^2`. The later `delta^(-40)` allowance includes the retained tangential term and the flux-controlled scalar. This is an actual configuration-map remainder, rather than an inference from the preceding real C^m remainder.

### J4--J5: infinite iteration and scope

With `A=C delta0^(-40) 2^80`, the recurrence gives `w_(n+1) <= w_n^2` for `w_n=A 2^(40n) e_n`. Its explicit bound controls the sums of twelve-derivative geometry increments, modulus increments, and coefficient increments, and implies every step's condition `e_n <= c delta_n^16`. A fixed positive limiting annulus remains. The physical limiting zero traces follow from convergence of the actual forward problems and residuals. The prescribed-first-field conclusion here is limited to J's original compatible trial; it is not incorrectly imposed on K's later selected zeros.

### K1--K2: compact cylinder and actual family

The elementary formulas for the degree-one and degree-two radial mismatches have nonzero factors, and the identity `j_j(b)-E_j j_j(a)=i phi_j(b)/H_j(a)` has the correct sign. The explicit controls have scalar forcing exactly `P_j`. The dependence on the compact `(u, chi)` cylinder uses fixed nonzero constants `v`, `alpha`, and the uniform carrying inverse. The initial actual residual in K5 is `t exp(-i chi) f`, of order `|t|`; K does not incorrectly import the compatible trial's order `t^2`. The same iteration estimate therefore starts with order `|t|` and has uniform constants if C and N pass their independent checks.

### K3: exact coefficient expansion

The initial normalized real inverse differs from its base inverse by `O(t)`, and the initial forcing is `t r_chi+O(t^2)`. Solving the first two rows gives `d_j=(A h-r_chi)_j`; the sign in K8 is therefore positive under C's residual convention. The first updated residual is `O(t^2)`, so all later coefficient increments sum to `O(t^2)`. This establishes K9 for the actual limiting coefficients, rather than substituting a formal tangent coefficient for them.

### K4--K5: winding and preserved limits

Conditional on C's certified endpoint determinant signs, the two boundary loops have winding `+1` and `-1`. The uniform `O(t)` error for `c/t` preserves their nonvanishing and winding. A zero-free cylinder would give a homotopy of loops with unequal winding, which is impossible; the exact zero is interior. This proves simultaneous removal of both actual controls for each small nonzero `t`, without requiring a continuous selection. K explicitly distinguishes a derivative relative to a moving base from a fixed-base prescribed W. Its scaling retains the exact plane amplitude, and no continuation to `t=1` is inferred.

### Continuity check at t = 0

For K's initialization, all total geometry, modulus, and finite incidence corrections are uniformly `O(|t|)`. Each finite step is continuous on its strict analytic domains; the uniformly summable estimates give continuous limits on the common limiting annulus and for the actual forward problems. Consequently the cylinder family is continuous also at `t=0`. This does not rely on continuity of an arbitrary operator obtained by changing a raw exponential weight. Separately, the uniform remainder in K9 gives `c/t -> C(u) v_chi` uniformly and therefore the claimed extended continuity of `c/t` at zero. The statement does not claim a continuous selection of the zeros produced by winding.

## Local disposition

No independent critical error or gap was identified inside R, J, or K in this bounded audit. This is conditional on the independently reconstructed validity of carrying C and N; it is not a verdict for the complete submission. The first dependency boundary left to the root audit is the carrying exact-width actual propagation and carrying full inverse/certificate, rather than any replacement of the original physical target. No external reference was independently checked in this subtask; the root reference audit must cover them.

Terminal lane verdict: `CHECKPOINT`.
