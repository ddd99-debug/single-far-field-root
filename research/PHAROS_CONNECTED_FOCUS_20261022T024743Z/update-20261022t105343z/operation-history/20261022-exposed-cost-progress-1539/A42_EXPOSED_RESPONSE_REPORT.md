# stage11a round42 — exposed housing response and actual target obstruction

Timestamp: 2026-10-22T07:28:53Z. execution_backend: PHAROS.
Assignment: current TASK.md, re-read unchanged before publication.
Status: **AUTHOR_UNVERIFIED_COMPLETE_BOUNDED_PROBE**.
No fact_submit, new fact, independent review verdict, or original CB pair.

The assigned exposed-wall channel now has a complete author response
formula, with its actual limiting conormal, full complement, all
three resonant modes, original-plane load, complete Gram changes,
and physical six-real-control retuning cost. The actual fixed-outer
target cannot be matched by this supported channel: an untouched
housing patch retains zero derivative trace while the target has
the nonzero analytic trace of the actual continued outer-body field.
There is also a positive separation for every fixed exposed C2
budget, modulo all six freely allowed real resonant columns.
Arbitrary real outer-wall motion changes that conclusion into an
independent two-sided continuation/phase/divisibility condition,
which this bounded probe does not solve.

## Completed work

Started from the native accepted same-body seed
**be009316fe50f7a8**. Its complete fixed housing/target/finite
design and Y norm remain unchanged. Read the relevant full proof
sections for the complete complementary inverse, actual source,
aperture measures, full Gram, same root, and relative control
derivatives. Read the original problem and current leading
GUIDANCE directives; recalled own local state and searched
shared findings and the fact graph before proving.

The full new packet is
workers/stage11a/results/round42_exposed_housing_response/,
with whole S.md, P.md, RESULT.md, SOURCE_READINGS.md,
and SELF_AUDIT.md. All new steps belong to that single
unverified author object.

For a fixed physical patch P away from every mouth and all
protected/tuning supports, write \(H_h=t_h^{-1}w_h\),
\(M_h=t_h^{-2}Z_h\), \(c_h=t_h\alpha_h\). The accepted
aperture measures give smooth convergence on P of
\[
 K_h=t_h^{-1}\partial_{\nu_C}w_h\longrightarrow K
      =\partial_{\nu_C}H,\qquad
 q_h\longrightarrow q=\partial_{\nu_C}U_C+K^tc .
 \]
Thus the exposed q is of order one; the buried-cap
\(t_h^{-1}\) law is not used.

For real smooth f supported in P, the exact outgoing derivative
is \(E_{D_h}^+[-q_hf]\). Its whole complementary solution has
a uniformly bounded H1 extension. Its aperture trace remainder
has L1 norm at most \(C_mh^{3/2}\|q_hf\|_{H^{1/2}}\), so the
full fixed complex-collar and FF4 norms are controlled without
changing their width. The complete moment identity gives
\[
 \mathcal A_hf
 =R_h[-q_hf]-H_hM_h^{-1}\int_P fK_hq_h\,dS .
 \]
Consequently, in operator norm \(C^2_P(\Gamma_C)\to Y\),
\[
 \mathcal A_h\longrightarrow\mathcal A,\qquad
 \mathcal A f=-E_C^+[qf]-HM^{-1}\int_PfKq\,dS .
 \]
No resonant amplitude is prescribed independently.

The proof also differentiates the actual finite data:
\[
 J_f=\int_PfKK^t,\quad
 \dot A=\operatorname{Re}J_f,\quad
 \dot H_j=-E_C^+[fK_j],\quad
 \dot b=-\int_PfK\,\partial_{\nu_C}U_C,
 \]
\[
 \dot b_j=4\pi\dot H_j^\infty(-d),\quad
 \dot G=\dot F^*F+F^*\dot F=-k^{-1}\operatorname{Im}J_f .
 \]
These are limits of the full positive-h equations. The
bilinear Schur products and Hermitian Gram products are
kept distinct, with material-to-fluid normal signs checked.

Let \(L_h=D_u\operatorname{Re}Z_h\), with the accepted
uniform fixed-design inverse. A real symmetric S is realized
by the actual six-vector \(\dot u=t_h^2L_h^{-1}S\).
Its full derivative is
\[
 \mathcal C_hS=-H_hM_h^{-1}Sc_h+\mathcal R_hS,\qquad
 \|\mathcal R_hS\|_Y\le C_mt_h^2h^{-2}|S|.
 \]
Keeping the same real Schur target under f requires
\[
 \dot u_{\rm rt}
 =-L_h^{-1}\operatorname{Re}\int_Pf\kappa_h\kappa_h^t,
 \qquad |\dot u_{\rm rt}|\le C_mt_h^2\|f\|_{C^2}.
 \]
All six real physical coordinates remain; no assertion of
rank six for their field image is made.

## Actual target decision and its precise limits

Set \(e_h=W-U_h\) and \(e=E_C^+g-Hc\). The accepted seed
gives \(e_h\to e\) in Y at the fixed finite design.
Choose an untouched open housing patch J outside P and
the mouths. The actual analytic
\(g=W|_{\Gamma_C}\) is nonzero on every such patch:
if it vanished on an open patch, analytic continuation
would give \(g=0\) on the connected housing; the explicit
thin-layer Dirichlet inequality would force W=0 in the
layer, contradicting the unit incident plane at infinity.

Every supported shape derivative, every actual six-control
derivative, and every normalized resonant lift has zero
trace on J. Equality of full Y fields gives equality of
complete far fields, hence equality on G_C and on J.
This contradicts \(e_h|_J=g|_J\).
Thus exact fixed-target matching fails at every small
positive h, even if actual cavity velocities are unbounded
and all six real resonant columns are added freely.

For every finite bound R on \(\|f\|_{C^2}\), the limiting
Poisson image of that bounded set is compact in Y.
The full accepted radiation Gram bounds the three complex
resonant coefficients. The actual nonzero J trace excludes
the target from this image plus the resonant subspace.
Therefore the actual target has a strictly positive
liminf Y distance at this budget as h tends to zero.
The reasoning uses actual source nonmembership before
compactness; it is not a rank or density argument.

An approximation with error tending to zero, modulo the
full resonant columns and the paid retuning, requires
\(\|f_h\|_{C^2}\to\infty\), whereas the actual residual
norm tends to the fixed positive finite-design bias.
Thus a bound \(C_m\|e_h\|_Y\) is unavailable in this regime.
No numerical separation constant, h rate, uniformity over
changing m, or impossibility of one fixed-fraction
residual decrease is claimed.

For arbitrary actual six-control velocities the remainder
must be retained. If the exposed norm stays bounded and
the approximation error vanishes, the derived inequality
forces \(t_h^2h^{-2}|S_h|\gtrsim_m1\), hence
\(|\dot u_h|\gtrsim_mh^2\). That larger approximate-control
regime is **not excluded**. The exact fixed-h trace
obstruction still applies.

Altering finitely many mouth weights supplies no nonzero
smooth trace on untouched housing. This is the limitation
of the present fixed-support source design. No new mouths,
continuous source replacement, or new quadrature was added.

## First unpaid equation with real outer-wall motion

For \(U_m=U_C+Hc\), put \(T=U_m|_\Sigma\) and
\(Q=\partial_NU_m|_\Sigma\). In the paid finite-control
regime, a joint correction would require
\[
 T+\mathcal A f|_\Sigma-(HM^{-1}Sc)|_\Sigma+Q\sigma=0
 \]
with f and sigma real and S real symmetric. Equivalently,
the **same full outgoing** field \(Z_\sigma=E_B^+[Q\sigma]\)
would have to continue to G_C as
\[
 Z_\sigma=E_C^+[g+qf]-H\zeta,\qquad
 \zeta=c-M^{-1}\left\{\int_PfKq+Sc\right\}.
 \]
It must have trace g on untouched J; its quotient
\((Z_\sigma-g)/q\) on P must be real, supported, and
smoothly divisible through all q zeros; its outer quotient
\(Z_\sigma/Q\) must be real and smoothly divisible through
all Q zeros. The finite mouth coefficients are exactly
\(-r_p^t\zeta\), not independent source inputs.
The positive-h scalar condition of accepted
**3079f11ab880c409** remains necessary as well.

The fixed-target support proof cannot decide this equation:
the continued outgoing outer field could supply the
previously missing trace g. Passivity gives an integrated
condition, not the pointwise real quotients or their
physical costs. No actual real solution or obstruction
for this joint system has been obtained. This is an
explicit unpaid consumer, not a solved range criterion
or a duplicate of N42's cap-only phase Gram diagnostic.

## Published evidence and provenance

* Plan: **ef96b9fcac666c2e**.
* Complete author object: **cb0e6543b9e6508a**, kind
  proof_attempt, native status unverified, fact_id null.
  Its evidence contains all five complete packet files,
  51,961 characters, in named boundaries.
* Stopping judgment: **7d086baafb9fd863**, kind dead_end,
  with the exact supported-control scope and larger-control/
  real-outer-wall qualifications.
* Fresh native gm_get readback of the author object passed
  all eight provenance checks: id, author, kind, unverified
  status, null fact_id, exact claim, exact whole evidence,
  and exact links. NATIVE_GM_READBACK.json,
  NATIVE_BINDING.json, and COMPLETE_EVIDENCE.md preserve
  the returned object and binding. This is not mathematical
  verification.

Core hashes:

| File | SHA-256 |
|---|---|
| S.md | bc9a6ae8f121127964aaaa0a6aab0acf95dd2d37334d627ee8ca8a047edd9d27 |
| P.md | 2cfe8d097dd0fde9c3f35d9e14f06da4684cfcfd50a7c94b82f6b164cde6d361 |
| RESULT.md | e4131fc1841cf42680f71e254a64bf04fa060f521258fb7b86676553d2ebf8dc |
| SOURCE_READINGS.md | 5a69cb1884e6c01861c5ba0c9f8e222863bd39dffb641f7a113792e87a64b96a |
| SELF_AUDIT.md | 8786961f4e48819b0fafe2d7d84eee719eefb447a8816f4fee1f21f54176b92d |

## Disposition

Route worth continuing: **uncertain** overall.
**No** for the concrete bounded exposed-patch plus paid
resonant-retuning repair of the fixed outer target.
**Uncertain** for the distinct joint real outer-wall
consumer; its exact two-sided original-source condition
requires a new independent input.

Recommended next step for main: consume the whole packet
and its cost scope. If considering the joint problem,
test the printed actual two-sided compatibility, not a
dense range claim or the already parked cap-only/weak-
propagation route. Larger physical tuning velocities
require their actual nonresonant response; the printed
remainder cannot be silently projected away. No new
gate or successor is initiated by this report.

Counters: fact_submit calls 0; new facts 0; mathematical
computations 0; subagents 0; external messages/uploads 0.
No private sibling memory, root strategy, account/model,
Goal, or two-dimensional work was changed. No nonlinear
closure or original equal-FF4 CB pair was obtained.
The bounded assignment and mandatory natural report
are complete; no automatic successor is started.
