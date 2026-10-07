# Analytic Herglotz-valued incident curves with an escaping second jet

Fix k>0. Let Y_lm be an orthonormal complex spherical-harmonic basis and
Phi_lm(z) the entire extension of j_l(k|x|)Y_lm(x/|x|). Suppose

    v(z)=sum_(l>=0) sum_(m=-l)^l c_lm Phi_lm(z),
    |c_lm| <= C B^l

for fixed finite C,B>0. Let U0 and p be any two distribution-Herglotz
fields E_k mu, with the plus-sign, complex-linear convention

    E_k mu(z)=<mu(omega),exp(i k z dot omega)>.

There is a jointly holomorphic function I(epsilon,z) on

    {epsilon in C: |Im epsilon|<1} x C^3

which solves the spatial Helmholtz equation and has all these properties:

1. For every real epsilon, I(epsilon,.) is distribution-Herglotz.
   For epsilon != 0 its correction to (1-epsilon)U0+epsilon p has a
   smooth real-sphere density. At epsilon=0 this correction is zero.
2. I(0)=U0, partial_epsilon I(0)=p-U0,
   partial_epsilon^2 I(0)=2v, and I(1)=p exactly.
3. In every fixed spatial C^m norm on every fixed real compact,

    I(epsilon)=(1-epsilon)U0+epsilon p
                 +epsilon^2(1-epsilon)v + O(epsilon^4).

   The map into the space of entire functions with its compact-open
   topology is holomorphic; its restriction to real parameters is thus
   real analytic in the local smooth field topology, not merely C-infinity.
4. If v is not distribution-Herglotz, there is no representing density
   curve twice differentiable at zero in strong D'(S^2), and no uniform
   fixed finite-order bound for the densities of the normalized second
   correction. Analytic field dependence does not imply either condition.

For example v(x)=exp(i sqrt(2) x_1-x_3), k=1, satisfies the coefficient
hypothesis and is not distribution-Herglotz. The choices U0=0 and
p=exp(i x_3) therefore give an unconditional counterexample to the proposed
analytic-parameter repair of that implication. This is a counterexample
about incident-field topology, not two physical sound-soft obstacles.

At the supplied M47 auxiliary two-sphere base, replace its endpoint-
preserving polynomial incident by the above I with its exact entire v2.
On exactly the same real polynomial radial graphs, the actual full complex
far-field difference is still O(epsilon^3) in every fixed C^m observation
norm for sufficiently small real epsilon. Each such incident is
distribution-Herglotz, the incident path is analytic, and I(1)=p. This does
not establish that the graph path remains admissible at one, or that its
far-field difference vanishes exactly at any nonzero parameter.

