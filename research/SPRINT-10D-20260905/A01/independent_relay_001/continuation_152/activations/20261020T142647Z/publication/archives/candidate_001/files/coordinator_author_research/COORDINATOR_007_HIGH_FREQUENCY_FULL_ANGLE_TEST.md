# Full-angle physical high-frequency test — new unaccepted derivation

This attacks the actual residual, not merely a spectral representation.
Please test it before spending more effort improving screening constants.

For the fixed smooth strictly convex K and original fixed delta, a
classical full far-field geometric-optics expansion at each observation
theta != delta has the form

    A_K(theta;k,delta) = a(theta) exp(i k phi(theta)) + O_theta(1/k),

where a(theta) is nonzero and
phi(theta) is the specular support phase (up to a harmless common sign).
For this centered convex body phi(theta) is continuous on
S2 minus {delta}, tends to0 as theta tends to delta, and is nonzero
at backscatter. We MUST verify the exact unfiltered theorem and its
hypotheses; no differentiated asymptotic or uniform forward estimate
is needed for the argument below.

Primary source inspected:
Li, Liu, Shi, arXiv:2505.11850v1, Theorem3.1 (lines115–127),
https://arxiv.org/html/2505.11850v1
states this O(1/k) expansion for the ACTUAL 3D Dirichlet far field,
and attributes it to Majda, CPAM29 (1976), 261–291.
Only its 3D Dirichlet case is proposed here. Their later multifrequency
inverse theorem is NOT being used. Full original Majda statement still
needs exact source checking; no accepted status is assumed.

Suppose a sequence of ACTUAL homothetic collisions has k_j -> infinity.
The paid small-rho physical exclusion gives rho_j >= rho0 >0, so both
k_j and rho_j k_j tend to infinity. Exact physical scaling says

    A_K(theta;k_j,delta)
        = rho_j A_K(theta;rho_j k_j,delta).

At one fixed backscatter theta0, taking moduli and applying the SAME
fixed-K expansion at the two frequencies gives

    (1-rho_j)|a(theta0)| <= C/k_j + rho_j C/(rho_j k_j)
                         = 2C/k_j.

Thus c_j=k_j(1-rho_j) is bounded. The real full-shell Poincare bound
already proved gives, at every collision,

    c_j >= pi/Rmax >0.

After a subsequence c_j -> c_* >0 and rho_j ->1.
For EACH fixed theta != delta, dividing the exact collision equality
by a(theta) exp(i k_j phi(theta)) and taking the limit gives

    exp(-i c_* phi(theta)) = 1.

This holds for ALL such theta for the SAME subsequence and SAME c_*;
pointwise expansions suffice, since the exact equality holds for every
observation direction. The continuous phase on the connected punctured
sphere would have to lie in one discrete lattice value. Its forward
limit is0, so it would be identically0, contradicting backscatter.

If every hypothesis is paid, this proves there exists a finite high
frequency cutoff above which NO rho collides for this fixed delta.
It is NOT an explicit numerical cutoff and cannot decide an arbitrary
fixed k below it. Do not rename the unknown GO constants into a claimed
computed threshold. It is nevertheless an actual strict asymptotic
subfamily exclusion, using the full SAME physical response and all
observation directions, without changing the incident direction.

Combined with a valid locally finite joint collision-pair theorem in
note005 and the explicit low-frequency exclusion, it would leave
FINITELY MANY possible collision pairs over ALL positive frequencies
for each fixed delta (possibly none), not merely one finite set for each
separately fixed k. Isolated pairs remain wholly unresolved.

Critical attacks:
- confirm phase sign/curvature coefficient but note sign does not affect
  the lattice contradiction;
- do not replace the actual far field by a filtered scattering kernel;
- do not infer a derivative estimate from O(1/k);
- do not invoke multifrequency equal data; only sequence-specific
  ORIGINAL one-frequency collisions are hypothesized;
- no actual strict residual lower bound at an isolated middle event is
  supplied by this argument.
