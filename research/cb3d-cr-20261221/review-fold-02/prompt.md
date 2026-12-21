Run_id: 20261221T131240Z_f4384357c7cc. Statement: In $\mathbb R^3$ let $A$ be a bounded connected material, a nonempty open set with compact connected embedded one-sided $C^\infty$ wall and connected own exterior $G_A$. Let $M(x,y,z)=(-x,y,z)$, $B=MA$ and assume that $G_A$ splits exactly into the open connected room $Q=B\setminus\bar A$ in $x<0$, the connected exterior $E$ of the envelope $\mathrm{int}\,\overline{A\cup B}$, and their open interface $\Sigma$. The other face of $Q$ is $I=\partial A\cap B$. The two faces on $E$ are $\Sigma,M\Sigma$, the two on $\partial A$ are $I,M\Sigma$. The indicated faces are smooth up to the one common circular right-angle rim. Use only $p=e^{iz}$, coefficient one, with $(\Delta+1)U=0$, full zero Dirichlet trace and Sommerfeld outgoing scattered part on each exterior, writing $Z$ for the actual exterior total on $E$. On $\Sigma$ let $q=\partial_\nu Z$ from $E$ in the direction out of $Q$, and $g=(\Re q,\Im q)$. 
In ancillary estimates throughout G2 take the auxiliary operator $C=i\,\mathrm{Id}$ on $L^2(\Sigma)$. Prove FT for the actual circular mirror problem. Check the complete inputs needed, including RF and L1, the geodesic bound AG2 and finite-order Taylor comparison used in FT from AG, and the DP3 finite order argument applied to an individual smooth physical wall. In particular check all continuation across meridian folds, finite or infinite angular rank deductions and use of the axis. The confocal or rotational hypotheses used for separate applications of AG are not inputs for FT. No claim of general uniqueness is asserted.
# Every divergent family of tilted sections must have infinite angular rank

## FT1. Statement

Use the physical one-room circular mirror geometry of CP1 with the specified incident wave and no hidden common fluid. Work on the positive exposed face of $A$ with axis $x$ and $z_{\rm phys}+iy_{\rm phys}=\rho e^{i\theta}$. In this chapter $\lambda>0$ is **any fixed number**. Set
$$
            v=x+\lambda(\rho-b).
$$
Near the seam the positive face has a smooth chart
$$
            \rho=R(v,\theta),\qquad R(0,\theta)=b,\quad v>0 .     \tag{FT1}
$$
Indeed $\rho=b+x+O(x^2)$ uniformly in angle. For $\lambda=1$ this is the graph of the question with $v=\sqrt2\,u$ and $R=b+u/\sqrt2+H_A(u,\theta)/\sqrt2$.

**Theorem FT.** Suppose there is a physical mirror match. Choose any closed angular interval $J$ with nonempty interior, and any finite-dimensional space $V$ of continuous angular functions on $J$, real or complex. Then for the actual sections
$$
                 \Delta(v)=\operatorname{dist}_{C(J)}
                                     (R(v,\cdot)|_J,V)
$$
there exist $v_0,C>0$ such that the following hold.

1. For distinct $v_i\in(0,v_0)$ and positive integers $m_i$ with
$$
                  \partial_v^j R(v_i,\cdot)|_J\in V
                           \quad (0\le j<m_i)
$$
one has $\sum_i m_i v_i\le C$.
2. For $0<r<v_0/2$,
$$
               \int_r^{2r}\log^+\!\frac1{\Delta(v)}\,dv\le C ,
         \qquad
                 \sup_{r\le v\le2r}\Delta(v)\ge e^{-C/r}.        \tag{FT2}
$$
Here $\log^+$ is the positive part of the logarithm and the log integrand is $+\infty$ at zero distance.

In particular, if $v_i\downarrow0$ and $\sum_i v_i=\infty$, the actual angular functions of those sections span an infinite-dimensional space even when restricted to an arbitrary fixed open arc. The conclusion applies directly to $H_A$ at $\lambda=1$, by adding the constants to $V$. It excludes a representation by **any finite collection of angular shapes**, even one required only on that sequence and that arc. The shapes need not be trigonometric polynomials or analytic. The corresponding exclusion for an open two-variable patch follows below without any radial density assumption.

The proof combines a real geodesic estimate on the actual field with a global use of boundedness at the axis. In particular we do not assume that the coordinates $(v,\theta)$ remain regular on the whole face or that the surface is star-shaped or convex. The strict positivity of $\lambda$ is used. The case $\lambda=0$ is not claimed.

. Proof:
# theorem thm:tilted_finite_rank_complete

## statement
In $\mathbb R^3$ let $A$ be a bounded connected material, a nonempty open set with compact connected embedded one-sided $C^\infty$ wall and connected own exterior $G_A$. Let $M(x,y,z)=(-x,y,z)$, $B=MA$ and assume that $G_A$ splits exactly into the open connected room $Q=B\setminus\bar A$ in $x<0$, the connected exterior $E$ of the envelope $\mathrm{int}\,\overline{A\cup B}$, and their open interface $\Sigma$. The other face of $Q$ is $I=\partial A\cap B$. The two faces on $E$ are $\Sigma,M\Sigma$, the two on $\partial A$ are $I,M\Sigma$. The indicated faces are smooth up to the one common circular right-angle rim. Use only $p=e^{iz}$, coefficient one, with $(\Delta+1)U=0$, full zero Dirichlet trace and Sommerfeld outgoing scattered part on each exterior, writing $Z$ for the actual exterior total on $E$. On $\Sigma$ let $q=\partial_\nu Z$ from $E$ in the direction out of $Q$, and $g=(\Re q,\Im q)$. 
In ancillary estimates throughout G2 take the auxiliary operator $C=i\,\mathrm{Id}$ on $L^2(\Sigma)$. Prove FT for the actual circular mirror problem. Check the complete inputs needed, including RF and L1, the geodesic bound AG2 and finite-order Taylor comparison used in FT from AG, and the DP3 finite order argument applied to an individual smooth physical wall. In particular check all continuation across meridian folds, finite or infinite angular rank deductions and use of the axis. The confocal or rotational hypotheses used for separate applications of AG are not inputs for FT. No claim of general uniqueness is asserted.
# Every divergent family of tilted sections must have infinite angular rank

## FT1. Statement

Use the physical one-room circular mirror geometry of CP1 with the specified incident wave and no hidden common fluid. Work on the positive exposed face of $A$ with axis $x$ and $z_{\rm phys}+iy_{\rm phys}=\rho e^{i\theta}$. In this chapter $\lambda>0$ is **any fixed number**. Set
$$
            v=x+\lambda(\rho-b).
$$
Near the seam the positive face has a smooth chart
$$
            \rho=R(v,\theta),\qquad R(0,\theta)=b,\quad v>0 .     \tag{FT1}
$$
Indeed $\rho=b+x+O(x^2)$ uniformly in angle. For $\lambda=1$ this is the graph of the question with $v=\sqrt2\,u$ and $R=b+u/\sqrt2+H_A(u,\theta)/\sqrt2$.

**Theorem FT.** Suppose there is a physical mirror match. Choose any closed angular interval $J$ with nonempty interior, and any finite-dimensional space $V$ of continuous angular functions on $J$, real or complex. Then for the actual sections
$$
                 \Delta(v)=\operatorname{dist}_{C(J)}
                                     (R(v,\cdot)|_J,V)
$$
there exist $v_0,C>0$ such that the following hold.

1. For distinct $v_i\in(0,v_0)$ and positive integers $m_i$ with
$$
                  \partial_v^j R(v_i,\cdot)|_J\in V
                           \quad (0\le j<m_i)
$$
one has $\sum_i m_i v_i\le C$.
2. For $0<r<v_0/2$,
$$
               \int_r^{2r}\log^+\!\frac1{\Delta(v)}\,dv\le C ,
         \qquad
                 \sup_{r\le v\le2r}\Delta(v)\ge e^{-C/r}.        \tag{FT2}
$$
Here $\log^+$ is the positive part of the logarithm and the log integrand is $+\infty$ at zero distance.

In particular, if $v_i\downarrow0$ and $\sum_i v_i=\infty$, the actual angular functions of those sections span an infinite-dimensional space even when restricted to an arbitrary fixed open arc. The conclusion applies directly to $H_A$ at $\lambda=1$, by adding the constants to $V$. It excludes a representation by **any finite collection of angular shapes**, even one required only on that sequence and that arc. The shapes need not be trigonometric polynomials or analytic. The corresponding exclusion for an open two-variable patch follows below without any radial density assumption.

The proof combines a real geodesic estimate on the actual field with a global use of boundedness at the axis. In particular we do not assume that the coordinates $(v,\theta)$ remain regular on the whole face or that the surface is star-shaped or convex. The strict positivity of $\lambda$ is used. The case $\lambda=0$ is not claimed.

## proof
# Any rotational open exposed patch is impossible in the circular model

## RF1. Reduction to the symmetry of the entire exterior

Use the one-room circular model of CP1. In a match, **neither** open exposed face can contain a nonempty open patch of a surface of revolution about **any** line. No sector or Taylor assumptions besides the zeroth and first ones of CP1 are needed here.

Indeed both connected open faces are real analytic by L1, since each is an interior smooth zero surface of the opposite true physical field. One may use its real part, which is not identically zero by the incident wave on lines with physical $z=0$. Each exposed face is connected: a collar of the seam is connected on each side, and any other component would be relatively closed in the open face, with closure missing the seam and thus open and closed in the connected complete wall. Reflect if necessary to work on $M\Sigma$ with $x>0$.

On the patch a nonzero rotation generator is tangent. By analytic continuation it is tangent on the whole open face and by smoothness up to the seam also there. Write a Euclidean infinitesimal motion as
$$
               (\alpha+w\cdot Y,\ \beta-xw+K Y),
            \qquad Y=(y_{\rm phys},z_{\rm phys}),\quad K^t=-K.
$$
The tangent plane at the circle point $Y=b n$ with $n$ unit has normal $(-1,n)$ since $\rho=b+x+O(x^2)$. Thus $\alpha=0,\ \beta=bw$. This motion fixes the center $(b,0,0)$. If $w\ne0$, on an open subarc where $w\cdot n>0$ its forward flow goes into the open face. This follows by solving the restricted smooth vector equation on the surface with boundary, since the tangency includes its boundary and the inward component is positive. The flow of that arc sweeps an open patch by transversality. It lies on the sphere with center $(b,0,0)$ containing the circle. By analyticity the entire face lies on that sphere, so the generator of rotations about the $x$-axis is tangent everywhere. If $w=0$ this tangency follows at once since $K\ne0$.

Rotation about the $x$-axis therefore preserves the entire face. Its flow preserves $x>0$ and cannot reach the seam in finite time from there; the face is closed on compact subsets of $x>0$. The reflected face is invariant as well. It follows by the unbounded component description that $E$ and the envelope are invariant under all these rotations.

## RF2. Why a rotational Lipschitz envelope suffices

Apply the angular transport proof of R193 reproduced below to **each smooth physical material** $A,MA$. We justify the starting germ independently, since the envelope is only Lipschitz. Use as axial variable the physical $x$ and as cylindrical radial variable $\rho$. Choose the origin at the seam center. The common field on $E$ is $Z$ by the trace, Rellich and exterior uniqueness. The incident direction is perpendicular to the axis and the coefficient is one.

For every $m\in\mathbb Z$ the angular projection of the incident plane has $H^1$ norm on any fixed ball bounded by $C L^{|m|}/|m|!$. Indeed expand $e^{iz_{\rm phys}}$ in powers of $z_{\rm phys}=\rho\cos\theta$; no term of degree below $|m|$ contributes, and its first Cartesian derivatives are bounded by the same exponential type with a linear degree factor absorbed by increasing $L$. One may average rotated polynomials before differentiating, which also treats the axis. The rotation-invariant Dirichlet exterior inverse takes this boundary load to the scattered field with the same type of $H^1$ bound on any larger fixed truncation. The constant does not depend on $m$: it is the full solution operator at the fixed frequency. For Lipschitz walls this is obtained by a boundary lift and a coercive shift on the truncated domain with the exact outgoing sphere map, compact mass and Rellich uniqueness as in G2. The projection commutes with the inverse because both the exterior and the sphere map are invariant.

Evaluate the outgoing representation on a still larger sphere using the field and normal derivative there, bounded in $L^1$ with the same factorial by interior estimates. With real azimuth zero, complex radial coordinate $r$ near infinity and bounded complex height $z$, the distance root to a source point $Y$ on the sphere is $r-Y_1+O(1/r)$ on its physical branch. After multiplication by $r e^{-ir}$ both the outgoing kernel and its source normal derivative are bounded holomorphic functions through $1/r=0$. Thus the coefficients of that normalized scattered field still have the bound $C L^{|m|}/|m|!$ on this entire product. Summation against $\xi^m$ for $\xi=e^{i\theta}\in\mathbb C^*$ gives a single-valued holomorphic germ with bound
$$
       C\exp[C(|\xi|+|\xi|^{-1})].
$$
The reflected germ has the conjugate incoming version. This is precisely the infinity input in the appended proof: the part about the rotational reference producing this germ has just been replaced by the sphere argument for $E$. In its notation $\mu=(\xi+\xi^{-1})/2$ satisfies $|\xi|+|\xi|^{-1}\le 2|\mu|+2$.

The propagation, meridian path and compact-cut arguments below now apply to the true connected exterior and smooth zero wall of each physical realizer separately. They force both full walls to be invariant about the $x$-axis. Then rotating the equal data gives infinitely many matching incident directions. For clarity in the present model, on $Q$ the restrictions of the physical solutions for $A$ with these rotated incident waves have zero boundary data on both $I,\Sigma$ by the same real equality on the unbounded overlap. They are linearly independent by continuation in $G_A$ and nondecay of any nonzero finite sum of distinct incident planes. For example the mean of the squared modulus over growing balls tends to the sum of squared coefficients by integration of the nonconstant exponentials. A bounded Lipschitz room cannot have infinite Dirichlet multiplicity by compact embedding. This finishes the proof. The rotated directions are consequences of a hypothetical symmetry of both realizers; the datum used to infer that symmetry throughout RF is the one prescribed plane.


## L1. A real-analytic graph lemma including singular zero points

Let a \(C^\infty\) embedded surface \(S\) in an open subset of \(\mathbb R^3\) be contained locally in the zero set of a real analytic function \(F\) which is nontrivial as a germ at every point in question. Then \(S\) is real analytic there. We give the argument to avoid a regular-point assumption on the field.

First consider the scalar graph of a \(C^\infty\) real function \(h(t)\) near \(0\) with \(F(t,h(t))=0\) for a real analytic function of two variables, where \(F(0,z)\) is not identically zero near \(h(0)\). Call a smooth function flat at zero if every derivative there vanishes, including its value. Let \(m\ge1\) be the first integer such that \((\partial_z^m F)(t,h(t))\) is not flat. Such an integer exists since at some finite vertical order the value at zero is nonzero. Put \(G=\partial_z^{m-1}F\). Then \(G(t,h(t))\) is flat and \(G_z(t,h(t))=c t^k+O(t^{k+1})\) for a finite integer \(k\ge0\) and \(c\ne0\).

Choose \(N>k\), let \(P\) be the Taylor polynomial of \(h\) of degree \(N\), and write \(h=P+t^{N+1}v\) with smooth \(v\) by Taylor's integral formula. Analyticity gives
\[
 G_z(t,P(t))=t^k B(t),\quad B(0)=c,\qquad
 G(t,P(t))=t^{N+1+k} A(t)
\]
with analytic \(A,B\). Indeed the first assertion follows by comparison with \(G_z(t,h(t))\), and the second by first-order expansion in the last variable and flatness of \(G(t,h(t))\). Thus
\[
 t^{-N-1-k}G(t,P+t^{N+1}w)
          = A(t)+B(t)w+t^{N+1-k}w^2 C(t,w)
\]
extends analytically near \((0,v(0))\). Its value at \(w=v(t)\) is flat. Its \(w\)-derivative at that point of the graph over zero is \(c\ne0\). By the analytic implicit function theorem it has a real analytic zero branch \(v_0(t)\) with \(v_0(0)=v(0)\). The mean-value formula with derivative bounded away from zero shows \(v-v_0\) is flat. Put \(h_0=P+t^{N+1}v_0\).

For every \(j<m\), \(\partial_z^j F(t,h_0(t))\) is analytic and has zero Taylor series, hence vanishes identically close to zero. The order \(m\) derivative at \(h_0\) still starts with \(ct^k\). If \(\delta=h-h_0\) were nonzero at points tending to zero, Taylor expansion in the last variable and division of \(F(t,h(t))=0\) by \(\delta(t)^m\) at those points would give \(0=(ct^k+O(t^{k+1}))/m!+O(|\delta(t)|)\). This contradicts flatness. Therefore \(h=h_0\) locally, proving one-variable analyticity.

For a surface at a point taken to be zero, choose a transverse vertical direction in which some finite vertical derivative of \(F\) at the point is nonzero. This is possible since the first nonzero homogeneous Taylor polynomial cannot vanish on all directions off a tangent plane. In smooth graph coordinates over the horizontal plane write \(z=h(x)\), \(x\in\mathbb R^2\). Use an ordinary linear coordinate choice in space, so that \(F\) stays analytic. On a small disk the chosen finite vertical derivative remains nonzero along the graph. The one-variable result implies real analyticity along every real line segment in that disk, also at each interior point of the segment.

For completeness we check joint convergence of the Taylor series at the center. The homogeneous polynomials \(P_j(v)=D^j h(0)[v,\ldots,v]/j!\) satisfy \(|P_j(v)|\le K(v)^j\) for \(j\ge1\) on each unit direction \(v\). By Baire's theorem applied to the closed sets where all these inequalities hold with a common positive integer \(K\), there is an arc with a uniform bound. Rotating horizontal coordinates and restricting the arc, write \(v=(1,t)/\sqrt{1+t^2}\), \(a\le t\le b\), \(a<b\). Then \(P_j(1,t)\) has sup norm at most \(K_1^j\) on this interval. Interpolate at \(t_i=a+i(b-a)/j\), \(0\le i\le j\). The sum of absolute coefficients of each numerator polynomial \(\prod_{l\ne i}(t-t_l)\) is at most \((1+\max(|a|,|b|))^j\), and the absolute denominator is \(((b-a)/j)^j i!(j-i)!\). Using \(\sum_i1/(i!(j-i)!)=2^j/j!\) and \(j^j/j!\le e^j\) bounds all coefficients by \(K_2^j\), with a fixed \(K_2\). By homogeneity these are also the coefficients of \(P_j\) in the two variables. Thus the series defines an analytic function on a common smaller disk. It agrees with \(h\) near zero on each ray by the line Taylor series, and throughout the smaller disk by one-dimensional analytic continuation along each ray. This proves the surface lemma.



## G2. Boundary estimates used in the proof

Here are details of the analytic inputs, including the edge. All volume estimates in an unbounded domain are local up to its boundary on a prescribed large ball. One can use a larger concentric truncation enclosing all forcing and all cutoffs.

**Exterior solution operators.** The homogeneous Dirichlet outgoing problem on \(E\) or \(G_A\) has a bounded \(H^1\) solution operator for compactly supported \(L^2\) forcing and prescribed \(H^{1/2}\) boundary trace. To see this, truncate on a sphere of radius \(D\) strictly outside these sets of data. The outgoing Dirichlet to Neumann map on the sphere has multipliers \(h_\ell^{(1)\prime}(D)/h_\ell^{(1)}(D)\) in spherical harmonics. Their imaginary parts are strictly positive by the Bessel Wronskian, their real parts are nonpositive, and their moduli are bounded by \(1+(\ell+1)/D\). Indeed
\[
 |h_\ell^{(1)}(r)|^2=r^{-2}\sum_{j=0}^\ell
 \frac{(\ell+j)!(2j)!}{(\ell-j)!(j!)^2(2r)^{2j}} .
\]
For instance insert the finite radial polynomial expression for \(r h_\ell^{(1)}\) into \(u''+(1-\ell(\ell+1)/r^2)u=0\). Its squared modulus is a polynomial in \(1/r\) with constant term 1 and zero odd powers, since up to a constant phase and \(e^{ir}\) the polynomial is in \(i/r\) with real coefficients. It satisfies \(m'''+4(1-\ell(\ell+1)/r^2)m'+4\ell(\ell+1)m/r^3=0\), giving the displayed coefficients by recursion. Differentiate the log modulus and use the Wronskian to obtain the bounds.

Thus the truncated form with the sphere map subtracted is bounded on \(H^1\) and coercive after adding \(2\|u\|_2^2\). Lift boundary data, use compactness into \(L^2\), and use the imaginary part in the homogeneous problem to kill every sphere coefficient. The outgoing spherical continuation then vanishes and interior uniqueness gives zero. This proves invertibility and the stated estimate. The continuation used here is the standard outgoing expansion with radial factors \(h_\ell^{(1)}(r)/h_\ell^{(1)}(D)\). Convergence in \(H^1\) on bounded exterior annuli follows for \(H^{1/2}\) data by the integrated energy identity mode by mode, using the sign of the outer radial real part, the above derivative bound at \(D\) and the modulus bound \(D/r\). The outgoing condition and far field follow by Green representation on the sphere, first for finite sums and then by continuity of the layer integrals against the two sphere traces. In particular the kernel remains trivial when only the far field vanishes for an outgoing homogeneous solution outside a ball, by testing each outgoing mode at infinity. The incoming problem is obtained by conjugation. Total fields with the specified plane wave are obtained by solving for the scattered part. All uses of uniqueness from an open set below are for the constant coefficient Helmholtz equation on a connected open set, by analyticity in its interior.

**Right dihedron regularity.** On \(Q\) and \(E\), an \(H^1\) weak solution with \(L^2\) right side and zero Dirichlet trace is \(H^2\) locally up to the boundary, with norm bounded by a constant times the \(L^2\) right side plus the \(H^1\) norm on a larger neighborhood. Near the edge take normal distance coordinates to a smooth extension of the first face. The principal matrix in divergence form is block diagonal between normal and tangential variables, with a smooth positive density. The other face is a graph in one tangential variable over the normal distance and edge parameter. Its derivative in the normal distance vanishes at zero by orthogonality. Reflect evenly the two matrix blocks and density and oddly the solution and forcing through the Dirichlet face. The reflected graph is \(C^{1,1}\), and the coefficients become Lipschitz and uniformly elliptic. The equation holds weakly by testing the original equation against the reflected difference. A homogeneous Neumann condition on the second face would also reflect into a homogeneous Neumann condition by this same weak argument.

For clarity, the resulting local estimate on a flattened half patch follows by testing against \(-D_{-h}(\eta^2 D_h u)\) in either tangential direction, with \(D_h\) the difference quotient and \(\eta\) an interior patch cutoff allowed to reach the flat face. This test preserves zero Dirichlet trace and is admissible also for the homogeneous natural condition. The principal term bounds \(\|\eta\nabla D_h u\|_2^2\) from below up to an ellipticity factor. Terms from differentiating coefficients and the cutoff are bounded by \(K\|u\|_{H^1}(\|\eta\nabla D_hu\|_2+\|u\|_{H^1})\) by the Lipschitz bounds. The forcing term is bounded by the same expression with the first factor \(\|u\|_{H^1}\) replaced by its \(L^2\) forcing norm, since the difference quotient of the product is controlled by its first derivative. Absorb and pass to weak limits. Uniform ellipticity then recovers the second normal derivative in \(L^2\) from the equation. This works after \(C^{1,1}\) flattening, since that leaves coefficients Lipschitz. Smooth faces away from the edge require no reflection. In particular \(Z\) is \(H^2\) up to these faces on bounded sets, and \(q\in L^2(\Sigma)\).

**Robin inverse.** On \(X_Q=\{u\in H^1(Q):u|_I=0\}\) use the sesquilinear form
\[
 a(u,z)=\int_Q(\nabla u\cdot\nabla\bar z-u\bar z)
        +\int_\Sigma (C\gamma u)\overline{\gamma z}.
\]
The trace into \(L^2\) is compact on this bounded Lipschitz domain, so the form operator is an invertible positive shifted bulk operator plus a compact perturbation. In its kernel the imaginary part forces trace zero on \(\Sigma\). The normal derivative vanishes there too, in the weak sense. Extension by zero across an interior piece of \(\Sigma\) solves the homogeneous equation weakly and is zero on an open set. Thus the kernel is zero. This proves the bounded inverse on the full dual, including at any Dirichlet resonance. In particular \(L^2(\Sigma)\) Robin data give an \(H^1(Q)\) estimate.

**A trace estimate and its transpose.** If \(z\) solves the room Robin problem with datum \(h\in L^2(\Sigma)\), its trace on \(\Sigma\), extended by zero on \(M\Sigma\), belongs to \(H^1(\partial E)\) with norm at most \(K\|h\|_2\). The outgoing and incoming exterior Dirichlet to Neumann maps \(T_+,T_-\), using direction \(n\) into the exterior on \(\Sigma\) and the analogous direction on \(M\Sigma\), satisfy
\[
 \|T_\pm u\|_{L^2(\partial E)}\le K\|u\|_{H^1(\partial E)}.               \tag{G4}
\]
Each is symmetric for the bilinear pairing by the second Green identity and the vanishing of the sphere pairing between two outgoing solutions or two incoming solutions. The same estimate holds for the smooth exterior \(G_A\).

Here is a proof of the regularity needed for these statements. On a bounded patch of the room use a real smooth vector field \(X\) chosen globally so that \(X\cdot N\ge c_0>0\) on \(\Sigma\) and \(X\cdot N\le-c_0\) on \(I\), with \(N\) the outward normal of the room. At the edge take the difference of the two extended unit normals and combine the local choices by a partition of unity. Integrate the divergence of
\[
 X|\nabla z|^2-2\Re\big((X\cdot\nabla\bar z)\nabla z\big).
\]
The volume integral is bounded in absolute value by \(K(\|z\|_{H^1}^2+\|\Delta z\|_2^2)\) by cancellation of the mixed second derivatives. On \(I\) the boundary integrand for zero trace is \(-(X\cdot N)|\partial_N z|^2\). On \(\Sigma\) it is
\[
 (X\cdot N)(|\nabla_\tau z|^2-|\partial_N z|^2)
 -2\Re((X_\tau\cdot\nabla_\tau\bar z)\partial_N z).
\]
Absorbing the cross term bounds the tangential gradient on \(\Sigma\) and the normal derivative on \(I\) in \(L^2\) by \(K(\|z\|_{H^1}+\|\Delta z\|_2+\|\partial_N z\|_{L^2(\Sigma)})\).

For the initially weak solution use \((-\Delta+1)z=2z\) with fixed right side and approximate the Neumann data \(h-C\gamma z\) by smooth functions supported inside \(\Sigma\). The shifted mixed problem is coercive, hence these solutions converge in \(H^1\). Each belongs to \(H^2\) by the reflected homogeneous mixed estimate above near the edge and a smooth local Neumann lift away from it. The divergence identity for \(H^2\) functions is valid by the trace theorem and integration by parts. Each approximating trace on \(\Sigma\) vanishes along \(\Gamma\), since \(H^2\) embeds in continuous functions on this three-dimensional Lipschitz room by Sobolev extension. Thus it admits the asserted \(H^1\) zero extension on \(\partial E\) by the surface trace theorem. The uniform bounds and weak compactness give the claim for \(z\).

In the exterior choose a compactly supported \(X\) with positive dot product against both outward domain normals on the two faces. Use their sum near the edge. Apply the same identity with the opposite sign to bound the unknown normal derivative by the tangential gradient and local bulk norms. First take restrictions of smooth ambient functions for boundary data, subtracting their lifts to obtain \(H^2\) by the Dirichlet estimate. Such restrictions are dense in \(H^1\) on the Lipschitz boundary. Indeed one may localize by ambient smooth cutoffs to Lipschitz graph patches, approximate in the graph base by smooth functions, then extend in the vertical direction with a cutoff equal to one on the relevant graph. The exterior \(H^1\) estimate and weak definition of normal derivative pass the bound to the limit. This proves (G4).



## R193, propagation input

Work in coordinates on the reference axis with cylindrical variables \(r,\phi,z\), \(\xi=e^{i\phi}\). A coordinate translation contributes the same fixed unit phase to the original plane in both physical problems. Its horizontal component is nonzero, so
\[
 p=p_c\exp\{ik(r\mu(\xi)+d_z z)\},\qquad
 \mu(\xi)=c\xi+\bar c/\xi,\quad c\ne0,\quad |p_c|=1 .
\]
The rational map \(\mu:\mathbb C^*\to\mathbb C\) is proper of degree two, and \(|\xi|+|\xi|^{-1}\le C(1+|\mu|)\).

**Propagation of entire dependence on rotation through the true fluid of the competitor.** Denote its physical field by \(V=U_B\) and let \(X=-x_2\partial_{x_1}+x_1\partial_{x_2}\). For any \(x\in G_B\), the functions \(a_j(x)=X^jV(x)/j!\) are real analytic. On small complexified neighborhoods of any compact fluid path they are holomorphic and locally bounded by \(C^{j+1}\). Indeed the real analytic solution extends holomorphically to smaller complex balls and \(V(Q_s x)\) there is holomorphic for a fixed small complex angle \(s\), with Taylor coefficients \(a_j(x)\). By Rellich, on a far open region these are the coefficients of the actual reference field. On some open complex ball there the radial estimate above gives
\(\limsup_j\sup|a_j|^{1/j}=0\), by Cauchy's estimate on every fixed circle of the complex rotation angle.

This zero root bound propagates locally uniformly along any compact path in the connected own fluid \(G_B\). To see this take a finite chain of overlapping complex balls along the path, with a larger fixed ball of holomorphy at each step, and use the three-radius inequality for the supremum of a holomorphic function on concentric balls. It follows by applying the one-variable three-circle inequality on complex lines through the center. A root bound tending to zero on an inner ball and the fixed \(C^{j+1}\) bound on the outer ball give a root bound tending to zero on any fixed intermediate ball. The chain can be chosen by taking a uniform sufficiently small radius on each compact complex chart chain, stepping by less than a quarter of that radius, so the next inner ball lies in the previous intermediate one. Analytic extensions on overlaps used along the path agree with the actual fluid germ. Consequently
\[
                 T(s,x)=\sum_{j\ge0}s^j a_j(x)
\]
is entire in \(s\) and holomorphic on a **fixed local complex neighborhood of each fluid point for all \(s\)**, with normal convergence on every compact \(s\)-disk. The function is \(2\pi\)-periodic in \(s\), since this identity holds for the far reference germ and propagates in \(x\) by the identity theorem for each \(s\). For sufficiently small real \(\delta\) in a fluid chart, \(T(s,Q_\delta x)=T(s+\delta,x)\) follows first near small angles from the actual field and then for every complex \(s\) by its identity theorem. Equivalently, on any short real fluid orbit arc the angular continuation agrees with \(V\). These arguments only differentiate the physical solution in its own open fluid.

Suppose that at some \(x_0=(r_0,\phi_0,z_0)\in\partial B\), \(X\cdot\nu_B\ne0\). In particular \(r_0>0\). In a small real chart its smooth wall is the graph \(\phi=f(r,z)\); one side is its fluid. Choose a neighboring angular value \(\phi_*\) on the fluid side at the *same* \((r_0,z_0)\), still in the graph chart. The local angular continuation based at \(\phi_*\) is holomorphic across that graph for \((r,z)\) in a fixed complex bidisk and for all \(\xi\in\mathbb C^*\), by the preceding propagation and periodicity. For real \((r,z)\) near \((r_0,z_0)\) it has value zero at \(\xi=e^{if(r,z)}\), by continuation along the short true fluid arc and continuity at the real wall. This requires no analytic regularity of \(f\).

**A meridian path to the physical infinity germ.** Take a continuous piecewise smooth path in \(G_B\) from \((r_0,\phi_*,z_0)\) to a distant point and then on a radially outward horizontal ray at fixed height and azimuth. It may be chosen to miss the real axis: a curve in an open three-dimensional set can be perturbed off a line, or one can use a small polygonal perturbation of its compact portion. Its finite portion has positive clearance from the wall and the axis. Parametrize by \(0\le t<\infty\) so \(r_{\rm path}(t)=t+C_0\), \(z_{\rm path}(t)=z_\infty\) for all sufficiently large \(t\), and choose a continuous real lift \(\phi_{\rm path}(t)\). The two continuous functions \(r_{\rm path}(t)-t,z_{\rm path}(t)\) extend to continuous functions of \(u=1/(1+t)\) on \([0,1]\). Approximate them uniformly by real polynomials \(P(u),H(u)\), keeping their values at \(u=1\) exact by an arbitrarily small constant adjustment. Then
\[
                 r(t)=t+P((1+t)^{-1}),\qquad z(t)=H((1+t)^{-1})
\]
are rational functions real on the positive ray. With the approximation sufficiently close, the lift by the same \(\phi_{\rm path}(t)\) stays in the true fluid, has positive radius and starts at \((r_0,\phi_*,z_0)\). On the unbounded tail this follows also from boundedness of \(B\) and divergence of radius. At complex infinity \(r(t)=t+O(1)\) and \(z(t)=O(1)\).

For each finite path point choose a fixed nearby base azimuth \(\phi_b\) from its fluid chart. At \((r(t),\phi_b,z(t))\) apply \(T(s,x)\), with \(\phi_b+s=\phi\) and \(\xi=e^{i\phi}\); the choice of logarithm does not matter by periodicity. This gives holomorphy on a fixed small complex \(t\)-disk times the entire \(\mathbb C^*\). Consecutive such charts along the lifted path agree on overlaps: their nearby real base angles are joined in a common fluid chart, the short-angle shift identity gives equality for every \(\xi\) at nearby real \(t\), and holomorphic uniqueness gives the complex overlap. One may localize the \(t\)-disks in their natural order along the real interval. Repetitions in the spatial projection of the path correspond to different real parameter values and need no identification. The resulting branch therefore exists on a thin complex neighborhood of any fixed compact interval of the positive \(t\)-axis, times \(\mathbb C^*\). On the large positive tail it agrees with the reference germ. On a full complex infinity disk \(|t|>L_0\) that germ exists by the radial estimate, since \(r(t)=t+O(1),z(t)=O(1)\) there.

There is thus a conjugation-invariant compact \(K\subset\mathbb C_t\), with connected complement \(D\) containing \(0\) and \([0,\infty)\), on whose full product \(D\times\mathbb C^*\) this branch \(W(t,\xi)\) is single-valued and holomorphic. Explicitly take a large closed disk together with a narrow open notch removed along the nonnegative real radius, extending a little to the left of 0, and let \(K\) be the remainder. Cut the notch through the right edge of the disk. Take the disk radius well past \(L_0\) and the notch sufficiently narrow inside the path neighborhoods so that its overlap with the infinity germ is confined to the positive end where the two agree. Rounded ends or a finite thin rectangle suffice. The complement of the resulting compact set is connected. Its shape can depend on this individual path. In particular no statement about global continuation through a prescribed flat cut or through the interior of a competing body has been used.

On \(|t|\) large the two physical phases have the form
\[
 W=p_c\exp\{ik(r(t)\mu+d_z z(t))\}+t^{-1}e^{ikt}A_+(t,\xi)
\]
and \(W^\sharp(t,\xi)=\overline{W(\bar t,1/\bar\xi)}\) has the conjugate plane phase and \(t^{-1}e^{-ikt}A_-(t,\xi)\). Both amplitudes are bounded by \(C e^{C(1+|\mu|)}\). The factor \(t/r(t)\) and \(e^{\pm ik(r(t)-t)}\) are bounded at infinity. Removing \(r(t)-t\) and \(d_z z(t)\) from the plane phases costs at most \(C e^{C(1+|\mu|)}\) in either sense.

**Compact-cut argument.** On the common zeros of \(W,W^\sharp\) at large radius the product of their two phase equations gives \(|t|^2=|A_+A_-|\), and their separate absolute values give \(|\operatorname{Im}(k(\mu-1)t)|\le C(1+|\mu|)\). The latter bound extends trivially to bounded \(|t|\). The common zero set is proper, since for large positive real \(t\) and real azimuth the plane has unit modulus while the scattered field decays. On each irreducible one-dimensional analytic component, \(|t|\) is bounded over bounded \(\mu\)-disks by the product bound. The following compact-cut conclusion forces \(t\) constant there.

For completeness, the closure of the part above \(|\mu-1|\le n\) is compact in \(\mathbb C^*\times\mathbb C\) by properness of \(\mu\); added ends are in \(t\in K\). The holomorphic maximum comparison uses the base circle and all cut ends. An excess interior maximum on a local parametrized analytic branch is excluded by adding a small positive multiple of \(|\xi|^2+|t|^2\) to the logarithm of the modulus and applying the subharmonic maximum principle. Weierstrass preparation and local curve parametrization supply the finitely many branches and include ramification and vertical branches. Put \(L_n=L(n+2)\) with \(L\) larger than the phase constant and \(4k(1+\sup_K|t|)\). On the base circle and ends the holomorphic function
\[
 \frac{\tanh\big(\pi k(\mu-1)t/(8L_n)\big)}{\mu-1}
\]
with its removable value at \(\mu=1\), has modulus at most \(1/n\). On the curve the argument has imaginary part of modulus \(\le\pi/8\), so \(|\tanh|\le1\); at cut ends the argument has modulus \(<1/2\) and \(|\tanh w|\le2|w|\). Compact comparison and \(n\to\infty\) give \(|t|\le8L/(\pi k)\) throughout the curve.

For any point there at \(t_1\notin K\), polynomial separation in one complex variable gives a polynomial \(P_1\) with \(\sup_K |P_1|=1<|P_1(t_1)|\). This follows by Runge approximation on \(K\cup\{t_1\}\), whose complement is connected. The logarithm of the supremum of \(\max(1,|P_1(t)|)\) over each \(\mu\)-fiber of the curve, with floor one also at an empty fiber before taking the logarithm, is bounded above, upper semicontinuous, and subharmonic on \(\mathbb C\). Upper semicontinuity follows by the compactness and cut-end floor. For harmonic comparison on a disk with nonnegative harmonic majorant \(h\) at its boundary, take a holomorphic \(H_1\) with real part \(h\) and compare \(P_1(t)e^{-H_1(\mu)}\) on the curve over the disk. The floor ensures the bound also at cut ends. Continuous harmonic boundary data may first be approximated by harmonic polynomials on the closed disk. The subharmonic function is constant by Liouville's theorem, with positive value by the selected fiber. Its maximum is therefore attained at an actual curve point. The maximum principle on the complex curve makes \(P_1(t)\) constant on its irreducible component, hence \(t\) constant. This proves the asserted conclusion, including for cuts not lying on the real line.

At the initial wall chart, for every real \(t\) sufficiently close to zero on the positive side,
\((t,e^{if(r(t),z(t))})\) is a common zero by the physical trace and conjugation. Near its initial point a proper analytic set in the complex surface has finitely many curve branches and isolated points. Each of those branches belongs to a closed irreducible analytic curve component of the one-dimensional part in the product and hence has constant \(t\). This cannot contain the displayed arc with its interval of different \(t\). The contradiction rules out every transverse angular wall point of \(B\).


## DP3. Finite order of the true boundary pressure

Suppose toward a contradiction that for a subsequence and some fixed $\gamma>0$,
$(e+\delta_j)L^\gamma\to0$. Pass to a convergent subsequence of phases, with limiting projection $u_*=Z_*^{\phi_*}$ in the exterior. It cannot vanish identically since the unit incident real projection has modulus one on an unbounded sequence of planes and the scattered correction is $O(1/r)$. The smooth function
$$
             a_*(y)=\partial_t u_*(y,h_*(y))
$$
has a nonzero derivative of some finite order $m\ge0$ at $p$. Here is a proof of the finite-order assertion.

If all jets vanished, the zero boundary value and the equation solved for the second transverse derivative in flattened coordinates would make the whole solution flat. Lift to the harmonic function $e^\tau u_*$ in four dimensions and use smooth boundary normal coordinates on the product cylinder, orthonormal at the point. Odd reflection of the lifted function and even reflection of the density-weighted inverse metric $A$ give a weak divergence form equation across the plane, because the metric has zero mixed normal entries and the fluxes agree. The matrix is Lipschitz and $A(0)=1$ in matrix notation. Below are details of the elementary frequency bound so that no boundary analyticity assumption enters.

Use $v$ for this real reflected function, $n=4$, and set
$$
 \mu=\hat x^t A\hat x,\quad X=Ax/\mu,\quad
 H(r)=\int_{\partial B_r}\mu v^2,\qquad
 D(r)=\int_{B_r}\nabla v\cdot A\nabla v .
$$
Here $\mu=1+O(r)$ has bounded derivatives, $X=x+O(r^2)$ has derivative $\mathrm{Id}+O(r)$, and $X\cdot\hat x=r$. Neither $D$ nor $H$ can vanish at a small radius by the equation, oddness and nontriviality in the connected exterior. The identities
$$
 \begin{split}
 H'&=((n-1)/r+O(1))H+2D,\\
 D'&=((n-2)/r+O(1))D+2\int_{\partial B_r}(A\nabla v\cdot\hat x)^2/\mu
 \end{split}
$$
hold for almost all radii. For the first use $D=\int_{\partial B_r}v A\nabla v\cdot\hat x$ and integrate the tangential term by parts on the sphere; the tangential part of $A\hat x$ is $O(r)$ with bounded surface derivatives. For the second integrate the divergence of $X(\nabla v\cdot A\nabla v)-2(X\cdot\nabla v)A\nabla v$. The bulk term is $(n-2)D+O(rD)$ by the derivative estimates. These integrations hold on the two smooth halves with matching interface fluxes, or by local $H^2$ regularity. Weighted Cauchy gives $(\log(rD/H))'\ge-C$. Thus $rD/H$ is bounded above as $r\downarrow0$, and integration of the first identity gives $H(r)\ge c r^K$ for some finite $K$. This contradicts flatness.

Choose a fixed unit direction $\xi$ with $\partial_\xi^m a_*(p)\ne0$, by polarization (arbitrary for $m=0$). If $L$ remains bounded, (DP.3) yields a genuine limiting Helmholtz field across the ball agreeing with $u_*$ in the exterior by interior compactness. In this case the two graph identities already contradict the nonzero derivative as detailed in DP5.



# Exclusion of a smooth rotational buried collar, including a flat error in the confocal parabola

## FB1. Result and the two uses of the physical field

Use the setup and notation of CP1–CP5. Assume only that the **buried** arm of \(A\) is rotational on a whole collar of the circle. There is no corresponding assumption on the exposed arm, on any distant wall, or on the angular variation of the actual field. Then the two full physical far fields cannot agree.

Here are the inputs. Under a match CP2 supplies the glued symmetric physical total, its uniform one-sided Taylor estimates, and the nontriviality in every cosine order, for both phases in the strong form proved there. CP3–CP5 give the flatness of the actual two-sided wall in the coordinates of (CP1). The local proof below makes this flat error vanish identically on a buried collar. The last paragraph of CP5, with DA and L1, then rules out the match. In particular the use of the plane and the two radiation conditions in CP2 is essential in the argument. One cannot substitute an arbitrary nonzero local solution with an isolated angular dependence.

We give the details because three distinctions matter here. The exact exposed arm gives two common zeros of the complexified physical phases. Its angular dependence is retained. The buried arm supplies a *scalar* radial displacement common to all angles. Finally the multiplier that transfers a buried trace to real exposed radii is exponentially small at large Mellin frequencies. We use the two limiting **complex** radii of the exposed identity to avoid any division by this small multiplier.

Use \(Y=\sqrt{\rho/b}\,U\) for the weighted glued total and take its real components, allowing a constant real invertible change of those components. All complexifications of real components are holomorphic continuations. Put
\[
 \xi=s+it,\quad \eta=s-it,\quad L=V_0,\quad T=V_1=4b^2-2L,
 \qquad V(s)=b^2(1+s)^2+\frac{1/4+\partial_\theta^2}{(1+s)^2}.
\]
Here \(V_k=[s^k]V(s)\). Equation (CP5) gives
\[
 Y_{\xi\eta}=-K Y,\qquad
 K(\xi,\eta)=\tfrac14\big[V((\xi+\eta)/2)+V((\xi-\eta)/(2i))\big].
 \tag{FB1}
\]
The same letter \(Y\) denotes the field in characteristic coordinates. The reflection is \((\xi,\eta)\mapsto(i\eta,-i\xi)\). Write \(\pi(s)=Y_t(s,0)\) in real meridian notation for the **formal** pressure on the axis \(t=0\), with coefficients depending on \(\theta\). The formal trace there is zero. This follows at every order from the actual smooth wall and CP5, and includes the corresponding formal complex directions.

Parametrize the negative arm by the modulus \(r=|\xi|\). Its two characteristic coordinates are
\[
                \xi=-r e^{-i\delta(r)},\quad \eta=-r e^{i\delta(r)},
                 \qquad h(r)=r\delta(r).
\]
The change of parameter is smooth and nonsingular at zero. Both \(\delta\) and \(h\) are real, flat and independent of \(\theta\). Locally the open rotational sector of the glued field is
\[
             D=\{0<r<r_*,\ -\pi/2+\delta(r)<\arg\xi<\pi-\delta(r)\}.
\]
In particular \(D=i\overline D\), with the bar here denoting conjugation of a set. We suppose for contradiction that \(h\) is nonzero arbitrarily close to zero.

## FB2. Characteristic data up to the varying rims

The following estimates are all local. We may decrease \(r_*\) finitely many times. We use Fourier order \(n\in\mathbb Z\) in \(\theta\). Bounds called exponential below mean \(C e^{-c|n|}\) for some \(c>0\). A fixed number of derivatives or any specified finite Taylor order is allowed, with changed constants.

First the field and its fixed meridian derivatives have exponential bounds on the closed small sector. For the field in the energy norm this follows by differentiating along \(\theta\), which commutes with the physical operator and preserves the zero trace. More explicitly the local gradient estimate by testing with a squared radial cutoff times the solution bounds the gradient norm on the inner tube by \(C(1+d^{-1})\) times the value norm on the larger tube for cutoff gap \(d\). The metric is uniformly comparable to the product metric since \(\rho\) is bounded away from zero. Apply this estimate to successive angular derivatives, with \(m\) equal gaps across a fixed annulus of radii, using that the next angular derivative is controlled by the gradient. This gives \(C(C_0m)^m\) for the value norm of the derivative of order \(m\). Choosing \(m\) a sufficiently small multiple of \(|n|\) gives the assertion in \(L^2\). All fixed derivatives of the individual modes are bounded without the exponential by the smooth physical bounds in CP2. To pass to a fixed pointwise derivative of order \(k\), use sectors with a uniform interior cone at every point on a smaller tube, including at the vertex. Such cones exist by the two smooth transverse sides, for instance by moving in the outward radial direction of the physical circle. On a cone of size \(d\), Taylor's inequality through degree \(2k+3\) and norm equivalence for these polynomials bound the derivative by \(C_k(d^{-k-1}\|Y_n\|_2+d^{k+4})\). Choosing \(d\) exponentially small gives the result. Taylor remainders to every fixed order have the same bounds times their indicated powers of \(r\), by integration on paths from zero consisting of a ray in the sector and an arc of length \(O(r)\). The jets at zero are the common jets of CP2.

We record the characteristic construction for this domain. For each order construct the scalar kernel \(R(\xi,\eta;\alpha,\beta)\) solving (FB1) in its first pair, equal to one on \(\xi=\alpha\) and \(\eta=\beta\). Double integration and iteration on a full small bidisk give bounds \(e^{C(1+|n|)r_*}\) by the series with terms \((C(1+|n|)r_*)^{2j}/(j!)^2\). Derivatives of fixed orders allow the same type of bound on a smaller disk. For \(\alpha\in D,\ \beta\in\overline D\), put \(P=(\bar\beta,\beta), Q=(\alpha,\bar\alpha)\) and use
\[
 \frac{Y_n(P)+Y_n(Q)}2+
 \frac12\int_P^Q
     (R Y_{n,\xi}-Y_n R_\xi)d\xi-(R Y_{n,\eta}-Y_n R_\eta)d\eta .
 \tag{FB2}
\]
The integral is on the real meridian slice. Its form is closed by (FB1). The sector is simply connected. The two antiholomorphic endpoint derivatives cancel by the prescribed values of \(R\) and its tangential derivatives there. Thus this gives the holomorphic extension, agreeing on the real slice and satisfying (FB1) by the identity theorem. One may use arcs to a fixed interior ray and the segment on that ray, also allowing limiting endpoints zero. In particular the extension with second argument zero, denoted by \(f_n(\xi)\), is smooth to the sides away from zero. Its fixed derivatives are bounded exponentially by the preceding estimates and (FB2), differentiating the endpoint and kernel. These derivatives have common limits at zero from those formulas, since the paths have length \(O(r)\) for this restriction. Integration along the same paths gives the differentiated power expansions. Their coefficients are the restrictions of the complexified jets. Indeed the double integral equation with data \(f_n(\xi),f_n(i\eta)\) recovers the extension by iteration, using symmetry for the second trace and zero constant term. The two-variable series through any finite order follows by substitution along the paths, with the double-iteration bound above. Restriction to the real slice identifies the coefficients uniquely. The same reasoning gives the joint expansions up to both rims. All these arguments keep an exponential bound by reducing the radius. They therefore apply to the full sum, even on some complex angular strip.



# Hyperbolic meridian segments and the true limiting rays

## AG1. Purpose and notation

This chapter supplies the characteristic continuation used in AQ. In particular it addresses a difficulty with applying FB to an arm that is only *approximately* rotational. A fixed exponential rate of decay in the angular modes need not be available. A general bound by $\exp(C |n| r)$ for the characteristic kernel then does not justify the common-root identity at the limiting complex arguments. Here we prove that on the required products the true field continues with only polynomial costs in the angular mode $n$.

Use the confocal coordinates $(s,t)$ of (K1), and
$$
            \xi=s+it,\qquad \eta=s-it .
$$
An independent pair $(\alpha,\beta)$ in these variables has associated real meridian points
$$
              Q:\ \xi=\alpha,\qquad P:\ \xi=\bar\beta .
$$
The metric used below is the pullback of $(d\rho^2+dx^2)/\rho^2$ on the physical meridian with cylinder radius $\rho$ and axial coordinate $x$. It has the expression
$$
       g(s,t)(ds^2+dt^2),\qquad
       g(s,t)=(1+s)^{-2}+(1+t)^{-2}                             \tag{AG1}
$$
by (K1) and (K4).

Let $D$ be a simply connected meridian open sector of complete real fluid circles in this chart. The weighted total $Y=\sqrt{\rho/b}\,Z$ is smooth with common jets at the corner and bounded derivatives of every fixed order, including the angular derivatives. In a physical match this follows from gluing as in K1. Its Fourier coefficients $Y_n$ solve (FB1). For each $n$ separately the formula (FB2) continues $Y_n$ to $D\times\bar D$. The argument uses the scalar equation, the path independence and the two end differentiations in FB2. There is no summation over $n$ yet.

## AG2. An estimate along a real geodesic

**Geodesic estimate.** If the short geodesic segment of (AG1) from $P$ to $Q$ is in $D$, then
$$
   |Y_n(\alpha,\beta)|
     \le C(1+|n|)^C
       \sup_{PQ}\big(|Y_n|+|\nabla_{s,t}Y_n|\big),               \tag{AG2}
$$
where the right side uses the **real** meridian. Uniform constants work near the origin. Each prescribed finite set of derivatives in the two complex coordinates has the same type of bound using sufficiently many real derivatives and a possibly higher polynomial. The estimates hold also by limits on the sides when the segments are obtained by interior approximation.

Here are the details. A local disk coordinate $p+iq$ puts the physical hyperbolic metric into
$$
             4(dp^2+dq^2)/(1-p^2-q^2)^2
$$
and makes the geodesic segment a real interval. For example write the physical half-plane using the holomorphic choice of $\rho\pm ix$ on the $(s,t)$ plane and use $(w-w_P)/(w+\bar w_P)$ followed by a rotation sending the image of $Q$ to the positive real axis. Direct differentiation gives the metric displayed above. The real diameter is a geodesic, as is clear by reflection or the geodesic equation. All maps and their inverses are analytic with uniform bounds on fixed small complex neighborhoods of the relevant compact charts, including all rotations. Endpoints coinciding are treated directly by the real-slice estimates.

In these coordinates the meridian equation is
$$
 Y_{n,pp}+Y_{n,qq}
      +\left(V(p,q)+\frac{4(1/4-n^2)}{(1-p^2-q^2)^2}\right)Y_n=0 ,
$$
where the factor $V$ multiplying the physical wave number squared is analytic and uniformly bounded independently of $n$. This follows by the conformal scaling of the original meridian equation. In the transformed independent characteristic variables the evaluation at $(\alpha,\beta)$ has both arguments real, equal to the two ends of the interval, because the first undergoes the holomorphic change and the second its conjugate-coefficient change. Thus we evaluate at $q=i\tau$ and $p$ real, where $p-\tau,p+\tau$ are the two ends in some order. The same continuation exists throughout the intervening characteristic diamond up to this time. Both characteristic arguments throughout it are on the real interval in the new coordinate. In particular the two original arguments belong to $D,\bar D$ as required by (FB2).

Set $B(\tau,p)=Y_n(p,i\tau)$ in these coordinates. Then
$$
 B_{\tau\tau}-B_{pp}+(1+n^2 a)B=d B,\quad
 a=\frac4{(1-p^2+\tau^2)^2},\quad d=1+V(p,i\tau)+a/4.             \tag{AG3}
$$
The initial values are $Y_n$ and $iY_{n,q}$ on the real interval. The coefficient $a$ is positive real and uniformly bounded above and below, and its derivatives and $d$ are bounded. We may reverse time. Integrate
$$
        |B_\tau|^2+|B_p|^2+(1+n^2 a)|B|^2
$$
over the real initial interval shortened at both ends at speed one. The derivative of the integral is at most a constant times the integral by (AG3). Indeed the boundary terms are nonpositive by $2|B_pB_\tau|\le |B_p|^2+|B_\tau|^2$, and the interior terms are $2\Re(d B\bar B_\tau)+n^2 a_\tau |B|^2$. This controls the energy by the initial one with a uniform constant. Use the one-dimensional d'Alembert formula with forcing $(d-1-n^2 a)B$. Its integral over the diamond is bounded by a polynomial in $1+|n|$ times the initial data supremum by Cauchy–Schwarz and this energy bound. This proves (AG2) even for arbitrarily short intervals. For derivatives differentiate (AG3) first in $p$. Each added forcing consists of lower derivatives with coefficients of at most quadratic growth in $n$. The same energy estimate with the forcing norm squared added to its right side, followed by the same formula, proves the claim by induction. Apply the argument also to time derivatives, using (AG3) for their initial values and differentiating in increasing total order. The complex characteristic derivatives are linear combinations of these derivatives with uniformly controlled changes of coordinate.

Thus on open sets of pairs with such segments the full sum is holomorphic in both characteristic coordinates for every real $\theta$, with locally uniform estimates after any fixed number of angular differentiations. Indeed the smooth real estimates allow arbitrary polynomial decay by integration by parts. The segment condition is used geometrically on real points before continuation.

## AG3. The inward bow of the geodesics

Suppose
$$
 D=\{0<r<r_*,\ -\pi/2+\delta(r)<\arg\xi<\pi-\delta(r)\},
                   \qquad r=|\xi|,                              \tag{AG4}
$$
where $\delta$ is smooth and flat at zero. Take $\beta=r e^{i\phi}$ with
$$
       0\le\phi\le\pi/2-\max(0,\delta(r)),\qquad
                           |\alpha-\beta|<r^4 .                  \tag{AG5}
$$
Then the short geodesic from $P$ to $Q$ is in $D$ for small $r$, with a possible endpoint on the side at the limiting value of $\phi$. The reflected assertion with $\alpha$ fixed near the lower limiting ray and $\beta$ varying follows by conjugation and interchange of the two arguments.

To verify this, the segment remains at distance $O(r)$ from the vertex, and differs from its straight chord by $O(r^2)$ with the same estimate for derivatives in a unit interval parameter. This follows by the coordinate formula in AG2, parametrizing the real diameter by its affine coordinate and using bounded second derivatives of the inverse. Away from $\phi=\pi/2$ the chord has $s\ge c r$, so it lies well inside. Work from now on at $\phi$ sufficiently close to $\pi/2$. Write $u=t(P)<0<v=t(Q)$, with $-u,v$ comparable to $r$. The geodesic is a graph $s=S(t)$ with $S'=O(r)$ by the chord estimate, since its chord slope is $O(r^3)$. For $l=\frac12\log g$ the graph equation is
$$
             S''=(1+(S')^2)(l_s-l_t S').
$$
It follows by differentiation of the length functional $\int e^l\sqrt{1+(S')^2}\,dt$. Since $l_s(0,0)=-1/2$, we obtain $S''\le -1/4$ for small radii. In particular
$$
             S(t)\ge s(P)-C r^3(t-u)+(t-u)(v-t)/8 .              \tag{AG6}
$$
For $u\le t\le0$ the lower side of (AG4) is a smooth flat graph $s=L(t)$ with $s(P)\ge L(u)$ and $|L'|=o(r)$ on this interval. Inequality (AG6) gives $S>L$ except possibly at $P$. On $0\le t\le v/2$, $S\ge c r^2$ by (AG6) and $s(P)\ge0$. On $v/2\le t\le v$ the positive $t$ is comparable to $r$, and the other side of (AG4) is not reached since any negative $s$ here has modulus at most $C r^4$. This proves the assertion. In particular, even at $\phi$ tending to $\pi/2$ the transverse disk $|\alpha-\beta|<r^4$ in the **other** characteristic argument is available. A straight chord alone would not supply this disk.

## AG4. Expansion and the exposed identity

On the pairs (AG5) the full Taylor expansion through every finite degree, including its fixed differentiated estimates, holds for the continued field. We give a useful justification with polynomial costs. For an assigned degree $m$ take the polynomial of the real meridian jets of $Y_n$ through degree $m$. Its coefficients decay faster than any inverse power of $1+|n|$. On the real segment the remainder through $k$ derivatives is $O(r^{m+1-k})$ with the same type of rapid decay by the common smooth estimates. The polynomial residual in the meridian equation vanishes through degree $m-2$ and so is $O(r^{m-1})$ throughout the small complex chart of size $O(r)$, also with rapid decay, by analyticity of the equation coefficients and the polynomial dependence on $n$. After the coordinate change in AG2 this residual times the conformal factor is an additional forcing in (AG3). The same energy and d'Alembert estimates give at worst a polynomial factor in $n$ for the forcing and the initial remainders, without a negative power of the interval length. Fixed derivatives consume at most a fixed number of powers of $r$ by the differentiated version, including the initial values obtained from the forced equation. Taking $m$ sufficiently large therefore gives any stated finite expansion order, with the higher polynomial terms then estimated directly. This proves the assertion after summation.

Suppose both formal axes are zero for the field, and let $\pi(s)$ denote its formal pressure $Y_t(s,0)$ as in FB1. Suppose also the actual positive arm, with zero Taylor series of its transverse displacement, is a common zero of the two real components. On an open angular arc where some component has leading nonzero pressure $s^{j-1}C(\theta)$, uniformly nonzero after shrinking the arc, suppose as in FB3 that its leading field polynomial there is a nonzero multiple of $(\xi^j-\eta^j)/(2i)$. The actual continued values at the upper limiting point of (AG5) then satisfy the collinearity test
$$
   |\det(p_*(\beta),Y(\beta,\beta,\theta))|
                   \le C_M r^M |Y(\beta,\beta,\theta)|           \tag{AG7}
$$
for any fixed $M$ and a sufficiently long truncation $p_*$ of $\pi$. This includes boundary values by limits.

Indeed, for each such $\beta$ the chosen component has a simple root in $\alpha$ differing from $\beta$ by $O_m(r^m)$ for every fixed $m$. At the center the value is flat by the diagonal formal trace. Its derivative in $\alpha$ has size at least $c r^{j-1}$ and the second derivative is $O(r^{j-2})$ on (AG5), by the expansion just proved. Rouché's theorem on circles of radius $r^m$ with $m\ge5$ gives the claim with uniqueness in the disk of radius $r^4$. This root continues holomorphically with $\beta$ in the open sector swept by (AG5) and a small extension about the initial positive ray, using the same geodesic criterion there. The actual positive common arm supplies an arc of roots in that starting region for each real $\theta$. Thus the second component vanishes on the same graph by the identity theorem, and by continuity at the endpoint. Integrating $Y_\xi$ from this root to $\xi=\beta$ gives (AG7) since $2iY_\xi$ on the diagonal has the formal series $\pi(\beta)$ and a component of the integrated average has size at least $c' r^{j-1}$. At the lower end use $-2iY_\eta$ instead. No complex angular strip and no analyticity of the physical negative wall are used.

This geodesic argument proves the true endpoint test before any radial construction, weight or angular cutoff. It does not assert analyticity across an arbitrary wall.


# Every divergent family of tilted sections must have infinite angular rank

## FT1. Statement

Use the physical one-room circular mirror geometry of CP1 with the specified incident wave and no hidden common fluid. Work on the positive exposed face of $A$ with axis $x$ and $z_{\rm phys}+iy_{\rm phys}=\rho e^{i\theta}$. In this chapter $\lambda>0$ is **any fixed number**. Set
$$
            v=x+\lambda(\rho-b).
$$
Near the seam the positive face has a smooth chart
$$
            \rho=R(v,\theta),\qquad R(0,\theta)=b,\quad v>0 .     \tag{FT1}
$$
Indeed $\rho=b+x+O(x^2)$ uniformly in angle. For $\lambda=1$ this is the graph of the question with $v=\sqrt2\,u$ and $R=b+u/\sqrt2+H_A(u,\theta)/\sqrt2$.

**Theorem FT.** Suppose there is a physical mirror match. Choose any closed angular interval $J$ with nonempty interior, and any finite-dimensional space $V$ of continuous angular functions on $J$, real or complex. Then for the actual sections
$$
                 \Delta(v)=\operatorname{dist}_{C(J)}
                                     (R(v,\cdot)|_J,V)
$$
there exist $v_0,C>0$ such that the following hold.

1. For distinct $v_i\in(0,v_0)$ and positive integers $m_i$ with
$$
                  \partial_v^j R(v_i,\cdot)|_J\in V
                           \quad (0\le j<m_i)
$$
one has $\sum_i m_i v_i\le C$.
2. For $0<r<v_0/2$,
$$
               \int_r^{2r}\log^+\!\frac1{\Delta(v)}\,dv\le C ,
         \qquad
                 \sup_{r\le v\le2r}\Delta(v)\ge e^{-C/r}.        \tag{FT2}
$$
Here $\log^+$ is the positive part of the logarithm and the log integrand is $+\infty$ at zero distance.

In particular, if $v_i\downarrow0$ and $\sum_i v_i=\infty$, the actual angular functions of those sections span an infinite-dimensional space even when restricted to an arbitrary fixed open arc. The conclusion applies directly to $H_A$ at $\lambda=1$, by adding the constants to $V$. It excludes a representation by **any finite collection of angular shapes**, even one required only on that sequence and that arc. The shapes need not be trigonometric polynomials or analytic. The corresponding exclusion for an open two-variable patch follows below without any radial density assumption.

The proof combines a real geodesic estimate on the actual field with a global use of boundedness at the axis. In particular we do not assume that the coordinates $(v,\theta)$ remain regular on the whole face or that the surface is star-shaped or convex. The strict positivity of $\lambda$ is used. The case $\lambda=0$ is not claimed.

## FT2. An automatic tangent disk for an exposed patch

Assume a match. Rellich, equality on the common exterior and the one-room gluing give the true weighted total $Y=\sqrt{\rho/b}\,Z$ as in K1. A connected open exposed face is analytic and contains no nonempty rotational patch by RF, including its original continuation and pure-wave argument. Its analyticity also follows directly from the analytic nodal surface argument of L1 since the opposite field is defined through the open face. The face in $x>0$ is connected, as it contains a connected collar of the sole seam and another component would be both open and closed in the connected complete physical wall. It is closed relative to $x>0$.

Put
$$
 u=(\rho-b+x)/\sqrt2,\qquad a=(\rho-b-x)/\sqrt2,\qquad
 v=c u+d_* a,\quad c=(1+\lambda)/\sqrt2,\quad d_*=(\lambda-1)/\sqrt2 .
$$
Consider one nonzero real physical projection. Its transverse jets on the seam cannot all vanish identically on an open angular interval. Otherwise all derivatives including angular derivatives would vanish at an interior point of that interval. This contradicts the finite-order argument in DP3 on the physical smooth boundary of $A$. The projection is nontrivial by the own outgoing condition and the incident projection on an unbounded sequence of planes. In particular on a subinterval of the interior of $J$ there is a first nonzero degree $j$ of the transverse field jet, with all lower coefficients vanishing on the interval and leading coefficient nonzero throughout a smaller closed interval $J_0$ with interior. The leading homogeneous polynomial is harmonic by the equation, and zero on the limiting axes by the smooth boundary and its reflection. Its derivative in $a$ on $a=0$ is $C(\theta)u^{j-1}$ with $|C|$ bounded below on $J_0$, since a nonzero homogeneous harmonic polynomial with zero trace on that line has this form of normal derivative.

We use AG2 in the coordinates $u,a$, whose metric is $(du^2+da^2)/\rho^2$. The proof of (AG2) applies unchanged in these orthogonal meridian coordinates. For complete circles take
$$
              D=\{u>B a^2,\ u^2+a^2<r_*^2\}
$$
on the **real** meridian for sufficiently large $B$ and small $r_*$. Indeed the reflected true fluid side is $u>H_A(a,\theta)$ for both signs of $a$, and $H_A=O(a^2)$ uniformly. Thus this simply connected set is available without a rotation hypothesis on any wall. The edge jets and all their smooth estimates come from the reflected physical field in this set.

Take $M>0$ fixed, and complex $v,a$ satisfying
$$
        0<|v|<r_0,\qquad \Re v>D_0 |v|^2,\qquad
                 |a|\le M |v|^2,\qquad u=(v-d_*a)/c .             \tag{FT3}
$$
For sufficiently large $D_0$ and small $r_0$ the real endpoints with coordinates $u+ia$ and $\overline{u-ia}$ are joined by a short geodesic inside $D$. Their real $u$ coordinates are at least $(\Re v)/c-C_M |v|^2$ and their moduli are at most $C_\lambda |v|$ after decreasing $r_0$. The short geodesic differs from the chord by $O_\lambda(|v|^2)$ by the coordinate proof in AG3. Taking $D_0$ large gives strict inclusion throughout. Hence the full projection is holomorphic in $v,a$ for each real $\theta$, with uniform power expansions to any finite order on (FT3). This follows from AG2 and the forced Taylor remainder argument of AG4, using the meridian jets in $u,a$ and the segment bound just proved. It requires no angular strip up to the wall.

Write $h_2(\theta)=[u^2] H_A$. The actual zero trace determines the pure $u^{j+1}$ term of the next homogeneous polynomial as $-C h_2 u^{j+1}$. Substitution on (FT3) thus gives for the chosen projection
$$
     C(\theta)c^{1-j}v^{j-1}\big(a-h_2(\theta)v^2/c^2\big)
                           +O(|v|^{j+2}).                        \tag{FT4}
$$
Use $M$ larger than the supremum of $|h_2|/c^2$ plus one. By Rouché's theorem there is exactly one simple root in $|a|<M |v|^2$ for every small $v$ in (FT3), uniformly on $J_0$. It depends holomorphically on $v$ and agrees for positive real $v$ with the actual exposed face by its zero trace. Thus
$$
                   R(v,\theta)=b+(v-d_*a)/(c\sqrt2)+a/\sqrt2
$$
at that root is a bounded holomorphic function of $v$ on the same tangent region, for every $\theta\in J_0$. In particular the same disk $|v-v_c|<v_c$ with sufficiently small $v_c>0$ works for the whole arc. This statement was deduced from matching.

## FT3. Transport of a finite angular space across folds

We show that even on this one arc the real functions $R(v,\cdot)$ for all small positive $v$ cannot belong to one finite-dimensional angular space. Suppose they do. Choose a basis of their restrictions from finitely many real slices. These basis functions extend to real analytic periodic functions $B_1,\ldots,B_d$ on the full circle since the exposed face is analytic and the chart is regular on the whole small collar. The representation then holds on the full circle for each of the real slices by the identity theorem in $\theta$. Complex linear spans may be used throughout.

Write $\mathcal S$ for the connected positive face. It meets the positive $x$ axis, and its intersections with that axis are isolated. Indeed in the plane $x=0$ the only boundary is the seam circle. Points just inside the circle in the plane are material by the specified side, so the axis origin is in $A$. A ray in increasing $x$ must leave the bounded material. Any accumulation of axial boundary points at positive $x$ would put an interval of that line on the analytic surface, by restriction of an analytic local defining equation. Such an interval would continue on the whole positive axis, since a finite endpoint belongs to the relatively closed face and the same analytic argument extends it. This is impossible by boundedness. Compactness and the gap about the origin now give a finite nonempty set of axial points. Removing them from the connected open surface leaves it connected, by local paths around points in two dimensions. Denote the remaining surface by $\mathcal S^*$.

Here is the continuation principle used twice below. In any regular chart $(v,\theta)$ on $\mathcal S^*$, view $\rho$ as a function of those coordinates. The determinant
$$
       \det\big[\partial_\theta^k (B_1,\ldots,B_d,\rho)\big]_{k=0}^d
                    =0\qquad(v\ \text{held fixed})              \tag{FT5}
$$
holds in all these charts. In fact it holds on the starting collar. The angular derivative at fixed $v$ is a quotient of analytic vector fields and scalar functions on the surface. More explicitly use the analytic unit normal $\nu$ consistent with the wall orientation, $X=\nu\times\nabla v$, and $p=d\theta(X)$. Both $X,p$ are analytic away from the axis, since the angular one-form is single-valued there. On the regular set $p\ne0$, the derivative is $X/p$. Clearing a fixed high power of $p$ in (FT5) gives an analytic identity on the connected $\mathcal S^*$, proving the assertion across all folds. At a regular patch (FT5) means that for fixed $v$ the local angular function belongs to the span of the same $B_j$. Indeed the $d$-row Wronskian of the basis is not identically zero on any angular interval. For analytic independent germs this follows by choosing a basis of successively increasing vanishing orders at a point, whose Wronskian has nonzero leading determinant by the Vandermonde formula for the falling factorials. Where the Wronskian is nonzero, the scalar order-$d$ linear equation (FT5) has the $B_j$ as a full basis. Angular analyticity continues the representation across isolated zeros.

We will also use this principle for any fixed linear functional $\Lambda$ on such a finite span. On a regular patch with nonzero basis Wronskian one recovers the coefficients of $\rho$ by solving the first $d$ angular derivative equations, of orders zero through $d-1$. Thus an equation $\Lambda(\rho)=L(v)$ for a fixed affine function $L$ continues to all regular patches by multiplying first by the basis Wronskian and then by a high power of $p$. This argument only requires the finite-space identity and functional equation on one open starting patch each. In particular a new, possibly smaller basis discovered near an axis point can be used to continue back to the seam.

## FT4. An axial germ and its signed-radius involution

Choose an axial point $x=x_0>0$. Use transverse coordinates $Y=(z_{\rm phys},y_{\rm phys})$, $e(\theta)=(\cos\theta,\sin\theta)$, and write
$$
            u_0=x-x_0,\qquad w=v-(x_0-\lambda b)
                                   =u_0+\lambda\rho .            \tag{FT6}
$$
Here $Y$ denotes a coordinate pair only in the axial calculation. First suppose the axial direction is tangent. After a transverse rotation the surface is $Y_1=P(u_0,Y_2)$, where $P$ is analytic with zero constant and linear terms. Isolation of the axial point gives
$$
                       P(u_0,0)=c_0 u_0^m+O(u_0^{m+1}),
                          \qquad c_0\ne0,\quad m\ge2 .
$$
The equation
$$
                 \rho\cos\theta=P(w-\lambda\rho,\rho\sin\theta)
$$
on a suitable interval away from $\cos\theta=0$ has an analytic solution with $\rho=c_0 w^m/\cos\theta+O(w^{m+1})$. Choose the interval and one sign of $w$ giving positive $\rho$. This gives regular surface coordinates for nonzero small $w$, because the equation is simple in $\rho$. By FT3 the angular coefficient $c_0/\cos\theta$ must be a linear combination of the global analytic $B_j$ on an interval. To read off a Taylor coefficient at $w=0$, evaluate the representation at $d$ angles with invertible value matrix, so the scalar coefficients are analytic through zero. Such angles exist on every interval by independence. Multiplying by $\cos\theta$ and continuing around the circle now gives a contradiction at a zero of the cosine.

The intersection is therefore transverse. Write
$$
         u_0=P(Y),\qquad P(0)=0,\qquad \nabla P(0)=g,\qquad
         L(\theta)=\lambda+g\cdot e(\theta).
$$
Solving $w=\lambda\rho+P(\rho e(\theta))$ gives a germ $\rho(w,\theta)$ with leading term $w/L(\theta)$ wherever $L\ne0$. It is physical on the appropriate side, and the same regular-chart argument forces $1/L$ to be a linear combination of the $B_j$ on an interval. Hence $L$ cannot have a real zero by continuation of the product. Since $\lambda>0$, this gives $\lambda>|g|$. Thus we have the analytic germ with signed $\rho$ uniformly around the circle, physical for small positive $w$. All its Taylor coefficients in $w$ belong to the same finite-dimensional span.

Put $z=e^{i\theta}$ and view $e(\theta)$ as the Laurent-polynomial pair
$$
                 e(z)=((z+z^{-1})/2,(z-z^{-1})/(2i)).
$$
Each Taylor coefficient of $\rho(w,z)$ is rational in $z$ with possible poles only at zero, infinity and the zeros of $L(z)=\lambda+g\cdot e(z)$. This follows by recursion in the scalar implicit equation, dividing only by $L$. The space $V_*$ spanned by all these rational coefficients is finite dimensional, so the pole orders at all those points are uniformly bounded. Its functions are analytic on the real circle. For small real $w$ the angular functions of the cap belong to $V_*$, by uniform convergence of their Taylor series and closedness of the finite-dimensional space.

Define a formal series over the rational functions of $z$ by
$$
                       F(w,z)=w-2\lambda\rho(w,z).
$$
Representing the same point by $-\rho$ and $-e$ gives the exact identity
$$
                       F(F(w,z),-z)=w.                           \tag{FT7}
$$
Indeed the new tilted variable is $u_0-\lambda\rho=F(w,z)$ and the implicit solution at that variable with direction $-e$ is $-\rho$. This proves the germ identity first for real angles, hence coefficientwise for rational functions.

## FT5. Two impossible alternatives at the cap

If $g\ne0$, there is a finite nonzero complex $z_0$ such that $L(-z_0)=0$. Indeed multiplication by $z$ gives a quadratic with nonzero leading and constant coefficients. Then $L(z_0)=2\lambda\ne0$. Every coefficient of $F(w,z)$ is regular at $z_0$. The coefficient of degree one in $F(w,-z)$ is $1-2\lambda/L(-z)$, which has a pole there. Let $D>0$ be the maximum of the pole orders there of all coefficients of $F(w,-z)$, finite by FT4. Multiply (FT7) by $(z-z_0)^D$ and set $z=z_0$ coefficientwise. This gives
$$
                     G(F(w,z_0))=0,\qquad
       G(w)=\left.(z-z_0)^D F(w,-z)\right|_{z=z_0}\ne0 .
$$
All substitutions are finite at each degree since $F$ has zero constant term in $w$. A nonzero formal power series cannot annihilate a nonzero series of positive order by composition, as seen from the first nonzero terms. Therefore $F(w,z_0)=0$.

Evaluation at $z_0$ is a well-defined linear functional $\Lambda$ on $V_*$. Applying it to the finite-dimensional analytic germ in FT4 gives the **actual** identity on a cap patch
$$
                      \Lambda(\rho)=\frac{w}{2\lambda}
                                =\frac{v-x_0+\lambda b}{2\lambda}.
$$
This use of evaluation means applying a linear functional on a finite span. No convergence of a complex angular continuation of the original field at $z_0$ is presumed. Apply both continuation principles of FT3 with a basis of $V_*$ starting at the cap. They imply the same space membership and the same affine identity near the seam. Passing to $v=0$ there is legitimate by the real uniform limit and finite-dimensional closedness, and the limiting function is the constant $b$. It has $\Lambda$-value $b$ by rational identity. This would give
$$
                      b=(\lambda b-x_0)/(2\lambda),
$$
contrary to $x_0>0$, $b>0$, $\lambda>0$.

If $g=0$, every coefficient is a Laurent polynomial with uniformly bounded positive and negative degrees. The linear coefficient of $F$ is $-1$. Write $F=\sum_{m\ge1,k}a_{mk}w^m z^k$. If there were any angular dependence then, by reality on the real circle, some positive $k$ would occur. The number
$$
                    \alpha=\max_{k>0,\ a_{mk}\ne0} k/(m-1)
$$
is positive and attained since $k$ is bounded and $m\ge2$ in this maximum. For positive real $R\to\infty$ the coefficientwise limits of
$$
            R^\alpha F(R^{-\alpha}w,R),\qquad
            R^\alpha F(R^{-\alpha}w,-R)
$$
are polynomials. Only the linear term and the finitely many terms with $k=\alpha(m-1)$ survive. For each fixed $m$ the selected $k$ is unique, so the two limiting polynomials both have degree at least two. But (FT7) gives their composition equal to $w$, since composition commutes with coefficientwise limits at zero constant term. This contradicts multiplication of degrees. Thus the cap is rotational on an open patch, contrary to RF.

We have shown that in a physical match the real slices near the seam span an infinite-dimensional space on **every** fixed open arc. In fact the same proof excludes a finite-dimensional representation on any regular open patch where a global analytic periodic basis is available. The seam argument supplies such a basis automatically from the actual full sections, irrespective of the original regularity of $V$.

## FT6. Sparse slices and a lower bound for approximation

Return to the arc $J_0$ of FT2. Since the slices there have infinite rank, there is a linear combination of finitely many point evaluations on that arc annihilating $V|_{J_0}$ and nonzero on one small positive slice. Indeed take a basis of the restricted space and insert one independent slice. The evaluation vectors span the dimension of this enlarged space, otherwise some nonzero combination would vanish at every point. Take the linear combination of the evaluations isolating the last basis element. We can choose that slice within any fixed small collar. In particular the scalar
$$
                     f(v)=\sum_{j=1}^l c_j R(v,\theta_j)
$$
is bounded and holomorphic in the tangent region (FT3), is not identically zero, and for real small $v>0$ satisfies $|f(v)|\le C\Delta(v)$. Membership of the first $m_i$ slice derivatives gives a zero of order at least $m_i$ at $v_i$.

Choose a small $v_c>0$ with $f(v_c)\ne0$ and $|v-v_c|<v_c$ contained in the tangent region. Let $F_0(t)=f(v_c(1-t))/M_0$ be bounded by one on the unit disk. Jensen's formula gives the zero bound
$$
             \sum_{\zeta:F_0(\zeta)=0}(1-|\zeta|)
                       \le -\log|F_0(0)| ,
$$
counting multiplicity. With $v_0<v_c/4$ this proves assertion 1.

For completeness the logarithmic bound used for assertion 2 is
$$
       \int_{1-2\epsilon}^{1-\epsilon}-\log|F_0(t)|\,dt
                    \le C(-\log|F_0(0)|)
                       \qquad (0<\epsilon<1/4).                 \tag{FT8}
$$
Factor out the zeros with $|\zeta|\le1-\epsilon/2$ using their finite unit-disk Blaschke factors. The remaining analytic function is bounded by one by the maximum principle applied at radii tending to one, and zero-free on the disk of radius $1-\epsilon/2$. Its negative log modulus is nonnegative harmonic there, with center value at most $-\log|F_0(0)|$. Harnack's inequality bounds its contribution to the integral by a constant times that quantity. For each removed factor the integrand is $\log |(1-\bar\zeta t)/(t-\zeta)|$, at most its value for the positive real zero $|\zeta|$ by the identity of squared moduli with difference $(1-|\zeta|^2)(1-t^2)$. Put $\delta=1-|\zeta|$ and $s=1-t$. Its integral is bounded by
$$
             \int_\epsilon^{2\epsilon}
                       \log\!\left(1+\frac{2\min(s,\delta)}
                                              {|s-\delta|}\right)ds
                        \le C\delta .
$$
For $\delta\ge4\epsilon$ this follows by direct boundedness. Otherwise $\epsilon/2\le\delta<4\epsilon$ and scaling by $\delta$ reduces it to the integral of a logarithmic singularity on a bounded interval. Summing by Jensen proves (FT8). Returning to $v$ and using $|f|\le C\Delta$ proves (FT2), including its supremum assertion by averaging.

This concludes the proof. The obstruction is geometric and uses the incoming plane and radiation through the actual matching implications, especially RF and the nonflat real projection. The estimates are for each fixed angular space, interval, tilt and candidate. They do not assert uniformity under increasing angular rank or a varying geometry. An infinite angular span alone gives no matching construction.


Use AGENTS.md to verify the above proof for the statement.