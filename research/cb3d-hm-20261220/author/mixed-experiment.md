# Real plane through the mixed graph, including a nonlinear re-solve

This is a floating-point search on the necessary trace (O4), not a check of (8) on an obstacle or an enclosure of any continuum coefficient. The direct step for this search is the true incident mixed problem which includes the positive wall. The unknown incident coefficient is never fitted. In particular, there is no way to infer a solution of (10) from these tests.

## One housing for the central graph

Use disk radius one, $K=5$, $p=\exp(iKz)$, with $z=r\cos\phi$ and $y=r\sin\phi$. This is a physical example at unit frequency by multiplying all lengths by five. The lower graph inside the rim is
$$
 t=1-r^2,\qquad
 f=-t/2+t^2\exp[-(.001/t)^{1/3}](1+.27z).
$$
It has the whole parabolic jet at $r=1$. For a legal completion use the exterior and upper branches of (G) with $b=4/\sqrt{15}$, replacing only this lower disk. Indeed $t\exp[-(.001/t)^{1/3}](1+.27z)$ exceeds $.5$ for $r\le.4$ by the separate lower bounds on its factors and is less than $.5$ for $r\ge.8$. It is strictly decreasing on each ray for $.4\le r<1$ since $2r/(1-r^2)>.27/(1-.27r)$ there. Hence there is one positive closing wall, a negative annulus and a transverse inner circle deformed as a radial graph. For $r\le.8$ we have $v\ge\sqrt{.4}$, so $g>.62$ for small parameters, whereas
$$
 f\le t\big[e^{-.1}(1+.27r-r^2)-.5\big]<.43.
$$
For $.8\le r<1$ the negative lower wall has magnitude at most $.18$, while $g>.25$. Thus $g>|f|$ on the entire inner disk. The replacement gives a smooth embedded sphere by the common jets and unchanged fold, with a bounded open interval material and connected own exterior by the same vertical paths. Its hidden gap is the region between the two reflected positive walls. The test uses the **entire** positive part. Independence of the two real parts in each physical field follows by continuation to infinity. No four-dimensional independence in the hidden gap is needed or inferred in this calculation. Analyticity within the open disk, the rim jets and the explicit angular variation exclude any continuous rigid symmetry on any open patch by the polynomial argument of geometry.md. The displayed choice of **completion** would already fail on the opposite cap by (D), since $f\ge-.18$ outside $.8$ and $f\ge-.32$ on $.4\le r\le.8$. In applying (D) choose the separating support and patch thresholds below the back pole, adjusting them as necessary. The probe concerns *all* other completions of the same inner disk as well, independent of that obstruction.

## Pullback, incident load and variations

See checks/hm/run_probes.py and its local imports. The central trial space consists of cosines of orders zero through $M$ in azimuth, normalized in $L^2(0,2\pi)$ and conforming degree $P$ tensor polynomials in three curvilinear meridional blocks with endpoint nodes. The square sends $(r,s)$ to $(r,x)$ with $x=-s+(1-s)f$, $0\le r,s\le1$. Two sectors connect the square to the negative hemisphere $R=1.8$ by straight rays. In either sector let $a\in[0,1]$ be the ratio of smaller to larger meridional coordinate in $(r,-x)$ and $b'\in[0,1]$ the affine parameter from the larger coordinate one to $R/\sqrt{1+a^2}$. Neighboring traces use the same interpolation, including on the two fixed sides of the square. All positive orders vanish on the axis. Use $P+3$ Gauss points per variable and the equally spaced angular midpoint rule indicated in the code.

For example use $d_0=.44 b,d_1=.50 b$ before the dilation by five. The parabola in (D3) after subtracting $t$ is at least $35\tau/16-1/(4\tau)>.64$.

The DtN condition uses even harmonics $l=m,m+2,\dots,m+4P+6$. The projected load from $(\partial_R-\Lambda^+)p$ has coefficient
$$
 2\pi i^l\,Y^{\rm half}_{lm}(0,d')\,\frac{-i}{K h_l^{(1)}(KR)}
$$
with area included by the plane expansion and spherical Wronskian. Hemisphere harmonics have angular norm one there. The omitted incident tail in squared full-sphere angular norm is at most
$$
 4\pi\sum_{l>M}(2l+1)\left((KR)^l/(2l+1)!!\right)^2
$$
since omitted orders have $l>M$ and the bound for $j_l$ follows by integrating $e^{iKRt}(1-t^2)^l$ on $[-1,1]$ normalized to its leading term. There is no bound here for discrete propagation of that truncation, quadrature, the neglected DtN tail, or the whole defect in (O4).

Measure the first free nodal value at $r=1+\epsilon_P$ divided by $\epsilon_P^{2/3}$ separately in every angular mode. This is a proxy for the lowest corner coefficient. The real velocity columns
$$
 t^2 e^{-(.001/t)^{1/3}} r^n P_j^{(4,n)}(2r^2-1)\cos(n\phi)
$$
use Jacobi polynomials and preserve the rim jets. With discrete matrix $A$ and load $F$, the derivative is $-A^{-1}(DA)A^{-1}F$. A first check failed when the tridiagonal part for the *center* was applied also to perturbed heights. The saved solver reassembles those bands. Centered differences in columns 0, 11 and 47 with step $10^{-5}$ then gave absolute norm errors below $9\cdot10^{-10}$ for $P=7,M=8$.

## Stop result

At $P=7,10,13$ and $M=8$ norms are $7.50,7.69,7.76$ with relative algebraic residuals below $3\cdot10^{-14}$. Each 18-real-row system had numerical full row rank using $0\le n\le11,0\le j\le4$. Minimum quadrature $L^2$ linear corrections had norms $1.055,.817,.670$. Sampled heights drop below $-1$ and extra crossings appear. With $P=10$ and a quarter step, re-solving at $M=14$ sends the initially uncharged orders 9–14 from .144 to .413 while the first nine decrease from 7.69 to 5.86.

A second search uses the metric $\|h\|^2+\|\nabla h\|^2/49$, now $P=M=8,\,0\le n\le10,\,0\le j\le5$. A damped real least-squares step and a fresh solve enforce the **sampled** constraints of shape_budget.py. With the extra slope restrictions the search stalls after five updates at 6.93. Dropping both extra lower bounds on transversality and retaining one crossing on each sampled ray gives 5.72 after twelve updates, with 5.41 on a recheck at $P=12,M=13$. Neither run gives a geometric certificate for the updated surfaces. There is no test of the higher nonintegral edge terms or the global second zero cap hidden in these numbers.

The separate file auxiliary.jsonl tests only a determinant ratio in a radial auxiliary operator. A $59$ by $26$ mesh at $P=6$ in $K\in[2,15],H\in[.501,2.4]$ detected no cell winding for $m=0,1,2$ and $f=-t/2+Ht^2$. Coarse pencil trials motivated using the actual coupled incident load above. No exclusion follows from determinant samples. All procedures here are exploratory doubles. They carry no theorem.
