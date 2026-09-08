# Nonlinear continuation after the annular linear repair

Terminal A/B remains unresolved. C7 supplies a complete candidate for exact linear compatibility at a modified seed; its actual verifier is pending. The following fresh calculations identify what would be needed to integrate it. They do not assume a nonlinear solution exists.

# lemma lem:nonlinear-flux-mean

## statement

Let an inner smooth obstacle and a strictly enclosing outer smooth surface bound an annular region. Let U solve real-wavenumber Helmholtz there and vanish on the inner boundary. Near the explicit seed, use the nonvanishing reference outer radial derivative g0(omega). If the outer radial graph is chosen to satisfy Re(conj(g0)U)=0, write f=Im(conj(g0)U). Then f has an exactly vanishing weighted mean, with a positive smooth weight near the seed.

## proof

The real condition gives U=i*g0*f/|g0|^2. Green's identity and the zero inner trace give

Im integral_outer conj(U) d_nu U dS=0.

Substitution yields integral_outer f Re(conj(g0)d_nu U)/|g0|^2 dS=0. The weight equals1 at the seed and remains positive under sufficiently small C1 field/surface perturbations. Including the positive graph area Jacobian converts this to a zero mean on the fixed reference sphere. The outer real condition itself has nonzero radial derivative |g0|^2 at the seed, so its scalar root can be chosen locally by the ordinary real implicit-function theorem, pointwise in omega. This does not assert a Banach-space inverse for the remaining inner-shape equation.

The automatic linear constant functional is therefore the derivative of an exact flux identity. A properly weighted nonlinear scalar residual takes values in a space of functions with zero mean. The two other linear compatibility conditions are not removed by this identity.

# proposition prop:second-order-traces

## statement

Suppose a twice differentiable physical family has expansions U_t=U0+t V1+(t^2/2)V2+o(t^2) and radial graphs r_j(t)=r_j+t h_j+(t^2/2)H_j+o(t^2), j=a,b. Then its second-order zero-trace equations are

V2_j+g_j H_j+2 h_j partial_r V1_j-2 g_j h_j^2/r_j=0.

## proof

Twice differentiating the composed trace gives V2_j+g_j H_j+2 h_j partial_r V1_j+h_j^2 partial_r^2 U0_j=0. On either seed sphere, U0 and its tangential Laplacian vanish. The radial Helmholtz equation therefore gives partial_r^2 U0_j=-2g_j/r_j, proving the formula.

If V2=q2+w2 with outgoing w2, put S_j=2h_j partial_r V1_j-2g_j h_j^2/r_j. Eliminating w2 by the same exact spherical outgoing propagation gives the necessary equation

Im{conj(g_b) P(g_a H_a)}=Im{conj(g_b)[Tq2+S_b-P S_a]}.

Thus the same real operator controls every second-order correction, with a nonlinear source determined by the first-order solution. Its nonautomatic cokernel conditions must be met. Changes of seed amplitude and phase add resonant incident terms at first order, so they do not change the first-order shape forcing; they do change normal derivatives of V1 and therefore enter these second-order conditions. Establishing that their coefficients provide the needed control requires a separate exact argument.

# counterexample cex:linear-solvability-does-not-integrate

## statement

An injective exponentially smoothing linearization, analytic nonlinear equations, and a finite-support smooth first-order solution do not imply a nearby nonlinear solution.

## proof

On real ell2 indexed by positive integers, fix0<rho<1 and define F1(h,t)=rho*h1-t and Fn(h,t)=rho^n*h_n-h1*h_(n-1), n>=2. The nonlinear term is the product of one bounded scalar coordinate and the bounded shift of h, so F is a continuous quadratic, hence analytic, map ell2 x R to ell2. Its derivative in h at0 is diag(rho^n), injective and exponentially smoothing. The first-order equation has h'_1=1/rho and h'_n=0 for n>=2.

But any exact solution must satisfy h1=t/rho and recursively h_n=rho^(-n)*h1*h_(n-1). Induction gives h_n=t^n*rho^[1-n(n+3)/2]. For any nonzero t this grows without bound because its logarithm has a positive quadratic term in n. No ell2 solution exists for nonzero t. Each finite-order formal coefficient is finitely supported; the failure occurs in the infinite convergence requirement.

This is an auxiliary analytic counterexample, not a physical scattering example. It refutes the proposed abstract inference, leaving the physical nonlinear structure to be proved.

# First unresolved implications

1. Define the physical nonlinear residual on appropriate analytic function spaces and prove estimates that control its exponential loss. The linear factor rho^ell gains a fixed analytic radius, while nonlinear evaluation on displaced surfaces can reduce that gain. A fixed-space implicit-function theorem has not been justified.
2. Control the two nonautomatic scalar equations after the exact flux mean is removed. The C7 sign crossing gives an odd crossing but does not by itself prove a simple zero or a nonzero Jacobian in amplitude and phase. A topological argument might replace transversality, but only after the infinite shape equation is solved with suitable uniform control.
3. Even a local branch under the mixed incidence (1-t)q0+t p has not reached the prescribed pure plane t=1. Global continuation, loss of admissibility, collisions, spectral changes and extinction of the auxiliary incident part are unresolved. They must not be replaced by extra assumptions.

# lemma lem:entire-angular-quotient

## statement

Let G(z)=gamma(1-i*c*P3(z)) with c>0 and gamma nonzero. If Z is entire and Z/G is real on the real interval[-1,1], then Z/G extends to an entire function that is real on the real line.

## proof

For an entire F put F#(z)=conj(F(conj(z))). Reality on the interval gives ZG#=Z#G there, hence everywhere by the holomorphic identity theorem. The polynomials G and G# have no common root, since P3 would have to equal both i/c and -i/c. At any zero of G, G# is nonzero, so the displayed identity forces Z to vanish with at least the same multiplicity. Every possible pole of Z/G is removable. The quotient is entire and equals its # conjugate by the same identity.

This sharpens the regularity step of C7: its outer displacement is entire in the complex angular variable, since its numerator is entire and the quotient is real. The apparent nearby complex zeros of g_b do not produce poles. The first-order normal derivative and the quadratic second-order sources are therefore entire in angle as well. This defeats a possible immediate second-order singularity obstruction, but does not prove convergence of the full deformation series.

# Diagnostic external free-boundary construction

Salo--Shahgholian, paper_id=SaloShahgholian_FreeBoundaryNonScattering, arXiv:2106.15154, Theorem2.1 and Lemma2.3, were downloaded and read with their complete proofs. Their setting is a penetrable potential h*chi_D. Given an analytic boundary, a real Helmholtz incident solution positive on that boundary, and an analytic contrast h0 near it, Theorem2.1 constructs a smooth contrast h agreeing with h0 near the boundary and an H2 total solution agreeing with the incident solution outside D. The local Cauchy-Kowalevski continuation is patched by a cutoff; the resulting error is canceled by defining h=-(Delta+k^2)v/v for a positive interior extension v. That adjustable volume potential is absent in the current fixed homogeneous Dirichlet problem. This is a diagnostic method comparison, not a cited dependency in any candidate proof.

# Active refinement: graded entire-function bounds

A possible physical distinction from the abstract quadratic counterexample is that the actual nonlinear inner source is propagated to the outer sphere before inversion. At the level of angular exponential type, multiplication adds types, spherical propagation scales type by rho, and inverse propagation restores it. This suggests an nth-order inner shape coefficient of type at most nR, rather than a type growing exponentially in n. Its outer counterpart would have type at most n*rho*R. Such a bound alone is not convergence: coefficient constants and radial Taylor derivatives must also be controlled geometrically in n. This is an explicit conjectural estimate to prove or refute, not a completed analytic implicit-function theorem.

# Exact constraint on a prospective global branch

For an incidence t*p_d plus any finite regular spherical sum, t nonzero, the finite sum decays as1/r. The total field therefore has leading t*exp(ikr) along the d ray. The real/imaginary independence argument of C1 applies unchanged, as do its disagreement-region reduction and Krahn-Szego volume bound. Hence any nontrivial equal-data pair on such a branch has disagreement component volume at least8*pi^4/(3*k^3). In particular the pair cannot collapse to the same obstacle while both remain in a common arbitrarily thin smooth bracket.

This removes only the trivial-diagonal termination scenario. A branch might still lose smooth admissibility, become unbounded, or retain an auxiliary incident component because its amplitude parameter diverges as t approaches1. No estimate excluding those outcomes is proved.
