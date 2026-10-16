# Incoming angular atom: exact formulation and a failed smoothing shortcut

RH_MODE=RETHLAS_ONLY. Lane I. This is a method stress test, not an original-problem counterexample.

## Exact full-source formulation

On a physical circle C_R(o), use every integer Fourier mode and define H_m=H_m^(1)(kR). The operator A_R on sequences is (A_R b)_m=H_m b_m. For the original exactly unit p,

    (A_R b)_m=C exp(-im beta),
    C=-2i exp(ikd·o)/(pi R), beta=alpha-pi/2.

In the distribution convention delta_beta(theta)=(2pi)^(-1)sum_m exp(im(theta-beta)),

    A_R b=2pi C delta_beta.

The equality means that the transformed coefficients have polynomial growth and define this distribution. A_R is not a bounded Sobolev multiplier. For fixed x=kR and n->infinity,

    H_n^(1)(x) ~ -(i/pi)(n-1)!(2/x)^n,

and H_-n=(-1)^n H_n. Thus A_R strongly amplifies high modes; smoothness or analyticity of b alone is insufficient to show that A_R b is smooth, or even a distribution. Here b_m is factorially small and the amplification yields precisely a nonzero atom.

For a globally exterior Helmholtz field the incoming/outgoing Hankel coefficient convention gives the same angular singularity after a fixed phase rotation and scalar normalization. The actual p chooses one atom; its scattering correction affects only the outgoing part.

## Why local analytic Cauchy data do not imply a smooth angular incoming trace

A possible shortcut was:

    any smooth annular Dirichlet eigenfunction whose Cauchy data
    continue to a bounded global exterior Helmholtz field
    has a smooth incoming angular density.

This universal statement is false, even with analytic complete walls. The following is an exact existence argument, not a numerical search.

Let j_0,1<j_0,2 be the first two positive simple zeros of J_0. Define the entire real Helmholtz field

    v_epsilon(x)=J_0(k|x|)+epsilon cos(k x_1).

The first term is entire by its even power series; the second is an entire plane-wave pair. Both solve Helmholtz. At epsilon=0 the two circles r=j_0,l/k are regular zero curves because J_0'(j_0,l)!=0. On a fixed small annular neighborhood of each circle, the analytic implicit-function theorem uniformly in theta gives, for all sufficiently small real epsilon, an analytic 2pi-periodic radial graph r=r_l(theta,epsilon)>0 satisfying v_epsilon=0. Compactness gives a single epsilon bound for all theta; disjoint annular neighborhoods preserve strict nesting. The radial derivative stays nonzero, so the graphs are analytic embedded complete Jordan walls.

Between these two walls, v_epsilon is a nonzero member of the full H1_0 Dirichlet kernel. It extends as a bounded entire real Helmholtz field. Yet its plane-wave representation is

    v_epsilon(x)
      =(1/(2pi))integral_S1 exp(ik theta·x)dtheta
         +(epsilon/2)exp(ikx_1)+(epsilon/2)exp(-ikx_1),

whose angular incident measure is

    (1/(2pi))dtheta+(epsilon/2)(delta_e1+delta_-e1).

For epsilon!=0 it contains atoms and is not a smooth density. Equivalently, its large-order incoming cylindrical coefficients contain the nondecaying Fourier coefficients of the two atoms.

This example has dependent complex phases (it is real) and two opposite incident atoms plus a continuous part. It is NOT p+s with the original single unit plane wave and only s outgoing. It therefore refutes only the universal smoothing shortcut. It does not refute the original target, and no physical geometry-matching optimization is performed.

## What survives and the sharper research question

The original source has exactly one angular atom and no additional incoming density. Actual u=Re U and v=Im U are independent and their incoming singularities have correlated phases. A remaining possible theorem would have to use that full correlation, the absence of every other incoming component, and the complete two-wall condition. Finite-dimensionality of E_k(A) does not supply it: a finite-dimensional space of distributions may contain atoms. Generic smoothness of the two walls does not supply it either: the example has analytic walls.

The first unsupported implication of this route is now precise:

    an annular Dirichlet pair formed by the two independent actual
    physical phases, globally continued with one atomic incoming source,
      => a nonzero additional incoming component or an incompatible phase relation.

This is a global statement about the Cauchy extension map, not a local elliptic regularity statement.

## Reproduction and dependencies

Check the Helmholtz equation termwise, use the simple-zero ODE uniqueness argument for J_0 and J_0', apply the analytic implicit-function theorem on the two compact circles, and read off the exact Fourier measure. No approximate zeros or numerical certificates are used. Bessel asymptotics are only explanatory for the multiplier domain; the atomic distribution identity is already exact from the full b formula.

