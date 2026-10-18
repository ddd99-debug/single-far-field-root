# C146 input012: global complete Green primitive on the proposed support-tube root cover

AUTHOR_RESEARCH derivation to check, coupled to input011. It is not an accepted full source transport or T_QN proof.

Use source coordinates z_n=(a+b)/2, z_t=(b-a)/(2i), z_l=s with a consistently oriented real frame. The volume factor is J0=1/(2i), so vol=J0 da wedge db wedge ds. Let q=b(a-a0)+s^2 and e be the SAME actual Helmholtz source field on T_A, not a free loading. Write
 E(q,b,s)=e(a0+(q-s^2)/b,b,s), alpha=(s/b)db-ds.
Let Phi_sigma=exp(sigma i kappa w)/(4 pi w), w^2=q, and take the full Green two-form
 eta=Phi_sigma i_grad(e)vol - e i_grad(Phi_sigma)vol.
Check this matches your eta orientation (otherwise reverse the entire identity consistently).

Direct substitution gives
 i_grad(q)vol = J0 [4q/b db wedge ds + 2dq wedge alpha],
 i_grad(e)vol = J0 [(2E_b+2s E_s/b+4q E_q/b)db wedge ds
                          +dq wedge (E_s/b db+2E_q alpha)].
Here E derivatives are at fixed q, so all ordered source changes are retained.

A candidate GLOBAL primitive on w!=0 is
 beta= -J0 E exp(sigma i kappa w)/(2 pi w) alpha.
A direct derivative then gives eta=d beta+H, with
 H=J0 exp(sigma i kappa w)/(2 pi) {
       dw wedge [E_s/b db+4E_q alpha]
       +[(2w E_q-sigma i kappa E)/b] db wedge ds }.
Unlike a local surface-chart primitive, this uses the GLOBAL nonzero source coordinate b throughout the actual tube. All coefficients of H are holomorphic at w=0. Check the signs, factors and the fact that the actual E remains holomorphic on the entire lifted tube. Closedness of eta away from the branch set follows from the full Helmholtz Green identity, so closedness of the extended H would follow by holomorphic identity. No residue is dropped.

If this identity and input011's full-cover contraction are correct, then for every compact CLOSED lifted two-cycle Z contained in that cover and avoiding w=0, integral_Z eta=integral_Z H=0. Exact beta contributes zero only on a genuinely closed lift. A chain with root edges, an unpaired side, or a D cap outside T_A is not covered. The full physical source surface also is not generally contained in T_A. This cannot cancel C145's nonzero C_E term by fiat.

Use the result, if verified, on the actual intersection-joining construction: identify which differences really are such closed lifted tube cycles, which boundaries remain, and whether this provides an original full Cauchy germ in a target NEIGHBORHOOD beyond all old zero domains. A static zero period at Y_* is not a source/target transport. The target's own critical point moves through the tube boundary when the target moves through Y_*, which can change the relative Cauchy class. The already paid G may supply the missing local source face but is not itself a new middle advance.

This is a possible precise way to pay a COMPLETE C-type tube term instead of guessing it small. It is not a claim that every escape term lies in that class. Do not submit a further reviewer merely for the algebra; only if the full main-mechanism use becomes a mature new carrying result.

