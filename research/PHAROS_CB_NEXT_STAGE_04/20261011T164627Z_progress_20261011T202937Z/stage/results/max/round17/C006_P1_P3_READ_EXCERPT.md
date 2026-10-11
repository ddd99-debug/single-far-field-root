# Included complete dependency: New exact phase trial form derivation

# Developed test: phase powers and the missing infinite-dimensional contradiction

Status: complete analytic derivation in preparation for fresh verification, not a prior certified premise. RH_MODE=RETHLAS_ONLY. This supplements the new trapped-current route and is not the original solution.

Let Omega be a bounded nonzero component of an actual physical field U. Put rho=|U|, q=U/rho, beta=Im(dU/U), A=rho^2|beta|^2, and E=integral_Omega A. The modulus cutoff in circulation_v1 proves rho and rho f(q) are in H_0^1(Omega) for every smooth real function f on the circle: |rho f|<=C rho and |grad(rho f)|<=C|grad U|. All identities below use the same compact cutoffs and their vanishing error estimate, and not a presumed regular nodal boundary.

First, div j=0 and j=rho^2 beta. Test it with a smooth periodic function f(q) times chi(rho/epsilon). In each local argument theta, grad f(q)=f'(theta) beta, so passing to the limit gives

    integral_Omega A f'(q)=0.

Every smooth zero-mean function on the circle has a smooth periodic primitive. Consequently the pushforward of the finite measure A dx under q is exactly E/(2pi) times arc length: for every smooth periodic g,

    integral_Omega A g(q) = E/(2pi) integral_0^(2pi) g(theta) dtheta.    (P1)

The energy E is strictly positive: E=0 would imply beta=0 and constant phase in connected Omega, which the physical plane and unique continuation exclude. Thus the whole circle is in the image of q, also following from the nonzero-period loop.

The real part of the Helmholtz equation for rho exp(i theta), computed locally, gives

    -Delta rho = (k^2-|beta|^2) rho.

Multiply by rho f(q)^2 chi(rho/epsilon), integrate by parts and let epsilon tend to zero. The cutoff error is bounded by C integral_{epsilon<rho<2epsilon}|grad U|^2. All non-error terms are integrable, since rho^2|beta|^2<=|grad U|^2 and |grad rho|<=|grad U|. This yields

    integral [ f(q)^2 |grad rho|^2
             +2rho f(q)f'(q) grad rho dot beta
             +( |beta|^2-k^2)rho^2 f(q)^2 ] = 0.

Expanding the exact Dirichlet quadratic form Q[z]=integral(|grad z|^2-k^2|z|^2) at z=rho f(q) then gives

    Q[rho f(q)] = integral A (f'(q)^2-f(q)^2)
                = E/(2pi) integral_0^(2pi) (f'^2-f^2).                (P2)

This is the complete form on the phase-function trial space, not only its diagonal on individual powers. Polarization supplies all mixed terms.

More generally the subgroup of integers obtained from (2pi)^-1 integral beta over closed loops is m Z for a unique m>=1. It is nonzero by circulation_v1. Define q0 by exponentiating (1/m) times the path integral of beta from a base point; choose the base phase so q0^m=q. Changing paths changes this exponent by 2pi times an integer, so q0 is a well-defined smooth circle-valued function. Put beta0=beta/m, A0=rho^2|beta0|^2, E0=E/m^2. The same proof, using j=m rho^2 beta0, gives

    Q[rho f(q0)] = E0/(2pi) integral_0^(2pi) (f'^2-m^2 f^2).         (P3)

The map f->rho f(q0) is injective. Indeed (P1) applied to q0 shows its phase-energy pushforward is positive uniform measure, so f(q0)=0 everywhere forces integral f^2=0.

Writing a real smooth periodic f as its constant Fourier mode plus cosine/sine modes, (P3) has negative coefficients precisely at degrees 0<=n<m, zero coefficients at degree n=m, and positive coefficients at n>m. Therefore this infinite-dimensional phase-function trial space has a negative subspace of dimension 2m-1, a radical of dimension two, and maximal nonpositive subspace dimension 2m+1. For the original phase q without rooting, the respective numbers are 1,2,3.

The tempting implication that infinitely many phase powers supply infinitely many nonpositive Helmholtz-energy directions is FALSE. Higher powers have exact positive energy (n^2-m^2)E0 times their circle norm. This new form calculation blocks that proposed proof route; it does not rule out other amplitude-dependent trial directions or solve the original target.

The only imported dependency for a complete verifier packet is the entire circulation_v1 proof (modulus cutoff, positive E, and nonzero period). No eigenvalue bound is needed for (P1)--(P3). If later combined with a fixed cube min--max argument, the nonpositive dimension supplied by a component is 2m+1, not infinity. Such a spectral refinement alone is not offered as the continuation's original-goal result.

