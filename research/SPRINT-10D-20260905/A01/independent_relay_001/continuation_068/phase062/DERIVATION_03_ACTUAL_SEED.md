# Actual self-consistent small-component realization test

AUTHOR_RESEARCH, not yet independently verified. This tests a concrete physical way of obtaining small gradients/Hessians, not a freely chosen dual or projection. It is an internal competing attempt to realize level 2 and a hostile endpoint test.

## Exact shell and nonzero residual

For the FIRST fixed original k,d set a=1/k, b=a+pi/k, A=B_a(0), B=B_b(0). Put Omega={a<|x|<b}. For v=r phi, the Dirichlet energy minus k^2 mass is

    integral_(a,b)xS2 [|partial_r v|^2-k^2|v|^2+r^-2|grad_S2 v|^2] dr d omega.

The interval length is pi/k. One-dimensional Dirichlet Wirtinger gives nonnegativity; equality requires v=constant*sin(k(r-a)) and no angular dependence. Thus the FULL complex eigenspace E at k^2 is exactly span{sin(k(r-a))/r}, and N(E) is exactly the constants on B. Q is its orthogonal complement, not a hand-chosen finite subspace.

Let U0 be the actual unit-plane ball-B field, G0 its whole normal trace, z0=QG0. The l=1 plane harmonic has coefficient 3i j1(kr), and its exact Dirichlet response is 3i[j1(kr)-j1(kb)h1(kr)/h1(kb)]. Its normal coefficient at b is 3/[k b^2 h1(kb)]!=0 by the spherical Bessel Wronskian (or the explicit nonzero h1 on positive real arguments). Hence z0!=0 and J0=||z0||^2/2>0. Only this known one-mode nonvanishing fact is used; it is not a new sphere exclusion or finite-fit claim.

Let v0 be the actual outgoing B-boundary adjoint with trace conjugate(z0). Bilinear Green identity with U0 and the plane gives exactly

    4pi v0^infinity(-d)=integral_B conjugate(z0)G0=||z0||^2>0.

The B response and incoming plane are retained. There is therefore a compact angular patch K away from -d with |v0^infinity(omega)| bounded below and alpha(omega)=k(1+d dot omega)>0 bounded below.

## Full background equation for the candidate C

Choose c=R omega in that patch, R large, and C_epsilon=B_epsilon(c). Write the exterior Dirichlet Green function of B as G_B(x,y)=Phi^+(x,y)+H_B(x,y). H_B is smooth near c, has every fixed finite derivative O(R^-2) when both variables remain in a fixed-radius neighborhood of c, and K_B(x,c)=partial_nuB,x G_B(x,c) has L2(B) derivatives O(R^-1). These follow from the fixed B boundary solve: the pole's trace on B is O(R^-1), and evaluating its outgoing response back near c supplies a second factor R^-1. No C interaction is dropped.

Represent the ACTUAL correction using the B Green single layer on the whole C sphere. With sigma(c+epsilon eta)=mu(eta)/epsilon the boundary equation is

    S_(epsilon,c) mu = -U0(c+epsilon xi),
    S_(epsilon,c)(xi,eta)=exp(ik epsilon|xi-eta|)/(4pi|xi-eta|)
                           +epsilon H_B(c+epsilon xi,c+epsilon eta).

The limiting Laplace operator S0 on S2 is invertible H^-1/2 -> H^1/2 and S0 1=1. A uniform small-epsilon inverse follows by an operator Neumann series. It has the same differentiability in epsilon, center, and a small real smooth reference-shape graph as the pulled-back kernels. Thus mu=-U0(c)+O(epsilon), including the needed differentiated bounds. Its resulting field is outgoing, zero on B and gives exactly minus U0 on C; exterior uniqueness identifies the complete field with U_(B union C_epsilon).

Normal trace on the fixed B gives, in L2(B) and with the indicated parameter derivatives,

    G_epsilon=G0-4pi epsilon U0(c)K_B(.,c)+epsilon^2 R_G,
    ||R_G||+||partial_epsilon R_G||+||partial_R R_G|| <= const/R.

The complete objective consequently has

    J(epsilon,R,omega)=J0-4pi epsilon phi(R,omega)+epsilon^2 R_J,
    phi=Re(U0(c)v0(c)),
    |R_J|+|partial_epsilon R_J|+|partial_R R_J| <= const/R.   (AS)

The identity integral_B conjugate(z0)K_B(.,c)=v0(c) supplies the TRUE residual-adjoint coefficient. Every later actual adjoint is determined from z_epsilon=QG_epsilon; it is not independently selected in this expansion.

## Attempted stationary seed and its decisive failure

The actual far expansions give, uniformly on K,

    phi=R^-1 Re(exp(i alpha R)v0^infinity(omega))+O(R^-2),
    partial_R phi=R^-1 Re(i alpha exp(i alpha R)v0^infinity(omega))+O(R^-2).

Their quadrature norm is bounded below by const/R. Combining with (AS), for all R sufficiently large and all epsilon sufficiently small,

    |partial_epsilon J|^2
       + |(epsilon alpha)^-1 partial_R J|^2 >= const/R^2.  (NS)

Both derivatives are actual real C-shape directions: radius change and translation along omega. Thus no C sphere in this precisely stated remote cone/small-size family is an exact stationary point, let alone a stable one. Choosing a zero of the leading scalar capacity coefficient does NOT create a stationary wall: its center derivative survives. This is a restricted exact physical test, not a theorem excluding all C or any original counterpair.

## Why tiny full relative derivatives still arise

For a fixed such center c, let K_h have boundary (1+h(eta))eta with h in a sufficiently small C^(m,alpha) ball, m large fixed, and C_(epsilon,h)=c+epsilon K_h. The same full scaled boundary equation is uniformly C2 in h. Its leading coefficient is the actual Newtonian capacity Cap(K_h), yielding

    G_(epsilon,h)=G0-epsilon Cap(K_h)U0(c)K_B(.,c)+O_C2(h)(epsilon^2),
    ||J(epsilon,.)-J0||_C2(h) <= const epsilon.

Hence actual J tends to positive J0, whereas its first and second derivatives in every unit reference-shape direction tend to zero. The Hessian is bounded below by -const epsilon times the squared reference norm. This is not an exact stationary point or nonnegative Hessian at any positive epsilon, as (NS) shows.

The physical velocity is epsilon h, not h at fixed scale. Curvature grows like epsilon^-1, reach and component volume collapse, and the controlled component disappears. B/C separation and a containing ball can remain fixed, but those alone do not give a uniform shape-control chart. The limiting original pair A,B is admissible but has positive mismatch; it is NOT a counterpair. This is an actual failure of the proposed near-stationary-to-endpoint inference, not a claim of a physical local minimum.
