# Short arcs and transverse observations in the true exterior

This extension of **sp3-fold.md**, **sp3-symbol.md** is useful for multiple axes. It treats compactly supported changes on disjoint arcs, allows further fixed contacts outside the changed arcs, and isolates exactly the regularity needed of *other* angular integrations through the same spatial patch. The extra regularity is nonlinear. A high-frequency formula at one smooth shape alone would not give it.

## 1. Spatial arrangement and spaces

Use finitely many observed smooth tori or smooth parametrized observation sheets \(X_j(s_j,\phi_j)\) with \(s_j\in\mathbb T_{l_j}\), fixed smooth integration weights, all in the closure of the true exterior. All the observation maps have rank two where used. Allow a finite decomposition by smooth cutoffs on the parameter domains. Use a single true incident plane and the same true outgoing solution for *all* observations. The following assumptions are local.

* There are finitely many pairwise disjoint physical wall neighborhoods (“arcs”) indexed by \(i\). Designate one observation \(j=j(i)\) for each. Its coordinates near the arc are \(s=s_j,\ z=\phi_j-\phi_i(s)\), with \(\phi_i\) smooth. Use exactly the normal-coordinate charts of **sp3-fold.md** on an open interval \(I_i\) in \(s\). The wall in this patch is \(y=-z^2 A_i(s,z)\), \(A_i\ge c>0\), with \(y\) increasing into fluid. This holds throughout an open neighborhood of the support of the change, including a margin. There is no condition on how the contact ends past that margin, except smoothness of the wall and admissibility of all observations.
* Use a real cutoff \(\gamma_i\in C^\infty_c(I_i)\) multiplying the entire change in (F2), **after** the heat operator, and similarly multiplying \(H\) in (F5). As before \(a_i\) is a real function on the whole \(s_j\) circle. All changed collars are disjoint. Denote by \(S_i\) the compact arc \(z=y=0,\ s\in\operatorname{supp}\gamma_i\). At every observation parameter mapping to any \(S_i\), either this is the designated chart, called a direct observation here, or the next hypothesis holds.
* For every other such observation its angle fiber is transverse in the following precise sense. Write \(v=s_j\) for this observation's parameter. The map \((v,\phi_j)\mapsto(v,s)\), with \(s\) the first coordinate in the physical \(i\)-chart, has nonzero Jacobian. In coordinates \((v,s)\) it has
\[
         (s,z(s,v),g(s,v)),\qquad g(s,v)\ge0,                    \tag{C1}
\]
where \(z,g\) are smooth on an open rectangle. We require this near the parameters in question, with ordinary smooth partitions allowed. When the surfaces coincide, it suffices that \(dv/dz\ne0\) at fixed \(s\) on that surface. This includes distinct projected axes on a common spherical radial plateau whenever the corresponding angle derivative of \(s\) is nonzero. The condition \(g\ge0\) also permits departure into the outward side of the designated surface, including flat departure at a platform end.

Choose disjoint small physical collars and cutoffs as above. By compactness the preimages of these small collars are covered by the declared open observation charts, shrinking collars about \(S_i\) if necessary. A smooth partition gives three types of terms. There are direct charts at \(y=0\), cross terms satisfying (C1), and terms away from all \(S_i\). In the last type we can arrange positive separation from the support of the full deformation by shrinking the latter further. Even contact with the fixed wall is allowed there. The pulled-back solution has all derivatives bounded near this last observation set by boundary or interior regularity for the fixed local homogeneous equation. No positive gap is needed at the fixed contacts. In particular a smooth flat lift of an arc beyond the active region causes no singularity in this argument.

Let \(m\ge6,\ 0<\alpha<1/2,\ r=m+\alpha,\ b=r+3/2\). Use the product real Banach spaces
\[
 \mathcal X=\prod_i h^r(\mathbb T_{l_{j(i)}}),\qquad
 \mathcal Y=\prod_j h^b(\mathbb T_{l_j};\mathbb R^2).
\]
For a small ball in \(\mathcal X\), write the actual observation vector as
\[
                  F(a)=D(a)+C(a).                               \tag{C2}
\]
Put all direct terms in \(D\), using cutoffs summing to one at the designated preimages of each \(S_i\). Put cross terms and the separated remainder in \(C\). Then

1. \(D:\mathcal X\to\mathcal Y\) is real analytic. Its derivative at zero has the direct symbol (S2) in each block, with
\[
 Q_i=\gamma_i(s) w_{j(i)}(s,\phi_i(s))\,q_i(s)
       \int_\mathbb R Z^2 e^{-Z^4-p_i(s) A_i(s,0)Z^2}\,dZ.       \tag{C3}
\]
Here the metric used in \(p_i=\sqrt{g_i^{ss}}\) is in the new \((s,z)\) coordinates. Terms outside these principal blocks are compact.
2. \(C\) is \(C^2\) as a map from \(\mathcal X\) into \(\prod_j C^{2m-2}(\mathbb T_{l_j};\mathbb R^2)\) with bounded first and second derivatives on a smaller ball. This space embeds compactly into \(\mathcal Y\). Moreover at every real \(a\) small in \(\mathcal X\) which belongs to the higher little Hölder space of exponent \(M+\alpha\), \(M\ge m\) an integer, one has
\[
                       C(a)\in\prod_j C^{2M-2}.                   \tag{C4}
\]
No high-norm smallness is required for (C4).

The first assertion follows from (F5)–(F9) with the additional smooth factors, and the compactly supported amplitudes of (S3)–(S6). Derivatives of \(\gamma_i\) enter later terms in the expansion. All amplitudes of (S5) constructed on this interval are supported in \(\operatorname{supp}\gamma_i\) in the \(s\) variable, so extension by zero creates no error at the ends. We prove the second assertion next.

## 2. Angular differentiation costs half the order

Use first smooth real controls. Write \(t=y+z^2A(s,z)\) so the old wall is \(t=0\). In this chart use \(Z=\partial_z|_{s,t}\), \(D\) for arbitrary coordinate derivatives and
\[
 n_h=m+1-\lceil h/2\rceil,\qquad 0\le h\le 2m-2,\qquad
 d=t+z^2\quad(t\ge0).
\]
Work near an active arc in slightly smaller coordinate charts as necessary. Constants may depend on the fixed chart. Estimates in this section hold also with up to three derivatives in real controls in unit directions, at smooth controls and in smooth directions. Put \(V=U_a\circ\Psi_a\) on the fixed exterior, expressed here in \((s,z,t)\).

We claim, uniformly on a small ball, that
\[
 \|Z^h V\|_{C^{n_h,\alpha}}\le C,\qquad
 |D^l Z^h V|\le C_l d^{n_h+\alpha-l}
              \quad (0<d<1,\ t\ge c_0d,\ l>n_h).                 \tag{C5}
\]
The second estimate is only needed in the indicated interior region, for an arbitrary fixed \(c_0>0\).

First, the dyadic bound of **sp3-fold.md** §2 for \(D^l Z^h H\) applied to the \(L\)-band of \(a_i\) is
\[
       C_{h,l} L^{l+h/2-1}e^{-cL^2(t^2+z^4)}\|(a_i)_L\|_\infty.  \tag{C6}
\]
Indeed in \(T=Lt,\ W=\sqrt L z\) the factor \(y\) becomes \(L^{-1}(T-W^2 A)\), and the rescaled positive heat time times \(L^2\) is comparable to \(T^2+W^4\). All its differentiated polynomial factors are absorbed by the exponential. A \(Z\) derivative costs at most \(\sqrt L\); the proof for the band kernels with their output parameters frozen is unchanged. In particular \(Z^h H\) is bounded in \(C^{n_h,\alpha}\). For a coefficient \(B\) of the pulled-back divergence form, including the chart and mass factors, one obtains
\[
 \|Z^h B\|_{C^{n_h-1,\alpha}}\le C,\qquad
 |D^l Z^h B|\le C_l d^{n_h-1+\alpha-l}\quad(l>n_h-1).
                                                                    \tag{C7}
\]
For the high derivative estimates the summation uses (C6) with \(d\asymp |t|+z^2\). In a differentiated product each factor has at least the retained regularity \(n_h-1+\alpha\); the sum of the positive losses \((l_j-(n_h-1+\alpha))_+\) is at most \((\sum l_j-(n_h-1+\alpha))_+\). The inverse of the Jacobian has the same bounds by differentiation, as it remains uniformly bounded. These arguments give (C7) on smaller balls of radius \(c d\) in the scaled Hölder norm \(\|\cdot\|_{\alpha,d}\) of (F8), by also using the next derivative.

For the global regularity part of (C5), extend \(Z\) to a smooth compactly supported vector field tangent to the old wall by a cutoff. Its flow preserves the entire exterior. Pull the equation back by this flow with parameter \(\theta\). The \(j\)-th derivatives in \(\theta\) at zero of the transformed coefficients are bounded in \(C^{n_j-1,\alpha}\) by (C7) and differentiation of the smooth flow. The differentiated fields still have zero boundary trace and are outgoing for \(j\ge1\). Use induction in \(h\). The \(h\)-th differentiated equation for the field has the original operator \(L_a\) and a compact source consisting of divergences of products of a \(j\)-th differentiated coefficient and the gradient of a field differentiated \(h-j\) times, \(1\le j\le h\), and the analogous mass terms. These products before divergence are bounded in \(C^{n_h-1,\alpha}\). Since \(n_h\ge2\), the inverse of **sp3-fold.md** §3 at exponent \(n_h\) gives the first estimate, starting at \(h=0\). The ball is chosen small at the finitely many needed exponents. Control derivatives follow by the same argument, inducting first on \(h\), then on their number. If \(j=0\) in a source containing a differentiated coefficient, that coefficient has at least one control derivative, so the field factor has fewer. The flow agrees with translation in \(z\) near the smaller chart, proving the assertion for \(Z^h V\).

For the interior part use induction in \(h\), and for each \(h\) successively gain arbitrary orders \(l>n_h\) on rescaled balls of radius comparable to \(d\). In the flattened chart, apply \(\partial^\beta Z^h\), \(|\beta|=l-1\), to the divergence equation, also differentiating in controls as desired. In the principal divergence keep the term with all derivatives on the field. The remaining divergence sources and the mass terms have scaled \(\alpha\)-norm \(O(d^{n_h+\alpha-l})\). To see this, a coefficient with \(a\) of the \(\beta\) derivatives has loss at most \((a-(n_h-1+\alpha))_+\) by (C7). In its product with a field gradient the field loss is at most \((l-a-(n_h+\alpha))_+\). Their sum is at most \(l-n_h-\alpha\), by taking the two endpoints in \(0\le a\le l-1\) of this convex expression. When \(a=0\) the field in this remaining term has fewer \(Z\) derivatives, or the same number and fewer control derivatives, so its needed derivative of order \(l\) is already available. For \(a\ge1\) only previous orders in \(l\) are used. Mass terms require one fewer derivative. The induction is in \(h\), then number of control derivatives, then \(l\), with all finite lower levels of the outer inductions available.

For \(l=n_h+1\) subtract the center value of the differentiated unknown, whose oscillation is \(O(d^\alpha)\). For larger \(l\) use the previous scaled sup bound \(O(d^{n_h+\alpha-l+1})\). The same rescaled interior \(C^{1,\alpha}\) estimate as for (F8) proves the derivative bound and its scaled \(\alpha\)-norm. At each finite order choose nested balls inside the interior region, invoking the lower order estimate for a smaller positive \(c_0\) if needed. This proves (C5).

For (C4), repeat the estimates with \(m\) replaced by \(M\). The \(L_a\) inverse at high orders in the real case follows from the low inverse and ordinary successive Schauder estimates on the fixed compact set, because \(B_a,J_a\) are bounded in \(C^{M,\alpha}\), with constants depending on that bound, and uniformly elliptic by low-norm smallness. No series expansion in a large high norm is needed. The argument applies on bounded high-norm sets within the small low ball.

## 3. Actual observation at a crossing and nonlinear compactness

Use (C1). At fixed \(s\), suppress \(s\) in the notation. For real controls define
\[
 \eta+H(s,z(v),\eta)=g(v),\qquad
 T(v)=\eta+z(v)^2 A(s,z(v)),\qquad \delta=g(v)+z(v)^2.
\]
Here \(H\) is in the original \(y\) coordinates. Since \(H(s,z,0)=0\) and \(1+H_y\) is uniformly positive and bounded, \(\eta\ge0,\ \eta\asymp g,\ T\asymp\delta\). Thus (C5) applies at \(t=T,\ d\asymp\delta>0\). The **physical** solution in the crossing integral is exactly
\[
                       V(s,z(v),T(v)).                            \tag{C8}
\]
Both the cutoff and the Jacobian in the new integration variable \(ds\) are smooth and independent of \(a\). There is no assumption that a point with \(g>0\) is fixed by the deformation.

Write \(\partial_a^p\) for any mixed directional derivative in the controls, \(0\le p\le3\). We have
\[
 |\partial_v^j\partial_a^p T|\le C\delta^{(1-j/2)_+}
                   \qquad(0\le j\le 2m-2).                      \tag{C9}
\]
In fact \(|g'|\le C\sqrt g\) on the smaller rectangle follows from nonnegativity and Taylor's formula with bounded second derivative. The same estimate holds with \(g\) replaced by \(z^2A\). This gives the required weights for the prescribed terms. For \(\eta\) use implicit differentiation. The equation at order zero gives \(\eta=O(\delta)\), and \(|H_z|\le C|\eta|\) at fixed \(y=\eta\) since \(H(s,z,0)=0\) and \(H_{zy}\) is bounded. Thus \(|\eta'|\le C\sqrt\delta\). The fixed-\(y\) version of (C6) gives
\[
   |\partial_z^h\partial_y^\ell\partial_a^q H(s,z,\eta)|
         \le C_{h,\ell}\left(1+\delta^{m+1+\alpha-h/2-\ell}\right).
\]
Indeed each \(z\) derivative still costs only \(\sqrt L\); the exponent cannot be zero for the allowed \(\alpha\). The same estimates and vanishing at \(y=0\) hold for one control derivative of \(H\); higher ones vanish.

Move the term \(H_y\partial_v^j\partial_a^p\eta\) to the left with the identity. In every other product a partial derivative with \(h\) derivatives in \(z\) and \(\ell\) in \(y\) multiplies \(\ell\) already bounded differentiated \(\eta\) factors, and smooth \(z\) factors consuming at least \(h\) of the \(v\)-derivatives. Inducting in total order gives a product weight at least \(\delta^{(\ell-(j-h)/2)_+}\) in the sense of a bound by a constant times this power. Combined with the displayed estimate this controls all potentially growing terms, because \(m+1+\alpha-j/2>0\). For \(j=0,1\) one needs the positive powers of (C9) as well: they follow from the product weight when \(\ell\ge1\), and from \(H,H_z=O(|\eta|)\) when \(\ell=0\), also for one control derivative. This proves (C9).

Now differentiate (C8) with \(j\le2m-2\) derivatives in \(v\) and \(p\le3\) in controls. Each term contains a field derivative \(\partial_t^\ell Z^h\partial_a^q V\), together with \(\ell\) differentiated \(T\)'s and smooth factors, consuming at least \(h\) of the \(v\)-derivatives in \(z\). By (C9) the weight for these \(T\)'s is again \(\delta^{(\ell-(j-h)/2)_+}\). If \(\ell>n_h\), combine (C5) with
\[
       n_h+\alpha-\ell+\ell-(j-h)/2
                \ge m+\tfrac12+\alpha-j/2>0 .
\]
For \(\ell\le n_h\) use the bounded part of (C5). These bounds hold also at \(\delta=0\) by smoothness for the current smooth controls. At such points \(T=0\); if the vanishing set has interior, the total field there is identically zero. Thus the differentiated integrands are uniformly bounded through all the indicated orders. Integration in \(s\) proves the \(C^{2m-2}\) bound, including the bounds for first, second and third control derivatives on unit smooth directions.

Finally the fundamental theorem of calculus on line segments between smooth controls gives Lipschitz bounds through the second control derivative in these strong operator norms. By density in the little Hölder spaces they extend to the full ball and Taylor's formula identifies them as the actual first and second Fréchet derivatives. The value agrees with the physical solution by the low-norm convergence of \(V,\Psi_a,\Psi_a^{-1}\). The same reasoning on bounded high-norm sets (using only values and first derivatives) proves (C4). In particular it is legitimate to treat \(C\) as a compactly smoothing summand of the derivative and to iterate (C4) at a rough solution. No joint \(C^\infty\) translation conjugacy of this cross term has been assumed.
