# 006. The available actual source positivity cancels between the two walls

Final check within the same source-to-cut-current attempt. No new theme or request for a role/service is opened.

## Exact positivity available from the actual original-p source

Use v_D=S_D q_D^p as in 004, with its distributional source and its exact interior value p retained. Its current has

    div J(v_D)=-Im(conjugate(p)q_D^p) delta_(partial D).

Integrate over a large ball and use its outgoing expansion. The layer's far field is -F_D in the fixed normalization, so

    -Im integral_(partial D) conjugate(p)q_D^p dS
       = k/(16 pi^2) integral_(S^2) |F_D(theta)|^2 dtheta.    (6.1)

The coefficient follows directly from v_D=exp(ikr)(-F_D)/(4 pi r)+O(r^-2): Im(conjugate(v_D)partial_r v_D) times r^2 tends k|F_D|^2/(16 pi^2). This check imports no unexamined optical-theorem convention.

For a nonempty admissible obstacle and this nowhere-zero incident wave the right side cannot vanish: zero scattered far field would give s_D=0 in the exterior by Rellich and then the impossible boundary value p=0. Thus there is genuine strictly positive radiation energy for EACH actual obstacle. It is not legitimate to dismiss all source positivity as unavailable.

## Substitute equal data and the complete shell, not independent sources

In the hypothetical pair F_A=F_B. Therefore the two positive numbers in (6.1) are equal, and their difference is zero:

    Im [ integral_(partial A) conjugate(p)q_A^p
          -integral_(partial B) conjugate(p)q_B^p ]=0.       (6.2)

In fact the full complex difference vanishes. Green's identity for the actual u and the entire conjugate plane in the shell, with u=0 on both walls, gives

    integral_(partial B) conjugate(p)q_B^p
       -integral_(partial A) conjugate(p)q_A^p=0.            (6.3)

The inner minus sign is the shell's outward normal -n_A. Thus the strongest directly available source positivity is entirely compatible with the automatic complete shell identity. It does not supply a remaining signed term for either open cut.

## Exact failed substitution

To use (6.1) against (5.2), one would need an additional relation expressing the cut pairing sum_i m_i F_i in terms of a sign-controlled source quantity that does NOT reduce to the cancelling difference (6.2). No such relation was obtained. Equating an open-cut flux with the closed-sphere radiation flux, or allocating the latter separately to toroidal cycles, is unsupported.

This closes the specific check requested by M: actual whole original-p Cauchy data, complete two-wall source matching, cut-current energy, and the genuine radiation sign were all kept. The result is still an automatic shell/source identity, not a new physical restriction, a realized compact current, or an exact pair.

## Dependencies and reproducibility

Equations 004 and 005 fix the objects, all source signs, and the open-cut quantity. Reproduce (6.1) by the displayed outgoing expansion and the distributional current divergence; reproduce (6.3) by Green's formula on the entire smooth shell. Neither a standard identity nor its recombination here is counted as the new input demanded by the task.

The absent input is the same first open arrow recorded in 005, now tested against actual radiation positivity. There is no claim that such input cannot exist.
