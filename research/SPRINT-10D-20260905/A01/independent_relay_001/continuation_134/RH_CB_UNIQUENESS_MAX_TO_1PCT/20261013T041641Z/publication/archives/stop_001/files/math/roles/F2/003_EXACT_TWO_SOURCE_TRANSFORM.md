# Fixed-real-k transform test on the same actual source pair

AUTHOR_UNVERIFIED derivation. This is a bounded method test, not a proof of CB uniqueness and not a physical counterexample search.

## Hypotheses, definitions, and conventions

Use exactly the hypothetical original-p CB pair of COMMON_ACTUAL_OBJECT_001.md. Choose orthonormal coordinates x=(rho,z), z=d.x; this is a coordinate change, not a change of incident direction or geometry. The transverse Fourier convention is fhat(eta,z)=integral_R2 exp(-i eta.rho) f(rho,z) d rho, inverse factor (2pi)^(-2).

Let mu_j=h_j delta_Gamma_j, h_j=exp(-ikz)q_j, w_j=exp(-ikz)S_jq_j. Keep each entire own wall. Then

    K(rho,z)=exp(ik(sqrt(|rho|^2+z^2)-z))/(4pi sqrt(|rho|^2+z^2)),
    w_j=K*mu_j,
    L=Delta+2ik partial_z,
    Lw_j=-mu_j.

The phase distance is nonnegative, but the kernel is complex, not supported in z>=0, and h_j is the actual complex density. The first deduction file proves that h_j cannot be real-valued.

## Lemma 1: the complete outgoing transverse transform

For eta in R2 away from |eta|=k, put

    gamma(eta)=sqrt(k^2-|eta|^2) for |eta|<k,
    gamma(eta)=i sqrt(|eta|^2-k^2) for |eta|>k.

Then as the outgoing tempered-distribution transform,

    Khat(eta,z)=i/(2 gamma) exp(i gamma |z|-ikz).

Proof: before modulation, transverse Fourier transformation of (Delta+k^2)Phi=-delta gives (partial_z^2+gamma^2)Phihat=-delta(z). The outgoing or decaying solutions on the two half-lines are A exp(i gamma |z|). Their derivative jump is 2i gamma A=-1, so A=i/(2 gamma). Multiplication by exp(-ikz) gives the formula. This constructs the outgoing branch directly at the original fixed real k. No imaginary-frequency physical problem or frequency continuation is used.

For z>0 the factor is exp(i(gamma-k)z), while for z<0 it is exp(-i(gamma+k)z). Both are retained. In the evanescent sector gamma=i alpha, alpha>0, the factor is exp(-alpha |z|-ikz)/(2alpha), retaining every eta. At |eta|=k the kernel itself is interpreted by its locally integrable distributional limit; dividing a source moment by gamma at that circle without its cancellation is not licensed.

## Lemma 2: exact two-source moments and divisibility

Put mu=mu_1-mu_2 and W=w_1-w_2. The given mathematical layer identity implies, globally,

    S_jq_j=p-tilde U_j,
    W=-exp(-ikz)(tilde U_1-tilde U_2)=-exp(-ikz)V.

This identity respects every region: it uses the mathematical layer inside its own material and the physical field only outside that material. Equality of physical fields is used only on E. Consequently V and W are compactly supported; no claim of equality on hidden common-fluid components is made. L W=-mu in distributions.

For the full Fourier transform with kernel exp(-i xi.x), set

    P(xi)=xi_1^2+xi_2^2+xi_z^2+2k xi_z.

Here squares, not absolute-value squares, are meant when xi is complex. Direct Fourier differentiation gives the exact entire identity

    muhat(xi)=P(xi) What(xi),  xi in C3.                 (D)

For real xi it is just the distribution equation. Entire extension follows directly by testing compactly supported W and mu against exp(-i xi.x), for which differentiation under the compact-support pairing is valid. This is spatial transformation at one real frequency. It is not continuation of q_j or U_j to a new physical k.

Let a and b bound the z-coordinates of both materials and both entire walls. The planes z<a and z>b lie in E. Formula in Lemma 1 therefore gives

    A_+(eta)=muhat(eta,gamma-k)=0,
    A_-(eta)=muhat(eta,-gamma-k)=0,                     (M)

for all real eta with |eta|!=k. Explicitly these are

    integral_Gamma1 exp(-i eta.y_perp-i(gamma-k)y_z) h1 dS
      = integral_Gamma2 exp(-i eta.y_perp-i(gamma-k)y_z) h2 dS,

    integral_Gamma1 exp(-i eta.y_perp+i(gamma+k)y_z) h1 dS
      = integral_Gamma2 exp(-i eta.y_perp+i(gamma+k)y_z) h2 dS.

Both growing/decaying spatial Laplace weights occur when gamma=i alpha. They are finite surface integrals because the actual walls are compact. They are NOT positivity identities: neither density has a sign, and every source point of each wall remains included.

Derivation of (M) directly: above b,

    What_perp(eta,z)=i/(2gamma) exp(i(gamma-k)z) A_+(eta);

below a,

    What_perp(eta,z)=i/(2gamma) exp(-i(gamma+k)z) A_-(eta).

Both left sides vanish. Alternatively, P vanishes at both indicated roots, so (M) follows from (D). Thus these full evanescent restrictions are automatic for the same actual compact difference. They are not a second independent physical measurement or a new incompatibility.

## Lemma 3: the nontrivial-looking grazing moment is automatic too

For |eta|=k, P(eta,sigma)=(sigma+k)^2. Equation (D) entails

    muhat(eta,-k)=0,
    partial_sigma muhat(eta,-k)=0.

The second identity, written in original physical sources, is

    integral_Gamma1 y_z exp(-i eta.y_perp)q1(y)dS_y
       = integral_Gamma2 y_z exp(-i eta.y_perp)q2(y)dS_y.       (G)

This is an exact additional weighted moment beyond the value at that single grazing direction. It requires no paraxial approximation, no finite-mode truncation and no geometric perturbation. It still supplies no information beyond the complete farfield: take e=eta/k perpendicular to d and omega(t)=e cos t+d sin t. Since

    F_j(omega)=-integral_Gamma_j exp(-ik omega.y)q_j(y)dS_y,

we have derivative_t F_j(omega(t)) at t=0 equal to ik times the j-th integral in (G). Equality of the entire original farfields forces (G). Second and higher spatial derivatives are not all forced to vanish: for example partial_sigma^2 muhat(eta,-k)=2 What(eta,-k), which is not set to zero by (D).

## Scope, fragility, and first nonautomatic gap

These claims hold for the SAME actual pair with no nesting, simple spectrum, size, analyticity-of-wall, or finite-component assumption. All hidden fields survive in W. Connected boundary is not used in this transform calculation; therefore it creates no new CB-specific mechanism. No physical counterexample or arbitrary replacement source has been constructed.

The outgoing branch formula, source divisibility, and grazing identity are exact necessary conditions, locally checked as algebraic/distributional derivations. The rejected inference is that an evanescent or grazing moment obtained this way is independent of the full common exterior field. It is already entailed by compact W, as explicitly shown.

First nonautomatic gap: obtain a sign/coercive or geometric restriction on the actual normal-source pair, beyond (D) and its consequences, that excludes a nonzero compact W for distinct CB materials. Neither the nonnegative path phase nor the two complete outgoing branches provides that restriction by itself. This does not rule out a future argument using additional actual-source/geometry information.

## Reproduction and dependencies

Differentiate the displayed one-dimensional Green function, check its jump -1, apply Fourier differentiation to L W=-mu, and differentiate the FF4 source integral along omega(t). These reproduce every displayed claim without numerical computation. Source definitions and compact V are from the FULL common-object input. No foreign theorem or accepted audit label is used.
