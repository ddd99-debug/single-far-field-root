# Prior C152 carrying proof, reproduced with attribution

Source: data/c157.refs/c152_proof.md. This unchanged mathematical body is prior work, not a new C157 result.

# BEGIN COMPLETE BODY: results/c152/FIXED_PHYSICAL_FOUNDATION.md
Role: carrying_derivation

# Fixed-obstacle physical and analytic foundation

AUTHOR_RESEARCH. This reconstructs the real physical inputs used below;
it imports no C150/C151 complex field domain. The obstacle in this file
is any fixed bounded C-infinity obstacle B with connected exterior in R^3;
the application is B=K or a fixed positive dilate of K. k is positive
real unless a local complex neighborhood is explicitly mentioned.

## 1. Conventions, uniqueness, and all radiation modes

Let Phi_k(x,y)=exp(ik|x-y|)/(4pi|x-y|), so
(Delta_x+k^2)Phi_k=-delta_y. The normal nu points out of B.
The total field is U_B=exp(ik delta.x)+u_B^s, with zero Dirichlet trace
and outgoing scattered field. The far-field normalization is

    u_B^s(r theta)=exp(ikr) A_B(theta;k,delta)/r+O(r^-2),
    partial_r u_B^s=ik exp(ikr) A_B/r+O(r^-2).

These expansions and their differentiated versions follow from the
outgoing Green representation on any enclosing sphere: expand its
smooth kernel for large r, uniformly with all angular derivatives.
No physical field is truncated in this argument.

For completeness the outgoing uniqueness input retains all spherical
harmonics. Outside an enclosing sphere every outgoing Helmholtz solution
has a complete expansion in h_l^(1)(kr)Y_lm(theta), obtained by projecting
the equation onto the orthonormal spherical harmonics and using the
radiation condition in each radial ODE. On spheres outside that initial
sphere the series and its derivatives converge in the required Sobolev
spaces. The nonzero outgoing leading coefficient of h_l^(1) shows that
zero complete far field forces every coefficient to be zero. Interior
analytic continuation on the connected exterior then makes the solution
zero everywhere. This is the version of Rellich's implication used here.

For zero exterior Dirichlet data Green's identity on a truncated exterior
has real volume terms. Its imaginary part, followed by the far-field
expansion, gives k||A||^2=0. The preceding all-mode argument proves
uniqueness at EVERY positive k, with no interior eigenvalue exclusion.

Interior analyticity/UCP can be seen without a boundary continuation
theorem: if (Delta+k^2)u=0, then exp(kt)u(x) is harmonic in (x,t).
Local harmonic derivative estimates give factorial bounds and hence real
analyticity. Zero Dirichlet and normal traces on a smooth surface allow
weak zero extension across that surface: integration by parts has neither
a value nor a derivative jump distribution. Interior elliptic regularity
and the same analyticity then give boundary Cauchy uniqueness.

## 2. Fixed-boundary combined-field construction

Write S_k phi=int_Gamma Phi_k phi and
D_k phi=int_Gamma partial_nu_y Phi_k phi. On Gamma the two traces are

    gamma_+ D=(1/2+K_k), gamma_- D=(-1/2+K_k),
    gamma_+ S=gamma_- S=S_k,
    partial_nu,+ S=(-1/2+K'_k),
    partial_nu,- S=(1/2+K'_k),
    partial_nu,+ D=partial_nu,- D.

Here + means the exterior side and all derivatives use the SAME nu.
The jump signs follow by comparison with the flat-plane Laplace kernel,
whose flux is -delta; the smooth Helmholtz remainder has no jump.
For a C-infinity compact surface the boundary S_k and K_k map H^s
continuously into H^(s+1), for each finite s. The specific reason is their
weak order-one singularity: in a smooth graph chart the single-layer
kernel has leading term a smooth coefficient times |t-t'|^-1 on a
two-dimensional tangent plane. The double-layer numerator
nu_y.(x-y)=O(|x-y|^2) gives the same order. Fourier transformation in
the tangent variables gives order -1 symbols; Taylor subtraction of
the smooth chart coefficients gives successively smoother remainders.
A finite partition of unity gives the stated Sobolev bound. In particular
they are compact on H^s by compact Sobolev embedding on Gamma.
These are local real layer-potential facts, not assumptions about a
continued complex density.

Fix any eta>0, independent of k, and seek

    u^s=(D_k-i eta S_k)phi,
    B(k)phi:=(1/2+K_k-i eta S_k)phi=-p|Gamma.             (F1)

B(k) is one half identity plus a compact operator on H^(1/2), hence
Fredholm of index zero. Its kernel is zero for every positive real k.
Indeed, if B(k)phi=0, compact-operator smoothing in this equation first
bootstraps phi to every Sobolev order, so the following traces are smooth.
The exterior potential v vanishes by section1. The jumps then give

    v_int=-phi, partial_nu v_int=-i eta phi=i eta v_int.

The imaginary part of the bounded-domain Green identity implies
eta int_Gamma |v_int|^2=0. Thus both Cauchy traces vanish, and UCP gives
v_int=0 and phi=0. This argument does not require invertibility of the
interior Dirichlet problem. Fredholm alternative proves invertibility
of B(k), and (F1) constructs the unique physical solution.
The same smoothing argument for smooth -p makes phi and the actual
normal derivative smooth. General H^(1/2) data give the usual local
H^1 solution and H^(-1/2) normal trace by the layer mapping bounds;
only smooth plane data are used in the subsequent derivations.

## 3. Analyticity in frequency of the COMPLETE far field

On the fixed compact Gamma, the power series for exp(ik|x-y|) and all
its k derivatives converge in the layer-operator norms just used, locally
uniformly in complex k. The leading singularity is independent of k,
and the compact source diameter bounds the remaining power-series
coefficients by C^n/n! with the corresponding finite derivative factors.
Consequently k->B(k) is operator-holomorphic. At any positive k0 its
inverse is locally holomorphic by the convergent Neumann series

    B(k)^-1 = [I+B(k0)^-1(B(k)-B(k0))]^-1 B(k0)^-1.

The boundary datum -exp(ik delta.y) is holomorphic in every H^s.
Formula (F1) therefore gives a locally holomorphic density in every
fixed Sobolev order. Its actual far field is

    A_B(theta;k,delta)
      =(1/(4pi)) int_Gamma
           [-ik theta.nu_y-i eta] exp(-ik theta.y) phi(k,y) dS_y. (F2)

This follows by expanding the same actual combined-field potential at
infinity. The map k->A_B(.;k,delta) is holomorphic into L^2(S^2), and
indeed into every fixed angular C^m space, near every positive real k0.
No assertion of one complex inverse neighborhood uniform in all k is
needed. The construction retains every observation angle and all modes.

## 4. Exact scale covariance with the original unit incident coefficient

Uniqueness applied after x=rho y gives

    U_{rho K}(x;k,delta)=U_K(x/rho;rho k,delta),
    A_{rho K}(theta;k,delta)=rho A_K(theta;rho k,delta).   (F3)

The incident plane on the right is exp(i rho k delta.(x/rho))=p(x).
The far-field factor rho comes from |x/rho|^-1 in dimension three.
This identity is valid at every positive k and each fixed rho>0.
An equality A_K(k)=rho A_K(rho k) at a single k is not an identity at
all k, nor can it be iterated with the same rho without additional data.

## Dependency boundary

Used foundational facts are the compact Sobolev embedding on a smooth
compact surface, the Fredholm alternative for identity plus compact,
Fourier characterization of local weakly singular kernels and standard
weak elliptic regularity. Their hypotheses and carrying layer arguments
are displayed here. No advanced external paper theorem or unread C151
ancestor is a premise. This file does not prove a high-frequency estimate.


# END COMPLETE BODY: results/c152/FIXED_PHYSICAL_FOUNDATION.md
