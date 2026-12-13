# The second real response required at every terminal port of an exact single-plane match

## Statement

Let \(\bar C\subset D\) be smooth strictly nested original sound-soft obstacles, \(W=D\setminus\bar C\), \(E=\ker(-\Delta^D_W-k^2)\) over the reals, \(Bv=\partial_{\nu_D}v\), and \(q=\partial_{\nu_D}U_D[e^{ikd\cdot x}]\). For nonempty relatively open wall patches \(K,G\) define
\[
 \sigma_K=\inf_{\|v\|_{L^2(W)}=1,\ v\in E}\|Bv\|_{L^2(K)},\qquad
 Q_G(a,b)=a\Re q|_G+b\Im q|_G .
\]
Assume \(\dim E\ge2\). Let \(b_2(G)\) be the second singular value of the real operator \(B_G:E\to L^2(G)\) and \(p_2(G)\) that of \(Q_G:\mathbb R^2\to L^2(G)\). Then \(\sigma_K,p_2(G)>0\). Exact equality of the complete columns requires
\[
                 b_2(G)\ge
                    \frac{\sigma_K\,p_2(G)}{\|q\|_{L^2(K)}}           \tag{1}
\]
on *every* open terminal patch, even when the distributed terminals cover the entire region under study. For disjoint \(G,K\), put \(b=b_2(G)/\sigma_K\); the complete residual satisfies
\[
  \operatorname{dist}_{L^2(\partial D;\mathbb C)}(q,B(E_{\mathbb C}))
       \ge\frac{\big[p_2(G)-b\,\|q\|_{L^2(K)}\big]_+}{\sqrt{1+b^2}} . \tag{2}
\]
On any sufficiently small fixed regular wall disk on which \(|q|\) and \(|\nabla_\Gamma\arg q|\) are bounded below, each smaller concentric disk of radius \(r\) has \(p_2(G_r)\asymp r^2\). Such regular disks exist in every nonempty open wall patch.

There is also a geometric bound independent of how the upstream rooms and channels are mixed. Suppose one terminal branch of the actual comparison chamber consists of a straight circular cylinder of radius \(\rho\), length \(l\), and a closed smooth cap of size \(O(\rho)\) at its distal end. The cap is a scaled fixed smooth end, joining the cylinder, and its observed patch \(G\subset\partial D\) is in the interior of that cap wall, a fixed rescaled distance from the interface disk. The other walls of this terminal branch have the comparison Dirichlet condition, and the only access to the rest of \(W\) is through the proximal cylinder section. This includes a rounded solid finger of \(D\) extending from \(W\), with its exterior wall supplying the Dirichlet sides and tip. On a fixed compact positive frequency band, for each \(0<\eta<1\), small \(k\rho\), and large \(l/\rho\),
\[
  b_2(G)\le C_\eta\,\rho^{-1}(l^{-1/2}+k l^{1/2})
              \exp\!\left[-(1-\eta)\gamma_2\,l/\rho\right],
       \qquad \gamma_2^2=\lambda_2(B_1^{(2)}).                       \tag{3}
\]
Together (1) and (3) prohibit an exact match whenever the measured two-phase demand on one terminal exceeds this geometric upper bound after calibration. A dense array of other terminals leaves this particular port test in force.

Even without a straight final branch, any fixed finite layout approaching disjoint simple-mode chambers is excluded for sufficiently weak interconnection whenever one of its observed cap interiors stays on just one of those chambers and the full candidate eigenspace remains observable on the union of the caps, as specified below. This holds for every finite count and spacing, and supplies a local countercheck independent of an uncovered large wall disk. Strongly mixed terminal regions satisfying both singular-value demands remain outside this exclusion.

## Proof

**Two real traces on every open outer wall.** The exact condition \(q\in B(E_{\mathbb C})\) and positivity of \(\sigma_K\) follow by exterior-to-shell gluing and boundary unique continuation, as in [the thin-collar covering proof](./2026-12-02-distributed-port-covering-bound-and-analytic-three-room-countercheck.md). For the physical \(p_2(G)\), suppose a nonzero real combination of \(\Re q,\Im q\) vanished on \(G\). The same real combination of the two physical outer pressures has zero Dirichlet value and zero normal derivative on that open patch. Its extension by zero across the smooth wall is weakly Helmholtz there, hence vanishes locally and then in the connected outer fluid. Along the incident line at infinity the standing-wave term of this quadrature has a nonzero amplitude and the scattered part decays, a contradiction. Consequently \(Q_G\) has real rank two. This argument does not require nonvanishing of \(q\) at every point.

Let \(H\) be a best one-dimensional real left singular space for \(B_G\), and \(P\) the real orthogonal projection onto \(H^\perp\), extended complex linearly. Then
\(\|P B_Gv\|\le b_2(G)\|v\|_{L^2(W)}\).
The complex norm \(\|Pq\|^2\) is the sum of the squared norms of the two projected real traces. By the singular value characterization of the best rank-one approximation to \(Q_G\), this is at least \(p_2(G)^2\). For an exact fit \(v\), \(\|v\|\le \|q\|_K/\sigma_K\); this proves (1). For a trial \(v\), set \(e_K=\|q-Bv\|_K\), \(e_G=\|q-Bv\|_G\). Then \(p_2(G)\le e_G+b(e_K+\|q\|_K)\). Cauchy–Schwarz on the disjoint sets proves (2).

The conormal cannot vanish identically on an open patch, again by boundary continuation. Near any regular point where \(q\ne0\) its smooth argument is defined locally. If its tangential gradient vanished on an entire nonempty open disk, its argument would be constant there and the two traces would have rank at most one. Thus each nonempty open patch contains a disk on which both \(|q|\) and \(|\nabla_\Gamma\arg q|\) have positive lower bounds. In local coordinates at its centre rotate the complex phase to make \(q(0)>0\), and rotate the tangential first coordinate into the phase gradient. Then \(\Re q=q(0)+O(r)\) and \(\Im q=c y_1+O(r^2)\), \(c>0\). On a centred smooth surface-coordinate disk take the mean and the first moment in \(y_1\), using the cutoffs \(1\) and \(y_1/r\) divided by the smooth area Jacobian. Their \(L^2\) norms are \(O(r)\). The mean of the real column is \(q(0)\pi r^2+O(r^4)\), that of the imaginary column \(O(r^4)\), and the first moment of the imaginary column is \(c\pi r^3/4+O(r^4)\). The moment of the real column is \(O(r^3)\). For a real unit coefficient pair, if the real coefficient exceeds a sufficiently large multiple of \(r\) in modulus, the mean gives a lower norm at least \(c' r^2\). Otherwise the imaginary coefficient has modulus near one and the first moment gives the same lower bound. Taking just the imaginary column proves the corresponding upper bound. Constants can be uniform for \(C^2\)-controlled conormals and charts with the stated positive lower bounds.

**An actual long single-mode terminal.** Fix coordinates \(0<z<l\) in the straight cylinder, with the end attached at \(z=l\). Choose the fixed section \(z_0=\eta l/4\). For any unit shell eigenfunction \(v\) the real trace \(f=v|_{z_0}\) satisfies
\[
       \|f\|_{L^2(B_\rho)}\le C_\eta(l^{-1/2}+k l^{1/2}) .
\]
This is the one-dimensional Sobolev trace inequality in \(z\) with values in \(L^2(B_\rho)\), using \(\|\nabla v\|_{L^2(W)}=k\|v\|_{L^2(W)}\). No constraint is imposed on the incident transverse content at that section.

At the entrance to the rounded *end* let \(Y\) be its Dirichlet-to-Neumann operator for data on its disk, with zero data on the end wall, and with the outward normal of the cap domain (pointing back into the straight cylinder). It is real self-adjoint and nonnegative as a form for sufficiently small \(k\rho\). Indeed after rescaling the fixed end domain has a positive mixed ground energy with zero condition on its wall and free trace on its interface disk, by Poincaré. The real-frequency form therefore remains coercive. Use transverse disk eigenfunctions and let
\[
     D_\kappa=\operatorname{diag}\bigl((\gamma_j^2/\rho^2-k^2)^{1/2}\bigr),
                 \qquad L=l-z_0 .
\]
If \(t\) is the field trace on the cap entrance, matching the straight cylinder and the end yields the exact form equation
\[
   (Y+D_\kappa\coth(LD_\kappa))t
                      =D_\kappa\operatorname{csch}(LD_\kappa)\, f .   \tag{4}
\]
It follows directly from the two-ended hyperbolic sine solution on each transverse mode and the opposite interface normals. The left inverse has \(L^2\to L^2\) norm at most \(C\rho\) by form positivity and \(\kappa_1\ge c/\rho\).

The part of (4) arising from the first transverse mode of \(f\) has at most one real output profile on the entire protected tip. All operators are real, even though the external physical field under eventual comparison is complex. For the orthogonal input modes the norm of the right side is bounded by \(C_\eta\rho^{-1}e^{-(1-\eta)\gamma_2 l/\rho}\|f\|_2\). Indeed \(\rho\kappa_j/\gamma_j\to1\) uniformly in \(j\) for small \(k\rho\), \(L=(1-\eta/4)l\), and the exponential excess absorbs the factor \(\rho\kappa_j\) uniformly for \(j\ge2\). By (4) the corresponding \(t\) has norm at most \(C_\eta e^{-(1-\eta)\gamma_2 l/\rho}\|f\|\).

For harmonic-frequency data on the interface disk the normal trace on the smooth protected end patch has \(L^2\) norm at most \(C\rho^{-1}\|t\|_{L^2(B_\rho)}\). In scaled coordinates the fixed interface and observed subpatch are separated. The Poisson kernel and its normal derivative at the observed wall are bounded as operators from \(L^2\) interface data there, uniformly for \(k\rho\) near zero. For detail the cap may be chosen with a straight collar at the interface and a transverse flat artificial cut, so an odd reflection across that cut in the adjoint Dirichlet Green problem extends its smooth cylindrical side through the circular rim. The adjoint with a volume source in a protected tip neighborhood has \(L^2\) conormal on the whole cut controlled by the source norm, by local homogeneous regularity around the cut after this reflection and the bounded scaled volume resolvent. Green duality gives the solution's \(L^2\) bound in that neighborhood for arbitrary \(L^2\) cut data. Local homogeneous Dirichlet regularity at the smooth tip bounds the requested trace on a smaller protected subpatch. Returning to physical variables gives the indicated \(\rho^{-1}\). The straight collar at the cut is available by moving the interface a fixed rescaled distance into the original straight cylinder, changing the constants only. Thus \(B_G\) differs from an explicit real rank-at-most-one map by the norm in (3), proving the bound. The infinite set of upstream geometric controls occurs only in the input \(f\), so the estimate is unchanged by modifying them.

**Nearly separated, arbitrarily numerous local rooms.** Fix a finite, possibly very dense, arrangement of smooth capped rooms and a positive target frequency. Suppose a sequence of legal positive interconnections has shell eigenspaces \(E_j\) at their matching test frequencies of fixed finite dimension. Suppose their normalized mode restrictions on one protected terminal \(G_j\), identified with a fixed open cap subpatch \(G_0\), approach a single real conormal line in operator norm, and that \(\inf_j\sigma_{K_j}>0\) on a disjoint union of other measured subpatches. Suppose also that \(q_j|_{G_j}\to q_0|_{G_0}\) in \(L^2\) for the genuine filled exterior plane experiment, and \(\sup_j\|q_j\|_{K_j}<\infty\). Then \(b_2(G_j)\to0\) while \(p_2(G_j)\to p_2(G_0)>0\). Equation (2) shows a strictly positive full conormal residual for all sufficiently weak connections. The constants can depend on the *entire fixed initial arrangement*; no uniform lower bound on the physical phase angle at cap disks shrinking in a second parameter is asserted.

These hypotheses have a direct geometric realization whenever the shell limit is a finite disjoint union of capped rooms with simple local levels at the target, each retains a protected cap, and the candidate finite eigenspace converges to a subspace of their simple-mode span. On the selected cap the limiting modes are all scalar multiples of its own real ground conormal. The other calibration subpatches may include a second disjoint subpatch of this *same* cap, as well as subpatches of all other rooms. If every limiting active simple state has nonzero conormal on one of these disjoint calibrators, the singular lower bound follows by compactness on their finite-dimensional coefficient space. Local eigenfunction-to-conormal convergence on protected cap interiors follows from volume spectral convergence and elliptic Dirichlet regularity in the fixed local charts. True outer conormal convergence there follows from the blind exterior limit whenever that limit is the uniquely radiating exterior of the fixed plugged material. In particular this applies at each fixed \(\epsilon\) before the positive-collar diagonal in the construction with [three genuinely excited rooms](./2026-12-02-three-driven-rooms-exact-shell-doublet-and-phase-plane.md). It excludes all sufficiently weak collar fits at that fixed layout even if the remaining exposed wall had no large test patch. For families whose number, radius or connectivity varies simultaneously, the quantitative tests (1)–(3) give the needed comparison of rates. They do not assert an exclusion when the terminal receives two independent real profiles of sufficient size.
