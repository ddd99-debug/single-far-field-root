# Proposition 368. Diameter-independent bounds for a closed curve source and a cutoff of its singular potential

## statement

Let \(\mu\) be a finite real vector measure on \(\mathbb R^3\) of compact support, with distributional divergence zero, and put \(M=\|\mu\|_{\rm TV}\). Define
\[
             N(x)=\frac{1}{4\pi|x|},\quad Y(x)=e^{-|x|}N(x),\quad
             A=\operatorname{curl}(N*\mu),\quad P=Y*|\mu|.
\]
There is an absolute bound
\[
        \sup_{x_0}\int_{\mathbb R^3}\frac{|A(x)|}{|x-x_0|}\,dx
                        \le C M .                                    \tag{368.1}
\]
Suppose now that \(\mu\) is a finite sum of constant nonzero real multiples of oriented length on disjoint smooth embedded closed curves, meaning with the unit tangent vector included. Take \(0\le\xi\le1\) to be a smooth function of \(P\), with fixed scalar cutoff equal to one for \(P\le1/2\) and zero for \(P\ge1\). Then it vanishes near all the curves, equals one outside a compact set and satisfies
\[
 \begin{split}
    \|1-\xi\|_2+\|\nabla\xi\|_1+\|\nabla\xi\|_2^2+
                    \|\Delta\xi\|_1&\le CM,\\
    \int_{\{P<1\}}|A|^2 &\le C(M+M^2),\\
    \sup_{x_0}\big(\|A\|_{L^{4/3}(B_3(x_0))}
                  +\|\nabla\xi\|_{L^{4/3}(B_3(x_0))}\big)&\le CM .
 \end{split}                                                          \tag{368.2}
\]
No dependence on diameter, number of curves, separation, curvature, or knot type enters these constants.

## proof

We include a direct proof of the weighted estimate. Translate \(x_0\) to zero and write \(K(x)u=\nabla N(x)\times u\). For each dyadic \(R=2^j\), integrate over \(R<|x|<2R\). The source part \(R/4<|y|<4R\) costs at most \(C|\mu|(\{R/4<|y|<4R\})\) after division by \(|x|\), by integration of \(|x-y|^{-2}\) on a ball of radius \(6R\). The part \(|y|\ge4R\) costs at most \(C\int_{|y|\ge4R}(R/|y|)^2\,d|\mu|(y)\). For \(|y|\le R/4\) replace \(K(x-y)\) by \(K(x)\). The cost of the error is at most \(C\int_{|y|\le R/4}|y|/R\,d|\mu|(y)\), by the derivative bound \(C R^{-3}\). The remaining constant-kernel contribution costs at most \(C|\mu(\bar B_{R/4})|\), with vector mass inside the modulus. This is at most \(C|\mu|(\{R/4<|y|<R/2\})\): test divergence freedom with each coordinate \(y_i\) times a smooth cutoff one on \(\bar B_{R/4}\) and zero outside \(B_{R/2}\) with gradient bounded by \(C/R\). Summing the annular estimates gives (368.1) by bounded overlap and geometric summation. All these kernels are locally integrable. The cancellation at small source radii is essential to the diameter-independent estimate.

For the remaining assertions, \(P\to+\infty\) approaching any of the curves, by integrating \(e^{-|x-y|}/|x-y|\) along a short arclength interval about a nearest point. The approach is uniform on each fixed finite link. This gives the cutoff properties. The kernel \(Y\) lies in \(L^2\) and \(\nabla Y\) in \(L^1\), giving \(\|1-\xi\|_2\le C\|P\|_2\le CM\) and \(\|\nabla\xi\|_1\le CM\). Each of \(\nabla Y,\nabla N\) has bounded \(L^{4/3}\) norm on every translated radius-three ball by integration of the inverse square. Minkowski's inequality gives the last estimate.

If \(f=Y*\nu\) for a real signed finite measure, then
\[
                       \int_{|f|<1}|\nabla f|^2\le \|\nu\|_{\rm TV}.
\]
Indeed first smooth the measure by convolution with a nonnegative compact approximate identity. Test \((-\Delta+1)f=\nu\) for the smoothed quantities with \(f\) clamped to \([-1,1]\), whose product with \(f\) is nonnegative. Pass by Fatou on the indicated open-value set, taking an almost everywhere converging subsequence for the functions and gradients by local \(W^{1,1}\) convergence. Apply this to \(P\) and to all three components of \(Y*\mu\), which have modulus at most \(P\). This gives the stated squared gradient bound and controls \(\int_{P<1}|\operatorname{curl}(Y*\mu)|^2\). On the transition region \(\Delta P=P\), and \(\|P\|_1\le CM\), so the chain rule gives \(\|\Delta\xi\|_1\le CM\) as well. Finally \(\nabla(N-Y)\in L^2\), being bounded at the origin and \(O(|x|^{-2})\) at infinity. Its convolution with \(\mu\) costs \(CM\) in \(L^2\), completing (368.2).

# Proposition 369. A uniform obstruction to all finite constructions with small total weighted branch length

## statement

Let \(\Gamma\) be any finite disjoint union of smooth embedded closed curves \(\Gamma_j\) in real three-space. Consider a possibly multivalued Helmholtz total on \(\mathbb R^3\setminus\Gamma\) whose continuations along all real loops multiply it by unit complex constants. Assume finite local energy of the modulus and of the local branches, meaning that \(|U|^2+|\nabla U|^2\) is locally integrable in the whole space, and no other source or boundary. At the exterior end require the actual unit plane plus an outgoing field. For meridians oriented by the curves write the phase factors as \(e^{-2\pi i\alpha_j}\), \(-1/2\le\alpha_j\le1/2\). There is an absolute \(\delta>0\) such that if
\[
                      k\sum_j |\alpha_j|\,\operatorname{length}(\Gamma_j)
                                <\delta ,                            \tag{369.1}
\]
then **no** original hard body can have this FF4. This includes arbitrary irrational phases and unbounded changes of the size and complexity of the link between designs. An empty link is allowed. A quantitative estimate in the proof for sufficiently small left side is
\[
    \sup_{x_0} k^{3/2}
       \big\|\,|U|-1\,\big\|_{L^2(B_{1/k}(x_0))}
          \le C k\sum_j|\alpha_j|\,\operatorname{length}(\Gamma_j).     \tag{369.2}
\]
There is no restriction on the size, topology, regular pressure, or number of buried regions of a putative physical representative. The assumed continuation is a condition on this construction of the field. It has not been deduced from the original equal-data hypothesis.

## proof

Scale by \(y=kx\), taking wavenumber one and leaving the direction and unit amplitude unchanged. The normalized FF4 is \(kF\), so equality is preserved in either direction. All lengths are now in this scale. A curve with trivial meridian can be removed locally from the description, by single-valued continuation near any of its arcs and the finite energy logarithmic cutoff argument below. Discard these curves. In the notation of Proposition 368 take
\[
            d\mu=2\pi\sum_j\alpha_j T_j\,ds_j,\qquad
            M=2\pi\sum_j|\alpha_j|\operatorname{length}(\Gamma_j),
\]
where \(T_j\) are the oriented tangents. This measure is divergence free by integration along each closed curve. For \(A=\operatorname{curl}(N*\mu)\) we have \(\operatorname{curl} A=\mu\), \(\operatorname{div}A=0\) distributionally by the Newton equation and divergence freedom. Thus \(A\) is locally a gradient off the curves and its period on a positive small meridian is \(2\pi\alpha_j\). To check the period, smooth the vector measure, apply Stokes on a small transverse disk, and take the limit. Near the single transverse point the integrals of the smoothed tangent measure against the disk normal converge to the signed weight by changing variables from the two disk coordinates and curve arclength to the difference vector, whose Jacobian is the absolute normal component of the tangent. All periods are determined by these meridians. For example span a loop by a disk map in \(\mathbb R^3\) transverse to the link and remove small disks around its intersections. Their meridians generate the required loop up to conjugations, immaterial for scalar factors.

Writing \(A=\nabla\beta\) locally, choose primitives by continuation from the end. Then \(u=e^{i\beta}U\) is single-valued off the curves and
\[
                     ((\nabla-iA)^2+1)u=0 .
\]
We normalize \(\beta\to0\) at infinity. In fact \(A=O(|x|^{-3})\) there since the total vector mass of each closed curve is zero, and the simply connected end gives \(\beta=O(|x|^{-2})\) by integration toward infinity. Constants in these asymptotics need not be uniform.

Write \(v=|u|=|U|\). Globally \(v\in H^1_{\rm loc}\) and
\[
                               -\Delta v\le v                         \tag{369.3}
\]
in distributions. Off the curves use the ordinary local field, first smoothing the modulus as \((|U|^2+\epsilon^2)^{1/2}\), differentiating twice and using Cauchy–Schwarz. The weak gradient is bounded in modulus by \(|\nabla U|\). At the curves insert the logarithmic cutoffs of Proposition 365 with gradient tending to zero in \(L^2\) on each compact set. The omitted terms in the weak derivative and subsolution tests tend to zero by the \(L^2\) bounds on the function and gradient. This also proves the ordinary removability assertion above for a single-valued solution, using the equation instead of the inequality. It follows that
\[
              \|u\|_\infty\le C\sup_x\|u\|_{L^2(B_1(x))}<\infty .        \tag{369.4}
\]
Indeed \(e^s v(x)\) is a nonnegative subharmonic function of \((x,s)\) in four dimensions. Apply the unit-ball submean inequality, justified by mollification, at \(s=0\) or directly at points of continuity off the link, then Cauchy–Schwarz. Finiteness follows for each configuration by compactness on the bounded part and the prescribed end.

**Uniform estimate.** Use the cutoff \(\xi\) of Proposition 368. The ordinary outgoing remainder \(w=\xi u-p\) satisfies
\[
 (\Delta+1)w=\operatorname{div} f+g,\qquad
 f=2u(\nabla\xi+i\xi A),\qquad
 g=(\xi |A|^2-2i A\cdot\nabla\xi-\Delta\xi)u .
\]
This holds classically through the omitted region because \(\xi\) vanishes near the link. It keeps the first derivatives of \(u\) inside the divergence. The real space representation is
\[
                w=-\nabla G^+* f-G^+*g,\qquad
                G^+(x)=e^{i|x|}/(4\pi|x|),
\]
with vector contraction understood. For each fixed configuration apply Green's formula on large balls and integrate the divergence by parts. At infinity \(f=O(|x|^{-3})\), \(g=O(|x|^{-6})\) and \(w\) equals the outgoing field plus \(O(|x|^{-2})\) with first derivative of the extra term also \(O(|x|^{-2})\). Thus the boundary terms tend to zero and the integrals at infinity converge absolutely.

Write \(B_0=\|u\|_\infty\). The \(L^1\) norm of \(g\) is at most \(CB_0(M+M^2)\) by (368.2) and Cauchy–Schwarz on the transition region. Convolution with \(G^+\) gives this same bound in \(L^2\) on each unit ball by the uniformly bounded \(L^2\) norm of the kernel on translated unit balls. In the divergence term with output in \(B_1(x_0)\), take first the source inside \(B_3(x_0)\). Its \(L^{4/3}\) norm is at most \(CB_0 M\) by (368.2), and \(\nabla G^+\) cut off to radius four belongs to \(L^{4/3}\). Young's inequality gives the bound \(CB_0 M\) in \(L^2\). For the remaining source use \(|\nabla G^+(x-y)|\le C/|x_0-y|\), (368.1), and the \(L^1\) estimate for \(\nabla\xi\). These bounds and \(\|1-\xi\|_2\le CM\) imply
\[
           \sup_{x_0}\|u-p\|_{L^2(B_1(x_0))}\le C B_0(M+M^2).
\]
By (369.4) and unit modulus of \(p\) we may absorb the \(B_0\) term for small \(M\), obtaining an absolute sup bound. This proves (369.2).

**Exclusion of a complete wall.** Suppose contrary to the assertion that \(M\to0\) along configurations realized by original bodies \(D\). In every case each active curve lies in \(\bar D\). Otherwise a small meridian of an arc in the own exterior can be reached from the end in that exterior avoiding the curves, by path connectedness and a transverse perturbation. Rellich identifies the germ with the physical total, so continuation along this loop fixes the germ. This contradicts the active scalar factor. It follows that \(v\) has zero exterior trace on the actual wall. In particular away from the curves its continuation to the wall vanishes. The function \(v_D={\bf1}_D v\) belongs to \(H^1\) and satisfies \(-\Delta v_D\le v_D\) globally. Off the curves the zero trace gives the Sobolev extension. For the inequality, on the inside multiply a nonnegative test by an increasing cutoff of \(v\) vanishing for \(v\le\epsilon\) and equal to one for \(v\ge2\epsilon\). This gives an interior test on any compact support avoiding the curves. The derivative of the cutoff contributes a nonnegative term on the gradient side. Omit that term and take the limit, using that the weak gradient vanishes almost everywhere on the zero set. Pass the curves by the same logarithmic cutoffs, including any wall contacts. The inside function is nonzero by unique continuation of the nonzero germ along paths off the link.

The submean estimate (369.4) for \(v_D\), with its own nonzero supremum, implies \(|D\cap B_1(x)|\ge c>0\) for some \(x\), by bounding its squared integral by its squared supremum times the occupied volume. Decrease \(c\) below half the unit-ball volume. By continuity of occupied volume under translation and boundedness of each \(D\), one can choose a ball of occupied volume exactly \(c\). Translate these balls to a fixed one. The \(v_D\) are uniformly bounded in \(H^1\) on it. Indeed use the global subsolution inequality with a nonnegative test \(\zeta^2 v_D\) and fixed cutoff supported in the concentric double ball, and absorb the mixed derivative by Cauchy–Schwarz. The bound uses only the uniform local \(L^2\) estimates. Take a strongly \(L^2\)-convergent subsequence. By (369.2) its limit also equals the \(L^2\) limit of the corresponding characteristic functions of the materials on this ball. The limit is then an \(H^1\) characteristic function of intermediate volume, which is impossible on a connected ball: differentiating \(f^2=f\) gives \((2f-1)\nabla f=0\) almost everywhere and hence constancy. The contradiction proves the absolute positive threshold in (369.1).
