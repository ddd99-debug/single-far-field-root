# Explicit finite translation geometry and strong cost

AUTHOR_RESEARCH on the unchanged J034/v1. No actual-field phase sign or review acceptance is asserted. All variables in this proof are normalized y variables unless physical scaling is displayed.

## Statement and hypotheses

Let

    D1={4(y1^2+y2^2)/9+4y3^2/25<1},
    D2={(y1^2+y2^2)/32+y3^2/36<1},
    D1(tau)=D1+tau e1,  |tau|<=1.

The incident plane is the ORIGINAL exp(i y3). The finite path is rigid translation of the entire inner material, with D2 fixed. Every field, if used, is the full sound-soft response on its own complete exterior. No field value is assigned inside its opponent's material.

For the explicit six-chart strong norm defined below, the normal speed eta satisfies

    1 <= ||eta||_(C^{6,1/2}) <= 57078377648739 =: B_eta.

Its local normal-graph acceleration b satisfies

    -10/9 <= b <=0,
    ||b||_(C^{6,1/2}) <=1008384671794389 =: B_b.

The entire rigid path is geometrically legal for |tau|<=1. A base-surface normal graph, when needed to compare accelerations, is explicitly justified for |tau|<=1/8; no global base-graph claim at |tau|=1 is needed or made.

## Exact normal and acceleration

Write A=diag(4/9,4/9,4/25), X(omega)=(3 omega1/2,3 omega2/2,5 omega3/2), and R=25-16 omega3^2. Then

    g=|A X|=(2/15)sqrt(R),
    nu=(5 omega1,5 omega2,3 omega3)/sqrt(R),
    eta=e1.nu=5 omega1/sqrt(R).

Since 9<=R<=25 on the real unit sphere, this is smooth. Its zero set is the complete meridian omega1=0. No normal derivative of an acoustic field is divided out. Also |eta|<=1 and eta=1 at omega=e1, which gives the lower bound on its strong norm.

For a tangent vector v, differentiating the level-set normal gives the outward-positive second fundamental form

    II(v,v)=v^T A v/g.

The derivative of the local graph is computed without substituting a straight graph for the rigid path. Write its equation at a fixed base point x=X(omega) as

    (x+rho(tau)nu-tau e1)^T A (x+rho(tau)nu-tau e1)=1.

Differentiating once at zero gives rho'(0)=eta. Differentiating twice gives

    rho''(0)=-(e1-eta nu)^T A(e1-eta nu)/g =: b.

Now g>=2/5 and ||A||=4/9, so

    0<=II(e1-eta nu,e1-eta nu)<=10/9.

At either pole eta=0, g=2/5 and the tangent vector is e1; hence b=-10/9 is attained. Eliminating the normal components yields the explicit expression

    b=-(10/3)R^(-1/2)+(250/3)omega1^2 R^(-3/2)
                           +480 omega1^2 omega3^2 R^(-5/2).

In particular the finite rigid path and a straight normal graph with speed eta have different second derivatives. For any twice shape-differentiable energy their second derivatives differ by E'[b]; this term may not be discarded by assuming stationarity.

## A fully specified strong norm and its constants

Use the six sphere charts indexed by i=1,2,3 and sign + or -, with the other two coordinates (u,v) on the closed disc

    Q={u^2+v^2<=3/4},
    omega_i=+/-sqrt(1-u^2-v^2).

These charts cover S2, since some |omega_i|>=1/sqrt(3)>1/2. Compose them with X for the wall atlas. For a scalar wall function f define

    ||f||_X=max_charts [sum_(|alpha|<=6) sup_Q |partial^alpha(f composed chart)|
                      +sum_(|alpha|=6) [partial^alpha(f composed chart)]_(1/2;Q)],

where the Holder denominator is the square root of Euclidean distance in Q. This is an explicit ordinary C^{6,1/2} atlas norm. The earlier staged shared-space document gives the order but no competing numerical chart convention. If a lead uses another convention, these constants must be converted explicitly; this proof does not silently replace a previously fixed numerical norm.

Complexify each free coordinate by a disc of radius r=1/16 about an arbitrary real point of Q. Since |u|+|v|<=sqrt(3/2)<5/4,

    |(u+z1)^2+(v+z2)^2-u^2-v^2|
      <=2r(|u|+|v|)+2r^2 <21/128.

The chart square-root argument therefore has real part at least 1/4-21/128=11/128>0. Its chosen real branch extends holomorphically to the whole polydisc. Its modulus squared is at most 1+21/128=149/128<(9/8)^2. The two free coordinates have modulus <1, because sqrt(3)/2+1/16<1. Thus all three complex omega coordinates have modulus <9/8. Consequently

    |R|>=25-16(9/8)^2=19/4,
    |eta|<=45/(4 sqrt(19))<3.

The denominator has positive real part by the same bound, so its analytic square-root branch is unambiguous. Cauchy's integral formula gives, for every mixed multi-index alpha,

    sup_Q |partial^alpha eta| <=3 alpha! 16^|alpha|.

For any derivative with |alpha|=6, the gradient has two components bounded by 3*7!*16^7. Since Q is convex, the mean value estimate and diam(Q)=sqrt(3) give

    [partial^alpha eta]_(1/2;Q)
      <=sqrt(2)*3*7!*16^7*3^(1/4)
      <6*7!*16^7.

There are m+1 mixed multi-indices of total order m in two dimensions, and alpha!<=m!. Therefore

    ||eta||_X <=3 sum_(m=0)^6 (m+1)m!16^m+42*7!*16^7
              =57078377648739.

This is deliberately conservative. It is an explicit cost, not a claim that the actual norm is large.

The explicit b formula has the same holomorphic extension. Using |R|>4, |omega1|^2<2 and |omega1 omega3|^2<2 gives

    |b| < (10/3)/2 +(250/3)*2/8+480*2/32
        =105/2<53.

The identical Cauchy and Holder argument yields

    ||b||_X <=53 sum_(m=0)^6 (m+1)m!16^m+742*7!*16^7
            =1008384671794389.

Translation transports the wall atlas without changing its derivatives or its Euclidean geometry. Thus eta has this same strong bound at every time along the rigid path. To obtain a control of norm at most one, choose v=eta/B_eta and parameterize tau=s/B_eta. This is a bounded normalization; exact unit norm instead uses the actual C_X=||eta||_X. The second graph acceleration in s units is b/B_eta^2, not zero.

## Uniform finite geometry and a local normal-graph range

Every point of D1 has norm<5/2. Consequently D1(tau) is contained in B_(7/2)(0) for |tau|<=1. Meanwhile B_(4 sqrt(2))(0) is contained in D2. Thus the two complete walls are separated by at least

    gap=4 sqrt(2)-7/2>0.

The open ball B_(1/2)(5e3) lies in D2: its points have norm<11/2<4 sqrt(2), where the strict inequality follows from 121<128. Its third coordinates exceed 9/2, whereas every translated inner-body point has third coordinate below 5/2. It is therefore a fixed positive-volume witness in D2 minus closure(D1(tau)).

Both bodies are positive affine images of a ball; translations preserve their complete connected walls, their ball topology, and their connected own exteriors. The actual unbounded common exterior of the union is the exterior of D2 throughout this strictly nested path. The open shell D2 minus closure(D1(tau)) belongs to the inner body's own exterior and to the outer body's solid; an outer field is never evaluated there.

For completeness the inner reach bound 9/10 follows directly from the ellipsoid. For x,y on its wall,

    nu(x).(y-x)=-(y-x)^T A(y-x)/(2g(x))
               >=-(10/9)|y-x|^2/2.

If an interior point at distance d<9/10 had two nearest wall points x,y, the equal-distance identity with that point equal to x-d nu(x) would force

    |y-x|^2 <=d(10/9)|y-x|^2,

which is impossible for x!=y. Exterior nearest-point uniqueness follows from convexity. Hence the normal collar has reach at least 9/10. The principal curvature 10/9 attained at the poles gives the matching upper bound by failure of normal immersion at radius 9/10. The same argument with A2=diag(1/32,1/32,1/36), g_min=1/6, gives outer reach 16/3. Both are preserved by the rigid motion.

One need not use a base normal chart beyond its justified radius. A completely elementary local bound suffices: set t=|tau|<=1/8 and let

    Phi(rho,tau)=2g(rho-tau eta)+(rho nu-tau e1)^T A(rho nu-tau e1).

Then Phi(2t,tau)>0 for t>0, whereas

    Phi(-2t,tau)<=-2g t+4t^2<0.

For |rho|<=2t,

    partial_rho Phi>=2(g-(4/9)(2t+t))>=7/15>0.

There is a unique smooth root between -2t and 2t at every base point. These roots lie inside the injective normal collar because 2t<=1/4<9/10. Conversely every translated wall point is within distance t of the original wall; its unique base foot gives such a root. Thus this is the entire translated wall, and its graph height in fact has absolute value<=t. This proves the local graph used for the acceleration calculation while preserving the larger rigid-geometry interval |tau|<=1.

An explicit smooth ambient realization can also be fixed without touching D2. Let b0(t)=exp(-1/t) for t>0 and 0 otherwise, and

    chi(r)=b0(5-r)/(b0(5-r)+b0(r-4)),
    V(y)=chi(|y|) e1.

This is identically e1 on |y|<=4 and zero on |y|>=5. It is smooth at the origin because it is constant near zero. The swept inner body lies in radius 7/2, so its flow is EXACTLY translation for |tau|<=1; D2's wall is outside radius 4 sqrt(2)>5, so its wall is fixed. Support is inside radius 5, hence also inside the stipulated enclosing radius 10. No bound for an unused generic forward-flow operator is inferred from this construction.

## Scope, dependencies, and reproducibility

This is a geometry and normalization calculation. It supplies no signed Theta, no near-root, no exact match, and no CB/SC uniqueness result. The first unpaid actual-field arrow is the fully enclosed actual coefficient/tail computation for Theta. The geometry proof is independent of any T025 scattering bound; it uses only the explicit J034 axes, elementary quadratic calculus, Cauchy's formula and the displayed norm convention.

Run exact_geometry_check.ps1 in this directory to reproduce the integer constants and rational inequality checks. Its saved return is exact_geometry_check.return.json. That script is a tiny arithmetic check, not a physical scattering computation or a numerical proof of the entire stage.
