# Proposition 318. Transverse uniqueness on arbitrarily small windows in the full coupled line space

## statement

In Proposition 315 replace the coefficient before averaging by an arbitrary \(Q\in L^2((0,\infty)\times S^1,dt\,dv/(2\pi))\). Put \(\zeta=\sqrt{t^2-2ikt}\), with positive real part, and use the linear map
\[
       (TQ)(x,r)=\int_0^\infty e^{-tr}
                       \fint_{S^1}e^{i\zeta(t)v\cdot x}Q(t,v)\,dv\,dt,\qquad r>0.
\]
The physical coefficient is \(Q_D=e^{i(k+it)b}F_D(\xi(t,v)/k)/(4\pi)\). At **any** one height \(r>0\) and on any nonempty open transverse patch, \(TQ\) determines \(Q\) uniquely, even without an outgoing assumption on this class. The conclusion also holds from values on any transverse set of positive area.

Thus for the translation \(H=D+\epsilon n\) of Proposition 317 at \(b=h_D(n)\), however small \(\epsilon>0\) within the collar reserve, the joint minimum squared coefficient norm to reproduce \(e^{-ikr}s_H(x+(b+r)n)\) at \(r=2\epsilon\) on an arbitrarily small open transverse window is **strictly larger** than \(\|Q_D\|^2\). In the independent line norms the same test can pass everywhere on the projected upper cap. This observation uses the fields of the two candidate bodies as a mathematical comparison, with the same incident plane.

## proof

The integral is analytic in real \(x\), with complex extension in \(|\Im x|<r\), since \(|\Im\zeta|\le k\) and \(\Re\zeta=t+O(1)\) for large \(t\). If its values vanish on the stated set they vanish everywhere. Applying all powers of the transverse Laplacian, together with powers of \(\partial_{x_1}\pm i\partial_{x_2}\), at the origin gives for each angular Fourier coefficient \(Q_m\), of either sign,
\[
          \int_0^\infty e^{-rt}\zeta(t)^{|m|+2j} Q_m(t)\,dt=0,\qquad j\ge0.
\]
Push \(e^{-rt}\zeta^{|m|}Q_m\,dt\) to both \(\zeta\) and \(-\zeta\), and add the two measures. This finite complex measure \(\mu\) has every polynomial moment zero by symmetry and the identities. It has an exponential moment in the real direction and bounded imaginary support. Hence \(\int e^{isw}d\mu(w)=0\) for all real \(s\), by holomorphic continuation in a strip from the Taylor series at zero.

The union of the two arcs is the graph \(Y=-kX/\sqrt{k^2+X^2}\) in \(w=X+iY\), possibly missing the origin, by squaring \(\zeta\). The Cauchy integral \(\int(z-w)^{-1}d\mu(w)\) vanishes above and below the strip \(|\Im z|\le k\) by integrating the Fourier identity with the corresponding decaying exponential on a half-line. Each complementary component of the full graph is connected and meets one of these half-planes. The Cauchy integral thus vanishes off the graph, and so as a locally integrable function since the graph has area zero. Local integrability follows by Fubini and integrability of the absolute reciprocal on disks. Its distributional \(\bar\partial\) equals \(\pi\mu\) by the planar fundamental solution, so \(\mu=0\). The positive branch is injective and disjoint from the negative branch for \(t>0\), giving \(Q_m=0\) almost everywhere. All the coefficients vanish, as claimed.

For the actual translation in the normal direction,
\[
              Q_H=e^{ik\epsilon(d\cdot n-1)} e^{\epsilon t}Q_D .
\]
The collar supplies exponential integrability as in Proposition 317. The coefficient \(Q_D\) is nonzero by the nonzero physical column, since if zero its entire upper scattered field would vanish. Thus its translated norm increases strictly and uniqueness proves the minimum assertion. A finite set of linear combinations of window tests also detects this strict norm gap, since uniqueness says the linear span of their representing vectors is dense.

# Proposition 319. A sharp loss of exponential decay for every least-norm coupled fit on a whole upper wall cap

## statement

Let \(D\) be a true body and \(n\) a real normal direction. Put \(h=\max_{\bar D} n\cdot y\). Suppose its wall is real analytic in neighborhoods of the points attaining this maximum. For all \(b<h\) sufficiently close to \(h\), put \(l=h-b\) and use \(T\) from Proposition 318. In its coefficient Hilbert space set
\[
 \mathcal N=\{Q:(TQ)(x,r)=0\ \text{whenever }r>0,\ x+(b+r)n\in\partial D\}.
\]
This closed subspace is infinite dimensional. Moreover
\[
        Q\in\mathcal N^\perp,\quad e^{\alpha t}Q\in L^2,\quad\alpha>l
                       \quad\Longrightarrow\quad Q=0.                 \tag{1}
\]
The bound is sharp for the subspace, since the vector representing evaluation at a highest point belongs to \(\mathcal N^\perp\) with every exponent below \(l\). The true \(Q_D\) of the unit plane has an exponent strictly larger than \(l\). In particular the minimum norm of coefficients fitting the **whole** prescribed scattered trace \(-e^{-ikr}p(x+(b+r)n)\) on this cap is strictly smaller than \(\|Q_D\|\).

These statements also apply whenever \(D\) is the higher body in a hypothetical match in a direction of unique support with nonzero conormal there. Indeed the lower body supplies an ambient analytic field across the support, and the true upper wall coincides locally with a regular real analytic zero graph. No assumption on lower walls or hidden chambers is used.

## proof

Here are details securing a uniform continuation collar for the Green sources in the argument. Choose a bounded open ball \(V\) of poles with closure strictly below the whole body, a positive distance away. Write \(G_D^+(X,y)\) for the outgoing Dirichlet Green function in the exterior with pole \(y\in V\), normalized by the incident \(\exp(ik|X-y|)/(4\pi |X-y|)\). The physical total and all these Green functions extend analytically through a uniform neighborhood of the support set. We include an estimate for this assertion to specify the dependence on the wall.

In each of finitely many analytic graph boxes flatten the wall by subtracting its graph from the last coordinate. The equation is \({\rm div}(A(s)\nabla u)+k^2 u=0\) with real uniformly elliptic analytic matrix depending only on the two tangential coordinates \(s\). The trace is zero on the flat side. Work in smaller nested half-boxes with dimensions bounded away from zero. The starting local \(H^1\) bounds are uniform, by continuity of the Dirichlet solution map on the smooth true exterior and smooth dependence of the lifted incident traces on the compact pole set. All fixed orders are smooth up to this wall by the ordinary local Dirichlet estimates.

For completeness, let \(E_j(R)\) denote the largest \(H^1\) norm of tangential derivatives of total order \(j\) on the half-box of size \(R\). For \(j\ge1\) and \(R'<R\) in the range of boxes,
\[
 E_j(R')\le C(1+(R-R')^{-1}) E_{j-1}(R)
           + C\sum_{i=1}^j {j\choose i} C_0^{i+1}i!\, E_{j-i}(R).
\]
Indeed the differentiated solution is zero on the flat side, with right hand side a divergence of the differentiated coefficient terms. Test with the solution times a squared cutoff, absorb half of the gradient bound by Cauchy–Schwarz, and bound its undifferentiated norm by \(E_{j-1}\). For each target order \(m\) take \(m\) equal shrinkages through a fixed margin. Induction gives \(E_j(R_j)\le C_1(C_2m)^j\) for \(j\le m\): after division the convolution is bounded by a geometric sum with ratio \(C_0/C_2\), since \({j\choose i}i!\le m^i\). Thus on the smaller fixed box \(E_m\le C^{m+1}m!\).

Solving the equation for the second normal derivative expresses it using derivatives of order at most two with at most one normal derivative and analytic coefficients of \(s\) alone. On a fixed smaller box one obtains for \(a\) tangential and \(j\) normal derivatives an \(L^2\) bound \(C_3 B^{a+j}L^j(a+j)!\). The preceding estimates give \(j=0,1\). For \(j\ge2\) apply \(j-2\) normal derivatives and the tangential derivatives to this expression. Terms with \(i\) derivatives on coefficients have at most \(a+j-i\) derivatives and strictly fewer normal derivatives on the field. After division by the proposed bound they cost at most \(C L^{-1}(C_4/B)^i\) by \({a\choose i}i!(a+j-i)!\le(a+j)!\). Taking \(B\) and then \(L\) large proves the estimate. Two more derivatives and Sobolev embedding give uniform analytic Taylor bounds up to the flat side. The power series at the wall therefore supply the stated extensions. In a smaller normal collar the extensions glue by identity on exterior overlaps, using the smooth tubular coordinates and the fact that germs agree near each wall point.

Cut the continued scattered fields off inside the body so they are unchanged near and outside the wall in those upper charts. Away from the charts the true layer representation can simply be kept by using the exterior field extended by zero there. More explicitly, use the true scattered field throughout the exterior, and on the interior side use a smooth cutoff of the continued scattered field supported in the charts and equal to one throughout the inner part with \(n\cdot X>h-\eta\), for some \(\eta>0\). Such a choice is possible since interior points this high must approach the maximizing wall set as \(\eta\downarrow0\). This piecewise distribution has compact Helmholtz source supported below or at \(h-\eta\). In the Green case retain the pole as well, applying this construction to the scattered part and adding the incident fundamental solution. The cutoff is used only for an equivalent source. No other boundary law has been introduced.

For \(l<\eta/3\) the resulting real far fields continued to \(\xi/k\) give coefficients \(Q_D\) and \(Q_y\) for the physical scattered field and the total Green field, respectively, with exponential weights for every \(\alpha<\eta-l\). Indeed the compact sources have finite distribution order, giving a polynomial factor times \(e^{(h-\eta)t}\) before normalization, since \(\Im\zeta\) stays bounded. The kernel identity of Proposition 315 applies by differentiating on the compact source, as \(r>0\) is separated from it. Each \(Q_y\) thus belongs to \(\mathcal N\). Finite lists of distinct poles give independent vectors by continuation from the upper half-space in the connected punctured exterior to their separate singularities. Continuity of individual evaluations at \(r>0\) makes \(\mathcal N\) closed.

Suppose now \(Q\) satisfies the hypotheses in (1). Define
\[
 W(Y)=\int_0^\infty\fint_{S^1}
       \overline{Q(t,v)}\,\frac{e^{i(k+it)b}}{4\pi}
                          e^{-i\xi(t,v)\cdot Y}\,dv\,dt .
\]
This is an incident Helmholtz solution throughout \(n\cdot Y<b+\alpha\), a half-space containing the entire closed body. On every compact subset one can differentiate to all orders under the integral by the strict exponential margin. Let \(s[W]\) be the outgoing exterior solution with trace \(-W\) on the true wall. The Green FF4 at \(\xi/k\) is the total at \(y\) of the incidence \(e^{-i\xi\cdot Y}\), by the real mixed reciprocity formula and analytic continuation. For the real formula apply Green's identity to the Dirichlet Green function and the total for the opposite incident direction, taking the pole value on a small sphere and the plane Wronskian at infinity. Both sides are holomorphic in the complex angular variable by compact sources and linear dependence of the outgoing solution on the incident trace. Consequently
\[
                      0=\langle Q,Q_y\rangle=W(y)+s[W](y)\quad(y\in V).
\]
The integral commutes with the outgoing solve since it converges with all boundary derivatives there. The half-space minus the closed body is connected: paths in the full exterior can be clipped at a plane strictly above the body and below the upper height limit. Hence \(W=-s[W]\) on the entire overlap. Gluing gives an entire outgoing solution, necessarily zero. At any real level below \(b\), the formula for \(W\) now gives a zero horizontal trace in Proposition 318 with coefficient \(\overline Q\), transverse argument reversed and a nonzero constant factor. Therefore \(Q=0\).

Finally a highest-point evaluation has coefficient modulus comparable for fixed point to \(e^{-lt}\), by boundedness of \(\Im\zeta\). This proves sharpness in (1). The true coefficient fits the cap by the true boundary condition. It cannot be orthogonal to \(\mathcal N\) by (1) and has nonzero trace, proving strictness of the minimum. For the matched-pair application, near a unique highest point strictly above the other support, the upper exterior collar is reached from the open half-space and hence from \(E\). The lower solution is regular across it and has the same exterior trace and gradient there. If the gradient is nonzero a real combination is a regular defining equation. This proves the stated local analyticity without any assumption on the rest of that body.

# Proposition 320. One correction strictly reduces the coupled cap norm in every orientation of a nonconvex body

## statement

Use the same \(T\) and coefficient norms as in Proposition 318. Suppose the original body \(D\) has nonconvex closure and its wall is real analytic near every contact with \(\partial K\), \(K=\operatorname{conv}\bar D\). Put \(h(n)=\max_{\bar D} n\cdot y\). There exist \(\eta>0\) and a single finite linear combination \(L\) of the far fields of outgoing Dirichlet Green functions of \(D\) with poles in \(\operatorname{int}K\setminus\bar D\) such that \(F_D+L\) fits the exact physical scattered trace of \(D\) on **all** caps \(n\cdot y>b\), simultaneously for every \(n\) and \(h(n)-\eta\le b\le h(n)\), and
\[
              \|Q_{F_D+L,n,b}\|^2 < \|Q_{F_D,n,b}\|^2 .
\]
Here \(Q_{F,n,b}= e^{i(k+it)b}F(\xi(t,v)/k)/(4\pi)\). The inequalities have a common positive gap. The poles are in genuine fluid of \(D\), so the corrected pattern is not being claimed as its true source-free response.

## proof

Choose an open pole ball \(V\) compactly contained in \(\operatorname{int}K\setminus\bar D\). Such a ball exists since the compact convex hull is the closure of its interior. The collar proof of Proposition 319 applies on the whole compact set \(\partial D\cap\partial K\). It gives equivalent compact distributional sources in \(\operatorname{int}K\), uniformly separated from \(\partial K\), for the true scattered field and all the total Green functions with poles in \(V\). In detail, in the material use only a cutoff of the continued scattered part in a thin neighborhood of \(\partial K\), retaining the whole true exterior scattered part and adding back each incident pole where applicable. All wall points at distance tending to zero from \(\partial K\) approach the analytic patch set. Thus the compact source has a uniform margin on every supporting plane. As a result the coefficients for these functions at \(b=h(n)\) have uniform exponential decay and are continuous in the frames, and the representation gives the claimed traces in a fixed slightly lower cap range. On the cap the total Green functions have zero trace.

Use \(Q_{D,n}\) and \(Q_{y,n}\) at \(b=h(n)\). For each finite complex linear combination \(Z\) of the Green far fields consider the real continuous function
\[
                  n\longmapsto\Re\langle Q_{D,n},Q_{Z,n}\rangle .
\]
If the resulting real linear subspace contains no strictly positive function, Hahn–Banach separation from the open positive cone and the representation of positive functionals on \(C(S^2)\) give a probability measure \(\mu\) annihilating it. Permitting both coefficients \(1,i\) gives complex annihilation against each \(Q_{y,n}\).

Average the incident \(W\) in Proposition 319 with \(Q=Q_{D,n}, b=h(n)\) over \(\mu\). Uniform exponential decay makes this averaged \(W\) an analytic Helmholtz solution in a convex open parallel neighborhood \(K_\sigma=\{\operatorname{dist}(\cdot,K)<\sigma\}\) of the whole hull. Reciprocity now gives \(W+s[W]=0\) throughout \(V\). The set \(K_\sigma\setminus\bar D\) is connected. Indeed paths in the connected own exterior can be retracted radially about an interior point of \(K\) onto a slightly smaller closed parallel body containing \(K\) in its interior, joining endpoints along the same rays outside the smaller body when needed. Thus continuation and gluing make \(W\) zero by entire outgoing uniqueness. Pairing the defining integral for \(W\) with the true compact source \(-q_D\,dS\) gives
\[
                0=-\int_{\partial D}W q_D\,dS
                      =\int_{S^2}\|Q_{D,n}\|^2\,d\mu(n)>0 .
\]
Each norm is nonzero by Proposition 315 and nontransparency. This contradiction proves existence of a finite \(Z\) with strictly positive real pairing at every \(n\). Compactness gives a positive minimum and a finite maximum squared norm of \(Q_{Z,n}\). Subtract a sufficiently small positive multiple of \(Z\) from \(F_D\), then use uniform continuity at nearby heights, to obtain the statement. The pole restrictions here are essential to the gluing argument.

# Proposition 321. Physical failure of the simultaneous coupled cap inequalities, even with no added sources

## statement

For each prescribed \(k,d\) there are true strictly nested test bodies \(A,B\), and also true crossing test bodies \(A,B\), having different FF4 and no common open piece of wall, with the following property. For each \(J=A,B\) there is one genuine body \(J_-\) at the very same incident plane. With \(b_*(n)=\min(h_A(n),h_B(n))\) there is \(\eta>0\) such that, simultaneously for all \(n\) and \(b_*(n)-\eta\le b\le b_*(n)\),
\[
   \|Q_{J_-,n,b}\|^2
          <\min\big(\|Q_{A,n,b}\|^2,\ \|Q_{B,n,b}\|^2\big).
\]
The coefficient from this one physical column fits the entire correct scattered Dirichlet trace of \(J\) on every part of its wall above \(b\) by the coupled formula of Proposition 318. In fact \(J_-\) and \(J\) have exactly the same wall there. The choice of \(J_-\) can depend on \(J\); the assertion does not supply a single field satisfying the two different hard boundaries. All bodies are smooth complete connected solids with connected walls and own exteriors. No point forcing is used.

## proof

We first calculate the low-frequency limit for a fixed smooth body \(D\) with analytic wall near its contacts with the boundary of its convex hull. In the definition of \(Q\) use auxiliary wavenumber \(\kappa\) and \(b=h_D(n)\). Let \(\mu_D\) be the positive static equilibrium charge in the normalization \(P_D(X)=\int(4\pi|X-y|)^{-1}d\mu_D(y)=1\) on \(\bar D\). Write \(\mathcal R_n\) for reflection in the supporting plane. Uniformly in \(n\) one has
\[
 \lim_{\kappa\downarrow0} \|Q_{D,n,h_D(n)}\|^2
             =\frac1{4\pi}\int P_D(\mathcal R_n y)\,d\mu_D(y).         \tag{1}
\]
Indeed the physical pressures tend smoothly to the static charge densities. For a fixed wall the uniform field estimate of Proposition 109 gives local uniform convergence of the totals to \(1-P_D\) on the fluid side. The difference has zero wall condition and solves the Helmholtz equation with forcing \(-\kappa^2(1-P_D)\) for the operator \(\Delta+\kappa^2\). Local boundary estimates on nested fixed collars give convergence in every fixed Sobolev order and then of the pressures in each smooth norm. At bounded \(t\) the layer formula now gives the limiting coefficient
\[
          -\frac1{4\pi}\int e^{-t(h_D(n)-n\cdot y)} e^{-it v\cdot y}\,d\mu_D(y).
\]
At large \(t\) the tangential integrations by parts of Proposition 315 on the wall hold before angular averaging, uniformly in the frames and \(\kappa\) near zero. This proves uniform convergence of the norms to those of the displayed coefficients.

To compute the norm square insert the extra factor \(e^{-\sigma t}\) with \(\sigma>0\) and integrate over \(t,v\). With \(a=2h_D(n)-n\cdot(y+z)+\sigma\) and \(u=|\pi_{n^\perp}(y-z)|\), the resulting kernel before the constant factor is
\[
             \fint_0^{2\pi}\frac{d\theta}{a+i u\cos\theta}
                             =(a^2+u^2)^{-1/2}.
\]
The imaginary part cancels, and integration of the real part uses \(s=\tan\theta\) on a quadrant. Letting \(\sigma\downarrow0\) by monotone convergence gives the kernel \(1/|\mathcal R_n y-z|\), proving (1).

Take a solid round torus \(D\), for example \((\sqrt{x_1^2+x_2^2}-3)^2+x_3^2<1\). Form \(D_-\) by a small nonzero smooth inward normal graph supported on a compact patch of the inner equator strictly inside the convex hull. Such a patch exists since the hull contains the cylinder of radius 3 and heights between \(-1\) and \(1\). The two bodies have identical support functions and walls in a uniform neighborhood of the hull boundary. A small normal deformation extended in a collar is an ambient diffeomorphism, preserving all the connectivity conditions.

For these two bodies the right side of (1) is strictly larger for \(D\) for **every** \(n\). By symmetry of the reflection kernel the difference is
\[
 \frac1{4\pi}\int (P_D-P_{D_-})(\mathcal R_n y)
                                   \,d(\mu_D+\mu_{D_-})(y).
\]
On \(G_D\) the potential difference is strictly positive by the maximum principle: it is nonnegative on the wall and positive on an open part where the smaller body has retreated, and both potentials decay. The reflected points are outside the larger body except at support points, where the difference is nonnegative. The charge of every open nonsupport patch is positive by the boundary point lemma. The gap is continuous in \(n\) by continuity of the potentials, hence uniformly positive. Fix \(\kappa>0\) small enough that the strict gap survives simultaneously in (1). This is a finite positive frequency choice.

At that fixed frequency the two fields have equivalent compact sources with a common positive interior margin from all supporting planes, by the collar construction of Proposition 320. Thus the gap persists on a uniform interval of heights on both sides of each common support height. It also persists on making a small translation or a small outward constant normal enlargement of the round torus and transporting the dent. For clarity, for the enlargement use the tori with minor radii \(1+\delta\) and the same small inward graph in their angular coordinates. The angular support of the graph remains uniformly away from the boundaries of the corresponding convex hulls. The physical fields depend continuously in smooth norms in fixed collar coordinates by the fixed-domain Dirichlet inverse as in Proposition 248. On the unchanged analytic portions of this family the analytic graph bounds and starting local solution bounds in Proposition 319 are uniform for small \(\delta\). Hence a uniform margin for the cutoff sources is available for the deformed family too. Their distributional orders and norms on fixed compacta are uniformly bounded by the construction. This supplies a common integrable exponential majorant at all nearby heights, so continuity of the true real-wall integral at bounded \(t\) gives the claimed persistence of the norm comparison.

Use \(D\) and a sufficiently small positive enlargement, or \(D\) and a small nonzero axial translate. Their dented versions supply the two fits. Take the displacement and then \(\eta\) so small that all tested caps avoid the dent and the tested heights remain in the common interval. The analytic upper representations give the true trace from the exterior by continuity. In the translated case the meridian circles cross transversely and translation changes the far field as in Proposition 317. In the enlarged case the annular gap has Dirichlet ground frequency tending to infinity: integration on normal segments gives a Poincaré constant \(O(\delta^2)\) in the squared-norm inequality, by uniform tubular Jacobians. Equal data would give in that gap a nonzero Dirichlet mode at the fixed \(\kappa\), by continuation of the smaller-body total and the trace from the outer exterior. This is impossible for small enlargement.

Finally dilate all the bodies by \(\lambda=\kappa/k\) to the prescribed \(k\), with the same \(d\). The totals at \(X\) become the old ones at \(X/\lambda\), FF4 is multiplied by \(\lambda\), and the coefficients at the new heights \(\lambda b\) are \(\lambda Q_{D,n,b}(\lambda t,v)\) by the defining formula. The squared norms scale by \(\lambda\). This proves every strict inequality and the stated geometric tests at the original plane.
