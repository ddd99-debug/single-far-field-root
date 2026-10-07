# Independent C/O certificate audit

RH_MODE: AUDIT_RH. History visibility: supplied statement, supplied carrying proof, and sequential-verification skill only. No historical verdict was read.

## Scope and result

The bounded audit covered C in its textual order (base, exact range equation, radial tail, shifted inverse, compatibility residuals, smooth reconstruction), then O sections 1–2 (uniform parameter-polynomial residual). No error or unsupported implication was found in those portions. This result does not accept the subsequent nonlinear carrying construction.

The first-column, row-1 compatibility value is certified uniformly on 0.08 <= u <= 0.09 by the supplied finite-support approximation and the exact infinite inverse. The independently reproduced enclosure is

    202.1976051417733826110163222487553637336555515422940813002929157499498031718610381822122365184269034
    <= C_00(u) <=
    241.8231513607728384693668490114584155892454425166066104923727745258750048881889414661275899285708542.

Thus the stated strict 202 < C_00(u) < 242 follows. The actual full-inverse estimate recomputed from the directed core norm and the analytic tail is 7.89820702051396378269... < 8.

## Proof checks

The exact base algebra, Wronskian signs, Hankel-ratio identities, q0+s0 decomposition, and nonzero real normals agree. The scalar range operator follows by expanding Im(B# E((1+zeta P3)h)); the two-M term includes every intermediate index. Row 0 is exactly redundant by alpha E0=beta E3 and f0=f3=0.

The l>=32 induction supplies signed y_l estimates, the ratio bounds for Re E_l, and a superfactorial relative imaginary bound. The normalized shifted operator has all backward columns retained. Its infinite tail has absolute off-diagonal row sum below 0.04. The directed finite preconditioner bounds imply a genuine Neumann inverse on bounded sequences; the argument is not a finite-section inversion.

The forcing estimate starts from the full plane coefficients and, after denominator normalization, is bounded by 20000*70^n/(2n-1)!!. Its monotonicity applies past the stated cutoff. Support 0..200 leaves a potential approximation contribution through shifted row n=203. From n=204 onward the residual is exactly the full forcing tail. The reproduction checked all 204 finite shifted rows and retained the rigorous infinite tail.

For O the unnormalized operator is exactly quadratic in x=u-0.085 and the forcing exactly affine. The degree-12 approximation gives a degree-14 true residual polynomial. Outward coefficient residuals divided by the minimum full-interval denominator bound give the uniform residual 0.05905420184930035250.... Multiplying by 8 and then by the full low-row absolute sum gives the correction included in the displayed C00 enclosure. Approximate solves and midpoint computations are used only to choose exact decimal approximants.

The C endpoint determinants and five finite nonresonance checks were independently reproduced, using one-column midpoint solves followed by the full infinite-residual bound. They match the supplied intervals. The low-degree signs and analytic exclusion for l>=7 give the stated resonance set. The factorial decay, coprime B/B# cancellation, outgoing Hankel reconstruction, and exact scaling are consistent.

## Separate final-statement issue sent to the root

O section 3 and the final theorem claim that the two normalized sets lie in the open lower and upper half-planes for all intervals 0 <= a0 < b0. At a0=0, each continuum meets t=0, hence its image contains z=0. Such a full image is not contained in either open half-plane. Only the positive-t portions have the stated strict signs. This issue is separate from the validated C00 certificate and must be assessed in the root's final report.

## Reproduction

Run the installed interpreter on reproduce.py and endpoints.py in this directory. They use only Python standard-library modules. The independently transcribed reproduce.py omits unused historical helper routines and changes only output handling; all mathematical interval formulas, directed precision, degree and support are retained. endpoints.py uses those same interval definitions and independently computes each approximate column.

Raw stdout/stderr are in reproduce.log and endpoints.log. Exact decimal approximate vectors are in reproduced_vectors.json; every finite normalized residual bound is in residual_rows.json. Reproduced bounds are in reproduced_certificate.json and endpoint_certificate.json. Hashes are listed in CHECKSUMS.sha256.

Terminal verdict for this bounded computational lane: CERTIFIED_NUMERIC.
