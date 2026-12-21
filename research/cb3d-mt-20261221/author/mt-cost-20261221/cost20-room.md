# Differentiable corner moments of a complete chamber cluster

## 1. The assertion and the sign

Work in physical coordinates \(x,\rho,\theta\), with \(\rho>0\) near the circle \(\rho=b>0,\ x=0\). Put
\[
   a=(\rho-b-x)/\sqrt2,\qquad u=(\rho-b+x)/\sqrt2 .
\]
The chamber near the circle is
\[
    a>H(u,\theta),\qquad u<H(a,\theta),\qquad
    H(0,\theta)=H_u(0,\theta)=0.                                  \tag{CM1}
\]
Use real Dirichlet functions and extend by complex linearity when taking Fourier coefficients. The sign convention in this chapter is that **the positive quadrant product is \(-au\) to leading order**. For each fixed smooth periodic function \(h\) we define a linear moment \(C_h\) on local finite-energy solutions with zero trace on the two faces. On a solution with a smooth expansion it satisfies
\[
       f=p(\theta)(-au)+O((|a|+|u|)^3)
       \quad\Longrightarrow\quad
       C_h(f)=\int_0^{2\pi} p(\theta)h(\theta)\,d\theta .             \tag{CM2}
\]
For example a fluid total starting with \(au\) gives coefficient \(-1\) here. The moment is continuous in the local energy norm for homogeneous Helmholtz solutions. It applies also to any finite column of such functions satisfying \(-\Delta\mathbf f=\Lambda\mathbf f\) with a constant bounded real matrix \(\Lambda\), including a frame in an isolated spectral cluster whose levels may split. The columns are written as a single vector. No assertion that a nonsmooth edge eigenfunction has a pointwise Taylor expansion is needed.

For any finite list of \(h\), these moments in a moving cluster frame are \(C^1\) under small graph changes in a fixed \(C^r\) norm, \(r\ge2\), preserving (CM1), and under the smooth separated controls. This includes convergence with first derivatives under the thin attachments described below. Near a fixed rotational prototype the detector on a separated angular mode has strictly positive scalar coefficient if the real meridian factor is positive in the interior near the rim. The results concern the chamber itself, without any identification of the eigenspace with the physical scattering fields.

## 2. A fixed quadrant and the local form

Use \(A,V>0\), \(d^2=A^2+V^2\), \(A=d\cos\phi,\ V=d\sin\phi,\ 0<\phi<\pi/2\). For a fixed reference graph \(H_*\), take
\[
      A=a-H_*(u,\theta),\qquad V=H_*(a,\theta)-u.
\]
For moving graphs keep this chart as a reference and compose its inverse with the following forward displacement in \(a,u\). Write \(\delta H=H-H_*\) and
\(\psi(v,\theta)=v-H_*(H_*(v,\theta),\theta)\), with inverse in the first argument. Add
\[
 \left(\zeta(A)\delta H(\psi^{-1}(-V,\theta),\theta),\
       \zeta(V)\delta H(\psi^{-1}( A,\theta),\theta)\right),        \tag{CM3}
\]
keeping \(\theta\) unchanged. Here \(\zeta=1\) near zero. Indeed on \(A=0\) one has \(-V=\psi(u,\theta)\) and the second displacement is zero. The analogous statement holds on \(V=0\). Take a small fixed tube, allowing the cutoffs and the graph supports room inside the larger chart. The assertion about the detector is local, so a further restriction to a smaller tube where \(\zeta=1\) is harmless. For graph changes supported inside the chart these cutoffs give ambient maps by extension by zero. The same formula without the cutoff suffices locally for any changes obeying (CM1).

The maps are diffeomorphisms for small \(C^1\) changes. Their transverse part has \(a=A+O(d^2),\ u=-V+O(d^2)\) and its derivative is the signed coordinate derivative plus \(O(d)\), including the angular columns. The displacement and its first spatial derivatives have bounds \(O(d^2),O(d)\) also for a unit parameter derivative. These bounds need only a common \(C^2\) bound on graphs and unit variations. In particular the moving chart does not differentiate the inverse of an unknown graph with respect to its parameters.

Set \(\mathbf Y=\sqrt\rho\,\mathbf f\) expressed in the resulting coordinates, and write \(J>0\) for the absolute volume Jacobian from \(A,V,\theta\) to \(a,u,\theta\). In measure \(dA\,dV\,d\theta\) the local equation is
\[
 \begin{split}
    -\operatorname{div}((B_0+E)\nabla\mathbf Y)&=C\mathbf Y,\qquad
              B_0=\operatorname{diag}(1,1,b^{-2}),\\
    |E|&\le C_*d,\qquad
    C=J\big(\Lambda+(4\rho^2)^{-1} I\big).
 \end{split}                                                       \tag{CM4}
\]
Indeed conjugating by the square root of the cylindrical radius gives unit transverse coefficients, angular coefficient \(\rho^{-2}\), and the added potential \(1/(4\rho^2)\). Transform the divergence form by the chart, including \(J\) in the coefficients. The matrix \(B_0\) acts on each component. The entries of \(E,C\) depend smoothly on the first derivative of the chart, its values and the spectral matrix. In a \(C^1\) frame with bounded \(\Lambda,\dot\Lambda\) their parameter derivatives satisfy \(|\dot E|\le C_*d,\ |\dot C|\le C_*\).

The local argument will allow an arbitrary bounded matrix \(C\) and arbitrary coupled principal perturbation \(E=O(d)\), even without symmetry. In particular for a directional derivative the pair \((\mathbf Y,\dot{\mathbf Y})\) solves (CM4) with the lower triangular block coefficients
\[
      \begin{pmatrix}E&0\\ \dot E&E\end{pmatrix},\qquad
      \begin{pmatrix}C&0\\ \dot C&C\end{pmatrix}.                  \tag{CM5}
\]
Both components have zero side traces. Thus one estimate controls the full derivative, including the term where differentiation hits the principal coefficient.

## 3. Sharp transverse energy and the detector

For the vector system let
\[
    I(r)=\int_{d<r}\nabla\mathbf Y\cdot B_0\nabla\mathbf Y
\]
with the components summed. The angular interval in the transverse plane has Dirichlet Poincaré constant \(1/2\) in norm. In particular
\(\|\mathbf Y\|_{L^2(d=r)}\le(r/2)\|r^{-1}\partial_\phi\mathbf Y\|_{L^2(d=r)}\)
for almost every \(r\), and \(\|\mathbf Y\|_{L^2(d<r)}\le(r/2)\sqrt{I(r)}\). Use \(\mathbf Y\) times radial cutoffs to test (CM4). For almost every small \(r\),
\[
 \begin{split}
  (1-C_*r-C_*r^2)I(r)
     &\le \int_{d=r}\mathbf Y\cdot\partial_d\mathbf Y
         +C_*r\|\mathbf Y\|_{L^2(d=r)}\|\nabla\mathbf Y\|_{L^2(d=r)}\\
     &\le (r/4+C_*r^2) I'(r).
 \end{split}
\]
The two distinct transverse terms in the energy give the coefficient \(1/4\) by the arithmetic-geometric mean inequality. Only the norm of the nonsymmetric error is used. Increasing \(C_*\) as needed gives \(I'\ge(4/r-C_*)I\), hence for a small fixed \(R\)
\[
     I(r)\le e^{C_*R}(r/R)^4 I(R),\qquad
     \|\mathbf Y\|_{L^2(d<r)}\le C_R r^3\sqrt{I(R)}
                       \quad(0<r<R).                               \tag{CM6}
\]
There is no trace evaluation on the edge in this energy argument.

Choose \(\chi=1\) near zero supported in \(d<R\). Put
\[
 \begin{split}
   D&=\chi(d)d^{-2}\sin(2\phi)h(\theta),\qquad
   \Delta_0=\partial_A^2+\partial_V^2+b^{-2}\partial_\theta^2,\\
   \mathbf L_h&=\int_{0<d<R}
      [\,\mathbf Y\Delta_0 D+D\,C\mathbf Y
                         -(E\nabla\mathbf Y)\cdot\nabla D\,],\\
   C_h(\mathbf f)&=\frac{2}{\pi\sqrt b}\,\mathbf L_h .             \tag{CM7}
 \end{split}
\]
The scalar derivative \(\nabla D\) contracts the flux index in each output component. The derivatives of \(D\) are taken classically **away** from \(d=0\). The transverse Laplacian is zero near zero. On \(r<d<2r\) there, \(\|D\|_2+\|\Delta_0D\|_2=O(r^{-1})\) and \(\|\nabla D\|_2=O(r^{-2})\). By (CM6) the first two terms cost \(O(r^2)\sqrt{I(R)}\) and the last costs \(O(r)\sqrt{I(R)}\) in absolute integral. The removed tail \(d<r\) is bounded by \(C_R r\sqrt{I(R)}\). This gives continuity in the local energy norm. The same proof for (CM5) bounds the tails in the differentiated functional.

For an intrinsic interpretation write
\[
      \mathbf M(r)=\int_0^{2\pi}\!\!\int_0^{\pi/2}
          \mathbf Y(r,\phi,\theta)\sin(2\phi)h(\theta)\,d\phi\,d\theta.
\]
The integral defining \(\mathbf L_h\) cut off at \(d>r\) equals
\[
  \int_{d=r}
        [D\partial_d\mathbf Y-\mathbf Y\partial_d D
                       +D(E\nabla\mathbf Y)\cdot e_d]
        = r^{-1}\mathbf M'(r)+2r^{-2}\mathbf M(r)+\mathbf B(r).
\]
This follows by testing with \(D\) on \(d>r\) and moving the constant principal part once more onto \(D\). Both side traces vanish and the inner outward normal is \(-e_d\). Radial cutoff approximation gives the formula for almost every \(r\). By Cauchy–Schwarz on the annulus and (CM6),
\(\int_r^{2r}|\mathbf B(t)|\,dt\le C_R r^2\sqrt{I(R)}\).
It follows that \((r^2\mathbf M)'=r^3(\mathbf L_h+\mathbf e(r))\) with the same annular integral bound on \(\mathbf e\). The integration constant at zero is zero by square integrability. Integration over the dyadic annuli gives
\[
      r^{-2}\mathbf M(r)=\mathbf L_h/4+O(r)\sqrt{I(R)} .             \tag{CM8}
\]
In particular (CM2) follows since \(AV=d^2\sin(2\phi)/2\) and \(\int_0^{\pi/2}\sin^2(2\phi)\,d\phi=\pi/4\).

Formula (CM8) gives independence of the cutoff. It also gives independence of the indicated quadrant charts, which fix \(\theta\) and differ transversely by \(O(d^2)\) with derivative difference \(O(d)\). To see this for weak solutions, average \(r^{-2}\mathbf M(r)\) in \(r\) over \([s,2s]\) with a smooth kernel of mass one scaled to that interval. In the chart volume measure the resulting test has size \(O(s^{-4})\) and spatial gradient \(O(s^{-5})\). Under a transition the change, including the Jacobian, is \(O(s^{-3})\) on an annulus of comparable size. By (CM6) the integrated change is \(O(s)\sqrt{I(R)}\). This also proves that the moment of a weak solution depends only on the function, even if several bounded systems are available to represent it. Its linearity follows from the limit in (CM8).

For a \(C^1\) frame in the local \(H^1\) norm the integrals cut off at positive radius in (CM7) are \(C^1\). Their derivatives are precisely the second components of the truncated formula with (CM5). Hence uniform convergence in \(C^1\) follows from the two tail estimates. In particular one can compute the derivative from the limit of the moments of the material derivative in the same quadrant coordinates. No differentiation of an independently chosen corner expansion is involved.

## 4. Full cluster frames, separated controls and attachments

Here are the global hypotheses and the details giving the \(C^1\) frame just used. Start with a bounded Lipschitz chamber \(Q_0\) with (CM1). Nearby central controls are carried by common ambient diffeomorphisms \(T_z\) of an enclosing ball \(\mathcal B\), equal to the identity near its boundary. Use (CM3) in the edge tube. Include any finite smooth controls away from it, for instance the reflected controls and the controls at the attachment sites. For the attachment limit the finite array and \(\mathcal B\) are fixed. Reference chambers \(Q_\eta\) at positive thickness converge to \(Q_0\) in the following elementary sense.

* Compact subsets of \(Q_0\) are eventually inside \(Q_\eta\).
* The chambers eventually lie in every neighborhood of \(\overline{Q_0}\) together with a fixed compact set of volume zero.

They are unchanged at the edge in reference coordinates. These conditions hold for a finite collection of shrinking plates and connecting tubes with the prescribed end contacts. Use the same ambient maps on the chambers at each thickness. It is enough that the first spatial derivatives of the maps and of their unit parameter variations form precompact families in the uniform norm, with uniform bounds on the inverse derivative. This holds on a small bounded \(C^r\) graph ball for \(r\ge2\) by (CM3) and for smooth controls on a fixed small finite-dimensional box. Parameter dependence in \(C^1\) spatial norm is continuously differentiable. All sizes for this comparison can depend on the fixed array.

Write \(m_z,a_z\) for pulled-back mass and the coercive energy of \(-\Delta+1\) on \(\mathcal B\). The mass coefficient is \(|\det DT_z|\) and the gradient coefficient is that density times \((DT_z)^{-1}(DT_z)^{-\mathsf T}\). Restrict the forms to the zero extension \(X_\eta\) of \(H^1_0(Q_\eta)\) in \(H^1_0(\mathcal B)\). Solve
\[
    a_z(R_{\eta,z}f,v)=m_z(f,v)\quad (v\in X_\eta),
           \qquad R_{\eta,z}f\in X_\eta .
\]
Then
\[
    R_{\eta,z}\longrightarrow R_{0,z}
       \quad\text{in }L^2(\mathcal B)\longrightarrow H^1_0(\mathcal B)
       \text{ operator norm, with first parameter derivatives}.    \tag{CM9}
\]
Indeed take any sequence of unit inputs converging weakly in \(L^2\) after a subsequence and take converging coefficient subsequences. Uniform coercivity gives weak \(H^1\) and strong \(L^2\) subsequential convergence of the solutions. The limit is supported in \(\overline{Q_0}\) up to a null set, hence in \(X_0\) by the Lipschitz boundary. Test against compactly supported smooth functions in \(Q_0\) to identify it. Testing on the solutions themselves gives convergence of energies, hence strong \(H^1\) convergence by the uniform coercivity and coefficient convergence. The same limit holds for the corresponding \(X_0\) solves. This proves the undifferentiated norm convergence by contradiction. At fixed thickness the derivative solves the same coercive system with right side
\[
       \dot m_z(f,\cdot)-\dot a_z(R_{\eta,z}f,\cdot).
\]
For arbitrary unit directions use also converging derivative-coefficient subsequences. The right side now converges strongly in \(H^{-1}(\mathcal B)\), by compactness of \(L^2\hookrightarrow H^{-1}\) for the mass term and strong \(H^1\) convergence for the other term. The preceding argument for the solutions and their energies proves the derivative assertion, uniformly in the directions and controls.

Isolate a finite full positive cluster of the compact resolvent \(R_{0,0}\) by a contour omitting zero. This operator is self-adjoint in \(m_0\) and the nonzero spectrum precisely corresponds to the chamber eigenvalues by \(\mu=(1+\lambda)^{-1}\). Use small controls and (CM9) to keep the contour in the resolvent set with bounded inverse. The Riesz projections converge with one derivative in the same norms as (CM9). For the range estimate use
\[
      (\xi I-R)^{-1}=\xi^{-1}I+\xi^{-1}R(\xi I-R)^{-1}
\]
and the zero contour integral of the first summand. Project fixed independent seeds for the original range and normalize the Gram matrix in \(m_z\) by its positive inverse square root. This gives a real orthonormal frame converging with one derivative in \(H^1_0(\mathcal B)\). In this frame the matrix \(\Lambda\) is the gradient energy matrix, and converges with one derivative by the form convergence. In physical coordinates the equation is the full vector equation used above, whether the spectral matrix is scalar or not.

On the common edge tube the frame pulled back by \(T_z\) is already in the required material coordinates, up to the fixed reference map and the smooth multiplier \(\sqrt{\rho\circ T_z}\). Consequently (CM5)–(CM7) apply with uniform bounds. At any positive truncation radius, (CM9) gives convergence with first derivatives of the moment matrices. The uniform \(O(r)\) tail estimate for the moment and its derivative removes that truncation. This proves the asserted \(C^1\) convergence on the entire parameter neighborhood, in particular for graph directions, before spectral calibration. Any invertible low-moment matrix can subsequently be used to change frame by ordinary finite-dimensional inversion. The spectral equations can be imposed by the symmetric energy matrix minus the target scalar times the mass matrix in **any** such frame. Equivalently keep the preceding orthonormal frame for the spectral equations alone. The operator matrix in an arbitrary low-moment frame need not be symmetric in the Euclidean inner product. At a repeated target level the differential of the energy-minus-level-times-mass matrix merely undergoes congruence under a moving change of frame, since the matrix itself vanishes there.

For fixed thickness and a smooth dependence of the ambient maps on the parameters with the same spatial bounds for each finite order of parameter derivatives, the finite entries are smooth in the parameters as well. Differentiate the coercive form and the contour formula to each fixed order. Stack the derivatives of the local solution up to that order as in (CM5). The additional principal blocks are still \(O(d)\), the lower blocks bounded, and the same truncated-integral argument applies. Only the one-derivative result is needed in the thickness limit.

The same comparison on a fixed chamber works if a central collar is replaced on a shrinking interval by a new graph with the same zero value and tangent at the circle. With an ordinary scaled cutoff the graph difference is \(O(u^2)\), its first derivative is \(O(|u|)\), and its second derivatives are uniformly bounded when the two fixed profiles have bounded second derivatives. There is \(C^1\) convergence even if the second derivatives do not converge. In (CM3) use the original reference throughout. In particular for variations in fixed separated controls or in a common additive graph variable, the maps and their first parameter derivatives converge in the spatial \(C^1\) norm. The form argument on a fixed space and the uniform bounds in (CM6) give the same moment comparison. No derivative in the shrinking width is claimed.

## 5. Sign for a separated factor, including local solutions

At a fixed smooth rotational edge let \(f=f_m(a,u)e^{im\theta}\) be a local finite-energy solution, with real meridian factor and zero side traces. For its weak coefficient (CM8) gives a scalar \(p_m\) multiplying \(e^{im\theta}\), obtained by using the test \(e^{-im\theta}/(2\pi)\). This coefficient is continuous in the local energy norm for each fixed \(m\). Real sine and cosine factors use the same scalar convention. If \(f_m>0\) inside the chamber in a neighborhood of the rim, then
\[
                                  p_m>0 .                          \tag{CM10}
\]
Only local positivity is needed, including for an excited level. The claim applies to \(m=0,1\) and to each higher fixed order.

Indeed in the reference quadrant the positive factor \(y=\sqrt\rho\, f_m\) solves
\[
     \mathcal L y=0,\qquad
     \mathcal L=\operatorname{div}((I+E_2)\nabla)+c_2,\qquad
     |E_2|\le C_* d,\quad |\nabla E_2|+|c_2|\le C_* .
\]
The angular term has become part of the bounded potential, since \(\rho\) stays away from zero. Use the barrier
\[
    Z=AV+C_1d^3g(\phi),\qquad
    g(\phi)=\frac{1-\cos(3\phi)+\sin(3\phi)}9 .
\]
Here \(g(0)=g(\pi/2)=0,\ g''+9g=1,\ |g|\le C\sin(2\phi)\). Uniformly to the sides one has \(\mathcal L(AV)=O(d)\), \(\mathcal L(d^3g)=d+O(d^2)\). Choose \(C_1\) large and then a sufficiently small radius. The barrier is comparable with \(AV\) there and \(\mathcal L Z\ge0\), also weakly at the vertex by its bounded first derivatives tending to zero. On the outer arc \(y\ge c_1 Z\) with \(c_1>0\), using positivity and the Hopf boundary lemma at the endpoints, which are smooth face points of the original problem. For a bounded potential the lemma applies by moving its positive part to the right, since \(y\ge0\). Test the inequality for \(y-c_1 Z\) with its negative part and absorb the bounded potential by Poincaré on the small sector. This gives \(y\ge c_1 Z\) throughout. The positive lower bound in (CM8) proves (CM10).

## 6. Green pairing for changes on remote smooth patches

Here are two forms of the remote pairing. The first suffices for a separated order above resonance. At a scalar cluster level \(\lambda\) let \(f_i\) be a real frame member. Under an outward normal velocity \(v\) with support in smooth patches disjoint from the entire rim, the Eulerian derivative \(w_i\) satisfies
\[
     (-\Delta-\lambda)w_i=\sum_j\dot\Lambda_{ij}f_j,\qquad
     w_i|_{\partial Q}=-v\partial_\nu f_i .                       \tag{CM11}
\]
Differentiate the vector equation in the interior and the zero trace on the moving face. The Eulerian derivative is in \(H^1\), since it differs from the material one by a transport term supported in the smooth region. Near the rim they coincide. If the chamber is rotational and an angular projection kills every \(f_j\), that projection of \(w_i\) solves the **homogeneous** equation with the projected boundary data. The local estimate (CM6) and the limit (CM8) allow taking its moment directly. The same holds for integrals of these local homogeneous solutions converging in the local \(H^1\) norm. In particular one can apply the detector after taking a smooth-patch Poisson kernel or its angular average in that norm.

For the more general Green formula assume the fixed rim graph and the test \(h\) are smooth. Write \(L=-\Delta-\lambda\), \(\Pi\) for the full \(L^2(Q)\) orthogonal projection onto its Dirichlet kernel, and take the \(f_j\) orthonormal. There is a real Dirichlet adjoint \(\Phi_h\), singular only at the rim, normalized by
\[
     L\Phi_h=-\sum_j C_h(f_j) f_j,\qquad
           \int_Q \Phi_h f_j=0.                                    \tag{CM12}
\]
The equation holds in the open chamber and the side traces are zero off the rim. The normalization integrals are absolutely convergent. For a moving frame chosen with \(\int_Q w_i f_j=0\) at this parameter, its shape derivative is
\[
         \dot C_h(f_i)=\int_{\partial Q} v\,\partial_\nu f_i\,
                                      \partial_\nu\Phi_h\,dS .      \tag{CM13}
\]
Such a frame at first order is available since the matrix of these inner products is skew by the derivative of orthonormality and the zero boundary values. For an arbitrary frame add \(\sum_j C_h(f_j)\int_Q w_i f_j\) to the right side.

To construct the adjoint, use the fixed chart from §2, now with the actual graph as reference. Let \(P=-\operatorname{div}((B_0+E)\nabla)-C\) be the scalar conjugated operator in (CM4). Thus \(L(\rho^{-1/2}D)=\rho^{-1/2}J^{-1}PD\) for smooth \(D\) away from the rim. Start with
\[
    \Phi^0=\frac{2\chi(d)}{\pi\sqrt b\,\sqrt\rho}
             \left[d^{-2}\sin(2\phi)h(\theta)
                       +\sum_{s=-1}^1 d^s g_s(\phi,\theta)\right] .
\]
The three smooth corrections vanish on the two sides and make \(F=L\Phi^0\) bounded away from and up to the rim when evaluated inside the chamber. In detail, on \(d^s g\) the term of order \(d^{s-2}\) in \(P\) is \(-(\partial_\phi^2+s^2)g\). All other terms start at \(d^{s-1}\) or higher by \(E=O(d)\), with smooth Taylor coefficients in \(d,\phi,\theta\). The \(s=-2\) leading term vanishes. For \(s=-1,0,1\) successively take \(g_s''+s^2g_s\) equal to the existing coefficient at \(d^{s-2}\), with zero endpoint data, where the prime is the \(\phi\) derivative. The Dirichlet eigenvalues of \(-\partial_\phi^2\) are \(4,16,\ldots\), so each step is invertible. Finite Taylor expansion with remainder gives \(F=O(1)\). This repair is important since the uncorrected singular test need not have an \(H^{-1}\) residual.

For \(w=f_i\) or \(w=w_i\), Green's identity gives
\[
       \int_Q(\Phi^0 Lw-wF)=C_h(w).                                \tag{CM14}
\]
Here \(C_h(w_i)\) is computed on the triangular system consisting of the frame and its derivative, with no principal derivative near the fixed rim. Indeed integrate on \(d>r\). The patch boundary terms vanish because \(\Phi^0\) is supported away from the motions. In the chart the inner flux is the Green flux for the conjugated pair with matrix \(B_0+E\), since the factors from differentiating \(\rho^{-1/2}\) cancel. With the direction \(e_d\) it has sign \(D\partial_dY-Y\partial_dD\). Its leading part times \(2/(\pi\sqrt b)\) converges in annular average to (CM7) by the proof of (CM8). The additional term involving \(Y E\nabla D\) has absolute integral over the annulus \(O(r^2)\) by (CM6). Corrections of degrees \(s\ge-1\) have \(L^2\) norms \(O(1)\) and gradients \(O(r^{-1})\) there, so both flux terms from those corrections also have annular integral \(O(r^2)\). Averaging in radius divides these bounds by \(r\). The volume terms converge absolutely by (CM6), proving (CM14) also for the weak solutions.

Consequently \(\Pi F=-\sum_j C_h(f_j) f_j\). Define
\[
    z=-L_{\perp}^{-1}(I-\Pi)F,\qquad
    \Phi_h=\Phi^0+z-\sum_j f_j\int_Q \Phi^0 f_j .
\]
Here \(L_{\perp}^{-1}\) is the ordinary reduced Dirichlet inverse on the orthogonal complement of the full kernel. Thus \(z\in H^1_0(Q)\) and (CM12) follows. Apply ordinary Green's identity to \(w_i\) and the regular correction \(\Phi_h-\Phi^0\). One may lift the boundary trace of \(w_i\) on the smooth moving patches and use weak equations for the remaining zero-trace functions. Adding (CM14) yields
\[
   \int_Q(\Phi_h Lw_i-w_i L\Phi_h)
          = C_h(w_i)-\int_{\partial Q} v\,\partial_\nu f_i\,
                                           \partial_\nu\Phi_h\,dS .
\]
By (CM11)–(CM12) the left side equals \(\sum_j C_h(f_j)\int_Q w_i f_j\). The derivative assertion follows, since this motion is the identity in the detector chart. This construction requires no differentiable choice of individual split eigenvalues.
