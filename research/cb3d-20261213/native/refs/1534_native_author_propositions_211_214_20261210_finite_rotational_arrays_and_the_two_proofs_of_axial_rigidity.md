# Proposition 211. Hard limits of finite rotational arrays at one oblique plane

## statement

Consider a sequence of scatterers in one bounded housing at the prescribed \(k,d\). Allow a hard part and a nonnegative scalar reaction of arbitrary finite strength. Suppose each scatterer, including both parts, is invariant under rotations of order \(N_n\to\infty\) about a line \(L_n\to L\), where \(L\) is nonparallel to \(d\). Continuous axial symmetry is also allowed. If their prescribed columns converge in distributions to a column of an original hard body, every hard realizer is rotational about \(L\) and is unique against every original competitor. Volume reactions may be bounded separately for each \(n\), without a common upper bound. The argument also applies to positive transmitting sheets for which the stated energy problem is well defined.

## proof

Take convergent centered frames and a common enclosing ball of radius \(R\). Transform the plane and its measured column by the corresponding rigid motion, including the known center phase. These transformations preserve distributional convergence because a convergent sequence of distributions is equicontinuous on smooth tests. Write \(P_{j,n},S_{j,n}\) for the projections of the plane and the scattered field to the cyclic character \(j\). The character contains exactly the ordinary azimuthal indices \(q\equiv j\bmod N_n\). For \(N_n>2|j|\) its lowest absolute index is \(|j|\). The Bessel series of the plane and its first derivatives give
\[
 \|P_{j,n}\|_{H^1(B_R)}\le C L_0^{|j|}/|j|! .
\]
For fixed \(j\) the projections converge in every \(C^h(B_R)\) norm to the single azimuthal component \(p_j\) of the limiting plane. Here and below constants may depend on the ball and \(k\).

Use the outgoing sphere Dirichlet-to-Neumann map \(\Lambda\) and the form
\[
 a(u,v)=\int_{B_R}(\nabla u\cdot\nabla\bar v-k^2u\bar v)
       -\langle\Lambda u,v\rangle_{\partial B_R}.
\]
On the indicated characters for \(|j|\ge j_0\), \(\Re a(u,u)\ge c\|u\|_{H^1}^2\). The angular energy costs at least \(j^2/R^2\) times the mass and the real outgoing spherical logarithmic derivatives are negative in these orders. The usual trace bound gives \(|a(u,v)|\le C\|u\|_{H^1}\|v\|_{H^1}\), with the same constants for all these characters. Extend \(S=S_{j,n}\) by \(-P_{j,n}\) inside the hard part. For trials \(w\) with this same hard value set
\[
 E(w)=\Re a(w,w)+\int|w+P_{j,n}|^2\,d\mu_n .
\]
For every test \(v\) vanishing on the hard part the weak equation is \(a(S,v)+\int(S+P_{j,n})\bar v\,d\mu_n=0\). Subtract \(w\) and test by \(v=S-w\). Coercivity, the form bound and Cauchy–Schwarz bound the product norm of \((S-w,S-w)\) in the free energy and reaction spaces by \(C E(w)^{1/2}\). The triangle inequality gives \(E(S)\le C E(w)\). Taking \(w=-P_{j,n}\) throughout the ball yields the same factorial bound on \(\|S_{j,n}\|_{H^1}\), independently of all material strengths and of the other characters.

A spherical harmonic coefficient of the outgoing far field is its trace coefficient at \(R\) divided by the spherical Hankel multiplier, up to a fixed factor of bounded modulus. Thus in degrees \(\ell\ge |q|\) with \(q\equiv j\bmod N_n\),
\[
 |f^n_{\ell q}|\le {C A^\ell\over(2\ell+1)!!}{L_0^{|j|}\over |j|!}.
\]
For each fixed \((\ell,j)\) pass to the limit at \(q=j\). For the finitely many \(|j|<j_0\) the hard limit's own compact smooth single layer gives the spherical factorial in \(\ell\). The complete criterion of references 193 and 195 now applies about the limiting oblique axis. It implies both statements for the hard realizer. Native record 72-NP2.

# Proposition 212. Repulsive mass near the limiting hard radius

## statement

In Proposition 211 suppose the approximants consist entirely of finite positive reactions \(\mu_n\). Let \(a\) be the maximum cylindrical radius of a hard realizer around \(L\), and write \(\rho_n\) for distance to \(L_n\). Then for every \(\delta>0\),
\[
 \mu_n\{|\,\rho_n-a\,|<\delta\}\longrightarrow\infty .
\]
In particular uniformly bounded mass in a fixed housing cannot approximate even one original hard column in this setting.

## proof

Write \(U_{j,n}=P_{j,n}+S_{j,n}\) and \(\gamma_{j,n}=\int U_{j,n}\overline{P_{j,n}}\,d\mu_n\). The source representation identifies this with minus the character projection of the centered measurement at the orbit of the incident direction, times the conjugate incident center phase. For every fixed sufficiently large positive \(j\), \(\gamma_{j,n}\to\gamma_j\) of the rotational hard realizer. Indeed in that character Proposition 211 bounds the tail uniformly by a convergent spherical factorial, even after summing all angular aliases in each degree. At every fixed degree only the single index \(j\) survives. Testing the true weak equation by \(S_{j,n}\) gives \(E(S_{j,n})=\Re\gamma_{j,n}\). Put \(\lambda=k|d_\perp|>0\) and \(c_j(h)=(\lambda h/2)^j/j!\). Proposition 208 gives for the hard realizer
\[
 c\sqrt{j}\,c_j(a)^2\le\Re\gamma_j\le C(1+j)^s c_j(a)^2
\]
for some fixed \(s\).

Suppose the mass stays at most \(M\) along a subsequence in the indicated collar, taking \(0<\delta<a\). Fix \(0<\epsilon<\delta/4\). Choose a radial cutoff \(\chi_i\) equal to one up to \(a-\delta/2\) and zero from \(a-\delta/4\) on. Choose \(\chi_o\) zero up to \(a+\epsilon\) and one from \(a+2\epsilon\) on. They take values in \([0,1]\). In fixed character \(j\) use, for a large integer \(m\), the trial
\[
 w=-\chi_i P_{j,n}+\chi_o(P_{j,n}/P_{m,n})S_{m,n}.
\]
For fixed \(m\), the denominator on the support of \(\chi_o\) tends in \(C^1\) to the single component of modulus \(|J_m(\lambda\rho)|\). On \(a+\epsilon\le\rho\le R\) this modulus is \(c_m(\rho)(1+O(1/m))\) for large \(m\). Its logarithmic derivatives there cost at most \(C_\epsilon(1+m)\), including the angular derivative. The quotient is therefore legal for all sufficiently large \(n\). The exact residual is
\[
 w+P_{j,n}=(1-\chi_i-\chi_o)P_{j,n}
                  +\chi_o(P_{j,n}/P_{m,n})U_{m,n}.
\]
After taking the upper limit in \(n\), the second terms of these two displays, in free \(H^1\) and reaction \(L^2\) norms respectively, cost at most
\[
 C_{j,\epsilon,\delta}(1+m)^s\,{\sqrt{\Re\gamma_m}\over c_m(a+\epsilon)} .
\]
Increasing \(s\) here is harmless. The bound follows from coercivity, the derivative estimate and \(E(S_{m,n})=\Re\gamma_{m,n}\). It tends to zero as \(m\to\infty\). The remaining trial derivative costs at most \(C_\delta(1+j)^s c_j(a-\delta/4)\). The remaining reaction residual is supported in the mass-bounded collar and costs at most \(\sqrt M\sup_{\rho\le a+2\epsilon}|J_j(\lambda\rho)|\) in the limit. Invoke Proposition 211's uniform trial estimate, in the order \(n\to\infty\), \(m\to\infty\), \(\epsilon\downarrow0\). It yields
\[
 \sqrt{\Re\gamma_j}\le C\big[C_\delta(1+j)^s c_j(a-\delta/4)
                    +\sqrt M\,c_j(a)e^{C/j}\big] .
\]
The lower hard bound grows as at least \(c j^{1/4}c_j(a)\), a contradiction. This proof places no restriction on the mass beyond the collar and uses no convergence of the low angular fields. Native record 72-NP3.

# Proposition 213. A power bound for complete walls carrying an entire physical standing quadrature

## statement

Suppose a measured original column \(F\) has an entire real quadrature in the sense of reference 413. Set \(P=k\Im F(d)/(4\pi)\). Every original hard realizer \(C\) satisfies \(P>1\) and \(k\,\operatorname{diam}(C)\le C_0 P\log(2+P)\) with an absolute constant. For any two such realizers and any \(n\perp d\), their absolute support-height difference \(\Delta\) satisfies \(k\Delta\tanh(k\Delta)\le P\).

## proof

The measured criterion is \(\zeta F(\theta)=-\overline{\zeta F(-\theta)}\) for some unit \(\zeta\). By matching the incoming and outgoing amplitudes of the real scattered quadrature, the entire field is
\[
 H(x)=\Re(\zeta p(x))+H_g(x),\qquad
 g=ik\zeta F/(16\pi^2),\qquad P=4\pi\|g\|_2^2 .
\]
Here \(\Re(\zeta p)\) on real space continues as the sum of its two antipodal planes, and the last equality is the physical optical theorem in FF4. At any \(d\)-tangent wall point \(H=\partial_dH=0\). The representers of value and \(\partial_d/k\) have squared angular norms \(4\pi,4\pi/3\) and are orthogonal. Thus \(P\ge\cos^2\phi+3\sin^2\phi\ge1\), where \(\phi=kd\cdot x+\arg\zeta\). Equality at the two opposite extrema of any transverse height would make \(g\) proportional to each of their distinct angular plane exponentials. These functions are linearly independent.

Choose a unit \(w\) with \(|w\cdot d|\le1/\sqrt2\) such that the width in \(w\) is at least \(\operatorname{diam}(C)/\sqrt2\). Take the diameter direction when it satisfies the constraint, otherwise tilt that direction to an angle of \(45^\circ\) with the nearer of the two oriented axes. Let \(e\) be the normalized projection of \(d\) onto \(w^\perp\). For each regular material slice level \(w\cdot x=t\), an extreme point of the bounded section in the direction perpendicular to \(e,w\) has \(e\) tangent to the wall. Thus \(|H_g|^2+|\partial_e H_g/k|^2\ge1/2\) at that point. Connectivity gives an interval of slicing levels and Sard's theorem gives regular choices. For large \(k\,\operatorname{diam}(C)\) select \(N\ge c k\,\operatorname{diam}(C)\) such levels with gaps at least \(1/k\). The Gram matrix for these value and derivative samples has block norms bounded by \(C4\pi/(1+k|x_i-x_j|)\). Each entry is a Cartesian derivative of order at most two of \(4\pi\sin |z|/|z|\) in \(z=k(x_i-x_j)\). Its row-sum bound gives \(N\le CP(1+\log(1+N))\), proving the diameter estimate.

For a positive support gap use reference 45 with signed contact verified in 46 and oblique direction \(e=d\), starting arbitrarily close to the higher support height. On the physical continuation the two true fields combine to give the very same entire \(H\), by the analytic identity theorem. At their common limiting contact \(b+(s+it)d\), one has \(H=0\) and \(|t|\ge\Delta-\epsilon\). The two-plane term has modulus at least \(\sinh(k|t|)\). Cauchy–Schwarz bounds the squared regular term by \(P\sinh(2k|t|)/(2k|t|)\). This gives the claimed inequality on letting \(\epsilon\) decrease to zero. It applies on either body ordering and requires the stated entire quadrature. Native record 72-OP3.

# Proposition 214. A quadratic specular integral of a strict matched shell forces both walls to be axial

## statement

Let \(A,B\) be a hypothetical distinct strictly nested original pair at the prescribed \(k,d\). Suppose their shell has a real quadratic specular integral
\[
 Q(x,v)=(x\times v)^\top B_0(x\times v)+2(x\times v)^\top C v+v^\top A_0 v
\]
on both complete walls, with \(B_0,A_0\) symmetric. If \(Q\) is not a multiple of the energy, there are an affine line \(o+\mathbb R d\) and real \(\alpha,b\), \(b\ne0\), such that
\[
 Q(x,v)=\alpha |v|^2+b\big[((x-o)\times v)\cdot d\big]^2 .
\]
Both walls are surfaces of revolution about this same line. The conclusion also classifies a nonzero angular part on any comparison room satisfying the hypotheses of reference 1513 if its reflecting faces contain one complete original smooth reflecting wall. No central symmetry, convexity, or extra measured illumination is needed.

## proof

Use the physical room result 1513, checked in 1515. For a bounded true zero room with dense ordinary smooth faces, a quadratic Euclidean integral specular on those faces satisfies \(B_0=b dd^\top,\ Cd\parallel d,\ d\cdot\sum C_{ij}(e_i\times e_j)=0\). In fact the symmetrized quantization \(K\) in \(P_i=\partial_i,\ L_i=(e_i\times x)\cdot\nabla\) is \(\operatorname{div}(T\nabla)\), where \(v^\top Tv=Q\). The face law \(Tn=(n^\top Tn)n\) and constancy of \(n^\top Tn\) along its normal line make \(Ku\) zero on each face whenever the smooth Helmholtz field \(u\) is zero there. Its iterates on the true total belong to the finite-dimensional Dirichlet eigenspace. On their physical continuations the incoming plane then generates a finite polynomial orbit. The degree-two and degree-one terms and reality of the eigenvalue give the displayed restrictions in 1513. In a strict nested match the actual inner total has zero Dirichlet trace on both entire walls of the connected shell, so the result applies.

First suppose \(b\ne0\), and multiply the expression by \(-1\) if needed to take \(b>0\). Use any one complete original reflecting wall \(S\). For its single-body operator \(F_S\), the boundary calculation just recalled and exterior uniqueness give
\[
 \widehat K F_S= F_S\widehat K,\qquad
 \widehat K=b L_d^2+\sum_{ij} C_{ij}
       \big[L_i(ik\theta_j)+(ik\theta_j)L_i\big]-k^2\theta^\top A_0\theta .
\]
Here \(L_i=(e_i\times\theta)\cdot\nabla_\theta\) on angular laws, and the brackets denote the two operator compositions. Indeed \(K\) takes each true total to the true total for its differentiated incident wave. Translations on outgoing amplitudes act by \(ik\theta_i\) and rotations act by \(L_i\). Integration by parts gives the identical action on incident angular distributions. The physical conditions above say \(\widehat K\delta_d=\lambda\delta_d\), \(\lambda=-k^2d^\top A_0d\). The true analytic functions \(F_S^j\delta_d\), \(j\ge1\), thus all solve the same angular eigenvalue equation. They are linearly independent by the atom-plus-smooth complete-wall obstruction used in 1489 and 1491. Indeed a finite cyclic span for \(F_S\delta_d\) would express it as a finite sum of smooth nonzero-eigenvalue components by normality of \(F_S\). Its projection onto the null space is zero by duality and normality. Dividing the components by their eigenvalues would give \(F_S\delta_d=F_Sg\) for smooth \(g\), contradicting that obstruction. This single-body inference assumes no matching second column. Since finite jets have finite dimension, the analytic angular eigenfunctions have nonzero linear combinations of arbitrarily high vanishing order at \(d\).

Choose \(d=e_3\). Subtracting a scalar identity from \(C\) leaves \(Q\) unchanged. We can write \(C=\left(\begin{smallmatrix}M&0\\w^\top&0\end{smallmatrix}\right)\), where \(M\) is real symmetric. Rotate transverse coordinates to set \(M=m_0 I+a\,\operatorname{diag}(1,-1)\). In local coordinates \(\xi=(\theta_1,\theta_2)\) at \(d\), the drift \(2ik((C\theta)\times\theta)\cdot\nabla_\theta\) has leading term \(-2ik(JM\xi)\cdot\nabla_\xi\), with \(J\) a positive quarter turn. The zeroth-order multiplier at the pole equals \(\lambda\). The first nonzero homogeneous Taylor term \(P_N\) of an eigenfunction must therefore satisfy
\[
 (b T^2-2ikm_0 T-2ika S_0)P_N=0 .
\]
Here \(u=\xi_1+i\xi_2,\ v=\xi_1-i\xi_2,\ T=i(u\partial_u-v\partial_v)\) and \(S_0=i(v\partial_u-u\partial_v)\). Give degree \(N\) the orthonormal basis \(u^p v^q/\sqrt{p!q!}\), \(p+q=N\). Then \(T\) is diagonal with entries \(im,\ m=p-q\), and \(S_0\) is self-adjoint. For the normalized coefficients \(c_{N,m}\) the real part of the equation gives
\[
 \sum_m m^2|c_{N,m}|^2\le(2k|m_0|/b)^2.
\]
If \(a\ne0\), take \(N\to\infty\) through vanishing orders of one parity. Extend the vectors by zero on the rest of that parity lattice. Their second moments make them precompact in \(\ell^2\), so a subsequence has a unit limit. At every fixed \(m\), the two off-diagonal terms of \(S_0\) have opposite signs after a common imaginary factor and sizes \(\sqrt{p(q+1)}\) or \(\sqrt{q(p+1)}\). Dividing the equation by \(N\) makes each size tend to \(1/2\) and removes the diagonal terms. The limit satisfies \(c_{m-2}=c_{m+2}\). An \(\ell^2\) sequence of this period is zero, a contradiction. Thus \(M=m_0 I\).

Subtract \(m_0 I\) from the full matrix \(C\). Only its third row remains. Completing the square in \(L=(x\times v)\cdot d\) and translating the axis to absorb a transverse linear form in \(v\) gives
\[
        T=A'+bXX^\top,\qquad X=d\times(x-o)+c d
\]
for a constant symmetric \(A'\) and real \(c\). This tensor depends only on the transverse projection of \(x\). Take a support direction \(n\perp d\) of the smooth solid bounded by \(S\). At each support point the outward normal equals \(n\). By compactness all normals in a sufficiently narrow support cap are in a small acute cone about \(n\). The projected material in this cap contains an open set of regular values of the projection of \(S\) along \(d\). At the highest and lowest boundary points of each such line, the normals have opposite nonzero \(d\)-components. Both lie in the acute cone. These two distinct, nonparallel, nonorthogonal eigenvectors belong to the same symmetric matrix \(T\), which must have a repeated eigenvalue there.

Any repeated eigenvalue of \(A'+bXX^\top\) belongs to \(\operatorname{spec} A'\) by taking an eigenvector perpendicular to \(X\) in the repeated eigenspace. Thus for one of finitely many \(\alpha\) the matrix \(T-\alpha I\) has rank at most one on an open transverse set and hence everywhere by polynomiality of its minors. Write \(X=(r_1,r_2,c)\), where \((r_1,r_2)\) ranges freely, and \(H=A'-\alpha I\). The \(12\) principal minor is \(\det H_\perp+b(H_{22}r_1^2-2H_{12}r_1r_2+H_{11}r_2^2)\), so \(H_\perp=0\). The \(13\) minor becomes \(bH_{33}r_1^2-2bcH_{13}r_1-H_{13}^2\). This and the \(23\) minor give \(H=0\).

On a complete reflecting wall \(X\) is tangent or normal wherever nonzero. If \(c\ne0\) its type is constant on the connected wall. Tangency would put a whole unbounded screw orbit on a compact wall. Normality would give a nonzero flux of constant sign for this divergence-free vector field. Hence \(c=0\). Away from the axis a normal-type component would have \(d\) tangent everywhere. Its straight orbit through any point stays away from the axis and continues within that type by compactness and separation of the two types. This also contradicts compactness. Thus \(X\) is everywhere tangent and its rotations preserve each complete reflecting wall.

For \(B_0=0\) one can use the elementary width argument of 1516. On the unit velocity sphere write \(Q=x\cdot\Phi(v)+a(v)\), even in \(v\), with \(\Phi\) tangent to the sphere. At opposite support points \(x_\pm\) in direction \(n\), evenness and specular invariance make the velocity derivative at \(v=n\) zero on all tangent vectors. Subtraction gives \(y\cdot D\Phi(n)[\xi]=0\) for \(y=x_+-x_-\). The width \(H(n)=y\cdot n\) of the solid satisfies \(H(m)\ge(y-2r n)\cdot m+2r\) for all unit \(m\) by uniform interior tangent balls of radius \(r>0\). Along a complete orbit \(n'=\Phi(n)\) this yields \((H(n(t)))''\ge2r|\Phi(n(t))|^2\) in distributions by symmetric difference quotients. Indeed \(y\cdot n''=0\), \(n\cdot n''=-|\Phi|^2\), and the Taylor remainder is uniform on compact time intervals. A bounded convex function on the line is constant. Hence \(\Phi=0\). Invariance at all support normals now makes \(a\) constant. All integrals in this last case are multiples of the energy. A general original comparison room has no stipulated nontrivial specular integral. Native records 72-OP1 and 72-OP2.

