Run_id: 20260908T121241Z_5acbae0bbd07. Statement: Fix k>0, d in S^2, and a nonzero real vector a orthogonal to d. On R^3 minus
{0} set Phi(x)=exp(ik|x|)/(4*pi*|x|) and f(x)=a dot grad Phi(x).
For every R>0, f is a nonzero smooth outgoing homogeneous Helmholtz solution
on {|x|>R}. For every bounded set K in R^3 there are C,T such that
|f(-t*d+nu)| <= C/t^2 for all t>T and nu in K. Nevertheless its far field
in the normalization f(r*theta)=exp(ikr)F(theta)/r+O(r^-2) is
F(theta)=ik(a dot theta)/(4*pi), and
lim_(r->infinity) integral_(|x|=r) |f(x)|^2 dS = k^2|a|^2/(12*pi)>0.
The symmetric kernel W(x,y)=f(x)f(y) is nonzero, smooth, and solves the
outgoing homogeneous Helmholtz equation in each variable on the product
of any two such ball exteriors. It has the same O(t^-2) directional decay
in its second variable, locally uniformly in the first.
Consequently directional translated-ray O(t^-2) decay together with outgoing
Helmholtz, even with symmetry of such a kernel, does not imply vanishing.
No claim is made that W is the difference of obstacle Green functions or
that f supplies a physical equal-far-field obstacle counterexample.
. Proof:
# Exact directional-decay countermodel

Let r=|x|. Radial differentiation gives

f(x) = (a dot x) exp(ikr)(ikr-1)/(4*pi*r^3).

All formulas are smooth for r>0. The radial Laplacian directly gives
(Delta+k^2)Phi=0 there; constant directional differentiation commutes with
Delta+k^2, proving the equation for f. If a dot x is nonzero, neither the
exponential nor ikr-1 vanishes, so f is nonzero. Writing x=r*theta gives the
exact formula

f(r*theta)=exp(ikr)(a dot theta)/(4*pi)*(ik/r-1/r^2).

It yields the claimed F and uniform O(r^-2) remainder. Direct radial
differentiation yields

(partial_r-ik)f(r*theta)
 = exp(ikr)(a dot theta)/(4*pi)*(-ik/r^2+2/r^3),

so r*(partial_r-ik)f tends uniformly to zero: this is the outgoing
Sommerfeld condition in dimension three.

Choose M with |nu|<=M on K. For t>2M+1, x=-t*d+nu has r>=t-M>=t/2 and
a dot x=a dot nu, bounded by |a|M. Since |ikr-1|<=kr+1,

|f(x)| <= |a|M/(4*pi)*(k/r^2+1/r^3) <= C/t^2.

This includes M=0, when f is exactly zero on the central ray. It establishes
the uniform assertion for every bounded K without enlarging the asymptotic
direction to an open angular cone.

On the sphere of radius r the exact formula gives

integral |f|^2 dS
 = (k^2+r^-2)/(16*pi^2) * integral_(S^2)(a dot theta)^2 dtheta.

Rotation invariance and sum_j theta_j^2=1 show
integral_(S^2)(a dot theta)^2 dtheta=4*pi*|a|^2/3.
The limit is therefore k^2|a|^2/(12*pi)>0. In particular full far field
vanishing and the spherical L^2 hypothesis used in Rellich's lemma are absent.

The properties of W follow by multiplying the separate smooth solutions.
Its symmetry is algebraic, it is nonzero on a product of open nonzero sets,
and boundedness of f on compact subsets in the first variable makes the
directional estimate locally uniform. It follows that the stated hypotheses
alone cannot imply zero. This is a counterexample to a general inference,
not an assertion that a physically constrained difference of Green kernels
has been constructed. None of the sound-soft boundary conditions for a
distinct pair of obstacles has been asserted or proved by this construction.

Dependencies are only the displayed differentiations, the definition of
Sommerfeld radiation and elementary spherical integration. The original
full uniqueness/counterexample goal remains unresolved.


Use AGENTS.md to verify the above proof for the statement.