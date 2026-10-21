# Complete shared quartic geometry used by the new certificates

These are analytic statements about the original K, not a surrogate body.
All source-specific inclusions and coefficient budgets are still checked on
the actual frozen inputs. This expands the unchanged geometric arguments
read in C157 and used in C158 revisions006/017.

## Real geometry and physical norms

Put r_*^2=(sqrt5-1)/2 and R^2=(sqrt21-3)/2. The inequalities
sum x_j^4<=|x|^4 and sum x_j^4>=|x|^4/3 prove B_(r_*) contained in K
contained in B_R. The defining Hessian is diagonal with entries12x_j^2+2,
so K is strictly convex. Its gradient is nonzero on level1; Sigma is smooth.
Every supporting tangent plane therefore has y.nu>=r_*.
By the divergence theorem,

    area(Sigma)<=3 volume(K)/r_*<=4pi R^3/r_*<(17/5)^2.

Direct squared comparisons give .785<r_*<.787, .786<r_*, R<.89 and R^2>.79.
Convexity implies alpha K+(1-alpha)B_(r_*) contained in K. Thus a source
strictly in alpha K is separated from Sigma by more than(1-alpha)r_*,
and its distance to any real surface point is less than(1+alpha)R.
The two source classes in017 satisfy the stated D,L bounds by exact tests.

The six charts are coordinate permutations of y=s(epsilon,u,v),
epsilon=+/-1, -1<=u,v<=1, where

    a=1+u^4+v^4, b=1+u^2+v^2,
    a s^4+b s^2=1, s^2=2/(b+sqrt(b^2+4a)).

Choose a coordinate of maximal modulus at each surface point to obtain
such a chart. Chart overlaps occur only on face seams, which have area
zero for integration and are covered by continuity for pointwise claims.
Since1<=a,b<=3, monotonicity of the positive root gives
R/sqrt3<=s<=r_*. For a tangent parameter vector q=(q1,q2), orthogonal
projection perpendicular to(epsilon,u,v) eliminates the s-derivative term
and yields

    |Jq|>=s |q|/sqrt(b)>=R|q|/3.

Hence |grad_Sigma f|< (17/5)sqrt(|f_u|^2+|f_v|^2), since3/R<17/5.

Write c=(2u^2s^2+1)/(2as^2+b)>0. Implicit differentiation gives
s_u=-suc and

    |y_u|^2=s^2[1+u^2 c(bc-2)]<=s^2<(.787)^2.

Indeed bu^2<=2a for |u|,|v|<=1, which implies bc<=2. The same holds for
v. Thus the physical Jacobian |y_u cross y_v|<j0=(787/1000)^2. This is
an estimate for the actual quartic surface measure, not spherical area.

## One-coordinate complex continuation, uniformly at edges

At each real base point keep one chart parameter real and move the other
by a complex delta with |delta|<tau=1/20. Let s0 be the positive real root,
A0=a0 s0^4, B0=b0 s0^2=1-A0. Since1/3<=a0/b0^2<=1,

    (5-sqrt21)/2 <= A0 <= (3-sqrt5)/2,
    1/5<A0<191/500=:Amax.

The scaled coefficient perturbations satisfy

    |(a-a0)s0^4|<=da=tau+(3/2)tau^2+(4/3)tau^3+tau^4,
    |(b-b0)s0^2|<=db=tau+tau^2.

For example s0^2<=1/(1+u0^2), so
4|u0|^3s0^4<=1, 6u0^2s0^4<=3/2,
4|u0|s0^4<=4/3 and s0^4<=1; these bound the four binomial terms.
The corresponding quadratic terms follow from2|u0|/(1+u0^2)<=1.

On s=s0(1+w), |w|=t=7/100, the unperturbed polynomial is

    (2+2A0)w+(1+5A0)w^2+4A0 w^3+A0 w^4.

Its modulus is at least12t/5-(1+5Amax)t^2-4Amax t^3-Amax t^4,
which strictly exceeds da(1+t)^4+db(1+t)^2. The exact positive gap is
saved by every ANALYTIC_c checker. The other three unperturbed roots are
outside this circle; they are the negative real root and the imaginary
pair. Rouche therefore gives exactly one root counted with multiplicity.
It is simple and holomorphic. Neighbouring discs give the same branch on
their overlap because their real-positive branches agree on a real interval;
the identity theorem then patches them. This covers panels touching the
real chart endpoints as well.

Consequently |s/s0-1|<.07 and

    |y-y0|<.07*.89+1.07*.787*.05<.105=:eps,
    |s|<.843.

The perturbation of as^4 from A0 is bounded by
Amax[(1+t)^4-1]+da(1+t)^4. Its subtraction from1+1/5 leaves more than1.
At a root, F_s=(2/s)(1+as^4); hence |F_s|>2/.843. The explicit numerator
F_u=4u^3s^4+2us^2 gives |s_u|,|s_v|<1.63, since a complex parameter has
modulus<=1.05 and the other remains real. Also
|(epsilon,u,v)|<1.77, so |y_u|,|y_v|<1.63*1.77+.843<4.

## Complex source distances

For a real source z and real base displacement d=y0-z, let r0=|d|>=D,
e=y-y0 with |e|<eps, and write e=a+ib. Then

    Re[(d+e).(d+e)]=|d+a|^2-|b|^2
       >=r0^2/2-|a|^2-|b|^2>r0^2/2-eps^2.

For both current source classes this is strictly greater than Dc^2.
The positive-real square root r of that complex squared distance is
holomorphic. It obeys |r|>Dc and |r|<=|d+e|<L+eps=1.665.
Writing d+e=A+iB, the identity

    (Im r)^2=[sqrt((|A|^2-|B|^2)^2+4(A.B)^2)
                     -(|A|^2-|B|^2)]/2 <= |B|^2

proves |Im r|<eps. Finally

    |partial_u r|<=|d+e| |y_u|/|r|
       <4(r0+eps)/sqrt(r0^2/2-eps^2)
       <=4(D+eps)/Dc,

and likewise for v. The scalar majorant decreases for r0>=D, as direct
differentiation shows. These are one-coordinate slice statements, not a
simultaneous complex-polydisc assertion. They justify both the spatial
analytic suprema and the separately differentiated frequency tails in017.

## Ellipse and integration bridge

For a real interval of halfwidth h=1/16, the Bernstein ellipse parameter2
has semiaxes5h/4,3h/4. Above its interior the distance to the interval is
at most3h/4. In an end cap, putting t=cos(theta)>=4/5 gives distance to
the nearest endpoint h(5/4-t)<=9h/20. Thus the entire ellipse is within
3/64<tau of the real interval, including end caps; the complex continuation
above applies. This replaces the inapplicable condition h<tau.

For a function bounded by M in the ellipse, Laurent/Cauchy estimates give
|a_m|<=2M*2^-m. At n Gauss-Chebyshev roots every T_m aliases to a signed
T_r with r<n, or zero. Thus the1D interpolation error is at most
2 sum_(m>=n)|a_m|<=8M*2^-n. The cardinal functions satisfy exactly

    sum_j l_j(t)^2=[1+2sum_(m=1)^(n-1)T_m(t)^2]/n.

Cauchy--Schwarz yields Lambda_n<=sqrt(2n-1), in particular Lambda40<9.
Tensor telescoping with one parameter complex at a time yields the error
80M*2^-40 used for both value and each separately interpolated derivative.

The squared modulus of the tensor interpolant has degree<=78 in each
variable. Product Gauss quadrature with40 nodes integrates its weighted
square exactly; the Chebyshev weight is at least1. After the affine change
of coordinates, its ordinary patch squared norm is at most h^2 pi^2 m^2,
where m is the exact nodal bound. Multiplying by j0 and summing the proved
symmetry multiplicities gives S0,S1 in017. Minkowski, the area and metric
bounds above then give the complete physical G,T formulas, including both
the spatial interpolation remainder and the full frequency tail. Neither
empirical quadrature nor the derivative of an interpolant-error estimate
is used in place of a continuous physical derivative bound.

## Scope

These exact geometric statements apply to every current source once its
strict inclusion in the declared alpha K is checked. They do not assert
that any candidate boundary residual is small. The remaining smallness
inputs are the actual complete surface data plus its newly paid arithmetic
errors, assembled only after all patches finish.
