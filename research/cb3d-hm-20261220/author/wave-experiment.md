# Testing a single pure plane, both measured components and an entire reflected face

All numerical statements here are **floating exploratory**. The full-domain exclusion of this example comes separately from wave-body.md and rim-wave.md. The scripts are whole_wave.py, wave_check.py and wave_control.py with wave_result.jsonl. Run the last script using the documented NumPy and SciPy environment. There is no rigorous discretization bound in this folder.

Use the smooth signed sphere of (W5) with $K=8$. The incident amplitude is one. All coordinates, pressure derivatives and far amplitudes in this run are in these computational units. To pass to wave number one multiply the lengths and FF4 amplitudes by eight and divide all pressure derivatives by eight. Use polar variables $y=r\sin\phi,z=r\cos\phi$. The outward vector area per $dt\,d\phi$ is $(t,yX_t,zX_t-tX_z)$ by direct differentiation. The partial derivatives at fixed $t,z$ were obtained by centered finite differences as specified in whole_wave.py. At fixed signed sphere coordinates the shape parameters enter $X$ linearly through the 66 real columns of wave-body.md, so the normal speed of a combination $H$ is $h=\nu_x H$.

## 1. Direct solve and errors

Use outgoing fundamental solutions with their $J$ images, kernel $e^{iKr}/r$ with $1/(4\pi)$ absorbed. The sources are a contraction by $.79$ around $(.42,0,0)$ of sampled wall points. The data are the exact incident traces with negative sign. Gauss–Legendre in $t$ and a midpoint rule in $0<\phi<\pi$ represent the complete surface by symmetry. For $n$ source latitudes a circle has $\max(1,\operatorname{round}(m\sqrt{1-t^2}))$ representatives. The fit grid uses $2n$ by $2m$ with true area weights. Solve by QR, with the SVD safeguard in solve if the diagonal ratio exceeds $10^6$. The ratio is only a diagonal diagnostic. Source clearances recorded are horizontal fiber differences, not shortest Euclidean distances. Source containment was checked numerically. The independent check grid has about $1.9n$ latitudes divided at $-.85,-.4,0,.75$ and $2m$ angular nodes shifted by $.09$ of a step. These give the test errors and normal pressures.

The direct observables are $L$ the real part of $\partial_x U$ ($\eta=1$), $G$ that full derivative on the plane, $R=U(MX)$ at the whole exposed face $t>-C$, $Q=\Im(\bar q R)/|q|$ there (sample division floored at $10^{-15}$), and $T$ the FF4 difference. These letters in this note are **scores**, distinct from the room operators. All use RMS, with current area on the face, equal weights at the plane's 32 geometric radii from $a+.025$ to $2.25$ and 28 angular midpoints, and normalized surface area on 32 by 24 spherical nodes. $G$ is evaluated in the unbounded branch, never on the hidden disk. The optical check is $\Im F(e_3)-K\operatorname{mean}|F|^2/(4\pi)$.

|$(n,m)$|independent wall RMS|max wall error|pressure RMS|$L$|$R$|FF4 difference|absolute optical defect|
|---|---:|---:|---:|---:|---:|---:|---:|
|24,18|.01489|.12697|6.717|1.11046|1.07275|10.4702|.0143|
|36,26|.00344|.03167|6.689|1.11395|1.07252|10.4733|.000792|
|46,33|.00107|.01200|6.683|1.11412|1.07243|10.4735|.0000715|

A discarded pilot used the same number of azimuths at every source latitude, a coarse split fit grid and no aggressive suppression of unstable directions. It gave large wall errors even when the optical discrepancy was small. For the first example use wave_pilot.py. This is why testing a fresh wall grid matters.

## 2. Full affine cross-test

Use the numerical pressure approximation from the direct solve above. On the same geometry solve 66 outgoing Dirichlet problems with values $-\nu_x H_j q$, with no additional incident field. On the independent check nodes the update rows are
$$
 \delta L=\Re\partial_x V,\quad \delta G=\partial_x V,\quad
 \delta R=V(MX)+\nu_x H q,\quad
 \delta Q=\Im(\bar q\,\delta R)/|q|,\quad
 \delta T=F_V-F_V\circ M.
$$
Thus the trace term in (10) does not enter $\delta Q$ except for rounding. The real shape column enters both $V$ and the local trace. $R$ here tests the fixed-wall affine equation. A re-solve on the moved surface is a different test.

For each fit target whiten columns by unweighted sample RMS of $H$ on the check sphere, stack the real and imaginary rows with square root weights, and apply an SVD. The raw log gives singular values, the corresponding signed left data, and the residual norm via the scored step. For regularizer $\rho$ the multiplier is $\sigma/(\sigma^2+\rho^2)$. The vector in a step entry gives $L,G,R,Q,T$, the independent shape Dirichlet error RMS, $H$ wall RMS and maximum modulus, minimum sampled star product of the moved wall relative to $(.42,0,0)$, then maximum absolute component of the sampled change of normal.

|target, unregularized at 46,33|$L$|$R$|$Q$|$T$|max $\lvert H\rvert$|
|---|---:|---:|---:|---:|---:|
|initial|1.114|1.072|.848|10.474|0|
|$L$|.086|30.37|2.13|271|42.3|
|$R$|.878|.802|.749|6.71|6.99|
|$Q$|310|22142|.142|197119|25534|

None of those full steps was used as a new physical shape. With $\rho=4$ damp the proposed step by the lesser of one, $.025/\max |H|$ and $.15$ divided by the maximum absolute component change in normals measured for the proposed step. This last prescription is only a trial step rule. At 46,33 the respective factors were $.03574,.05633,.04547$. The smallest sampled star products after damping exceeded $.16$. Fresh nonlinear solves gave $(L,R,T)$ respectively $(1.090,1.070,10.441)$, $(1.099,1.069,10.399)$ and $(1.103,1.070,10.445)$, with fresh wall errors below $.0025$ RMS. The scores on the face use the moved points in these three solves. No uniform remainder estimate on a shape ball follows.

In particular there is no paid iteration. Real projected fitting misses the remote phase and whole-field restrictions, the wall residual of a large shape step matters, and neither tails beyond the 66 real columns nor discretization tails are certified by the fit. The mathematical obstruction at this center survives actual small steps by §2 of wave-body.md.
