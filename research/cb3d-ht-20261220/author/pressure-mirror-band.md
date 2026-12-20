# A circular mirror seam without rotational wall jets

**Status.** Author proof in the half-turn search for the original three-dimensional sound-soft problem at one prescribed \(k>0,d\) and the single unit plane \(e^{ikd\cdot x}\), using the full complex far field. This strengthens [the rotational approximation argument](pressure-mirror.md) in its large-radius setting. It removes hypothesis (M1) entirely for smooth fixed shapes. The calculation uses one measured experiment and does not replace the true outgoing correction by a truncation.

## 1. The result

Use the following variant of the geometry of pressure-mirror.md §1 in scaled coordinates, \(K=kR_0\), \(p=e^{iKz}\), \(M(x,y,z)=(-x,y,z)\). Thus \(A\) is an original legal smooth positive radial graph, \(B=MA\), their labels are ordered on the two open half-spaces with \(A\) smaller on \(x>0\), and the mirror contact is the transverse circle \(x=0,\rho=(y^2+z^2)^{1/2}=1\). Write \(C=A\cap B\). Use a fixed enclosing ball \(B_{D_0}(0)\) for the core, with any \(D_0\ge2\), as available for every fixed shape. There is no unit-ball support requirement. Near that circle suppose \(A\) is given by
\[
   \rho<f(x,\phi),\qquad f(0,\phi)=1,\qquad f_x(0,\phi)\le-b_0<0,\qquad
                     z=\rho\cos\phi,\quad y=\rho\sin\phi .
\]
Here \(f\) is smooth, with no rotational condition on its curvature or any higher derivative. The conditions include smooth full own walls, connected materials and connected own exteriors. With the additional \(y\)-reflection of \(A\) the mate is precisely its half-turn about the incident axis. The proof works in the mirror problem itself as well.

**Theorem.** For any such fixed shape the two complete far fields differ for all sufficiently large \(K\). The threshold can be chosen uniformly for families with a fixed enclosing radius \(D_0\) for the core, fixed local chart size, fixed \(b_0\), and uniform bounds on sufficiently many derivatives of the local smooth graph. No compactness or control of wall derivatives away from this neighborhood is required. In particular, at any prescribed \(k>0\) this rules out all sufficiently large dilates of every such shape. Neither auxiliary envelope nor either original material has to be a surface of revolution.

Assume a match along an unbounded sequence \(K\). The physical core field \(U=p+v\) and the uniform bounds (M2) follow from pressure-mirror.md §2. The two true own fields glue on the overlap and are smooth one-sided up to their walls. Thus for each fixed candidate the common jet on the seam vanishes formally on both walls, and \(U\) vanishes at least to first order in the distance to the seam from the fluid. No uniform Lipschitz constant is needed in this proof. In using (M2), replace the radii \(4,5,6\) of the multiplier argument by \(4D_0,5D_0,6D_0\). The constants may depend on this housing. The separated outgoing expansion underlying (M7) will only be used for the portion of the actual pressure located inside the unit ball.

The first slope is necessarily constant,
\[
                             f_x(0,\phi)=-b.                          \tag{C1}
\]
Indeed by the smooth-wall finite order argument of [edge.md §1](edge.md), every fixed nonzero real projection has finite order at each point. Nontriviality of the projection follows by continuation to infinity and nondecay of the corresponding real projection of the prescribed plane. Its leading harmonic homogeneous term vanishes on the two tangent planes and is odd under reflection in each, by the uniqueness of the polynomial Cauchy problem. If the angle were an irrational multiple of \(\pi\), the product rotation would force invariance about the intersection line, contradicting the oddness. The angle between the two material normals is \(2\arctan(-f_x(0,\phi))\), continuous on the connected circle, so rational quantization gives (C1). This particular step is also implicit in the historical mirror and crossing restrictions. Everything below allows general azimuth-dependent terms from second order on.

The proof compares a narrow band about a single high azimuthal order with independent reference **equations** on a conical meridian. They are only comparison equations for parts of the same illumination. The reference has a forced positive corner coefficient. We recover this coefficient with a singular test so that smoothing of a corner in ordinary energy alone cannot account for the discrepancy.

## 2. Scales, incident and outgoing estimates

Fix \(L=10^4\) for generous polynomial allowances, write \(K\to\infty\), and use
\[
 \begin{split}
 h&=(L\log K/K)^{2/3},\quad m=\lceil K(1+h)\rceil,\quad
 \mu=m/K,\quad G=K\sqrt h,\quad T=1+0.99h,\quad \rho_0=1-3h,\\
 \Psi(t)&=\int_t^\mu\sqrt{\mu^2/r^2-1}\,dr,\quad E=\Psi(1),\quad S=K E,\quad
 D=\lfloor h^{-1/2}\rfloor,\qquad a_*=G^{-1/2}.
 \end{split}                                                        \tag{C2}
\]
For \(j\) with \(|j-m|\le D\) write \(\Psi_j\) for the analogous action with \(j/K\). In the interval \(\rho_0\le t\le T\), for all sufficiently large \(K\),
\[
 \begin{split}
      &\Psi(1+c h)/E\longrightarrow(1-c)^{3/2}
                          &&(-3\le c\le0.99),\\
      &S\sim(2\sqrt2/3)L\log K,\qquad
        K|\Psi_j(t)-\Psi(t)|\le C,\qquad
        c_1 G^2\le j^2/t^2-K^2\le C G^2 .
 \end{split}                                                        \tag{C3}
\]
The first limit is uniform by direct scaling. For the difference use \(\partial_\mu\Psi(t)=\operatorname{arcosh}(\mu/t)=O(\sqrt h)\) and \(D\sqrt h\le1\). All these estimates also hold with one additional order on either side of the band.

Use Fourier coefficients in \(\phi\), divided by \(i^j\) for the \(j\)-th component. The incident coefficient is precisely \(J_j(K\rho)\). The contour calculation of (M6) gives, uniformly on the indicated interval,
\[
        J_j(K\rho)=(1+o(1))\,
               \frac{e^{-K\Psi_j(\rho)}}{\sqrt{2\pi}\,(j^2-K^2\rho^2)^{1/4}} .
                                                                    \tag{C4}
\]
For the asymptotic constant there, rescale the integral without the oscillation by \(H^{-1/2}\), \(H=\sqrt{j^2-K^2\rho^2}\), and use dominated convergence against a Gaussian. The relative oscillation error is \(O(j^2/H^3)=o(1)\). We will also use
\[
     e^{K\Psi(\rho)}\big(|J_j(K\rho)|+G^{-1}|\partial_\rho J_j(K\rho)|\big)
                                                                  \le C .
                                                                    \tag{C5}
\]
The derivative recurrence \(2J_j'=J_{j-1}-J_{j+1}\), obtained by differentiating the angular integral, and \(K a_*/G=(Kh^{3/2})^{-1/2}\) suffice. On the scale \(Y=G(\rho-1)\) bounded, (C4) gives in particular
\[
          \frac{J_m(K(1+Y/G))}{a_* e^{-S}}
                  \longrightarrow\frac{e^{\sqrt2\,Y}}{\sqrt{2\pi}\,2^{1/4}} .
                                                                    \tag{C6}
\]

### Local outgoing estimate without a global unit support ball

The genuine scattered coefficient \(v_j\) on
\[
                   1+0.94h\le r\le T,\qquad \rho\ge\rho_0
\]
has meridian \(L^2\) norm together with its first derivatives at most \(K^{12}e^{-0.85 S}\). We include the support argument, since applying an outgoing spherical expansion of the **entire** field down to radius one could be invalid.

Extend \(U\) by zero through the core. The distribution \(\sigma=(\Delta+K^2)\widetilde U\) is a measure supported on \(\partial C\) with total variation \(O_{D_0}(K^2)\). Indeed each positive or negative part of a real component has nonnegative \((\Delta+K^2)\) after zero extension. Test with smooth convex approximations to the positive part as in the proof of (M2). Testing the resulting positive measures with a fixed nonnegative cutoff one near \(\bar B_{D_0}\) bounds the variation of their differences there by \(C_{D_0}(1+K^2)\|U\|_{L^2(G_C\cap B_{4D_0})}\). Whole-space outgoing uniqueness yields \(v=-S_K\sigma\) in the fluid, with \(S_K\) the single layer of kernel \(e^{iK|X-Y|}/(4\pi|X-Y|)\).

Choose a sufficiently small fixed \(d_1>0\). Where the source has \(|x'|\le d_1\), it has \(r'\le1\). Indeed in the local chart its radius satisfies \(\rho'\le1-b_0|x'|/2\), which gives \(r'\le1\) after reducing \(d_1\). Points with \(\rho'\) below the chart satisfy the same spherical bound by taking \(d_1\) small. Points with \(\rho'\) above the chart cannot be in the core there, by following their radial segment inward to a forbidden point of the chart. This uses only radial star shape, without any estimate on derivatives farther away. Split \(\sigma\) by this condition into near and far parts.

The near part of the outgoing layer is free outside the unit ball. Its \(L^2\) spherical trace at radius \(1+1/K\) has norm \(O_{D_0}(K^3)\), by the measure bound and the positive distance to its sources. Use the proof of (M7) with this starting radius in place of 1, \(m\) replaced by \(j\), and outer comparison radius \(1+0.93h\). The integral of \(\sqrt{(j/K)^2/r^2-1}\) between these radii, divided by \(E\), tends to \(1-0.07^{3/2}>0.98\). The starting shift \(1/K=o(h)\) does not change the limit. The fixed-partition lower-sum estimate and outgoing radial monotonicity thus give a pointwise bound \(K^{10} e^{-0.90S}\) for this angular coefficient on the exterior of the comparison sphere, by the same high-degree summation as in (M7).

The far part has \(|x'|>d_1\). In the enlarged target strip
\[
             1+0.93h\le r\le1+0.995h,\qquad \rho\ge1-3.1h,
\]
we have \(|x|\le C\sqrt h\) and thus \(|x-x'|\ge d_1/2\). For a source point \(Y\), put \(\ell(\phi)=|X(x,\rho,\phi)-Y|\). All its fixed-order angular derivatives are bounded uniformly depending on \(D_0,d_1\) and the order. Since the angular velocity is perpendicular to the \(x\)-axis,
\[
            |\partial_\phi\ell|\le\rho\sqrt{1-(x-x')^2/\ell^2}
                                    \le1-c(D_0,d_1)
\]
eventually, using \(\rho\le1+0.995h\). The \(j\)-th angular Fourier integral for the kernel has phase \(K(\ell-j\phi/K)\), whose derivative divided by \(K\) is bounded away from zero. Repeated integration by parts in \(\phi\) gives \(O_N(K^{-N})\) for every fixed \(N\), since the endpoint contributions cancel by periodicity. This estimate is uniform in the real source point and so survives integration against the pressure measure by taking two additional orders. As \(S=O(L\log K)\), it is sufficient for the same pointwise bound throughout that strip.

Finally take the ordinary interior cutoff energy estimate for the separated function \(v_j e^{ij\phi}\) in the enlarged target strip, at cost \(C(K+h^{-1})\). All these circles lie in the true fluid by the preceding support separation. Integrating over greater clearance in the radial and cylindrical variables justifies the bound on the specified smaller strip, where the meridian and three-dimensional norms are comparable after the angular integration. In particular the parts of the core far from the mirror plane may protrude beyond the unit ball.

## 3. Flattening the true inner wall

In the meridian use the domain
\[
  \mathcal D=\{(x,\rho): r<T,\ \rho>\rho_0,\ \rho>1-b|x|\}.
\]
Its area is \(O(h^{3/2})\) since \(|x|\le C\sqrt h\). The pulled-back physical cylindrical radius is \(p_1=\rho+\delta(x,\rho,\phi)\). Choose \(\delta\) to be
\[
             f(|x|,\phi)-1+b|x|
\]
times two real cutoffs, one equal to one for \(|x|\le5h/b\) and zero for \(|x|\ge10h/b\), and one equal to one on \(\rho_0\le\rho\le1+0.1h\) and zero on \(\rho\ge1+0.2h\). Use smooth scaled cutoffs with first derivatives \(O(1/h)\). By (C1) and Taylor's formula, uniformly with every fixed finite number of angular derivatives,
\[
        |\partial_\phi^j\delta|\le C_j h^2,\qquad
        |\partial_{x,\rho}\partial_\phi^j\delta|\le C_j h.             \tag{C7}
\]
In this notation the second estimate means each first meridian derivative. For \(|x|+|\rho-1|=o(h)\) the cutoffs are one, so the two bounds improve there to \(C_j |x|^2,\ C_j|x|\), respectively. In particular the reflection in \(|x|\) does not introduce a jump in the first derivative of the correction. The change is an increasing bi-Lipschitz map in the radius for large \(K\).

The image of the open domain lies wholly in the true core exterior for every azimuth, and its two conical sides go to the actual zero walls. Indeed the wall lies above \(\rho_0\) only for \(|x|<5h/b\) and then the correcting cutoffs are one at the conical wall. For \(|x|>5h/b\) use \(f(|x|,\phi)\le1-0.9 b|x|\) at large \(K\) to see that any point in the lens with the indicated small correction stays outside. When \(\rho>1+0.1h\), use the \(O(h^2)\) size of the correction. In the outer region \(r\ge1+0.90h\) the correction is absent, because its support has \(|x|\le10h/b\) and \(\rho\le1+0.2h\).

Let \(u(x,\rho,\phi)=U(x,p_1,\phi)\). The function \(u\) is \(H^1\) on \(\mathcal D\times\mathbb S^1\) with norm \(O(K)\) by (M2), the change of variables and the fact that \(\rho\) stays away from zero. Its coefficients \(u_j\) use the convention of §2, hence \(u_j=J_j(K\rho)+v_j\) in the outer annulus. Each \(u_j\) has zero trace on the conical sides. At the vertex every \(u_j\) is \(O_K((x^2+(\rho-1)^2)^{1/2})\) for the single candidate, because the true fields are smooth from their own sides and vanish along the circle. This last bound has **no uniform constant** in \(K\).

For meridian test functions use the forms
\[
    A_j(w,\varphi)=\int_{\mathcal D}
        \left(\nabla w\cdot\nabla\bar\varphi
                    +(j^2/\rho^2-K^2)w\bar\varphi\right)\rho\,dx\,d\rho .
\]
Denote by \(B\) the difference of the pulled-back Helmholtz form and the unperturbed form, with angular integration normalized by \(1/(2\pi)\). In detail, for \(d=1+\delta_\rho\) the pulled-back expression before integration is
\[
\begin{split}
 p_1d\bigg[&
  \left(u_x-\frac{\delta_x}{d}u_\rho\right)
             \overline{\left(v_x-\frac{\delta_x}{d}v_\rho\right)}
  + d^{-2}u_\rho\bar v_\rho\\
 &+p_1^{-2}
  \left(u_\phi-\frac{\delta_\phi}{d}u_\rho\right)
             \overline{\left(v_\phi-\frac{\delta_\phi}{d}v_\rho\right)}
       -K^2 u\bar v\bigg].
\end{split}                                                        \tag{C8}
\]
Subtract the expression with \(\delta=0\). Write \(B_{j\ell}\) for the term pairing \(i^\ell e^{i\ell\phi}w\) with \(i^j e^{ij\phi}\varphi\), and \(B_j(u,\varphi)=\sum_\ell B_{j\ell}(u_\ell,\varphi)\). The physical weak equation is
\[
                  A_j(u_j,\varphi)=-B_j(u,\varphi)
                                \quad(\varphi\in H^1_0(\mathcal D)).   \tag{C9}
\]

For \(|j-m|,|\ell-m|\le D\) the coefficients of \(B_{j\ell}\) at gradient-gradient, gradient-value and value-value terms have respective bounds
\[
           C_p(1+|j-\ell|)^{-p}
                              \big(h,\ K h^2,\ K^2 h^2\big).          \tag{C10}
\]
The phases from the convention \(i^j\) have modulus one. The only order requiring cancellation is the last. Before taking the angular coefficient it equals
\[
   \ell j(d/p_1-1/\rho)-K^2(p_1 d-\rho)
    =(\ell j/\rho^2-K^2)(p_1d-\rho)
                  +\ell j\,d(1/p_1-p_1/\rho^2).
\]
Here \(\ell j/\rho^2-K^2=O(K^2 h)\), the Jacobian change is \(O(h)\) and the last parenthesis is \(O(h^2)\). Estimating the two original terms separately would lose the small factor. The decay in \(|j-\ell|\) follows by \(p\) angular integrations by parts using (C7), with \(p\) a fixed large integer. For unrestricted \(\ell\), \(|j-m|\le D\), a crude common bound for all coefficients is
\(C_p(1+|j-\ell|)^{-p}(K+|\ell|)^2\).
All these statements apply equally to complex components and follow first for finite sums and then by density. In estimates with large \(|\ell|\) one can absorb the last polynomial in the angular decay, using \(|\ell|\le2K+|\ell-j|\).

## 4. An estimate retaining the scale of the pure incident coefficient

For the whole band use the single weight
\[
 \Phi=(1-1/\log K)\min\{\Psi(\rho),\
                        \Psi(r)+0.4E,\
                        \Psi(\rho_0)-\Psi(\rho)-E\}.
                                                                    \tag{C11}
\]
It is Lipschitz. With \(p_*(t)=\sqrt{\mu^2/t^2-1}\), one has
\(|\nabla\Phi|\le(1-1/\log K)p_*(\rho)\) almost everywhere because \(r\ge\rho\) and \(p_*\) decreases. Also \(|K\Phi|\le10L\log K\) for large \(K\). Define
\[
          \|w\|_{\pm}^2=\int_{\mathcal D} e^{\pm2K\Phi}
                           \big(|\nabla w|^2+G^2|w|^2\big)\,dx\,d\rho .
\]
All estimates below are for one fixed geometry at each \(K\), with the indicated constants uniform on the stated families. For \(|j-m|\le D\) we have
\[
 \begin{split}
      |A_j(w,\varphi)|&\le C\|w\|_+\|\varphi\|_-,\\
      \|e^{2K\Phi}w\|_-&\le C\|w\|_+,\\
      \Re A_j(w,e^{2K\Phi}w)&\ge c(\log K)^{-1}\|w\|_+^2.             \tag{C12}
 \end{split}
\]
Indeed the last left side equals the integral with measure \(\rho\,dx\,d\rho\) of
\[
       |\nabla(e^{K\Phi}w)|^2+
        (j^2/\rho^2-K^2-K^2|\nabla\Phi|^2)|e^{K\Phi}w|^2 .
\]
Since \(p_*(\rho)^2\ge0.019 h\) eventually, the positive margin from \(1/\log K\) dominates the loss \(4KD\) in the squared frequency. In fact \(4KD/(K^2 h)\le4/(L\log K)\). The retained potential controls \(G^2/\log K\), and \(|K\nabla\Phi|\le C G\) gives (C12) in the stated norms. For band indices (C10) implies
\[
   |B_{j\ell}(w,\varphi)|
            \le C_p h(1+|j-\ell|)^{-p}\|w\|_+\|\varphi\|_- ,          \tag{C13}
\]
because \(K h^2/G=h^{3/2}\) and \(K^2h^2/G^2=h\).

Choose a real cutoff \(\chi_i(\rho)\) between zero and one, equal to zero at and below \(1-2.98h\), equal to one from \(1-2.90h\) on. Choose another \(\chi_o(r)\) between zero and one, zero up to \(1+0.94h\), one from \(1+0.98h\) on. Their derivatives are \(O(1/h)\). On the first transition region (C3) gives \(\Phi\le-0.6E\) eventually. On the support of the second, \(\Phi\le0.5E\). These signs control, respectively, the unknown angular data at the lower cylinder and the actual outgoing data at the outer sphere.

Let \(a_j\) be the real reference solution in \(\mathcal D\) with \(A_j(a_j,\varphi)=0\) for zero-trace tests, zero trace on the conical sides and lower cylinder, and trace \(\chi_i J_j(K\rho)\) on \(r=T\). The positive potential gives uniqueness and existence by the Dirichlet variational principle, with the explicit lift \(w^0_j=\chi_i\chi_o J_j(K\rho)\). Indeed on the two conical sides of the lens one has \(r\le1\). By (C5), \(\Phi\le\Psi(\rho)\), the area estimate and \(1/h\le G\),
\[
       \|w^0_j\|_+\le C G h^{3/4}.
\]
Testing the equation for \(a_j-w^0_j\) via (C12) gives
\[
                 \|a_j\|_+\le C P_0,\qquad
                 P_0=K h^{5/4}\log K .                              \tag{C14}
\]
The equality \(w^0_j=\chi_i J_j\) on the outer sphere is important. The unknown incoming function was not adjusted separately in any of the angular orders.

Set
\[
        z_j=\chi_i u_j-a_j-\chi_i\chi_o v_j
                           \quad(|j-m|\le D).
\]
The scattered term is used only where the map is the identity. Thus \(z_j\in H^1_0(\mathcal D)\). The last term has \(\|\cdot\|_+\)-norm \(O(K^{-20})\) by §2 and the positive-side bound \(\Phi\le0.5 E\) on its support. Applying (C9) with \(\chi_i\varphi\), one gets
\[
             A_j(z_j,\varphi)=-B_j(\chi_i u,\varphi)+\mathcal E_j(\varphi),
             \qquad
             |\mathcal E_j(\varphi)|\le C K^{-20}\|\varphi\|_-.        \tag{C15}
\]
To verify this, commute the real cutoff through the **full** pulled-back form (C8). Each remaining commutator term has one derivative of \(\chi_i\), paired with the function or one derivative on each of \(u\) and the test mode. On that support the weighted input is bounded by \(e^{-0.6 S}\) times the unweighted \(H^1\) bound \(O(K)\). The cutoff cost \(C/h\), the test-frequency cost \(O(K)\), and the bounded coefficients leave at most \(C K^5 e^{-0.6S}\|\varphi\|_-\). The lift of \(v_j\) just estimated supplies the other error. In particular the lower-cylinder data need not be small or separated in angle.

### Eliminating the entire angular tail

Here are explicit finite choices to justify closing the band estimate. Put \(M_0=\lceil40 L\rceil\), \(W_0=\lfloor D/(2M_0)\rfloor\), \(p=\lceil100 L\rceil+100\). For all sufficiently large \(K\), \(W_0\ge K^{1/4}\). It suffices in the theorem to bound the graph derivatives through order \(p+4\) on the fixed chart, together with the original qualitative smoothness. The large integer is solely a nonoptimized allowance for absorbing polynomial losses. All \(u_\ell\) separately satisfy
\[
                 \|\chi_i u_\ell\|_+\le C K^{10L+4}
\]
by (M2), \(|K\Phi|\le10L\log K\) and the cutoff. Using the crude estimate after (C10), the sum in (C15) over \(|\ell-j|>W_0\) is bounded by
\[
           C_p K^{10L+6} W_0^{-p+3}\|\varphi\|_-
                                      \le C K^{-20}\|\varphi\|_- .
\]
This estimate uses no near-diagonal assumption on the unobserved angular orders. For \(|\ell-j|\le W_0\) use (C13) whenever those orders are in the band. Combining with (C12)–(C15) gives for
\(E_s=\max_{|j-m|\le(s+1) W_0}\|z_j\|_+\),
\[
 E_s\le C\log K\left[h(P_0+E_{s+1})+K^{-20}\right],
                           \qquad 0\le s<M_0 .                       \tag{C16}
\]
The largest radius \((M_0+1)W_0\) is at most \(D\). The constant is fixed for the stated graph bounds. Iteration is legitimate since \(C h\log K<K^{-1/2}\) eventually and \(E_{M_0}\le C K^{10L+5}\). We obtain
\[
             E_0\le C h P_0\log K+O(K^{-18})
                       =o(a_*) .                                   \tag{C17}
\]
The last comparison follows from \(K h^{9/4}(\log K)^2
=K^{-1/2}(\log K)^{7/2}L^{3/2}\) and \(a_*=K^{-1/3}(L\log K)^{-1/6}\). Thus we retain an error small even on the scale of the exponentially attenuated Bessel coefficient after weighting.

## 5. A forced positive coefficient in the conical reference

Use the central order \(m\). The maximum principle in the reference domain gives
\[
             [J_m(K\rho)-J_m(K)]_+\ \le a_m\le J_m(K\rho).            \tag{C18}
\]
Indeed the lower function is a subsolution of (M5) since \(J_m\) increases on \((0,m)\), the constant subtraction has the favorable potential sign above \(\rho=1\), and the derivative jump at one is nonnegative. It vanishes on the cone and near the lower cylinder. On the outer sphere the cutoff is one wherever the lower function is positive. The upper function solves the equation with dominating nonnegative boundary data.

Scale \(X=G x,\ Y=G(\rho-1)\). On every fixed disk about zero in these variables the domain for large \(K\) is exactly the sector above \(Y=-b|X|\), of opening \(\omega=\pi+2\arctan b\). Use polar distance \(r'\) and angle \(0<\theta<\omega\) from one side, and write \(\lambda=\pi/\omega\in(1/2,1)\). The angle stays uniformly away from its degenerate endpoints under the bounds on \(b\). Set
\[
        P(X,Y)=\sqrt\rho\,a_m(x,\rho),\qquad
        Q(X,Y)=\frac{(m^2-1/4)/\rho^2-K^2}{G^2}.
\]
Then \((-\Delta_2+Q)P=0\), and \(0\le Q\le C\) on \(r'\le2\). By (C6),(C18), \(P\ge0\) and on the circular arc \(r'=1,\ Y\ge3/4\) it is bounded below by \(c\,a_*e^{-S}\).

We give the short proof that the singular coefficient
\[
         \mathcal C(P)=\lim_{r'\downarrow0}(r')^{-\lambda}
                    \int_0^\omega P(r',\theta)\sin(\lambda\theta)\,d\theta
                             \ge c' a_* e^{-S}                      \tag{C19}
\]
exists and obeys this bound. Denote the angular integral by \(A(r')\), and put \(F(r')=(r')^{-\lambda}A(r')\). Testing the equation by the first angular sine gives
\[
       ((r')^{2\lambda+1}F')'=(r')^{\lambda+1}
                   \int_0^\omega QP\sin(\lambda\theta)\,d\theta .
\]
This follows weakly on annuli using the zero side traces, or by regularity away from the vertex. The integration constant at zero is zero. Indeed \(P\) is bounded by (C18), the right side integrable, and a nonzero constant would produce an unbounded term proportional to \((r')^{-\lambda}\) in \(A\). The right side is nonnegative and at most \(C (r')^{2\lambda+1}F\). Hence \(F\) is nonnegative and nondecreasing, and integration once more gives \(F'\le C r' F\). Its limit at zero is finite and at least \(e^{-C} F(1)\), proving (C19).

## 6. Testing the true field at the vertex

A difference small in ordinary energy is insufficient to compare corner coefficients. Here we use the extra vanishing of the perturbation at the vertex. On \(r'\le2\) in the scaled coordinates of §5 we have \(\chi_i=1,\ \chi_o=0\) and
\[
                           |K\Phi-S|\le C_L .                       \tag{C20}
\]
Indeed \(\Psi(\rho)\) is the minimum in (C11) there for large \(K\), its derivative is \(O(\sqrt h)\), and \(S/\log K\) is bounded. Consequently the physical difference
\[
        Z_0(X,Y)=\sqrt\rho\,\big(u_m(x,\rho)-a_m(x,\rho)\big)
\]
satisfies
\[
                  \|Z_0\|_{H^1(r'<2)}=o(a_* e^{-S}).                  \tag{C21}
\]
Here and below the disk is restricted to the sector. In dimension two the gradient part of this change of scale costs no power of \(G\), and the mass in the scaled disk uses the \(G^2\) weight already present in (C12). This proves (C21) by (C17).

Fix a smooth radial cutoff \(\chi\) equal to one on \(r'\le1/2\), zero for \(r'\ge 3/2\). Take \(\eta_\epsilon(r')=\eta(r'/\epsilon)\) with a smooth profile zero up to one and one from two on, \(0<\epsilon<1/8\). Define the real test
\[
          T_\epsilon=\chi(r')\eta_\epsilon(r')\,(r')^{-\lambda}
                                                     \sin(\lambda\theta).
\]
In the scaled variables on this disk, (C9) and the equation for \(a_m\), with test \(\varphi=\rho^{-1/2} T_\epsilon\) in the original meridian, give
\[
     \int Z_0(-\Delta_2+Q)T_\epsilon\,dX\,dY
                               =-B_m(u,\rho^{-1/2}T_\epsilon).       \tag{C22}
\]
The integration by parts has no side terms since \(Z_0\) has zero side trace, and the test is away from the vertex. To verify the conjugation, expand the two radial derivatives with factors \(\rho^{-1/2}\) in \(A_m\). Integrating the cross term by parts contributes \(-1/(2\rho^2)\) to the potential, which combines with \(1/(4\rho^2)\). The scaling then gives exactly \(Q\).

We check the bound
\[
                |B_m(u,\rho^{-1/2}T_\epsilon)|
                                 =o(a_* e^{-S})                      \tag{C23}
\]
uniformly in \(\epsilon\). On the scaled disk one has
\[
    |\partial_\phi^j\delta|\le C_j G^{-2}(r')^2,\qquad
    |\nabla_{x,\rho}\partial_\phi^j\delta|\le C_j G^{-1}r',
              \qquad |\partial_\phi^j\delta_\rho|=0.
\]
For \(|\ell-m|\le W_0\) the coefficients in the **scaled integral** (C8) after subtraction of the reference form, in the three types of terms used in (C10), are bounded by
\[
         C_p (1+|\ell-m|)^{-p}\, h r'                              \tag{C24}
\]
in all three cases. For the two gradients the factors \(G^2\) from differentiation and \(G^{-2}\) from area cancel, giving \(O(G^{-1}r')\). For the mixed terms use \(O(K G^{-3}(r')^2)\) after the single derivative scaling. For the undifferentiated terms the identity before (C10) gives
\(O(G^{-1}r'+K^2G^{-4}(r')^2)\), allowing even the weaker \(O(G^{-1}r')\) bound on the Jacobian change. These are all \(O(h r')\) since \(G h=K h^{3/2}=L\log K\). The fixed \(\rho^{-1/2}\) multiplier on the test and its scaled derivative are bounded and do not change the estimates. The angular coefficient decay follows as before. For all other \(\ell\), the cruder bound \(C_p (K+|\ell|)^2 (1+|\ell-m|)^{-p} r'\) suffices. It retains \(r'\) because the exact and conical radii and first derivatives agree at the vertex.

Uniformly in \(\epsilon\) the test satisfies
\[
           \|r'\nabla T_\epsilon\|_2+\|T_\epsilon\|_2\le C
\]
since \((r')^{-\lambda}\) is square integrable for \(\lambda<1\), and \(r'|\eta_\epsilon'|\) stays bounded. Thus (C24) can be paired with an ordinary \(H^1\) bound for each input in the scaled disk. For \(|\ell-m|\le W_0\) that bound is \(C_L e^{-S}(P_0+E_0)\) by (C14),(C17),(C20). For the remaining orders use \(C_L e^{-S}K^{10L+4}\) by the crude estimate in §4 and (C20). Summing exactly as for (C16), the resulting bound is
\[
           C_L e^{-S}\big[h(P_0+E_0)+K^{-20}\big]=o(a_*e^{-S}).
\]
This proves (C23) without assuming that any controlled angular order of the true solution decouples.

Finally,
\(\mathcal C(\sqrt\rho\,u_m)=0\) for each candidate, because the smooth own fields give \(u_m=O_K(r')\) and \(\lambda<1\). Thus \(\mathcal C(Z_0)=-\mathcal C(P)\). On the left side of (C22) the terms from differentiating \(\chi\), and the potential term, are \(o(a_* e^{-S})\) uniformly in \(\epsilon\) by (C21) and the bounded \(L^2\) norm of \(T_\epsilon\). The only other term is
\[
    -\int_\epsilon^{2\epsilon}
         \big[r'\eta_\epsilon''+(1-2\lambda)\eta_\epsilon'\big]
        \left((r')^{-\lambda}
           \int_0^\omega Z_0(r',\theta)\sin(\lambda\theta)\,d\theta\right)\,dr' .
\]
For each fixed candidate let \(\epsilon\downarrow0\). The bracketed derivative expression has uniformly bounded integral of its absolute value. Its integral with the leading minus sign is \(2\lambda\), by one integration by parts. Hence the limit of this term is \(2\lambda\,\mathcal C(Z_0)\). By (C22)–(C23) we obtain
\[
                       2\lambda\,|\mathcal C(P)|=o(a_*e^{-S}),
\]
contradicting (C19). The limits are taken in this order to avoid any uniform regularity assumption on the individual true jets. This proves the theorem.

## 7. Scope and countertests

The spectral test used a high-order projection of the one true plane and all coupled angular orders of its actual outgoing correction. The positive normalized coefficient in (C6) is absent for an incident field with that angular order removed. A chamber eigenfunction without the stipulated incident and outgoing exterior does not carry the reference lower bound. Conversely, the reflected Neumann condition on the plane alone says nothing about (C6).

The proof gives a large-radius obstruction at a circular mirror seam, even for walls with azimuth-dependent curvature at that seam. It does not assume that the smooth materials, the core or the outer envelope have global rotational symmetry. The available compactness is only in the indicated local graph bounds, and only a fixed housing of the core is used globally. The proof does not exclude arbitrarily sharp changes of the local graph as \(K\) varies without a common bound. For a noncircular seam there is no common meridian vertex around which (C9) and the order-\(r'\) perturbation bound (C24) have been established. An arbitrary noncircular seam is not excluded by this result.
