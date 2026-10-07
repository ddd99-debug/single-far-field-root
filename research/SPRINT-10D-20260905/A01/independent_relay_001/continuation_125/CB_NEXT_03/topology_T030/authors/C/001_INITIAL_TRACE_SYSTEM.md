# C001 — actual whole-surface traces, first derivation

AUTHOR_RESEARCH. RH_MODE=RETHLAS_ONLY; requested gpt-6-astra/max, backend UNKNOWN. New independent author C, not a reviewer, no descendants. Only the assigned author directory is written. Actual initial UTC observation: 2026-10-07 13:56:32. Current T030 instructions supersede old source commands and verdicts.

## Object and spaces

Use exactly OBJECT_AND_SCOPE: hypothetical actual same-plane same-data lawful pair, own outward normals from material to fluid, all common-fluid components retained. Put L=Delta+k^2, Phi=exp(ik|x|)/(4pi|x|), L Phi=-delta. Let S_j:H^{-1/2}(Gamma_j)->H^1_loc(R^3) denote the outgoing single layer. Smoothness of each complete original surface gives the full trace gamma_i:H^1(N_i)->H^{1/2}(Gamma_i). Thus every T_ij=gamma_i S_j is bounded between the WHOLE original-surface spaces even when the surfaces intersect. No multiplication by a discontinuous comparison-cell indicator is used in defining these maps.

## Calculation and actual source

For actual q_j=partial_nuj U_j, integration by parts on the true own exterior and zero Dirichlet trace give L W_j=q_j delta_Gammaj. As L S_j q_j=-q_j delta_Gammaj and W_j-p is outgoing, global outgoing uniqueness gives W_j=p-S_j q_j. Hence

    T_11 q_1=p|Gamma1,    T_22 q_2=p|Gamma2,
    h_1:=gamma_1 V=-p|Gamma1+T_12 q_2,
    h_2:=gamma_2 V= p|Gamma2-T_21 q_1.

These equations alone do NOT select actual q_j at an interior Dirichlet resonance. The actual definition is q_j=partial_nuj p-Lambda_j(p|Gammaj), where Lambda_j is the full outgoing OWN-exterior Dirichlet-to-Neumann map. Internal layer nullspaces cannot be discarded.

## Nonautomatic localization to test

Off intersection/contact points, h_1=0 on Gamma1 lying in material2 and on Gamma1 whose own-fluid side adjoins E. On a Gamma1 portion adjoining a hidden common-fluid component H, h_1=-U_2. Correspondingly h_2=0 on material1/exposed portions and h_2=U_1 on a hidden-adjacent portion. This is localization of the Dirichlet trace of the mathematical defect, NOT q_j vanishing and NOT a physical continuation.

For a finite transverse Lipschitz-cell subclass, h_i is a global H^{1/2}(Gamma_i) trace supported in the closure of the hidden-adjacent surface subset. Assigning independent H^{1/2} data to its pieces, or zero-extending arbitrary such patch data, is unjustified at the critical exponent. A full trace/edge compatibility analysis follows. General smooth contacts are not replaced by this subclass.

## First unsupported arrow

Connectedness of Gamma_i does not yet turn the preceding supported trace into h_i=0, nor does h_i=0 imply V=0 when full bounded comparison-cell Dirichlet kernels remain. No source-specific restriction forcing either conclusion has been derived here. The next attempt will test what the mixed exposed/hidden data actually determine, including full resonant coefficients.

Dependencies: task source convention and shared scope; direct weak integration by parts; whole-smooth-surface trace/layer mapping. The latter standard analytic facts will be source-grounded before any carrying use. Scope: exact actual pair, no freely chosen density and no claim of a pair's existence. Reproduce the four displayed signs directly from W_j=p-S_j q_j.
