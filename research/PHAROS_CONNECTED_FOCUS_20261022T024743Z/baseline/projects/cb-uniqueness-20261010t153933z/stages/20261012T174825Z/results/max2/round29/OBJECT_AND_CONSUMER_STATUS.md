# A29 exact object and consumer status

Execution backend: PHAROS 3.1.0. All new assertions below are AUTHOR
UNVERIFIED, internal to JOINT_BOUNDARY_ELIMINATION.md; no gate was called.
Final whole-body finding: **9c4ed0230f30e0e4**.

The object is the actual pair of original own-exterior solutions for the
fixed k,d and coefficient-one plane. Zero-extension gives physical surface
sources mu_j=q_j delta_Gamma_j, not free densities. The primary layer test
is the Hermitian part of (d.grad-ik)S, evaluated on that pair. Its complete
matrix is (Fwd/2) times the all-ones matrix. The actual relative source is
its radical. Hidden-fluid cross traces remain in the real layer matrix.

The second object is the full real DtN relation on each smooth own
truncation. Its complete multivalued space M_j is retained. The joint
Cayley equation is

    (Ucal_1-Rcal)z=f_p=(Ucal_2-Rcal)z,
    z in K_joint=ker(Ucal_1-Ucal_2).

Every symbol and the unchanged original source f_p are defined in §§8--9.
The prescribed plane has exact unrestricted radiation-dual cost
(4pi eta/k)(N+1)^2 through angular degree N, so the uniform raw-source
absorption fails. This is a logical check of that estimate, not a physical
counterpair or a failure theorem for source-restricted inequalities.

For distinct obstacles, §13 injects K_joint into the full Dirichlet
eigenspace of O_j=G_j\closure(E), with all bounded common fluid included.
Distance cutoffs justify H_0^1 without a hidden Lipschitz assumption.
Therefore K_joint is finite dimensional. On it, the source pairing has
an exact finite Gram bound, which pays the negative energy block in
(13.7); resonant amplitudes remain in (9.5). The finite original-source
residual Delta_p in (13.8) is nonnegative and vanishes exactly for matching.
The actual candidate is fixed by (13.9), not optimized over extensions.

The accepted local input remains fact 8648267cb5989c98 at its complete
printed extra hypotheses: C(s)>=P_s+E_s/2>0. The same finite remainder
L_j(s), with far vector d and all variable-strain/cutoff terms, satisfies
C+L_j=-Fwd and is invariant under extension changes. B's smaller loss
E_D/k=theta_D Fwd, 0<theta_D<1, is independently rederived and tested.
The desired A2 bound L_j>=-C-E_D/k would require the opposite sign of
the complete wall phase current. Neither the finite negative estimate
nor the inverse Gram constants imply that sign.

First unpaid steps: a two-wall geometric estimate proving A2, or strict
Delta_p>0. General N/X/CB/SC and kernel existence/triviality remain OPEN.
The finite energy Q(U_j) has not been confused with the variable-strain
deformation load L_j. No smallness relative to Fwd is claimed for the
finite inverse-Gram constants.

Route worth continuing: **uncertain**. The next substantive input would
have to control these finite matrices/source coefficients geometrically
at the actual candidate, or annihilate the antisymmetric phase-current
matrix in (13.10). Generic radiation positivity and finite dimensionality
alone have now been consumed. No automatic round30 is authorized.

Counters: fact_submit 0, helpers 0, mathematical compute 0, new facts 0.
