# Two countertests for analytic realization of entire incident fields

Fix any k>0 and d in S^2. Use complex-linear distribution pairings and

    E_k mu(x)=<mu(omega),exp(i k x dot omega)>,  mu in D'(S^2).

A distribution-Herglotz field means a field in this range, without an L2 or
measure restriction. Complex spatial dot products are bilinear; complex norms
are Hermitian Euclidean norms. The original coefficient-one plane is
p_d(x)=exp(i k x dot d)=E_k delta_d(x).

## A. An entire parameter curve with an escaping second jet

Choose one real L2(S^2)-normalized spherical harmonic Y_l of degree l for each
l>=1, and put

    W_l(x)=(4 pi i^l)^(-1) integral_(S^2) exp(i k x dot omega)Y_l(omega)dOmega,
    v(x)=sum_(l>=1) exp(sqrt(l)) W_l(x),
    V(t,x)=sum_(l>=1) exp(sqrt(l)-l t^2) W_l(x),
    J(t,x)=t^2 V(t,x).

1. V and J are jointly holomorphic on all C x C^3, solve the spatial Helmholtz
   equation, and define holomorphic curves in the compact-open topology of
   entire spatial functions. All fixed local spatial derivatives are allowed.
2. Every real-parameter J(t,.) is distribution-Herglotz. For real t!=0 its
   unique representing density mu_t is smooth; mu_0=0.
3. J(0)=partial_t J(0)=0 and partial_t^2 J(0)=2v, while v is not
   distribution-Herglotz. Also J(t)=t^2 v+O(t^4) in every local spatial smooth
   seminorm.
4. There are no finite constants C,M and epsilon>0 with

       |<mu_t,phi>| <= C ||phi||_(C^M(S^2))

   for all real |t|<epsilon and smooth phi. This concerns the unnormalized
   density of J itself. In fact one fixed smooth complex test phi has
   <mu_t,phi> unbounded on every such neighborhood; the density family is not
   weakly continuous at zero.
5. Given arbitrary fixed distribution-Herglotz U0=E_k mu0 and p=E_k mu_p, the
   endpoint-preserving curve

       I(t,x)=(1-t)U0(x)+t p(x)+t^2(1-t)V(t,x)

   is jointly entire, is distribution-Herglotz for every real t, has I(0)=U0,
   I'(0)=p-U0, I''(0)=2v, and I(1)=p exactly. Its correction has smooth density
   for real t!=0. Its full unnormalized density family still has no common
   finite-order bound and is not weakly continuous at zero. Its difference
   from (1-t)U0+t p+t^2(1-t)v is O(t^4) in every local smooth seminorm.

In particular p may be the same fixed coefficient-one p_d. Membership in the
distribution-Herglotz range is asserted for real parameters, not all complex
parameters. The density of the full affine path need not be smooth when its
chosen endpoint densities are distributions.

## B. Entire distribution-Herglotz coefficients with zero common global radius

For x in C^3 let z=x dot d and q=x dot x. Near t=0 on each fixed spatial
compact, choose the branch s(0,x)=1 of

    s(t,x)=sqrt(1+2tz+t^2q),
    F(t,x)=exp(i k (s(t,x)-1)/t)/s(t,x).

The apparent t=0 singularity is removable. Define the Taylor coefficients
without factorials by F(t,x)=sum_(n>=0)t^n V_n(x) on that local domain.

1. For every finite R, F is jointly holomorphic on
   {|t|<1/[4(1+R)]} x {|x|<R}, extends across t=0, and its Taylor series
   converges normally on smaller compact products. It solves the spatial
   Helmholtz equation. Its value at zero is exactly p_d.
2. Each V_n is globally entire and has the form P_n(x)p_d(x), where P_n is a
   polynomial of degree at most 2n. It solves (Delta+k^2)V_n=0 globally.
   Moreover V_n=E_k mu_n for a finite-order sphere distribution mu_n supported
   at d; one may take its order at most 2n. Thus every coefficient is itself
   distribution-Herglotz at the same fixed k and direction support d.
3. For every complex zeta,

       V_n(zeta d)=(-zeta)^n exp(i k zeta).

   For every t!=0, the scalar series sum t^n V_n(x) fails even the term test
   at x=-d/t. For real nonzero t that point is real. Consequently no positive
   common parameter radius makes this Taylor series converge in the
   compact-open space of globally entire fields. There is also no jointly
   holomorphic function on any fixed disc {|t|<rho} x C^3 having all these
   Taylor coefficients.
4. For each fixed t!=0, no globally entire spatial function can agree near
   x=0 with the spatial germ F(t,x): its axial restriction is
   exp(i k zeta)/(1+t zeta), with a genuine simple pole at zeta=-1/t.
   For positive real t, the real spatial germ is the outgoing point-source
   field

       exp(-i k/t) exp(i k |x+d/t|)/(t |x+d/t|),

   which has a nonzero 1/|x+d/t| singularity at the escaping source -d/t.

These are counterexamples to specific implications concerning field topology
and analytic Taylor realization. They supply no physical obstacle pair and no
equal far fields. B does not assert that smooth curves with these jets, or flat
modifications, are impossible; it does not establish divergence of the actual
shell recursion. A does not make the actual shell curvature subexponential.
No continuation of obstacle graphs to one, original fixed-plane uniqueness or
original physical counterexample is claimed.
