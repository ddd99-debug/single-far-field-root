# Rigidity of bi-Lipschitz transport of one physical end

## Statement

Use the three-dimensional Helmholtz equation with \(k>0\). A solid is a bounded nonempty connected open material with connected compact smooth embedded complete one-sided wall and connected own exterior. Handles are allowed. Denote by \(U_D^d\) the sound-soft total on that exterior with the one prescribed unit plane \(e^{ikd\cdot x}\) and the Sommerfeld condition on the scattered part. Use \(F_D(\theta;d)\) in the convention \(s(r\theta)=e^{ikr}F_D(\theta;d)/(4\pi r)+O(r^{-2})\).

Fix any such reference \(U_0=U_D^d\). Suppose \(V\) is a smooth up to the wall Helmholtz solution in the own exterior of a possibly different solid \(C\), with zero Dirichlet data. Impose no incidence or radiation on \(V\). On the far end suppose \(\Phi\) is a bi-Lipschitz homeomorphism between neighborhoods of infinity (both contain the exterior of a ball), and
\[
 V(x)=U_0(\Phi(x))+o(1),\qquad
 |V(x)|^2=|U_0(\Phi(x))|^2+o(|x|^{-1}) .                              \tag{1}
\]
Both errors are uniform. Neither proximity to the identity nor differentiability of \(\Phi\) is required. Then:

1. There are a real unit vector \(e\) and a unit scalar \(a\) such that \(V=aU_C^e\). In particular even angular switching between incoming and outgoing parts is impossible.
2. As \(|x|\to\infty\), \(|\Phi(x)|=|x|+o(|x|)\) and \(d\cdot\Phi(x)=e\cdot x+o(|x|)\). Any locally uniform limit \(L\) of \(\Phi(Rx)/R\) on compact subsets off zero satisfies
\[
            |F_C(x/|x|;e)|=|F_D(L(x)/|x|;d)|,\qquad x\ne0.           \tag{2}
\]
Such subsequential limits exist. If \(C=D,\ e=d\) and \(V=U_0\circ\Phi\) exactly on the end, then \(a=1\).
3. Suppose two distinct original solids have matching columns for \(d\). Consider any continuous path of pairs of Helmholtz solutions on the respective own exteriors with zero full wall data and a common germ at infinity, starting at the two original totals. Assume (1) for the common end along the path with reference the initial common germ. Maps and estimates can change arbitrarily with the parameter. Then the only changes of the fields along the path are multiplication by a common scalar of modulus one. For exact end compositions the path is constant. Continuity on compact subsets suffices. This includes hidden common fluid without any matching requirement there.

Part 3 is an obstruction to obtaining new full-wall states by motion of the field. It does not assert that a distinct pair or any nontrivial path exists. In the reverse direction, an exact nonzero shell state for strict nesting with a full continuation obeying (1) would give a true plane match, after rigid rotation to the prescribed direction if needed.

## Proof

### Local form of translated interference

We include the end estimates needed from the intensity-extrema argument. Write \(r=|x|\). The geometry at infinity gives \(|\Phi(x)|\asymp r\) by the two Lipschitz bounds. In particular \(J=|V|^2-1=O(1/r)\). On the end, cutting \(V\) off in a ball and removing the outgoing field from the resulting compact source gives
\[
 V=s+H_h,\qquad H_h(x)=\langle h(\omega), e^{ik\omega\cdot x}\rangle
\]
with \(s\) outgoing from a compact smooth source and \(h\) a distribution on \(S^2\). Indeed the entire bounded remainder has Fourier transform killed by \(|\xi|^2-k^2\), so depends only on the test trace on the frequency sphere by local smooth division. The outgoing part has the usual uniform differentiated radial expansion by the explicit kernel. The entire \(H_h\) is bounded with all fixed derivatives bounded. Its squared modulus minus one is \(O(1/r)\) with compact Fourier support, so reproducing it by convolution with a Schwartz function gives \(O(1/r)\) for all fixed derivatives too. Hence the same is true of \(J\).

Write \(V=Ae^{i\phi}\) far out, where \(A>0\), using simple connectedness outside a ball. Then
\[
 \operatorname{div}(A^2\nabla\phi)=0,\qquad
                    |\nabla\phi|^2=k^2+\Delta A/A .
\]
Consequently \(\nabla\phi\) is bounded with all fixed derivatives, and \(A-1\) is \(O(1/r)\) with all fixed derivatives. Smooth cutoff extension yields \(\Delta\phi=\operatorname{div}B+g\) on all space with compact smooth \(g\) and \(B=(1-A^2)\nabla\phi\) on the end. A Newton potential for this right side has gradient \(O(\log r/r)\). For the divergence term normalize the gradient kernel by subtracting the value at a fixed target for large source distances. On differentiating, the principal value kernel of degree \(-3\) and zero spherical mean costs \(O(1/r)\) on a unit ball by subtraction of \(B(x)\), including the local multiple of \(B(x)\). The annulus \(1<|x-y|<r/2\) costs \(O(\log r/r)\). The remaining part with \(|y|\le2r\) costs \(O(r^{-3})\int_{|y|\le2r}|B|=O(1/r)\), and outside \(2r\) integrate \(O(|y|^{-4})\). The compact term has decaying gradient. The remaining harmonic gradient is bounded on all space, hence constant. The second phase identity gives
\[
 \nabla\phi=ke+O(\log r/r),\quad |e|=1,\qquad
                       \partial_e\phi-k=O(1/r).
\]
In particular \(\phi=ke\cdot x+O(1+\log^2 r)\) by integration on rays. Since \(U_0(y)=e^{ikd\cdot y}+O(1/|y|)\), (1) makes \(\phi-kd\cdot\Phi\) tend to zero modulo \(2\pi\), with one fixed multiple on a connected far end. This proves the asserted projection asymptotic.

Put \(Z=e^{-ike\cdot x}V\) and \(W=(\partial_e-ik)V\). We have
\[
 \nabla Z=O(\log r/r),\qquad W=O(1/r),\qquad
 \Delta J=2|\nabla Z|^2+4k\Im(\bar Z e^{-ike\cdot x}W).              \tag{3}
\]
The field \(W\) is outgoing plus \(H_f\) with \(f=ik(e\cdot\omega-1)h\), and \(f\in L^2(S^2)\). To see the last fact, use the pairing of \(H_f,H_g\) for smooth \(g\) against \(R^{-1}\exp(-|x|^2/(2R^2))\,dx\). It equals
\[
 (2\pi)^{3/2}\left\langle f(\omega),
 R^2\int_{S^2}e^{-k^2R^2|\omega-\nu|^2/2}\bar g(\nu)\,d\nu\right\rangle .
\]
The inside operator has bounded \(L^2\) norm by its equal integral bounds and converges on smooth functions in \(C^\infty\) to \(2\pi k^{-2}\mathrm{Id}\) by concentration, polar integration and commutation with rotations. The weighted squared norm of \(H_f\) is bounded by its decay. The formula applied to \(g\) in both slots and Cauchy-Schwarz prove the assertion by duality.

Take any sequence \(R_j\to\infty\). Along a subsequence the maps \(x\mapsto\Phi(R_jx)/R_j\) converge locally uniformly off zero to a global bi-Lipschitz homeomorphism \(L\) fixing zero, by compactness and the same argument for inverses. Indeed distances to zero are bounded above and below by fixed positive multiples of \(|x|\) up to \(O(1/R_j)\), so the limits of the inverse maps give actual inverses away from zero. The projection identity gives \(d\cdot L(x)=e\cdot x\).

After further extraction, for almost every fixed \(x\ne0\), putting \(\theta=x/|x|\), \(\rho_j=R_j|x|\), we have on each bounded \(y\)-ball
\[
 \rho_j W(R_jx+y)=
   e^{ik\rho_j+ik\theta\cdot y}A_+(\theta)
  +e^{-ik\rho_j-ik\theta\cdot y}A_-(\theta)+o_{L^2_y}(1),              \tag{4}
\]
where \(A_\pm\in L^2(S^2)\), \(A_-(\theta)=-2\pi f(-\theta)/(ik)\). For smooth \(f\) the expansion follows by integrating twice by parts in \(\theta\cdot\omega\) in the synthesis integral after averaging on latitude circles. The averages have two bounded derivatives through the endpoints by Taylor expansion in transverse polar coordinates, as odd powers average to zero. The two coefficients of the synthesis term are \(2\pi f(\theta)/(ik)\) and \(-2\pi f(-\theta)/(ik)\), and the outgoing term contributes only to \(A_+\). This gives uniform convergence on the translated balls for \(x\) on a fixed closed annulus. For \(L^2\) densities the convergence holds in squared mean on the product of the annulus and the ball by smooth approximation. Indeed changing variables from \(x\) to \(R_jx+y\) bounds the squared error due to a density change in the synthesis term by a constant times its squared \(L^2\) norm by the Gaussian bound above, with a Gaussian on the scale of the enlarged annulus. The coefficient errors satisfy the bound directly. A subsequence with summable errors on exhausting annuli and balls proves (4).

Fix such an \(x\), avoiding \(\theta=\pm e\). Write \(\Omega=L(x)/|L(x)|\). We may assume \(\Omega\ne\pm d\) and \(F_D(\Omega;d)\ne0\). The discarded cones are null because the true far field is analytic and nonzero as a function, by the compact source representation and Rellich uniqueness, and \(L\) is bi-Lipschitz. For any further subsequence we can extract again so that \(Z(R_jx)\) converges to a unit number and all the scalar exponentials at the base points in the following formulas converge. By \(\nabla Z=O(\log r/r)\), the translated \(Z\)'s tend to the same constant uniformly on compact sets. The functions \(\rho_j J(R_jx+y)\) subconverge smoothly on compact sets to a globally bounded \(J_*\) by the derivative bounds for \(J\). In (3) the first term multiplied by \(\rho_j\) tends to zero. By (4) the limiting Laplacian is the real part of two exponentials at \(k(\theta-e)\) and \(-k(\theta+e)\) with complex coefficients of moduli \(4k|A_\pm(\theta)|\). Subtract a bounded particular solution and apply Liouville to get
\[
 J_*(y)=C_0+\Re\left(B_+e^{ik(\theta-e)\cdot y}
                       + B_-e^{-ik(\theta+e)\cdot y}\right),\quad
       |B_\pm|=\frac{4|A_\pm(\theta)|}{k|\theta\mp e|^2}.             \tag{5}
\]

### A local choice of one of two slopes

On a still further subsequence the increments \(\Phi(R_jx+y)-\Phi(R_jx)\) converge locally uniformly in \(y\) to a bi-Lipschitz homeomorphism \(P\) of all space fixing zero. The inverse compactness argument applies to these increments too, since both base points escape to infinity. By (1) and the true far expansion,
\[
 J_*(y)=m(x)\cos\big(\beta+k(\Omega-d)\cdot P(y)\big),\qquad
           m(x)=\frac{|x|}{2\pi |L(x)|}\,|F_D(\Omega;d)|>0             \tag{6}
\]
for some \(\beta\). The maximum set in (6) contains a bi-Lipschitz image of a plane. In (5) both frequencies are nonzero and orthogonal. If both coefficients were nonzero the maximum set would be a countable union of lines, of zero two-dimensional Hausdorff measure. Thus exactly one is nonzero, \(C_0=0\), and its modulus is \(m(x)\). Denote its label by \(+\) or \(-\). This label depends only on \(\theta\) almost everywhere, by (4)–(5).

For the corresponding \(v_\theta=\theta-e\) or \(\theta+e\),
\[
                  (\Omega-d)\cdot P(y)=\pm v_\theta\cdot y             \tag{7}
\]
with a single sign. In fact the two phases of equal cosines agree up to sign and integral periods on each open slab between successive extremal planes of the affine phase. A sign change across a plane would give a local extremum of the phase on the left, impossible since a nonzero linear functional composed with a homeomorphism is open. Continuity and \(P(0)=0\) give (7).

### No switching on the macroscopic scale

Define
\[
 T(u)=|\Phi(u)|-d\cdot\Phi(u),\qquad
 T_0(x)=|L(x)|-e\cdot x=\lim_j T(R_jx)/R_j .
\]
For every fixed \(y\), the bounded increments \(T(R_jx+y)-T(R_jx)\) have distance tending to zero from the pair \(\{\pm v_\theta\cdot y\}\) for almost every \(x\), since every subsequence has a further limit as in (7). On compact annuli they converge weak-star in \(L^\infty\) to \(\nabla T_0(x)\cdot y\): test by a smooth function and use the backward difference quotient of that function on the macroscopic scale, then use density. By dominated convergence for the distance to the pair,
\[
        |\nabla T_0(x)\cdot y|\ \le\ |v_\theta\cdot y|
\]
almost everywhere, first for a countable dense set of \(y\), hence simultaneously for all \(y\). Therefore \(\nabla T_0=\lambda(x)v_\theta\), \(|\lambda|\le1\). This gradient is nonzero almost everywhere since \(T_0(x)=|L(x)|-d\cdot L(x)\), the differential of \(L\) is invertible almost everywhere by the two Lipschitz bounds, and only a ray is exceptional for the outer gradient.

Use coordinates \(r=|x|,\ t=e\cdot\theta\) and azimuth about \(e\). The azimuthal derivative vanishes almost everywhere. By local Lipschitz continuity, integration on circles and continuity in the remaining variables give \(T_0(x)=H(r,t)\). For \(-1<t<1\) the radial and latitude derivatives satisfy
\[
 \begin{array}{lll}
 H_t=-rH_r/(1-t),& |H_r|\le 1-t, & (+),\\
 H_t= rH_r/(1+t),& |H_r|\le 1+t, & (-).
 \end{array}                                                        \tag{8}
\]
Indeed \(\theta\mp e\) is the gradient of \(r(1\mp t)\). The radial derivative is nonzero almost everywhere, so for almost every \(t\) the label is constant for almost all azimuths there. Otherwise at almost every fixed \(r\) the same derivatives of \(H\) would obey both incompatible ratios. Write \(N\subset(-1,1)\) for the measurable set of minus latitudes up to null sets.

Since \(H(0,t)=0\), the radial bounds integrated from zero imply \(H(r,t)\le r(1+t)\) on almost every minus latitude and \(H(r,t)\le r(1-t)\) on almost every plus latitude, for every \(r>0\). Also \(H(r,t)\ge r(|t|-t)\) from the projection of \(L\). Thus \(N\) is null below \(-1/3\) and continuity gives \(H(r,-1)=2r\). Set
\[
 b(t)=(1-t)\exp\left(\int_{-1}^t
        {\bf1}_{N}(s)\left(\frac1{1+s}+\frac1{1-s}\right)\,ds\right).
\]
This is positive locally Lipschitz on \((-1,1)\), with \(b(-1)=2\). The equations (8) give \(H_t=(b'/b)rH_r\) almost everywhere. Changing coordinates to \((z,t)=(r b(t),t)\), locally bi-Lipschitz, shows \(H(z/b(t),t)\) is independent of \(t\) by absolute continuity and continuity. Its limit at \(-1\) is \(z\), so \(H(r,t)=r b(t)\).

If \(N\) had positive measure, there would be \(t_0<1\) after positive measure in \(N\), hence \(b(t)>1-t\) for every \(t>t_0\). By the plus radial bound almost every such \(t\) is then minus. Thus \(b\) is a positive constant times \(1+t\) there and stays positive through \(t=1\). This would make \(T_0\) strictly positive everywhere off zero, although \(L\) is onto and the positive \(d\)-ray has \(T_0=0\) on its preimage. This contradiction proves \(N\) null. In particular \(|L(x)|=|x|\). The argument applies to every scaling subsequence, hence the claimed uniform radial asymptotic also follows by compactness.

We have \(A_-=0\) almost everywhere. By (4) and the definition of \(f\), the original distribution \(h\) is supported at \(e\). Its synthesis is a polynomial times \(e^{ike\cdot x}\) by the structure of point-supported distributions, hence a constant times that plane by boundedness. Its modulus at infinity gives \(|a|=1\), and exterior Dirichlet uniqueness gives \(V=aU_C^e\). For this field the amplitude in (5) is exactly \(|F_C(\theta;e)|/(2\pi)\) by direct expansion. Comparing with (6) gives (2) almost everywhere in \(x\) and then everywhere off zero by continuity.

### Phase registration and the two-wall consequence

For exact end composition with \(C=D,\ e=d\), take the real lift
\[
         \alpha(x)=kd\cdot x+\arg\big(e^{-ikd\cdot x}U_0(x)\big)
\]
using small argument on the end. There \(\alpha(\Phi(x))=\alpha(x)+\gamma\) with a constant real \(\gamma\) and \(e^{i\gamma}=a\) by connectedness. Each high level \(\alpha=t\) on the end is nonempty and lies uniformly far away as \(t\to+\infty\), by the uniform \(O(1/|x|)\) phase correction and continuity on a ray. For all sufficiently large \(t\), \(\Phi\) maps this level onto the level \(t+\gamma\) on the end, since the inverse also sends large points to large points. The supremum \(M(t)\) of \(\big||U_0|^2-1\big|\) on the level therefore obeys \(M(t+\gamma)=M(t)\). It tends to zero but is nonzero for arbitrarily large \(t\), by using along one ray with \(0<d\cdot\theta<1,\ F_D(\theta;d)\ne0\) a sequence of constructive phases in the true far expansion. Thus \(\gamma=0\), as claimed.

For two distinct solids choose a label \(A\) for which \(W=G_A\setminus\overline{E}\) is nonempty, where \(E\) is the unbounded joint fluid. Such a choice exists since one material contains an open set in the other solid's own fluid. This bounded open \(W\) need not be connected. All true totals for matching directions restrict there to the Dirichlet eigenspace at \(k^2\). Indeed on its boundary they vanish by the own wall condition or by agreement from \(E\) with the other zero trace. They belong to \(H^1_0(W)\) by cutting off in shrinking distance collars: the field is bounded by a constant times the distance to the boundary there by the bounded first derivatives and a nearest segment, and the inside collar volumes tend to zero. The eigenspace is finite dimensional by compact embedding using zero extension in a ball. Any list of distinct matching directions gives linearly independent restrictions. A vanishing linear combination continues through the connected own fluid, leaving a plane sum decaying at infinity, whose large-ball mean square forces all coefficients zero.

Apply part 1 to each side of the path. The common end identifies the unit scalar and direction by the same plane-sum argument, hence gives a matching direction. The finite list of directions gives disjoint compact circles of pairs under unit scalar multiplication, so the continuous path stays on the initial circle. For exact composition use the phase registration just proved. Finally in strict nesting a continued shell mode with (1) gives a plane total on the inner exterior and zero on the complete outer wall, so restriction and exterior uniqueness give the same measured column. A common rigid rotation of both solids takes \(e\) to \(d\) while preserving all the geometric conditions.
