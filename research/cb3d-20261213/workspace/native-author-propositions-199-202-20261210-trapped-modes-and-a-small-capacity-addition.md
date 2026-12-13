# Native author snapshot of propositions 199–202

Statements and proofs from the ongoing native generation, pending separate independent verification.

# Proposition 199. Which trapped modes survive retuning the rooms

## statement

Use \(h,L,Z,X\) and the outer forcing of Proposition 198. The true hard spaces \(X_n\) may now vary without ordering. Suppose each weak cluster point of a bounded sequence from \(X_n\), also along subsequences, belongs to \(X\), and the elements of \(X\) which belong to every sufficiently late \(X_n\) are dense in \(X\). If \(Z\subset X_n\) for all sufficiently large \(n\), the exterior response still converges to that on \(X\) for each prescribed outer forcing, uniformly on compact families of forcings. In particular, in a smooth limiting configuration with separate ordinary closed rooms, keeping every resonant room free of material suffices under these two convergence conditions.

## proof

Set \(N_n=X_n\cap Z^\perp\cap(LZ)^\perp\) and \(N=X\ominus Z\). The first hypothesis gives the weak upper inclusion for \(N_n\). For \(v\in N\), approximate it by eventual tests in \(X\) and subtract their \(Z\) projections. These tests still lie in every sufficiently late \(X_n\) and are orthogonal to \(LZ\) since \(LZ\perp X\). A diagonal sequence gives the strong lower inclusion. Hence \(P_{N_n}\to P_N\) strongly by the variational characterization of orthogonal projections.

Decompose the physical field \(u_n=z_n+v_n\) by the fixed projection on \(Z\). Testing by \(Z\) gives \(v_n\perp LZ\), using \(Lz=L^*z\) and \(f|_Z=0\). Testing next by \(N_n\) eliminates the possibly large \(z_n\) and leaves
\[
 v_n=(I-P_{N_n}J)^{-1}P_{N_n}f,\qquad J=I-L .
\]
The inverses on the ambient space converge in operator norm by compactness of \(J\) and invertibility on the limiting complement. Applied to \(f\), the expression converges strongly, uniformly for \(f\) in a compact set. The exterior trace of \(z_n\) vanishes. In a separated smooth limiting room, zero extensions of its Dirichlet eigenfunctions belong to the approximating spaces if the material never enters that room. The domain assumptions still matter. In an abstract three-dimensional Hilbert space with orthonormal \(z,v,w\), let \(Lz=w,Lw=z,Lv=v\), \(X=\operatorname{span}(z,v)\), \(X_n=\operatorname{span}(z,v+\epsilon_n w)\), and \(f=v\). Testing by \(z\) forces the coefficient on \(v+\epsilon_n w\) to vanish at every finite stage. At the limit the response on \(v\) is \(v\). The eventual-test density excludes this loss of a test direction. Native record 72-KP2.

# Proposition 200. A quantitative test when material enters a resonant room

## statement

Keep the two convergence assumptions of Proposition 199 and allow \(Z\) to meet the varying material. Write \(P_n=P_{X_n}\), \(R_n=P_n|_Z\), \(E_n=(I-P_n)|_Z\), \(Q_n=P_{X_n\ominus P_nZ}\), \(W_n=Q_nL|_Z\), \(G_n=W_n^*W_n\), and \(B_n=R_n^*LR_n\). Assume \(Z\ne0\) and \(W_n\) injective for late \(n\), and put \(\sigma_n=\lambda_{\min}(G_n)^{1/2}\). If \(\|E_n\|=o(\sigma_n^2)\), the exterior fields converge to the ordinary limiting response. More generally, if \(\|E_n\|/\sigma_n\to0\), any subsequence with far-field discrepancy bounded away from zero satisfies
\[
 s_{\min}(G_n^{-1/2} B_n G_n^{-1/2}-I)\longrightarrow0 .
\]

## proof

The projections \(Q_n\) converge strongly to the projection on \(V=X\ominus Z\). Consequently \(A_n=Q_nL|_{\operatorname{Ran}Q_n}\) have uniformly bounded inverses and \(A_n^{-1}Q_n f\to v_\infty\) for fixed \(f\), by compactness as in Proposition 199. Unit vectors in \(\operatorname{Ran}W_n\) tend weakly to zero. Indeed any weak limit lies in \(V\). Every eventual test \(x\in V\) belongs to \(\operatorname{Ran}Q_n\) eventually because \(\langle x,P_n z\rangle_h=\langle x,z\rangle_h=0\). It annihilates \(W_nZ\) there, since \(LZ\perp X\). Such tests are dense in \(V\). To enforce orthogonality to \(Z\) in an eventual approximation, use a fixed set of eventual tests with invertible pairing matrix against a basis of \(Z\). Thus \(A_n^{-1}\) differs from the identity by \(o(1)\) on the unit ball of \(\operatorname{Ran}W_n\).

In coordinates \(u_n=R_n c_n+v_n\) the coupling blocks are \(D_n=Q_nLR_n\) and \((D'_n)^*\), where \(D'_n=Q_nL^*R_n\). Both differ from \(W_n\) by \(O(\|E_n\|)\), since \(L|_Z=L^*|_Z\). The reduced matrix on \(Z\) is \(B_n-(D'_n)^*A_n^{-1}D_n\). Conjugating its second term by \(G_n^{-1/2}\) gives \(I+o(1)\) because \(W_nG_n^{-1/2}\) is an isometry onto \(\operatorname{Ran}W_n\). The scaled right side \(G_n^{-1/2}[R_n^*f-(D'_n)^*A_n^{-1}Q_n f]\) tends to zero. This uses \(f|_Z=0\) and weak vanishing of the normalized ranges. Away from the displayed singularity, \(\|G_n^{1/2}c_n\|\to0\). Hence \(D_n c_n\to0\) and \(E_n c_n\to0\), and the field after subtraction of \(c_n\in Z\) converges to \(v_\infty\) in the housing. Finally \(\|B_n\|=O(\|E_n\|)\) by \(LZ\perp Z\), which proves the sufficient smallness condition. Native record 72-KP3.

# Proposition 201. The true conormal modes seen through a strongly loaded window

## statement

In a strict nested or transversely crossing geometry take a connected genuine private room \(W\) adjoining the unbounded common exterior \(E\). Open a smooth window \(O\) compactly inside a separating face, or a finite union of such windows, and keep the remaining boundary hard. Write \(\nu\) from \(W\) to \(E\) and \(q=\partial_\nu U_E\) for the hard exterior under the prescribed plane. Let \(b_i=\partial_\nu\phi_i\) on \(O\) for an orthonormal real basis of the \(k^2\) Dirichlet eigenspace in \(W\). Take \(a>0\) on \(O\) with smooth flat taper at its edge, and \(H=L^2(O,a^{-1}dS)\). In the smooth strict case the full outer wall is allowed with \(a=1\). Let \(C=\sum_i(a b_i)\otimes(a b_i)\), \(Q=a q\), and \(P_\eta\) be the projections for the distinct positive eigenvalues \(\eta\) of \(C\).

Impose continuity of the field across \(O\), a positive derivative jump \(\partial_\nu u_E-\partial_\nu u_W=s a^{-1}u\), and positive constant potential \(v=\eta/s+\tau/s^2\) in \(W\). For each real \(\tau\) the full column tends as \(s\to\infty\) to
\[
 F_E+B_E f_{\eta,\tau},\qquad
 f_{\eta,\tau}=[P_\eta T P_\eta+(\tau/\eta)I]^{-1}P_\eta Q
      \quad\hbox{on }P_\eta H .
\]
Here \(B_E\) is the actual outgoing Poisson far field for a Dirichlet value on the window, and \(T\) is the regular part of the room Dirichlet-to-Neumann form minus the outgoing exterior form. With \(b=k/(16\pi^2)\),
\[
 \frac b\pi\sum_{\eta>0}\frac1\eta
        \int_{\mathbb R}\|B_E f_{\eta,\tau}\|_2^2\,d\tau
       =\sum_{\eta>0}\|P_\eta Q\|_H^2\le\int_O a|q|^2 .
\]
Every genuine match exhausts the right side on each window. Conversely, exhaustion on increasing windows covering every separating face of each private room, on both genuine sides, implies equality of the physical columns.

## proof

All data are smooth on the closure of each interior window. Use zero-extended \(H^{1/2}\) traces on it, denoted by \(X_O\), with the further weighted norm when forming the sheet energy. The vectors \(a b_i\) belong to the form domain by tapering. Green's identity gives \(v\int_Wu\phi_i=-\int_O f b_i\) for common trace \(f\). The complementary discrete Dirichlet resolvent is regular near zero, so the jump equation takes the form
\[
 [sI-v^{-1}C+T+O(v)]f=Q .
\]
The remainder is in the form norm \(X_O\to X_O^*\), by a fixed lifting and the regular resolvent. The real part of \(T\) controls \(c\|f\|_{X_O}^2-C_0\|f\|_H^2\). This follows by comparison with coercive interior and exterior extension energies for \(-\Delta+1\), using compactness of the lower-order volume terms and the fixed outer free collar. Its imaginary part satisfies \(-\operatorname{Im}\langle f,Tf\rangle=b\|B_Ef\|^2\) by the outgoing flux. This is strictly positive for \(f\ne0\) by exterior uniqueness. Pairings here are linear in the second argument.

Decompose off the finite-dimensional range of \(C\). On its complement the form is coercive with the additional \(s\|f\|_H^2\) term. For a bounded finite-dimensional component its complementary solution is bounded in \(X_O\) and tends to zero in \(H\), hence weakly in \(X_O\). Retesting its equation gives strong convergence there. The finite Schur correction therefore tends to zero. On the other eigenspaces of \(C\) the leading matrix \(s(I-C/\eta)\) is invertible of size \(s\). The remaining compression is the stated strictly dissipative matrix plus \(o(1)\). This proves convergence of the far fields. Finite bounded sheet strengths approximate the tapered one by truncating \(a^{-1}\) at each fixed \(s,v\). The positive forms converge on the intersection of the trace and weighted spaces, using compactly supported window tests and edge cutoffs there. An outgoing homogeneous limit vanishes in \(E\) and has both zero trace and conormal on \(O\) in \(W\), so the truncations have the same exterior limit.

Put \(D=P_\eta T P_\eta,\ h=P_\eta Q\). For real \(x\), \(\operatorname{Im}\langle h,(D+x)^{-1}h\rangle=b\|B_E(D+x)^{-1}h\|^2\). All poles as a function of \(x\) lie in the upper half-plane. The coefficient at infinity is \(\|h\|^2/x\), so the lower semicircle gives the integral \(\pi\|h\|^2\). Substitution gives the formula. At a match the genuine private restriction is an eigenfunction with conormal \(q\). Conversely saturation on each increasingly large window supplies such an eigenfunction there. A fixed open subwindow determines it uniquely by boundary Cauchy uniqueness, so it has the correct conormal on all separating faces of that room. The true exterior solution now glues to these room solutions on each complete own fluid. Its own wall is Dirichlet and seams on that wall introduce no interior source. Own-exterior uniqueness gives the asserted match. The window responses are mathematical comparisons. Native record 72-KP4.

# Proposition 202. A local hard addition of vanishing capacity can change the full far field by a fixed amount

## statement

In a smooth strict gap \(W=B\setminus\bar A\) let \(V\) be the space of outer conormals of its full \(k^2\) Dirichlet eigenspace and \(P_V\) the \(L^2(\partial B)\) projection. Assume \(P_Vq\ne0\), \(q=\partial_\nu U_B\). For any \(x_0\in W\) there are nested original hard bodies \(C_\epsilon\subset C'_\epsilon\Subset B\), containing \(A\) and identical outside \(B_\epsilon(x_0)\), such that \(F_{C_\epsilon}\to F_B\) while
\(\liminf\|F_{C'_\epsilon}-F_{C_\epsilon}\|_2>0\) for the prescribed plane. The added material has capacity at most \(4\pi\epsilon\). The hypothesis holds for every hypothetical strict original match. At each prescribed \(k,d\) it also holds unconditionally for concentric radii \(a,b=a+\pi/k\).

## proof

Choose an interior ball \(P\Subset B_\epsilon(x_0)\) and use bulk potential \(v\mathbf1_P\) in Proposition 201 with the entire outer wall. On the room eigenbasis \(M_{ij}=\int_P\phi_i\phi_j\) is positive definite by continuation. The pole is now given by \(-C_P/v\), where \(C_P=\sum b_i(M^{-1})_{ij}b_j^*\). This follows by eliminating the complementary uniformly invertible Dirichlet block, which changes the \(vM\) eigenvalue block by \(O(v^2)\). Its conormal range remains \(V\). At \(v=0\) solvability requires the trace orthogonal to \(V\), and coercivity there as \(s\to\infty\) gives the limiting hard field \(F_B\).

Within each center eigenspace of \(C_P\), diagonalize the Hermitian real part of its compressed regular operator. Some unit vector in the resulting basis of \(V\) pairs with \(q\) in modulus at least \(\|P_Vq\|/\sqrt{\dim V}\). Cancel its real eigenvalue by the real detuning \(\tau/\eta\). Pairing the critical equation with that vector gives
\[
 \|B_E f_{\eta,\tau}\|
 \ \ge\
 \frac{\sigma_{\min}(B_E|_V)\|P_Vq\|}
 {\sqrt{\dim V}\, b_0\|B_E|_V\|^2},\qquad b_0=\frac{k}{16\pi^2}.
\]
Injectivity of Poisson radiation makes this positive independently of \(P\). Select \(s\) sufficiently large after \(P,\eta,\tau\) have been fixed. For the stated balls the radial Dirichlet ground state at \(k^2\) has nonzero constant outer derivative, and every nonzero spherical degree has strictly higher energy by the angular barrier. The unit plane's degree-zero pressure never vanishes by the spherical Bessel Wronskian.

To realize both finite positive comparison problems by genuine connected solids, take surface cells of size \(h\) with areas \(A_i\asymp h^2\). Shift their separated centers inward by a fixed multiple of \(h\), and insert small hard balls of capacity \(sA_i\). Add volume balls of capacity \(vh^3\) on a cubic mesh in \(P\) only for the second body. For fixed \(s,v\) these balls are disjoint inside \(B\) for small \(h\). In disjoint surrounding balls of radius \(\kappa h\) use the harmonic corrector from zero on the hard ball of radius \(r\) to one on the protecting sphere. Its flux is \(4\pi r/(1-r/(\kappa h))\). These correctors converge to one in \(L^2\) with bounded gradient energy. Testing the perforated equation by the corrector times a smooth test gives the indicated surface and volume terms. Indeed for any bounded zero-extended \(H^1\) sequence the flux times each protecting-sphere average can be replaced by the corresponding cell integral with errors totaling \(O(\sqrt h)\) on surface cells and \(O(h)\) on volume cells. The individual difference of means is at most \(C h^{-1/2}\|\nabla u\|_{L^2(\text{enlarged cell})}\) by scaled trace and Poincaré inequalities. Enlarged cells have bounded overlap. Compact trace and volume convergence identify both terms. A normalized unbounded sequence would give a homogeneous outgoing limit ruled out by uniqueness, followed by the Gårding estimate. Thus both true far fields converge.

For each finite mesh join the surface balls to \(A\) by a finite smooth embedded tree with a thin common branch into \(P\). Join the extra balls only inside \(P\) and smooth the extra outward attachments there. As the widths shrink at fixed mesh, the scattering change tends to zero by the logarithmic zero-capacity cutoffs around finite curves, followed by the same uniqueness argument. Both smoothed solids have connected material and connected complete one-sided wall since each tube connects different components. Their own exteriors are connected. Choose the mesh and widths after each \(s,v\) to retain the strict angular lower bound. This exhibits separation for variable backgrounds; no equality of finite hard columns is asserted. Native record 72-KP5.
