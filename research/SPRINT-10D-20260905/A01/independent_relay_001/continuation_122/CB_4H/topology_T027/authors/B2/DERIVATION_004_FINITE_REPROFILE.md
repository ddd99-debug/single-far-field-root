# B2-SHELL/v2: substantial finite reprofile of the same chamber/two-tunnel device

AUTHOR CONSTRUCTION ATTEMPT. This is neither a matching pair nor a near-root. It replaces the actual profiles of B1-SHELL/v1 for the finite feedback attempt; all v1 files remain frozen. Original coefficient-one p, k,d and all complete walls are retained. Fixed normalized Sigma remains radius 10.

## Exact geometry

Use the same normalized coordinates y=k O^T x, O e3=d, and p=exp(i z). Write s=|z|. Let theta be B1's explicitly defined smooth step. Put

    A=17/8, B=17 sqrt(33)/128,
    Z=11/2-B, L=Z-B/4, delta=4.

Here 3/4<B<1, 9/2<Z<19/4, and L>4. Define

    alpha(s)=(1/8) exp(-s^2)                         (0<=s<=4),
    alpha(s)=(1/8) exp(-s^2)[1-theta((s-4)/(L-4))]   (4<=s<=L),
    alpha(s)=0                                     (s>=L).

For L<=s<11/2 set h_e(s)=A sqrt(1-((s-Z)/B)^2). Define

    h(s)=A                                             (0<=s<=L),
    h(s)=(1-theta((s-L)/(Z-L)))A
          +theta((s-L)/(Z-L))h_e(s)                    (L<=s<=Z),
    h(s)=h_e(s)                                        (Z<=s<11/2),
    m(s)=21/8+alpha(s), b(s)=m(s)-h(s), c(s)=m(s)+h(s),
    D_j={|z|<11/2, b(|z|)+4(j-1)<rho<c(|z|)+4(j-1)}.

These are a complete finite chamber/two-tunnel solid-torus pair, with inner chamber, both smoothly tapered bores, whole outer material, both transition regions and both ellipsoidal mouth roundings. Compared with v1, radial separation increases from 1/2 to 4; the long material thickness increases to 17/4; the bores, outer walls, lips and caps all change. Nothing is an attachment at vanishing thickness. It is not a bare enlargement of an unchanged spectral block: the actual whole source problems below change.

For 0<s<4 the bore radius is 1/2+exp(-s^2)/8, strictly decreasing; the second is that radius plus 4. Thus no pair of constant-radius cylindrical zero walls survives on any open axial interval there. The central bulge and two bores remain the same topological device. The caps change from circles to the specified ellipses; the old pi/3 circular-cap geometry is absent.

## Smoothness, topology, own fluid and common fluid

The meridional domain is a smooth disk. At each tip s=11/2 its boundary is exactly the ellipse ((rho-21/8)/A)^2+((s-Z)/B)^2=1 (translated radially by 4 for j=2). The square root is only a graph-coordinate singularity of this regular ellipse. All other seams use flat smooth steps; the even extension at z=0 is smooth because alpha=exp(-z^2)/8 there. Its inner radius is at least 1/2. Rotation gives int(D^2)xS^1. Each material is connected with one connected torus boundary and positive smooth collar width. Each own exterior is connected: its bore reaches the axis, then infinity; outside its outer radius one escapes radially, and these routes meet beyond the tips.

The profiles obey c-b>4 for s<=Z, because on [L,Z], h_e>=A sqrt(15)/4>2 (squared: 4335/1024>4). For s>Z the only crossings of the two distinct material boundaries solve 2h=4. They are the two rings

    rho=37/8,
    z=+/-[Z+B sqrt(33)/17].

Below the upper crossing and above the lower one, the two material radial intervals overlap. The common fluid consists of the bore and the outside; both reach infinity around the ends. Beyond either crossing the additional gap between the intervals opens directly to the nearby tip and infinity. Thus THIS v2 pair has no hidden common-fluid component. No general no-hidden-fluid assertion is imported into further deformations.

At an upper intersection the two meridian normal vectors are proportional to

    (2/A^2, sqrt(1-4/A^2)/B),
    (-2/A^2, sqrt(1-4/A^2)/B).

Our exact B makes their vertical and horizontal component magnitudes equal, so the angle is pi/2. This pays the necessary old C033 rational-angle screen at both rings. It does not establish matching or all higher-jet compatibility. There are no shared open wall patches. At z=0, rho=1 lies in D1 and G2, while rho=8 lies in D2 and G1, proving distinctness and nonnesting.

## Fixed sphere 10 is sufficient

For s<=4, c_2<=71/8 and hence rho^2+z^2< (71/8)^2+16<100. For 4<=s<=L, alpha<=exp(-16)/8<1/128, c_2<35/4+1/128, and s<L<Z<19/4; the sum of these squared bounds is less than 100. On [L,Z], alpha=0 and c_2<=35/4, so the same conclusion follows.

On the upper exact elliptical cap put t=(s-Z)/B in [0,1], q=53/8 and rho<=q+A sqrt(1-t^2). Since sqrt(1-t^2)<=1-t^2/2,

    rho^2+s^2 <= (q+A)^2+Z^2+2ZBt-[A(q+A)-B^2]t^2.

Here q+A=35/4, B^2=9537/16384<3/5 and <19/32, so A(q+A)-B^2>18. Consequently the right side is at most

    (35/4)^2+(19/4)^2 + [(19/4)^2 (3/5)]/18 <100.

The lower cap is identical. All inequalities are rational apart from the already squared B. The unchanged sphere encloses the entire finite candidate.

## Exact analytic defeat of the old first-eigenvalue thin-pocket screen

This is a necessary calibration, not a construction gain. Because common fluid is connected, the old possible discrepancy pockets are the inner and outer rotated lens regions. For |z|<4 they contain respectively the full product domains

    Q_in^test={5/8<rho<9/2, |z|<4},
    Q_out^test={39/8<rho<69/8, |z|<4}.

Indeed 1/2<b<=5/8 and 19/4<c<=39/8, whereas the radial discrepancy intervals are (b,b+4) and (c,c+4); the chosen rectangles lie inside them. At finitely many boundary equalities the open rectangles are still valid subsets.

For a rectangle a<rho<a+w, |z|<4, set

    v(rho,z)=sin(pi(rho-a)/w) sin(pi(z+4)/8),
    u=rho^(-1/2) v,

and extend by zero to its actual pocket. This is a legitimate axisymmetric H01 trial, with no boundary line source asserted. Direct radial integration by parts gives its three-dimensional Rayleigh quotient

    Q[u] = pi^2/w^2+pi^2/64
           - [integral |v|^2/(4rho^2)]/[integral |v|^2]
         < pi^2(1/w^2+1/64).

For the inner width w=31/8 the upper bound is <10(64/961+1/64)<1. For outer width w=15/4 it is <10(16/225+1/64)=1249/1440<1. We used only pi^2<10. Therefore BOTH actual discrepancy pockets have lambda_1<1. This is stronger than merely failing the v1 lower estimate, but does not put eigenvalue 1 anywhere, establish its multiplicity, or provide two actual Cauchy datasets. No old spectral retuning is represented as a source response.

## Real finite relation to the old device and the remaining obligation

Both materials can be obtained from their v1 materials by separate real radial diffeomorphisms preserving z and identity near Sigma. On a collar of the whole old material interval choose rho -> a(s)rho+t_j(s), with

    a=h_new/h_old,
    t_j=m_new+4(j-1)-a[m_old+(j-1)/2].

Near a tip the two halfwidths have the same square-root factor sqrt(11/2-s); their ratio is a positive smooth function of s through the tip. Away from the material this increasing radial map extends smoothly to the axis (fixing it) and to identity near Sigma. One may construct the extension along the interpolation of the two positive meridian intervals, extending its radial velocity in collars; each interval stays bounded away from rho=0 and Sigma and keeps positive relative width. This is an ambient deformation of the SAME device, not a new incident source or a field evaluated in the other solid. No quantitative inverse estimate is inferred from existence of that diffeomorphism.

The first unpaid physical arrow is now on the actual v2 pair: show that its complete, source-generated finite feedback correction cancels its non-diagonal full outer residual, or prove that particular forcing cannot do so. DERIVATION_005 tests the p-preserving finite response and an exact transport proposal on this pair. The geometric and spectral facts here alone supply no matching state.
