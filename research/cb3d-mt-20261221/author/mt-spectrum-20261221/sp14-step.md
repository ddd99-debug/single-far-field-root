# The enlarged inverse, its cost on genuinely new rows and a physical step

Continue **sp14-upgrade** and **sp14-dual**. Work first at the nearby smooth order-\(N\) solution with \(\mathscr R_L\) onto.

## 1. The inverse and sharp cost for a new high row

Use a fixed finite selection of smooth columns in (UP3) obtaining the whole target. One selection works for both exponents by taking their union. By the common smooth finite kernel, use finite Fourier and finite-coordinate normalizations to make this derivative invertible. We may take the added smooth columns supported off the seam. Indeed a smooth flat field is approximable in every smooth order by cutting off at a shrinking distance to the seam, so its normalized physical output converges in both target norms by fixed-order regularity, and surjectivity persists. For requested output rows \(f\) the right hand side of the normalized equation is \(\mathcal C_L f\) on those rows. By (AR19) it is bounded by \(C\|f\|_{\mathcal F_{m+d_L}^L}\). Put zero for every old finite derivative and for the normalizations. The inverse and (AR14) give (UP1), with smooth velocities for smooth targets by the regularity conclusion after (UP3). No displaced reference, artificial field or extra equation for a free incident solution enters this physical derivative.

The **lower** price is also sharp for rows which preserve the entire earlier block. In the notation of (AP1)–(AP4) use order \(L\) and put
\[
           q_*=\lfloor L/2\rfloor,\qquad a=L-2q_* .
\]
For even \(L\) use exactly the inverse row (AP3). For odd \(L\) take the selected column with parity \(a=1\) and exponent \(-q_*-1\), and test \(Q_{q_*}^{1}\) instead of \(Q_{q_*}^{0}\). The two parity blocks now have the same size, and the cofactor proof of (AP3) applies to this block verbatim by its identical leading Airy coefficients. More explicitly deleting that row and column leaves the unique pivot in column \(2q_*+1\) of the block followed by (AR2) at \(q_*-1\). The other block stays intact. The resulting \(r_n\) obey
\[
          c\le |(r_n)_{Q_{q_*}^{a}}|\le\|r_n\|\le C,\qquad
          |r_n\mathscr J_L(n)|\le
                C n^{-m-\beta-d_L}\|V_{\rm wall}\|_{C^{m,\beta}}. \tag{UP11}
\]
Here \(V_{\rm wall}\) is any velocity with vanishing wall jets through \(L+1\) as in (AQ1). For the bound apply (AP4)–(AP6) at \(L\) to the comparison part of the pressure and the flat-coefficient argument of **cost14-physical** §2 to the actual geometry. The only change in the latter argument is that
\[
              \partial_A Y^0(0,U,\theta)
                    =e^{i\theta}P(U)+U^{N+1}a_0(U,\theta),
\]
with \(a_0\) smooth, not necessarily with a defect of order \(L+1\). In the scaled datum for the defect the bracket becomes \(n^{-N}t^{N+1}b(t/n)\) in either shifted mode. Its moments through the order-\(L\) calculation are \(O(n^{-N} n^{-m-\beta}\|V_{\rm wall}\|_{C^{m,\beta}})\) by the same kernel estimates, using \(L+8\) bounded derivatives in the scaled variable, including the local moments. The \(L^1\) bounds of these derivatives still cost at most \(C n^2\) times \(n^{-m-\beta}\|V_{\rm wall}\|_{C^{m,\beta}}\), since \(|t|\lesssim n\). The residual loss in (AP6) is covered by \(J=4L+20\). As \(N>d_L\), this is sufficient for (UP11). The row exponents with parity \(a=1\) have the same lower bounds for unselected terms since neither the selected minimal exponent nor the weight of the tested row has changed.

Take the normalized coefficient \(n^{-m-\beta}e_{Q_{q_*}^{a}}\) at positive frequency \(n\), with conjugate coefficient at \(-n\). Inverting (AR8) gives a target confined to order \(2q_*+a=L\) because every lower row in that triangular change is zero. Thus this test preserves *all* the old rows, even all rows below the last one. It has bounded norm in \(\mathcal F_m^L\). Its cost is at least \(c n^{d_L}\) by (UP11), and at most \(C n^{d_L}\) by (UP1), including the old spectrum and point equations. This is a worst-case single-mode estimate. It gives no lower bound on the cost of a particular nonlinear defect that has little or no component in this direction.

## 2. A true nonlinear chart with just the old vanishing

Fix this body and take its actual \(Y^0\) for the initial local field. Use the same \(L\)-order profiles (AR13) and the selected finite displacements \(z\) from §1, now applied as geometry variables. Extend the finite fields by smooth tubular displacements, equal to zero near the seam and near the finite fluid observations, and use them after the profile displacement. The supports need not be disjoint from those of the profiles. Work in fixed reference coordinates with conjugated form, as in (AR16). The base smooth operator agrees to infinite order along the seam with (AR5). All differences from the smooth rotational comparison in the chart, including their fixed-order derivatives, are flat there.

Let \(\mathcal X_{N,L}\) be the tube field space of (AR15), with the additional weights through \(L+2\) but with **only** the original zero jets through \(N+1\). The bottom trace is zero. Let \(\mathcal D_N\) be the old jet lifting with the stronger weights through \(L+2\), which the convolution proof after (AR18) supplies for any fixed finite number of weighted orders. Use
\[
  Y=Y^0_z+R_z K_H(Y^0+v),\qquad v\in\mathcal X_{N,L},\qquad
     \mathcal P_N=I-\mathcal D_N\mathcal J_N .
\]
The unshifted term \(Y_z^0\) is the true total after only the finite changes and \(R_z\) is its zero-boundary inverse. The form difference \(K_H\) implements the profile pullback and is supported inside the chart. As before the same expression for the field is used at the separated finite observations. Write \(\mathscr Z\) for the actual finite residuals with that field and the full chamber matrix. The new equation map at the origin of these variables is
\[
   \mathscr A(v,B,z)=
   \big(v-\mathcal P_N(Y-Y^0),\
          \mathcal C_L\mathcal J_L(Y-Y^0),\
          \mathscr Z,\ \text{finite normalizations of }(B,z)\big).
                                                                    \tag{UP12}
\]
The finite residuals are measured from the solved values. The equation will be \(\mathscr A=(0,\mathcal C_L f,0,0)\), with \(f_j=0\) through \(N\).

Here are regularity details for this change of order. The source decomposition used after (AR17) is now
\[
   K'_0[H]T+
      (K_H-K'_0[H])T+K_H(Y^0-T+v) .
\]
The leading term after applying \(R_z\) and the normalized row operation is the high projection plus a smoothing error by the proof of (UP3), including for the nearby fixed smooth \(z\)-changes off the seam. All the remaining fluxes and mass terms have estimates
\[
            O(d_*^{m+N+\beta-j})
                 \quad \text{through } j=m+L+2
\]
with the scaled Hölder bounds, just as after (AR17). For the quadratic coefficient terms use \(2(m-1+\beta)\ge m+N+\beta\). For the last product the derivatives of \(\nabla(Y^0-T+v)\) have the bound \(C d_*^{N+1-i}\) at order \(i\) by the old vanishing and (AR15), through the required orders. Multiplication by the differentiated form coefficients costing \(d_*^{m-1+\beta-j}\) yields the stated gain, including the case of derivatives of \(v\) above its ordinary norm. These bounds persist for the first two parameter derivatives, since the trial variations satisfy the same old vanishing. The local field bound of the remainder is consequently \(C^{m+N+1,\beta}\) with the additional weighted estimates through \(L+2\) by the scaled regularity argument of (AR17). The gain suffices for \(\mathcal C_L\) since \(d_L<N\). All trial fields in \(Y-Y^0\) have the fixed equation jets through \(L-1\) by the flatness through order \(m\) of the profile and the old infinite-order geometric agreement. Thus \(\mathcal P_N\) maps them into \(\mathcal X_{N,L}\). Smooth dependence, in particular a bounded second derivative on small balls on both scales, follows by the same coefficient product estimates and the smooth inverses. For the finite room variables one uses the common transverse pullback and the isolated full contour. The degree bound on the profiles gives a smooth small-diffeomorphism chart in the needed \(C^1\) form norm.

The derivative of (UP12) at zero is triangular. The field block on \(v\) is the identity since \(K_0=0\), and the block on \((B,z)\) in the remaining equations is the normalized physical derivative and its finite kernel normalizations of §1. Thus there is a bounded inverse on both scales. At a solution injectivity of \(\mathcal C_L\) gives
\(\mathcal J_L(Y-Y^0)=f\). Therefore \(\mathcal P_N(Y-Y^0)=Y-Y^0\), so the trial field in the support of \(K_H\) equals the true solution of the full variational equation. The projection and normalization introduce no physical freedom.

## 3. Analytic open faces and step sizes

We specify how to take the final body analytic on its open faces without changing the base order-\(L\) values at the new center. One can omit the smoothing when only smooth walls are required. On the parameter sphere of the nearby smooth body apply (AR21) to the embedding for the geometry in §2, after all displacements, and use the resulting small smooth difference as a further displacement as in (AR23). The reference chart on the collar can be taken with the same \(U\) and \(\theta\) as the order-\(N\) construction. Here the embedding before smoothing may already have smooth non-rotational parts arbitrarily close to the seam. The estimates are unchanged for the following reason.

The embedding is the sum of a fixed smooth background, the displacement computed with the equivariant comparison chart (AR4), and a smooth term flat along the seam. In the last summand the input dependence near the seam comes from composing the flat chart difference with \(A=H\) and subtracting its value at zero. The finite displacements have separated supports. On the annuli of (AR14), all spatial derivatives and each fixed number of derivatives with respect to translation of the unknown \(B\) cost only fixed inverse powers of the distance for each prescribed order. This follows directly by inserting powers of \(in\) in (AR13), where \(|n|\asymp d_*^{-1}\). The smooth flat factors absorb those powers, uniformly also for the needed input derivatives. Thus the added flat term has the same properties after conjugating by the angular translations in **airy-glue**. The comparison part is exactly equivariant as there. Formula (AR22) holds for the smoothing difference and its input derivatives through order two in every prescribed smooth and flat norm. Indeed the proof by moving the kernel and cutting at distance \(|\ell|/2\) uses just the off-equator inverse-power bounds and the global \(C^0\) bounds. The global equivariance argument for the conjugation of the comparison part and the smooth flat estimates for the additional term also give smooth dependence of the conjugated equation on rotations.

Extend the smoothing difference off the displaced wall as in (AR23), constant on the moving transverse chart lines wherever the profile may act. Equivalently one can use a slightly smaller chart with a fixed collar of room around the full support of (AR13). The differences of the unshifted coefficients, fields and resolvents have the bounds of (AR23) with a small constant. The terms multiplying the profile response carry a flat coefficient difference, so the proof there gains every fixed number of powers needed in (UP12). For the unshifted term only smooth smallness is needed. The normalized equation is therefore perturbed by a quantity tending to zero in \(C^1\) of small balls, and has bounded second derivative there after possibly shrinking those balls. Uniform control of the finite spectra follows from \(C^1\) closeness of embeddings with their parameter derivatives and the isolated contour. These statements apply on both Hölder scales.

Here is one precise choice of local step. Denote the two inverse norms at the original zero of (UP12) by \(M_\beta\), and take \(K_\beta\) bounding its second derivative on the selected balls before smoothing. Take radii \(r_\beta>0\) with the stronger ball contained in the weaker ball, all margins retained, and
\[
              M_\beta K_\beta r_\beta\le1/4 .
\]
If smoothing is used, fix a single small positive parameter with the derivative change at most \(1/(4M_\beta)\) throughout each ball and the center residual at most \(r_\beta/(4M_\beta)\). Write \(C_\beta\) for bounds
\(\|\mathcal C_L f\|_{\mathcal B_L^\beta}\le C_\beta\|f\|_{\mathcal F_{m+d_L}^{L,\,1/2}}\)
including the embedding of the stronger row norm. A sufficient condition is
\[
          \|f\|_{\mathcal F_{m+d_L}^{L,\,1/2}}
                 \le r_{\rm step}:=
                     \min_\beta\frac{r_\beta}{4M_\beta C_\beta}.    \tag{UP13}
\]
In fact the equation preconditioned by the original inverse has derivative within \(1/2\) of the identity, and the residual at the center after preconditioning is bounded by half the radius. The contraction on each closed ball gives a common zero by uniqueness on the weak ball. Use strict slack in these inequalities for interior solutions. The solved variables differ from the solution for \(f=0\) by at most \(2M_\beta C_\beta\|f\|_{\mathcal F_{m+d_L}^{L,\,1/2}}\). For smooth \(f\), smoothness of the wall follows from the translation argument of **airy-glue** §3, applied with the target translated as well. The smooth dependence of the conjugated operator has just been checked, and the weighted strong-to-weak continuity uses exactly the same \(d_*^{1/2-1/4}\) factor with the larger finite set of weights. The weak inverse and uniqueness therefore give all angular derivatives of \(B\). The parameter path \(t f\), \(0\le t\le1\), gives a smooth path of physical solutions, still with the prescribed finite data. The norm and amplification conclusions concern the indicated fixed finite-order Hölder norms.

For \(f=0\) this smoothing step leaves the actual order-\(L\) rows unchanged. The new center is analytic on both open faces, and can be made arbitrarily close in any fixed smooth neighborhood by decreasing the smoothing parameter. For this last assertion the conjugated equations and their rotation derivatives converge at each fixed order. The implicit differentiation of the weak-scale equations then gives convergence of all fixed angular derivatives of \(B\), followed by (AR14) and the flat smoothing estimates. At the smoothed center (UP1) also follows either by the same finite augmentation, stable by these estimates and (UP3), or by the original nonsmoothed derivative argument at that body. The lower bound (UP11) applies there since its first \(N\) rows and the wall jets are unchanged. The geometry, the lower determinant of (UP2), and the spectral gap outside the complete doublet persist for small balls.

In particular take the smooth target
\[
              f_j=0\ \ (j\le N),\qquad
              f_j=-t\,\mathcal J_j^{\rm single}(Y^0-T)
                                \ \ (N<j\le L)
\]
where \(\mathcal J_j^{\rm single}\) denotes just the order-\(j\) pair of dephased pressure coordinates. Denote the norm of this target at \(t=1\) by \(D\). For \(D=0\) there is no higher defect. For \(D>0\), every \(0<t<\min(1,r_{\rm step}/D)\) removes exactly this fraction of the higher-row defect at the same physical incidence and with the old data fixed. If \(D<r_{\rm step}\), \(t=1\) is allowed too. The available estimates do not establish that last inequality for the actual defect. They also do not bound the sum of available step lengths if the equation is restarted at successive solutions. In particular the two reflected readings persist as a physical obstruction to equality along the small paths constructed here. This result concerns incremental solvability and its conditioning only.
