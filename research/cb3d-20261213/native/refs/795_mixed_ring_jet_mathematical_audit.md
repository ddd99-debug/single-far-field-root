# A second logarithmic singularity distinguishes a real ring from finite jets at other complex rings

**Independent mathematical audit, 2 December 2026.** In positive-radius meridian coordinates the real ring kernel at \(x=(a,\bar a)\) cannot equal an analytic source germ plus a finite constant-coefficient combination of target jets at \((a,b)\) and \((\bar b,\bar a)\) when \(b\ne\bar a\) and \(a+b\ne0\). This includes every wall tangential jet, even with a ramified characteristic projection, and every finite mixed target derivative. The logarithmic coefficient at the first source characteristic has a further logarithmic singularity at the signed complementary coordinate of the same ring.

## Coordinates, kernels, and the meaning of the germ

Put \(\gamma=r_y+i z_y,\ \delta=r_y-i z_y\) for the source and \(A=r_x+i z_x,\ B=r_x-i z_x\) for a possibly complex target. All dot products and squared distances are bilinear. Write
\[
 C=(A+B)(\gamma+\delta)=4r_xr_y,\qquad
 \Lambda=(\gamma-A)(\delta-B),\qquad m=\Lambda/C.
 \tag{1}
\]
The squared distance between the two azimuths is \(Q=\Lambda+C\sin^2(\phi/2)\). Normalize the cosine kernel as
\[
 K_{A,B}(\gamma,\delta)
 =\sqrt{r_xr_y}\int_0^{2\pi}\frac{\cos(k\sqrt Q)}{\sqrt Q}\,d\phi .
 \tag{2}
\]
The conventional angular average and Green constant multiply every term by the same nonzero constant. For the actual real ring we start with the positive roots. A branch at a complex target means continuation of the angular cycle together with its square-root lift along a finite path, and a locally fixed continuation for nearby target parameters when differentiating. Source germs are holomorphic in the two independent variables \(\gamma,\delta\). The comparison is on a simply connected small sector complement of the characteristic divisors at \((a,\bar a)\). A real identity on an open two-dimensional meridian sector, with a real analytic remainder there extending to its center, gives the same complex germ identity by analytic uniqueness on \(\delta=\bar\gamma\).

Fix \(\Re a>0\) and \(k\ge0\). More generally, let a finite collection of targets \((A_j,B_j)\), \(A_j+B_j\ne0\), satisfy
\[
                     \{A_j,-B_j\}\ne\{a,-\bar a\}. \tag{3}
\]
No finite constant-coefficient combination of finite target derivatives of (2) at those targets, plus a holomorphic source germ at \((a,\bar a)\), equals the physical \(K_{a,\bar a}\). The excluded signed twin \((-\bar a,-a)\) represents the same azimuthal circle at negative signed radius. A fixed target analytic factor and a common nonvanishing source factor, such as those produced by the separate square-root weights, preserve the result by the product rule. The same conclusion holds for the physical outgoing kernel. Indeed \(\sin(k\sqrt Q)/\sqrt Q\) is an entire function of \(Q\). Its integral on the original compact angular circle is entire in the underlying meridian coordinates, with the separate square-root weights holomorphic locally away from the axes.

## 1. The first logarithmic coefficient, including its branch

For the physical determination near a small positive \(m\), (2) equals
\[
       2\int_0^1 \frac{\cos(k\sqrt{C(s^2+m)})}
                    {\sqrt{s^2+m}\sqrt{1-s^2}}\,ds .
\]
Near \(s=0\) put \(p=s+\sqrt{s^2+m}\) and \(v=\sqrt{s^2+m}-s\). Then \(pv=m\) and \(ds/\sqrt{s^2+m}=dp/p\). Apart from the factor two from the two physical sides, the differential becomes
\[
   \Phi(p,v,C)\frac{dp}{p},\qquad
   \Phi(p,v,C)=\frac{\cos\!\left(k\sqrt C\,(p+v)/2\right)}
                     {\sqrt{1-(p-v)^2/4}}.
\]
This function is holomorphic in \(p,v,C\) near \(p=v=0\), using the square root equal to one there. If \(\Phi=\sum h_{ij}(C)p^i v^j\), define \(D=\sum_{j\ge0}h_{jj}(C)m^j\). The off-diagonal part of the differential has the holomorphic primitive \(\sum_{i\ne j}h_{ij}(C)p^iv^j/(i-j)\) on every \(pv=m\). These power series converge normally on smaller bidisks. For a cutoff at fixed small positive \(s\), the upper primitive is holomorphic in \(m,C\). At \(s=0\), \(p=v=\sqrt m\), the off-diagonal primitive is zero by symmetry \(h_{ij}=h_{ji}\). The logarithm at that lower endpoint therefore gives
\[
                  K_{A,B}=-D(m,C)\log m + H,\qquad
              D(m,C)=1-\frac{k^2C+1}{4}\,m+O(m^2) . \tag{4}
\]
Here \(H\) is holomorphic in \(m,C\) locally, including the integral away from the endpoint. The constant term and the coefficient of \(pv\) of \(\Phi\) give the displayed terms.

More generally, every finite transported angular cycle near this smooth collision has the form \(nD\log m+H_n\), with a locally constant signed multiplicity \(n\) under the normalization (2), and \(H_n\) holomorphic. To see this, use signed \(s=\sin(\phi/2)\) in a small disk about the colliding azimuth \(\phi=0\). On the double cover its neighborhood is the annulus \(pv=m\). Outside this disk the moving cycle can be transported through \(m=0\) along finitely many arcs away from the fixed poles at angular parameters \(0,\infty\) in the variable \(e^{i\phi}\). The other colliding value would be \(m=-1\), separated here. Represent the remaining cycle portions inside the annulus by crossings between its two boundary circles and loops around its core. The outer endpoints may be chosen analytically with either \(p\) or \(v\) fixed and nonzero. At an endpoint on the latter side \(\log p=\log m-\log v\). On the former side \(\log p\) is holomorphic in the parameters. The primitive above therefore gives an integer signed sum of \(D\log m\), a holomorphic term, and possible \(2\pi i\) multiples of \(D\), also holomorphic. The crossing count stays constant on a parameter neighborhood. A change in the separate square-root normalization can change the overall sign. This description includes branches with zero logarithmic coefficient.

For the real target the physical coefficient in (4) is nonzero on both transverse divisors. In particular \(\log m=\log(\gamma-a)+\log(\delta-\bar a)-\log C\) locally on a product of sectors. For \((a,b)\) only \(\log(\gamma-a)\) occurs near that same source when \(b\ne\bar a\). For \((\bar b,\bar a)\) only \(\log(\delta-\bar a)\) occurs there.

## 2. Direct check of the proposed tangential-jet argument

Suppose a regular wall parameter at \((a,b)\) is \(t\mapsto(A(t),B(t))\) with \(A'(0)\ne0\). On any branch with nonzero multiplicity, its \(j\)-th target derivative for \(j\ge1\) has a pole of exact order \(j\) in \(\gamma-a\), at each fixed generic \(\delta\) near \(\bar a\). Its leading coefficient is \(-n(j-1)! A'(0)^j\), since \(D=1\) at \(\gamma=a\). Logarithms times holomorphic functions and lower poles do not affect this coefficient. At the conjugate point the corresponding pole is in \(\delta-\bar a\) if that projection derivative is nonzero. For one target per divisor, comparison first at generic \(\delta\) and then at generic \(\gamma\) eliminates the highest jet and all remaining positive orders by descent. Branches with zero multiplicity contribute holomorphic terms. Ramification can remove the predicted highest pole. In particular a pure \(B\)-derivative at fixed \(A=a\) differentiates the coefficient of \(\log(\gamma-a)\) and introduces no pole there.

After zero-order normalization, monodromy about \(\gamma=a\) would identify the two coefficients \(-D\). With the above normalization their source \(\gamma\)-derivatives at \((a,\bar a)\), outer minus inner, differ by
\[
 -\frac{b-\bar a}{4}
     \left(k^2+\frac{1}{(a+\bar a)(a+b)}\right)
 =-\frac14\int_{\bar a}^{b}\left(k^2+(a+s)^{-2}\right)\,ds. \tag{5}
\]
It follows directly from (4) and (1), since the derivative for the inner coefficient is zero. When \(\Re(a+b)>0\), the reciprocal in parentheses has positive real part and the result is nonzero. The primitive of the integrand is \(k^2s-(a+s)^{-1}\), so any path avoiding the pole gives the same difference. This confirms the one-jet test under the stated projection condition.

## 3. A second singularity excludes all finite target jets

The diagonal coefficient in (4) has an explicit continuation. Substitute \(p=\sqrt m\,e^{i\theta}\), \(v=\sqrt m\,e^{-i\theta}\) in \(\Phi\) and take its zeroth Fourier coefficient. The result, with \(\Lambda=Cm\), is
\[
 \begin{split}
 D(m,C)
   &=\frac2\pi\int_0^{\pi/2}
       \frac{\cos(k\sqrt\Lambda\cos\theta)}
            {\sqrt{1+m\sin^2\theta}}\,d\theta\\
   &=\frac1\pi\int_0^1
       \frac{\cos(k\sqrt{\Lambda(1-u)})}
            {\sqrt{u(1-u)(1+mu)}}\,du. \tag{6}
 \end{split}
\]
For independent \(\Lambda\in\mathbb C\) and \(m\in\Omega=\mathbb C\setminus(-\infty,-1]\), this determines a holomorphic function using the principal denominator. The cosine numerator is entire in \(\Lambda(1-u)\). Along \(m=-1+\eta\) with \(\eta\downarrow0\) and bounded \(\Lambda\), it has the expansion
\[
                    D=-\pi^{-1}\log\eta+O(1). \tag{7}
\]
Indeed near \(u=1\) put \(t=1-u\). The numerator divided by \(\sqrt{1-t}\) is \(1+O(t)\) uniformly for bounded \(\Lambda\). The remaining singular weight is \([t(\eta+(1-\eta)t)]^{-1/2}\). Integrating its leading term to any fixed small positive cutoff gives \(-\log\eta+O(1)\), as follows from the elementary \(\operatorname{arsinh}\) primitive. The \(O(t)\) correction and the rest of the interval are bounded.

Every germ (6) also continues along paths in \(m\in\mathbb C\setminus\{0,-1\}\) with finite \(\Lambda\), on a potentially different branch. Represent twice the segment integral in (6) by its closed lift on the double cover of the \(u\)-sphere branched at \(0,1,-1/m,\infty\). The integrand is a holomorphic differential near the finite simple ramification points in their square-root coordinates. A compact representative can be displaced away from those points and from infinity. Transport the contour and its square-root lift by small successive isotopies moving \(-1/m\) and avoiding the other three distinct points. Near each parameter on a compact path the contour can be kept fixed with positive clearance. Its integral is holomorphic in \(m,\Lambda\) locally, also for nearby initial target coordinates. Thus finite target derivatives commute with continuation and are holomorphic at any endpoint with \(m\ne0,-1,\infty\) and \(\Lambda\) finite. Holomorphy of the physical determination of (6) at \(m=0\) follows separately from its convergent power series.

Suppose a representation contrary to (3) exists. Choose a constant \(\delta_0\) in the initial source bidisk, as close to \(\bar a\) as necessary, but different from \(\bar a,-a\) and all \(B_j,-A_j\). Around a small loop \(\gamma=a\) at this fixed \(\delta_0\), the analytic source remainder has no monodromy. For a target with \(a\notin\{A_j,-B_j\}\), its source Green angular period and its nearby target derivatives also have no monodromy around this small loop. The squared-distance discriminants are away from zero there. For a target with \(a=-B_j\), replace its signed representation by \((A_j',B_j')=(-B_j,-A_j)\). This changes \(r_x\) to \(-r_x\) and leaves \(z_x\) unchanged. Shifting the angular variable by \(\pi\) restores exactly the old \(Q\). In (2) the separate target normalization changes by a fixed nonzero square-root factor. This signed change is invertible and converts every finite target jet to a finite jet of the new representation.

All contributing targets now have \(A_j=a\) and \(B_j\ne\bar a\). Taking the monodromy of (4) around \(\gamma=a\) removes the analytic terms and all poles from target differentiation. For any target derivative of fixed finite order, its monodromy divided by \(2\pi i\) is \(n_j\) times the same target derivative of \(D\), since derivatives of \(\log(\gamma-A_j)\) of positive order are single-valued meromorphic. The real candidate has the nonzero physical factor \(-1\). Thus the alleged identity forces a germ identity
\[
 D_{a,\bar a}(\gamma,\delta_0)
     =\sum_{j,\nu} c_{j,\nu}\,
       \left.\partial_{A,B}^{\nu}
           D_{A,B}(\gamma,\delta_0)\right|_{A=a,\ B=B_j}. \tag{8}
\]
Signs and constant multiplicities have been absorbed into the coefficients. The indicated \(D_{A,B}\) is (6) with (1). All terms near \(\gamma=a\) use its convergent determination at \(m=0\). Fixed target tangential jets are included by the chain rule.

The elementary factorization
\[
 1+m_{A,B}(\gamma,\delta_0)
       =\frac{(\gamma+B)(\delta_0+A)}
              {(A+B)(\gamma+\delta_0)} \tag{9}
\]
distinguishes the target labels. For the left side of (8), \(\gamma\mapsto m_{a,\bar a}(\gamma,\delta_0)\) is a nonconstant Möbius transformation sending \(a\) to \(0\) and \(-\bar a\) to \(-1\). The choice \(\delta_0\ne\bar a,-a\) is essential for these facts. Start just off \(a\) in the initial bidisk and continue to \(\gamma=-\bar a\), arranging that \(m_{a,\bar a}\in\Omega\) until the endpoint and equals \(-1+\eta\) on its final segment, \(\eta>0\). This is possible in the slit \(m_{a,\bar a}\)-plane while avoiding its finitely many points corresponding to \(\gamma=\infty,-\delta_0,a,-B_j\), since none of the unwanted points equals the terminal \(\gamma=-\bar a\). The initial \(\gamma=a\) itself is handled by the local power series. The left-hand side remains the canonical (6) throughout the path. At its terminal point \(\Lambda=(\gamma-a)(\delta_0-\bar a)\) is finite and hence (7) diverges.

Every term on the right of (8) continues along the same path and is holomorphic through the terminal point. In fact (9) puts \(m_{a,B_j}=-1\) only at \(\gamma=-B_j\), while its zero and its pole are \(a\) and \(-\delta_0\), respectively. All three avoid the terminal point by construction. For every noninitial compact portion of the path, the separation persists uniformly under small changes of target parameters, which justifies the finite target derivatives there. An analytic continuation identity cannot have a divergent left side and a holomorphic right side. This proves (3), including \(k=0\).

## Scope for the physical inverse problem

The result distinguishes the two-variable source germs of ring waves. It remains valid if the actual outgoing kernels replace their cosine parts or if target-dependent regular Green corrections are holomorphic in the source at the tested real ring with all the finite target derivatives in use. Such regularity for the proposed corrections must be established in the application.

The coefficients of the finite jet combination are constants in the source variables. Allowing arbitrary holomorphic source multipliers changes the statement. For the canonical nonzero branches at \((a,b)\) and \((\bar b,\bar a)\), write their logarithmic coefficients as \(L_+,L_-\) and the inner coefficient as \(L_0\), each a holomorphic unit at the source base point. Then
\[
              K_{a,\bar a}
       -\frac{L_0}{L_+}K_{a,b}
       -\frac{L_0}{L_-}K_{\bar b,\bar a}
\]
is itself a holomorphic source germ, by cancellation of the two independent logarithms in (4). Likewise a relation known only on a one-real-dimensional source meridian curve cannot in general be promoted to the two-source-variable germ used in (8). The real open source sector and the allowed target continuation are genuine hypotheses. The local kernel result by itself supplies no exterior-to-interior propagation from single-plane scattering data. [Physical angular continuation in a genuine rotational collar](./audit-20261202-axial-natural-boundary-meridian-continuation.md)

Status: AUDIT_FINDING_ONLY / NOT_LEAN_FORMALIZED.
