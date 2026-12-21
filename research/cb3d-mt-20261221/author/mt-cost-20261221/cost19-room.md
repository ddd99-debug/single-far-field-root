# A chamber obstruction for the actual receivers with a constant real leading coefficient

## 1. Scope

Use the initial scaled receiver of **receiver**. Thus the real eigenspace at one in the *complete* chamber is precisely the azimuth-one meridian ground doublet. Preserve the orthogonal circle of radius \(b\), the representation by two exchanged smooth graphs there and the connected common exterior. First make the change to (RG10) or (PC11) on a sufficiently narrow collar and restore the isolated pair at one. In the later construction use sufficiently small central perturbations including the real spectral control displacements, then at each fixed finite array a sufficiently small positive thickness as in (MP13)–(MP14). All these open choices are compatible with an arbitrarily close regular-zero realization. Constants and allowed sizes need not be uniform in array complexity.

**Claim.** In this regime, if the chamber has the calibrated full doublet at one, a nonzero real Dirichlet eigenfunction at one with a smooth corner jet
\[
     f(a,u,\theta)=p(\theta) a u+O((|a|+|u|)^3)
     \tag{RC1}
\]
cannot have *both* first Fourier moments of \(p\) zero. In fact the Euclidean norm of the pair of moments is bounded below by a positive constant times the chamber \(L^2\) norm, using a fixed sufficiently small central neighborhood and then taking the thickness sufficiently small at each finite array. No smooth edge expansion of an arbitrary chamber eigenfunction will be assumed.

Consequently an actual total with the prescribed real leading coefficient one cannot match its mirror. This applies in particular to the two leading functions \(1,\epsilon\cos\theta\) in (CR1), independent of how many higher conditions hold and even if all formal conditions hold. Only the first real coefficient is needed. Under a true match the trace on the reflected face is zero by the common-exterior identity, so the restriction of the real total is a chamber eigenfunction as in **receiver**. Its (RC1) is the actual field expansion, either from the imposed jets or from real pressure \(u+O(u^2)\), the true Dirichlet boundary and the equation. Indeed in orthonormal transverse coordinates the tangential second derivative is zero, the pure normal one then vanishes by the equation, and the mixed derivative is one. The eigenfunction is nonzero already by this expansion. Taking the angular moments of the constant function contradicts the claim.

This check needs no exposed plate measurement, finite sign failure, material analyticity, periodic compatibility calculation or global phase. It concerns genuine matching and does not prevent the physical calibration of any finite number of imaginary rows on a nonmatching body. The full spectral location and the selected isolated eigenspace are essential. There is no conclusion here for arbitrary receivers with a different cluster.

## 2. Uniform energy at a right-angle edge

Write \(a=(\rho-b-x)/\sqrt2,\ u=(\rho-b+x)/\sqrt2\). For the actual graph \(a=H(u,\theta)\) with fluid \(a>H(u,\theta)\), use
\[
      A=a-H(u,\theta),\qquad V=H(a,\theta)-u,\qquad
      d^2=A^2+V^2,\qquad A=d\cos\phi,\quad V=d\sin\phi.
\]
In a fixed small tube the chamber has \(A,V>0\), \(0<\phi<\pi/2\). Assume \(H(0,\theta)=H_u(0,\theta)=0\), with a uniform \(C^2\) bound. The derivative of the transverse coordinate map is the signed identity plus \(O(d)\), uniformly including the transverse-angular entries. The inverse has the same property. Put \(Y=\sqrt{\rho}\, f\) in these coordinates. For a chamber eigenfunction with eigenvalue \(\lambda\) in a fixed compact neighborhood of one the local weak equation is
\[
  \int ((B_0+E)\nabla Y\cdot\nabla v-cYv)=0,\qquad
  B_0=\mathrm{diag}(1,1,b^{-2}),\quad |E|\le C d,\quad |c|\le C.
  \tag{RC2}
\]
Here the volume element is \(dA\,dV\,d\theta\). This follows by conjugating the cylindrical Laplacian, first giving the potential \(\lambda+1/(4\rho^2)\) and angular coefficient \(\rho^{-2}\), then including the absolute Jacobian in the transformed forms. The coefficients are uniformly Lipschitz for the graphs above. The function has zero trace on both faces.

Let \(I(r)=\int_{d<r}\nabla Y\cdot B_0\nabla Y\). Integrating (RC2) over that region against \(Y\), for almost every small \(r\),
\[
   (1-Cr)I(r)\ \le\
   \int_{d=r}Y\partial_d Y+
          Cr\|Y\|_{L^2(d=r)}\|\nabla Y\|_{L^2(d=r)} + Cr^2 I(r)
   \ \le\ (r/4+Cr^2) I'(r)+Cr^2 I(r).
\]
Use radial cutoffs on \(Y\) as tests, which require no trace on the edge itself. The sharp leading coefficient follows from
\(\|Y\|_{L^2(d=r)}\le(r/2)\|r^{-1}\partial_\phi Y\|_{L^2(d=r)}\)
by Dirichlet Poincaré on \((0,\pi/2)\) and the two distinct energy summands. Its integrated version gives the last term. Hence \(I'\ge(4/r-C)I\), so
\[
  I(r)\le e^{CR}(r/R)^4 I(R),\qquad
  \|Y\|_{L^2(d<r)}\le Cr\sqrt{I(r)}
                   \qquad(0<r<R).
  \tag{RC3}
\]
These estimates hold also for normalized eigenfunctions in the isolated cluster before tuning, with a common bound on \(I(R)\) by the global energy identity. They extend by summation to combinations of a bounded number of such functions with bounded coefficients.

## 3. A continuous detector requiring no high edge norms

Let \(h=\cos\theta\) or \(\sin\theta\), and let \(\chi(d)\) be a smooth cutoff equal to one near zero and compactly supported in \(d<R\). On \(d>0\) put
\[
  D=\chi(d)d^{-2}\sin(2\phi)h(\theta),\qquad
  L_h(Y)=\int_{0<d<R}
     \left[Y((\partial_A^2+\partial_V^2+b^{-2}\partial_\theta^2)D+cD)
                   -E\nabla Y\cdot\nabla D\right].
  \tag{RC4}
\]
The transverse Laplacian is evaluated classically **off** the edge. It is zero near zero. On a dyadic annulus \(r<d<2r\), the two singular lower-order terms cost \(O(r^2)\) in absolute integral, and the last term costs \(O(r)\) because
\(\|E\|_\infty=O(r),\ \|\nabla Y\|_2=O(r^2),\ \|\nabla D\|_2=O(r^{-2})\).
In particular the near-edge error is uniformly \(O(r)\) on normalized eigenfunctions. At fixed positive distance the integral is continuous under weak local \(H^1\) convergence and uniform coefficient convergence. Thus these detectors converge for such eigenfunctions even for varying domains in the displayed charts and varying eigenvalues converging to one. When using a varying eigenvalue the \(c\) in (RC4) uses that eigenvalue.

For clarity the exact extraction formula is
\[
     M(r)=\int Y(r,\phi,\theta)\sin(2\phi)h(\theta)\,d\phi\,d\theta,
     \qquad
     \lim_{r\downarrow0}r^{-2}M(r)=L_h(Y)/4.
     \tag{RC5}
\]
Indeed integrate (RC2) on \(d>r\) against \(D\), integrating the \(B_0\) term by parts once more. The side traces of both vanish, the outer terms vanish and the inner unit outward normal is \(-\partial_d\). The integral (RC4) truncated at \(r\) equals
\[
 \int_{d=r}\{D\partial_dY-Y\partial_dD+D\,e_d\cdot E\nabla Y\}
      =r^{-1}M'(r)+2r^{-2}M(r)+B(r)
\]
for almost every sufficiently small \(r\). One may equivalently use radial cutoffs away from zero. Cauchy–Schwarz and (RC3) give
\(\int_r^{2r}|B(t)|\,dt\le C r^2\), since
\(\|E D\|_{L^2(r<d<2r)}=O(1)\).
Thus \((r^2 M)'=r^3(L_h+e(r))\), where
\(\int_r^{2r}|e(t)|\,dt\le C r^2\). The integration constant at zero is zero by square integrability, and summing over dyadic annuli gives (RC5) with error \(O(r)\). In particular for (RC1),
\[
          L_h(Y)=-\frac{\pi}{2}\sqrt b
                        \int_0^{2\pi} p(\theta)h(\theta)\,d\theta.
          \tag{RC6}
\]
In this formula \(a=A+O(d^2),\ u=-V+O(d^2)\). The factor follows from \(\int_0^{\pi/2}\sin^2(2\phi)\,d\phi=\pi/4\).

## 4. Rank at the reference and its stability

For the initial scaled rotational receiver the conjugated meridian ground factor \(y\) is positive. After the change to \(A,V\), the two normalized modes are \(y(A,V)\cos\theta\) and \(y(A,V)\sin\theta\). We show \(y\ge c_1 AV\) in a sufficiently small quadrant for some \(c_1>0\). For the separated scalar meridian equation write
\[
   \mathcal L=\operatorname{div}((I+E_2)\nabla)+c_2,
   \qquad |E_2|\le Cd,\quad |\nabla E_2|+|c_2|\le C.
\]
The angular term has become a bounded potential. The barrier
\[
    Z= AV+C_1d^3 g(\phi),\qquad
    g(\phi)=(1-\cos 3\phi+\sin 3\phi)/9
\]
vanishes on the sides, satisfies \(g''+9g=1\), and \(|g|\le C\sin(2\phi)\). In particular \(Z\) is comparable with \(AV\) on a sufficiently small quadrant. We have
\(\mathcal L(AV)=O(d)\) and \(\mathcal L(d^3g)=d+O(d^2)\), in the whole open sector, uniformly up to its sides. Choose \(C_1\) large and then the radius small, giving \(\mathcal L Z\ge0\). This also holds weakly since the first derivatives are bounded and tend to zero at the edge. The Hopf lemma at the two endpoints of the outer arc (smooth face points of the original problem), positivity and compactness give \(y\ge c_0 Z\) on that arc. The weak comparison follows by testing with the negative part of \(y-c_0 Z\) and absorbing the bounded zero-order term by Poincaré at this small radius. This proves the stated lower bound without an edge regularity theorem. Now (RC5) shows that the \(2\) by \(2\) real matrix of detectors is a positive scalar times the identity in the selected basis.

The resulting lower bound persists on the calibrated eigenspaces. Here are the limit details for the sequence of choices in the construction.

* Replacing the rotational graph on a shrinking collar by the analytic (RG10) or (PC11) sheet preserves a common \(C^2\) bound and gives \(C^1\) convergence. Indeed the two graphs differ by \(O(u^2)\) with first derivative \(O(|u|)\), so an ordinary cutoff at the collar scale has these bounds even through the transition. The spectral restoring displacements tend to zero by the three regular controls. The two-wall coordinate changes and the shifted forms of **receiver** give spectral convergence to the original pair. In particular any normalized eigenfunction at one in such tuned rooms subconverges locally in \(L^2\) and weakly in \(H^1\) to a normalized member of the initial pair. This follows also by a common near-identity change of coordinates and the energy identity. In the displayed \(A,V\) coordinates the same convergence holds since the changes converge in \(C^1\). Thus (RC4) retains a strictly positive lower norm bound on each real unit vector, by contradiction.
* Fix this new central collar. For sufficiently small central motions, even before retuning, every normalized individual eigenfunction in a sufficiently small isolating interval keeps a strictly positive pair norm by the same sequential argument, using its own eigenvalue in (RC4). Small perturbations need a uniform \(C^2\) bound in the fixed edge coordinates and \(C^1\) proximity. The graph neighborhoods and fixed high vanishing in the construction satisfy these conditions.
* For each fixed finite array, take its positive thickness sufficiently small. The chamber comparison described in (MP13)–(MP14) gives convergence of the full projection in a fixed enclosing ball with zero extensions, uniformly in the prescribed small controls. More directly a contrary sequence of real normalized eigenfunctions at one would, by the Dirichlet energy bound and Rellich compactness, converge strongly in \(L^2\) and weakly in \(H^1\) to a normalized eigenfunction at one in a limiting central chamber. The vanishing-volume appendages leave the limit supported on the central closure, and tests compactly supported inside the limiting chamber remain admissible. One can pass to a converging subsequence of the graph and central controls in \(C^1\), with the common \(C^2\) bound. Thus (RC4) applies and contradicts the preceding strictly positive lower bound. Only the thickness, not the central pair norm margin, need be adjusted for each fixed array.

This proves the claim. The mismatch test uses the *physical* chamber alone and in particular works without the auxiliary real-domain retreat. The detector also excludes a smooth physical component whose whole quadratic coefficient vanishes. It does not exclude a priori an independent leading pair carrying both first Fourier moments with full rank.

There is a useful refinement within the very same neighborhood argument. Include the constant test \(h=1\) in (RC4)–(RC6). Its detector is zero on the entire reference doublet. Hence, by decreasing the central and thickness tolerances, every smooth (RC1) at eigenvalue one satisfies
\[
   \left|\int p\right|
       \ \le\ \tfrac12\left|\left(\int p\cos\theta,\int p\sin\theta\right)\right|.
\]
The factor \(1/2\) may be replaced by any preassigned positive constant after decreasing the tolerances. A nonzero real chamber eigenfunction as in (RC1) must therefore have a leading coefficient changing sign, since a one-signed coefficient has first moment norm at most the magnitude of its mean integral. For a true match the two actual real components restricted to the chamber are linearly independent by interior unique continuation and the nonvanishing incident sinusoid in each nonzero real phase. Thus the two-by-two matrix of their first moments must be nonsingular and *every* nonzero real combination of the leading functions must change sign.
