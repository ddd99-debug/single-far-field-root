# Physical gap review — no supported new author action

Date: 2026-09-08. Status: substantive impasse in this bounded review; original A/B unresolved. This is a fresh nonauthor mathematical assessment, not an additional native verifier verdict or a terminal result.

## Statement audit

Keep the prescribed arbitrary $k>0$, $d\in S^2$, and exactly $p(x)=\exp(ikx\cdot d)$ with coefficient one. For every bounded open obstacle $D\subset\mathbb R^3$ with a $C^\infty$, one-sided boundary and connected exterior $G_D=\mathbb R^3\setminus\overline D$, the physical field is $U_D=p+u_D^s$, with Helmholtz throughout $G_D$, zero Dirichlet trace on the entire boundary, and outgoing Sommerfeld radiation. Neither the obstacle nor its boundary is assumed connected.

The unchanged target is universal injectivity of the full complex far-field function at these prescribed parameters, or an exact distinct admissible pair with equal full complex far fields. No nesting, analyticity, symmetry, size, noncritical-boundary, or connected-common-exterior hypothesis may become a terminal restriction. A counterexample must satisfy every physical obligation above on both complete exteriors; equal asymptotics with nonzero boundary traces is insufficient.

## Material reviewed

Read RESUME.md, CONTROLLER_NOTICE.md, CURRENT_PHYSICAL_BRIDGE_SOURCES.md, and the complete statement, blueprint, and actual verifier_response.structured.json for N16_momentum_v1, N17_smooth_contact_v1, N18_visible_structure_v1, and N19_hidden_component_v2. All four recorded native verdicts are `correct`, with empty critical_errors and gaps. This review found no new defect in the scoped claims used below.

N18's nearest-zero disk arguments correctly place the necessary cap or disk-containing thin gap in the unbounded common exterior before transferring the zero trace. In the opposite-normal case the nearest-zero endpoint is shown visible before applying the angle bound. Thus simply reopening that local visibility step is not a supported new physical attack.

N16 excludes its specified scalar momentum monotonicity, not all invariants. N17–N18 leave genuine geometric cases. N19's fields have explicitly nonzero Dirichlet traces, and its no-surface theorem concerns one complex source only. Extending either N19 conclusion to general physical outgoing fields would introduce an unproved hypothesis or implication.

## Exact diagnostic of a possible global step

Consider the still-permitted separated nested case $\overline{D_-}\subset D_+$, and suppose the complete physical far fields agree. Put $\Omega=D_+\setminus\overline{D_-}$ and $U=U_{D_-}|_\Omega$. Equality in the connected outer exterior transfers the zero trace to all of $\partial D_+$, so $U=0$ on $\partial\Omega$. No connectedness of $\Omega$ is required.

Green's identity gives exactly

\[
\int_\Omega |\nabla U|^2=k^2\int_\Omega |U|^2.
\]

The current $J=\operatorname{Im}(\overline U\nabla U)$ satisfies $\operatorname{div}J=0$ and has zero boundary trace. The real stress tensor

\[
Q_{ij}=\operatorname{Re}(\partial_iU\,\overline{\partial_jU})
-\tfrac12\delta_{ij}(|\nabla U|^2-k^2|U|^2)
\]

satisfies $\operatorname{div}Q=0$, directly by Helmholtz. Since the tangential derivatives vanish on the Dirichlet boundary, the divergence theorem gives

\[
\int_{\partial\Omega}|\partial_{\nu_\Omega}U|^2\nu_\Omega\,dS=0.
\]

These identities supply an eigenvalue relation and vector balance, not a positive discrepancy determined by the one measured far field. Projecting the vector identity on the prescribed $d$ introduces the changing sign of $d\cdot\nu_\Omega$. Neither radiation nor the coefficient-one plane has added a sign after restriction to $\Omega$. Treating one of these identities as a strict inclusion inequality would require a separate new theorem; it does not follow from the identities.

This is a diagnostic calculation, not a proposed new result or a claim that every global invariant is impossible. It explains why the immediate current/stress continuation does not provide a supported replacement for N16. The shell spectral relation also supplies no justified conversion of atomic incident data into an $L^2(S^2)$ incident density; the previously documented countermodel forbids assuming that conversion.

## Decision and evidence threshold

No genuinely new, precisely supported global physical reduction emerged from this review. I recommend no additional author continuation based solely on a renamed request to exclude a second complete zero boundary, to impose boundary nonvanishing, or to repair the one-source ansatz by unspecified superposition.

The audited physical source assumes the relevant derivative nonvanishing; the cited local singular-set results permit curves. An exact physical boundary critical circle would decisively refute a universal claim excluding such circles, but the present sphere scan supplies neither an exact example nor an exclusion certificate. Even proving universal absence of those circles would address N18's transverse part while leaving separated boundaries and additional components to be treated. Broadening that scan is not, by itself, a new global reduction supported by this review.

A meaningful later continuation needs a stated new implication with quantified hypotheses and an independent reason to believe it, together with a short potential falsification test. Decisive negative evidence would be an exact admissible physical field violating that implication. Decisive terminal evidence remains either a proof covering every original admissible pair, including separated and hidden configurations, or an exact distinct pair with all boundary, PDE, radiation, and full-complex-data conditions proved. Numerical smallness, local zero-set models, a smooth non-Dirichlet continuation example, or a formalized local kernel do not meet those thresholds.

No new candidate is proposed. Any possible future attack discussed here is UNVERIFIED guidance, not a result. No service, native inference task, other agent, device-A operation, or remote write was started. Only this controller-side review file was written. No new Lean or terminal proof claim is made.
