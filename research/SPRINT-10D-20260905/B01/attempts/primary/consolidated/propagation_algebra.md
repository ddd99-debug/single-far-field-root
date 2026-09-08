# Nonlinear propagation structure and its remaining loss

These are new author-derived local operator results, not terminal obstacle claims. They refine the nonlinear convergence problem after C7/C8.

# lemma lem:conjugated-product-has-only-polynomial-loss

## statement

Use unnormalized Legendre coefficients f=sum f_l P_l(mu), and define |f|_s=sum_(l>=0)(1+l)^s |f_l| for s>=0. Let P be the exact outgoing spherical propagation from a to b, with coefficient p_l=h_l(b)/h_l(a). Then, initially for polynomials,

B(f,g)=P^(-1)[(P f)(P g)]

satisfies |B(f,g)|_s <= C |f|_(s+1)|g|_(s+1), where C depends on a,b but not f,g,s. It therefore extends to rapidly polynomially decaying coefficients, with finite polynomial regularity loss and no exponential loss in this estimate.

## proof

The high-degree Hankel limit and the absence of zeros of h_l(a),h_l(b) give constants0<c<C0 with

c*rho^(l+1) <= |p_l| <= C0*rho^(l+1)

for every l. Indeed the normalized ratio tends to1 and finitely many nonzero low entries have positive minimum modulus.

Expand P_l P_m=sum_(j=0)^(l+m) c_lmj P_j. Orthogonality gives

sum_j |c_lmj|^2/(2j+1) = (1/2) integral_(-1)^1 |P_l P_m|^2 <=1,

using |P_l|,|P_m|<=1 on[-1,1]. Cauchy-Schwarz and sum_(j=0)^L(2j+1)=(L+1)^2 yield sum_j|c_lmj|<=l+m+1. No positivity formula for the linearization coefficients is needed.

In the conjugated product each coefficient is multiplied by p_l p_m/p_j. Since j<=l+m, its absolute value is at most (C0^2/c)*rho^(l+m-j+1)<=C0^2/c. Therefore

sum_j(1+j)^s |c_lmj p_l p_m/p_j|
<= (C0^2/c)(1+l+m)^(s+1)
<= (C0^2/c)(1+l)^(s+1)(1+m)^(s+1).

Summing absolutely over l,m proves the estimate and the extension.

This is a concrete favorable structure of the physical quadratic sources: products of two propagated inputs can be pulled back without the disastrous exponential factor in the abstract shift-quadratic counterexample. It does not address arbitrary radial evaluation on displaced surfaces.

# counterexample cex:inward-shift-breaks-fixed-smoothing-space

## statement

Preconditioning radial evaluation on a shifted outer sphere by the inverse propagation to the original outer sphere does not define an operator on all smooth angular data in an open two-sided displacement neighborhood.

## proof

Fix a negative constant s with a<b+s<b. On a spherical harmonic of degree l, propagating from a to b+s and then applying the inverse propagation from a to b multiplies by

h_l(b+s)/h_l(b).

The same exact high-degree Hankel limit gives its asymptotic ratio to (b/(b+s))^(l+1) tending to1. Since b/(b+s)>1, these multipliers grow exponentially. Take a smooth zonal input with coefficients exp(-sqrt(l+1)); these decrease faster than every polynomial and define a smooth function. The resulting coefficients grow exponentially, so they do not even define a distribution on the sphere. The unpreconditioned field at b+s is nevertheless a valid smooth outgoing field because b+s>a.

Thus a fixed inverse smoothing normalization cannot be used for arbitrary inward radial shifts on a smooth-function neighborhood. This is an exact auxiliary propagation obstruction, not a pair of equal-data obstacles. It explains why the product lemma alone does not justify an ordinary fixed-space nonlinear inverse theorem.

# Consequence for the active plan

The nonlinear proof must combine the favorable propagated-product estimate with analytic-radius control for radial evaluation. Graded entire coefficients may provide such a control on a joint small-t/complex-angle domain, but no uniform convergence estimate is proved. Alternatively, a change of unknowns or moving analytic norm would need a fully justified inverse and its parameter dependence. C8 transversality addresses the finite scalar conditions only.

# counterexample cex:linear-growth-of-entire-type-is-not-convergence

## statement

Even formal coefficients of angular exponential type exactly proportional to the order need not yield a convergent parameter series, when their constants are not controlled.

## proof

Consider the formal equation u(t,z)=t*exp(z)+u(t,z)*partial_z u(t,z). Its derivative in u at (u,t)=(0,0) is the identity. Its unique formal solution has coefficients u_n(z)=a_n*exp(nz), with a1=1 and

a_n=sum_(i+j=n, i,j>=1) j*a_i*a_j.

All a_n are positive. For n>=3, the two endpoint terms give a_n>=n*a_(n-1). Since a2=1, induction yields a_n>=n!/2. Every u_n is entire of exponential type n, but at z0 the parameter series has radius zero. Thus a linear bound on exponential type, favorable type addition under products, and a formally invertible derivative do not control the coefficient constants.

This is a test of the proposed majorant criterion, not a physical scattering model. It does not exclude an actual family with nonanalytic parameter dependence. It requires the current proof attempt to control the full nonlinear radial-composition structure, including its higher Taylor terms, rather than only the quadratic type balance.
