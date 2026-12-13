# Limits of exactly matching double walls when only the inner body is compact

## Statement

Fix \(k>0\), \(d\in S^2\), and \(p(x)=\exp(ikd\cdot x)\). An original body is a bounded path-connected smooth solid with compact connected entire boundary and connected exterior, as in CB.md. Let \(A_j\Subset B_j\) be original bodies and let \(I_j\) be entire complex Helmholtz solutions. The sound-soft scattered fields of \(A_j\) and \(B_j\), for the same \(I_j\), have exactly equal complete complex far fields. Assume \(A_j\to A\) smoothly as original bodies, for example by smooth normal graphs over \(\partial A\) with their bounded material sides. Write \(U=U_A[p]\), \(G_A=\mathbb R^3\setminus\bar A\),
\[
  N_\infty=\text{unbounded component of }\{x\in G_A:U(x)\ne0\},
  \qquad T_A=G_A\setminus N_\infty,\qquad
  v_k=\frac{4\pi}{3}\left(\frac{\pi}{k}\right)^3 .
\]
All distances and volumes below are Euclidean. The assumptions on the illumination are stated separately in each case.

1. Suppose all \(\bar B_j\) lie in a compact set \(K\) contained in an open ball \(Q\), and \(I_j\to p\) in \(L^2(Q)\). Then
   \[
     2v_k\ \le\ \liminf_j|B_j\setminus\bar A_j|
          \ \le\ \limsup_j|B_j\setminus\bar A_j|
          \ \le\ |T_A\cap K|.                                             \tag{1}
   \]
   Also
   \[
      \limsup_j\operatorname{dist}(\bar A_j,\partial B_j)
                    \le\operatorname{dist}(\bar A,N_\infty).               \tag{2}
   \]
   In particular a limit \(A\) with connected physical nonzero set rules out the entire bounded construction. A single point of \(\partial A\) in \(\overline{N_\infty}\) rules out uniformly positive clearance in that construction. The exterior bodies need no uniform geometric regularity for (1) or (2).

2. Under the same bounded-housing hypotheses, assume \(\operatorname{dist}(\bar A_j,\partial B_j)\ge\delta>0\). Take any Hausdorff-convergent subsequence of the compact outer walls and call its limit \(M\). Then \(M\Subset G_A\). If
   \[
               (U(x),\nabla U(x))\ne(0,0)\qquad(x\in M),                  \tag{3}
   \]
   \(M\) is the compact connected real-analytic boundary of an original body \(B\), the outer walls on this subsequence converge smoothly to \(M\), \(A\Subset B\), and \(A,B\) give **exactly equal complete complex far fields for the prescribed single unit plane**. A sufficient condition for (3) is a uniform positive lower bound on the absolute values of the actual complex normal derivatives on the approximating outer walls. In particular failure to yield a smooth outer wall on a given Hausdorff subsequence requires at least one point of \(M\) where the full complex first jet vanishes. This statement applies to arbitrary genera and nonconvex solids.

3. Now assume \(I_j\to p\) in \(L^2_{\rm loc}(\mathbb R^3)\), with no common housing assumption on \(B_j\). On any subsequence on which \(\sup_{x\in B_j}|x|\to\infty\), every fixed centered closed ball is contained in \(B_j\) eventually. Thus, if \(|T_A|<2v_k\), every exactly matching sequence must exhaust space in this sense. The same conclusion holds if there is a uniform positive clearance and \(\operatorname{dist}(\bar A,N_\infty)=0\).

   There is a quantitative version for \(I_j=H\alpha_j=\int_{S^2}e^{ik\omega\cdot x}\,d\alpha_j(\omega)\), where \(\alpha_j\) are finite complex measures. Assume \(\alpha_j(S^2)\to1\) and both absolute moments
   \[
      s_j^\perp=\int_{S^2}|\omega-(\omega\cdot d)d|\,d|\alpha_j|,\qquad
      s_j^\parallel=\int_{S^2}(1-\omega\cdot d)\,d|\alpha_j|
   \]
   tend to zero. On every such escaping subsequence, all sufficiently large \(B_j\) contain the cylinder
   \[
      |x-(x\cdot d)d|<\frac1{16k s_j^\perp},\qquad
      |x\cdot d|<\frac1{16k s_j^\parallel}.                              \tag{4}
   \]
   A zero denominator means the corresponding extent is infinite and therefore prevents escape through such indices. If \(\|\alpha_j\|_{\rm TV}\le M_0\) and the supports lie in forward caps of half-angle \(\delta_j\downarrow0\), the required transverse radius and axial half-length are respectively at least \(c/(M_0 k\delta_j)\) and \(c/(M_0 k\delta_j^2)\). The required outer volume is at least \(c'/(M_0^3 k^3\delta_j^4)\), with absolute positive constants. The mass hypothesis remains in force.

4. Under \(I_j\to p\) in \(L^2_{\rm loc}(\mathbb R^3)\), even escape through **exact spherical** outer walls is impossible if their centers stay bounded. More generally take \(I_j=H\alpha_j\) with finite complex measures. Suppose \(R_j\to\infty\), the centers \(o_j\) stay bounded, and each point of the sphere \(S(o_j,R_j)\) is within distance \(\eta_j\) of \(\partial B_j\), where
   \[
                        R_j\eta_j(1+\|\alpha_j\|_{\rm TV})\to0.            \tag{5}
   \]
   Such a sequence is also impossible. The condition is one-sided in the distance from the comparison sphere. For exact spheres no bound on the growth of the entire incident fields at infinity is needed.

## Proof

**Convergence from the inner body.** Let \(u_j=I_j+w_j\) be the total field for \(A_j\). The functions \(I_j-p\) solve the Helmholtz equation. Interior estimates give smooth convergence on compact subsets of every open set on which the stated local \(L^2\) convergence holds. On any fixed housing ball compactly containing the inner solids this gives convergent Dirichlet data, with every derivative, after pullback to \(\partial A\). The usual exterior Dirichlet solution then gives \(w_j\to w_A[p]\) smoothly on compact subsets of \(G_A\) and convergence of the far fields in every smooth norm. One way to see this is to truncate outside the inner solids at a fixed sphere inside the calibration ball. Pull back by diffeomorphisms equal to the identity near the sphere and use its exact outgoing exterior Dirichlet-to-Neumann map. The pulled-back variational operators converge in norm \(H^1\to (H^1)^*\) on the subspace with zero inner trace. The limiting operator is invertible by exterior uniqueness and the Fredholm alternative, so the inverses converge as well. Subtracting smooth lifts of the inner data gives \(H^1\) convergence. Interior elliptic regularity gives convergence in all smooth norms on interior compact sets. The outgoing representation on a slightly larger, fixed sphere also gives this convergence on arbitrary compact exterior patches and
   \[
            |w_j(x)|+|\nabla w_j(x)|\le C/(1+|x|)
                       \quad\text{outside a fixed ball}.                   \tag{6}
   \]
   The second assertion concerns the scattered fields, whose entire exterior propagation is determined by their Cauchy data on the fixed sphere. To choose this sphere for an arbitrary calibration ball \(Q\), use its own center and a slightly smaller radius enclosing the compact housing. Relation (6) does not require \(\|\alpha_j\|_{\rm TV}\) to be uniformly bounded.

Rellich's lemma and connectedness of \(G_{B_j}\) give equality of the two total fields in \(G_{B_j}\). Strict nesting and continuity give \(u_j=0\) on the entire \(\partial B_j\), inside \(G_{A_j}\). The unit modulus of \(p\) and the outgoing decay give \(U\ne0\) outside a fixed ball, so \(N_\infty\) is well defined and \(T_A\) is bounded.

**Trapped volume and clearance.** A fixed point \(x\in N_\infty\cap K\) can be joined inside \(N_\infty\) to a point outside \(K\) by a compact path inside \(Q\). Indeed, start with a path to the unbounded region and stop it at its first hit on a sphere compactly contained in \(Q\) and enclosing \(K\). The minimum of \(|U|\) on the path is positive. The \(u_j\) converge uniformly there and hence the path meets no \(\partial B_j\) eventually. Its endpoint lies outside \(\bar B_j\), so \(x\) also lies outside \(\bar B_j\). Every fixed interior point of \(A\) lies inside \(A_j\) eventually. Integrating the resulting upper bound for the pointwise upper limit of \(\mathbf 1_{B_j\setminus\bar A_j}\) on \(K\), using that \(\partial A\) has measure zero, gives the upper bound in (1).

For any \(x\in N_\infty\), the preceding argument applies if \(x\in K\), and \(x\notin\bar B_j\) holds automatically if \(x\notin K\). For \(y\in\bar A\), choose \(y_j\in\bar A_j\) tending to \(y\). The segment from \(y_j\) to \(x\) must meet \(\partial B_j\). Taking the limiting upper bound and then the infimum over \(x,y\) proves (2).

No real phase multiple of \(U\) is real-valued on an open fluid ball. Such real-valuedness would extend through connected \(G_A\) by unique continuation of the missing quadrature, whereas evaluating \(p+O(|x|^{-1})\) along \(x=td\) arbitrarily far away gives every phase. Consequently for large \(j\) no real linear combination of the two quadratures of \(u_j\), with unit coefficient vector, vanishes identically in its own fluid. Otherwise extract a limiting real unit vector and pass to the limit on a fixed fluid ball in \(Q\). Unique continuation also gives independence on every nonempty open subset of that fluid. The real and imaginary parts on \(W_j=B_j\setminus\bar A_j\) are therefore independent, vanish on the whole boundary and are Dirichlet eigenfunctions at \(k^2\). Choose a nonzero real combination with integral zero over \(W_j\). Both its positive and its negative parts have nonzero \(L^2\) norm. Each belongs to \(H^1_0\) of its respective sign domain, by truncating at positive levels and using the zero trace on the smooth shell walls. Testing the eigenfunction equation on the signed parts gives Rayleigh quotient \(k^2\) for both. The Faber–Krahn inequality in dimension three gives volume at least \(v_k\) for each sign domain. This proves the lower bound in (1). If the nonzero set is connected then \(T_A\) is a zero set of a nonidentically vanishing real-analytic function, for instance \(|U|^2\), and has volume zero.

**Smooth recovery of a bounded outer wall.** The positive clearance, smooth inner convergence and uniform housing imply \(M\Subset G_A\cap Q\), with \(\operatorname{dist}(M,\bar A)\ge\delta\). The Hausdorff limit of nonempty connected compact sets is nonempty, compact and connected. For every \(x\in M\) choose \(x_j\in\partial B_j\) tending to \(x\). Smooth local convergence gives \(U(x)=0\). Equation (3) gives a real quadrature \(f\) with nonzero gradient at \(x\). In a small coordinate cylinder around \(x\), \(\{f=0\}\) is a single real-analytic graph over a disk. Choose its smaller concentric disks and its top and bottom so that \(f\) has fixed opposite signs on the two faces and its vertical derivative is bounded away from zero in the closed cylinder. The corresponding quadrature \(f_j\) of \(u_j\) then has exactly one smooth graph in this cylinder, converging to the graph of \(f\) in every smooth norm after restricting to a smaller disk.

Every point of \(\partial B_j\) in the open cylinder lies on this graph. The set of graph points belonging to \(\partial B_j\) is relatively closed and relatively open. Openness follows since two embedded surfaces of equal dimension, one locally contained in the other, agree locally by the inverse function theorem. The graph is connected and the chosen \(x_j\) intersect it for all sufficiently large \(j\). Thus the **whole graph** belongs to \(\partial B_j\). Hausdorff passage shows the same whole graph belongs to \(M\); every point of \(M\) in the smaller cylinder belongs to that graph by the limit equation. These neighborhoods prove that \(M\) is a compact connected embedded real-analytic surface without boundary. A finite cover and the local smooth graph convergence imply that, for large \(j\), the nearest-point projection makes \(\partial B_j\) a single global normal graph over \(M\), converging smoothly. In detail, Hausdorff convergence puts all of \(\partial B_j\) in a tubular neighborhood; any two points above the same base point of \(M\) would eventually lie in one of these smaller cylinders, in which the normal projection of the converging single graph is locally injective with a uniform inverse neighborhood. Surjectivity follows by compactness and openness of the projection on the connected \(M\).

Jordan–Brouwer separation gives a bounded inside \(B\) and connected unbounded outside. The sidedness of the convergent graphs identifies the inside as the limit of \(B_j\): exterior points far from the housing are outside all bodies, and a small ambient isotopy supported in the tubular neighborhood carries \(M\) onto \(\partial B_j\) and thus carries its bounded side onto \(B_j\). Smooth convergence of \(A_j\) and the clearance give \(A\Subset B\). The zero trace \(U|_M=0\) and the same incident and outgoing conditions identify \(U\) in \(G_B\) as the physical field of \(B\). Its complete far field agrees with that of \(A\). Finally \(\nabla u_j\) on \(\partial B_j\) is the complex scalar normal derivative times the real unit normal. A positive uniform lower bound there passes to \(|\nabla U|\) on \(M\), proving the sufficient condition and its contrapositive.

**Escape and the angular moments.** Fix any sufficiently large \(R\) with \(U\ne0\) on \(S_R=\partial B_R(0)\) and \(\bar A_j\subset B_R(0)\) for large \(j\). Local convergence gives no zeros of \(u_j\) on \(S_R\) for all sufficiently large \(j\). On a subsequence escaping in circumradius, \(B_j\) has a point outside \(S_R\) eventually. A material path from \(A_j\) to this point gives \(B_j\cap S_R\ne\varnothing\). Since \(S_R\) is connected and misses \(\partial B_j\), it lies entirely in \(B_j\). If a fluid point were inside \(S_R\), it could not reach infinity in the connected open \(G_{B_j}\). No boundary point can be inside the sphere either, since every boundary point has fluid points arbitrarily close. This proves \(\bar B_R(0)\subset B_j\). Apply this to every fixed sufficiently large \(R\). Under either extra hypothesis in part 3, (1) or (2) forbids every bounded subsequence, so the full sequence escapes.

For the angular version write \(x_\perp=x-(x\cdot d)d\). Factoring out \(p(x)\) and using \(|e^{it}-1|\le|t|\) yields
\[
  |I_j(x)-p(x)|\le|\alpha_j(S^2)-1|
           +k s_j^\perp |x_\perp|+k s_j^\parallel|x\cdot d| .             \tag{7}
\]
This implies local convergence and is \(<1/4\) on (4) for large \(j\). Take a fixed \(R\) so large that \(|w_j|<1/4\) outside \(B_R(0)\), by (6). The part of the cylinder (4) outside the closed ball is connected for large \(j\); every radial direction contains its segment of radii between \(R\) and \(2R\), and each other point can be joined to the sphere of radius \(3R/2\) along its ray. The whole connected set misses \(\partial B_j\) by (7), and it meets \(B_j\) since \(\bar B_{2R}(0)\subset B_j\) eventually. The portion inside the closed ball already lies in \(B_j\). This proves (4), including the infinite-extent interpretation. The cap estimates follow from \(s_j^\perp\le M_0\sin\delta_j\) for small \(\delta_j\), \(s_j^\parallel\le M_0(1-\cos\delta_j)\), and the cylinder volume formula.

**Large spherical walls.** Pass to a subsequence on which \(o_j\to o\) and \(e^{-2ikR_j}\to\tau\), \(|\tau|=1\). Use orthonormal complex spherical harmonics \(Y_{\ell m}\). The regular expansion of \(I_j\) about \(o_j\) has coefficients \(a_{j,\ell m}\) multiplying \(j_\ell(kr)Y_{\ell m}(\theta)\). For each fixed \(\ell,m\), convergence on a fixed ball about the moving centers yields
\[
    a_{j,\ell m}\longrightarrow
       a_{\ell m}=4\pi i^\ell e^{ikd\cdot o}\overline{Y_{\ell m}(d)}.
\]
For example, project onto that spherical harmonic at one fixed radius with \(j_\ell\ne0\). The scattered expansions outside a common large sphere about those centers have coefficients \(b_{j,\ell m}\) multiplying \(h_\ell^{(1)}(kr)Y_{\ell m}\), and each converges to \(b_{\ell m}\), the corresponding coefficient of \(w_A[p]\) about \(o\). This follows by the same projection at a fixed radius, using smooth scattered convergence and the nonvanishing of \(h_\ell^{(1)}\) on positive real arguments.

For exact spheres \(u_j(o_j+R_j\theta)=0\). Under (5), a segment of length at most \(\eta_j\) joins each sphere point to a wall point in the far fluid of \(A_j\), where \(u_j\) is smooth. The full gradient is bounded there by \(k\|\alpha_j\|_{\rm TV}+C/R_j\). Hence the trace on the sphere is uniformly \(o(1/R_j)\). Project it at each fixed \(\ell,m\) and use the fixed-order asymptotic \(h_\ell^{(1)}(z)\sim(-i)^{\ell+1}e^{iz}/z\). In both cases
\[
  b_{\ell m}=-\tfrac12 a_{\ell m}\bigl[1+(-1)^{\ell+1}\tau\bigr],
\]
since \(j_\ell=(h_\ell^{(1)}+\overline{h_\ell^{(1)}})/2\) on the positive axis. In the specified \(e^{ikr}/(4\pi r)\) convention the centered far-field coefficient is \(4\pi(-i)^{\ell+1}b_{\ell m}/k\). All these coefficients together are those of the distribution
\[
       \frac{8\pi^2 i}{k}e^{ikd\cdot o}
                   \bigl(\delta_d-\tau\delta_{-d}\bigr).
\]
Here \(Y_{\ell m}(-d)=(-1)^\ell Y_{\ell m}(d)\). The true centered far field is \(e^{ik\theta\cdot o}F_A(\theta)\), a smooth function. It cannot equal a distribution with two distinct nonzero atoms. This contradiction proves part 4.

The bounded recovery criterion isolates the remaining existence step. It requires actual exact matches calibrating throughout a housing of the inner body and the prospective second wall. The compact double-wall construction with calibration on a slit exterior does not supply that hypothesis. The unbounded estimates allow outer walls departing sufficiently from spheres, and they do not control families in which the inner body also escapes.
