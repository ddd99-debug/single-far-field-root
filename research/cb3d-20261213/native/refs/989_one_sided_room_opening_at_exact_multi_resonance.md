# One-sided opening of sealed Dirichlet cavities at a real eigenfrequency

## Statement


Let \(K\) be a fixed bounded smooth sound-soft solid in \(\mathbb R^3\), with connected material, connected complete boundary and connected exterior. Take finitely many smooth bounded rooms \(Q_i\) with mutually disjoint closures compactly contained in \(K\), and put
\[
                    M=\bar K\setminus\bigcup_i Q_i .
\]
Let \(C_j\) be ordinary smooth solids with the same three connectedness conditions, satisfying \(\bar C_j\subset M\). Assume local Mosco convergence of their zero-extended hard Dirichlet spaces to those of \(M\). Concretely, in each sufficiently large ball \(B_R\) this means Mosco convergence of \(H^1_0(B_R\setminus\bar C_j)\) to \(H^1_0(B_R\setminus M)\), with zero extension to \(H^1_0(B_R)\). The weak-limit condition and the strong-recovery condition are the usual two defining conditions. Different \(C_j\)'s need not be comparable to one another.

**Exterior convergence at the exact sealed-room resonance.** For every \(k>0\) there exists \(\epsilon>0\) such that, uniformly for \(s\in[k,k+\epsilon]\) and \(d\in S^2\), the full far fields of \(C_j\) for the single plane \(p_{s,d}(x)=e^{isd\cdot x}\) converge to those of \(K\), in every fixed \(C^m(S^2)\) observation norm. The total fields converge in every fixed smooth norm on compact subsets of \(G_K=\mathbb R^3\setminus\bar K\). Any fixed number of incident angular derivatives has the same convergence. The frequency \(k^2\) can have arbitrary Dirichlet multiplicity in the sealed rooms. The estimates use a projection off this fixed finite-dimensional space and require no bound on the room amplitudes. In the absence of a room eigenvalue at \(k^2\), the interval can contain \(k\) in its interior.

**Exact exclusion for a fixed arbitrary outer body.** Let \(A\) be any original smooth solid, and let \(M'\subset\bar A\) be a fixed compact hard set. Suppose \(\bar C_j\Subset A\), \(\bar C_j\subset M'\), and \(H^1_0(A\setminus\bar C_j)\) converges in the same sense to \(H^1_0(A\setminus M')\). Assume \(A\setminus\bar C_j\) is connected and contains a nonempty open subset of \(M'\) at every sufficiently large \(j\). Then for every \(k>0\) there are \(\epsilon>0\) and \(j_0\) such that \(A\) and \(C_j\) have different full complex far fields for all \(j\ge j_0\), all \(s\in[k,k+\epsilon]\), and **every** unit plane at \(s\). The same exclusion holds for any nonzero entire incident solution of the Helmholtz equation. In the first theorem take \(A=K,M'=M\) for strictly interior openings satisfying the shell Mosco hypothesis. Even when the limiting rooms resonate precisely at \(k^2\), both the exterior convergence and the finite-stage exact exclusion then apply at \(k\).

## Proof

### Compression at a one-sided cluster

Fix a bounded smooth container \(D\), use zero extension to \(L^2(D)\), and set
\[
 T_j=(-\Delta_{D\setminus\bar C_j}^{\rm Dir}+1)^{-1},\qquad
 T_0=(-\Delta_{D\setminus M}^{\rm Dir}+1)^{-1}.
\]
Each inverse acts by zero on the orthogonal complement of the corresponding fluid \(L^2\) space. Write \(\delta_j=\|T_j-T_0\|\). Mosco convergence gives \(\delta_j\to0\). Indeed, for any bounded right sides converging weakly along a subsequence, the solutions are bounded in \(H^1_0(D)\), compact in \(L^2(D)\), and their weak limits belong to the limiting hard space. Testing against strong recoveries identifies the limit uniquely as \(T_0\) of the weak limit of the right sides. Compactness of \(T_0\) now gives norm convergence by contradiction. The inclusion \(H^1_0(D\setminus M)\subset H^1_0(D\setminus\bar C_j)\) gives \(T_j-T_0\ge0\). In fact \(\langle T f,f\rangle\) is the maximum over the hard space of \(2\Re\langle f,v\rangle-\|v\|_{H^1}^2\).

Set \(\tau=(1+k^2)^{-1}\), \(E=\ker(T_0-\tau)\), \(F=E^\perp\), and write on \(E\oplus F\)
\[
 T_j-T_0=\begin{pmatrix}A_j&B_j\\ B_j^*&H_j\end{pmatrix}\ge0,
 \qquad D_0=T_0|_F.
\]
Assume, as verified below in both applications, that no nonzero \(e\in E\) has \(T_j e=\tau e\). Then \(A_j\) is positive definite on \(E\). Indeed vanishing of its quadratic form on \(e\) would place \(e\) in the kernel of the entire nonnegative difference. For any \(\sigma\le\tau\) close to \(\tau\),
\[
      0\le H_j-B_j^*(A_j+(\tau-\sigma)I_E)^{-1}B_j\le H_j .
                                                               \tag{1}
\]
Minimizing the nonnegative quadratic form of \(T_j-T_0+\operatorname{diag}((\tau-\sigma)I_E,0)\) over its first component proves the lower bound. The eigenvalues of \(A_j\) may tend to zero at unrelated rates. On a fixed sufficiently short interval immediately below and including \(\tau\), \(D_0-\sigma\) has a bounded inverse. Its sum with the middle member of (1) is the Schur complement of \(T_j-\sigma\). Hence \(T_j-\sigma\) is invertible for large \(j\), and
\[
 \sup_\sigma\big\|P_F(T_j-\sigma)^{-1}|_F-(D_0-\sigma)^{-1}\big\|
                           \longrightarrow0 .                     \tag{2}
\]
If \(\sigma>\tau\), \(\sigma\to\tau\), and \(\sigma-\tau\ge2\delta_j>0\), the \(E\)-block is negative definite with inverse norm at most \((\sigma-\tau-\delta_j)^{-1}\). The Schur correction then has norm at most \(\delta_j\). Thus (2) also holds along such sequences. If \(E=0\), the ordinary uncompressed inverse converges on both sides by the spectral gap.

For \(s>0\) put \(\sigma=(1+s^2)^{-1}\). Where the inverses exist, the physical bounded-domain Dirichlet resolvent, zero extended, is
\[
 R_j(s)=-\sigma I-\sigma^2(T_j-\sigma)^{-1}.                       \tag{3}
\]
The two summands cancel on the zero-support subspace. Equations (2) and (3) give norm convergence of the \(F\)-compressed physical resolvents to the corresponding reduced resolvent, uniformly on the indicated interval. Only this compressed estimate is used in the radiation argument.

## The recording sphere and the outgoing solution

Choose \(R\) large with \(k^2\) outside the Dirichlet spectrum of \(B_R\setminus\bar K\). To see this can be done, each ordered eigenvalue of the latter connected domain strictly decreases with \(R\). If its \(\ell\)-th eigenvalues at \(R_1<R_2\) were equal, extend the first \(\ell\) eigenfunctions at \(R_1\) by zero and take a nonzero combination orthogonal to the first \(\ell-1\) eigenfunctions at \(R_2\). The equal upper and lower Rayleigh bounds make it an eigenfunction at \(R_2\), vanishing in the added annulus, contrary to unique continuation. The domains are connected because any exterior point has a path to infinity and its portion before first reaching a fixed surrounding annulus stays in the large ball. Thus at most countably many radii are excluded.

Use \(D=B_R\). The space \(E\) consists entirely of sealed-room eigenfunctions. Their zero extensions vanish in a free outer annulus. If \(T_j e=\tau e\), the same extension would be a genuine Dirichlet eigenfunction of the connected \(B_R\setminus\bar C_j\) vanishing on this annulus. Unique continuation gives \(e=0\), as required for (1). Shrink \(\epsilon\) so that \(s\in[k,k+\epsilon]\) meets no exterior-shell eigenvalue of \(B_R\setminus\bar K\) and its \(\sigma\)'s stay in (2).

For \(\varphi\in H^{1/2}(S_R)\) choose a common bounded \(H^1\) lift \(l\varphi\) supported in a fixed free outer annulus, with \(\|\Delta l\varphi\|_2\le C\|\varphi\|_{H^{1/2}}\). For example solve the Laplace Dirichlet problem on a wider concentric annulus, use zero data on its inner sphere, and multiply by a smooth radial cutoff equal to one near \(S_R\) and zero near that inner sphere. Interior regularity controls the differentiated cutoff terms. The forcing \(f_s=(-\Delta-s^2)l\varphi\) lies in \(F\). The interior total with prescribed trace is
\[
                 w_j=l\varphi-R_j(s)f_s .
\]
In the limiting outer-shell solution one can take the room part to be zero. The \(F\) projection of \(w_j\) converges in operator norm \(H^{1/2}\to L^2(B_R)\) to this solution, uniformly in \(s\), by (2) and (3). The projection changes nothing on the free annulus. The difference of the two actual solutions there solves the homogeneous Helmholtz equation with zero trace at \(S_R\). Boundary \(H^2\) estimates on a slightly smaller annulus bound its normal trace in \(H^{1/2}\) by its \(L^2\) norm on the larger annulus, uniformly in \(s\). Thus the interior Dirichlet-to-Neumann maps satisfy
\[
 \sup_{k\le s\le k+\epsilon}
 \|\Lambda_j(s)-\Lambda_K(s)\|_{H^{1/2}(S_R)\to H^{-1/2}(S_R)}
 \longrightarrow0 .                                                \tag{4}
\]
Here \(\Lambda_K\) uses the outer component only.

Let \(N_{\rm out}(s)\) be the outgoing exterior sphere Dirichlet-to-Neumann map, using the same increasing radial derivative. It depends continuously in \(H^{1/2}\to H^{-1/2}\) on positive \(s\), as follows also from the outgoing spherical harmonic solution. The true total trace solves
\[
  (\Lambda_j(s)-N_{\rm out}(s))\varphi_j
          =\partial_r p_{s,d}-N_{\rm out}(s)(p_{s,d}|_{S_R}).       \tag{5}
\]
The limiting map for \(K\) is invertible. Its kernel glues to a homogeneous outgoing solution in \(G_K\) with zero wall trace and hence is zero. For any prescribed jump \(g\in H^{-1/2}(S_R)\), solve the usual outgoing Dirichlet problem in \(G_K\) with compactly supported source \(g\,dS_{S_R}\) for \(-\Delta-s^2\). This source belongs to \(H^{-1}_{\rm comp}\) by the interior trace theorem. Existence follows by the exterior variational problem on a still larger ball with outgoing sphere condition (Gårding inequality, compact embedding, and uniqueness by Rellich). The two traces across \(S_R\) coincide in \(H^{1/2}\), while the interior radial derivative minus the exterior radial derivative equals \(g\) by the weak equation. This supplies a preimage. The inverse norms are bounded on the compact interval by continuity. Equations (4) and (5) give uniform convergence of the actual traces for all the indicated planes and their differentiated incidence data.

Outside \(B_R\) the scattered field is the outgoing sphere solution for \(\varphi_j-p_{s,d}|_{S_R}\). On every still larger sphere the map from that trace to the smooth Cauchy data is bounded in every smooth norm, uniformly on the compact band. The exterior Green formula there gives the asserted observation norms and a uniform \(O(1/r)\) scattered bound for large \(r\). Inside \(B_R\), on compact subsets of \(G_K\), the fixed \(E\)-projection is again the identity on restrictions. Use (2) with the now convergent boundary data and interior elliptic estimates. This proves the exterior statement. The argument also yields convergence at \(s_j\to k\) from below when \((1+s_j^2)^{-1}-\tau\ge2\delta_j>0\) for this chosen ball. It makes no assertion on frequency derivatives at the resonant endpoint.

## Comparison with the fixed outer material

For the second theorem use \(D=A,\ M=M'\) in the compression proof. A hypothetical simultaneous eigenfunction from \(E\) vanishes on the released open subset of \(M'\) by zero extension. Connectedness of \(A\setminus\bar C_j\) and unique continuation rule it out. Therefore this actual shell has no Dirichlet eigenvalue \(s^2\) on the stated right-hand frequency band for large \(j\). Equivalently one can apply strict min--max directly. If the \(\ell\)-th eigenvalues of the limiting and the enlarged shell were equal, an orthogonal combination of the first \(\ell\) limiting eigenfunctions would be an enlarged-shell eigenfunction zero on the released open set, by the same Rayleigh argument as for the sphere. All finite eigenvalues therefore strictly decrease at each opening, and spectral convergence separates the next cluster.

Should exact far fields agree, Rellich and unique continuation identify the actual fields throughout \(G_A\). The true \(C_j\) total would have zero trace on both complete boundaries of \(A\setminus\bar C_j\), and its restriction there would solve the Dirichlet eigenproblem. It cannot vanish on a nonempty open set in its connected own exterior. Such vanishing would make the incident field an entire outgoing solution, hence zero by Rellich and interior uniqueness. This contradicts the spectral exclusion.

More precisely, let \(\delta_j^A\) be the norm distance between the two shifted shell resolvents on \(L^2(A)\). If \(s_j\to k\) and the fixed outer wall matches at every index, then \(k^2\) must be a limiting shell eigenvalue. The ordered positive eigenvalues of the two compact shifted resolvents differ by at most \(\delta_j^A\) by min--max. The finite cluster converging to \(\tau\) lies strictly above \(\tau\) by the preceding strict comparison. Hence every sufficiently large such index satisfies
\[
        0<(1+s_j^2)^{-1}-(1+k^2)^{-1}\le\delta_j^A .               \tag{6}
\]
In particular any hypothetical exact detuning must approach the sealed resonance from lower frequency. The rate in (6) concerns possible exact equality and does not give a lower bound on the far-field error.

## From a visible point to exact identification of each opened solid

Suppose at the particular limiting experiment \((k,d)\) that \(y\in\partial K\) lies in the closure of the unbounded component of \(\{U_K\ne0\}\) in \(G_K\), and \(\partial_\nu U_K(y)\ne0\). Near \(y\) suppose the entire local \(C_j\)-boundary is a single smooth normal graph converging to \(\partial K\) in \(C^\infty\), with corresponding points \(y_j\to y\) where the embedded wall germs are nonanalytic. Then at each \(s_j\to k,\ s_j\ge k,\ d_j\to d\), every sufficiently large **individual** \(C_j\) is identified among all original smooth competitors by its single-plane far field.

Indeed the fixed \(E\)-functions are zero near this patch, so that the extended physical \(L^2\) fields converge there. Pull back a smaller half-chart by the graph maps. Interior and homogeneous Dirichlet boundary estimates give uniform bounds for every derivative on still smaller half-charts. The limiting pulled-back function equals \(U_K\) by the exterior convergence. Thus conormals converge, and a fixed real projection has a strictly signed derivative along the normal fibers in a common thin outer collar of \(y_j\). The whole exterior collar is nonzero. For \(K\) the corresponding connected collar belongs to the unbounded component by its accumulation at \(y\). Join a fixed point of this collar to a point on a sufficiently large exterior sphere by a compact nonzero path for \(K\). Compact exterior convergence transfers the path, and the uniform \(O(1/r)\) estimate extends it to infinity for \(C_j\). Consequently the moving collar is accessible from infinity in the physical nonzero field.

An exact competitor must avoid that collar. A path in the unbounded nonzero component cannot first meet the competitor, since by Rellich the incident totals agree up to the first hit and the competitor has zero trace. If the competitor misses \(y_j\), it gives an analytic free continuation through the point. A real projection with nonzero gradient then identifies the wall with its local analytic zero graph, impossible at the marked germ. If the competitor touches \(y_j\), the exterior collar forces an exposed equal-normal contact. The original exposed-contact theorem propagates the common oriented patch to the entire connected wall. [Exposed-contact theorem with proof](upstream-rethlas/agents/generation/data/cb3d/original.refs/17_C033_exposed_contact_full.md)

For example, one may take any number of identical sealed balls of radius \(\pi/k\), which give a limiting \(k^2\)-eigenspace of the chosen multiplicity. Put them well inside a sufficiently large sphere. Its nonzero exterior is connected at every \(ka\), and it has a point with nonzero complex conormal by boundary unique continuation. A sufficiently small smooth perturbation introducing a nonanalytic germ there preserves the accessibility and nonzero derivative by the compact-path and collar argument, using ordinary smooth fixed-domain forward continuity. Construct a strictly interior candidate by a small inward parallel offset of the outer wall and by cutting cavities and narrow smooth tubes joining them to the outside, with the tube mouths away from the marked germ. Parallel transport preserves a nonanalytic germ, since an analytic parallel wall would have an analytic inverse parallel offset. The tubes can follow a fixed smooth embedded tree with branches separated away from their joins. Smooth the joins by further removal, with all dimension changes tending to zero. The complement of these ball cavities and a regular neighborhood of a tree joining them to the outer boundary has connected material and complete connected wall. Equivalently join the balls by successive disjoint narrow tubes, including one to the outer boundary. Each such operation merges two boundary components, and the resulting indented ball has connected interior. The entire physical exterior is connected. On every compact subset of the interior of \(M\) away from the arcs the material is eventually present. The arcs have volume zero. A bounded-energy weak limit is consequently zero almost everywhere in the limiting material and has zero trace on its smooth interfaces. This proves weak closure in both the recording ball and the comparison shell. Strong recovery follows from inclusion of the limiting spaces. These examples satisfy the two stated Mosco assumptions. [Connected physical nonzero set for a nonaxial rotation symmetry, applicable to a sphere with an axis transversal to \(d\)](stable-connected-nonzero-sets.md)

The ordering \(\bar C_j\subset M\) distinguishes this operator argument from a room retuned across the limiting size to place an eigenvalue exactly at \(k^2\) in each individual comparison shell. Earlier constructions give genuine finite-stage doublets with real analytic candidates and far-field convergence. The present proof treats the one-sided geometry, including a sealed-room multiplicity invisible in an ordinary bounded-resolvent argument. General injectivity of one plane against all complete smooth obstacles remains open. [Tuned finite comparison shells](fixed-sphere-resonant-asymmetric-interior-near-equality.md) | [Earlier singular-limit necessity](singular-cavity-limits-original-matches.md)
