# Independent auxiliary carrying-proof audit

Run: `20260908T220432Z_588a8c1209c3`.
Reviewer: inherited GPT-6 Astra/ultra, `RH_MODE=AUDIT_RH`.
This supplements `carrying_audit.md` and records the root's second bounded
assignment. Only the supplied packet and current verification workspace
were used. No former verdict is a premise.

No substantive mathematical error or gap was found in the claims audited
below. There is no first unsupported implication in this reviewed subset.
Primary-source checking and the overall verdict remain with the root.

## Second-order Taylor equation and all-degree angular identity

In `SECOND_ORDER_RANGE_AUDIT` Section 1, the expansion convention includes
`epsilon^2 Z` and `epsilon^2 g`, without an additional factor one-half.
Thus Taylor expansion of the radial boundary has second-order coefficient
`Z_R+f_R partial_r W_R+kappa_R Psi g_R+(f_R^2/2)j1''(R)Psi`.
The Bessel equation at a root gives `j1''(R)=-2 kappa_R/R`, exactly yielding
`Z_R+Q_R+kappa_R Psi(g_R-f_R^2/R)=0`. Fixed-angle radial graphs need no
angular Taylor term. A linear incidence path gives a purely outgoing
second coefficient. Changing from the additive plane derivative to the
plane-minus-base derivative changes `Q_R` by `-kappa_R Psi f_R`, a real
multiple of `Psi`; this leaves the imaginary phase conditions unchanged.

Section 2's associated-Legendre identity follows from the differentiated
Legendre ODE and the exact identities
`t P_n'=nP_n+P_(n-1)'` and
`t P_n''=(n-1)P_n'+P_(n-1)''`.
The coefficient of `P_n'` is `-(n-1)(n-2)`, and the lower parity coefficients
are `4(2j+1)`. Multiplication by `-sqrt(1-t^2)` gives the claimed
Condon--Shortley formula. The proof is all-degree; the replay described
below is additional finite transcription evidence.

## Shell resonances and the real Fredholm obstruction

Section 3 uses consecutiveness of the first two positive `j1` roots.
The function `-r j1(r)` is strictly positive inside the interval and is a
Dirichlet ground state for the `l=1` radial operator. Its factorization
proves nonnegativity on compactly supported test functions and then on
`H_0^1(a,b)` by density. Adding `[l(l+1)-2]/r^2` rules out every `l>=2`
radial resonance. The `l=1` radial nullspace is one-dimensional by ODE
uniqueness. For `l=0`, the root intervals allow only the candidate spacing
`b-a=pi`, which contradicts both `tan a=a` and `tan b=b`. Therefore the
entire Dirichlet kernel has exactly the three degree-one angular modes.

Section 4 applies Green's identity with the inner outward normal equal to
minus the radial normal; this gives the signs and the factors `R^2` in
the displayed three complex boundary moments. Spectral inversion on the
orthogonal complement of the bounded-annulus Dirichlet kernel gives
sufficiency, with smoothness from elliptic regularity. The moment map for
real `h` sends it to `(A_xx+i A_xy,A_xy+i A_yy)`. Its image is exactly the
three-real-dimensional subspace `Im v_x-Re v_y=0`, because the Gram matrix
of `theta_x^2, theta_x theta_y, theta_y^2` is positive definite. These
test functions use only azimuthal modes `0,2,-2`.

Consequently the sole unremovable real scalar is
`Im integral bar(Psi)[b^2 kappa_b Q_b-a^2 kappa_a Q_a] dOmega`.
For actual first-order data `W_R=-kappa_R Psi f_R`, conservation of
`Im(bar(W) grad W)` implies exactly that scalar condition. This establishes
annular solvability after real shape corrections, and no outgoing extension
is inferred at this step.

## Isolated central outgoing range

In Sections 5--6, the positive basis is `T_l=s P_l'`, with spherical squared
norm `4 pi l(l+1)/(2l+1)`. Writing the boundary coefficient `c_l` and using
the two imaginary trace conditions gives
`Im c_l=-q_a,l` and
`C_l=(Re tau_l q_a,l-q_b,l)/Im tau_l`, where `c_l=C_l-i q_a,l`.
Vanishing `Im tau_l` is equivalent to a radial shell resonance, so all
denominators for `l>=2` are nonzero. At `l=1`, the Wronskian gives
`1/y1(R)=-R^2 kappa_R`, and the required relation is precisely the
preceding Green scalar compatibility.

The sufficiency theorem assumes the stated divisible form
`Q_R^(1)=Psi F_R(t)` with `F_R` smooth on `[-1,1]`. In that class, rapid
decrease of `C_l` and smoothness of the data give rapid decrease of the
complete `c_l`. The compact-radial Hankel bounds and derivative recurrence
give convergence with all spatial derivatives. At the poles, the quotient
of the constructed trace by `Psi` is a rapidly convergent `P_l'` series;
all of its derivatives converge uniformly on `[-1,1]`. The phase equations
make this quotient real after adding the prescribed forcing. Thus the
isolated central block is sufficient exactly as stated. Other azimuthal
blocks and a full second-order continuation are not supplied by it.

## Actual weighted current, growth necessity, and exact tests

Section 7's multiplication of
`f=-(Psi K+bar(Psi)bar(K))/kappa` with
`partial_r W=A+Psi^2 L` gives exactly the three azimuthal amplitudes in
(7.2), including the central factor `K A+(1-t^2)bar(K)L`.
Projection against `Psi P_l'` yields
`q_R,l=-F_l(R)/(kappa_R N_l)` because
`bar(Psi) f=-bar(W)/kappa_R`. Weighted current conservation then gives
the displayed bulk term using
`grad P_l'(t)=P_l''(t)(d-t e_r)/r`. Only the `l=1` weight is constant;
no vanishing of all higher moments is inferred.

Section 8's necessary entire-growth bound follows from
`n_l=(Im tau_l) C_l`, rapid decrease of `C_l`, the all-order factorial
upper bound for `Im tau_l`, and the geometric coefficient bound for
`P_l'`. The resulting complete series is bounded by
`sum (3ab(1+|t|))^l/(l!)^2`, hence by an exponential in
`sqrt(1+|t|)`. This is only a necessary range test.

The analytic hostile forcing in Section 9 is smoothly divisible by `Psi`
and has no resonant degree-one coefficient. Its forced real coefficients
satisfy `|C_l|>= (l+1)!/[C(ab)^l]` and therefore are not rapidly decreasing.
It is an exact counterexample to shell compatibility implying outgoing
central solvability, not a replacement for the actual plane forcing.

Section 10's auxiliary family is the exact algebraic identity
`j1+((exp(2i delta)-1)/2)h1 = exp(i delta)(cos delta j1-sin delta y1)`.
The implicit root derivatives are `R'(0)=y1(R)/kappa_R`, and
`partial_delta U|0=i h1 Psi`. The scattered part is outgoing and its
singularity remains inside the balls. Its incident field is the explicitly
stated complex Herglotz base; it is not a coefficient-one-plane pair.

## All-azimuthal homogeneous kernel and invariance

In `HOMOGENEOUS_KERNEL_AND_ROBUSTNESS` Section 1, the finite positive
Hankel-square coefficients strictly increase in `l` except for their
common `m=0` coefficient, with a further positive highest term. Thus for
`l>=2` the outgoing phase increment between `a` and `b` is strictly less
than the `l=1` increment. The latter is exactly `pi`, using
`h1=-exp(ir)(1+i/r)/r` and
`b-a=pi+atan b-atan a`. Consequently `Im tau_l>0` for all `l>=2`,
`Im tau_1=0`, and `Im tau_0<0`.

The real trace condition pairs azimuthal orders `m` and `2-m`. Keeping a
full pair preserves smoothness and the real trace condition, including
at the poles. The exceptional `m=0,2` pair is exactly the homogeneous
`B diag(tau)-diag(bar(tau))B` system. Smoothness gives rapidly decreasing
coefficients and bounded parity tail sums, so the replay-backed M33 inverse
applies and removes this pair. This use includes the infinite-tail bridge,
not just the finite matrix.

For the remaining modes, the imaginary part of the cross-boundary inner
product is the sum of `Im tau_l` times squared inner coefficients.
There is no `l=0` mode, and all `l>=2` terms are strictly positive, so they
vanish individually. The real phase pairing excludes `l=1,m=-1` because
its `m=3` partner is absent. The survivor is a single real multiple of
`h1(r)Psi/h1(a)`, equivalently a real multiple of `i h1(r)Psi`.
The alternate proof in `FULL_FIRST_ORDER_KERNEL` uses the same argument
pair by pair and the same exceptional block; its conclusion agrees.

Adding this homogeneous mode to the additive plane first derivative
changes its shape speed only by a real constant on each sphere.
The linear cross terms in its quadratic forcing have azimuthal orders
`0,2`; the square term is purely `l=m=1`. Therefore all nonresonant
central coefficients, and their range defect, are invariant. The claimed
resonant imaginary increment `t^2 y1(R)` has the correct two-radius
compatibility. The interpolation correction only adds the stated real
phase contribution and does not alter the nonresonant assertion.

## C/J/G reduction and corrected all-index carrier estimates

In `ACTUAL_PRODUCT_REDUCTION` Section 1, conjugating the imaginary DtN
part changes its sign, giving exactly the displayed `q^C`, `q^J`, and
`q^G`. The highest degree in the real commutator cancels identically,
leaving `2 sum_(j<m)(2j+1)(C_j-C_m)P_j`. The physical plane residual is
retained throughout.

`UNIFORM_SUMMATION_SUPPLEMENT` makes the abbreviated original asymptotic
argument complete. At `iT`, every angular lower-power term has the same
normalized positive phase. The all-index multipliers lie between one and
`exp(l/(2T^2))`. The leading `K` sum is exactly
`-A T^-2(2x^3+3x^2)exp(x)`, `x=zT`; replacing `x` by
`x exp(1/(2T^2))` changes it by a relative `O(1/T)`. The complete
coefficient errors have the same order after summation.

For the real commutator, the highest output index is `m=l-2`, with
coefficient `4(2l-3)/R` up to a relative `O(1/l)`. The bound for
`c_j/c_m`, the linear bound for `|C_j-C_l|`, and the geometric factor
`(4T^2)^(-n)` control every lower index `j=m-2n`. Their full relative
majorant is `O(T^-2)exp(m/(2T^2))`, uniformly in `l`. The exact highest
coefficient identity sums to `-(4Az^2/R)exp(x)`; errors involving
`1/(m+2)` are controlled by `integral_0^1 t exp(ut)dt <= exp(u)/u`.
Thus the claimed `DK` asymptotic and quotient follow with all tails.

The exact highest-term ratio includes
`E_(l-2)^0(T)/E_l^2(T)`; the supplement explicitly supplies this factor
and handles it globally. The preserved original abbreviation is therefore
corrected within the submitted packet, not an outstanding unsupported
step. The required actual hypothesis
`Re lambda_l=-(l+1)/R+O(1/l)` follows directly from the radial derivative
recurrence and normalized Hankel large-order estimate.

These estimates concern the growing single-carrier ray. They establish
no lower bound for reflected factors or for the final completed defect.

## Fresh exact arithmetic replays

The two supplied standard-library sources were reconstructed verbatim
inside `carrying_replay/`, without their surrounding Markdown fences.
Both were run with the existing authorized Python and `-X utf8`; neither
installs or imports a new package. Both exited zero.

| Source | Fresh checks |
| --- | --- |
| `exact_angular_checks.py` | 62 associated-Legendre identities, 64 weighted norms, Gram minors `3,3,8` |
| `exact_coefficient_checks_stdlib.py` | 54 projections, 11 lower-angular cases, exact rational polynomial `c1/c2` identities |

`exact_replay_manifest.json` binds the copied sources, full output JSON,
raw logs and exit codes. The source hashes are
`456635f89e5c18c0e8d17e3a6cef5095aacd5faeaac42525d72ce3228117aa91`
and `243fb07bc6c0b6514a17562571e3b00ed7f4c67421a801ce4bc89586de21e266`.
The fresh output hashes are
`4648cafe7c341a7c5ece95d6c5a29dfe9526d4dac3ca9a134bcc27e45281baed`
and `86e3151d5a655fbfac8e1c096d223124e59fd9b3521ad43590382178c45a573f`.
These checks supplement the all-index proofs and do not establish a
growth theorem from a finite angular sample.

Structured records `carry-07` through `carry-12` were persisted in
`statement_checks`. No actual error or gap was suppressed or replaced
by an additional assumption.
