# Exact real and complex contact circles for one connected scatterer under a single prescribed plane

## Statement

Use the prescribed \(k>0\), with the third coordinate chosen so \(d=-e_3\), \(p=e^{-ik x_3}\). Denote the sphere of radius \(a\) centered at zero by \(\Gamma_a\), its north pole by \(y=ae_3\), and the response to a regular field \(I\) on this ball by \(\mathcal T_a I=I+\mathcal S_a I\), where \(\mathcal S_a I\) is the free-space outgoing scattered field of the sound-soft ball. Use the meridian coordinates \((z,\rho)=(x_3,|x_\perp|)\) on real space and their holomorphic versions. Set \(s=z/r\) on the real sphere \(r=|x|\).

**A. Interpolation.** Fix any \(a>0\). Include any finite subset of the following rows, taking arbitrarily many derivatives but finitely many in total.

* At the pole take the \(s\)-jet of the increasing-radius conormal of the field on \(\Gamma_a\).
* At distinct real meridian points \(r>a,\ \rho>0\) take any full meridian jets satisfying the axisymmetric Helmholtz equation to the indicated order.
* For distinct \(\lambda\ne0,\ \Re\lambda\ge0\) take the same type of jets at
\[
              z=a+\lambda,\qquad \rho=i\lambda.                    \tag{1}
\]
These describe complete contact circles \(Z=y+\lambda(e_3+i v)\), \(v\) any horizontal real unit vector. Continuation is from \(y\) along the segment to \(Z\), with the initial germ through the real wall. The case of imaginary \(\lambda\) is included.

The pole data are arbitrary complex numbers. The indicated jets are simultaneously realizable **exactly** by the physical total of one smooth solid of revolution, a topological ball with smooth embedded connected one-sided wall and connected exterior, under the unit plane alone. The solid has unique highest point \(y\) and agrees with the ball of radius \(a\) near its upper hemisphere. Every real site represents an entire latitude. At (1) the real characteristic circle \(\{b\in\mathbb R^3:(Z-b)^2=0\}\) has just the one contact \(y\), with strictly positive second variation of clearance. The reflected field is always \(U^\sharp(Z)=\overline{U(\overline Z)}\). In particular its jet is obtained by conjugating the data at \(\bar\lambda\) and reversing the horizontal representative, not by introducing another incident field.

**B. A simultaneous test with an actual shell doublet.** There are fixed \(a<b\) and an axial field \(V=\mathcal T_a I_*\), \(I_*\) entire, whose two real parts (real and imaginary quadratures) are independent Dirichlet eigenfunctions in \(a<r<b\). Its increasing-radius conormal has no zero on either sphere. Put
\[
                     \lambda_*=(b^2-a^2)/(2a)>0 .
\]
At \(y\) and at the complete circle (1) for \(\lambda_*\) the two conormal phase vectors are independent, using the ruling derivative at the second circle. Choose any finite list of real latitudes \(-1<s<1\) on \(\Gamma_b\) and any \(N\ge1\). The complete physical jets through order \(N\) of \(V\) on these latitudes and on that complex circle, together with the pole conormal jet through order \(N\), can be realized exactly as in A. At each listed latitude and complex circle one can simultaneously require that the two physical germs \(U,U^\sharp\) **have no common hypersurface germ**, already detected at order \(N+1\). This includes the entire tangent circle of directions at the pole.

Moreover the physical field, extended by zero in the solid, can be made arbitrarily close to \(V\), extended by zero inside \(\Gamma_a\), in \(H^1\) on any fixed bounded ball. On prescribed compact subsets of \(r>a\) off the downward polar half-line the closeness can also be in any finite \(C^m\) norm. At the same time one can prescribe arbitrary additional jets from (1) for any finite set of sufficiently large imaginary parameters, including opposite pairs, with the size threshold depending on the observation ball and the first set of tests. Thus simultaneous vanishing at both imaginary ends can be imposed on complete circles too.

These are tests of extrapolation from the physical jets. The inserted axial connection passes through the lower part of the comparison sphere. No second physical wall or equality of full far fields is asserted.

## Proof

The distant-solid result used below is proved in the appendix, with its original notation and hypotheses. We first show how it applies even at the complex contacts.

### From a regular incidence on a sphere to a connected physical experiment

For any real affine compact parameter family \(I_u\) of axial entire solutions we claim arbitrarily close approximation of \(\mathcal T_a I_u\) by actual unit-plane fields in the following senses, continuously in \(u\):
the real norms in B and every jet in A. For clarity about large distances, the entire target family and the finite list of tests are fixed **before** the choice of the mirror distance. The material is obtained by joining a distant thin solid of the appendix to the sphere by a narrow axial tube.

First place the distant solid \(M_u\) below the sphere with no tube. Use (1) of the appendix in a sufficiently large fixed ball about zero, with arbitrarily small error. For incident regular \(J\) there, write \(S=\mathcal S_a J\), take a smooth radial cutoff \(\chi\) zero up to \(a+\delta\), one from \(a+2\delta\) on, and put \(f(J)=(-\Delta-k^2)(\chi S)\). Here \(\delta>0\) is fixed and the annulus lies well inside the chosen ball. Then \(R_0 f(J)=\chi S\), and \(J\mapsto f(J)\) is bounded from regular Helmholtz solutions with the \(H^1\) ball norm to \(L^2\) on that annulus by trace continuity and exterior Dirichlet well-posedness on the fixed sphere. Solve on the ball
\[
           J=U_{M_u}+(R_{M_u}-R_0)f(J).
\]
The norm of the linear term can be made arbitrarily small by the appendix, hence \(J\) approaches \(I_u\) in \(H^1\) and smoothly on smaller balls. The right-hand side defines \(J\) also in the rest of the mirror exterior. Then \(J+S\) is the true total for the two separated solids. Indeed the difference of resolvents has zero source there, the traces vanish on the sphere and on the mirror (where \(\chi S=S\)), and the scattered part is outgoing. This argument does not require nonresonance in the solid ball.

We detail the continuity of complex tests at this step. For a regular incident field in a sufficiently large ball its complex values along the finitely many segments in (1), with all fixed jets, are continuous in the real ball norm. In fact use Green's formula on an intermediate large sphere. All points \(Z\) on these segments have \(\Re (Z-b')^2>0\) at every integration point \(b'\) on that sphere if its radius is large enough. Free kernels and their derivatives are then holomorphic with uniform bounds on neighborhoods of the segments.

For the scattered field we use continuation through the real north cap and a shifted source. Here is an explicit local reflection argument to include uniformity. If a Helmholtz solution has zero Dirichlet data on an open spherical patch, put \(t=\log(r/a)\), \(v=r^{1/2}U\). On the positive side
\[
 v_{tt}+\Delta_{S^2}v+A(t)v=0,\qquad A(t)=k^2a^2 e^{2t}-1/4 .
\]
With \(B(t)=A(-t)\), choose a smooth kernel on \(0\le s'\le t\) for small \(t\), with
\[
 K_{tt}-K_{s's'}=(A(s')-B(t))K,\qquad K(t,0)=0,\qquad
 K(t,t)=F(t)=\tfrac12\int_0^t(A-B).
\]
Indeed in coordinates \(u'=(t+s')/2,\ v'=(t-s')/2\) the integral equation is \(K=F(u')-F(v')\) plus the integral of \((A(\alpha-\beta)-B(\alpha+\beta))K(\alpha,\beta)\) over \(v'\le\alpha\le u',\ 0\le\beta\le v'\) in these coordinates. It contracts for a small triangle, and differentiation of the integral gives smoothness successively. Integration by parts twice shows \(v(t)+\int_0^t K(t,s')v(s')\,ds'\) solves the equation with \(B\) in place of \(A\), with the same zero value and first derivative at zero. Its negative defines \(v(-t)\). The extension has matching first derivatives, hence solves the original equation across the cap and is real analytic by interior regularity. On smaller caps convergence in all real derivatives up to the wall, provided by ordinary fixed Dirichlet boundary estimates, is preserved by the formula.

In particular \(S=U-J\) extends inside near the north cap. Continue it across that cap and cut it off smoothly in the interior to obtain the same exterior field represented by an outgoing compact source lying **strictly below** the top support plane. For example choose a smooth surface just inside on a small polar cap, equal to the sphere outside a larger polar cap, lying in the continued region where moved. If using only this continuation, one may take the surface slightly **outside** the original sphere away from the polar cap and use a thin smooth cutoff across it, still strictly below the top plane. Applying \(-\Delta-k^2\) after the cutoff supplies the source. We only need agreement outside the displaced sources and near \(y\), where continuation starts. For a real source point \(b'\) below the top plane the squared distance to \(y+t'\lambda(e_3+i v)\) is
\[
 |y-b'|^2+2t'\lambda\big(a-b'_3-i v\cdot b'_\perp\big),\qquad 0\le t'\le1 .
\]
It stays off the nonpositive real axis because the second factor in parentheses has strictly positive real part. This gives the claimed continuity for the scattered jets by compactness, and specifies the same branch as continuation from the wall. The geometric contact statement follows also from this calculation. The real circle is in the closed upper support half-space (for \(\lambda=\alpha+i\beta\) its center height is \(a+\alpha\) and the vertical amplitude is \(\alpha\)); the sphere contributes strict positive curvature at the only possible foot, including when \(\alpha=0\).

Now keep the finite mirror family fixed. The mirror has a flat central patch independent of \(u\). Attach it to the south pole of the ball by a solid circular cylinder of small radius \(\delta'\), rounding the two joins smoothly and symmetrically within \(O(\delta')\) of the endpoints. Such a join can be made in the meridian by smoothly turning from vertical to horizontal in a fixed scaled annulus and using the original smooth graph outside the annulus. For instance at a horizontal face first subtract its local height graph to flatten it. Turn the cylinder outward to this plane using the integral of a unit tangent whose angle changes smoothly through a quarter turn and is constant near the ends, translating the bend vertically to meet the plane. Restore the graph, with the cylinder continued up to the bend. The two end charts are disjoint. The result has a single simple meridian arc between its poles, smooth with the unaltered caps, and is an embedded smooth ball with connected exterior. Changes of the distant solid are away from the joins.

As \(\delta'\downarrow0\) the total fields extended by zero converge strongly in \(H^1\) on fixed balls to those for the separated solids. We include the details needed here. Pull back variations of the distant surface by the smooth coordinate changes in the appendix, identical centrally. On an enclosing ball weak limits satisfy the same zero conditions on each of the limiting solids, since compact interior subsets are eventually included. Functions vanishing near those solids and the joining segment are dense in the limiting space. Indeed first approximate by functions vanishing near the solids by the smooth zero-trace property, truncate to be bounded, and then use the same logarithmic cutoff as for the circle in the appendix along the segment. The end caps cost at most the same energy and may also be put inside the regions already cut out. Apply the exact outgoing sphere condition and the coercive-shift argument of the appendix. The disconnected material at the limit still has connected exterior, as the separated disk-like solid and ball are in disjoint half-spaces and each has connected exterior. This gives weak convergence uniformly in the compact family in the subsequence sense. For strong convergence take approximants of the limit in the varying spaces converging strongly, subtract them from the actual solutions and test the equations on that difference. The bounded weak forms converge in operator norm after pullback. Their values on this difference twice tend to zero by weak convergence, convergence of the loads and strong convergence of the approximants. The Gårding inequality and compactness in \(L^2\) give strong convergence. Smooth convergence away from the changed region follows by interior estimates and up to the fixed north cap by boundary estimates.

For the complex tests the physical scattered fields before and after joining likewise admit a common cutoff for compact sources strictly below the top plane. In the upper cap continue through the sphere as above. Away from it, choose the cutoff outside a common small neighborhood of the two solids and the segment, with transition in their common fluid, all below height \(a-\eta\) for small \(\eta>0\). More explicitly use a smooth height cutoff which is one above \(a-\eta\), zero below \(a-2\eta\) inside a large enclosing ball and one outside a slightly larger ball at all heights. The thin slab crossing the north cap only requires the fixed local reflection above. The transitions in the distant annulus are in free fluid. Multiplying the continued scattered field by the cutoff and extending by zero where cut out gives the desired compactly forced outgoing field. Its source converges in the transition region, also along converging parameters, so the kernel calculation gives convergence of all the jets. This proves the approximation claim using a positive tube radius, arbitrarily small after all other choices.

### Independence of the simultaneous jet tests

Work over \(\mathbb C\) with the regular incidence \(I\). At every meridian site off \(\rho=0\), use the variables
\[
                  w=z+i\rho,\qquad \tilde w=z-i\rho .
\]
The equation is \(\partial_z^2 U+\partial_\rho^2 U+\rho^{-1}\partial_\rho U+k^2 U=0\). Thus the free jet rows through order \(m'\) are value and the pure derivatives in \(w,\tilde w\) of orders 1 through \(m'\). The mixed derivatives are then fixed recursively since the principal part is \(4\partial_w\partial_{\tilde w}\). These are exactly the admissible jets, also realized locally by analytic Cauchy data on a noncharacteristic line. In (1) the two entries are \(a,a+2\lambda\), with \(|a+2\lambda|>a\). For real sites the entries are distinct conjugates, of modulus \(r>a\). For (1) the second entry has real part at least \(a\) and can coincide with a root from a real site.

We first prove independence when the distinguished endpoints \(a+2\lambda\) do not coincide with endpoints of real sites. Suppose a linear combination of the rows on \(\mathcal T_a I\) is zero for all entire axial \(I\). Use the test
\[
                        I_\tau(x)=\Phi(x-\tau e_3)
\]
for real \(\tau\) sufficiently large. Although this field has a pole, it is a limit on any needed smaller fixed ball of axial entire solutions by regular spherical expansion on a larger nonresonant sphere. The jet maps there are continuous by the preceding real and complex continuation estimates.

As a function of \(\tau\) in \(|\tau|>a\) the incident data near the sphere are single-valued holomorphic. Indeed each real point of radius \(r\) has both branch points of modulus \(r\), and the square root near infinity is chosen asymptotic to \(\tau\). On compact parameter neighborhoods one uses a real collar sufficiently small that \(r<|\tau|\). Hence all scattered contributions at the designated sites are single-valued holomorphic in \(|\tau|>a\). For the complex sites this uses the same displaced-source argument for the **scattered** field separately, with only a small real incident collar needed for its continuation across the polar cap. The reflected local extension in that argument is applied to the total near the cap and then the local incident field is subtracted. The pole conormal rows are holomorphic as well.

The direct term at any one site is
\[
            \frac{\exp(ik\sqrt{(\tau-w)(\tau-\tilde w)})}
                 {4\pi\sqrt{(\tau-w)(\tau-\tilde w)}} .           \tag{2}
\]
At large real \(\tau\) the formula has the required branch on the continuation segments by direct substitution. Continue the zero relation around an exterior endpoint belonging only to that site. Subtracting after the circuit isolates the same combination of derivatives applied to
\[
           C(Q)=\cos(k\sqrt Q)/\sqrt Q,\quad Q=(\tau-w)(\tau-\tilde w).
\]
It is identically zero as an analytic germ. Continue this last relation near **each** of the two distinct endpoints in the punctured plane, even if the other is \(a\). At \(\tau=w\) the highest positive-order pure \(w\) derivative present would have a nonzero leading power \((\tau-w)^{-j-1/2}\) for order \(j\). All pure derivatives in \(\tilde w\) have at worst power \(-1/2\). Descending in order eliminates the pure \(w\) rows. The argument at \(\tilde w\) eliminates the other positive orders and then the value row vanishes.

We give the additional argument needed for coincidences. A real site can have both its endpoints shared by complex sites. At one such shared endpoint \(w_0\), the other endpoints of the contributing sites are \(a\) and \(\overline{w_0}\), which are distinct. Subtraction around \(w_0\) gives a sum of the two expressions with \(C(Q)\), initially at a common base point. Continue this **new identity alone** around the other endpoint \(a\). Only the contribution from the site having other endpoint \(a\) changes sign, including every derivative of that contribution. It therefore vanishes separately and so does the remaining one. The preceding leading-power argument applies to each. More generally the same reasoning works by looping around each distinct other endpoint. No continuation of the sphere response around \(a\) was used. This treats every off-axis site.

For the remaining pole rows use \(I=j_l(kr)P_l(s)\), the spherical Bessel and Legendre functions. The conormal of the corresponding ball total is a nonzero scalar multiple of \(P_l\): separation gives the radial Dirichlet combination \(j_l(kr)-j_l(ka)h_l^{(1)}(kr)/h_l^{(1)}(ka)\), with nonzero derivative at \(a\) by the Wronskian. The polynomials span all finite pole jets. Thus there is no relation. This proves surjectivity to the finite row space, with a linear right inverse furnished by finitely many fixed entire incidences.

We also need a joint approximation fact. Fix a real closed ball of radius \(R>a\) large enough for the real norms, pole rows and a first list of direct and scattered jet tests to be continuous in the incident norm on it. A finite \(C^m\) norm with \(m\) sufficiently large is enough by interior estimates after providing clearance. Append extra imaginary parameters in (1) with \(|a+2\lambda|>R\), larger also than the moduli of all endpoints in the first list. The incidence on this real ball and the appended jet vectors of the total can be approximated independently, for any prescribed entire axial incidence and arbitrary appended data. In fact a continuous functional on the product vanishing on this linear range can again be tested with \(I_\tau\) for large real \(\tau\). The term testing the incident restriction is single-valued holomorphic in \(|\tau|>R\), by the real-point branch observation. So are the scattered terms. The same circuit argument at the exterior endpoints of the appended data kills every appended coefficient. The remaining functional vanishes on all entire incident restrictions. Hahn-Banach proves joint density in this stated sense. With all finite tests fixed, the right inverse just proved corrects arbitrarily small row errors at arbitrarily small cost on the fixed ball.

### Passing to exact physical data

Use the finite-dimensional right inverse to realize the desired free rows \(b_0\) under some regular entire illumination. Add the right inverse of a parameter \(u\) ranging over a small closed real ball in the row space (complex coordinates identified with pairs of reals). Then the output under regular illumination is \(b_0+u\). The connected-solid approximation above gives a continuous family of actual unit-plane outputs within less than the parameter radius of these, in Euclidean norm. Subtract \(b_0\). The map has a zero by the degree of the identity on the ball, or by the fixed point theorem applied to minus the error. That parameter gives exact agreement in every row. The family and errors can be made as small as desired in the real target norms whenever the initial regular data have strict margins there. This proves A.

### A doublet and the first failed order

Choose \(b=a+2\pi/k\) and angular degrees zero and seven. As \(a\) varies, the first Dirichlet eigenvalue of \(-\partial_r^2+56/r^2\) on \((a,b)\) crosses \(k^2\). Indeed for small positive \(a\) even \(56/b^2>k^2\), whereas at infinity the first eigenvalue tends to \(k^2/4\); continuity follows by translation to a fixed interval and the variational principle. Use one crossing. Let \(R_l\) be the regular-on-the-annulus radial Helmholtz solution in degree \(l\) with \(R_l(a)=0,\ R_l'(a)=1\). Then
\[
          V=R_0(r)+iR_7(r)P_7(s)
\]
vanishes at both radii. Here the symbol \(R_0(r)\) is a radial function, distinct from the free resolvent. The degree-zero factor is \(a\sin(k(r-a))/(kr)\); its derivative at \(b\) is \(a/b\). The degree-seven factor has negative derivative at \(b\) by positivity of the first one-dimensional mode \(r R_7\) in the interval and ordinary differential equation uniqueness. These two modes have entire regular incident parts, since the outgoing radial correction to the regular spherical Bessel mode has nonzero conormal at \(a\) as above. Rescaling the two regular modes gives \(I_*\). The meridian radial formulas continue along (1) with \(r^2=a^2+2a\lambda\). At \(\lambda_*\) the ruling derivative of \(V\) is \(a/b\) times its radial conormal there, whose real part is positive and imaginary part is negative since \(s_*=(a+\lambda_*)/b>1\) and \(P_7(s_*)>0\) (for example use the Legendre recurrence). Thus in the \((V,V^\sharp)\) basis the derivative vector is independent of the pole vector \((1+i,1-i)\). All the prescribed real latitudes and this complex circle are regular, including for the two individual complex-valued fields.

Use local coordinates \(r,s\) at every tested point on \(r=b\); these are nonsingular meridian coordinates there since \(\rho\ne0\). The coordinates of the complex circle in \(r,s\) are real. By axial symmetry reflection at this orbit acts on its \(r,s\) germ by complex conjugation of Taylor coefficients, since \(\bar Z\) is on the same orbit and the continuation paths are conjugate after a half-turn. This is also the rule at the real latitudes. At each site let \(q_*=\partial_r V(b,s_0)\ne0\). Prescribe the jet of \(V\) through order \(N\), and prescribe
\[
           \partial_s^{N+1}U(b,s_0)=i\eta\,q_*
\]
for some sufficiently small real \(\eta\ne0\). These jets can be completed to admissible jets of order \(N+1\) differing by \(O(|\eta|)\) from those of \(V\). Keep the normal derivative data through tangential order \(N\) and solve recursively with the equation for the higher normal derivatives, since the sphere is noncharacteristic. The two analytic zero graphs in \(r\) then have identical constant term \(b\), vanishing derivatives of orders 1 through \(N\), and opposite nonzero derivatives of order \(N+1\), namely \(-i\eta\) and \(i\eta\). Their gradients are nonzero. Thus they share no hypersurface germ, in the full three complex coordinates as well by the axial description. At real latitudes only the circle itself can remain a zero in a sufficiently small real neighborhood. The pole conormal rows are kept equal to those of \(V\).

Fix the test sets, norms and any appended imaginary parameters as in the joint approximation fact. Start with the regular incidence \(I_*\), using joint approximation for any added parameters. The errors in the first list before the deliberate change can be made arbitrarily small. Use the fixed right inverse on the full list, choosing \(\eta\) small enough and all preliminary errors small enough to retain strict margins in the real norms. Finally use the physical parameter ball argument above. Strong convergence for zero extensions applies also to balls crossed by the thin tube. This proves B. All distances and phases used the actual \(k\); rotating the coordinates back gives the result at the original direction.

---

# Appendix. The distant-solid result and its proof

# Local control by a single distant thin sound-soft solid at fixed frequency

## Statement

Fix \(k>0\). Use orthonormal coordinates with the prescribed direction \(d=-e_3\), so the only incident field in the physical experiment is \(p(x)=e^{-ikx_3}\) of coefficient one. Write \(R_0\) for the outgoing inverse of \(-\Delta-k^2\) with kernel \(\Phi(X)=e^{ik|X|}/(4\pi|X|)\). Write \(R_M\) for this inverse outside a compact smooth solid with Dirichlet boundary data zero and \(U_M\) for the total of the physical plane. For any fixed open ball \(B\) about the origin denote by \(H^{-1}_{\bar B}\) the subspace of \(H^{-1}(\mathbb R^3)\) supported in its closure.

Let \(u\mapsto I_u\) be a real affine family of complex entire-space regular Helmholtz solutions, on a compact finite-dimensional parameter ball. Given \(\epsilon>0\), a nonnegative integer \(m\), and any lower bound on \(L\), there are \(L\) above this bound and a continuous family of smooth embedded solid balls \(M_u\) such that
\[
 \begin{split}
 \overline M_u &\subset \{|x_3+L|<\epsilon\},\\
 \|U_{M_u}-I_u\|_{C^m(\bar B)}
  +\|R_{M_u}-R_0\|_{H^{-1}_{\bar B}\longrightarrow C^m(\bar B)}&<\epsilon .
 \end{split}                                                     \tag{1}
\]
The difference of inverses has a smooth kernel near the receiver ball. Its smallness includes the response to additional localized sources, as an operator statement. No such sources are present in the experiment. If all \(I_u\) are invariant under rotations about the third axis the entire construction can have that symmetry. In either case a central patch of the upper face can be taken flat and independent of \(u\), with radius exceeding any specified constant. Each \(M_u\) is an original connected obstacle with connected complete wall and connected exterior. The statement concerns compact observation sets. It gives no estimate on the diameter required and no equality of two complete far fields.

## Proof

All limits below can be taken uniformly in the indicated compact parameter ball. Increase the fixed receiver ball a little in the estimates whenever interior regularity will be used.

### 1. A flat screen exhausting the plane

Use \(X=(y,z)\in\mathbb R^2\times\mathbb R\) with the plane at \(z=0\). We first justify two local limits for the Dirichlet disk \(\{|y|\le R,z=0\}\) as \(R\to\infty\). The functions on its two sides have zero trace on the disk. They are identified with locally \(H^1\) functions across the disk.

Use the Fourier transform with kernel \(e^{-i\xi\cdot y}\), inverse factor \((2\pi)^{-2}\), and set \(\gamma=\sqrt{k^2-|\xi|^2}\) positive or positive imaginary. The single layer on the plane has multiplier \(i e^{i\gamma |z|}/(2\gamma)\), with \(S\) denoting its trace. This follows by solving the transformed ordinary equation with the derivative jump, first with positive absorption and then by the locally integrable limit. The following argument uses the planar screen energy form, compare Chandler-Wilde and Hewett, [Wavenumber-explicit continuity and coercivity estimates in acoustic scattering by planar screens](https://arxiv.org/abs/1407.6863), Theorem 1.7. We give the estimates needed for the growing supports.

Use the Hilbert norm
\[
 \|\sigma\|_X^2=(2\pi)^{-2}\int |\widehat\sigma(\xi)|^2/|\gamma|\,d\xi .
\]
Here \(X\) as a norm subscript denotes the density space. It embeds in \(H^{-1/2}\). The form of \(S\) is bounded and its rotation by \(e^{-i\pi/4}\) has real part \(\|\sigma\|_X^2/(2\sqrt2)\) on the diagonal. Thus the equation with tests and densities in \(X_R=\overline{C_c^\infty(|y|<R)}^X\) is coercive. The form representation gives exactly the trace equation inside the disk. The resulting layer is outgoing, and its values depend continuously on \(X\) in \(H^1\) on fixed bounded boxes. Indeed on bounded frequencies use Cauchy-Schwarz with \(\int 1/|\gamma|<\infty\) there, and on high frequencies integrate the squared decaying exponential in \(z\) and use Plancherel for first derivatives as well. The trace-zero weak equation off the disk follows by approximation of its density in \(X_R\). Uniqueness follows by imaginary Green flux through an enclosing sphere, Rellich and continuation in the connected screen exterior.

First take arbitrary sources \(f\) in \(H^{-1}\) supported in a **fixed** compact box. The disk resolvent tends in operator norm locally in \(H^1\) to the two independent Dirichlet half-space resolvents. Here are details also for sources at the plane. Write the source as a sum of functions and first derivatives with \(L^2\) coefficients in a slightly larger box and norm bounded by \(C\|f\|_{H^{-1}}\), by the dual Sobolev representation and a cutoff. For smooth sources the whole-plane charge cancelling the trace of the free response by subtraction has transform
\[
          \widehat\sigma_\infty(\xi)
             =\int e^{i\gamma |z'|}\widehat f(\xi,z')\,dz' .
\]
It belongs to \(X\) with norm bounded by \(C\|f\|_{H^{-1}}\). On bounded frequencies the integrated coefficients are bounded by their \(L^1\) norms times a constant after integration by parts. On high frequencies the squared \(z'\)-norm of the exponential costs \(O(|\xi|^{-1})\), either derivative costs at most \(O(|\xi|)\), and the weight costs \(O(|\xi|^{-1})\). This proves the estimate by Plancherel and also extends the formula by smooth approximation, with first derivatives acting on the Lipschitz exponential. Subtraction of the layer is precisely reflection in each half-space, by the explicit kernel. For bounded \(H^{-1}\) sources the free outgoing volume potential is bounded into local \(H^1\), by the local fundamental-solution estimate (one can cut the kernel off outside all differences of the boxes, its Fourier transform is \(O((1+|\xi|)^{-2})\) by applying \(-\Delta-k^2\)).

Put \(P_z(y)=-2\partial_z\Phi(y,z)\) for \(z>0\). Its transform is \(e^{i\gamma z}\), and \(P_0=\delta_0\). Away from the source box the density is given by the corresponding integral with \(P_{|z'|}\) and is \(O((1+|y|)^{-2}\|f\|_{H^{-1}})\), also by differentiating this kernel once in the source away from the receiver. The estimate across \(z'=0\) uses weak first derivatives. The \(X\) norm of the tail after smooth spatial cutoff tends to zero uniformly, since
\(\|v\|_X\le C(\|v\|_{6/5}+\|v\|_2)\)
by Hausdorff-Young and local \(L^{3/2}\) integrability of \(1/|\gamma|\). The compact remaining distribution belongs to \(X_R\) if cut off strictly within the disk, by mollification and dominated convergence. Coercivity gives the disk density error bounded by a constant times this tail. This proves the asserted norm convergence.

Next consider the incoming plane \(e^{-ikz}\). Its trace is one. For the disk let \(S\sigma_R=1\) on the disk in the form sense, and subtract the associated layer from the plane. We claim convergence on fixed boxes up to the plane to
\[
                  e^{-ikz}-e^{ik|z|}.                              \tag{2}
\]
The screen equation is meaningful by a compact smooth extension of one. Its solution is not uniformly bounded in \(X\). Choose a radial cutoff \(\chi_R\), one up to \(R-2w\), zero from \(R-w\) on, where \(w=R^{1/4}\), with a fixed smooth nonincreasing rescaled transition. We have
\[
 \| S(-2ik\chi_R)-\chi_R\|_{X^*}\le C R^{5/8},
 \qquad \|\sigma_R+2ik\chi_R\|_X\le C R^{5/8}.                    \tag{3}
\]
For the first norm, integrate \(|k/\gamma-1|^2|\gamma||\widehat\chi_R|^2\) with Fourier normalization. Away from the singular circle the multiplier weight is bounded by \(C|\xi|^2\). Near it use the integrability of \(1/|\gamma|\) and \(|\widehat\chi_R|\le C_N R w^{1-N}\) there by \(N\) integrations by parts. Take \(N\ge7\). For the second estimate use coercivity and add an extension of \(1-\chi_R\) on the disk, cut off by \(R+w\), of \(H^1\) norm \(O((Rw)^{1/2})\), hence of this size in \(X^*\).

For observation in a fixed box above the plane use the bilinear pairing of \(S\sigma_R\) with \(P_z(x'-\cdot)\), \(x'\) the transverse receiver. The desired limiting value of the layer is \(e^{ikz}\), the integral of \(P_z\) in the oscillatory sense. Equivalently this is seen by integrating the explicit radial derivative kernel. Subtracting the desired value, we may multiply \(P_z\) in the difference by \(1-\chi(y/R)\) for a fixed smooth radial \(\chi\) equal to one up to \(1/2\) and zero from \(3/4\) on. Call this tail \(V_R\). The full pairing for \(z>0\) follows by the Fourier multipliers, or spatial convolution with the compact density and the decaying single layer. The compact discarded part gives zero difference by the disk equation.

Uniformly for bounded positive heights and bounded \(x'\),
\[
                         \|V_R\|_X\le C R^{-3/4}.                  \tag{4}
\]
Indeed split into smooth dyadic annuli of radius \(T\gtrsim R\). Each term has squared \(L^2\) norm \(O(T^{-2})\). Its Fourier transform for \(k/2<|\xi|<2k\) is \(O(T^{-1/2})\). In polar coordinates write the kernel as \(e^{ik|y|}\) times an amplitude with its first two angular derivatives \(O(T^{-2})\). The angular integral gains \(C T^{-1/2}\) by splitting off arcs of length \(T^{-1/2}\) at the two stationary points of the cosine phase and integrating by parts on the rest. The band \(||\xi|-k|<T^{-1}\) therefore costs \(O(T^{-3/2})\) in squared \(X\) norm. Outside it use the \(L^2\) estimate with multiplier \(O(\sqrt T)\). Summing the norms proves (4).

By (3) and (4) the pairing of \(S\sigma_R-\chi_R\) with \(V_R\) is \(O(R^{-1/8})\). That of \(\chi_R-1\) with \(V_R\) is \(O(R^{-1})\) by radial integration by parts, using the bounded total variation of the cutoffs and the \(O(r^{-1})\) radial amplitude with derivative \(O(r^{-2})\) after extracting \(e^{ikr}\) and including area. This proves local uniform convergence above the plane. The scattered term is even, so it also proves the lower-side limit. On each side the difference of totals has zero trace on all fixed planar patches for large \(R\) and solves the homogeneous equation. Odd reflection and interior estimates give convergence of all one-sided derivatives on compact sets, proving (2).

### 2. A small height modulation at large distance

Use \(z=x_3+L,\ y=x_\perp\), with \(L\) large. In these coordinates (2) is multiplied by \(e^{ikL}\). Choose a complex smooth function \(a\) compactly supported in a fixed annulus \(0<c<|v|<C\) in the transverse plane. Use bounded finite-dimensional families of such functions. Define
\[
 D(v)=\sqrt{1+|v|^2},\qquad
 h(y)=\frac{2}{L}\Re\{ a(y/L)e^{-ikL(1+D(y/L))}\}.
\]
In particular \(\|h\|_{C^j}=O_j(L^{-1})\) for fixed orders. We first calculate with a perturbed infinite plane and then use Step 1 at fixed \(L\). The outgoing corrections to the reflected wave in the plane calculation are defined using the Dirichlet half-space inverse on compact sources.

Flatten the graph by \((y,z)\mapsto(y,z+\psi(z)h(y))\) with a fixed smooth real cutoff \(\psi\) supported in \((-1,1)\) and equal to one near zero. The pulled-back weak operator is \(H_0+E_h\), where \(H_0=-\Delta-k^2\). For derivative matrix \(J\) of the change of variables the gradient matrix is \(\det J\,J^{-1}J^{-t}\), and the mass coefficient is \(-k^2\det J\). Thus \(E_h\) is supported in a strip patch \(P_L=\{cL<|y|<CL,\ |z|<1\}\). Applied to a field, it is a sum of functions and first derivatives of functions supported there with total coefficient \(L^2\) norms bounded by
\[
           C_1 L^{-1}\|u\|_{H^1(P_L)} .
\]
After subtracting its first variation \(E'_0[h]\), the same holds with \(C_1 L^{-2}\). These weak formulas apply separately on both sides, with zero-trace tests at the plane. Coefficients under the divergence are extended by zero. The constant does not depend on the patch area.

Denote the reflected Dirichlet inverse by \(T\). It maps such strip sources into \(H^1\) in the whole strip with a uniform bound by the coefficient norms. In fact the upper-side transverse multiplier kernel is
\[
 \frac{i}{2\gamma}
        (e^{i\gamma|z-z'|}-e^{i\gamma(z+z')}),\qquad z,z'>0 .
\]
In \(0<z,z'<1\) at bounded frequencies the difference removes the edge singularity. Up to one output and one input derivative are bounded there as well, allowing the bounded identity from the mixed derivative at the diagonal. At high frequencies the non-delta terms with a total of \(j\le2\) derivatives are bounded by
\(C|\xi|^{j-1}e^{-c_1|\xi||z-z'|}\), so integration in either variable gives a uniform bound. The lower side follows by reflection. From the patch to a fixed enlarged receiver ball near \(z=L\) the map is uniformly bounded into any fixed \(C^m\), by the image kernels with derivatives bounded by \(C_m/L\) and patch volume \(O(L^2)\). The reverse map from sources in \(H^{-1}_{\bar B}\) into patch \(H^1\) is likewise bounded, using a cutoff for the source pairing in a slightly larger ball.

With \(u_0=e^{ikL}(e^{-ikz}-e^{ik|z|})\), solve \(u=u_0-TE_h u\) first on the patch by a convergent Neumann series and then at the receiver. Here the norm of \(u_0\) on the patch is \(O(L)\). The output equals \(u_0-TE'_0[h]u_0\) up to \(O(L^{-1})\) in any fixed receiver norm. For a localized source in place of the plane the base patch norm is only \(O(1)\), and the reflected image is \(O(L^{-1})\) back at the receiver, so the perturbed inverse differs there from \(R_0\) by \(O(L^{-1})\) in the stated operator norm.

At the receiver the linear term for the plane is the upper half-space Poisson integral of \(2ik e^{ikL}h\). Indeed differentiate the flattening identity for the smooth local unperturbed solution: \(E'_0[h]u_0+H_0(\psi h\partial_z u_0)=0\) in each open half-space. Subtract \(\psi h\partial_z u_0\) from the pulled-back linear correction. The result is outgoing, has equation zero in the half-space and upper boundary data \(-h\partial_z u_0(0+)=2ik e^{ikL}h\). The Poisson formula follows by the half-space kernel above and uniqueness by odd reflection of the zero-trace difference. The subtracted term vanishes at the receiver.

Using \(P_z=-2\partial_z\Phi\), substitute \(y=Lv\) in this Poisson integral. On the annulus,
\[
 |(x_\perp-Lv,L+x_3)|=L D(v)+\omega(v)\cdot x+O(L^{-1}),\qquad
                    \omega(v)=(-v,1)/D(v).
\]
The expansion holds with all fixed receiver derivatives. The conjugate part of the real height produces the phase \(2kL(1+D(v))\) with no stationary point on this support, so its integral is \(O(L^{-1})\) by integration by parts. The other part gives the following total near the original origin:
\[
          p(x)- e^{2ikL} e^{ikx_3}
          +\frac{k^2}{\pi}\int
                \frac{a(v)}{D(v)^2} e^{ik\omega(v)\cdot x}\,dv
          +O(L^{-1}).                                             \tag{5}
\]
The coefficient follows from the leading Poisson amplitude
\(-ik/(2\pi L D(v)^2)\), the factor \(2ik\), the height amplitude \(1/L\) and area factor \(L^2\).

### 3. Choosing the controls and returning to finite smooth solids

Take \(L\) along positive multiples of \(\pi/k\). The integral term in (5), with arbitrary complex \(a\) in the fixed open annulus, is dense in restrictions of regular entire-space Helmholtz solutions on each fixed ball in every finite \(C^m\) norm. Indeed a continuous complex functional on that norm annihilating these integrals annihilates the plane at each \(\omega(v)\) by testing. Its evaluation on plane waves is analytic in the direction, hence zero on the whole sphere. Integrating against the spherical harmonics yields every regular spherical mode by the plane expansion. Their partial sums for an entire-space solution converge on the ball in the required norm: expand on a larger sphere of nonresonant radius, approximate its smooth trace by partial sums and solve the interior Dirichlet problem. Hahn-Banach proves the claim. If the target is axial, average \(a\) by rotations. Apply this to the constant and the finitely many linear coefficients of \(I_u-p+e^{ikx_3}\), with sufficiently small errors for the parameter ball. We get a real affine family \(a_u\). Choose a sufficiently large finite \(L\), so both the height and the two approximation errors have strict margins.

For this fixed \(L\), take the finite disk of Step 1 with \(R>2CL\), applying exactly the same diffeomorphism. On the fixed patch the disk inverse \(T_R\) converges in the operator norms needed for \(T_R E_h\) by Step 1. The same holds between the patch and receiver, using interior regularity off the source for the receiver and for the difference of the two inverses. The disk total for the plane converges on the patch by (2). Since \(\|TE_h\|\) on patch \(H^1\) is less than \(1/2\) for large \(L\), the perturbed disk construction converges uniformly in the parameters by the same inverse series. The weak perturbation is supported strictly over the disk. Pulling back changes no source at the receiver or incident and radiation conditions at infinity. This proves both approximations with strict margins for one sufficiently large finite perturbed disk.

For clarity we justify replacing the screen by a smooth solid and keeping the source norm. Use thin smooth rotational solid balls containing the closed disk in their interiors, in neighborhoods of the disk shrinking to it, flat on the upper side at \(z=\delta\) on \(|y|<R/2\), with \(\delta\downarrow0\). For example revolve two horizontal segments at heights \(\pm\delta\) from the axis to radius \(R+\delta\) joined by a smooth outward turn of size \(O(\delta)\), obtained by turning the tangent through \(\pi\) with a symmetric positive smooth curvature bump flat at the endpoints and rescaling to vertical span \(2\delta\). Apply the flattening diffeomorphism from the flat to the perturbed geometry.

Here are details of convergence at fixed finite \(R,L\). On a large enclosing ball use \(H^1\) fields extended by zero through the solids with the exact outgoing sphere Dirichlet-to-Neumann condition on the outer sphere, using the incident-wave load there for the total. For a screen the corresponding closed space consists of functions of zero trace on the screen. After pullback, the spaces for the thick solids converge to the disk space in the following two senses. Weak limits have trace zero since the flat disk lies in every solid. Conversely functions vanishing near the disk are dense in that space. First truncate to bounded functions by truncating real and imaginary parts. A logarithmic cutoff near the boundary circle costs arbitrarily little in \(H^1\) for bounded functions: between distances \(\rho^2\) and \(\rho\) the gradient is \(1/(r|\log\rho|)\), with tube volume element bounded by \(C r\,dr\) after angular integration. Away from this circle use a partition and the ordinary zero-trace approximation in the two flat half-balls. The approximants belong to the thick spaces for small thickness.

The weak forms have a common Gårding inequality modulo the compact \(L^2\) norm. Indeed the metric coefficients are uniformly positive and bounded and the negative outgoing sphere map has nonnegative real part. The latter also follows from spherical harmonics: \(|h_l^{(1)}(t)|^2\) is \(t^{-2}\) times a polynomial in \(t^{-2}\) with positive coefficients for \(t>0\), by the finite Hankel formula (the coefficient of \(t^{-2j}\) in that polynomial is \((l+j)!(2j)!/((l-j)!(j!)^2 4^j)\)). Equivalently one can use the usual exterior sphere trace inequality. The zero-load limit problem has uniqueness by the imaginary flux and connected exterior, and existence follows from the coercive shift and compactness. For parameters converging in the compact ball the pulled-back forms converge in operator norm. Unbounded inverse norms would give normalized solutions with vanishing residuals, weakly converging along a subsequence to a solution of the homogeneous screen problem by the two space properties. Strong \(L^2\) convergence to zero then contradicts the inequality. Thus the inverses are uniformly bounded. The same weak limit argument with the actual load gives local convergence, smooth on fixed receiver sets by interior regularity.

For norm convergence in (1), take any sequence of unit-bounded sources and extract a weakly converging subsequence in \(H^{-1}_{\bar B}\). The thick and limiting screen solutions with these same varying sources have identical weak limits by the test approximation. Their difference solves the homogeneous equation near the enlarged receiver set, so compactness and interior estimates give convergence to zero in \(C^m(\bar B)\). This also proves uniformity over the parameters by subsequences. Continuity for fixed thickness follows by the continuous pulled-back forms and invertibility. The same local argument or reciprocity and the free singularity subtraction gives smoothness of the difference kernel. With sufficiently small positive thickness the solids meet (1), including the height and flat-patch requirements. Rotational invariance, when selected, was preserved at each step.
