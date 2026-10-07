# Full phase and Cauchy matching: reconstructed interface, not a new result

Fix k,d,p and Phi_k=e^(ik|x-y|)/(4pi|x-y|), so (Delta+k^2)Phi_k=-delta. Let A compactly contained in B be the current smooth radial materials. The material normal at B points from B into its exterior. For q from the COMPLETE shell eigenspace, use S_Bq on both sides as an auxiliary mathematical layer. Its normal jump is exterior minus interior=-q. The two conditions are

  S_Bq|B=p|B,
  partial_nu^+ S_Bq+q=partial_nu p|B.

No single-layer inverse or nonresonance is assumed. If both hold, p-S_Bq is the outgoing-scatter-plus-plane solution outside B and its material normal is q. The interior layer is p by uniqueness of Cauchy continuation, not by an interior Dirichlet uniqueness assumption. Conversely S_Bq=p throughout B implies both conditions by the jump relation.

Choose xc strictly inside A and a ball of radius r contained in B. In a real orthonormal harmonic basis,
  p_lm=4pi exp(ik d.xc)i^lY_lm(d),
  mu_lm=int_B h_l^(1)(k|y-xc|)Y_lm((y-xc)/|y-xc|)q(y)dS.
The addition formula gives
  S_Bq=ik sum_lm j_l(k|x-xc|)Y_lm(direction)mu_lm.
Thus the full target is mu_lm=-(i/k)p_lm for EVERY l,m. In the actual weighted space, with J_l(r)=int_0^r j_l(ks)^2s^2 ds>0,
  ||S_Bq-p||^2_L2(B_r(xc))=sum_lm J_l(r)|ik mu_lm-p_lm|^2.
This handles zeros of any individual j_l(kr). The delta angular coefficient of the plane is not an L2 Herglotz density; the displayed weighted norm is the pertinent convergent interior field norm.

All targets imply equality of the auxiliary layer and p on this ball, then on connected B by analytic uniqueness. This is an exact interface, with no stability estimate inferred from continuation. Finite moments, magnitudes or flux do not imply it.

For an actual shell v with q=nu_B v and a=nu_A v, Green gives v=S_Bq-S_Aa in the shell, with the correct inner material-normal sign. The two layer potentials agree inside A and outside B. If S_Bq=p inside B, the shell field is p-S_Aa, and the exterior of A has the same complete p-plus-outgoing field with its zero A wall. Both material problems are then physically identified. No unknown field was evaluated inside its opponent's solid.

Full proofs of the standard interface are in C002 and the read C082 predecessor. This reconstruction is REUSE/PREPARATION. It has produced no q satisfying the target on a new shell.

