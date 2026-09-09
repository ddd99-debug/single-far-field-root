# Initial hypothesis: a single complex-source correction has no zero surface patch

Exact input: k>0, a>0, d=e_z, gamma a nonzero complex constant,
q=rho^2+(z-i a)^2, and any nonzero analytic local branch R=u+i v
with R^2=q. Consider U=exp(i k z)+gamma exp(i k R)/R.
Work off the physical axis and the ring, where rho>0, R!=0 and
the supplied coordinates satisfy

    z=-u v/a,
    rho^2=(a^2+u^2)(a^2-v^2)/a^2,
    |v|<a.

The proposed test is that a fixed gamma cannot be obtained along a
nontrivial real curve from

    gamma=-(u+i v)exp(k v)exp[-i k u(1+v/a)].

This is an exploratory hypothesis at the start. A generic dimension
count is insufficient, particularly where the two scalar equations
have stationary Jacobian. I will eliminate u^2 using the modulus
equation, inspect the exact phase derivative on its level set, and
handle u=0 and critical level points separately.

The task tests this one complex-source ansatz. It does not assert a
physical realization or a counterexample to unrestricted fixed-plane
obstacle uniqueness. No native request, Git/B action, installation,
model change or additional worker is authorized or performed.
