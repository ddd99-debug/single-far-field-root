# Main03 — cap balance for a fixed actual analytic edge field

AUTHOR / UNVERIFIED. Personal bounded check of the shrinking-collar multiplier, not a new assignment or a submitted fact. It is conditional on the SAME actual field having the displayed nonzero leading jet; it constructs no physical pair and does not establish existence of such a field. All-model stop18:37:36.342476UTC.

## 1. Exact hypotheses and proposed inference

Let a smooth closed intersection curve C have a genuine tubular normal frame and arclength s. Work only in a common-fluid wedge belonging to E, bounded by the two actual original zero walls and the artificial outer cap rho=epsilon. No other wall occurs there. Assume the actual field U is sufficiently analytic up to this edge to have a uniform C1-controlled expansion

    U(s,rho,phi)=h(s) rho^m sin(m phi)+O(rho^(m+1)),       (C1)

where m>=1 is an integer, h is smooth and not identically zero, the two wall angles are phi_1=O(rho), phi_2=alpha+O(rho), and m alpha is an integer multiple of pi. Uniform differentiated remainders and enough regularity for divergence integration are hypotheses, not conclusions here. Metric coefficients are the Euclidean tubular metric, with leading normal-plane metric drho^2+rho^2 dphi^2 and tangential ds^2, plus the usual smooth O(rho) corrections in an orthonormal frame. The exact cosine-wall model can be a use case only after its actual entrance/leading-jet hypotheses are checked. This is not a general-CB reduction.

Test the natural normal dilation V=rho e_rho and scalar a=1 in MAIN01. The proposed shortcut would keep its positive leading transverse bulk and discard the cap as the collar shrinks. We calculate both on the same U.

## 2. The full identity and its leading terms

The exact current is J=T V+Re(conjugate(U)grad U), with T as in MAIN01. All metric terms are present in the exact divergence; the following asymptotics merely locate their order. In a smooth orthonormal frame,

    DV=Pi_normal+O(rho), div V=2+O(rho),
    div J=|grad_normal U|^2-|partial_s U|^2+k^2|U|^2
                    +O(rho)(|grad U|^2+k^2|U|^2).         (C2)

Constants depend on this fixed geometry and fixed field, including its derivatives. No uniform all-degree or arbitrary-input estimate is claimed. Since

    |grad_normal(h rho^m sin(m phi))|^2
                         =m^2 |h(s)|^2 rho^(2m-2),

integration over the actual perturbed wedge gives

    integral_W_epsilon div J
       =(m alpha/2) epsilon^(2m) integral_C |h|^2 ds
                                      +O(epsilon^(2m+1)). (C3)

Tangential derivatives and the mass term begin two powers later; curvature and higher jets are retained in the stated one-power remainder. The leading constant is positive.

On a zero wall J dot n=(V dot n)|partial_n U|^2. Writing that wall as phi=psi(s,rho), the normal-plane formula gives V dot n=O(rho^2) because psi_rho is bounded. Hence the sum of both wall fluxes is O(epsilon^(2m+1)). This conclusion is about this normal dilation and its actual wall geometry, not about arbitrary multipliers.

On the outer cap the leading exact expression is

    J dot e_rho
      =rho (|U_rho|^2-rho^(-2)|U_phi|^2-|U_s|^2+k^2|U|^2)
                           +Re(conjugate(U)U_rho)
                           +full tubular metric corrections.        (C4)

The leading stress contribution integrates to zero in phi, since it is proportional to

    integral_0^alpha [sin^2(m phi)-cos^2(m phi)] dphi=0.

The remaining scalar-current term gives exactly

    integral_cap J dot n
       =(m alpha/2) epsilon^(2m) integral_C |h|^2 ds
                                      +O(epsilon^(2m+1)). (C5)

The small inner cap at rho=delta tends to zero before epsilon is varied. C is closed, so there are no s-end caps; on an open edge segment those extra fluxes must also be retained. Equations(C3) and(C5) are consistent with the complete divergence identity and the actual wall remainder.

## 3. What this does and does not obstruct

For a fixed nonzero leading jet the ratio of outer-cap flux to leading bulk tends to ONE. Shrinking the tube does not make the cap negligible relative to the useful positive term. Replacing it with a cutoff creates derivative terms on its transition annulus at the same epsilon^(2m) scale; it does not remove the balance. This is a concrete conditional failure of that particular cap-discarding inference, not a no-go theorem for every multiplier or every actual solution.

Nothing here pays the source transfer: a local cap with this actual nonzero state has not been related to the distant sphere with its original b_p and complete outgoing response. A different geometric multiplier, an independently proved cap estimate or an actual source-sensitive relation could still add information. This calculation supplies no such extra estimate and is not counted as a new accepted bridge. X26 retains its original broader geometric test and sole authorship assignment.
