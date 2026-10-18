# C146 input005: calculate the complete Green form at a transverse source divisor

AUTHOR_RESEARCH calculation to check, not an accepted continuation theorem. This follows the actual Gamma_epsilon construction of input004 and the author's thin-collar intersection obstruction. It is aimed at the FULL physical period, not an arbitrary loading or a topological substitute for it.

On the paid complex source collar M_epsilon, let u_sigma be the actual analytically continued physical field, nu the holomorphic chosen normal (chi nonzero), q=(Y-v)^2, and choose local holomorphic source coordinates (q,t) at a noncritical source zero. Write dS=A(Y,q,t)dq wedge dt and B=(v-Y) dot nu. Both are actual holomorphic functions on this paid chart. On the double cover w^2=q, the COMPLETE source Green form

  eta_sigma = [Phi_sigma partial_nu u_sigma - u_sigma partial_nu Phi_sigma] dS

with Phi_sigma=exp(sigma i kappa w)/(4 pi w) becomes

  exp(sigma i kappa w)/(2 pi) [A partial_nu u_sigma
     - A u_sigma B (sigma i kappa w-1)/w^2] dw wedge dt.

The functions A,u_sigma,B and partial_nu u_sigma in this expression depend holomorphically on q=w^2 and t. Since exp(sigma i kappa w)(sigma i kappa w-1) has constant coefficient -1 and ZERO coefficient of w, the displayed two-form has a double pole but NO w^{-1} residue. Its leading singular piece is C_sigma(Y,t) w^{-2} dw wedge dt with C_sigma=A u_sigma B|_{q=0}/(2 pi), and is locally exact, with primitive -C_sigma(Y,t) w^{-1}dt. This needs a sign/orientation check, but the zero of the simple-pole coefficient is independent of that sign.

This calculation is preparation. It neither makes eta holomorphic without keeping the primitive terms, nor kills every global period, nor supplies a closed transported cycle in the collar. In particular, a cycle lifting the original real source class can be obstructed even in the branched cover: pi^*[q=0]=2[w=0] makes an odd local intersection of the projected class incompatible with a closed lift confined to that separated divisor piece. Source-cycle escape or detour chains and their seam primitives may remain necessary. Do not infer global zero periods from this local no-residue statement.

Please check this against the actual full two-trace form. Then determine whether the exact primitives can be patched over the forced detours using already paid actual data, with their entire seam term retained and estimated. The old endpoint full germ is the calibration. A residue-free local singularity may explain why the geometric obstruction does not force a field singularity, but only a genuinely new same-Q crossing or a nonautomatic constraint on the ACTUAL arriving correction counts as the main task. If the primitive cocycle cannot be controlled, identify its actual data and first unpaid term instead of setting it to zero or naming it a harmless period.
