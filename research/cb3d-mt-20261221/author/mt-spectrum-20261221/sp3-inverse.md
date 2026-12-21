# A finite-defect nonlinear inverse using real smooth controls

This is the inverse statement for **sp3-fold.md**–**sp3-symbol.md**, including the multiple-axis short-arc case of **sp3-cross.md**. In the single case take \(D=F,\ C=0\); in the multiple case use \(F=D+C\) as in (C2). Take \(m\ge6,\ 0<\alpha<1/2,\ r=m+\alpha,\ b=r+3/2\) throughout. All linear spaces and ranks are over the reals, with two output components per complex value. Data and norms are for the full observation integral of the actual solution.

## 1. Hypothesis and conclusion

Assume that for **each** \(s_j\) the columns (C3) of its designated charts span \(\mathbb R^2\). In the single case the columns are (S1). This is a condition on the *actual incident pressures* with their specified weights and support cutoffs. It allows changing the active pair of columns with \(s_j\). Equivalently, for each block \(Q_j\) the matrix \(Q_jQ_j^\top\) has eigenvalues uniformly bounded below by a positive constant. Write \(L=DF(0)\).

Then \(\operatorname{im}L\) is closed and has finite codimension \(e\). There are \(e\) smooth real two-component output vectors \(v_1,\ldots,v_e\), collectively denoted \(v\), and a \(C^2\) local solution of
\[
        F(a(g,\kappa))=F(0)+g-v\,c(g,\kappa),\qquad
        g\in\mathcal Y,\quad \kappa\in\ker L,\quad c\in\mathbb R^e, \tag{I1}
\]
for small \((g,\kappa)\). The parameter \(a\) is obtained by adding \(\kappa\) to an element of a fixed closed complement of \(\ker L\) in \(\mathcal X\). All sufficiently small exact solutions arise by imposing \(c(g,\kappa)=0\). For smooth \(g,\kappa\) the constructed control and body are smooth, including when the finite defect has not vanished. The solution stays on the original physical class for smooth small real controls. Additional fixed finite smooth wall changes away from the observations may be included as independent variables in the derivative and inverse, provided they act by smooth compactly supported diffeomorphisms away from the changing collars and their observations. They have only smooth finite-column effects on this construction.

If \(e=0\), every sufficiently small increment \(g\) is achieved. Otherwise (I1) leaves a genuine finite-dimensional test. It does not assert that \(g=-F(0)\) is small enough or that its defect vanishes.

## 2. Linear complement and radius

Let \(B_j=Q_j^\top(Q_jQ_j^\top)^{-1}\), blockwise \(B=(B_j)_j\). For \(\Lambda_j=(1+D_{s_j}^2)^{1/2}\) define
\[
             P=B\Lambda^{3/2}:\mathcal Y\longrightarrow\mathcal X .
\]
The norm is bounded in terms of the fixed multiplier norms and \(C^r\) multiplication norms of \(B_j\), which involve the lower rank bound and the derivatives of \(Q_j\). Then
\[
                D'(0)P=I+K_D,\qquad LP=I+K_F,                   \tag{I2}
\]
with both remainders compact. Indeed (S2), (C3) give the identity upon commuting \(B\) past the smoothing power. For a single Fourier monomial the commutator of \(\Lambda^{-3/2}\) with multiplication, followed by \(\Lambda^{3/2}\), is multiplication by that monomial times a multiplier of order \(-1\) (the shifted difference of the two powers). The dyadic argument in **sp3-symbol.md** §3 gives compactness. Approximation of the smooth \(B\) by finite Fourier sums in all the required multiplication norms proves it in general. The additional term \(C'(0)P\) is compact by (C4) and its proof.

Thus \(LP\) is Fredholm of index zero. In this setting one can see this by approximating its compact part in norm by finite-rank maps, using bounded Fejér convolutions converging strongly to the identity on little Hölder space, hence uniformly on compact sets. A small-norm perturbation of identity is invertible and a finite-rank perturbation then has equal kernel dimension and cokernel dimension by finite-dimensional linear algebra.

Write \(Y_0=\operatorname{im}(LP)\), \(d=\dim\ker LP=\operatorname{codim}Y_0\). Choose \(d\) smooth test functionals \(\ell\) on \(\mathcal Y\) that give an isomorphism from \(\ker LP\) onto \(\mathbb R^d\); pairings with smooth Fourier modes separate every nonzero vector. Since \(\operatorname{im}L\) contains \(Y_0\), it is closed and \(\dim(\operatorname{im}L/Y_0)=t\le d\). Choose smooth controls \(u_1,\ldots,u_t\) whose \(L\) images give a basis of that quotient. Use density of smooth functions and finite dimensionality of the quotient. Likewise choose smooth output vectors \(v\) completing the basis modulo \(Y_0\), so \(e=d-t\). In a chart with extra finite control variables, extend \(P\) by zeros in those coordinates.

Define
\[
 \mathcal G_\kappa(f,\beta,c)=
  \big(F(\kappa+Pf+u\beta)-F(0)+vc,\ \ell f\big),
 \quad
 (f,\beta,c)\in\mathcal Y\times\mathbb R^t\times\mathbb R^e .
\]
The differential in the displayed variables at zero for \(\kappa=0\) is an isomorphism onto \(\mathcal Y\times\mathbb R^d\). Take the first component modulo \(Y_0\) to recover \(\beta,c\), then solve for \(f\) with the prescribed \(\ell f\). In particular the restriction \((f,\beta)\mapsto Pf+u\beta\) to \(\ell f=0\) is injective with closed image, mapped by \(L\) isomorphically onto \(\operatorname{im}L\). This proves the complement assertion. The Banach inverse function theorem applied to \(\mathcal G_\kappa=(g,0)\) proves (I1) at the stated Banach regularity.

For the slice \(\kappa=0\) a sufficient radius uses \(K=\|D\mathcal G_0(0)^{-1}\|\), \(M_2\) an upper bound on the second differential of \(\mathcal G_0\) on a ball of radius \(R\) in the displayed variables, taken inside the domain of the estimates and the low-norm ball used below. For example a bound for \(\|F''\|\) times \((\|P\|+\|u\|)^2\) suffices in sum norms. Take \(0<\rho\le R/2\) with \(K M_2\rho\le1/2\). The iteration with the fixed inverse of the derivative at zero is a contraction on the closed radius-\(\rho\) ball for \(\|g\|\le\rho/(2K)\), and gives
\[
 \|(f,\beta,c)\|\le2K\|g\|,\qquad
 \|a\|\le2K(\|P\|+\|u\|)\|g\| .
\]
This radius depends on the genuine global inverse, the arc geometry, all cutoffs, and the true rank and Fredholm bounds. It is not uniform along an unestimated family of moving bodies. For \(\kappa\ne0\) one can use the same argument after shrinking the ball to absorb the derivative change and replacing \(g\) by \(g-F(\kappa)+F(0)\).

## 3. Translation conjugacy for the direct block only

For the angular torus of each output let \(T_\tau f(s)=f(s+\tau)\), with the same real \(\tau\) on all circles, also acting on the associated controls and leaving finite variables fixed. These translations are strongly continuous on the little Hölder spaces. We will use that
\[
                 (\tau,a)\longmapsto T_\tau D(T_{-\tau}a)         \tag{I3}
\]
is \(C^\infty\) in the **same** low spaces on a small neighborhood. Translation of a rough function alone does not give this. We give the geometric argument because differentiating the individual translations in (I3) would lose derivatives.

Use the physical charts and direct cutoffs of **sp3-cross.md**. Choose a smooth compactly supported cutoff \(\theta(s,z,y)\) equal to one on a neighborhood of the whole changing support and of the direct observation cutoffs. In the short-chart case this is accomplished by first shrinking both inside the margin. In the full-circle case cut off only in the transverse variables. Define
\[
 \begin{split}
  s'&=s+\tau\theta(s,z,y),\qquad z'=z,\\
  y'&=y\,A(s',z)/A(s,z)
       +\frac{y\zeta_i(z,y)}{A(s,z)}\,
          \gamma_i(s+\tau)
          \left[e^{-(y^2+z^4)D_s^2/(1+A(s,z)^2)}a_i\right](s).
                                                                    \tag{I4}
 \end{split}
\]
Use \(\gamma_i\equiv1\) for a full-circle branch. The support of the shifted \(\gamma_i\) times \(\zeta_i\) remains in the region \(\theta=1\) for small \(\tau\). Extend by the identity. On the old wall \(y=-z^2A(s,z)\), the rescaled first term gives the old graph at \(s'\). The second is precisely the prescribed variation for \(T_{-\tau}a_i\) there, because the heat time on the wall is \(z^4\), and \(s'=s+\tau\) wherever this variation may be active. Conversely no shifted wall change can lie in the cutoff transition region, by the fixed margin. On the direct observation cutoffs \(y=0\) and the map sends \(s\) to \(s+\tau\) at fixed \(z\). If the designated angle varies with \(s\), keeping \(z\) fixed already moves with that angle; the shifted weights in the integral are smooth. The map is a small \(C^1\) perturbation of identity and a diffeomorphism for real small parameters.

In Cartesian coordinates (I4) is a smooth base map depending on \(\tau\) plus a scalar linear heat lift times \(n_i(s',z)\). In particular every \(\tau\)-derivative enjoys (F6)–(F7) for the lift, without any derivative of \(a\). The fixed-domain inverse of **sp3-fold.md** §3 is therefore \(C^\infty\) in \(\tau\) and analytic in \(a\) into \(C^{m+1,\alpha}\); real \(\tau\) suffices. Each mixed derivative enjoys (F8) as well. For clarity, differentiating the equation in parameters gives divergence sources made of differentiated coefficients times gradients of fields with fewer parameter derivatives, and similar mass terms. In the proof of (F8) the order \(m+1\) spatial differentiations of these additional products have scaled norm \(O(d_0^{\alpha-1})\): the case where no spatial derivative hits the coefficient uses (F8) for lower parameter order, in the scaled \(\alpha\)-norm supplied by its proof. This inducts over the number of parameter derivatives. Hence (F9) holds for all mixed derivatives, uniformly for unit control directions of any fixed order. One more uniform derivative bound gives the corresponding strong-norm Taylor remainders by integrating along line segments. Smooth density gives (I3) on the little spaces. The same argument covers fixed finite smooth changes away from all these charts.

Neither the inverse of a rough coordinate change evaluated on a crossing surface nor an off-diagonal shift of the cross term is used in this conjugacy.

## 4. Smoothness by recovering one derivative at a time

Suppose \(g,\kappa\) are smooth, and use the low-space solution \((f,\beta,c)\) of (I1). Put \(u_*=u\beta+\kappa\), smooth and fixed, and \(a=Pf+u_*\). For the actual solution write
\[
                 q=D(a)=F(0)+g-vc-C(a).                          \tag{I5}
\]
In the low space \(D'(a)P\) is Fredholm of index zero, since by (I2) it is \(I+K_D\) plus an operator small in norm for small enough \(\|a\|_{\mathcal X}\). This uses only the fixed low norm. Choose a smooth output complement \(v_*\) and smooth test functionals \(\ell_*\) for its kernel as in §2, now for \(D'(a)P\). The augmented derivative
\[
            (h,d_*)\longmapsto (D'(a)Ph+v_*d_*,\,\ell_* h)
\]
is an isomorphism on the resulting low spaces. This augmentation is only for regularity; it does not change the physical equation or replace the defect \(c\) in (I1).

Consider near \((\tau,\tilde f,d_*)=(0,f,0)\) the equation
\[
 \left(
 T_\tau D(P T_{-\tau}\tilde f+u_*)+v_*d_*,\,\ell_*\tilde f
 \right)
                  =\left(T_\tau q,\ \ell_*T_\tau f\right).        \tag{I6}
\]
Its left side is jointly smooth by (I3), since \(T_\tau PT_{-\tau}\) only shifts the smooth matrix \(B\) and \(T_\tau u_*\) is smooth in \(\tau\). The second datum is smooth by moving the shift to the smooth test functions. If \(q\in h^{b+j}\) for an integer \(j\ge1\), the first datum is \(C^j\) in \(\tau\) in the low space. The implicit function theorem therefore gives a \(C^j\) solution germ in \(\tau\). But \((T_\tau f,0)\) is a continuous solution by (I5), so it is that germ by uniqueness. Its derivatives at zero identify distributionally with the spatial derivatives of \(f\), all in \(h^b\), whence \(f\in h^{b+j}\) and \(a\in h^{r+j}\). The little Hölder assertion also follows by convolving all these derivatives with the same smooth approximate identity.

Start at \(M=m\). If \(a\) belongs to the little Hölder space of order \(M+\alpha\), then (C4) and (I5) give \(q\in h^{b+j}\) for \(j=M-m+1\) because
\[
               2M-2>b+M-m+1\qquad(M\ge m\ge6).
\]
Consequently \(a\) has regularity \(M+1+\alpha\) by (I6). Iteration gives \(C^\infty\) smoothness. In the single case \(C=0\) one may take every \(j\) immediately. This proof never requires the shape to be small in an infinite sequence of high norms. It also explains why transverse compactness at the linearized smooth seed alone would have been insufficient.

The conclusion is conditional on the actual rank, locality, radius and finite-defect tests. It supplies no choice of a body satisfying those tests at prescribed zero observations by itself.
