# A glancing-preserving balance perturbation for the all-weight model

Status: complete author derivation, **unverified**. This is a companion
to W8_glancing_obstruction.md. It repairs that draft's specific model
geometry defect. It proves no all-weight assertion for actual scattering
fields and is not being used as a fact in a downstream proof.

## Statement

For real theta set C=cos(theta), Y=sin(theta),

    n(theta)=(-C,Y), t(theta)=(Y,C), I=[-pi/2,pi/2],
    h(theta)=1+(89/24)C^4-(81/40)C^6,
    p(theta)=-(5/3)sin(2theta)+(28/15)sin(4theta)+(9/5)sin(6theta),
    epsilon=1/1000.

There is delta_0>0 such that for each fixed 0<delta<delta_0 the
support functions

    H_+=1+epsilon h,           H_-=1+delta p

define centrally symmetric real-analytic strictly convex bodies
B_+,B_- with positive curvature and strict containment
closure(B_-) contained in B_+. Write

    X_j=H_j n+H_j' t,     rho_j=H_j+H_j'',
    J_j(sigma,a)=integral_I exp(2sigma a.X_j)(a.n)C^2 rho_j dtheta

for sigma>=0 and a in S^1. Then

    J_+(0,a)=J_-(0,a),
    J_+(sigma,a)-J_-(sigma,a)>0  for ALL sigma>0 and a in S^1.    (1)

The illumination tangent points are

    X_-(pi/2)=(0,1),       X_-(-pi/2)=(0,-1),
    X_+(pi/2)=(0,1+epsilon), X_+(-pi/2)=(0,-1-epsilon).          (2)

For each j and a rotation angle phi define

    g_j(phi)=integral_I rho_j(theta+phi) C^3 dtheta,
    ell_j(phi)=integral_I rho_j(theta+phi) Y C^2 dtheta,
    W_j(phi)=integral_I rho_j(theta+phi) C dtheta.

For z=(s,phi,psi) put

    G(z)=(s g_+(phi)-g_-(psi),
          s ell_+(phi)-ell_-(psi),
          s rho_+(phi)-rho_-(psi)).

Then G(1,0,0)=0 and

    DG(1,0,0)=[[4/3,0,0],[0,4epsilon,0],[1,0,480delta]],
    det DG(1,0,0)=2560epsilon delta >0.                          (3)

Thus a single fixed model pair, independent of a compact weight bound,
has all-weight model positivity and the nondegenerate limiting balance
map needed by the prior physical construction. The statement itself
contains no actual-source pressure limit or exact physical balance claim.

## Proof

### 1. Why a new mode is needed

An odd radius perturbation

    f(theta)=c_1 sin(2theta)+c_2 sin(4theta)+c_3 sin(6theta)

has zero longitudinal force variation and zero width variation by
oddness. Its transverse force variation is

    integral_I Y C^2 f dtheta
        =(8/15)c_1+(16/105)c_2-(8/315)c_3.                       (4)

To verify these three coefficients, use
Y C^2=(sin(theta)+sin(3theta))/4 and integrate products of sines
over [-pi/2,pi/2]. In general the coefficient of sin(2m theta)
is (-1)^m 8m/[(4m^2-1)(4m^2-9)], giving (4) for m=1,2,3.

For the centered support p_f satisfying p_f+p_f''=f, the upper
tangency abscissa is p_f'(pi/2). Its variation is

    (2/3)c_1-(4/15)c_2+(6/35)c_3.                               (5)

This follows either by differentiating each support mode
c_m sin(2m theta)/(1-4m^2), or by integrating rho t from the
centrally fixed initial point. Conditions (4)=(5)=0 are

    21c_1+6c_2-c_3=0,
    35c_1-14c_2+9c_3=0.

The explicit nonzero solution (c_1,c_2,c_3)=(5,-28,-63) gives

    f_p=p+p''=5sin(2theta)-28sin(4theta)-63sin(6theta).            (6)

The same support perturbation can be written as

    p=(32/15)Y C^3(27C^2-20),

which displays its third-order zero at each illumination endpoint.

It retains a nonzero front-radius derivative:

    f_p'(0)=10-112-378=-480.                                    (7)

The earlier two-mode perturbation has no spare parameter for (5).
Equations (4)-(7) exhibit precisely the extra glancing constraint.

### 2. A tensor criterion and its boundary-jet obstruction

Let v be any smooth support deformation, put f_v=v+v'', and suppose
its complete geometric force variation vanishes:

    integral_I C^2 n f_v dtheta=0.                              (8)

Define

    A_v(theta)=integral_(-pi/2)^theta C(u)^2 n(u) f_v(u)du,
    V_v=v n+v' t,
    T_v=C^2 sym(n V_v^T)-sym(A_v t^T),
    sym(M)=(M+M^T)/2.

Both endpoint values of A_v vanish by (8). In the moving orthonormal
basis (n,t), the tensor entries are exactly

    (T_v)_nn=C^2 v,
    (T_v)_nt=(C^2 v'-A_v.n)/2,
    (T_v)_tt=-A_v.t.                                           (9)

Put D(theta)=diag(C,C^2) in this basis for theta in the interior of I.
The normalized tensor D^(-1)T_v D^(-1) is bounded up to both endpoints
if and only if

    v'(pi/2)=v'(-pi/2)=0.                                      (10)

Here is the complete boundary estimate. At either endpoint write u for
the positive inward distance. Then C is comparable to u and A_v=O(u^3).
Moreover A_v.t(theta)=O(u^4): in the integral defining A_v, the scalar
n(s).t(theta) is bounded by |s-theta| because it vanishes at s=theta.
Consequently

    (D^(-1)T_v D^(-1))_nn=v,
    (D^(-1)T_v D^(-1))_tt=O(1),
    (D^(-1)T_v D^(-1))_nt=v'(theta)/(2C)+O(1).                  (11)

If (10) holds, smoothness gives v'(theta)=O(u), making the last
expression bounded. Taylor expansions of the integrals give finite
limits at the endpoints, so the normalized tensor extends continuously.
Conversely, if v' at either endpoint is nonzero, the cross entry in
(11) is unbounded. More strongly, (9) gives there

    det T_v=-(v'(theta_endpoint)^2/4)u^4+O(u^5)<0.               (12)

The diagonal-product contribution is O(u^6), while the cross square
has the displayed u^4 leading term. Thus that deformation tensor is
indefinite arbitrarily close to tangency.

This is a necessary condition for this pointwise positive-tensor
method, not an asserted classification of every pair with positive
model pressure. The direct endpoint asymptotic in the companion draft
is what proves failure for the particular old pair.

For the p in the statement, p=p'=p''=0 at both endpoints. Thus its
normalized tensor is continuous and bounded on the closed interval;
indeed it tends to zero at both endpoints. Equation (8) holds by (4)
and the longitudinal oddness calculation.

### 3. The strictly positive tensor is stable under this constrained perturbation

For h let f_h=h+h''. Direct differentiation gives

    f_h=1+(89/2)C^2-(931/8)C^4+(567/8)C^6.

Its longitudinal force variation vanishes since

    integral_I C^3=4/3, integral_I C^5=16/15,
    integral_I C^7=32/35, integral_I C^9=256/315

and substitution gives integral_I C^3 f_h=0. Its transverse force
variation vanishes by oddness. The endpoint-zero primitive in (8) is

    (A_h)_x=Y C^4(1-C^2)(63C^2+2)/8,
    (A_h)_y=-C^3(945C^6-1995C^4+1068C^2+40)/120.

Differentiating, using C'=-Y and Y'=C, gives
(A_h)'=C^2 n f_h, and the displayed polynomials vanish at both
endpoints. Substitution in (9) gives

    (T_h)_nn=C^2 h,
    (T_h)_nt=Y C^3(189C^4-341C^2+20)/120,
    (T_h)_tt=C^4(10+183C^2-135C^4)/120.                          (13)

The determinant of its normalized tensor is Q(C^2)/14400, where

    Q(u)=800+36000u-149231u^2+331744u^3-269163u^4+68526u^5.

An explicit positivity certificate, checked by expanding the six
terms, is

    Q(u)=sum_(j=0)^5 binom(5,j)b_j u^j(1-u)^(5-j),
    (b_0,b_1,b_2,b_3,b_4,b_5)
      =(800,8000,2769/10,108051/10,94632/5,18676).

All b_j are strictly positive. The Bernstein basis functions are
nonnegative and sum to one for 0<=u<=1. Since h>=1, (13) therefore
shows that the normalized tensor has a positive smallest eigenvalue
on the closed interval. Denote its minimum by mu>0.

Let M be the maximum operator norm of the continuous normalized
T_p. By linearity of A and T in the support deformation,

    D^(-1)T_(epsilon h-delta p)D^(-1)
       >=(epsilon mu-delta M)I_2.

Choose delta_0 smaller than epsilon mu/[2(M+1)], 1/192, and
3epsilon/32. For 0<delta<delta_0 this matrix is bounded below
by (epsilon mu/2)I_2 on the closed interval. Hence

    T_(epsilon h-delta p)>0 in the interior of I.                (14)

The geometry is also controlled uniformly: |p|<=16/3,
|f_p|<=96, |f_h|<=931/4 and h>=1 imply

    H_+-H_- >=epsilon-(16/3)delta >epsilon/2,
    rho_- >=1-96delta>1/2,
    rho_+ >=1-931epsilon/4>0.

Indeed X'=rho t, and for each theta_0,

    d/dtheta [n(theta_0).(X(theta)-X(theta_0))]
        =-rho(theta)sin(theta-theta_0).

The support difference decreases strictly for the following half-circle
and then increases strictly back to zero. Thus each tangent is a strict
support line and the curve is embedded and strictly convex. The positive
support gap proves strict containment. Pi-periodicity gives central
symmetry, and finite Fourier series give analyticity. At the endpoints
p=p'=0, which proves (2).

### 4. Integrating the tensor for every weight

Interpolate by

    H_r=H_-+r v,  v=epsilon h-delta p,  0<=r<=1,
    X_r=H_r n+H_r' t, rho_r=H_r+H_r''.

The radii rho_r are positive by convex combination. For a fixed
sigma and a, differentiate the defining pressure in r. Its density
derivative is (a.n)C^2 f_v=a.A_v'. The endpoint terms of integration
by parts vanish because A_v is zero there, and X_r'=rho_r t.
The resulting exact identity is

    partial_r J_r(sigma,a)
       =2sigma integral_I exp(2sigma a.X_r)rho_r a^T T_v a dtheta.

Integrating r from zero to one gives

    J_+(sigma,a)-J_-(sigma,a)
      =2sigma integral_0^1 integral_I
          exp(2sigma a.X_r)rho_r a^T T_v a dtheta dr.             (15)

For sigma>0 and a nonzero, (14) makes the integrand strictly positive
on the entire interior of I. This proves (1) simultaneously for all
weights; no compactness in sigma, error estimate or exchange of
quantifiers is involved. At sigma=0 the zero force variation proves
the stated equality.

### 5. The limiting source-balance Jacobian remains nondegenerate

At zero rotation the exact integrals are

    g_+=g_-=4/3,    ell_+=ell_-=0,
    W_+=2(1+epsilon), W_-=2,
    rho_+(0)=rho_-(0)=1,
    rho_+'(0)=0, rho_-'(0)=-480delta.                            (16)

The inner values follow from oddness, (4), (6) and (7). For the outer
width, substitution of f_h into integral_I C f_h gives 2; this uses
integral_I C=2, integral_I C^3=4/3, integral_I C^5=16/15 and
integral_I C^7=32/35. Its front radius is one because f_h(0)=0,
and its derivative vanishes by evenness.

Differentiating the rotated integrals and integrating by parts gives

    g_j'(0)=3ell_j(0),
    ell_j'(0)=2W_j(0)-3g_j(0).

For the second identity, (Y C^2)'=3C^3-2C; the endpoint terms
vanish because C=0. Equation (16) now gives precisely (3).

## What this repairs, and what it does not pay

This construction removes an actual defect in the earlier reference
geometry: a fixed odd perturbation no longer shifts either glancing
point in the incidence direction, and the tensor proof is stable at
its degenerating endpoints. It does so while retaining an invertible
three-parameter limiting balance map. A fourth physical phase parameter
would still be handled by translation as in fact f6548348a72fbee7 and
the accepted0535 construction, but no new physical conclusion is
claimed from that observation here.

The exact finite-L corrections are an independent issue. Under a small
counterclockwise rotation phi of a centered support curve, the new
laboratory support is H(theta+phi). Its upper tangency abscissa is
H'(pi/2+phi). For the unrotated bodies in this draft H'=H''=0 at
theta=pi/2, so these abscissas change only by O(phi^2), a useful
improvement over a generic rotation. In fact the outer h has vanishing
derivatives through order three at tangency and its shift is O(phi^3).
The inner p has a nonzero cubic term, hence an O(psi^2) shift.
This observation supplies no rate for the actual balancing angles.

The physical phase-aligning translation v_L e_1 adds v_L/L to the
rescaled tangency abscissas. Even if v_L is bounded, its exponential
factor exp(2sigma a_1 v_L/L) need not be close to one when sigma
is of order L. The zero rows do not control that factor's sign.
The squared-source oscillatory term likewise cannot be uniformly
discarded at all weights. Neither issue is addressed by (15).

Thus the remaining proof needs weighted estimates for the complete
actual two-phase source and its exact balancing corrections through a
growing weight interval. The sharp shadow-cap question investigated by
the parallel literature role remains relevant to this repaired model,
but it could not rescue the old fixed reference model refuted in the
companion draft. The S_W and original uniqueness targets remain open.
