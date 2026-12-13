# Proposition 301. The positive energy lost on full transverse planes and its signed pressure balance

## statement

For a unit \(n\perp d\), set \(x=y+tn\) with \(y\in n^\perp\), \(U=1_{G_D}U_D,\ S=U-p\). Denote material-outward derivative by \(q\) and push-forward under \(x\mapsto t\) by \(\pi_*\). Define
\[
 G(t)=\int_{n^\perp}|\partial_t U|^2\,dy,\qquad
 H(t)=\int_{n^\perp} (|S(y,t)|^2-|S(y,0)|^2)\,dy .
\]
There is an exact identity of real distributions on the whole line
\[
 J=2G-\tfrac12H''-\pi_*(\Re(\bar p q)dS_\Gamma),\qquad
 J'=\pi_*((n\cdot\nu)|q|^2 dS_\Gamma).
\]
Above the support of the material, \(J=2G_+\), and
\[
 G(t)=G_++\frac1{16\pi^2}
  \int_{|\xi|>k}|F((\xi+i\eta n)/k)|^2 e^{-2\eta t}\,d\xi ,
\quad
 G_+=\frac{k^2}{16\pi^2}\int_{\theta\cdot n>0}
 (\theta\cdot n)|F(\theta)|^2\,d\sigma(\theta),\quad
 \eta=\sqrt{|\xi|^2-k^2}.
\]
The opposite end uses \(-n\) and \(-t\).

For a hypothetical match with \(\overline A\subset B\), at almost every cut the difference \(G_A-G_B\) is the integral of \(|\partial_n U_A|^2\) over the section of \(B\setminus\overline A\). Without nesting, if \(h_B(n)>h_A(n)\), the same holds on a nonempty entire interval just below \(h_B(n)\). In that interval the measured expression on the right for \(G_A\) strictly exceeds \(G_B\) almost everywhere.

## proof

On bounded \(t\)-intervals at horizontal infinity the outgoing layer gives \(S=O(|y|^{-1})\), \(\partial_t S=O(|y|^{-2})\), also with one more \(t\) derivative of the latter order. As \(\partial_t p=0\), the integrals converge absolutely at infinity. Local weak derivatives of \(U\) are the zero extensions of the genuine derivatives, by zero trace. In particular \(G\) is locally bounded. Use the tensor
\[
 T_{ij}=2\Re(\partial_i U\,\overline{\partial_j U})
   +\delta_{ij}(k^2|U|^2-|\nabla U|^2).
\]
Classical divergence in the fluid is zero and the boundary traction gives \(\partial_j T_{ij}=\nu_i |q|^2dS_\Gamma\) as distributions. Moreover \(T_{nn}=2|\partial_t U|^2-\frac12\Delta|U|^2\), as the intensity and its first derivatives have zero trace. Now
\[
 \Delta(\bar p S)=\bar p q\,dS_\Gamma-2ikd\cdot\nabla(\bar p S)
\]
on all space. Integrate over horizontal disks of radius \(R\to\infty\), weakly in \(t\). The boundary term of the drift vanishes in the limit. Its leading integral has phase \(kR(1-d\cdot\omega)\), \(\omega\) on the horizontal unit circle, and uniformly smooth bounded amplitude. Discard arcs of arbitrarily small length about \(\pm d\) and integrate by parts once on the rest. The horizontal boundary term for \(\Delta|S|^2\) and the lateral flux \(T_{n\omega}\) tend to zero directly by the decay bounds. The subtracted constant in \(H\) pairs to zero with a second derivative. This proves both distribution formulas, including critical cuts.

On a free upper plane the outgoing Fourier representation, with transform kernel \(e^{-iy\cdot\xi}\), is
\[
 \widehat S(\xi,t)=\frac{i}{2\gamma}F((\xi+\gamma n)/k)e^{i\gamma t},
 \qquad\gamma=\sqrt{k^2-|\xi|^2},\quad\Re\gamma,\Im\gamma\ge0 .
\]
Indeed the outgoing fundamental solution has horizontal transform \(i e^{i\gamma |t|}/(2\gamma)\) by the one-dimensional derivative jump \(-1\) and the outgoing limit. Integrate the negative layer of \(q\) and use \(F(\theta)=-\int e^{-ik\theta\cdot x}q(x)dS_\Gamma\), including analytic continuation from the real sphere. This proves the energy formula by Plancherel applied to the derivative. To differentiate \(H\) once, pair \(\partial_t S\) with \(\bar S\). The Fourier product is integrable, even at the grazing circle, where its absolute bound is \(C/|\gamma|\). To justify this pairing, insert \(e^{-|y|^2/R^2}\) in physical space, so the bounded continuous transform of \(\partial_t S\) is convolved with a Gaussian approximate identity and paired with the integrable transform of \(S\). Physical convergence follows by absolute integrability. The propagating part has purely imaginary pairing, and differentiation of the evanescent part gives \(H''=4(G-G_+)\). Thus \(J=2G_+\).

Under strict nesting the two fluid fields agree on the entire exterior of \(B\) by Rellich and connectedness. For the more general last assertion all wall points at maximum height have outward normal \(n\). By compactness there is a strip above \(h_A(n)\) reaching the top of \(B\) in which every \(B\)-wall normal has positive dot product with \(n\). Every exterior point there escapes vertically, since a first entrance would require nonpositive dot product. Hence there is no hidden exterior in this strip. Subtraction proves the identity in either case. In a sufficiently thin top strip the cap has nonempty open sections at each height. The real-analytic function \(\partial_n U_A\) cannot vanish identically on \(G_A\). Otherwise the outgoing correction would be constant along the vertical rays above \(A\), thus zero there by decay and identically zero, inconsistent with Dirichlet data for a unit plane. Its zero set has volume zero, proving strictness by slicing.

The compatible transverse direction with a support gap in the last assertion is a hypothesis. The identities for one object require no support gap. Neither the individual inside energy nor the signed pressure distribution is measured by these formulas.

# Proposition 302. Transport of the whole source frame volume with no loss on smooth branches

## statement

Use the circle potential of Propositions 282–284 with the actual material \(A\). Work first where the distance of the real circle to \(\bar A\) has a single strictly minimizing pair \(p,y\), with \(p\) on the circle, \(y\) on the wall. Assume the real normal projection \(p\mapsto y\) is regular, the circle nondegenerate and its restricted distance minimum nondegenerate. Write
\[
 p=y+s n,\quad n=\nu_A(y),\quad
 Z=p+\lambda(n+i v),\quad D=I+s S_0,\quad S_0=d\nu_A|_{T_y\partial A}.
\]
Use the same formulas on any smoothly selected branch. Write \(S=S_0D^{-1}\), \(e\) either unit tangent to the circle at \(p\), and set
\[
 a=(n+i v)\cdot dZ,\quad \alpha=v\cdot dp,\quad
 \gamma=1/\lambda,\quad A_v=v\cdot S v,\quad B_v=e\cdot S v,\quad
 L=e\cdot S e+\Re\gamma,\quad b=\gamma e\cdot dZ+iB_v a.
\]
Then \(L>0,\ a=ds+i\alpha\), and
\[
       d\alpha=A_v\,ds\wedge\alpha-L^{-1}\Re b\wedge\Im b.             \tag{1}
\]
The ordinary three-form
\[
            Q=h\alpha\wedge d\alpha,\qquad h=|D v|^{-2}                \tag{2}
\]
is closed. It is precisely the pullback of contact volume on the original unit tangent bundle, viewed as the unit cotangent bundle by the induced metric. This holds before restriction to a complex sheet and does not require the principal curvatures to agree.

On a real zero sheet \(B\) in a complex surface as in Proposition 282, take a regular real normal projection \(x\mapsto y\) with \(\nu_B\cdot n\ne0\). The limiting flux in absolute value around the real sheet is
\[
              2\pi\,\frac{|\nu_B\cdot n|}{\det D}\,dS_B
                         =2\pi\,|y^*dS_A|.                          \tag{3}
\]
Here the real foot is assumed unique and strictly minimizing. For example, if \(A\) is convex and a smooth closed sheet encloses \(\bar A\) strictly, the integral in (3) over all regular projections is at least \(2\pi|\partial A|\). No bound on a global exit integral is asserted.

## proof

The usual second derivative test for squared distance to \(p\) on the real wall gives \(D>0\) by regularity. Tangentially \(dn=S\,dp\) where \(S\) is extended to kill \(n\). The circle acceleration has component \(\Re\gamma\) in direction \(n\), by differentiating its null equation twice in arclength. Thus \(L\) is the second derivative of exterior distance along the circle. Also \(a=(n+i v)\cdot dp\) by the null equation. Put \(\beta=e\cdot dp,\ \eta=e\cdot dv\). Differentiating \(Z=p+\lambda(n+i v)\) gives
\[
         \gamma e\cdot dZ=(\gamma+e\cdot S e)\beta+B_v\alpha+i\eta .
\]
Consequently \(\Re b=L\beta,\ \Im b=(\Im\gamma)\beta+\eta+B_v ds\).
From \(dv=-n(A_v\alpha+B_v\beta)+e\eta\) we get
\[
        d\alpha=A_v ds\wedge\alpha+(B_vds+\eta)\wedge\beta ,
\]
which proves (1).

The frame map is
\[
                 Z\longmapsto (y,v_0),\qquad v_0=Dv/|Dv| .
\]
Since \(dp=n\,ds+D\,dy\) and \(D\) is self-adjoint, the tautological form \(v_0\cdot dy\) pulls back to \(\alpha/|Dv|\). Wedge with its exterior derivative to obtain (2). This is closed since the frame manifold is three-dimensional. On a complex surface the sign convention is \(-ds\wedge Q\ge0\) by (1), since \(a,b\) are complex-linear one-forms at each point. No division by the Jacobian of the frame map occurs.

At a real point take local analytic graph coordinates on the sheet, real on its real part, and use imaginary displacements \(\tau V\) in real tangent directions \(V\) scaled to unit length, \(\tau\downarrow0\). On compact transverse patches the tangential projection \(V_\top\) onto \(n^\perp\) is uniformly nonzero. The leading minimizing circle displacement from its center is
\(-\tau\operatorname{proj}_{V^\perp}n/|V_\top|\).
This is the unique nondegenerate minimum of the linear term of the distance on the unit circle. Divide the distance increment by \(\tau\) and use the smooth implicit theorem to obtain smooth convergence with derivatives in angular and real base variables. At the minimum,
\[
             v\longrightarrow V_\top/|V_\top|,\qquad
             \lambda/\tau\longrightarrow |V_\top|+i n\cdot V .
\]
The angular map \(V\mapsto D V_\top/|D V_\top|\) has absolute degree one and is a diffeomorphism since both real linear maps are invertible between the tangent planes. Contact volume on the unit tangent bundle in an orthonormal frame is area times angle up to sign, by differentiating the tautological form. Thus the limiting pullback on the small tube integrates absolutely to \(2\pi\) times the absolute real area Jacobian of the foot map. Orthogonal projection to \(n^\perp\) followed by \(D^{-1}\) gives exactly (3).

For a convex smooth solid the real projection exists smoothly everywhere outside since its principal curvatures are nonnegative and the closest point is unique. Every normal ray meets an enclosing sheet, so its projection is onto. Sard's theorem and the change of variables on regular charts give the asserted lower bound, counting all preimages. In the nonconvex case minimizing rays can end before meeting a proposed sheet.

This calculation uses the genuine circle. The new weight removes the factor from the variation of principal curvatures between regular levels. In particular the identity on each branch does not justify extending the closed form across a switch of branches.

# Proposition 303. A transverse tie where scalar interpolation of the transported volume fails

## statement

In the setting of Proposition 302 there are smooth connected solids of the original geometric class and exterior circles with two strict minima such that the following fails. Write \(s_1,s_2\) for their two smooth distance branches, \(f=s_2-s_1\), and \(Q_i\) for (2). Seek a smooth real scalar \(g\) near the tie, fixed as a function of the ambient target and geometry, so that the current
\[
 \mathcal Q=1_{\{f>0\}}Q_1+1_{\{f<0\}}Q_2
       +\delta_0(f)\,df\wedge g\,\alpha_1\wedge\alpha_2                \tag{1}
\]
has nonnegative derivative on every transverse complex surface. Even locally at one tie, no such \(g\) works. This includes no correction and arbitrary scalar choices for the mixed two-form in (1). The countertest allows nonisotropic surface normal, transverse simple intersections with both rulings, and arbitrary nonisotropic second-order tests on the surface that are open and dense in its second jets.

This is a test of a geometric implication. The surfaces used for the sign test are complex surfaces with freely chosen jets, not established common sheets of the physical fields of this solid.

## proof

Take \(c,l>0,\ c^2+l^2=1,\ C=c/l\), and \(Z=i e_3\). Its real characteristic circle is the horizontal unit circle. Select
\[
  p_1=(c,-l,0),\quad p_2=(c,l,0),\quad n_i=-p_i,\quad
  v_i=e_3,\quad e_i=e_3\times p_i .
\]
Take points \(y_i=(1+s_0)p_i\) with \(s_0>0\). The two tips of the solid are at \(y_i\), with normals \(n_i\). Use strictly convex small ellipsoidal tips having principal directions \(e_i,e_3\), the same curvature \(K>0\) in the first direction and distinct positive curvatures \(K_1,K_2\) in the second. For example take the same small radial semi-axis \(a\), centers \(y_i+a p_i\) and transverse semi-axes \(\sqrt{a/K},\sqrt{a/K_i}\), respectively. The ellipsoids are disjoint for small \(a\). The supporting planes at the tips show that their nearest points to the circle are exactly these two pairs, at distance \(s_0\). Join the back ends by a small smooth tube following a simple arc strictly outside the closed \(s_0\)-neighborhood of the circle, meeting the ellipsoids only at its attaching ends. One can go radially out from both back ends and join on a larger concentric circle, rounding corners away from the ends. The compact arc and attachment patches have positive clearance, so shrinking the tube and smoothing the two joins changes none of the contacts. This is a smooth ball with connected exterior, obtained by joining two balls along disks by one handle. The circle itself can be reached by growing concentric circles from the origin, all avoiding this solid.

Here \(\lambda_i=1\), the mixed curvatures \(B_{v_i}\) vanish, and the two values of \(L\) are the same positive number \(L_*=1+K/(1+s_0K)\). Thus the minima are nondegenerate. By compactness and smooth minimization the two local branches give the whole minimum nearby. But \(h_i=(1+s_0K_i)^{-2}\) differ.

Write \(m_i=n_i+i v_i\). The three complex rows \(m_1,m_2,e_1\) are independent and \(e_1+e_2=C(m_1-m_2)\). Take the complex surface tangent plane given by
\[
                e_1\cdot dZ=k_1 a_1+k_2 a_2,\qquad a_i=m_i\cdot dZ .
\]
Then \(a_1,a_2\) are complex coordinates on the tangent space and the tie is transverse. Put \(P=k_1+k_2\), keeping it real, and vary \(k_2\) over the reals with \(P\) fixed. On the tie write \(ds=ds_1=ds_2\). For the two complex one-forms \(b_i\) of (1) in Proposition 302 we have
\[
  b_1=P\,ds+i k_1\alpha_1+i k_2\alpha_2,\qquad
  b_2=-P\,ds+i(C-k_1)\alpha_1+i(-C-k_2)\alpha_2 .
\]
The orientation \(df\wedge ds\wedge\alpha_1\wedge\alpha_2\) is positive because it equals \(ds_1\wedge\alpha_1\wedge ds_2\wedge\alpha_2\). In this orientation the derivative of (1) is the tie measure with coefficient given by
\[
       Q_1-Q_2-d(g\,\alpha_1\wedge\alpha_2)
\]
on \(ds\wedge\alpha_1\wedge\alpha_2\), by differentiating distributions and using closedness off the tie. Formula (1) of Proposition 302 gives this coefficient explicitly as
\[
 \frac{P}{L_*}
  \left[h_1 k_2-h_2(C-k_1)+g(k_1+C+k_2)\right]
         -g(A_{v_1}+A_{v_2})-dg(V).                                \tag{2}
\]
Indeed the coefficient of \(d(\alpha_1\wedge\alpha_2)\) is
\(A_{v_1}+A_{v_2}-P(k_1+C+k_2)/L_*\).
Here \(V\) is the tangent vector with \(ds(V)=1,\ \alpha_i(V)=0\). Its ambient coordinates satisfy \(m_1\cdot V=m_2\cdot V=1,\ e_1\cdot V=P\). Thus \(V\), like \(g\) and its ambient derivative, is fixed when \(P\) is fixed. For any nonzero \(P\), (2) has slope \(P(h_1-h_2)/L_*\ne0\) in \(k_2\) and takes arbitrarily negative values.

The normal \(N=e_1-k_1m_1-k_2m_2\) has
\[
   N^2=1+4cl k_2-4l^2 k_1 k_2,\quad
   N\cdot m_1=2l^2 k_2,\quad N\cdot m_2=2l^2(k_1-C).
\]
They are all nonzero away from finitely many choices. The sign persists on a relatively open tie patch by continuity. Affine complex surfaces realize all the indicated tangent tests, and arbitrary holomorphic graph terms of order two can be added without affecting (2). The obstruction does not preclude a correction using other two-forms, or one using constraints of the actual field pair.
