# Recovery from the directional distribution of the high evanescent moments of a single plane

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix any \(k>0\), unit direction \(d\), and a smooth strictly convex reference \(A\) with positive principal curvatures. We use the full complex FF4. Denote its continuation in observation direction to the complex unit quadric by \(F\). Use frames \((n,v)\), \(n\in S^2,\ v\in n^\perp,\ |v|=1\), and an arbitrary fixed \(r_0>2k+2\). For \(r\ge r_0,\ \mu=\sqrt{r^2-k^2}\), write
\[
       D(n,v,r)=\left|F\big((-r v+i\mu n)/k\big)\right|^2
                   +\left|F\big((r v+i\mu n)/k\big)\right|^2 .
\]
Initially center by the reference support \(h(n)=\max_{\bar A} n\cdot x\). Use
\[
 \begin{split}
 d\lambda_m(n,v)&=\left(\int_{r_0}^\infty
                r^{2m+1} e^{-2\mu h(n)}D(n,v,r)\,dr\right)dn\,dv,\\
 M_m&=(1+\lambda_m(\mathrm{all}))^{1/2},\qquad
 L_m=\left(\frac{M_m}{((m-24)!)^{64}}\right)^{1/(m-24)},\quad m>24 .
 \end{split}
\]
Here \(dn\) and \(dv\) are sphere area and fiber arclength. An index is a record when \(L_m\) strictly exceeds all its predecessors with index \(>24\).

Assume the \(L_m\) are unbounded and the union of supports of the subsequential weak limits of \(\lambda_m/M_m^2\) along records is dense in the frame bundle. Then:

* \(A\) is determined by the single column against **every** original competitor of arbitrary topology. The true exterior contains no two-dimensional real patch of zeros. Its real zero set is Newtonian polar. The total from infinity continues through real Helmholtz germs exactly throughout the own exterior.
* Even among compact sets \(K\) with connected open complement and the hard Dirichlet condition, all exact realizers are precisely those with \(\bar A\subset K\) and \(\operatorname{cap}_{N}(K\setminus\bar A)=0\). The hard condition means that after multiplication by each smooth compactly supported cutoff, the zero-extended total belongs to \(H^1_0(\mathbb R^3\setminus K)\) with zero extension, with the original equation, plane and radiation conditions on the open complement.
* The support function used in this test is recoverable from the uncentered data by the local envelope
\[
      h(n)=\lim_{\epsilon\downarrow0}
              \limsup_{r\to\infty}\ 
              \sup_{|n'-n|<\epsilon,\ v\perp n',\ |v|=1}
                        \frac{\log D(n',v,r)}{2\sqrt{r^2-k^2}} .       \tag{1}
\]
We take \(\log 0=-\infty\). The conclusion is conditional on a reference as specified above. No claim is made that every attainable column has that kind of reference.

There is the following realization of the spectral hypothesis. In the smooth topology on positive-curvature strictly convex bodies a residual subset has this property **simultaneously for all \(k>0\) and all incident directions**: for every tangent frame \((n_0,v_0)\), the probability
\[
           \tfrac12\delta_{(n_0,v_0)}+\tfrac12\delta_{(n_0,-v_0)}
\]
occurs as a subsequential weak limit along records with \(L_m\to\infty\). In fact one may use \(r_0=2k+3\) and take the sequences for each frame uniformly over any compact positive frequency band and all incident directions. This describes the high moments themselves. The proof does not infer concentration from a generic identifiability result.

## Proof

### I. From the moment test to recovery

Appendices Q and R contain the full estimates for the two inputs used here. They concern one actual reference at the prescribed experiment only. In the notation of Appendix Q its vector \(C(n,p)\) with \(p=rv\) satisfies
\[
                         |C(n,p)|^2=e^{-2\mu h(n)}D(n,v,r).
\]
Indeed the exterior total is the plane minus the outgoing layer with density \(q_A=\partial_\nu U_A\). Taking the far field with factor \(1/(4\pi)\) removed gives \(F(\theta)=-\int q_A(x)e^{-ik\theta\cdot x}\,dS_x\). The second component uses the conjugated density and changes \(v\) to \(-v\) after conjugation in the modulus. This also proves the continuation used in the statement, unique by the totally real sphere and connectedness of the quadric. The translation by the support point only adds the real exponential normalization and a unit complex phase. Thus the scalar measures in this statement after division by \(M_m^2\) are exactly the traces of the matrix measures of Appendix Q. From any scalar convergent subsequence one can extract a matrix convergent subsequence, by compactness of the frame space and the total variation bound by the trace.

If there were any smooth exterior surface patch of real zeros, Appendix R would give an open set of available complex roots with the two-component derivative independent of the real conormal. Indeed the latter has ratio \(\bar q_A/q_A\) of modulus one and the complex one has different modulus. Appendix Q gives zero limiting trace on a smaller open set for every subsequence, contradicting the assumed density. Also there can be no analytic open patch of the real wall: its support normals contain an open set by positive curvature, and the last assertion about analytic supports in Appendix Q again contradicts density. These conclusions are separate. The latter alone would leave the possibility of an enclosing competitor.

The simultaneous real zeros in \(G_A\) form a real analytic set of dimension at most one since no smooth surface patch is present and the total is nontrivial. By the usual local stratification theorem for real analytic sets they are covered by countably many compact pieces of smooth curves and points. Each has zero Newtonian capacity in three dimensions. On a compact smooth arc extended slightly at each end use a longitudinal cutoff and a logarithmic transverse cutoff equal to one for distances at most \(\epsilon^2\), zero beyond \(\epsilon\), with energy \(O(1/|\log\epsilon|)\). Points use ordinary radial cutoffs. Use countable subadditivity. The complement of these zeros in the open fluid is path connected, for instance by perturbing polygonal vertices in the open fluid to avoid the countable family of curves and points (for each segment endpoint off the curves the cones of bad next endpoints have volume zero). No real continuation path can first meet the wall: such a germ would agree in its local exterior, vanish along the wall by continuity, and have a nonzero gradient somewhere on that patch by Cauchy uniqueness. A regular real quadrature then gives an analytic wall patch, excluded above.

For the hard assertion let \(O\) be the unbounded component of \(G_A\setminus K\), with hard total \(U_K\) extended by zero. It agrees with \(U_A\) in \(O\) by Rellich and continuation. The function \(\mathbf1_O U_K\) is locally \(H^1\) in \(G_A\) and zero quasi-everywhere on \(K\cap G_A\). To see this, localize inside \(G_A\), approximate by smooth compactly supported functions off \(K\) with a second cutoff supported in \(G_A\), and restrict to the component, extending by zero. These restrictions preserve convergence by the componentwise norm bound, and \(H^1\) convergence gives a quasi-everywhere convergent subsequence. Divide locally by \(U_A\) off its zero set. The resulting characteristic function is locally \(H^1\); the chain rule for its square forces zero gradient almost everywhere. By the connectedness just proved it is one almost everywhere. Quasi-continuous representatives and polarity of the zeros imply \(K\cap G_A\) is polar. A point of the wall missed by \(K\) would give the prohibited real analytic continuation through the wall, since there is equality on the exterior side. Thus \(K\) contains the wall and by connectedness of its complement contains \(\bar A\). Conversely polar additions do not change the hard Dirichlet space by the capacity cutoff definition, and the same total extended by zero realizes the datum. For any smooth original rival its closure is a hard realizer, and regular openness gives equality of the materials.

To see (1), the upper bound follows from the real surface integral. Any strict deficit in the right side gives a uniform exponential decay bound for the centered spectra on an entire neighborhood of \(n\), by continuity of \(h\). All moments there then have square roots at most \(C^{m+1}(m+2)!\) by elementary integration. On the unbounded record sequence the normalized measures would vanish there in the limit, impossible. Convexity recovers the reference from its supports.

### II. How to send a prescribed high moment to a pair of frame neighborhoods

We prove the realization without a prevalence assumption on the phase of \(q_A\). Fix a compact interval \(I\subset(0,\infty)\) and allow all incident directions. All estimates in this construction are uniform in this compact parameter set. Fix a nonempty open frame neighborhood \(\mathcal V\) and denote by \(\mathcal V^\pm\) its union with the image under tangent reversal. Choose a small wall patch and a smooth nonzero real cutoff \(a\) supported strictly inside it. Choose a linear real phase \(\phi(x)=b\cdot x\) so that \(g(x)=\nabla_{\partial A}\phi(x)\) has length bounded below there and all frames
\[
                    (\nu(x),\,\pm g(x)/|g(x)|)
\]
over the support lie strictly inside \(\mathcal V^\pm\), with a uniform margin. This is possible by the Gauss map diffeomorphism. Put \(h_N=a\cos(N\phi)\) and take a normal displacement \(t h_N\). We will take \(t=N^{-m}\), for a sufficiently large **fixed** integer \(m\) and then arbitrarily large \(N\). We do not need a uniform estimate as \(m\) varies.

Here are details of the regularity estimates for this perturbation. For each fixed finite low order the solution and boundary pressure, pulled back to the fixed wall and outer collar, have uniformly bounded derivatives through order two as functions of the displacement in a sufficiently high fixed \(C^l\) norm near zero, measured at that low spatial order. We recall the argument to keep track of derivative losses. Extend the graph displacement by a fixed tubular cutoff to a diffeomorphism equal to the identity away from the collar. On a fixed truncated exterior with an exact outgoing boundary condition on a larger sphere the pulled-back operator differs from the original by terms supported in the collar, with coefficients smooth in the graph through order two in space. The inverse at zero on compactly supported inhomogeneities and Dirichlet data is bounded in each fixed Sobolev order, gaining two interior derivatives for the source and the usual half-derivative trace offset. One verification uses the spherical exterior Dirichlet-to-Neumann operator with symbols \(k(h_l^{(1)})'(kR)/h_l^{(1)}(kR)\) on the outer sphere. These are \(-(l+1)/R+O(1)\) uniformly on the compact band by the fixed-argument large-order spherical Bessel expansions. Thus the variational form is a compact perturbation of a coercive form on the Dirichlet subspace (the lower-order outer-boundary term is compact by trace compactness). Its kernel is zero by radiation uniqueness, and continuity gives a uniform inverse by compactness of the band. Ordinary local interior and smooth Dirichlet boundary regularity gives each fixed higher estimate on the collar, lifting prescribed smooth boundary data first. This argument needs estimates only away from the truncation sphere at higher orders. A Neumann series on the fixed collar applied to the coefficient difference now proves the assertion, using finitely many derivatives of the displacement for the chosen norm and ordinary Sobolev embedding. The incident term is a smooth bounded family on this region. Differentiating the implicit support equation and surface integrand thus gives constants \(C,L_0\) independent of \(m,N\) such that for \(m\) large and \(0\le t\le N^{-m}\)
\[
     |C_t(n,p)-C_0(n,p)-t\dot C(n,p)|
                     \le C t^2 N^{L_0}(1+r)^2 .                      \tag{20}
\]
Indeed each of two differentiations of the exponential costs at most one power of \(1+r\) times fixed-order graph norms of \(h_N\). The exponential has modulus at most one at every intermediate displacement by recentering at its own support. Support point inversion is uniform by strict curvature.

For the arbitrarily high frequency tail we also have, for each fixed \(j\),
\[
               |C_t(n,p)|\le C_j N^{j+1} r^{-j},\qquad r\ge r_0.       \tag{21}
\]
The low-order estimates give a uniform bound for the total. In balls of radius \(1/N\) the rescaled boundary charts have uniformly bounded derivatives of each fixed order and ellipticity is uniform. Rescaled local Dirichlet estimates, with frequency \(k/N\), bound the \(j\)-th derivatives of the conormal by \(C_j N^{j+1}\) in the original coordinates. Graph derivatives of order \(l\ge1\) are bounded by \(C_l N^{l-1}\) in fixed-size supporting graph coordinates, by the same scaling and uniform slope. In the integration by parts argument of Appendix Q, Section 1, the reciprocal phase derivative after factoring out \(r\) has derivatives of order \(l\) bounded by \(C_l N^l\) by the chain rule. The surface Jacobian has the same bounds. Thus each of the \(j\) integrated derivatives costs at most one factor \(N\) per order and we obtain (21); the uniform off-chart gap handles the rest. The conormals here are the true ones for the displaced smooth material.

### III. The principal response

Write \(q\) for either conormal, and \(\dot C\) for the corresponding entry. Let \(u'\) solve the outgoing (respectively incoming) exterior problem at the fixed reference with trace \(-h_N q\) and zero incident term. It is the Eulerian derivative: differentiate on compact exterior subsets using the above pulled-back equations, differentiate the moving zero trace and use uniqueness. The derivative of the pulled-back conormal is \(\partial_\nu u'+h_N\partial_\nu^2 U\), since the normal variation is tangent and the field has zero tangential derivative. We use
\[
                \partial_\nu u'=N |g| h_N q+O(1)                      \tag{22}
\]
uniformly on the wall. The leading term is set to zero off the chosen patch.

Here is one direct proof of (22). In smooth exterior normal coordinates \((s,\rho)\) on the patch use the boundary exponent \(\pm i\phi\) and extend it to a complex phase \(\Phi\) with \(\Phi_\rho(s,0)=-|g|\). Solve \(\nabla\Phi\cdot\nabla\Phi=0\) to a fixed arbitrarily high Taylor order in \(\rho\) by polynomials: at each differentiation in \(\rho\) the next normal derivative has coefficient \(2\Phi_\rho(s,0)\ne0\). On a small fixed collar \(\Re\Phi\le-c\rho\). Use \(e^{N\Phi}\sum_{j=0}^J N^{-j} A_j\) with \(A_0(s,0)=-a q/2\) and higher traces zero. Set \(A_{-1}=0\). Solve successively to a high finite Taylor order
\[
 (2\nabla\Phi\cdot\nabla+\Delta\Phi) A_j
                         =-(\Delta+k^2)A_{j-1}
\]
by the same nonzero normal coefficient. All amplitudes are supported tangentially on the cutoff support, and a fixed normal cutoff produces only exponentially small errors away from the boundary. For example take \(J=8\), phase residual order at least 50 and transport residuals of orders at least \(40-3j\) (meaning \(O(\rho^{40-3j})\)), using enough polynomial coefficients at each preceding step. Substitution gives a residual tending to zero in \(H^2\): every \(\rho^a e^{-cN\rho}\) costs at most \(C_a N^{-a}\) and at most two additional powers of \(N\) are needed for these derivatives, in addition to the explicit powers from the equation. The last term is \(N^{-J}e^{N\Phi}(\Delta+k^2)A_J\). The fixed exterior estimate just proved thus gives bounded \(C^1\) error for the field. Differentiating at zero and adding the two signs gives (22).

Let \(\zeta=\mu n+i p\), \(y=y(n)\), and \(\dot y\) denote support velocity. Then
\[
 \dot C=-(\zeta\cdot\dot y) C_0+
     \int_{\partial A}e^{\zeta\cdot(x-y)}
        \big[(N|g|+\zeta\cdot\nu)q h_N+O(1)\big]\,dS_x .               \tag{23}
\]
Here the area derivative uses bounded mean curvature times \(h_N\), and \(|\dot y|\le C N\) by differentiating the Gauss map. The first term has moment norm \(O_j(N)\) at every fixed order \(j\), from rapid decrease at the fixed reference. The bounded remainder inside the integral contributes at most \(C/(1+r)\) pointwise by the quadratic support gap and two-dimensional integration.

Off \(\mathcal V^\pm\) the leading integral in (23) is \(O_l((N+r)^{-l})\) for every fixed \(l\). In fact around the supporting point a cancellation of the imaginary phase gradient of \(p\cdot(x-y)\pm N\phi(x)\) at comparable frequencies requires the chosen frames. Thus on the support inside a sufficiently small uniform support chart the gradient has size at least \(c(N+r)\) outside \(\mathcal V^\pm\), also when the frequencies are not comparable. Integrate by parts in local tangential directions using the full complex exponent, whose derivative has this lower bound in suitable coordinate directions on a finite cover; one may use its imaginary gradient divided by its pairing with the full gradient. All higher phase derivatives are \(O_l(N+r)\). Away from the support chart there is exponential damping in \(r\) if \(r\ge c_1 N\), and for \(r<c_1 N\) with \(c_1\) small the \(N\)-phase dominates throughout the cutoff. This proves the asserted estimate.

Regardless of frame the same rapid bound for the leading integral holds for \(r\) outside a fixed interval \([c_2 N,C_2 N]\), by the same argument with \(c_2\) small and \(C_2\) large. Inside that interval the crude absolute bound is \(O(1)\), since \(N+r=O(r)\).

For a matching direction take the positive phase and
\[
                  p=-N g(y)+\sqrt N\,\eta,\qquad |\eta|\le c_3 ,
\]
in the tangent plane at \(y\) in the cutoff chart. The negative phase is negligible by integration by parts there. In tangent coordinates \(s\) write the height of the wall as \(-\mathrm{II}_y(s,s)/2+O(|s|^3)\) with positive definite \(\mathrm{II}_y\). Substitute \(s=\omega/\sqrt N\). After removing the unit factor \(e^{iN\phi(y)}\), the leading integral converges uniformly on compact parameter sets of this chart and bounded \(\eta\) to
\[
    |g(y)| q(y)a(y)
       \int_{\mathbb R^2}
        \exp\!\left(-\tfrac12 |g(y)|\mathrm{II}_y(\omega,\omega)
           +i\eta\cdot\omega+\tfrac i2 D_s^2\phi_y(0)[\omega,\omega]\right)
                     \,d\omega,                                       \tag{24}
\]
where \(\phi_y\) denotes restriction in these tangent coordinates. Indeed the factor from the two leading normal terms in (23) divided by \(N\) tends to \(2|g|\), with a factor \(1/2\) from the cosine. The strict supporting gap gives uniform Gaussian domination and the phase expansion gives the limit. The complex Gaussian integral at \(\eta=0\) is nonzero by positive definite real part, uniformly bounded away from zero on a fixed compact subpatch, hence also for sufficiently small \(c_3>0\). On an open subpatch where \(|a|\) is bounded below, the integral in \(dn\) of the squared conormal is positive by Cauchy uniqueness and the Gauss map. It has a uniform positive lower bound over the compact experiment set by continuity. Formula (24) therefore gives a uniform lower bound \(c_m N^{m+1/2}\) on the moment norm of the leading integral at order \(m\). The factor \(N^{1/2}\) is from the two-dimensional \(p\)-window of area proportional to \(N\). All estimates use genuine variations of the reference shape with each incident plane fixed.

### IV. Dominating the previous moments and taking limits

Fix \(m>\max(40,L_0+10)\) as large as necessary for a prescribed smooth neighborhood of the starting reference, and put \(t=N^{-m}\). Work first up to \(T=N^{1+\delta}\) in frequency with \(0<\delta<1/(4m)\). In the norm \(\|r^m\cdot\|_{L^2(dp\,dn)}\), the quadratic remainder (20) costs
\[
                 O_m(t^2 N^{L_0} T^{m+3})=o(1).
\]
The bounded-integrand error in (23) after multiplication by \(t\) costs \(O_m(t T^m)=O_m(N^{m\delta})=o(\sqrt N)\), and at order \(m-1\) it costs \(O_m(t T^{m-1})=o(1)\). The recentering term after multiplication by \(t\) costs \(O_m(tN)\). The fixed reference has bounded moments in each of these fixed orders uniformly over the experiments. Above \(T\) estimate (21) bounds the norm of the actual perturbed spectrum by \(C_{m,j}N^{j+1}T^{m+1-j}=o(1)\) by choosing \(j\) sufficiently large after fixing \(m,\delta\). The derivative family is not needed above this truncation.

It follows from (23)–(24) that \(M_m\ge c_m\sqrt N\) for large \(N\), whereas the norm at order \(m\) outside \(\mathcal V^\pm\) is \(o(\sqrt N)\). At order \(m-1\) and below the leading integral, after multiplication by \(t\), costs \(O_m(t N^m)=O_m(1)\) by the crude bound in the comparable band and rapid decay outside it. Thus all the lower \(M_j\) are uniformly bounded. In particular this prescribed \(m\) becomes a strict record and \(L_m\) exceeds any preassigned finite threshold for sufficiently large \(N\). The normalized measure assigns mass tending to one to \(\mathcal V^\pm\), uniformly for the compact set of experiments. The choice \(m\) can exceed any fixed required index. The normal perturbations tend to zero in each preassigned finite set of smooth seminorms by choosing \(m\) above their orders before letting \(N\) grow. Strict convexity and the original connectedness requirements persist.

Take a countable basis of the frame bundle and compact bands increasing to all positive frequencies. For each basis neighborhood, band, tolerance \(1/j\) with \(j\ge2\), lower bound \(j\) for the index and value of the record, impose existence of one fixed \(m>j\) working throughout the band and all directions with strict inequalities and normalized mass in \(\mathcal V^\pm\) greater than \(1-1/j\). Use \(r_0=2k+3\). This is an open dense requirement: density was proved above, and finite moments and the corresponding integrals on the fixed frame sets are continuous jointly in the smooth wall and experiment, by the fixed-order solution estimates and uniform rapid decrease using finitely many integrations by parts. Compactness makes strict inequalities uniform, and we take a union over indices. The positive-curvature support-function space is an open subset of \(C^\infty(S^2)\) under the condition of positive definite spherical Hessian plus the support times the metric, hence Baire. Intersect the countably many requirements. For any frame take neighborhoods shrinking to it and thresholds and bands increasing, extracting increasing indices as needed. The measures are invariant under \(v\mapsto-v\) by the two entries in \(D\); the resulting weak limits are exactly the stated antipodal pairs, uniformly on each fixed band. This proves the realization and completes the proof.

## Appendix Q. Real and complex polarization estimates

Numbering within each appendix is local. The notation \(H\) there denotes the reference \(A\). The tests concern individual real experiments, with no use of the realization proof to deduce the polarization estimates.

# The real wall and one complex contact select the same high-moment polarization

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix \(k>0,d\in S^2\), and suppose the reference \(H\) has strictly convex closure with strictly positive principal curvatures. No analytic regularity is assumed. Put \(U=(U_H,\overline{U_H})^t\), \(q=\partial_\nu U\) with the normal pointing out of the material. For \(n\in S^2\) let \(y(n)\) denote the unique supporting point, and use tangent-plane frequencies \(p\in n^\perp,\ r=|p|,\ \mu=\sqrt{r^2-k^2}\) at \(r\ge r_0>2k+2\). Form
\[
 C(n,p)=\int_{\partial H}q(x)e^{(\mu n+i p)\cdot(x-y(n))}\,dS_x,\qquad
 M_j^2=1+\int_{S^2}\int_{r\ge r_0}r^{2j}|C(n,p)|^2\,dp\,dn .
\]
These are the two evanescent spectra of the one given experiment. A frame is \((n,v)\), \(v\) any real unit tangent at the support point. Complete it by \(u=n\times v\), and in coordinates \(X,Y,z\) along \(n,v,u\) from the supporting point use \(a=X+iY,\ b=X-iY\).

Here an available complex contact means a point \(a=z=0,\ \Re b>0\) with the following properties. Continue the two actual fields together from the physical side, using \(\Re a,\Re b>0,\ z\) real and their local holomorphic germs. Take the smooth limits from that side. At the point the pair vanishes with \(R=\partial_b U\ne0\). For one constant linear component simple in \(b\), its nearby zero in \(b\) is common on the adjacent open side. Explicitly we require that on a fixed small parameter neighborhood this simple root persists and is common for \(\Re a>0,\ z\) real, also for all nearby real frames. This condition is local in the frame bundle; it makes no assertion from two point values alone. We do not require a second complex contact on the ruling.

Take \(\sigma=64,\ B=24\). Suppose
\[
               \sup_{m>B}\left(\frac{M_m}{((m-B)!)^\sigma}\right)^{1/(m-B)}
                      =\infty .                                        \tag{1}
\]
Along successive increasing records of this quotient with the displayed root, take any weak limit on the compact frame bundle of the positive matrix measures obtained by integrating
\[
                    M_m^{-2} r^{2m} C(n,p)C(n,p)^*\,dp\,dn              \tag{2}
\]
over radii, retaining \(v=p/r\). Their limiting trace has mass one. Almost everywhere for that trace measure the range of the matrix density is contained in the line of \(q(y(n))\) whenever \(q(y(n))\ne0\), and in the line of **each** available contact vector \(R\). In particular every frame where one available \(R\) and the real conormal vector are independent has a neighborhood of zero limiting measure. So does any frame where the real wall is analytic in a neighborhood of the support point.

Consequently if these two kinds of neighborhoods cover all frames, the entire regular part of the real wall (\(q\ne0\)) must be Gevrey of order 64. In fact the physical field has boundary derivative bounds of that order on the whole exterior collar. In particular for a nowhere critical wall with any failure of this Gevrey regularity, there is at least one nonanalytic supporting point and tangent direction where every available root, if present, has precisely the projective phase of the true conormal. This is a necessary condition for proposed common sheets of a rival. It is not a proof that such contacts cover the frame bundle, and does not decide the original conjecture.

## Proof

### 1. Norms and bookkeeping for the record sequence

Write \(d\gamma=dn\,dv\) for frame volume (circle measure on the fibers). The boundary is smooth and compact. The two scalar fields on the exterior equal the two opposite incident planes minus the outgoing and incoming single layers of the respective conormals. This follows from the Green representation, or extending the total by zero and using the distributional surface source and whole-space radiation uniqueness. The sign of both layers is the same. For all \(j\) the moments are finite: away from the supporting point the exponential decays uniformly on the complement of any fixed support chart. On that chart in tangent coordinates, differentiate the exponent in direction \(p/r\). Its imaginary part has derivative \(r\), and every positive-order derivative of the exponent is \(O_l(r)\) at fixed order \(l\). Arbitrarily many integrations by parts give rapid decay uniformly in frames, also after fixed frequency differentiations.

On a record \(m\) tending to infinity write \(H_*= (M_m/((m-B)!)^\sigma)^{1/(m-B)}\ge1\), and
\[
 w_j=H_*^{(j-B)_+}\big((j-B)_+!\big)^\sigma .
\]
Then \(w_m=M_m\), \(M_j\le Cw_j\) for \(0\le j\le m\), with only finitely many fixed low orders needing \(C\). Notation for real noninteger moments uses the same defining integral; in particular \(M_{m-1/2}\le\sqrt{M_m M_{m-1}}\). Constants below are independent of the records. Terms bounded by \(C^{j+1}(j!)^s\) at any fixed \(s<\sigma\) are bounded by a constant times \(w_j\), and are negligible compared with \(w_m\) even multiplied by fixed powers of \(m\) at order \(m\).

We specify a useful product estimate. For \(0\le d\le1\) integral put \(A_j=(1+j)^6 w_{j+d}/j!\) for \(j\ge1\) and \(B_l=(1+l)^6 w_{l+10}/l!\). For any fixed \(K\), the sum
\[
      \sum_{1\le l\le j/2} K B_l A_{j-l}
                      \le C_K j^{1-\sigma} A_j.                       \tag{3}
\]
Indeed the powers of \(H_*\) in each ratio are at most one, and the corresponding unpowered factorial ratio is bounded by \(C/\binom jl\). For the latter, \((j-B+d)!/(j-l-B+d)!\) is comparable from below to \(j!/(j-l)!\) since \(j-l\ge j/2\), with truncations at zero costing only fixed constants, and \((l+10-B)_+!\le l!\). Thus the sum is bounded relative to \(A_j\) by \(C_K\sum(1+l)^6\binom jl^{1-\sigma}\), of order \(j^{1-\sigma}\) by separating \(l=1\) and using \(\binom j2\) for the rest. Exactly the same estimate holds with \(A_j\) only defined through \(j=m-1\) for \(d=1\). No value \(M_j\) beyond the record is used.

For ordered products of positive indices with sum \(j\), put a largest index first and use \(A\) there and \(B_l\) on each other index, allowing fixed geometric factors \(K^{\#\text{indices}}\). Their sum is \(O(A_j)\), and for at least two indices it is \(O(j^{1-\sigma}A_j)\). Moving the largest to the front by a cyclic shift costs at most the number of factors, absorbed geometrically. Each subsequent index is no larger than the preceding sum. Thus the upper bound generated by starting with \(K A_j\) and recursively adding \(K\sum_{l\le j/2} B_l\) times the preceding bound at \(j-l\) has the asserted estimates by (3), induction for large \(j\), and fixed finite starting orders. Finally at total \(j=m\) with \(d=1\), if there are at least two indices, one may bound the sum by \(C B_1 A_{m-1}\), using the formal weights also at \(m+1\) solely for comparison. Indeed separate \(l=1\) in the final recursion; for \(2\le l\le m/2\), \(B_l A_{m-l}/A_{m-1}\le C(1+l)^6\binom{m-1}{l-1}^{1-\sigma}\) times at most a fixed polynomial in \(l\) by the same comparison with \(l-1\). Here \((l+10-B)_+!\le(l-1)!\). This last version uses no \(H_*\) loss.

### 2. Tangent planes measure the energy of real directional derivatives

Denote differentiation along a real unit vector \(e\) by \(D_e\), with the vector held fixed. For a fixed sufficiently small exterior collar \(\mathcal C\), we have for \(1\le j\le m+1\)
\[
 \|D_e^j U\|_{L^2(\mathcal C\times S^2_e)}\le C w_{j-1}.              \tag{4}
\]
Here and below integration over \(e\) is included in such a norm. We need also the reverse comparison at order \(m+1\). On the tangent plane at \(y(n)\), the high-frequency part of \(D_e^j U\) has tangential Fourier representation, with inverse convention using \(e^{-ip\cdot t}\),
\[
 -\frac{1}{(2\pi)^2}\int e^{-ip\cdot t}
     (-\mu n\cdot e-i p\cdot e)^j\,\frac{\chi(r) C(n,p)}{2\mu}\,dp . \tag{5}
\]
Take a fixed smooth Gevrey-2 high cutoff \(\chi=1\) on \(r\ge r_0\), supported above \(k+1\). Such cutoffs follow, for instance, by integrating and rescaling the bump \(\exp(-1/x-1/(1-x))\) on \((0,1)\) extended by zero (Cauchy disks of radius a small constant times endpoint distance give the derivative bounds). Formula (5) is the two-dimensional Fourier transform of the layer in the open supporting half-space and its smooth limit: the normal ODE for the free kernel gives \(e^{-\mu |X|}/(2\mu)\) for evanescent waves, from the decaying solutions with unit derivative jump in magnitude. Below threshold use the outgoing or incoming continuation of the square root, by first giving the wave number a small imaginary part of the appropriate sign and taking limits. The singularity at \(r=k\) is integrable. The bounded-frequency portion and the incident terms are \(O(C^{j+1})\) on bounded sets. For the high portion note
\[
 |\mu n\cdot e+i p\cdot e|\le r,\qquad
 \int_{S^2}|\mu n\cdot e+i p\cdot e|^{2j}\,de
                       \ge c r^{2j}/\sqrt j\quad(r\ge j+r_0).
\]
For the second bound integrate over \(|u\cdot e|\le 1/(2\sqrt j)\), using \(\mu^2=r^2-k^2\).

Tangent plane integration in \(n,t\) has density
\[
                 \int_{S^2}\delta(n\cdot x-h(n))\,dn ,
            \qquad h(n)=n\cdot y(n),
\]
in space. In a small open exterior collar this is bounded above and below by positive constants. Indeed for \(x=y(n_0)+s n_0\), \(s>0\) small, all zeros are near \(n_0\) by strict convexity, with \(|n-n_0|=O(\sqrt{s})\). The function has its maximum \(s\) there and uniformly negative definite Hessian, since the inverse Gauss map derivative is positive definite on the tangent plane. In polar coordinates at that maximum each ray has a single near zero of radial derivative comparable in magnitude to its distance from the center. The planar radial Jacobian cancels this magnitude. This proves the density statement by coarea, with the surface itself negligible. It gives (4) by (5) and Plancherel.

We detail the reverse use to avoid an estimate on infinite planes for the incident wave. The \(L^2\) norm of (5) outside a fixed large ball is bounded by \(C^{j+1}(j!)^4\) uniformly in \(n,e\). To see this insert the wall integral before taking the inverse transform. For one source the frequency factor apart from its tangential oscillation is
\[
   \frac{\chi(r)}{2\mu}(-\mu n\cdot e-i p\cdot e)^j
                     \exp(-\mu\, n\cdot(y(n)-x_{\rm source})).
\]
On complex disks of radius \(c r\) about each real high frequency the uncut factors have bound \(C^{j+1} r^{j-1}\), since \(\Re\mu>0\). Taking \(j+3\) derivatives by Cauchy, with the cutoff differentiated only on its fixed transition region, bounds their \(L^1\) norm by \(C^{j+1}(j!)^4\). Integration by parts along the tangential displacement now gives the bound with additional decay of order \(j+3\) in that distance. This argument is valid distributionally before restricting off the source projection, or by a high cutoff sent to infinity after differentiation. On bounded plane portions outside the collar the full derivatives are \(O(C^{j+1}j!)\) by interior analyticity, so the same bound holds for the high portion there after increasing constants. The same observation applies if \(n\) ranges over a compact set of supports with local real analytic continuation of the physical field, using compactness and uniqueness of the tangencies.

It follows at record order that any smooth bounded row \(P(n)\) on the support sphere satisfies
\[
 \left(\int r^{2m}|P(n)C(n,p)|^2\,dp\,dn\right)^{1/2}
 \le C m^{1/4}\left(\|P(n)D_e^{m+1}U\|_{\text{planes in }\mathcal C}
                          + C_1^{m+1}((m+1)!)^4\right).              \tag{6}
\]
The norm uses \(dn\,dt\,de\); integrals of the spectra in moment estimates always start at \(r_0\). Frequencies below \(m+1+r_0\) contribute at most \(C^{m+1}m!\) by \(M_0\). In this plane norm one may replace \(P(n)\) by \(P(n_x)\), at the normal of the nearest wall point, at a cost of at most
\[
                       C \sqrt{w_m w_{m-1}} .                         \tag{7}
\]
In fact the difference is \(O(\sqrt s)\). We have \(\|s D_e^{m+1}U\|_2\le C w_{m-1}\) on this collar. Apply the interior weighted energy inequality to \(D_e^m U\) with cutoff \(s\) times a fixed smooth outer cutoff equal to one on the collar, using (4) on a slightly larger collar. This follows by integrating its Helmholtz equation against the conjugate times the squared cutoff and absorbing the cross term. The cutoff vanishes on the wall. Cauchy–Schwarz with (4) proves (7).

### 3. Polarization at the real wall

Work on a wall chart where a scalar component \(U_1\) in a fixed basis has nonzero conormal. Let \(P\) be any smooth row supported inside that chart with \(P q=0\) there. Use the same row evaluated at the closest point on the collar, and a radial cutoff further away. We prove
\[
                 \|P\nabla D_e^m U\|_{L^2(dx\,de)}=o(m^{-1}M_m).     \tag{8}
\]
This only concerns a fixed chart, with all constants allowed to depend on it. We keep the angular variable because estimates of all Cartesian tensors by their largest component could cost an exponential factor in the order.

Here are elementary polynomial facts used in the proof. A homogeneous degree \(j\) polynomial restricted to the sphere has degrees \(j,j-2,\ldots\) in spherical harmonics. Its angular supremum is bounded by \(C(j+1)\) times its \(L^2\) norm by the addition formula, and its angular gradient in \(L^2\) by \(C(j+1)\) times that norm. Its ambient polynomial gradient on the sphere has the same \(L^2\) bound by homogeneity. In particular \(\|\nabla_x D_e^j U\|_2\le C\|D_e^{j+1} U\|_2\), by differentiating in the polynomial variable at degree \(j+1\) and dividing by \(j+1\). This repeats for any fixed number of extra derivatives. Mixed real derivatives with \(l\) copies of a unit normal and \(j-l\) of a perpendicular unit vector have bound \(C^{1+l}\sup_e|D_e^j U|\). Indeed the homogeneous polynomial at \(e+t\nu\) has the desired coefficient times \(\binom jl\). On \(|t|\le 1/4\), writing it as \((1+t^2)^{j/2}\) times the trigonometric polynomial evaluated at \(\arctan t\) gives a bound \(\exp(Cj|t|)\) times the real supremum by the Laurent polynomial maximum principle. Cauchy's formula at radius \(l/(4j)\) and \(\binom jl\ge(j/l)^l\) give the assertion. These bounds also apply to the corresponding spatial derivatives before evaluation in a smooth moving frame. Differentiating that frame once costs at most another factor \(C(j+1)\), by the product rule with at most one direction changed (or differentiate the rotation of the polynomial).

For a homogeneous polynomial \(R_j\) denote by \(R_j^{\rm ev}\) its even part under reflection of \(e\) across the tangent plane, in a fixed orthonormal frame with last axis \(\nu\). It can be reconstructed linearly from its equatorial values and the polynomial Laplacian \(\Delta_e R_j\). Indeed the lower harmonics are obtained by dividing the coefficients of \(\Delta_e R_j\) by \(j(j+1)-l(l+1)\) at degrees \(l\le j-2\). Subtract their trace on the equator. The remaining even degree-\(j\) harmonic is determined by its equator Fourier coefficients with \(|l|\le j,\ j-l\) even. The inverse has norm bounded by an absolute constant from circle to sphere in \(L^2\). To check, for the normalized spherical harmonic of azimuthal index \(l\) the squared absolute value at the equator in this parity is
\[
 \frac{2j+1}{4\pi}\,
     \frac{\binom{2a}a\binom{2b}b}{4^{a+b}},\qquad
        a=(j+|l|)/2,\quad b=(j-|l|)/2 ,
\]
by the associated Legendre formula at zero. It is bounded below since \(\binom{2a}a4^{-a}\ge c/\sqrt{1+a}\). Odd harmonics vanish on the equator. Thus the reconstruction in a fixed frame costs at most \(C(j+1)^2\) in the sum of the two input norms by the angular supremum bound. It also makes sense projecting arbitrary input onto the indicated modes. One spatial derivative in moving coordinates costs at most another \(C(j+1)\) from rotations, apart from derivatives of the data.

We apply this to \(R_j=P D_e^j U\) on the real wall, for \(j=m,m+1\). The Laplacian data there have the immediate extension
\[
                  -k^2 j(j-1) P D_e^{j-2} U .
\]
For equator data take a real tangent unit \(t\). At a wall point \(x\) write the curve of the wall in the normal section as \(x+s t+h(s)\nu\), with \(h(0)=h'(0)=0\). At this point write \(q_1=\partial_\nu U_1\). All series here are formal Taylor series, with each order using just finite jets. Set
\[
 L(s,z)=-\frac1{q_1}\sum_{r\ge2}\frac{D_{st+z\nu}^{r}U_1(x)}{r!},
 \qquad V(s,z)=P(x)U(x+s t+z\nu).
\]
The wall equations give \(h=L(s,h)\) and \(V(s,h)=0\). Lagrange inversion therefore gives
\[
 P D_t^j U=-j!\sum_{h_0\ge1}\frac1{h_0}
                 [s^j z^{h_0-1}]\big(V_z(s,z)L(s,z)^{h_0}\big).       \tag{9}
\]
For example this follows by solving \(h=\lambda L(s,h)\), expanding in \(\lambda\) by the ordinary formal Lagrange formula and setting \(\lambda=1\) degree by degree. The constant term of \(V_z\) is zero because \(Pq=0\). Extend the right side to the collar by using exactly the same jets of orders at least two there, with \(q_1\) and frame pulled from the foot point. Omit the zero term of \(V_z\) in this extension. All expressions can be supported in the chart by the row \(P\) and smooth cutoffs equal to one where required.

We give explicit bounds for (9). Each product has \(h_0+1\ge2\) factors of orders \(r_i=l_i+1\), \(l_i\ge1\), \(\sum l_i=j-1\). The sum of normal counts is \(h_0\) including the derivative in \(V_z\). Expansion, including the mixed derivative bounds above, costs at most
\[
            j!\,C^{h_0+1}(1+j)^{h_0-1}\prod_i(1+l_i)/l_i!
\]
apart from the sizes of the pure directional derivatives. Indeed the \(z\)-counts can be distributed in at most \(4^{h_0+1}\) ways. Charge one factor \(1+j\) per assigned \(z\) in the \(h_0-1\) extra normal counts. For \(V_z\) the differentiation contributes \(r_i/r_i!=1/l_i!\), and for the other factors \(1/r_i!\le1/l_i!\). This avoids a constant to the power of the largest derivative order.

For \(j=m\), take a largest factor in \(H^1\) on the collar, placing the others and their first derivatives in \(L^\infty\). By (4), the angular estimates and the fixed Sobolev embedding \(H^2\subset L^\infty\) in three dimensions, the first costs at most \(C(1+l_i)^3 w_{l_i+1}\), the others \(C(1+l_i)^3 w_{l_i+3}\). In detail for order \(r_i\), up to three spatial differentiations in fixed directions use (4) through \(w_{r_i+2}\); angular supremum can be taken before the Sobolev estimate by the polynomial bound or after using Hilbert-valued Sobolev embedding. For \(j=m+1\) take the largest factor instead in \(L^2\) on the boundary using its \(H^1\) norm from the volume, so the same \(w_{l_i+1}\) is sufficient. All remaining indices satisfy \(l_i\le(j-1)/2\). Differentiation of the smooth low coefficients and the choice of differentiated factors cost at most a fixed geometric factor in the number of factors.

Here is a precise way to absorb the extra \(j\) powers in this use of (3). In a term with \(h_0\) added indices, start with the largest \(l_*\) and add those indices successively. This works in every ordering with the largest first. At the \(a\)-th partial sum \(N\) we have \(N\ge l_*\) and \(N\ge a\), hence \(N^2\ge a l_*\). Since \((h_0+1)l_*\ge j-1\), the product of \(N^2\) over these steps is at least \((c j)^{h_0}\). This absorbs \((1+j)^{h_0-1}\) in every ordering at geometric cost by multiplying each recursion step of (3) by \(N^2\). Its relative bound is now \(C N^{3-\sigma}\), still summably small at high orders. The last-step estimate at \(j-1=m\) costs an extra \(m^2\). This proves, including the factorial \(j!\), that the extended equator data for \(j=m\) have \(H^1\) norm at most \(C m^{10-\sigma} w_m\), and those for \(j=m+1\) have boundary \(L^2\) norm at most \(C m^{10} w_m\): in the first case use \(m! A_{m-1}\,m^{3-\sigma}\), in the second \((m+1)! m^2 B_1 A_{m-1}\) with \(d=1\). These are angular \(L^2\) estimates, obtained even by taking the pointwise angular supremum in the product bounds.

Apply the even reconstruction, using the Laplacian data bounded from (4) and the same trace estimate. We obtain an extension \(E_m\) of \(R_m^{\rm ev}\) with
\[
       \|E_m\|_{H^1_x L^2_e}\le C m^{16-\sigma} w_m,\qquad
       \|R_{m+1}^{\rm ev}\|_{L^2(\partial H\times S^2)}
                                     \le C m^{16} w_m .              \tag{10}
\]
For the first Laplacian term \(w_{m-2}\) suffices with the displayed powers, and for the second \(w_{m-1}\) suffices. The extended even part may use projection of the extended equator expression onto the permitted Fourier modes off the wall. Nothing requires that expression to equal the physical equator away from the wall.

Integrate the Helmholtz equation for \(D_e^m U\) by parts with matrix weight \(P^*P\), also integrating over \(e\). The interior error terms besides the energy in (8) are bounded by \(C w_{m-1}(w_m+w_{m-1})\) by (4). In the boundary pairing between \(R_m\) and \(P\partial_\nu D_e^m U\), even and odd parts pair separately. The even term is bounded by \(C\|E_m\|_{H^1_x L^2_e}w_m\), using the volume Green identity with \(P^*E_m\) as test function supported in the outer collar. The odd part of the second factor equals
\[
                  (m+1)^{-1}\nu\cdot\partial_e R_{m+1}^{\rm ev},
\]
so its norm is bounded by the second estimate of (10). The first factor has trace norm at most \(C\sqrt{w_{m-1}w_m}\) by the multiplicative trace inequality, obtained by integrating its squared modulus on normal intervals with a cutoff. Thus the squared energy is at most \(C(m^{16-\sigma}+m^{16-\sigma/2})w_m^2\). This proves (8). Taking the collar narrower if needed, (6)–(8) imply
\[
                 \|r^m P(n) C(n,p)\|_{L^2(dp\,dn)}=o(M_m).            \tag{11}
\]
All such local rows are allowed, so (11) gives the real-wall line assertion in every noncritical chart.

### 4. A single available root gives a second linear constraint

We give the full spectral argument. It uses continuous, recentered tangential frequencies, with the frame chosen anew at the output. We first collect two estimates on the spectra. In the following estimates one can insert a fixed high cutoff above \(r_0\); changes on fixed bounded frequency sets contribute only geometric bounds in the order. For any integer \(j\ge0\) with the indicated moments available,
\[
 \begin{split}
 \sup r^j |C(n,p)| &\le C\big(M_{j+2}+C_0^{j+1}j!\big),\\
 \|r^m\nabla_p C\|_{L^2(dp\,dn)}
                     &\le C\big(M_{m-1/2}+C_0^{m+1}(m!)^2\big).
 \end{split}                                                        \tag{12}
\]
To see this set \(\zeta=\mu n+ip\) on the complex quadric \(\zeta^2=-k^2\). It has real dimension four. At a point of radius \(r\) use orthonormal complex tangent coordinates and the holomorphic implicit graph for the quadric in a ball of radius \(c r\), with uniformly bounded first derivatives by scaling (the gradient has size comparable with \(r\)). The induced Euclidean volume is comparable with \(r^2\,dp\,dn\). Indeed at fixed \(r\) the frame is scaled in all three rotation directions by factors comparable to \(r\) since the real and imaginary vectors are perpendicular and both comparable in length to \(r\); radial motion is perpendicular and of comparable length to the radius increment. In these coordinates the spectrum with the center \(y(n)\) **held fixed** is holomorphic. On balls of size \(D\le c\sqrt r\), its modulus differs from the modulus of the recentered spectrum by a factor between 1 and \(\exp(C D^2/r)\). This follows from the quadratic support gap \(n'\cdot(y(n')-y(n))=O(|n'-n|^2)\) and \(|n'-n|\le C D/r\). For a \(p\) derivative at fixed \(n\) the center is fixed as required. Use holomorphic mean-value and derivative bounds on such balls. With fixed unit size the pointwise estimate loses at most a factor \(C r\) from the volume comparison; \(r^j\) changes by a bounded factor for \(r\ge C(j+1)\). Below this threshold the real bound suffices. For the derivative squared take size \(c\sqrt r\), costing \(C/r\) times the average of \(|C|^2\). On \(r\ge C(m+1)^2\) the weight \(r^{2m}\) changes by a bounded factor on these balls. Integrating the averages costs a fixed constant by Fubini: any ball covering a point has comparable radius to the prescribed ball there, its center is in a fixed enlargement, and both the volume densities and ball volumes are comparable. Below this threshold use the elementary bounded derivative from the surface formula, giving a term bounded by \(C_0^{m+1}(m!)^2\). This proves (12).

Fix a frame with an available contact. In a constant invertible basis choose the first component simple, and take a fixed small positively oriented circle \(\gamma\) in the open right \(b\)-plane around the root. Shrink the frame patch. The first component on the circle stays bounded away from zero and has just one simple zero inside, and on \(a=it,\ z\) real in a small rectangle about zero we have
\[
                  \frac{1}{2\pi i}\int_\gamma U_2/U_1\,db=0 .         \tag{13}
\]
Indeed this holds on the adjacent open side by the common-root assumption and passes to the smooth limits. We use this basis for both \(U,C\) on the patch.

On this rectangle the two fields are, modulo uniformly analytic functions in \(t,z\), the Fourier integrals of
\[
 D(\lambda,\xi;b)=-\frac{\chi_1(\lambda,\xi)}{8\pi^2\lambda}
       e^{-b\theta} C(n,p'),\quad
 \theta=(\xi^2-k^2)/(4\lambda),\qquad
 p'=(\lambda-\theta)v-\xi u,                                         \tag{14}
\]
with synthesis \(e^{-i\lambda t+i\xi z}\,d\lambda\,d\xi\). Take a smooth cutoff zero below a large fixed positive \(\lambda\) and outside \(|\xi|\le c_0\lambda\), one for larger \(\lambda\) and \(|\xi|\le c_0\lambda/2\), with \(c_0>0\) small, and first derivatives \(O(1/\lambda)\). To check the integral, for a source put \(A=a-a_x,\ B'=b-b_x,\ Z=z-z_x,\ Q=AB'+Z^2\). For \(\Re A,\Re B'>0\) and \(Z\) real,
\[
 \frac1{8\pi^2}\int_{\lambda_0}^\infty \int_{\mathbb R}
 e^{-\lambda A-B'(\xi^2-k^2)/(4\lambda)+i\xi Z}\,\frac{d\xi\,d\lambda}{\lambda}
                =\frac{\cos(k\sqrt Q)}{4\pi\sqrt Q}+\mathcal H .
\]
Here \(\mathcal H\) is holomorphic in \(A,Z\) and \(\Re B'>0\). Integrate the Gaussian first to obtain \(\sqrt\pi/(4\pi^2\sqrt{B'})\) times the integral of \(\lambda^{-1/2}\exp(-\lambda Q/B'+k^2B'/(4\lambda))\). On expanding the second exponential the order \(j\) integral with \(s=Q/B'\) is
\[
        \Gamma(1/2-j)s^{j-1/2}
          -\sum_{l\ge0}\frac{(-s)^l\lambda_0^{l+1/2-j}}{l!(l+1/2-j)} .
\]
This follows by integration by parts from the Gaussian formula at \(j=0\). The double remainder series converges normally by the half-integer denominators, and \(\Gamma(1/2-j)=(-4)^j j!\sqrt\pi/(2j)!\) gives the cosine. The branch is \(\sqrt{B'}\sqrt{Q/B'}\) using the right half-plane roots, agreeing at the physical real end. The sine divided by the radius is entire in \(Q\). The source factor after integration over the wall gives the spectrum in (14) since \(\lambda+\theta=\sqrt{|p'|^2-k^2}\) for large \(\lambda\). Terms removed outside the cone are uniformly analytic by the real Gaussian bound \(\exp(-c\xi^2/\lambda)\) there. The rapid decrease established in Section 1 gives all smooth limits and differentiations, including in \(b\) on compact subsets of its half-plane.

We use the following direct consequences. For \(0\le j\le m\), let \(D_j=\lambda^j D\), extended by zero. Uniformly for each real \(\xi\) and \(b\in\gamma\), in the measure \(d\lambda\,d\gamma_{\rm fr}\) where \(d\gamma_{\rm fr}\) denotes frame volume, we have
\[
 \begin{split}
        \|(1+|\lambda|)^{3/2}D_j\|_2 &\le C w_j,\\
        \|(1+|\lambda|)^{3/2}\nabla_{\lambda,\xi}D_m\|_2
                        &\le C\big(\sqrt{w_{m-1}w_m}+m w_{m-1}
                                         +C_0^{m+1}(m!)^2\big).
 \end{split}                                                        \tag{15}
\]
Indeed \(|p'|^2=(\lambda+\theta)^2+k^2\ge\lambda^2\) by expansion. At fixed \(\xi\) on the cone, \(\lambda\mapsto |p'|\) has derivative bounded above and below by positive constants, and \(v\mapsto p'/|p'|\) is just a circle rotation depending on \(\lambda,\xi\). The derivatives of \(p'\) are bounded, and the multipliers outside \(C\) after factoring out \(\lambda^{j-1}\) are bounded. In the differentiated case their derivatives apart from the power are \(O(\lambda^{-1/2})\) by the Gaussian. Now use (12) and \(M_{m-1/2}\le\sqrt{M_m M_{m-1}}\). In particular the second bound is \(o(M_m)\). Also, for \(l\le m/2\), on the real rectangle
\[
       \|\partial_t^l U\|_{C^6(t,z)}\le C w_{l+10}.                  \tag{16}
\]
This uses (12) for the supremum in (14) with exponent \(l+8\), since the six derivatives cost at most \(C\lambda^6\), the cone has width \(O(\lambda)\), and the integrable remaining power is \(\lambda^{-2}\). The analytic remainder has the required bound.

For a compactly supported \(C^6\) coefficient \(G(t,z)\) in the rectangle, allowed to vary with frame and \(b\), its Fourier transform in these two variables is bounded by \(C\|G\|_{C^6}(1+|\tau|+|\eta|)^{-6}\). We use the convention that inversion has no constant. Convolution evaluated at \((L,0)\), \(L\) large and positive, now gives
\[
 \|L^{3/2}\widehat{G\,\partial_t^j U}(L,0)\|_{L^2(dL\,d\gamma_{\rm fr})}
                      \le C \sup\|G\|_{C^6} w_j,\quad j\le m ,          \tag{17}
\]
where the frame norm is restricted to the patch. Indeed use Minkowski with (15) at \(\lambda=L-\tau,\xi=-\eta\) and \(L^{3/2}\le(1+|\lambda|)^{3/2}(1+|\tau|)^{3/2}\). The analytic remainder is bounded by integration by parts six times with cost \(C^{j+1}(j+6)!\). Moreover for \(j=m\) we can replace the transformed expression by
\[
                  (-i)^m G(0,0)\,D_m(L,0;b)                            \tag{18}
\]
with weighted error \(o(M_m)\) for uniformly bounded \(C^6\) coefficients. Use the segment from \((L,0)\) to \((L-\tau,-\eta)\) and the derivative estimate in (15) at each point. The additional cost \((|\tau|+|\eta|)\) is integrable with the same shift weights and Fourier bound. This extraction does not require a Fourier decay assumption on the coefficient beyond those six derivatives.

Differentiate (13) \(m\) times in \(t\), multiply by a fixed smooth cutoff supported inside the rectangle and equal to one near the origin, and Fourier transform at \((L,0)\). In the differentiated quotient the principal term is the linear row
\[
                        (-U_2/U_1^2,\ 1/U_1)\,\partial_t^m U .
\]
All other terms have at least two factors of positive derivative orders \(l_i\) summing to \(m\). More explicitly expand the quotient at \(U(t,z;b)\) in the increments \(U(t+s,z;b)-U(t,z;b)\) and extract \(m![s^m]\). The coefficients, including the cutoff, have \(C^6\) norms bounded by a geometric constant to the number of factors because the denominator is uniformly separated from zero on the circle. Apply (17) to a largest factor, with the others in the coefficient estimated by (16). The \(C^6\) product norm costs at most another geometric factor. By (3) with \(d=0\), the total weighted norm of these multiple terms is at most \(C m^{7-\sigma}w_m\), including \(m!\). Thus only the principal term remains up to \(o(M_m)\).

Use (18) for that term and integrate over \(b\) on the circle. The output frequency is
\(p'=(L+k^2/(4L))v\). The row acting on this spectrum, ignoring a fixed scalar and the common power \(L^{m-1}\), is
\[
 \frac1{2\pi i}\int_\gamma
  e^{b k^2/(4L)}\left(-\frac{U_2(0,0;b)}{U_1(0,0;b)^2},
                            \frac1{U_1(0,0;b)}\right)\,db .
\]
Here \(0,0\) refer to \(t,z\). Omitting the exponential costs \(O(1/L)\) in the row and hence \(o(M_m)\) in the weighted estimate by the moment of order \(m-1\). By the residue theorem the remaining row is
\[
                   \ell(n,v)=\frac{1}{R_1}\left(-\frac{R_2}{R_1},1\right).
\]
It kills precisely the common root's projective direction in this component basis. We obtain
\[
               \int_{\rm patch}\int_{r_0}^\infty
                         r^{2m+1} |\ell(n,v)C(n,rv)|^2\,dr\,d\gamma_{\rm fr}
                                     =o(M_m^2).                       \tag{19}
\]
Indeed for \(L\ge m+r_0\) the powers of \(r=L+k^2/(4L)\) and \(L\) differ by bounded factors, and the derivative of the substitution is bounded away from zero. The smaller frequencies have contribution bounded in norm by \(C^{m+1}m!\). Changing the field basis back gives the same annihilator conclusion. No small separation scale between two different roots has been used.

### 5. The limiting measures and regularity consequence

The trace masses in (2) tend to one by definition of \(M_m\). On the compact frame bundle extract weak limits entrywise. They are positive matrix measures with positive semidefinite matrix densities of trace one with respect to their trace measures. Equations (11) and (19), tested on compactly supported subpatches, give the asserted line constraints by positivity and continuity of the testing rows. Even for an arbitrary collection of available roots the assertion follows using countably many local charts in the frame and complex root variables: each simple root has a neighborhood in that product where it is the unique such root for its chosen scalar component, and second countability gives a countable subcover. Analytic wall neighborhoods contribute zero by the plane estimate of Section 2 and analytic Dirichlet regularity. If the indicated alternatives cover the bundle, the nonzero limiting mass is impossible, so (1) fails.

In that case \(M_j\le C^{j+1}(j!)^{64}\) at all orders. The plane argument (4) and the fixed spatial Sobolev estimates of Section 3 give the same type of bounds on the closed exterior collar for pure directional derivatives, since shifts by finitely many orders and polynomial factors are absorbed in the geometric constant. Polarization of symmetric multilinear forms costs at most \(j^j/j!\le e^j\), so these are full Cartesian Gevrey bounds. At nonzero conormal the implicit wall graph has the same Gevrey order, using its one-sided jets. For clarity this last statement requires no two-sided extension theorem. At each point in a smaller graph chart use a real component with fixed transverse derivative bounded away from zero. Differentiate its zero trace formally, solve for the transverse displacement in the formal implicit equation, and majorize the Taylor coefficients of order \(j\) after division by \((j!)^{63}\). This reduces to the ordinary analytic implicit majorant with geometric coefficients: for a composition of order \(l\) with positive input degrees \(j_i\) summing to \(j\), \(l!\prod j_i!\le j!\), by the multinomial count or maximizing the product at \(j-l+1,1,\dots,1\). The linear transverse term is moved to the left before the recursion. Summing absolute coefficients in the two tangential variables only changes geometric constants. The convergent scalar implicit majorant therefore bounds the normalized coefficients geometrically, uniformly in the chart. This proves the claimed regularity.



## Appendix R. Compact radial slices and metric separation

# Compact radial slices force an open family of positive support contacts

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Take arbitrary \(k>0,d\in S^2\) and a smooth strictly convex reference \(A\) with positive principal curvatures. Write \(Y=(U_A,\overline{U_A})^t\), \(q_A=\partial_\nu U_A\). In the own exterior of \(A\), suppose the physical total vanishes on even one relatively open smooth real surface patch. Then for a nonempty open set of frames \((n,v)\) (unit support normal and real tangent unit direction), at the unique supporting point \(y=y(n)\), the complex ruling
\[
                     Z=y+\lambda(n+iv)
\]
carries, with \(\Re\lambda>0\), a regular simple common root of the two fields. It belongs to a common zero hypersurface arriving from the physical side. More precisely, using the coordinates \(a=X+iY_0,\ b=X-iY_0,\ z\) in axes \(n,v,u=n\times v\) centered at \(y\), this root has \(a=z=0,\ b=2\lambda\). From \(\Re a,\Re b>0,\ z\) real the two fields are smooth up to the root, with
\[
     \partial_b Y_1\ne0,\qquad \partial_b Y_2\ne0,\qquad
     \left|\frac{\partial_b Y_2}{\partial_b Y_1}\right|\ne1,\qquad
     q_A(y)\ne0 .                                                     \tag{1}
\]
The nearby simple first-component root in \(b\) is common on the adjacent open side, in particular for all small \(\Re a>0,\ |\Im a|,|z|\) with \(z\) real, uniformly on a smaller open frame patch. The component ratio in (1) is then different from \(\bar q_A/q_A\). The frame set can be chosen with a uniform strict modulus gap. The assertion concerns the prescribed branches, with no arbitrary reversal of a fundamental solution sign.

Thus every original rival whose open material is not contained in \(A\) requires such an open family. This applies also to overlapping obstacles and does not assume axial symmetry or that the open zero patch lies beyond a ball containing \(A\). No general uniqueness is claimed.

## Proof

### 1. The filled characteristic disk

For \(Z=X_0+iV\), \(X_0,V\in\mathbb R^3\), let
\[
  D(Z)=\{X_0+h:h\cdot V=0,\ |h|\le |V|\}
\]
(a singleton at \(V=0\)). Use the open domain \(\mathcal O\) where \(D(Z)\cap\bar A=\varnothing\), which contains the real exterior. Equivalently some \(n\) strictly separates the disk:
\[
        n\cdot X_0>h_A(n)+|\operatorname{proj}_{n^\perp}V|,
        \qquad h_A(n)=\max_{\bar A}n\cdot x .
\]
This follows from convex separation. Write \(\mathcal O_n\) for that open tube. The holomorphic physical continuations on this whole domain are the two opposite planes minus the outgoing and incoming single layers of the corresponding conormals on \(\partial A\), with the principal square root of \(Q_x=(Z-x)^2\) (bilinear square). Indeed \(Q_x\) belongs to the cut \((-\infty,0]\) exactly for \(x\in D(Z)\). The formula is Green representation on the real fluid and gives one consistent branch; the domain retracts to the real exterior by scaling down \(V\).

We detail smoothness facts used below. At any real supporting point, all field derivatives at \(Z\to y\) from \(\mathcal O\) tend to their ordinary one-sided real jets. To see this choose a separating normal \(n'\) for each such \(Z\); \(n'\to\nu(y)\) by uniqueness. For each fixed support use \(X\) along \(n'\) and \(t\) the tangential coordinates, with the origin at the corresponding support. In the real half-space \(X>0\) the high tangential Fourier part of either layer is
\[
 \frac1{(2\pi)^2}\int_{|p|>2k+1} e^{-\mu X-i p\cdot t}
       \frac{C_\pm(n',p)}{2\mu}\,dp,\qquad
 \mu=\sqrt{|p|^2-k^2},
\]
\[
 C_\pm(n',p)=\int_{\partial A} q_\pm(x)\,
          e^{\mu X_x+i p\cdot t_x}\,dS_x,\quad
              q_+=q_A,\quad q_-=\bar q_A .
\]
Here the real half-space transform follows by solving the one-dimensional normal ODE of the free Green function with decaying exponential and unit jump in magnitude. The bounded-frequency terms are analytic, using the outgoing or incoming square root at \(|p|<k\), obtained by the corresponding small imaginary part and limit, with an integrable singularity at the threshold. The spectra decrease faster than any power uniformly in support normals, by a uniform strict support gap outside a small graph and integration by parts inside the graph in the direction \(p/|p|\). The derivative of the imaginary phase in this direction is \(|p|\), and derivatives of the exponent are \(O_j(|p|)\). On \(\mathcal O_{n'}\) the high integral is holomorphic, as \(\Re X>|\Im t|\). It agrees with the layers there by uniqueness. On bounded portions of the closed tube all derivatives are uniformly absolutely convergent since \(|p|-\mu=O(1/|p|)\). This proves the assertion by dominated convergence in converging frames.

At a nonreal boundary point of \(\mathcal O\), suppose the separating plane has normal \(n\) not parallel to \(V\). Then its disk touches \(\bar A\) at a single point \(y=y(n)\) by strict convexity, and this point is on the rim of \(D\). In the disk plane \(X_0-y\) is a positive multiple of the projection of \(n\) onto that plane. Therefore, writing \(Z-y=\lambda(n+iv)\) with \(\lambda=n\cdot(Z-y)\), we have \(\Re\lambda>0\). Indeed \(Z-y\) is null, and its real and imaginary parts span the real two-plane generated by \(n,V\), determining the real unit tangent \(v\) in the formula. Conversely every such point with \(\Re\lambda>0\) lies on this boundary since \(n\) supports the disk at \(y\), and small translations along \(n\) separate it.

In a neighborhood of this target the boundary is smooth. The plane meets the interior of the material if it is transverse at \(y\), as here. Minimize the smooth exterior signed distance to the wall over the nearby disks. At the touch it has strictly positive derivative moving from the rim to the interior in the radial direction and a strictly positive second derivative along the rim (the circle acceleration has positive normal component and the wall distance Hessian is positive on the tangent plane). The minimum is unique locally and away from this rim point there is strict clearance. Consequently near the target the signed minimum on the rim defines the open side by its positive sign. The minimum point is smooth by the implicit function theorem. Its differential in signed clearance is
\[
                        \Re(w\cdot dZ),\qquad w=n+iv,                  \tag{2}
\]
by differentiating \((Z-y_{\rm rim})^2=0\) at the contact. In particular \((y,v,\lambda)\) are smooth boundary coordinates: the touching point, its normal and the displayed formula recover the parameters smoothly. The layer continuations have smooth one-sided jets here. On the source wall use a local real coordinate in the \(v\) direction at \(y\). The corresponding derivative of \(Q_x\) at contact is \(-2i\lambda\ne0\) with nonzero imaginary part. For any fixed number of target differentiations, transfer derivatives of the scalar kernel in \(Q\) to this source coordinate by integration by parts, dividing by that nonzero derivative and using a smooth cutoff. After transfer the kernel on compact charts has bound \(C|\Im Q|^{-1/2}\) with \(\Im Q\) a valid source coordinate, uniformly integrable. The remaining sources avoid the cut. Change to the \(\Im Q\) coordinate on the small chart to pass to the limit away from its zero slice by dominated convergence. This gives continuous limits of the jets of every order; they are the one-sided smooth derivatives in a boundary chart. Use ordinary smooth extensions locally for implicit functions below.

### 2. A bounded cut of a common analytic hypersurface

A subpatch of the given real zeros has nonzero conormal by Cauchy uniqueness, and is real analytic by the implicit function theorem on a real quadrature. Its complexification is a common zero hypersurface. Its real normal cannot be parallel to \(d\) throughout an open subpatch: such a plane patch would continue as zero on the whole connected exterior part of that plane by real analyticity (a compact convex planar section has connected exterior), contradicting the unit plane with a decaying correction. The conormal phase cannot be constant modulo \(\pi\) on any open subpatch, since this would give zero Cauchy data for a fixed real quadrature, impossible from infinity. Thus choose a regular point \(x_*\) with normal not parallel to \(d\) and with nonzero tangential differential of the ratio of the two conormals. Take a fixed real derivative \(\partial_e\) transverse there and use
\[
       N=\nabla Y_1,\qquad f=\partial_e Y_1,\qquad g=\partial_e Y_2,\qquad
       \rho=g/f .
\]
At the chosen point \(fg\ne0,\ N\cdot N\ne0\), and a component \(J\) of \(N\wedge(f\nabla g-g\nabla f)\) is nonzero. Take real orthonormal \(e_1,e_2\) perpendicular to \(d\) and set \(w_\pm=e_1\pm i e_2\). The holomorphic function
\[
               L=fg\,(N\cdot N)\,J\,(w_+\cdot N)(w_-\cdot N)
\]
is nonzero at \(x_*\).

Choose **any** \(c\in A\) such that \(x_*-c\) is not parallel to the real surface normal at \(x_*\), and put \(R=|x_*-c|>0\). Intersect the common germ with
\[
                            (Z-c)^2=R^2 .                             \tag{3}
\]
This gives a complex curve germ by transversality. The part of (3) in \(\mathcal O\) is bounded. Indeed \((X_0-c)\cdot V=0\) and \(|X_0-c|^2=R^2+|V|^2\). The distance of \(c\) to the rim is
\[
          \sqrt{R^2+|V|^2}-|V|
               = R^2/\big(\sqrt{R^2+|V|^2}+|V|\big),
\]
which would become smaller than the radius of an interior ball at \(c\). Every nonreal boundary target on this slice has a separator with normal not parallel to \(V\): the plane of its disk contains the interior point \(c\), ruling out a parallel normal. Thus every nonreal boundary point of the slice at loss of disk clearance has the positive ruling and the smoothness of Section 1.

For precision, take the irreducible component of the analytic pair-zero set in the full \(\mathcal O\) containing the starting hypersurface germ, and the irreducible curve component of its intersection with (3) through that germ. These are closed relative analytic components, the latter of dimension one by the initial transverse intersection. Its closure in space is compact by (3), and it has a point on \(\partial\mathcal O\) where \(L\ne0\). In fact \(L\) is continuous to this closure by Section 1. A positive maximum of its modulus in the interior would make it constant on the irreducible curve by the maximum principle on its normalization, and the curve cannot be compact in affine space by the same principle on coordinate functions. Hence a positive modulus occurs on the boundary in all cases.

That point cannot be real. For if \(Z_j=X_j+iV_j\) on the curve approaches \(y\in\partial A\) with \(L(y)\ne0\), then \(q_A(y)\ne0\). Write \(s_j>0\) for the distance from \(X_j\) to \(\bar A\), \(n_j\) for the normal at its nearest point. By integrating along the real normal and then along \(X_j+i t V_j,\ 0\le t\le1\), which remains in \(\mathcal O\), the jet limits in Section 1 give
\[
              0=Y_1(Z_j)=q_A(y)\,(s_j+i n_j\cdot V_j)
                                        +o(s_j+|V_j|).
\]
Thus eventually \(V_j\ne0\), \(s_j=o(|V_j|)\), \(n_j\cdot V_j=o(|V_j|)\). A separating normal \(n'_j\) for the disk tends to \(\nu(y)\). We have
\[
   s_j\ \ge\ n'_j\cdot X_j-h_A(n'_j)\
       > |\operatorname{proj}_{(n'_j)^\perp} V_j|
                       =(1+o(1))|V_j|,
\]
a contradiction. This argument is what permits the sphere to meet the reference wall on the real plane section of the slice.

### 3. A support contact with nonreal projective phase

Let \(Z_*\) be this nonreal boundary point. The first zero graph \(M\) is regular up to the face, since \(N\cdot N\ne0\), and (2) has nonzero restriction to its tangent \(T=N^\perp\) because \(w\) is null whereas \(N\) is not. More explicitly, take an ordinary smooth extension of the first field and its zero graph, a real four-manifold with complex tangent at the approached boundary. The open side on \(M\) is connected on small adapted charts by transversality. The approaching full hypersurface component contains a relatively open piece of that graph in the open side (it has dimension two complex and the first zero is regular). Therefore the graph on this side is common by analytic identity. Its boundary \(S=M\cap\partial\mathcal O\) is a smooth real three-manifold with the same contact structure locally. In particular both fields vanish there and their gradients are related by \(\nabla Y_2=\rho N\) by continuity from the common graph. Shrink to keep \(L\ne0\).

We claim \(w\cdot N\ne0\) on some open subpatch. If it vanishes on the entire patch, the two real directions of the complex \(\lambda\) fiber in Section 1 are tangent to \(S\) everywhere, since they give \(w,iw\) tangent to the first zero graph in the face. Their flows preserve \(S\) locally, so at fixed \(y,v\) the two fields vanish on an open \(\lambda\) disk in the fiber. Each is holomorphic on the entire half-plane \(\Re\lambda>0\) on that ruling. For instance take the limit in the support plane Fourier representation of Section 1, where the exponential is now \(\exp((p\cdot v-\mu)\lambda)\) for high frequencies. All derivatives converge normally on compact subsets by rapid decay. Hence there is vanishing on the whole half-plane.

This last identity is impossible here. Since \(L\ne0\), the null direction \(w\) with \(w\cdot N=0\) cannot be proportional to either \(w_\pm\). Hence \(d\cdot w\ne0\), because the null lines in the complexified plane perpendicular to \(d\) are exactly those two lines. Choose a fixed \(\theta\in(-\pi/2,\pi/2)\) with \(\Im(e^{i\theta}d\cdot w)\ne0\). At \(\lambda=t e^{i\theta}\), one of the two planes grows exponentially in \(t\). Both layers grow at most like \(C\exp(C\sqrt t)\) there. Indeed with \(s=|x-y|\) for a source \(x\) we have
\[
 Q_x=s^2+2\lambda\, w\cdot(y-x),\qquad
  \Re(e^{-i\theta}Q_x)\ge s^2\cos\theta,\qquad |Q_x|\le C(1+t),
\]
so the denominator is bounded below by a constant times \(s\), integrable after inversion on the surface. This is also the one-sided layer value: approach by adding \(\epsilon n\) to \(Z\). The rotated real part gains nonnegative terms from the support inequality, the term \(2t\epsilon\), and \(\epsilon^2\cos\theta\). The translated disk is strictly separated. Dominated convergence applies. The plane cannot cancel this bound. This proves the claim.

On a smaller patch \(S\) therefore projects diffeomorphically to an open set of \((y,v)\): the kernel of the projection on the ambient face is the \(\lambda\) fiber and \(w\cdot N\ne0\) makes its intersection with \(TS\) zero. Use the unique Gauss map to change to \((n,v)\) and write the map to \(S\) as
\[
                  F(y,v)=y+\lambda(y,v)(\nu(y)+iv).
\]
On this graph
\[
                  w\cdot dF=i v\cdot dy,
\]
since \(w^2=0\). The two-dimensional real plane \(\ker(v\cdot dy)\) maps isomorphically onto the complex line \(T\cap w^\perp\). The differential of \(\rho\) is complex linear on \(T\) by the one-sided holomorphic jets and does not vanish on all of \(T\), by \(J\ne0\). If \(|\rho|=1\) on the patch, its real derivative on \(S\) has image in a real line, so it must vanish on that complex line. Thus \(\rho\circ F\) is killed by rotation of \(v\) and by a smooth lift of the perpendicular unit tangent \(u\) on the real wall. Their bracket projects to \(-v\) for the positive rotation convention and supplies a third independent direction. The function is therefore constant on the patch. This would force the complex-linear differential on \(T\) to annihilate the real three-plane tangent to \(S\), which is impossible. Consequently we can shrink to a uniform modulus gap. The real conormal cannot vanish throughout the open projected set by Cauchy uniqueness on the wall, so shrink once more to ensure \(q_A\ne0\).

Finally, at fixed frame \(\partial_b Y_1=w\cdot N/2\) and \(\partial_b Y_2=\rho\,\partial_b Y_1\), with \(fg\ne0\). In the coordinates of the statement any nearby point with \(\Re a,\Re b>0,\ z\) real is in the strictly separating tube for that frame. The simple \(b\) root exists by the smooth implicit function theorem from the one-sided limits and lies in this open side for \(\Re a>0\). It lies on the common graph already proved there, so is a root of both components. Uniformity follows by taking a smaller relatively compact frame patch. This proves (1) and the stated contact properties.

### 4. Rivals

If a realizer \(B\) is not contained in \(A\), regular openness supplies a point of \(B\) outside \(\bar A\). Follow a path to infinity in the connected fluid of \(A\). Its last contact with \(\bar B\) gives a patch of \(\partial B\) inside that fluid with the local \(B\) fluid side in the unbounded common fluid. Rellich and interior continuation identify the two fields there, so the \(A\) field vanishes on this real patch. The proof applies without any assumption about bounded components of the joint fluid.

