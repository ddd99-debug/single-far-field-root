# Complete scoped theorem: actual non-tempered curvature and two realization countertests

# The actual M47 incident curvature is not tempered

Device A; requested GPT-6 Astra / ultra; contract
A_INDEPENDENT_RELAY_V1_20260908. This is a proved logical corollary of the
specified complete mathematical proofs, not a new native-verifier response.

Fix k=1 and d=e_z. Let a<b be the first two positive zeros of j_1,
Psi(theta)=theta_x+i theta_y, U0(x)=j_1(|x|)Psi(x/|x|), and p(x)=exp(ix_z).
Use the exact canonical W_p=p+V_p and real analytic velocities f_a,f_b of
COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md, with the same coefficient-one
additive plane direction and outgoing convention h_l=j_l+i y_l. Put
kappa_R=j_1'(R), Q_R=f_R partial_r W_p(R), and
tau_1=y_1(b)/y_1(a). Let P_1 denote the orthogonal degree-one projection
on the real unit sphere, and define delta_+,delta_- by

    P_1(Q_b-tau_1 Q_a)=delta_+ Psi+delta_- bar(Psi).

The exact shell flux makes delta_+ real. Set

    h_b=0,
    h_a=delta_+/(tau_1 kappa_a)
        +5[delta_- bar(Psi)^2+bar(delta_-)Psi^2]/(4tau_1 kappa_a),
    F_R=-Q_R-kappa_R Psi h_R,
    g_R=h_R+f_R+f_R^2/R.

Choose the same orthonormal complex spherical harmonics as in M47, and
write F_(R,lm) for the full coefficients of F_R. For l!=1 set

    Delta_l=j_l(a)y_l(b)-j_l(b)y_l(a),
    alpha_lm=[F_(a,lm)y_l(b)-F_(b,lm)y_l(a)]/Delta_l,
    beta_lm=[j_l(a)F_(b,lm)-j_l(b)F_(a,lm)]/Delta_l.

At l=1 set alpha_1m=0 and beta_1m=F_(a,1m)/y_1(a). Define the exact
M47 entire field

    v2_star(x)=sum_(l,m)(alpha_lm+i beta_lm)j_l(|x|)Y_lm(x/|x|),

using the regular extension at the origin. All determinants and the complete
global convergence are as proved in the supplied M47 construction; no finite
truncation defines v2_star.

Then the following conclusions hold.

1. There is no complex distribution mu on the real unit sphere for which
   v2_star(x)=<mu(omega),exp(i omega dot x)> for all real x.
2. v2_star, viewed as a global smooth function on R^3, is not tempered.
3. There do not exist finite constants C and M>=0 with
   |v2_star(x)|<=C(1+|x|)^M for every real x. In particular it has no finite
   complex measure or L2-density real-direction Herglotz representation.

The exact M51 dyadic construction applied to this particular v2_star still
gives a common incident path I_epsilon, smooth into C-infinity_loc(R^3),
with every value distribution-Herglotz and

    I_epsilon=(1-epsilon)U0+epsilon p+epsilon^2 v2_star
                  + a remainder flat in all fixed local seminorms.

On the unchanged M47 graph pair R+epsilon f_R+epsilon^2 g_R it preserves
actual O(epsilon^3) full complex scattered far-field agreement in every fixed
observation C^m norm. Its representing density path cannot be twice
differentiable at zero in strong D'(S^2), and the densities of its normalized
second correction have no one common finite-order distribution bound.
Precisely, for epsilon!=0 set

    V_epsilon=[I_epsilon-(1-epsilon)U0-epsilon p]/epsilon^2.

There are no fixed C,M and epsilon0>0 such that the unique representing
densities lambda_epsilon of these V_epsilon obey
|<lambda_epsilon,phi>|<=C||phi||_(C^M(S^2)) for all smooth phi and all
0<|epsilon|<epsilon0. This is a statement about the normalized correction,
not a growth-rate assertion about the unnormalized incidence densities.

No particular real ray of growth for v2_star is asserted. No nonzero-parameter
exact same-data pair, graph continuation to epsilon=1, or original fixed
coefficient-one plane-wave uniqueness or counterexample is claimed. M53 is
not a premise of this statement.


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
