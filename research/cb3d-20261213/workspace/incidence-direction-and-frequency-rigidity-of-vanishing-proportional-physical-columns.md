# Direction and frequency restrictions for shrinking families of proportional physical columns

## Statement

Let \(\bar D_{j+1}\Subset D_j\) be a strictly decreasing sequence of original smooth three-dimensional CB bodies of arbitrary topology. At some prescribed experiment \((k,d)\), assume that their complete far fields for the unit traveling plane are \(\gamma_j F\) with fixed \(F\ne0\) and \(0\ne\gamma_j\to0\). Set \(K=\bigcap_j\bar D_j\). The facts about its polar core used below are the independently verified vanishing-projective-chains-rectifiable-polar-core-exclusion.md, native 20261130T080614Z_151121fae686, reference 515.

1. The normalized Newtonian equilibrium measures of these solids converge weakly to a unique probability \(\mu\). The datum \(F/F(d)\), \(k\), and \(d\) determine \(\mu\) among all compactly supported measures representing that plane-modulated column on compact sets of zero two-dimensional Hausdorff measure. Its support is precisely \(K\).
2. Every real analytic function on \(\mathbb R^3\) vanishing on \(K\) vanishes on \(K+\mathbb R d\). The affine span of \(K\) is a plane containing the direction \(d\), or all of \(\mathbb R^3\). The normalized measured intensity has its unique maximum at \(d\), and
\[
 1-|F(\theta)/F(d)|^2\ \ge c|\theta-d|^4\qquad(\theta\in S^2)
 \tag{1}
\]
for some \(c>0\). In the full-dimensional case the exponent can be replaced by two. In the planar case the maximum has a quadratic decrease in the tangent direction contained in that plane and an exactly quartic decrease along the great circle tangent to its normal. In particular a nonforward intensity maximum, a tie, or a forward great-circle contact flatter than quartic precludes such a construction.
3. Allow another positive frequency \(k'\), another unit incidence \(e\), another nonzero pattern, and any infinite subsequence of the same solids. If at that experiment the exact columns on this subsequence are nonzero multiples of that fixed pattern with multipliers tending to zero, then \(e=d\) or \(e=-d\). At a given frequency at most **one** of these orientations is possible, including when the two proposed subsequences are disjoint. All possible positive frequencies form a discrete set with at most \(C(1+R)\) members below \(R\). The same restrictions apply to other decreasing families with the same limiting normalized equilibrium measure. These are conclusions about the failure mechanism involving vanishing multiples. An isolated equality at the original nonzero datum does not give such a family.

## Proof

For each equilibrium measure \(\lambda_j\) let \(\eta_j=\lambda_j(\mathbb R^3)\). The cited polar-core proof shows that \(K\) is compact, connected, Newton-polar, of Hausdorff dimension at most one, and that every weak limit \(\mu\) of \(\lambda_j/\eta_j\) is an atomless probability of full support \(K\) satisfying, for every \(x\in K\),
\[
 \int |x-y|^{-1}d\mu(y)=\infty,\quad
 \int \frac{|\pi_d(x-y)|^2}{|x-y|^3}\,d\mu(y)<\infty,\qquad
 F(\theta)/F(d)=\int e^{ik(d-\theta)\cdot y}\,d\mu(y).
 \tag{2}
\]
Here \(\pi_d\) is projection onto \(d^\perp\); the diagonal is null. The same proof gives on every \(x\in K\)
\[
 I_{k,d}(x):=\int\frac{\sin(k(|x-y|-d\cdot(x-y)))}{4\pi|x-y|}\,d\mu(y)
 =C_{k,d}:=\frac{k}{16\pi^2}\int_{S^2}
       \left|\int e^{ik(d-\theta)\cdot y}\,d\mu(y)\right|^2d\theta>0.
 \tag{3}
\]
Indeed the normalized modulated potential is constant on each true wall, its imaginary value is fixed by the lossless optical theorem, and its bounded imaginary kernel is continuous after integration against an atomless measure. The expansion by normalized equilibrium measures and the two potential estimates in (2) use the actual true Dirichlet problems, not merely Fourier positivity.

For uniqueness take two proposed measures in the stated thin class and subtract their modulated sources. The union of their two compact carriers has zero \(\mathcal H^2\), hence its complement is path connected. For two exterior points, radial projection of the compact set from either has area zero, so an intermediate point outside the two exceptional cones joins them by two segments. Rellich and unique continuation annihilate the outgoing difference in this complement. The free potentials of finite measures are locally integrable by integration of \(1/|x-y|\) in \(x\). Since the carriers have zero volume the difference vanishes as a distribution on all of \(\mathbb R^3\). Applying the Helmholtz operator recovers equality of the modulated sources and then of the measures. Every subsequential equilibrium limit is therefore the same, proving full weak convergence and intrinsic recovery. The underlying unmodulated measure can equivalently be recovered from its unique thin outgoing source by multiplying by \(e^{-ikd\cdot y}\) in this normalization.

At each \(x\in K\), (2) supplies distinct \(y_l\in K\) tending to \(x\) with \((y_l-x)/|y_l-x|\to d\) or \(-d\) after subselection. Indeed if a punctured neighborhood avoided both narrow cones, its contribution to the Newtonian potential would be bounded by a multiple of its finite transverse integral. For every differentiable function vanishing on \(K\) this gives \(\partial_d f(x)=0\). Iterate for an analytic \(f\) at every point of \(K\); all longitudinal derivatives vanish there. Restriction to each full straight line is real analytic, proving the cylinder assertion. The vector space \(L=\operatorname{span}(K-K)\) contains \(d\) by the same secants. It cannot be a line: on the corresponding longitudinal line the integrand in (3) is identically zero at a downstream endpoint, contrary to \(C_{k,d}>0\).

The modulus of the characteristic function of a probability is at most one. Equality at \(\theta\) requires the phase \(e^{ik(d-\theta)\cdot y}\) to be constant on the entire support. Connectedness of \(K\) makes \((d-\theta)\cdot y\) constant there. Since \(d\in L\), this forces \((d-\theta)\cdot d=0\), or \(\theta=d\). Write \(Q\) for the covariance matrix of \(\mu\); its kernel is \(L^\perp\) since the support is full. Exactly
\[
 1-|F(\theta)/F(d)|^2
 =\iint [1-\cos(k(d-\theta)\cdot(x-y))]\,d\mu(x)d\mu(y).
\]
Near \(d\) this is bounded below by a positive constant times \(|\operatorname{proj}_{L}(\theta-d)|^2\), by the quadratic cosine bound and compactness of \(K\). The latter squared norm is at least \(|d\cdot(\theta-d)|^2=|\theta-d|^4/4\). Away from \(d\) use strictness and compactness. For \(L=\mathbb R^3\) the same estimate is quadratic. In the planar case, along \(\theta(t)=d\cos t+n\sin t\), \(n\perp L\), the phase differences have only the component \(k(1-\cos t)d\cdot(x-y)\). The leading term is \(k^2\operatorname{Var}_\mu(d\cdot x)t^4/4>0\). For a tangent in \(L\cap d^\perp\) the second-order coefficient is the strictly positive directional variance times \(k^2\).

Now apply (2) and (3) to any new vanishing subsequence. It has the same limit measure by weak convergence. If \(e\ne\pm d\), the sum of the two transverse integrands is bounded below by \((1-|d\cdot e|)/|x-y|\), by the least eigenvalue of \(\pi_d+\pi_e\), contradicting (2). For opposite orientations at the same frequency \(\kappa\), the sum of their two functions in (3) is
\[
 A(x)=\int\frac{\sin(\kappa|x-y|)\cos(\kappa d\cdot(x-y))}
                    {2\pi|x-y|}\,d\mu(y).
\]
The sine quotient is an entire power series in the complex bilinear squared distance, giving a real analytic function throughout space. On \(K\), \(A=C_{\kappa,d}+C_{\kappa,-d}>0\) even for disjoint subsequences. The cylinder assertion propagates this same constant along a complete real line. But \(A(x)=O(1/|x|)\) at real infinity, a contradiction.

For either remaining orientation \(e=\pm d\), select \(x_e\in K\) maximizing \(e\cdot x\). For complex \(z\) let
\[
 E_e(z)=\int\frac{\sin(z(r-a))}{4\pi r}\,d\mu(y)
 -\frac{z}{16\pi^2}\int_{S^2}\iint
     e^{iz(e-\theta)\cdot(y-y')}\,d\mu(y)d\mu(y')d\theta,\quad
 r=|x_e-y|,\quad a=e\cdot(x_e-y).
\]
The first integrand at \(y=x_e\) may be set to zero. Atomlessness and \(0\le r-a\le 2r\) imply that \(E_e(z)/z\) extends to an entire function bounded by \(C_0 e^{2\,\mathrm{diam}(K)|z|}\). The bound follows from the integral formula for \(\sin w/w\) and dominated convergence on compact complex disks. On the real axis every admissible positive \(\kappa\) is a zero by (3). At zero
\[
 E'_e(0)=-\frac{1}{4\pi}\int\frac{e\cdot(x_e-y)}{|x_e-y|}\,d\mu(y)<0 .
\]
Here \(L\) contains \(e\), so \(K\) has positive width in that direction and a relatively open set of positive measure has strictly lower height. Jensen's formula applied to \(E_e(z)/z\) on disks of radius \(2R\) gives \(O(1+R)\) zeros in \(|z|\le R\), with multiplicity, and no accumulation at zero. Taking the union for the two signs proves the frequency assertion.
