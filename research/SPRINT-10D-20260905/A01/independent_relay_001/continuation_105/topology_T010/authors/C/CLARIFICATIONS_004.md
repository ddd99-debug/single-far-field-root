# AUTHOR C — precision additions to the physical budget

These additions preserve earlier bytes and sharpen two implementation-free domain details of PHYSICAL_BUDGET_003.

1. **Interior representation sphere.** The old source lemma gives convergence for |x|>R_src=A0 exp(-eta), which is an OPEN radial inequality. Choose a fixed R_gen satisfying R_src<R_gen<inf R_A on the branch box. Use the actual value and normal derivative on |x|=R_gen, or its actual outgoing Dirichlet representation, to generate the complete exterior field. The sphere and closed ball of radius R_gen lie strictly inside A. After centering their center is -z e3. Thus whenever PHYSICAL_BUDGET_003 refers to a generating source ball or its clearance, use R_gen instead of the analytic convergence threshold R_src. No value at the convergence endpoint R_src is required. The same inequalities hold with m_src=min R_A-R_gen>0.

2. **Temporal differentness and C104 range.** Before the optional use of the C104 nonzero-velocity conclusion, reduce t_* further so that t_*<t_K for the K obtained from the C2 SECTION geometry/center bound. This ensures the actual path lies in the exact small-t range of that lower theorem. The upper budget, nesting, source clearance, and SC/CB membership do not use C104. It is used solely for nonzero centered velocity if differentness from the preceding time-state, in addition to A!=B, is required.

3. **Dimensionally correct source identity.** In centered coordinates the actual time derivative of the incident is f0+dot c_sec.Q_z+z' D I_z, with D=partial_3-i. The recovered center variable is the barycenter of the UNcentered inner body, not the already zero barycenter of A^c. The identity ell(tau)=1 is evaluated at the centered base. These conventions prevent adding the translation term twice.

4. **Core low coordinates.** Formula (C2) is written on the same meridian angular chart as the selected inverse. If one changes to radial coordinates before reading the low coefficients, transport BOTH the operator and the profiles P_j. The weighted omega_j always uses the transported profiles and actual dS. No spherical P_j substitution is licensed at deformed geometry.

These points do not supply the missing actual normalized root, G1, G2, or the original-plane endpoint.
