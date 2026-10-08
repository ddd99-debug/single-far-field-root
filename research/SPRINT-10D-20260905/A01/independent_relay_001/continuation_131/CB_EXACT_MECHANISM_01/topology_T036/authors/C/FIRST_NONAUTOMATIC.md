# C / J036-v1 — first analytic checkpoint

Role: independent AUTHOR C, not final reviewer. Requested gpt-6-astra / ultra; backend UNKNOWN. No descendants or fresh calls. RH_MODE=RETHLAS_ONLY. Allowed history: current task, J036/v1, two mandated baseline aliases, and targeted original sources. All writes confined to this directory. Current assignment supersedes historical schedule and memory/search retry requirements.

For two adjacent regular fluid cells with a common normal n pointing from cell a to cell b, define j=V_b-V_a and h=partial_n V_b-partial_n V_a. For every compactly supported test function phi, integration by parts gives

    <(Delta+k^2)V,phi> = integral_interface (h phi - j partial_n phi).

Thus eliminating a nodal value jump does not eliminate the monopole layer h. A lawful weak solution needs both j=0 and h=0 in the appropriate weak trace spaces. On ordinary overlap, for row-sum-one coefficients V_a=U+d_a(U_S-U), the FIRST NONAUTOMATIC CHECK is

    (d_b-d_a) (gamma(U_S-U), partial_n(U_S-U)) = (0,0).

If d_b differs from d_a, complete Cauchy cancellation is required on an open seam; a mere reflection-odd value zero is insufficient.

Actual availability imposes a second condition independent of traces: G_2 is covered by G_D union G_(S D); points where both copies are unavailable cannot be target fluid. In a cell in D but outside closure(S D), the only available row-sum-one field is U_S. At an interface lying on partial D but inside G_2 intersect G_(S D), reaching that cell from an original-U region requires U_S=0 and matching actual normal data on the original wall. This would provide an analytic continuation of U through that wall; it is not furnished by reflection alone.

First unproved physical arrow: produce an actual D and a legitimate overlap/availability transition with the required full Cauchy agreement, then a strictly different bounded smooth connected material whose entire connected exterior is covered and whose complete wall is a real complex-zero wall. Hidden overlap components are not assumed equal from far-field equality. No global uniqueness claimed.

Status: preliminary analytic derivation, to be completed with topology and targeted full-prior reconstruction; no verification submitted.
