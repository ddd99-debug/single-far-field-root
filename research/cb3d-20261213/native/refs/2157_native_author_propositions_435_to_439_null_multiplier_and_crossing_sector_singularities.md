# Proposition 435. A complex null multiplier on a whole missing component and the poles introduced by fixing the kernel coordinates

## statement

Let \(W\) be any bounded connected open set and \(H\) its nonnegative Dirichlet Laplacian on \(L^2(W)\). Use \(v\ne0\) in \(\mathbb C^3\) with \(v\cdot v=0\) bilinearly. Put
\[
 M_t f=e^{t v\cdot x}f,\qquad H_t=M_{-t} H M_t=H-2t\partial_v,
      \qquad \partial_v=v\cdot\nabla .
\]
If \(z\) is off the spectrum and \(R_z=(H-z)^{-1}\), the compact operator \(T_z=2\partial_v R_z\) has spectrum \(\{0\}\). For any nonempty open \(B,C\subset W\) one has
\[
 \lim_{j\to\infty}
 \big(j!\,\|{\bf1}_B R_z T_z^j {\bf1}_C\|_{\mathrm{HS}}\big)^{1/j}
        =\sup_{x\in B,\ y\in C}|v\cdot(y-x)| .                         \tag{435.1}
\]
The same holds for the **negative residue** of the operator inside the norm, at any Dirichlet eigenvalue. Here the norm is Hilbert-Schmidt, and the operator as a function of \(z\) has at most simple poles despite the iterations.

At an eigenvalue \(k^2\) let \(P\) be its orthogonal projection. Choose any nonzero orthogonal subprojection \(P_*\le P\), including the full one, and set \(Q_*=1-P_*\). Consider on the fixed complement
\[
 L_*(t)=Q_* M_{-t}(H-k^2+P-P_*)M_t Q_* .
\]
The finite-rank term removes only the unused kernel coordinates. The poles of the inverse are exactly the zeros of
\[
           D_*(t)D_*(-t),\qquad
 D_*(t)=\det(P_* M_t|_{\operatorname{ran}P_*}).                       \tag{435.2}
\]
In particular a choice of one normalized state \(u\) gives \(D_*(t)=\int_W e^{t v\cdot x}|u|^2dx\). For the full projection there is no finite-rank term and the fixed-complement pencil is affine.

## proof

The Laplacian here is defined by the gradient form on \(H^1_0(W)\), so its domain consists of elements there with distributional Laplacian in \(L^2(W)\). Compactness of the form embedding follows by zero extension inside an enclosing cube. Both \(M_t\) and its inverse preserve this domain and are entire in the parameter in its graph norm. Indeed the multiplier and its first two derivatives are bounded on the bounded set locally uniformly in \(t\), and the gradient norm is controlled by the graph norm. The product rule gives the displayed \(H_t\). For \(z\) off the spectrum the map \(R_z\) into the form domain is compact, by the Dirichlet spectral expansion, so \(T_z\) is compact. The identity
\[
       I-tT_z=(H_t-z)R_z
\]
gives invertibility for every \(t\). Comparing Taylor coefficients in
\[
               R_z (I-tT_z)^{-1}=M_{-t}R_z M_t
\]
gives the kernel
\[
             (R_z T_z^j)(x,y)=\frac{(v\cdot(y-x))^j}{j!}G_z(x,y),
                    \qquad G_z=R_z(x,y).
\]
This equality includes the polar parts under meromorphic continuation in \(z\). Indeed \(R_z\) is Hilbert-Schmidt since its eigenvalues in modulus are \(O_z(j^{-2/3})\), by comparison to the enclosing cube using the variational principle and counting lattice points. The spectral expansion converges in that norm locally off the spectrum, with negative residues equal to eigenprojections.

The kernel \(G_z\) is analytic off the diagonal in \(W\times W\), by the interior constant-coefficient equation \((-\Delta_x-\Delta_y-2z)G_z=0\) there. This equation follows by applying the real Dirichlet eigenbasis expansion on tests in the two variables. The off-diagonal set is connected, since paths in the three-dimensional connected open set can avoid any one given point. The kernel cannot vanish on this entire set, as an \(L^2\) kernel supported on the diagonal is zero. For a residue use the same argument, or the finite sum of analytic products for the nonzero projection. Thus every open subbox away from the diagonal has strictly positive integral of the squared modulus of either kernel. Taking the \(L^{2j}\) limit of the chord length with these finite weights proves (435.1), including at resonance.

For (435.2) write \(E_*=\operatorname{ran}P_*\) and \(L=H-k^2+P-P_*\), which has kernel \(E_*\) and a bounded inverse \(R\) from its orthogonal complement into the operator domain there. To solve \(L_*(t)f=g\) on that complement, first choose \(c\in E_*\) such that
\[
                 P_* M_t(g+c)=0 .
\]
Then \(f=M_{-t}(R M_t(g+c)+b)\), where \(b\in E_*\) is to satisfy \(P_* f=0\). Both choices are unique outside the zeros in (435.2), and give a meromorphic inverse in the operator graph norm. At a zero of \(D_*(-t)\) some nonzero \(M_{-t}b\) is already in the fixed complement and killed by the compression. At a zero of \(D_*(t)\) the adjoint pairing against a nonzero element of the left kernel gives an obstruction. Explicitly choose \(0\ne b\in E_*\) with \(P_* M_t^* b=0\). Then \(M_t^* b\) lies in the complement, and for every \(f\) there in the domain,
\[
     \langle M_t^* b,L_*(t) f\rangle=\langle b,L M_t f\rangle=0 .
\]
The inner product is conjugate-linear in its first argument. At neither kind of zero can the inverse have a removable singularity, since continuity in the graph norm would supply a two-sided inverse. The determinants equal one at zero, so the exceptional points are isolated. All arguments apply to actual missing components, with no regularity hypothesis at a seam.

# Proposition 436. A sector singularity seen from the unbounded common fluid after every polynomial differentiation

## statement

Suppose a distinct match has an exposed transverse seam. Let \(E\) be the unbounded common fluid. Take an open seam arc with nonzero curvature of the seam curve and let \(W_D\), for \(D=A,B\), be the respective components of \(G_D\setminus\overline E\) adjacent to that arc. We can shorten the arc throughout. On these two components set, separately for each of the following choices,
\[
           f_D={\bf1}_{W_D} U_D,\qquad\text{or}\qquad
           f_D={\bf1}_{W_D}|U_D|^2 .
\]
For any \(\kappa\ge0\) let \(N_D=(e^{i\kappa|x|}/(4\pi |x|))*f_D\), with \(\kappa=0\) denoting the Newton potential. Write \(D_x=-i\nabla_x\). For constant coefficient polynomials \(P_A,P_B\) the function
\[
                    P_A(D_x)N_A+P_B(D_x)N_B                          \tag{436.1}
\]
has all its derivatives locally bounded from \(E\) along the arc **if and only if**
\[
                  P_A+P_B=0\quad\bmod(\zeta\cdot\zeta-\kappa^2).
                                                                         \tag{436.2}
\]
This holds also on every smaller open arc there. In particular either potential individually has a singularity that no nonzero polynomial on this quadric can remove. No point of the arc need be extremal in any linear direction. Hidden joint fluid is allowed. The assertion is local on the observing side and uses the actual volume fields on each bank.

## proof

The geometry at an exposed transverse seam is that of the original N/X entrance (source \(\mathtt{e069ec44db95bf21}\), also appended in reference 2144). The seam components are smooth closed curves, so there are open arcs of nonzero curvature. Locally the two signed defining functions and a longitudinal coordinate straighten both faces. The quadrant of common fluid belongs to \(E\) by exposure and connectedness in these coordinates. The two private sectors along the arc are connected locally on their respective sides and determine \(W_A,W_B\). The ordinary smooth fluid jets of \(U_A,U_B\) agree to every order on the curve, by equality in the common quadrant.

First \(N_A-N_B\) is smooth up to the arc from the \(E\) side. Locally \(f_A-f_B\) is the difference of two densities, each given by its smooth own fluid expression on its own side of **one** smooth wall and zero on the material side. Indeed the two terms on \(E\) cancel. To justify the potential assertion for one such density \(g\), use signed distance \(s>0\) in the fluid. For any large \(J\) solve successively for smooth coefficients in \(\sum_{j=2}^{J+2} a_j(y)s^j\) so that applying \(-\Delta-\kappa^2\) agrees with \(g\) through order \(J\) on that side. The normal second derivative contributes \(-j(j-1)a_j\) at order \(j-2\) and the other terms there use earlier coefficients. Extend the polynomial by zero. It creates no surface distribution, and the error in the right hand side across the face is locally \(C^J\). Local elliptic regularity gives the assertion after subtraction, with arbitrarily high \(J\). Equivalently, cut off the error locally, convolve with the fundamental solution and move \(J\) derivatives to the data, leaving a homogeneous solution on a smaller neighborhood. Other pieces of the original potential are smooth there. As each potential solves the homogeneous equation on \(E\), this proves sufficiency and reduces necessity to one potential with \(P=P_A+P_B\).

On any chosen subarc take the smallest vanishing order \(m\) of the common field jets there and shrink where the order is \(m\). The order is finite by the argument in Proposition 429. There are two independent zero planes in the tangent geometry, so \(m\ge2\). All order \(m-1\) derivatives vanish identically along the subarc. Differentiating along the curve shows that the leading polynomial has no longitudinal dependence. In orthonormal coordinates centered at a chosen point with third axis along the curve, put \(y_1+i y_2=r e^{i\theta}\), and orient the sector of \(W_A\) as \(0<\theta<\beta\), \(0<\beta<\pi\). The leading polynomial is harmonic and vanishes on the two planes. Thus it is \(c r^m\sin(m\theta)\) with \(c\ne0,\ m\beta\in\pi\mathbb Z\). The two possible leading densities in that sector are
\[
       r^{N-2} b(\theta),\qquad
       (N,b)=(m+2,c\sin(m\theta))
        \quad\text{or}\quad (2m+2,|c|^2\sin^2(m\theta)).
\]
In either case
\[
                   \int_0^\beta b(\theta)e^{\pm iN\theta}\,d\theta\ne0. \tag{436.3}
\]
For the first case expand the sine into its two exponentials. The two endpoint numerators are \(e^{\pm2i\beta}-1\ne0\) and the denominators differ. For the second case the three terms have this same numerator and, up to a common nonzero factor, the coefficient
\(2/N-1/(N+2m)-1/(N-2m)\ne0\).

Suppose \(P\) is nonzero modulo the indicated polynomial. Subtract multiples to choose a representative of minimal degree \(l\), so its top part is not divisible by \(\zeta\cdot\zeta\). On the projective complex null conic this top part has only finitely many zeros. Indeed the affine parametrization by \((1-t^2,i(1+t^2),2t)\) leaves only one additional point, and vanishing on the conic implies divisibility, for instance by division in the third coordinate and evaluation on both square roots. The two complex null lines perpendicular to the seam tangent vary with the tangent, since their real and imaginary parts determine the real transverse plane. Nonzero curvature thus allows choice of the seam point so the top part is nonvanishing on both lines. Use the preceding coordinates at this point.

Differentiate the proposed smooth quantity additionally by \(\partial_{x_1}^j\), with \(h=l+j>N\), and multiply its value at \(x=\epsilon X\) by \(\epsilon^{h-N}\), taking \(X\) in the open \(E\) sector with third coordinate zero. If derivatives are bounded the limit is zero. In fact the limit is the integral against \(r^{N-2}b(\theta)\) over the entire straight sector times the real third axis of
\[
           \partial_1^j P_l(D_X)\frac1{4\pi |X-y|},
\]
where \(P_l\) is the top homogeneous part. For this scaling use the change of source variables to \(\epsilon y\). The density divided by \(\epsilon^{N-2}\) is bounded by \(C|y|^{N-2}\) locally in original coordinates and converges almost everywhere to the indicated sector density extended by zero. On those scaled supports \(|X-y|\ge c_X(1+|y|)\) for small \(\epsilon\), by strict angular separation in bounded scaled sets and the triangle inequality outside. The highest derivatives of the scaled kernel are bounded by \(C|X-y|^{-h-1}\) within the fixed original neighborhood. For lower derivatives of order \(a\) the extra factor \(\epsilon^{h-a}\) gives the same bound there and pointwise convergence to zero. The radial integral at infinity is bounded by a constant times \(\int_1^\infty R^{N-h-1}dR\). Remote sources vanish under the scaling. This proves the limit by domination.

All terms with a third derivative direction, meaning at least one differentiation along the third axis, integrate to zero along that axis. The remaining derivatives act on \(-\log|Z-r e^{i\theta}|/(2\pi)\), \(Z=X_1+iX_2\), by integrating the Newton kernel between \(-L,L\) and discarding the constant before letting \(L\to\infty\). In complex coordinates every mixed derivative of this logarithm vanishes and the two pure derivatives of order \(h\) have nonzero coefficients by the choices of \(P_l\) and \(\partial_1\). For the holomorphic term the radial integral is
\[
 \int_0^\infty\frac{r^{N-1}}{(Z-r e^{i\theta})^h}\,dr
 =(-1)^h e^{-ih\theta}(-Ze^{-i\theta})^{N-h}
                  \int_0^\infty\frac{u^{N-1}}{(1+u)^h}\,du .
\]
It follows first for \(-Ze^{-i\theta}>0\), then on the slit plane by holomorphy. The conjugate kernel gives the other expression. By (436.3) the resulting function is a linear combination of \(Z^{N-h}\) and \(\bar Z^{N-h}\) with nonzero constant coefficients. It cannot vanish throughout an open angular interval since \(h>N\). This contradicts boundedness and proves necessity.

The opposite signs in (436.2) matter. The two separate edge singularities have equal contributions modulo functions smooth from \(E\), to every order, even for a nonanalytic seam.

# Proposition 437. No rational angular extraction of either exposed pressure or of a single adjacent volume field

## statement

At a crossing as in Proposition 436 take the two open faces \(\Sigma_A,\Sigma_B\) on the boundary of \(E\), each in the other own fluid. With \(\zeta=k\theta\) define
\[
       C_D(\zeta)=\int_{\Sigma_D}e^{-i\zeta\cdot y}q_D(y)\,dS_y,
       \qquad M_D(\zeta)=\int_{W_D} e^{-i\zeta\cdot y} U_D(y)\,dy .
\]
Define \(\mathcal S\) on the physical sphere of radius \(k\) by taking the complex linear span of the measured column and its antipodally conjugated column, with arbitrary finite applications of rotation derivatives in \(\zeta\) and multiplication by polynomials in \(\zeta\). One can include any further FF4 of outgoing solutions on \(E\) having all derivatives locally bounded up to the exposed seam from \(E\), and apply the same operations. Take the rational span \(\mathcal S_{\rm rat}\), using rational functions on the complex quadric \(\zeta^2=k^2\).

For \(C_A,C_B\) one has the exact test
\[
       R_A C_A+R_B C_B\in\mathcal S_{\rm rat}
                    \quad\Longleftrightarrow\quad R_A=R_B
\]
for rational \(R_A,R_B\), whenever the exposed seam has the enclosed transverse structure of N/X with no other exposed coincidences. Without the last global condition the implication to the right still holds. For \(M_A,M_B\), and also for their counterparts with \(|U_D|^2\) in place of \(U_D\), membership always requires \(R_A+R_B=0\) for the two components adjacent to the chosen seam arc. Each of the four individual volume outputs lies outside \(\mathcal S_{\rm rat}\). These volume outputs are transforms of the indicated sources, not additional physical experiments.

## proof

Use the outgoing kernel at \(\kappa=k\). After clearing denominators, equality on the sphere holds everywhere by continuity. Nonzero polynomial denominators in the coordinate ring cannot vanish on a relatively open spherical disk, by analytic continuation from a real chart. Polynomial multiplications lift to constant coefficient operators \(P(D_x)\) on outgoing solutions. Rotation derivatives lift to simultaneous spatial rotations differentiated at the identity, since applying the rotation to the argument of an outgoing solution rotates its far field in just this way. These derivatives remain outgoing by the exterior integral representation, and preserve the one-sided boundedness of all derivatives along a compact seam arc. The given column is the FF4 of the actual scattered solution on \(E\), so has these properties. For its antipodal conjugate use the outgoing potential with the conjugate of the original full wall source. The corresponding incoming potential with that same source is the conjugate scattered solution. Their difference is entire since the kernel difference is a constant multiple of \(\sin(k|x-y|)/|x-y|\). Thus all the stated terms lift to fields smooth from \(E\). Equality of their far fields gives equality on \(E\) by Rellich and continuation there. Proposition 436 now gives the two volume assertions including the sign.

Near any exposed transverse point the two surface potentials with charges \(q_D{\bf1}_{\Sigma_D}\) have smooth **sum** from \(E\). Indeed locally the common total extended by zero off \(E\) has source \((\Delta+k^2)({\bf1}_E U)=\sum_D q_D{\bf1}_{\Sigma_D}dS_D\). This follows by integrating over the common sector and taking a shrinking tube out of the edge, where the bounded gradients make the omitted flux tend to zero. Subtract with the corresponding sign and the remainder is locally homogeneous. If the entire exposed coincidence set is the transverse seam, the global identity gives \(C_A+C_B=-F\) by the outgoing representation after subtraction of the plane. This proves the asserted sufficiency.

For necessity it remains to test one face alone with a nonzero polynomial modulo \(\zeta^2-k^2\), the difference of the two cleared multipliers. Repeat the curved arc and point selection of Proposition 436 for this polynomial. In the transverse plane the chosen face has tangent ray of angle \(\gamma\). Its smooth projected density, in the half-plane parametrized by distance \(r\ge0\) along this ray and by the third coordinate along the tangent of the seam, has leading term \(c_1 r^{m-1}\), \(c_1\ne0\). This is the normal derivative of the leading transverse harmonic polynomial on a zero ray. The surface parametrization can be chosen with orthonormal differential there, using a boundary chart on the smooth face. Its edge is the coordinate line \(r=0\).

In the derivative calculation of Proposition 436 take \(N=m\) and \(h>N\) as large as needed. Scale the sources by \(\epsilon\) in the two real chart variables. The area factor gains \(\epsilon^2\), the leading density \(\epsilon^{m-1}\), and the highest kernel derivatives \(\epsilon^{-h-1}\), giving the same normalization \(\epsilon^{h-N}\). Dominated convergence follows by strict separation of the observation direction from the ray and the bound by a constant times \((1+|y|)^{-h-1}|y|^{m-1}\) in two real dimensions, using the local bi-Lipschitz chart. After longitudinal integration the two radial integrals are precisely those in Proposition 436 at angle \(\gamma\), with no angular integral. Their nonzero phase factors \(e^{\pm i m\gamma}\) multiply the nonzero pure derivative coefficients and \(c_1\). The resulting limit cannot vanish for every direction in the observing sector. This proves necessity.

Thus even a single such seam defeats any rational splitting of the physical pressure from the smooth outgoing observations. This conclusion does not exclude the sum required by equal columns. The sum has exactly the allowed signs.

# Proposition 438. Infinitely many poles of the one-state compression at a crossing and zeros of the separate physical outputs

## statement

Use the two adjacent components of Proposition 436. On either side take the normalized state \(u=U_D|_{W_D}/\|U_D\|_{L^2(W_D)}\) and the one-state choice in Proposition 435. For all but countably many projective null directions \([v]\) that compressed inverse has infinitely many distinct poles. More precisely, for each integer \(n\) only finitely many directions have at most \(n\) zeros counted with multiplicity of \(D_*(t)\).

For either ruling of the complex observation quadric \(\zeta\cdot\zeta=k^2\), each of the individual exposed pressure transforms and each of the individual volume transforms in Proposition 437 has infinitely many distinct zeros on all but countably many lines. For each bound on the total number of zeros counted with multiplicity there are only finitely many exceptional nonzero restrictions meeting that bound.

## proof

The state is nontrivial by continuation and lies in the Dirichlet kernel by its zero trace. For example the zero extension is locally Lipschitz with compact support by the segment argument of Proposition 364, and truncation of the modulus near zero gives the Dirichlet form condition. This applies whether or not the region contains additional interior nodal sets.

We give the entire-function argument for clarity. It adapts the native 42-ward proof on ruling zeros of the **full** measured field. Here one must instead exclude a single complex multipole for each partial source, and also work at radius zero. For \(\kappa=k\) take the Fourier transform \(J(\zeta)=\int e^{-i\zeta\cdot x}\,df(x)\) of the indicated partial source. For \(\kappa=0\) take \(df=|u|^2 dx\) on the component. In both cases
\[
       |J(\zeta)|\le C e^{R|\Im\zeta|}.
\]
For positive radius \(J\) is nonzero as a function on the quadric by Proposition 437. For radius zero it has value one at the vertex. In that case \(J(itv)=D_*(t)\).

Use the line parametrizations, taking one sign \(\delta=\pm1\) at a time,
\[
 \zeta=\delta\kappa(s,-is,-1)+t v(s),\qquad
 v(s)=(1-s^2,i(1+s^2),2s).
\]
At infinity put \(s'=1/s,\ v'=(s'^2-1,i(s'^2+1),2s')\), and use \(\zeta=\delta\kappa(s',is',1)+t'v'\), \(t'=s^2t-\delta\kappa s\). These are the projective null directions through the vertex at radius zero and the two rulings for positive radius. For instance \(X=\zeta_1-i\zeta_2=2t,\ s=(\zeta_3+\delta\kappa)/X\) off \(X=0\). Identically zero restrictions occur on at most finitely many fibers by holomorphy in the two charts and compactness of the base sphere.

Suppose infinitely many nonzero restrictions have bounded zero counts. Pass to a sequence of constant count \(n\) accumulating in one chart. Each such function equals \(e^{a_s t}p_s(t)\) with \(p_s\) of degree exactly \(n\). Indeed divide out the zeros and take an entire logarithm. Its real part is bounded above by \(C_s(1+|t|)\). The mean-value identity then bounds the circular mean of its absolute real part by \(O_s(1+|t|)\). Fourier coefficients on large circles kill all Taylor coefficients of the logarithm of orders two and above.

Write \(u_j(s)\) for the \(j\)-th derivative in \(t\) at zero. On the selected fibers the matrix \((u_{i+j})_{i,j\ge0}\) has rank \(n+1\) with nonzero leading square determinant of this size. Indeed replace differentiation by differentiation minus \(a_s\) in the two indices, a triangular change giving the derivatives of the polynomial. All size \(n+2\) minors therefore vanish identically in the chart. The first \(n+1\) rows give, at generic bases, a unique monic recurrence of order \(n+1\) holding on every row, with meromorphic coefficients by Cramer's rule. Its characteristic polynomial has the form \((T-a(s))^{n+1}\): set \(a\) equal to minus the next-to-leading coefficient divided by \(n+1\), and clear determinants in the identities on the accumulating sequence. Thus the generic restrictions have the same polynomial times exponential form. If initiated in the primed chart this transfers first to an open set of the unprimed chart by the affine parameter change and then to the entire chart by the same identities.

By the growth bound along directions of \(t\) maximizing \(\Re(a t)\), \(|a(s)|\le R|v(s)|\). Hence it is an entire polynomial of degree at most two, so \(a(s)=b\cdot v(s)\) with a fixed complex vector \(b\). Consequently \(e^{-b\cdot\zeta}J\) has degree at most \(n\) in each fiber by holomorphy. Its coefficient of \(t^j\) in the unprimed chart grows at infinity as \(O((1+|s|)^{n+j})\), by the transition for \(t'\). All coefficients are polynomials in \(s\).

For positive radius this gives a polynomial in \(\zeta\) divided by a power of \(X\). If that power is positive the numerator at \(X=0\) vanishes on both \(\zeta_3=\pm\kappa\), for every \(\zeta_1+i\zeta_2\), by holomorphy of the actual function on the quadric. Factor out \(\zeta_3^2-\kappa^2=-X(\zeta_1+i\zeta_2)\) from the part independent of \(X\), and iterate to remove all denominators. At radius zero take the ordinary Taylor polynomial through degree \(n\) of \(e^{-b\cdot\zeta}J\) at zero in ambient space. It gives the whole function on the cone, because each line passes through zero. In either case
\[
                   J(\zeta)=e^{-i c\cdot\zeta}P(\zeta),
                   \qquad c=i b,\quad \zeta^2=\kappa^2.               \tag{438.1}
\]
Here \(P\) is nonzero on the quadric in the sense of not being identically zero. At radius zero, \(c\) is real. Indeed the positive measure gives \(J(-\bar\zeta)=\overline{J(\zeta)}\). A second expression with center \(\bar c\) would on each null line equate two nonzero polynomials times exponentials. Their slopes must agree, so \((c-\bar c)\cdot v=0\) for every null vector.

For positive radius (438.1) identifies the outgoing potential near infinity with
\[
          P(D_x)\frac{e^{i\kappa\sqrt{(x-c)^2}}}{4\pi\sqrt{(x-c)^2}},
\]
using the exterior square root asymptotic to \(|x|\). This follows by its far field and Rellich. At radius zero it identifies the exterior Newton potential with the same expression at \(\kappa=0\). Indeed the homogeneous terms of the Fourier transform of the difference vanish on the null cone, hence are divisible by \(\zeta^2\). In the Taylor expansion of the Newton kernel at a remote observation point these terms give derivatives divisible by the Laplacian, so every term vanishes. This uses the convergent remote expansion for compact sources, also valid for the finite derivatives of a point mass.

The real zero set of \((x-c)^2\) is a point for a real center and a circle for a nonreal center. Paths in \(E\) from infinity can avoid this set, by perturbing polygonal paths inside the open set. At any seam point off the zero set, continuation along such a path to the common local sector gives a smooth germ of the potential up to the point, contrary to the derivative singularity on every curved subarc in Propositions 436 and 437. In detail, if one point is off the zero set, take a sufficiently small ball missing it, so the continued square root is holomorphic there on one determination and the whole local common sector is connected.

It remains possible geometrically that an entire such subarc lies on the circle of a nonreal center. Choose \(P\) of least degree \(l\) modulo the quadric. Then \(P_l(x-c)\ne0\) at some point of this subarc, since these null directions vary and the homogeneous leading part has only finitely many projective null zeros. Near this point the leading singular part is a nonzero constant times
\[
               P_l(x-c)\big((x-c)^2\big)^{-l-1/2}
\]
on either determination. This follows by differentiating the inverse root, with all other terms of lower singular order. It is unbounded on approach through the local open sector. But the actual volume and bounded surface potentials are bounded there by integration of \(C/|x-y|\) on bounded sets or smooth surface patches. This contradiction proves the zero counts, and (435.2) gives the pole statement. The choice of one state in that formula does not assert simplicity of the physical eigenvalue.

# Proposition 439. Infinite differences of angular zero multiplicities on a crossing

## statement

Let \(C\) denote either exposed pressure transform or either single adjacent volume transform of Proposition 437. Take \(G\ne0\) in its space \(\mathcal S\) of smooth exterior outputs and extend both to the observation quadric. In each ruling, on all but countably many lines, the meromorphic quotient \(C/G\) is transcendental in the affine parameter. On each such line all but at most two values on the complex projective line are attained infinitely often after cancellation of common zeros. For all but countably many finite \(\lambda\) on that line there are infinitely many zeros of \(C-\lambda G\) with \(G\ne0\).

In particular use the two exposed pressure transforms with \(C_A+C_B=-F\), where \(F\) is the actual measured column. On all but countably many lines of each ruling, **at least two** of the three pairs from
\[
                              C_A,\quad C_B,\quad F
\]
have differing orders of vanishing at infinitely many distinct points of the line. There is no assumption about irreducibility of the complex angular zeros of the measured column.

## proof

A smooth outgoing solution on \(E\) is given near infinity by compact Cauchy layers on a large sphere. Thus its angular output is holomorphic on the quadric and its restriction to each affine line has exponential type, including after the indicated polynomial and rotation operations. The same follows directly for the compact partial sources. Nonzero outputs have at most finitely many identically vanishing lines in a ruling, as in Proposition 438. The reasoning here concerns the quotients of separate terms. Reference 459 instead treats entire physical columns with identical full divisors.

We detail the rationality test. In either ruling use the charts \((s,t)\), \((s',t')\) of Proposition 438 at radius \(k\). If infinitely many restrictions \(C/G\) are rational of degree at most \(n\), in the convention that both polynomial degrees are at most \(n\), all size \(2n+2\) minors of the Taylor coefficient matrix in \(t\) of
\[
                  C,tC,\ldots,t^nC,\quad G,tG,\ldots,t^nG
\]
vanish identically in the base. Indeed the bases have an accumulation in one of the two charts, and dependence is unaffected by the affine transition in the fiber variable. The conclusion passes to both charts by holomorphic continuation. Let \(l\) be the least degree giving such an identity. Off a discrete set of bases the coprime numerator and denominator pair of degree at most \(l\) is unique up to scale, since degree less than \(l\) is generically impossible and the two restricted functions are nonzero. This includes \(l=0\). A maximal nonzero minor gives meromorphic projective coefficients in each chart. In the finite \(s\) chart divide by a generically nonzero coefficient. Each ratio extends meromorphically at infinity, since it can be computed on overlap from the primed coefficients by \(t'=s^2t-\delta k s\), a transformation with rational entries. Hence the ratios are rational functions of \(s\), by subtracting their finitely many principal parts on the sphere. With the rational inverse coordinates of Proposition 438 this makes \(C/G\) rational on the quadric, contradicting Proposition 437. Thus only finitely many lines have rationality of each bounded degree.

For the value assertion, if three different values have finitely many preimages, use a fractional linear change sending them to \(0,1,\infty\). The resulting function \(h\) and \(h-1\) are still quotients of entire functions of exponential type with only finitely many zeros and poles after cancellation. Each is of the form \(r(t)e^{a t}\) with \(r\) rational. Indeed remove the finitely many zeros and poles rationally. The nonvanishing entire quotient has an entire logarithm. For each of its entire numerator and denominator functions the circular mean of \(|\log|f||\) is \(O(R)\) for large radius \(R\), centering at a point where neither vanishes. The mean of \(\log|f|\) is bounded below by its central value by subharmonicity, and its positive part is bounded by the type estimate. Rational factors add \(O(\log R)\). The Fourier argument of Proposition 438 now gives the affine logarithm. Since \(h-(h-1)=1\), both exponentials have zero slope. Distinct exponentials are linearly independent over rational functions, as is seen by clearing denominators and separating a unique largest real slope along a generic ray. Equal nonzero slopes are also impossible in this identity. Thus \(h\) would be rational, a contradiction.

At a zero of \(G\) the reduced quotient has a single projective value. These account for at most countably many values. For the pressure triple use \(h=C_A/(-F)\) before any fractional linear change. Among \(0,1,\infty\) at least one is attained infinitely often. At each such point the order of the corresponding term \(C_A,C_B,-F\), respectively, is strictly higher than the equal orders of the other two, by the sum identity. This proves the last assertion. The argument cannot assign the higher order to the measured column alone.
