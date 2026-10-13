# Main05 — complete nonlocal quadratic for the physical adjoint probe

Stage11 main, 2026-10-13T18:05UTC. Exposed AUTHOR_UNVERIFIED derivation for the existing N02 task, not a new assignment, accepted fact, or pair exclusion. Main freshly read accepted9777c4cd61c4e2fd statement parts5--6 and ccec's actual adjoint definition; the identities used below are at those stated scopes. No additional proof-source reading is inherited from N.

Keep the SAME hypothetical original strict pair and unit plane. Its shell field U and conjugate(U) both belong to the complete shell eigenspace. Let q,r be the actual material-outward conormals and G the full outgoing inner-exterior Dirichlet Green kernel. Write

    H(x,z)=Im G(x,z), x,z on Gamma_plus,
    gamma=k/(16 pi^2),
    H(x,z)=gamma integral_S2 Psi(theta,x)conjugate(Psi(theta,z))dtheta.

H is real, symmetric and smooth, including the diagonal, by the exact accepted radiation identity. For REAL smooth phi on the COMPLETE outer wall set

    lambda_phi=i r phi,
    W_phi(y)=integral_Gamma_plus G(y,x)conjugate(r(x))phi(x)dS_x,
    Z_lambda=-i W_phi.

Then C_lambda=Re(r conjugate(lambda))=0 pointwise, including zeros of r. The OTHER actual adjoint equation is

    K_phi(y)=Im{q(y) integral_Gamma_plus
                    P(x,y)conjugate(r(x))phi(x)dS_x}=0,
    y on the COMPLETE Gamma_minus.                            (1)

Conjugation is essential: the integrand contains q(y)conjugate(r(x)), not |q||r| or independently chosen phases. Full shell Green gives W_1=conjugate(U) in Omega and0 in G_plus, so K_1=Im(q conjugate(q))=0. More generally its kernel

    A(y,x)=Im[q(y)conjugate(r(x))P(x,y)]

has integral in x equal0. Thus for ANY real reference a(y),

    K_phi(y)=integral A(y,x)[phi(x)-a(y)]dS_x.                 (2)

This is a signed integral equation, not a positive mean-value relation.

The exact radiation quadratic is

    Q(phi)=gamma ||F_(Z_lambda)||_L2(S2)^2
      =double_integral phi(x)phi(z) C(x,z)dS_x dS_z,
    C(x,z)=H(x,z) Re[conjugate(r(x))r(z)].                    (3)

Both r and conjugate(r) are full shell conormals. Their Green potentials are the respective shell fields and vanish in G_plus. Consequently their far fields vanish. Substituting in H's full angular identity shows H r=H conjugate(r)=0 on Gamma_plus. In particular

    integral C(x,z)dS_z=0 for every x.

Symmetry and this zero-row identity give the FULL signed difference formula

    Q(phi)=-1/2 double_integral C(x,z)[phi(x)-phi(z)]^2
                                                dS_x dS_z.  (4)

To check it, expand the square; the two phi^2 terms vanish by the two zero-row sums and the cross term is exactly(3). No boundary density is divided, no shell mode is removed, and the complete wall is essential. Formula(4) does not infer a sign term by term: its nonnegativity comes from the full radiation Gram(3).

There is an actual obstruction to treating(4) as a pointwise positive jump energy. At any point where r(x)!=0, H(x,x)>0: otherwise the point Green probe would have zero far field, contrary to the proper-support radiation assertion of9777. Thus C(x,x)=|r(x)|^2 H(x,x)>0, and continuity gives C>0 on a sufficiently small product neighborhood of(x,x). The weight -C in(4) is negative there. Since each row integrates to0, its far-away cancellations are indispensable. A proof that discards those correlations or calls -C nonnegative would have the wrong sign.

The real question for this smooth phase-aligned subfamily is therefore the concrete kernel implication

    K_phi=0 on Gamma_minus  ==>  Q(phi)=0.                   (5 OPEN)

Neither K_1=0 nor positive semidefiniteness of Q proves(5). Formula(4) identifies why an immediate weighted maximum-principle argument is unavailable. It does not rule out a genuine nonlocal estimate using the full linked kernels A and C. Such an estimate would be an additional physical-source theorem, not an arbitrary-input coercivity assumption.

Even(5), if proved, would first settle only the smooth lambda=i r phi sector of the actual adjoint problem. Zero-stratum distributions and division by r require separate work; accepted proper-support radiation is not a proof that such distributions satisfy K=0. Finally a full adjoint/range theorem concerns tangent controls. An isolated original same-data pair is not excluded merely by proving tangent lifting. This remains an explicitly unpaid global consumer.
