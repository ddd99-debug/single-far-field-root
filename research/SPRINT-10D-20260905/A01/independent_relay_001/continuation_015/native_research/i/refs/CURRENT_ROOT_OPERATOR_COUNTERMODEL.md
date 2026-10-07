# Root exact operator attack: analytic, reciprocal, unitary, nonzero columns

Exploratory complete construction candidate, not accepted or native-verified.
This is NOT a physical obstacle pair. It attacks the proposed implication
that finite-dimensional distributional equality spaces of physical-looking
far-field operators must consist of smooth Herglotz densities.

Fix d∈S². Surface measure is ordinary area measure, total 4π; e0=(4π)^(-1/2)
is the real L²-normalized constant. Let P0 be orthogonal projection onto e0.
All distributions below are complex distributions on the compact sphere.

## 1. An explicit injective positive analytic smoothing operator

Let T have real symmetric kernel H(η,ω)=exp(η·ω−1)/(4π). By the spherical
harmonic addition/Funk-Hecke formula its degree-l eigenvalue is

    t_l=(e^-1/2) ∫[-1,1] e^t P_l(t) dt
        =(e^-1/2)/(2^l l!) ∫[-1,1] e^t(1−t²)^l dt > 0.

The second identity follows by Rodrigues and l integrations by parts; the
endpoint terms vanish. All spherical harmonics of degree l have the same t_l.
Thus T is positive, self-adjoint and injective on distributions. The latter
follows by pairing Tf with each spherical harmonic: t_l≠0 kills every
distribution coefficient if Tf=0. The smooth sphere harmonics determine
distributions. The explicit entire kernel gives analytic smoothing and, with
its factorial coefficient bound, T^(1/2) maps finite distributions to L².
Schur's bound gives ||T||≤1 since 0<H≤1/(4π).

Define J:C³→D'(S²) by J(c1,c2,c3)=c1δ_d+c2δ_-d+c3e0.
Its transpose-adjoint J* on smooth functions consists of evaluation at ±d
and L² pairing with the real constant. B=J*TJ is a positive definite real
3×3 matrix: <Bc,c>=||T^(1/2)Jc||², positive for c≠0 by injectivity and linear
independence of δ_d,δ_-d,e0. Thus set

    K = T − T J B^-1 J* T.                         (1)

All evaluations occur AFTER smoothing, so (1) maps D' into analytic functions.
It is real symmetric and positive on L², because it equals
T^(1/2)(I−Π)T^(1/2), where Π is the L² orthogonal projection onto the three
vectors T^(1/2)δ_d,T^(1/2)δ_-d,T^(1/2)e0. Hence 0≤K≤T and ||K||≤1.

Its exact DISTRIBUTIONAL kernel is

    ker_D' K = span_C{δ_d,δ_-d,e0}.                  (2)

Indeed Kf=0 implies T[f−JB^-1J*Tf]=0, so injectivity of T implies f belongs
to range J. The reverse follows from KJ=0. In particular ker_L²K=span{e0},
and K is nonzero, infinite rank, strictly positive on e0⊥. K commutes with P0
and KP0=P0K=0. It also commutes with antipodal pullback Cf(η)=f(−η): T does,
and range J and its smoothed projection space are C-invariant. Its kernel is
therefore symmetric and invariant under simultaneous antipodal reflection.

## 2. Two distinct normal reciprocal scattering operators

Choose α=1/4 and β=1/2. Put

    L1=αP0+αK,       L2=αP0+βK,
    S_j=exp(iL_j),   A_j=(S_j−I)/i.                  (3)

On L², each S_j is unitary. Consequently each normal smoothing A_j satisfies

    A_j−A_j* = i A_j*A_j,                          (4)

the optical-theorem normalization S=I+iA. The numerical scattering constant
can be changed by scaling A consistently; this is an abstract operator model.
The self-adjoint generators have spectra in [0,1/2], and zero is not an L²
eigenvalue. Therefore ker_L² A_j=0: no phase reaches a nonzero multiple of 2π.

Each A_j has a jointly real-analytic kernel. For a direct justification,
write A_j=L_j+L_j R(L_j)L_j for an entire bounded-on-spectrum R. The first
and last kernels have analytic extensions to compact complex neighborhoods
of each sphere variable; their L² bounds and the bounded middle operator give
joint analyticity. Equivalently, use the uniformly convergent power series:
for powers n≥2, first/last kernels give uniform complex-neighborhood bounds
times ||L_j||^(n−2), and the exponential coefficients make the sum converge.

Because L_j is symmetric as a bilinear kernel and commutes with antipodal
pullback, so do its powers and A_j. Hence its exact reciprocity is

    A_j(η,ω)=A_j(ω,η)=A_j(−ω,−η).                  (5)

No claim is made that real symmetry of the GENERATOR makes A_j real; it does
not, and (4) retains the correct nonzero imaginary part.

## 3. Exact equality at one nonzero plane column and finite singular kernel

Since KP0=0, (3) separates the constant mode and e0⊥. Thus

    A2−A1 = [exp(iβK)−exp(iαK)]/i = r(K)K,
    r(λ)=(exp(iβλ)−exp(iαλ))/(iλ), r(0)=β−α.

r is continuous and nonzero throughout [0,1], so r(K) is a bounded invertible
L² operator. The equality extends to distributions by applying K first;
therefore

    ker_D'(A2−A1)=ker_D'K=span{δ_d,δ_-d,e0}.        (6)

The difference is nonzero because K is nonzero. Yet (2)-(3) give

    A1 δ_d = A2 δ_d = (e^{iα}−1)/i · (1/(4π)),     (7)

as a nonzero constant observation function; the same holds at −d. Thus the
two columns agree EXACTLY and are individually nonzero. In fact no plane
column A_jδ_ω is identically zero at any ω: its P0 component is always the
same nonzero constant in (7), since P0K=0 and P0δ_ω=1/(4π).

This is stronger than a positive analytic smoothing operator with an invisible
plane column. Here BOTH operators are analytic, reciprocal, normal, satisfy
unitary optical structure, have no L² nullvector, and have no vanishing plane
column; nevertheless their equality space is finite dimensional and contains
the singular coefficient-one plane density δ_d. It refutes the stated
REGULARITY inference for these abstract properties jointly.

## 4. What is not established

The direct exterior Helmholtz field, complete C∞ obstacle boundary and
Dirichlet condition have not been constructed for either A_j. Neither is
claimed to be a physical obstacle scattering operator; equality at (7) is
not an original-target counterexample. A physical proof could still rely on
an additional boundary/spectral identity absent from this model. No novelty,
finite-element/interval certificate, fresh verifier, or Lean claim is made.

Before accepting this construction, independently check the complex-linear
distribution pairing conventions, injectivity of T on D', positivity of its
3×3 Gram matrix, exact finite distributional kernel, analyticity under the
bounded functional calculus, reciprocity and optical constants. The ordinary
spherical-harmonic/Rodrigues and bounded self-adjoint spectral facts are the
only external standard ingredients; all actual operator choices are explicit.
