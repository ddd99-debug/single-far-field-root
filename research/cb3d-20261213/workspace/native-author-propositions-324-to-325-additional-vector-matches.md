# Proposition 324. A finite bound on additional vector matches off the real axis of a boundary parameter

## statement

Suppose a distinct pair gives a true scalar match at the prescribed \(k,d\). For a real unit \(a\) use the auxiliary parameter \(t\in\mathbb C\) and the same physical plane \(p\) in the componentwise vector problem
\[
 (\Delta+k^2)V=0,\qquad \nu\times V=0,\qquad
      (\nabla-ta)\cdot V=0\ \text{on the wall},\qquad V=c p+\text{outgoing}.
\]
Here \(c\in\mathbb C^3\) is a mathematical polarization. Call a pair of such vectors with common \(c\) a vector match if they coincide on the unbounded joint fluid \(E\), equivalently if their outgoing FF4 vectors agree. The gradients \((\nabla+t a)U_j\) give a vector match at every \(t\).

For almost every \(a\), outside a discrete set of real \(t\), **only** the scalar-generated line of vector matches occurs for real \(t\). Moreover there is a finite integer \(N\) depending on one genuine bounded comparison region and \(k\), independent of \(a\), such that in each open half of the nonreal \(t\)-plane at most \(N\) distinct parameters admit a nonzero vector match with
\[
                  (\nabla-ta)\cdot V=0 \quad\text{throughout each fluid}.       \tag{1}
\]
This includes possible homogeneous outgoing matches. Off \(t=\pm i k\), condition (1) detects exactly the presence of a vector match independent of the scalar-generated line, by subtraction of a multiple of that line. These assertions concern auxiliary boundary equations. No extra physical illumination is hypothesized.

## proof

Use the exposed-contact conclusion in reference 27 (Pharos fact \(e069ec44db95bf21\), statement 1–2, with reference 17 for the contact argument). For distinct original matched bodies exposed common wall points are transverse along finitely many smooth circles. In smooth local coordinates the two own fluid sides are \(x_1>0,\ x_2>0\) and \(E\) is the positive quadrant there. In the absence of such points there is strict nesting. In particular a nonempty component \(W\) of \(G_j\setminus\bar E\) for one bank is bounded and Lipschitz, with smooth wall faces of bounded curvature. Indeed at the edge its local model is the exclusive quadrant, elsewhere a boundary point comes from a single smooth face of the own wall or of \(E\). At least one component exists since the bodies are distinct. No cutting through hidden components is performed. Write \(n_W\) for its outward normal and \(H_W\) for the signed surface divergence of that normal on each face.

For any match the restriction \(V\) of its \(j\)-member to \(W\) has zero tangential trace on the whole boundary. On the opposite exposed face this follows by approaching from \(E\). Under (1) its normal trace \(g=n_W\cdot V\) satisfies
\[
            n_W\cdot\partial_{n_W}V=-(H_W-t\,a\cdot n_W)g.
\]
All fields are smooth on the own side, with smooth limits up to the faces and bounded derivatives at each edge. In particular there is no edge term when using Green's formula in the Lipschitz room.

On \(H^1(W)^3\) take the Hermitian form
\[
 Q(V,Z)=\int_W (\nabla\bar V:\nabla Z-k^2\bar V\cdot Z)
              +\int_{\partial W}H_W\,\overline{n_W\cdot V}\,(n_W\cdot Z).
\]
It has a strictly positive subspace of finite codimension \(N\). To see this, subtract the \(H^1\) inner product. The difference is compact by compact embedding in \(L^2(W)\) and compactness of the \(H^1\) trace into \(L^2(\partial W)\), so one may discard finitely many spectral directions. For solutions \(V_s,V_t\) under (1),
\[
 Q(V_s,V_t)
       = t\int_{\partial W}(a\cdot n_W)\bar g_s g_t
       =\bar s\int_{\partial W}(a\cdot n_W)\bar g_s g_t .
\]
Hence all restrictions for parameters in the same open half-plane span a totally isotropic space of dimension at most \(N\). The restriction map is injective on the span of the corresponding full pairs, because a linear combination vanishing on \(W\) continues to zero in the connected own fluid, then from \(E\) in the other. The common incident vector of a zero pair vanishes by nonradiation of the plane.

Fix one open half-plane and take this finite-dimensional span of full pairs \(X\), of dimension \(m\le N\). The linear map on \(X\) defined by (1) is a matrix pencil, since the range is contained in the finite span of the divergences and the \(a\)-components of a basis on the two fluids. If more than \(m\) distinct parameters admit nonzero solutions, all maximal column minors vanish identically, by their degree bound. There is then a nonzero polynomial solution \(V(t)=\sum_{r=0}^l t^r V_r\) in \(X\), by linear algebra over the rational function field and clearing denominators.

We exclude this polynomial for almost every \(a\). On either true wall \(a\cdot\nu\ne0\) almost everywhere for almost every \(a\) by Fubini. On at least one wall we also need two independent normals perpendicular to \(a\) at points of nonzero physical pressure. Recall the finite boundary order of a nonzero Dirichlet field used in reference 27: the complete boundary jet cannot vanish, and the Dirichlet trace and equation recursively express every normal jet in tangential jets of the conormal. Thus \(q_j\) has a finite nonzero jet at every zero. Its zero set has zero surface area, since at a density point a first nonzero Taylor polynomial would be nonzero in a cone of positive density. The smooth Gauss map sends that null set to an area-null set and attains every normal by support. By rotation-invariant integration, almost every great circle meets the exceptional normal set in length zero. This proves the required two-normal choice.

By the leading equation \(a\cdot V_l=0\) throughout both fluids. Its tangential trace vanishes on each true wall, so it vanishes on the whole wall by the first normal property and continuity. Its incident is a constant vector times \(p\). Scalar Dirichlet uniqueness therefore gives \(V_{l,j}=c U_j\), with the same nonzero \(c\) and \(a\cdot c=0\). The next equation is
\[
              c\cdot\nabla U_j=a\cdot V_{l-1,j},
\]
with zero right hand side when \(l=0\). At the two selected normals the right hand side vanishes by the tangential condition, forcing \(c\cdot\nu=0\) there. This contradicts \(c\ne0\). The finite bound follows.

For any vector match the divergence in (1) before setting it to zero is a scalar Dirichlet field with incident \(((ikd-ta)\cdot c)p\). On the scalar-generated pair that multiplier is \(-k^2-t^2\). This proves the subtraction assertion. For real \(t\), the boundary correction for any incident vector is uniquely solvable by the normal equation \(C_k-t(a\cdot\nu)\), because its imaginary pairing is strictly positive on nonzero traces by Proposition 323. Explicitly, first remove the entire wall trace by the componentwise scalar Dirichlet solve, then restore a normal trace to kill the boundary divergence. The solves extend holomorphically near each real \(t\).

The vector FF4 difference defines there an analytic three-column matrix with values in the angular Hilbert space. Its kernel includes the nonzero polarization \(ikd+t a\). If its rank were below two on a set accumulating at a real value, all two-row minors obtained by continuous linear testing would vanish in a complex neighborhood by analyticity. One would then obtain independent matches at infinitely many nonreal parameters there, contrary to the preceding bound and subtraction. This proves the real assertion. All uses of varying \(t\) keep \(k,d\) fixed.

# Proposition 325. Which pure polarizations can appear at the singular vector parameter

## statement

Use the true \(k,d\), with a scalar match, and take the relative boundary conditions of Proposition 322 on both bodies. Allow the auxiliary vector incident \(c p\). Assume at both walls that the kernel of \(B_k(kd)\) has dimension one and suppose \(F(-d)\ne0\). The vector polarizations permitting equal outgoing FF4 at this parameter are exactly
\[
        \left\{c\in\mathbb C^3:\ c\cdot d=0,\quad
        \partial_c(F_A-F_B)(\theta;d,k)=0\quad\text{for every }\theta\right\}.
\]
The derivative is the complexified differential in the incident direction. It is not a measured derivative. All vector matches for those polarizations are obtained from the differentiated scalar pair by applying \((ik)^{-1}D_-\), and adding the same constant times the outgoing gradient pair. Thus the vanishing incident gradient at the singular parameter does not supply an additional scalar match automatically.

## proof

For one wall first take the vector \(c U_D\), with zero trace. Its \(D_+\) divergence has wall value \((c\cdot\nu)q_d\). To enforce the relative boundary condition one must add an outgoing vector of trace \(\nu g\) with
\[
                         B_k(kd)g=-(c\cdot\nu)q_d.
\]
Pair against \(q_d\) by bilinear symmetry. Proposition 323 gives the necessary condition \(2ik(c\cdot d)F(-d)=0\). For \(c\cdot d=0\), the field
\[
                         V_D=(ik)^{-1}D_-\partial_c U_D
\]
has the correct incident vector by differentiation of the plane. Its trace is normal since the scalar derivative vanishes on the fixed wall, and its \(D_+\) divergence is zero. Its FF4 is \((\theta-d)\partial_c F_D\). All other choices differ by a multiple of \(D_-U_D\) by the simple kernel. Thus matching requires \(\partial_c(F_A-F_B)=\beta F\) for some scalar \(\beta\), with continuity at \(\theta=d\).

In fact \(\beta=0\). To check this directly, set \(W=\partial_c U_A-\partial_c U_B\) on the common end. It is outgoing with column \(\beta F\). The sesquilinear Green pairing of \(U_j\) and \(\partial_c U_j\) on a large sphere is zero for each body, since both vanish on the complete true wall. Subtract and use equality of the two totals at the sphere. The resulting pairing of \(U=p+s\) with \(W\), using \(\bar U\,\partial_r W-W\,\partial_r\bar U\), is
\[
                 -\beta F(d)+\frac{2ik}{16\pi^2}\beta\|F\|^2
                           =-\beta\overline{F(d)} .
\]
The plane term is the FF4 Wronskian and the last equality uses the optical identity. The forward value is nonzero, proving the assertion. The added gradient constants must then agree by the nonzero gradient pattern. Conversely the given derivative condition supplies the required vector pair. The argument works on the two own exteriors and uses no equality in hidden fluid.
