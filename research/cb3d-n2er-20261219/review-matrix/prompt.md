Run_id: 20261219T064311Z_f08e8d9153b9. Statement: Fix any $k>0$, a real unit direction d and the single incident field $e^{ikd\cdot x}$ with coefficient one. Let A and B be nonempty bounded connected open materials, each with compact connected embedded one-sided full smooth boundary and connected exterior, $\bar A\subset B$. Suppose A is a body of revolution about a line parallel to d meeting its open material. Use exterior Helmholtz totals with zero full Dirichlet trace and Sommerfeld outgoing scattered parts, and the full complex far amplitude in $e^{ikr}/r$ convention. Equality of the far fields implies B is coaxial and meets the axis, and the shell has at least one lower axial Dirichlet eigenvalue, counting multiplicity below $k^2$. If the full real axial shell eigenspace at $k^2$ is two-dimensional, equal far fields require (3)–(7) and the ordered tests of Lemma 4 with one common Q. These tests and the feasibility and exclusion consequences of Lemmas 2–3 apply at both real ranks of the shell pressure transform. In particular a nonzero determinant of either wall's $D^r$ or $D^z$ or of their sum excludes a match, as does $2\sqrt{\det M_B}>|J|$. None of the finite tests is asserted to suffice for physical matching. We do not conclude that two lower eigenvalues are necessary.. Proof:
# Lemma 1. Exterior radiation and calibration

## statement
Use bounded connected open materials with connected exterior and smooth compact connected embedded one-sided complete boundary. Use the Helmholtz equation in three dimensions at fixed $k>0$, zero wall trace for a physical total, incident $p=e^{ikz}$ of coefficient one, Sommerfeld outgoing scattered part with amplitude $f$ in $e^{ikr}/r$ convention. Fix a material D rotational about the z axis and meeting it in open material. In meridian coordinates $(\rho,z)$ let $\nu=(a,b)$ point from D into the exterior, $\tau=(-b,a)$, prime denote differentiation along $\tau$, $H=\operatorname{div}_\Gamma\nu$ and $dS=2\pi\rho\,ds$ for reduced integrals. Thus a sphere has $H=2/R$. In angular order m, write $\Lambda_m$ for the exterior outgoing Dirichlet-to-material-normal operator stripped of the factor $e^{im\varphi}$ and $\mathcal F_m$ for the corresponding far amplitude retaining this factor. Use smooth data with full three-dimensional regularity. Write $\Lambda_m=X_m+iR_m$ by real and imaginary parts on real reduced data, extended linearly.

The reduced operator is symmetric for bilinear pairings. On real reduced traces the following pairing is real symmetric and positive definite:
\[
 \mathcal R_m(h,l)=k\int_{S^2}\overline{\mathcal F_m h}\,\mathcal F_m l
   =\int h R_m l\,dS.                                                \tag{1}
\]
The physical pressure $q=\partial_\nu U_D$ satisfies
\[
 \Lambda_0(bq)=-H bq+a q'-ikq,\qquad
 \Lambda_1(aq)=-H aq-bq'.                                           \tag{2}
\]

## proof
We use the classical exterior Dirichlet theorem for smooth bounded obstacles with connected exterior: each smooth Dirichlet value has a unique smooth-up-to-the-wall Sommerfeld outgoing solution and zero far amplitude forces that solution to vanish (Rellich uniqueness). This applies regardless of the interior spectrum. Exterior Green representation on a free enclosing sphere gives differentiable outgoing asymptotics. Reflection across a vertical plane exchanges orders m and $-m$ with the same reduced operator. In Green's bilinear identity use opposite orders; the outgoing terms at infinity cancel, giving reduced symmetry with weight $dS$. In the sesquilinear identity use equal orders. For any complex h,
\[
 \Im\int\bar h\Lambda_m h\,dS=k\|\mathcal F_m h\|_2^2 .
\]
Here the exterior domain has inward-to-material normal on the wall. Polarization gives the form of $(\Lambda_m-\Lambda_m^*)/(2i)$, which by reduced symmetry equals $R_m$. This proves also the reality assertion for real h,l. Positivity follows by Rellich and the trace, without a uniform positive lower bound in infinite dimension.

On a zero wall $\nabla U=\nu q$, $U_{\nu\nu}=-Hq$ and the Hessian on $(\nu,\tau)$ is $q'$. Resolve $e_z=b\nu+a\tau$ and $e_\rho=a\nu-b\tau$. The fields $(\partial_z-ik)U$ and $(\partial_x+i\partial_y)U$ are outgoing since the derivatives indicated kill p. Their traces and normal derivatives give (2), with the factor $e^{i\varphi}$ removed from the second pair. The far amplitudes are $ik(\mu-1)f$ and $ik(\omega_1+i\omega_2)f$, $\mu=\omega_z$. Cartesian smoothness gives the polar interpretation. Thus
\[
 -\int ab\Im(\bar q q')\,dS=k^3\int(1-\mu^2)|f|^2,\quad
 \int(ab\Im(\bar q q')-kb|q|^2)\,dS=k^3\int(1-\mu)^2|f|^2,
\]
where far integrals are on the whole sphere. There is no half factor in the first identity. The transverse derivative still kills any added reverse plane. The longitudinal operator on $\beta e^{-ikz}$ leaves $-2ik\beta e^{-ikz}$, which is not outgoing for $\beta\ne0$. Neither the transverse equation nor homogeneous trace tests fix the incident amplitude.

# Lemma 2. Common complex line on the doublet

## statement
Assume strict nesting $\bar A\subset B$ of the coaxial materials of Lemma 1. Let the axial Dirichlet eigenspace on $\Omega=B\setminus\bar A$ at $k^2$ have real basis row $\Phi=(\phi_1,\phi_2)$. Use material normals on both walls. On each wall take
\[
 r_i=\partial_\nu\phi_i,\quad h_i=a r_i,\quad g_i=-Ha r_i-b r_i',
 \qquad t_i=b r_i,\quad w_i=-Hb r_i+a r_i'.
\]
Use matrices, with the test in the first slot,
\[
 M_{ij}=\mathcal R_1(h_i,h_j),\quad K_{ij}=\mathcal R_0(t_i,t_j),\quad
 (B_0)_{ij}=\int b r_i r_j\,dS,
\]
\[
 L_{ij}=\int h_i(X_1h_j-g_j)\,dS,\qquad
 T_{ij}=\int t_i(X_0t_j-w_j)\,dS,\qquad
 J=\int(h_1g_2-h_2g_1)\,dS .
\]
Then M and K are positive definite, $B_0,J$ are wall independent, $L_{12}-L_{21}=-J$, $T_{12}-T_{21}=J$. If the physical far fields agree, $u=U_A|_\Omega=\Phi c$ with $c=x+iy,\ C=[x,y]$ nonsingular, and on both walls
\[
 D^r c=0,\quad D^z c=0,\qquad D^r=L+iM,\quad D^z=T+i(K+kB_0).       \tag{3}
\]
Existence of such c for these finite equations is equivalent to
\[
 Q_A=Q_B=Q,\quad Q_D=-M_D^{-1}L_D,\quad Q^2=-I,\quad
 T_D+(K_D+kB_0)Q=0\quad(D=A,B).                                     \tag{4}
\]
This recovers a common complex line only.

## proof
The shell is connected: from any point one may follow a path in the connected exterior of A to infinity until first exit through B, reaching a connected inner collar of its wall. Axial eigenfunctions solve the full equation by rotational averaging of tests, and are smooth by boundary regularity. On either wall each of a,b is nonzero on some open patch (consider a point of maximal radius and one of maximal height). A linear combination of the h traces vanishing identically gives zero Cauchy data on an open patch. Extension by zero through that patch and elliptic continuation kill the mode. The same applies to t, proving both strict definiteness assertions.

Green's identity for $\phi_i,\partial_z\phi_j$ gives the same $B_0$ on both walls since the shell normal on A is $-\nu_A$. Apply the identity also to $e^{-i\varphi}\partial_\rho\phi_1$ and $e^{i\varphi}\partial_\rho\phi_2$, smooth Cartesian derivatives solving Helmholtz with reduced jets $(h_i,g_i)$. This yields wall independence of $J=-\int ab(r_1r_2'-r_2r_1')\,dS$. The corresponding bracket of $(t_i,w_i)$ is $-J$. Symmetry in Lemma 1 gives both skew formulas.

Rellich and continuation give equality on the entire exterior of B, hence $U_A=0$ on its wall with matching derivative. Rotational symmetry of the total follows by uniqueness. A vanishing nonzero real projection in the shell would vanish in the exterior of A, contradicting the unit plane on a remote axial ray plus a decaying correction. Thus C is invertible. Test (2) with $h_i,t_i$, respectively. In the second matrix the extra term is $ik\int t_i r_j\,dS=ik(B_0)_{ij}$. In particular $D^r+D^z$ is the compression with tests $r_i$ of the operator
\[
 N v=a\Lambda_1(av)+b\Lambda_0(bv)+Hv+ikbv .
\]
The tangential terms cancel. The sum is complex symmetric; ignoring the individual skew parts earlier would lose information.

Writing $Qx=-y,\ Qy=x$ gives $Qc=ic$. Equating real and imaginary parts in (3) gives $L=-MQ$ and $T=-(K+kB_0)Q$. Conversely a real Q squaring to $-I$ has a one-dimensional complex eigenspace for $i$, and its nonzero vectors have independent real and imaginary parts. They solve (3) under (4). No longitudinal inversion is needed. For real two by two matrices the square condition is equivalent to trace zero and determinant one by Cayley-Hamilton and the absence of real eigenvalues in the forward direction. In particular
\[
 \det D^r=\det L-\det M+i\,\operatorname{tr}(\operatorname{adj}(M)L)
\]
must be zero. Under $\Phi\mapsto\Phi S$ all the paired matrices transform by $S^t(\cdot)S$, $J\mapsto(\det S)J$, $c\mapsto S^{-1}c$ and $Q\mapsto S^{-1}QS$. These are projected tests, not reconstruction of full Cauchy data.

# Lemma 3. Energy, feasibility and a two-wall difference

## statement
Under (3) put $\delta=\det C$, $\sigma=\operatorname{sgn}\delta$, $E_0=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$. Then
\[
 G=CC^t/|\delta|=-\sigma Q E_0>0,\qquad\det G=1,\qquad
 \operatorname{tr}(GM_D)=\sigma J=|J|,\quad
 \operatorname{tr}(G(K_D+M_D+kB_0))=0.                              \tag{5}
\]
For any $s\in[0,1]$, with $M_s=(1-s)M_A+s M_B$, necessarily
\[
                   2\sqrt{\det M_s}\le |J| .                       \tag{6}
\]
The difference $Z=D_B^r-D_A^r$ is complex symmetric with entrywise imaginary part $M_B-M_A$. It kills the same c. Analogous claims apply to $D_B^z-D_A^z$ with imaginary part $K_B-K_A$.

## proof
Indeed $Q=CE_0C^{-1}=\sigma GE_0$. For any matrix U the 12 minus 21 entry of $U E_0$ is its trace. Use Lemma 2 on the two equations $L=-\sigma MGE_0,\ T=-\sigma(K+kB_0)GE_0$ and strict positivity. Thus the sign choice in $G=-\sigma Q E_0$ must make G positive and is fixed by J. When the basis changes, $\sigma$ and J change orientation together and $G\mapsto|\det S|S^{-1}GS^{-t}$. For the physical mode, the two outgoing fluxes of Lemma 1 equal $|\delta|\operatorname{tr}(GM_D)$ and $|\delta|\operatorname{tr}(GK_D)$, respectively. These computations use the new auxiliary far fields of separate real traces. The fluxes of actual derivatives alone do not give their separate Gram entries.

Inequality (6) is arithmetic-geometric mean for $M_s^{1/2}GM_s^{1/2}$. Equality forces $G=\sqrt{\det M_s}\,M_s^{-1}$. For either M or K, orthogonally projecting the full far amplitudes onto any finite complex subspace and taking the real part of their k-weighted Gram gives a positive semidefinite lower bound, since real quadratic forms lose exactly the squared norm of the omitted projection times k. The determinant is monotone on this cone (use conjugation by the smaller matrix's inverse square root and continuity). Convex combinations preserve the bounds; differences need not. Numerical estimates require certified error control.

For completeness the following solves the remaining feasibility question for (5) alone. Reject $J=0$. In the three-dimensional space of real symmetric matrices form
\[
 \mathcal H=\operatorname{span}\{M_A-M_B,K_A-K_B,K_A+M_A+kB_0\}.
\]
A nonzero positive semidefinite member contradicts orthogonality to G. More explicitly set $P=M_A^{1/2}GM_A^{1/2}$. The conditions are $\operatorname{tr}P=|J|$, $\det P=\det M_A$, and orthogonality to every $M_A^{-1/2}H M_A^{-1/2}$ for $H\in\mathcal H$. Parametrize
\[
 P=\begin{pmatrix}|J|/2+u&v\\v&|J|/2-u\end{pmatrix}.
\]
The linear constraints give an affine subset of the $(u,v)$ plane. An inconsistent system or negative squared radius $r^2=J^2/4-\det M_A$ rejects. Otherwise intersect that subset with the circle of radius r, including radius zero. For a point require exact norm r, for a line require distance at most r (equality gives tangency), and for the plane every radius works. Positive trace and strictly positive determinant ensure strict positivity; a cone boundary point cannot enter. In dimension zero of $\mathcal H$ one gets the plane; in dimensions one and two, if consistent, respectively a line or point (a dependent trace equation would contradict $J\ne0$). In dimension three no solution exists. This resolves joint feasibility without assigning separate G's.

An algebraic check takes $J=4$, $M_A=\operatorname{diag}(1,4)$, $M_B=\operatorname{diag}(4,1)$, $K_D=M_D$, $k B_0=-16 I/5$. At each wall take $G_D=2M_D^{-1}, Q_D=G_DE_0, L_D=-M_DQ_D,\ T_D=-(K_D+kB_0)Q_D$. Both pass individually including the skew formulas, but their midpoint in (6) gives $5>4$. This is a test of the algebra only.

Finally Green's first identity on the shell gives, for $p_i=\partial_\rho\phi_i$,
\[
 Z_{ij}=\left[\int_{\partial D}h_i\Lambda_{D,1}h_j\,dS\right]_{A}^{B}
 -\int_{\Omega}\left(\nabla_{\rho,z}p_i\cdot\nabla_{\rho,z}p_j+
                       (\rho^{-2}-k^2)p_i p_j\right)\,dx .
\]
Here $[\,]_{A}^{B}$ denotes B minus A, $dx$ includes the radial Jacobian. Opposite angular factors account for $\rho^{-2}$; regularity at the axis follows from the Cartesian derivatives. For the longitudinal difference use $\partial_z\phi_i,t_i,\Lambda_{D,0}$ instead, omit $\rho^{-2}$ and cancel $ikB_0$. The symmetry and imaginary parts follow. A definite imaginary part in either difference excludes even a complex null vector by the Hermitian quadratic form, so implies nonzero determinant. Any nonzero determinant excludes matching. In complex rank one a kernel generated by a real vector excludes (3); a nonreal kernel must be the same as the one in (4). A zero difference gives no further test. Cancellation of the longitudinal term does not identify the prescribed plane.

# Lemma 4. Ordered first cross block

## statement
Use Lemma 2. For $P_0=\partial_\rho$, $P_1=k^{-1}\partial_z\partial_\rho$ applied to axial modes, write $h_i^P,g_i^P$ for the trace and material derivative of $P\phi_i$ in order one. Use the definitions of $M,J$ with these traces for $P=P_0+sP_1,\ s\in\mathbb R$. Under matching,
\[
     \operatorname{tr}(GM_D[P])=\sigma J[P],\qquad
     J[P]=J[P_0]+s^2J[P_1].                                        \tag{7}
\]
The second identity needs no matching. For $P,Q'$ individually chosen from the two operators define ordered blocks
\[
 A(P,Q')_{ij}=\int h_i^P (X_1 h_j^{Q'}-g_j^{Q'})\,dS,\qquad
 B(P,Q')_{ij}=\mathcal R_1(h_i^P,h_j^{Q'}).
\]
Then $A(P,Q')+B(P,Q')Q=0$ under matching, with Q exactly as in (4).

## proof
The derivative waves in order one are outgoing for the physical total, since the transverse derivative kills p. The complex matrix $A(P,Q')+iB(P,Q')$ therefore kills c. Equating parts in the basis C proves the assertion, with no symmetry assumed between its rows and columns and no inversion. Apply the skew and trace argument of Lemma 3 for $P=Q'$ to obtain (7). Equivalently the outgoing amplitude is $ik(\omega_1+i\omega_2)(1+is\mu)f$ and its squared modulus has no linear term.

To see the shell cancellation without any radiation assumption, take a smooth separating surface just inside B in the shell. Integrate the bilinear Green bracket of the negative and positive angular lifts of the transverse derivatives on this surface. Translation of the surface by a small constant multiple of $e_z$ leaves the bracket unchanged, by divergence zero in the swept collar (or the divergence theorem between each translate and B). Differentiating under translation gives the two cross terms with the same sign and sum zero. Move back to B or A by Green's identity. Thus the linear identity on the shell is automatic; on the exterior the cross coefficient of $\operatorname{tr}(GM_D[P])$ must be zero for that same G. In the ordered blocks the shell bracket is the one already tested by differential Green identities. The individual exterior extensions from the separate real boundary traces enter before combining columns. No claim of independence of every added row is needed.

# Theorem. Fixed-geometry obstructions using both separate exterior problems

## statement
Fix any $k>0$, a real unit direction d and the single incident field $e^{ikd\cdot x}$ with coefficient one. Let A and B be nonempty bounded connected open materials, each with compact connected embedded one-sided full smooth boundary and connected exterior, $\bar A\subset B$. Suppose A is a body of revolution about a line parallel to d meeting its open material. Use exterior Helmholtz totals with zero full Dirichlet trace and Sommerfeld outgoing scattered parts, and the full complex far amplitude in $e^{ikr}/r$ convention. Equality of the far fields implies B is coaxial and meets the axis, and the shell has at least one lower axial Dirichlet eigenvalue, counting multiplicity below $k^2$. If the full real axial shell eigenspace at $k^2$ is two-dimensional, equal far fields require (3)–(7) and the ordered tests of Lemma 4 with one common Q. These tests and the feasibility and exclusion consequences of Lemmas 2–3 apply at both real ranks of the shell pressure transform. In particular a nonzero determinant of either wall's $D^r$ or $D^z$ or of their sum excludes a match, as does $2\sqrt{\det M_B}>|J|$. None of the finite tests is asserted to suffice for physical matching. We do not conclude that two lower eigenvalues are necessary.

## proof
Translate the origin to the point on the axis at height $d\cdot x=0$, rotate to $d=e_z$, and use outgoing uniqueness to get axial symmetry of $U_A$. Rellich and continuation give equality outside B. Thus the rotation generator annihilates the exterior total on B's side. The pressure is nonzero on a dense subset of the wall since an open patch of zero Cauchy data would give a zero exterior solution by extension and continuation, impossible for the unit incident plane. The generator is therefore tangent on a dense set and hence everywhere. Its flow preserves the compact wall and its bounded side. Containment gives open axial intersection. As in Lemma 2 the shell is connected and the real and imaginary components are linearly independent axial Dirichlet modes. The Dirichlet ground state on a bounded connected smooth domain is simple and positive, hence axial by rotational invariance and positive normalization. This forces at least one lower value. If the eigenspace is two-dimensional apply Lemmas 1–4. The sum obstruction uses the same nonzero c in both equations. No inverse of an interior or single-layer boundary problem at resonance has been used.


Use AGENTS.md to verify the above proof for the statement.