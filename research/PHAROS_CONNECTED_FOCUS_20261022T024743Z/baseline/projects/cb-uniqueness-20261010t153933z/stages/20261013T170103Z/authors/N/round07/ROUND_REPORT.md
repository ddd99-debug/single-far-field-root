# stage11n N07 natural round report

Report time: 2026-10-14 04:32:41 UTC.
Execution backend: PHAROS. Mathematical status: AUTHOR_UNVERIFIED.
Native submissions: 0. Helpers/reviews: 0. Mathematical computations: 0.
General N/X/CB/SC: OPEN. This local return does not close Stage11 or
start another round. The original ALLSTOP has not been changed.

## Completed assignment and answer to main's fixed question

The bounded alternative is complete as one whole author draft:

    stages/20261013T170103Z/authors/N/round07/DERIVATION.md

The two conserved complex Wronskians do NOT add an independent equation
for H_g in the specified complete angular/amplitude-level projection.
This conclusion follows from an explicit dependence identity at EACH
finite regular amplitude level, not from simply leaving a remainder.
It is not a refutation of other uses of the full spatial currents.

For the original canonical g=p-e_* with the entire E retained, let
n_lambda, H_lambda and J_lambda be the pushforwards from {rho>lambda}
of a g, rho beta.grad g and g grad rho.beta. Let M_lambda be the
actual g|grad rho| level measure, P_lambda the lambda-weighted radial
derivative of g, and T_lambda the lambda-weighted g beta.n_rho flux.
All are defined on the complete original superlevel set. The exact
phase-current transport identity is

    J_lambda=H_lambda-n_lambda'+T_lambda.

The Wronskian angular/radial currents K_sigma,lambda,R_sigma,lambda
then obey, for BOTH sigma=+1,-1,

 exp(-sigma i t)[K_sigma,lambda'-R_sigma,lambda]
   =n_lambda''+n_lambda+M_lambda-P_lambda-T_lambda'.

Both normalized residuals are the SAME scalar Green equation. Applying
Green directly to g and rho h(theta) on {rho>lambda} gives precisely
that row, including -T_lambda(h') and both other radial measures.
Thus the radial derivative flux was retained before establishing the
dependence; it was not suppressed to manufacture it.

## Zero-level and canonical transverse conclusions

The N06 logarithmic cutoff is reconstructed with cost bounded by
k^2 int rho/log(1/epsilon). The complete lifted level measures include
both regular-sheet phases and the actual arg q/arg(-r) phases of BOTH
physical walls, with no additional exceptional/critical mass.
The radial Wronskian line has limit -W_g. Its derivative and mixed
terms vanish by weighted Cauchy--Schwarz, while its g|grad rho| term
is the surviving two-wall/two-sided source.

The full logarithmic finite part is an explicit L2 function:

    J_g=H_g-n_g', n_g=a_T phi.

The limiting first-order residuals are

 exp(-sigma i t)[K_sigma'+exp(sigma i t)W_g]
                                  =n_g''+n_g+W_g.

A separate regular-level sequence kills P_lambda,T_lambda in total
variation and recovers the same equation. No claim of vanishing along
every regular level is made. The logarithmic cutoff limit is full.

The exact source written in original complex conormals is

 W_g(exp(sigma i t)h)
 =int_R |a_R|g exp(sigma i theta_R)[h(theta_R)-h(theta_R+pi)]
    +int_Gamma- p q_sigma h(arg q)
    -int_Gamma+ p r_sigma h(arg(-r)),

where q_+=q,q_-=bar q and r_+=r,r_-=bar r. Both values of g on physical
walls are p, not zero. The complete canonical e_* remains in g.

For psi=g-phi(theta), conditional mean zero gives

    H_psi=J_psi=H_g-a_T phi', K_sigma[psi]=0.

Thus the projection cancels the two specified fluxes; it does not
prove H_psi=0. The correlation left by N06 remains exactly

 C_psi=int(H_g-a_T phi')bar phi'
       =int overline(phi'(theta))rho beta.
                       [ik d p-grad e_*-phi'(theta)beta].

The FULL transverse radial/divergence relation, including the BV
derivative and both sheet/wall mismatches, is

    W_g-phi W=-a_T phi''-2a_T'phi' dt-k^2 phi M.

This is exactly the existing covariance equation. Its ordered smooth-
angular/logarithmic-cutoff limit is proved explicitly in Section 6.
The new conclusion is the precise dependence and cancellation mechanism,
not a repackaging of the old rho-weighted energy equality as progress.

## Actual-source consumer with the full transverse outer response

The manuscript constructs the actual outgoing forced response v_F of
the SAME canonical F(v)=int a psi bar v, using its fixed volume extension
and the full original inner-obstacle Dirichlet operator. In its actual
nonradiating branch w=v_F|Omega has outer Cauchy data zero. An arbitrary
zero-wall solution is not silently identified with this particular w.
Neither F(E)=0 nor these Wronskians is claimed to prove nonradiation.

With the complete weak conormals the exact original-plane work is

    <q_w,p>-<r_w,p>=F(g)=delta2>0.

The positive pairing uses bar g in the mixed Green current, explicitly
distinguished from the bilinear Wronskians used in the projection.

The phase-response coefficient eta is different from canonical phi.
For c=theta_*(rho a psi dx), use odd |m|>=3 coefficients
eta_m=c_m/[kappa(m^2-1)], w_H=rho eta(theta), w_T=w-w_H. The full
transverse source is a[psi-c_H(theta)/kappa], and its actual outer
conormal is

    r_T=|r|eta(arg(-r)).

It is not set to zero, nor asserted strictly nonzero. All E freedom
is retained; the individual L2 resonant coefficients need not stay
unchanged. With the two actual phase-column wall works R_H^-,R_H^+,

    Z_H=F_H(p)=R_H^-+R_H^+,
    <q_T,p>-<r_T,p>=delta2-Z_H,
    <r_T,p>=R_H^+,
    <q_w,p>=<q_T,p>+R_H^-=delta2.

The vanished angular Wronskian of psi is not form orthogonality of
w_T, does not set c to zero, and does not delete any outer response.
The two projected conservation laws therefore provide no opposite
comparison to this positive inner return.

## Published evidence and dependencies

Whole proof finding: 57d91089a982b89e.
Scoped obstruction: 867849f0ca0840c2.
Actual-source summary: authors/N/round07/SOURCE_CONSUMER.md.
Read/dependency ledger: authors/N/round07/DEPENDENCIES_AND_READ_LOG.md.

Only the exact accepted scopes of ccec61f8b1a236b2,
a47c11bc04d476f2 and 2abf707933a28273 are predecessors. All new and
previously unverified canonical/cutoff/response steps used here are
reconstructed internally in the one body. e1a was retrieved for
provenance but is not an additional predecessor: a47 already states
the needed strict phase-energy positivity. No new external theorem
is imported and no literature search or mathematical computation is used.

Real PHAROS fact_search/fact_get/gm_search/gm_add calls succeeded.
Installed CLI version remains UNKNOWN, as in the prior ledger: the
earlier --version attempt supplied argparse usage, not a version.
No historical reference hash is misreported as an installed version.

## Route assessment and recommended next step

Route worth continuing: NO for obtaining a new H_g restriction merely
by adding these two complete phase/level first-order equations.

Reason: their exact residuals agree with the same scalar Green row at
positive levels and at the full nodal limit. The canonical transverse
projection cancels H_psi against J_psi identically, leaving the actual
source correlation unevaluated. This is a specific algebraic dependence,
not a general impossibility or a physical counterexample.

Broader route assessment: UNCERTAIN. A next attempt should require an
independent estimate involving information outside this exact projected
system and tying the SAME q/r/e_* correlation to the complete forced
response, with its nonzero-possible outer conormal and all resonances.
Repeating the angular covariance equation, the rho-weighted identity,
or dropping the radial or transverse outer terms would not add control.

The current TASK was read again and compared to the saved snapshot; no
steering change was observed. Old N06 DERIVATION and the interrupted N05
source have the same hashes as at entry. New files, preservation hashes,
report copy and artifact checks are listed in the N07 index. No old
author bytes, control files, geometry, source prescription, measurement,
Git state, model/account, Goal or deadline were changed.

This is the natural completion of the assigned bounded N07 continuation,
before its 04:38 UTC report target. Main retains review/publication.
No native verification is represented by the author audit or byte checks.
