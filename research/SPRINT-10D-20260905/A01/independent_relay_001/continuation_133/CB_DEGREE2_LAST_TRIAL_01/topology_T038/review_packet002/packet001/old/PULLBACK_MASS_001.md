# Author clarification 001 — exact pulled Helmholtz mass

AUTHOR_RESEARCH clarification, saved separately after ROOT's visible directed question. review_packet001 is unchanged. This note has not been supplied to either cold reviewer before their initial report. It is not independent acceptance or a replacement for their first unsupported-arrow findings.

The literal phrase in PROOF section5, "The coefficients are exactly J_z det(DPsi_z) and C_z=...", is ambiguous: J_z was not defined there. The intended mass coefficient is ONE Jacobian determinant, not its square or an extra factor.

Let reference truncated exterior Omega_0 be mapped by Psi_z onto Omega_z, with Psi_z the full real radial cutoff diffeomorphism printed in the frozen proof, identity near the enclosing sphere Sigma_R. Define
  J_z(y)=det D Psi_z(y)>0,
  C_z(y)=J_z(y) (D Psi_z(y))^{-1}(D Psi_z(y))^{-T}.
For dimensionless frequency1 and pulled total field u_z=U_z composed with Psi_z, the exact weak equation is
  integral_Omega0 C_z grad u_z dot grad conjugate(v)
    - integral_Omega0 J_z u_z conjugate(v)
    - <Lambda_out Tr_Sigma u_z,Tr_Sigma v>
  = <(partial_r-Lambda_out)p,Tr_Sigma v>.
Test functions have zero trace on the reference inner wall. The total field has zero inner Dirichlet trace, and the full outer outgoing DtN has ALL spherical degrees. The RHS remains the fixed NONZERO original-plane load. The physical incident wave has not been reweighted or made outgoing. Physical frequency k before normalization would multiply the mass by k^2; the packet uses dimensionless frequency1.

Derivation: change variables x=Psi_z(y) in the true gradient and mass volume integrals, with grad_x U=D Psi_z^{-T} grad_y u and dx=J_z dy. Since Psi_z is identity near Sigma_R, both the physical outer surface measure and the complete DtN/load are unchanged there. This yields exactly the displayed coefficients and no J_z^2 factor.

Proposed replacement sentence, only in a separately bound later clarification:
"The mass coefficient is J_z=det(DPsi_z), and the gradient coefficient is C_z=J_z DPsi_z^{-1}DPsi_z^{-T}."

No new analytic estimate or enlarged domain is proposed by this note. Whether the undefined-factor wording obstructs the frozen proof, and whether this clarification is exact-equivalent to its actual argument, remains for the independent reports/adjudication. If another mathematical defect is found, it must be separately preserved and repaired; this note cannot cover it.
