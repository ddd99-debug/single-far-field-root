# Propagation of failure of real analyticity along physical conormal matches

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix \(k>0,d\in S^2\) and one such wall \(M\), with \(F=U,\ G=\overline U,\ a=\partial_nF,\ \rho=\bar a/a\) where \(a\ne0\), \(n\) pointing into the fluid. Write \(S\subset M\) for the closed set of points without a real analytic wall neighborhood. Use the following hypotheses locally on an open patch of \(M\).

* \(a\ne0\), and there is a smooth unit tangent field \(v(y)\) with an ordinary contact as specified in the appendix, near its frames. Thus \(Z=y+\lambda(n+i v)\) with \(\Re\lambda>0\), strict positive second variation at the only contact, chosen exterior continuations and a simple first ruling zero \(\lambda_*\).
* At this zero the ratio \(p=G_\lambda/F_\lambda\), defined locally also for nearby frames, satisfies
\[
       p(y,v(y))=\rho(y),\qquad \partial_\theta p(y,v(y))\ne0
\]
in tangent angle at fixed foot. Call this a matching patch. Its leaves are the integral curves in \(M\) perpendicular to \(v\).

The following conclusions hold.

1. \(S\) is saturated along the leaves in any matching patch. A connected leaf is either wholly in \(S\) or disjoint from it. The leaves are analytic space curves. Two matching patches with nonparallel selected directions at a point force an analytic wall neighborhood there.
2. At any point of a matching patch, in every tangent direction not parallel to \(v\), the pair extends holomorphically through **every** ordinary contact with the same geometric and access requirements, even without a ruling zero there. Thus at a point of \(S\) in the patch at most one unoriented direction can still have such continuation failures.
3. Suppose additionally that the marked roots in the matching patch come from a common complex graph, namely on the adjacent open side the local first zero hypersurface is a zero of the second field also, with this graph reaching the marked roots. Then \(d\arg\rho\) is nonzero along every leaf.
4. If \(S\ne\varnothing\) and **each** point of \(S\) has such a matching patch with common graph, one of the following holds.
   * \(S\) contains a simple closed analytic curve locally following the leaves. The pressure \(a\) is nonvanishing on it with nonzero winding about zero.
   * \(S=M\), the surface is a torus, and there is a smooth nowhere zero flow tangent to the leaves, with dense orbits and \(d\arg\rho\) strictly positive along the flow.

In particular, if \(\rho\) has a continuous real phase lift on \(S\), coverage of \(S\) as in part 4 implies \(S=\varnothing\). The coverage in part 4 is on open patches, not just the pointwise equality of two ratios on \(S\). No such coverage assumption is part of the general inverse problem.

## Proof

### 1. Two facts about analytic coordinates at the contact

By the appendix we can straighten the leaves near any chosen point with a smooth embedding \(X(u,r)\), first coordinate \(u\) a Euclidean projection, \(r\) constant on leaves, \(X_u\ne0\). Locally \(X\), its first derivatives, the normal and the physical conormal data extend holomorphically in \(u\) on a fixed small complex disk with uniform bounds in \(r\) on a real interval. Indeed the appendix gives analyticity into fixed finite smooth norms, and the local extensions agree by uniqueness. Shrink rectangles as needed.

For part 2 take the other direction \(v'\). For the corresponding target \(Z_0\), the source quantity \(Q=(Z-X)^2\) at the contact has
\[
               \partial_u Q=-2i\lambda\, v'\cdot X_u\ne0.
\]
Represent the fields by the plane and single layers of the true conormals (Green representation of the scattered fields and the plane, using zero total trace). The sign with \(n\) pointing to the fluid is minus the layer of the total pressure. Indeed the zero extension of the total has Helmholtz source \(a\,dS\) or \(\bar a\,dS\), and the outgoing or incoming fundamental solution has source minus the point mass. At an accessed contact this identity continues on the chosen kernel determinations.

Outside a small parameter rectangle centered at the contact the kernels are holomorphic on a neighborhood. In the rectangle use the uniform holomorphy of the densities and surface Jacobian in \(u\). Normalize \(Q\) by division by \(2\lambda\) with \(\lambda\) fixed at the contact, and for the initial targets \(Z=Z_0+s n\) use the estimate of Appendix B, also valid before coordinate rotation since \(v'\) is fixed at this foot. On the real rectangle the normalized quantity has modulus bounded below by a constant times \(s+|v'\cdot DX\,\Delta|+|\Delta|^2\) for \(\Delta\) the displacement from the foot in parameters, with \(DX\) evaluated there. Its real part is bounded below by
\[
        c(s+|\Delta|^2)-C |v'\cdot DX\,\Delta|^2 .
\]
This follows by strict positivity on the kernel of the real linear form, Taylor expansion and completing squares, since the linear term is purely imaginary. Its imaginary part is \(-v'\cdot DX\,\Delta+O(|\Delta|^2+s|\Delta|+s^2)\).

Deform the \(u\)-integration segment by adding an imaginary displacement \(i\tau\) of sign giving positive real variation, translating it a small fixed distance and including the two end connectors. Throughout the translation that real variation is at least \(c'|\tau|\) by the displayed derivative, with the change of the imaginary part bounded by \(C'|\tau|\). In particular a zero would require \(|v'\cdot DX\,\Delta|\le C''(s+|\Delta|^2+|\tau|)\), making the real part strictly positive on the small rectangle unless \(s=|\Delta|=|\tau|=0\). Hence for \(s>0\) this deformation preserves the integral with its continued roots by the one-variable Cauchy theorem for each real \(r\). The final contour also avoids the singularity at \(s=0\), including on the connectors where \(u\) stays away from the foot. By compactness the deformed formula is holomorphic on a neighborhood of \(Z_0\). The agreement for small \(s>0\) holds on an open neighborhood of each such shifted point by the same deformation, proving part 2.

We need a second fact. On a wall neighborhood already real analytic, the chosen direction of a matching patch is real analytic. Indeed the physical field and conormal are analytic there by analytic Dirichlet boundary regularity, working on a smaller patch. The preceding deformation works now at the selected contact too, choosing any analytic wall coordinate with first derivative not orthogonal to \(v\). It gives a holomorphic germ of the pair at that contact. This germ computes the actual nearby marked data, since the one-sided patch of targets is locally connected and the lifts are consistent. More explicitly the local minimum of signed clearance is smooth by the positive second derivative and has nonzero differential \(\Re((n+i v)\cdot dZ)\) by differentiation of the null equation at the minimizing point. All other circle points outside the minimizing neighborhood stay free. Thus one can shrink to a connected one-sided chart. Analyticity of the simple root and ratio in analytic real frame coordinates follows. The real analytic implicit function theorem on a real component of \(p-\rho\) with nonzero angle derivative now gives the assertion.

### 2. Analyticity propagates along a leaf

Consider one coordinate rectangle as above and a leaf \(r=r_0\) meeting an analytic wall neighborhood at \(u_0\). Near that point \(v\) is analytic by Section 1. Take an analytic transversal at \(u=u_0\) with analytic parameter \(t\), and use the smooth change of label \(r=r(t)\) along the whole rectangle, shrinking its transverse width. Locally at \((u_0,t_0)\) the embedding
\[
                        H(u,t)=X(u,r(t))
\]
is jointly real analytic, by the analytic flow theorem for the leaf direction normalized to have first component one. Elsewhere it is still holomorphic in \(u\) on a common connected complex neighborhood of any compact real subinterval including \(u_0\), uniformly bounded for \(t\) in a small real interval about \(t_0\). This uses only the smoothness of the relabeling.

Affinely rescale that real interval to \([-1,1]\). The cosine coefficients of \(H(u,\cos\theta)\) in \(\theta\) are uniformly bounded holomorphic functions of \(u\). On a small complex disk about \(u_0\) they decay exponentially in the index, by shifting \(\theta\) in a complex strip using the joint analyticity, after taking the real interval sufficiently small. This positive rate propagates to a complex disk about any prescribed point of the compact \(u\)-interval. Indeed along a finite chain of overlapping disks one applies Hadamard's three-circles inequality to pass from a small disk to a larger concentric disk compactly inside the domain, retaining a positive fraction of the rate at each step. On the final disk the series of the coefficients times the Chebyshev polynomials converges holomorphically for complex transverse variable near the midpoint, by \(T_j(\cos z)=\cos(jz)\) using a local inverse at the midpoint. The series equals \(H\) there on the real patch by its cosine expansion. The embedding is regular so the surface is analytic at the prescribed point. This propagates along a connected leaf by chaining rectangles over any compact subarc. The first assertion of part 1 follows, and the analyticity of the curves is in the appendix.

### 3. Two transverse directions

Project to the tangent plane at the given point, writing the wall as a smooth graph \(f\) in plane coordinates \(x\). For each of the two families the projected leaf chart \(x=x_i(u,r)\), its Jacobian with consistent sign, and \(f(x_i(u,r))\) are uniformly holomorphic in a small complex \(u\)-neighborhood for real labels \(r\). The transverse derivative in the Jacobian is covered by the finite-norm statement of the appendix. By transversality there are \(c>0\) and a fixed common plane disk on which for each real unit covector \(\omega\) at least one chart satisfies
\[
                  |\partial_u(\omega\cdot x_i)|>c
\]
throughout the preimage of that disk, with the same bound reduced by a fixed factor on a small complex neighborhood in \(u\). Choose smooth cutoffs \(\chi_N\) supported strictly inside this disk, identically one on a common smaller disk, bounded by one, with derivatives of orders \(j\le N\) bounded by \((C N)^j\). For example convolve an intermediate disk indicator with \(N\) normalized fixed smooth mollifiers rescaled to radius \(\epsilon/N\) with small fixed \(\epsilon\), assigning each derivative to a distinct factor.

For \(\xi=|\xi|\omega\ne0\) compute the Fourier transform of \(\chi_N f\) in the selected chart using \(s=\omega\cdot x_i\) on each leaf as first variable. One can shrink initially to small rectangles so the derivative has constant sign and uniform lower bound there whenever the chart is chosen for this \(\omega\). The inverse in \(u\) is analytic with uniform bounds on a complex radius independent of \(r,\omega\) near the cutoff support, by the derivative bound and the uniform holomorphic bounds. All factors in the transformed amplitude except the cutoff then have derivatives in \(s\) of order \(j\) bounded by \(C^{j+1}j!\). For the whole amplitude the order \(N\) bound is \((C' N)^N\). To see this at each point, use Taylor polynomials for \(\chi_N\) through degree \(N\) at the corresponding plane point. Composing these polynomials with the analytic plane coordinate functions gives exactly the required jets. On a fixed small complex disk their norms are at most \(C\exp(CN)\) by the derivative bounds divided by multi-index factorials. Apply Cauchy's estimate also including the analytic factors. Integration by parts in \(s\), with compact support, proves
\[
         |\widehat{\chi_N f}(\xi)|\le C\min(1,(C'N/|\xi|)^N).
\]
For derivatives of order \(j\) take \(N=j+3\) and integrate against \(|\xi|^j\) in the plane. This gives \(C^{j+1}j!\) bounds on the smaller disk by Fourier inversion and the elementary factorial estimate. Thus the wall is analytic, proving the rest of part 1.

### 4. Common graphs and the global alternative

At the root of a common graph \(dG=p\,dF\) as ambient complex covectors. On that graph \(dp\) is a complex linear differential on \(\ker dF\) in the smooth limit from the open side. For instance use the ratio of the two derivatives in any fixed transverse vector on a neighborhood, and take the one-sided jets. The physical angular and leaf derivatives are evaluations of this differential on their respective moving marked points. Indeed the ratio identities hold on the open part of the graph and pass with their tangential derivatives to the contact, by the simple-root implicit function theorem and the smooth one-sided jets in the appendix.

Set \(w=n+i v\). For a unit leaf direction \(e\) take \(\partial_\theta v=e\) at fixed foot. The complex linear forms \(w\cdot{}\) and \(e\cdot{}\) are coordinates on \(\ker dF\), since their joint ambient kernel is the line of \(w\) and \(F_\lambda\ne0\). The derivatives of \(Z_*=y+\lambda_*w\) along the angle and along the actual leaf are both killed by \(w\cdot{}\), using \(w^2=0\) and \(w\cdot e=0\). Their \(e\)-components are respectively
\[
            i\lambda_*,\qquad
            1+\lambda_* e\cdot dn[e]+i\lambda_* e\cdot dv[e].
\]
The ratio of the second to the first has imaginary part
\(-\Re(1/\lambda_*)-e\cdot dn[e]<0\). Indeed the circle has radius \(|\lambda_*|\), center \(y+\Re(\lambda_* w)\) and unit tangent \(\pm e\), so strict second variation is exactly the stated positivity of the sum. Both derivatives in the graph are therefore nonzero complex multiples of one another. Since \(\partial_\theta p\ne0\), the derivative of \(p\) along the selected leaf is nonzero. This is the derivative of \(\rho\), proving part 3.

Under the hypotheses of part 4 orient each local unit leaf tangent by the condition that \(\beta=d\arg\rho=\Im(d\rho/\rho)\) be positive on it. This gives smooth vector fields, agreeing on \(S\) wherever the charts overlap by part 1. Use a smooth partition of unity on a neighborhood of the compact \(S\), and a cutoff equal to one near \(S\), to extend the combined vector field to a smooth real tangent field on \(M\). On \(S\) it has unit norm with \(\beta\) strictly positive. Its complete flow preserves \(S\) in both time directions. In fact at a point of \(S\) the short local unit speed curve in the selected leaf stays in \(S\) by part 1 and solves this same ODE by agreement there. Use uniqueness and closedness of \(S\).

There is a nonempty compact minimal invariant subset in \(S\), by intersections of nested compact invariant sets. Apply Schwartz's minimal set theorem for smooth surface flows, in the form of [K. Ciesielski, On the Poincaré–Bendixson Theorem, Theorem 6.2](https://wydawnictwo.umk.pl/upload/files/OPEN%20ACCESS/LNNA/Proceedings%20of%20the%203rd%20Polish%20Symposium.pdf#page=57). The surface is compact connected smooth without boundary and the field is smooth. A stationary point in the subset is excluded. If the minimal set is the entire surface, then the surface is a torus, every orbit is dense and the second conclusion follows. Otherwise the minimal set is a periodic orbit. It is a simple closed curve, analytic in space by part 1, and its \(\beta\)-period is strictly positive. Since \(\rho=\bar a/a\), this period is \(-4\pi\) times the winding of \(a\). Finally any continuous real lift on the compact \(S\) would be bounded. Its change along an orbit equals the integral of \(\beta\) on the orbit by local lifts and continuity, and would grow at least linearly by the positive minimum on \(S\). This proves the final assertion.

### Appendix. Analytic leaves with the required finite transverse norms


# Analytic leaves on a smooth physical wall at persistent conormal matches

### Appendix statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix \(k>0,d\in S^2\). On a relatively open patch of any one true wall put
\[
   F=U,\quad G=\overline U,\quad
   a=\partial_n F\ne0,\quad b=\partial_n G,\quad
   \rho=b/a ,
\]
where \(n\) is the normal pointing to the fluid. Let \(v\) be a smooth real unit tangent vector field on that patch. Assume locally in frames near \((y,v(y))\) the following ordinary contact chart.

* There is a disk of finite parameters in \(\Re\lambda>0\). At \(Z=y+\lambda w,\ w=n+i v\), the circle \(\{x\in\mathbb R^3:(Z-x)^2=0\}\) avoids the material and meets its closure only at the indicated foot, with strictly positive second derivative of exterior signed distance in circle arclength. All squared norms on complex vectors are bilinear.
* Take the continuations of \(F,G\) to the adjacent open side \(Z+s n,\ s>0\) small, starting on the real own exterior through targets whose circles miss the closed material, with a consistent square root determination for both layer kernels. Use their limiting jets at \(s=0\). There is a simple root \(\lambda_*\) of \(F\) on the ruling inside this disk. With the root continued in the frame chart, define
\[
              p(y,v)=\left.\frac{G_\lambda}{F_\lambda}
                                      \right|_{\lambda_*}.
\]
* Along the chosen field \(v(y)\) assume
\[
              p(y,v(y))=\rho(y),\qquad \partial_\theta p(y,v(y))\ne0,       \tag{1}
\]
where \(\theta\) is unit angle in the tangent circle at fixed foot.

Then **every integral curve in the wall orthogonal to the chosen \(v\) is a real analytic regular space curve**. In a coordinate along the curve obtained by projection to a fixed Euclidean axis with nonzero derivative, its embedding is locally analytic with values in any prescribed finite smooth norm in a smooth transverse label, when the label is constant along these curves. The same holds for \(n,v,a,b,\lambda_*\), and each fixed finite ambient jet of the field pair at the marked root. In particular it holds at a simple common graph with a nonstationary angular multiplier as in (1). There is no claim here of transverse analyticity or that such a matching family is present for all real walls.

### Appendix proof

We give the details of the parameter argument. Its two cancellations take place at the real wall and at the nonreal contact separately. Both are needed for deformations that need not have any common graph.

### 1. Fixed coordinate covector and a deformation equation

Near a given point straighten the smooth line field perpendicular to \(v\). Take a first Euclidean coordinate \(u\) increasing along the oriented line and a smooth flow label \(r\) constant on these curves. Orient the label so the embedding \(X_0\) and the field satisfy
\[
     X_0=(u,f_0(u,r),g_0(u,r)),\qquad
     v\cdot dX_0=c\,dr,\quad c>0 .
\]
Use small rectangles with space to shrink, and deform the full embedding by smooth three-vector displacements compactly supported in the coordinate patch. For the varied \(X\) use the continued choice of normal and \(v\cdot dX=c\,dr\) with \(v\) unit tangent. Thus the coordinate covector is **fixed** in taking variations. Write \(\omega=(0,1)^t\). The metric \(g=(DX)^t DX\) gives
\[
      c=(\omega^t g^{-1}\omega)^{-1/2},\qquad v=c\,DX\,g^{-1}\omega.
\]
Use a closed rectangle \(Q\) of output points in the original open chart on which all data persist. By shrinking once, a single fixed small contour surrounds just the simple first root and stays separated from zeros on the contour. For each nearby embedding compute the physical pair on it, using the local continuations in the kernels from the base, and put
\[
                  B(X)=p_X-\rho_X
\]
on \(Q\), defined by the same formulas using \(X,x=(u,r),v_X\). Write \(Z=X+\lambda w\). No vanishing of \(G\) at the marked root of \(F\) on deformed walls is needed. On the base \(B(X_0)=0\).

The appendix gives the layer constructions, smooth contact values, ordinary shape derivative and high-regularity analytic dependence used here. For any fixed output \(C^j\) norm, \(B\) depends real analytically on the compactly supported increments in \(H^L\) for a sufficiently large fixed \(L\), by the appendix and simple-root integration of \(\lambda F_\lambda/F\) on the contour. One may shrink to a complex Banach neighborhood. For nonsmooth increments all mapping assertions below can first be made on smooth inputs with bounds, then extended by continuity on the indicated completions.

### 2. The two derivative cancellations

We prove, for real embeddings close to \(X_0\), an identity
\[
          DB(X)h=A_X\partial_u h+P_X h,                              \tag{2}
\]
where \(A_X\) is a smooth coefficient at smooth \(X\) and \(P_X:L^2\to L^2(Q)\) is bounded. The input is the full three-vector. Both the coefficient in \(C^0\) and the operator in this norm depend analytically on the increments in one fixed \(H^L\), increasing \(L\) by a fixed amount if necessary. At \(X_0\), \(P_{X_0}\) also maps \(H^m\) into \(H^m(Q)\) for every fixed integer \(m\ge0\).

First write \(V=n\cdot h,\ h_\parallel=h-V n\). Let \(\Lambda_\pm\) be the exterior normal derivative maps with outgoing or incoming condition respectively. At the foot the varied pressure for the first field is
\[
      \delta a=-\Lambda_+(a V)
                  +\nabla_M a\cdot h_\parallel+V\,\partial_n^2 F .
\]
Indeed the shape derivative at fixed position has data \(-aV\), and the variation of the normal has zero dot product with the normal gradient. The second field has the same formula with \(b,G,-\). The local terms are zero order in \(h\), and \( \partial_n^2 F=-(\operatorname{div}_M n)a\) by the equation and zero trace, likewise for \(G\). For \(\delta\rho\) the remaining terms are
\[
         a^{-1}\big(-\Lambda_-(bV)+\rho\,\Lambda_+(aV)\big).
\]
For the cancellation one may multiply the ratio by a cutoff extending it smoothly by zero from a larger output rectangle where \(a\ne0\). The part of \(bV\) away from that rectangle gives a bounded operator on \(Q\) by spatial separation in the principal term below.

Here are details of the order bound, including dependence on \(X\). In the appendix notation the normal trace of a combined layer consists of a common order-one part \(W\) given by at most one tangential derivative on each side of a single layer, plus operators of order at most zero. The two signs differ there by at most order zero, since the difference of the fundamental solutions is smooth. The Dirichlet inverses are \(2I\) plus \(L^2\to H^1\) bounded remainders analytically in these norms. Thus both \(\Lambda_\pm\) are \(2W\) modulo \(L^2\)-bounded maps. At a smooth base these remainders act at each integer Sobolev order as well. The commutator of \(W\) with a smooth scalar is order at most zero. Indeed one may commute the tangential differentiations individually, and commuting the single layer introduces a source-target difference vanishing to first order, giving order at most \(-2\) by the annular proof in the appendix (also for radial exponent zero at high frequency). All required bounds at the low level require only a fixed finite number of derivatives and are analytic in the high input norm. This proves the assertions for the foot response.

At the root write \(e=X_u/|X_u|\). Dotting \(\delta w\) with \(w,e\) gives
\[
       w\cdot\delta w=0,\qquad e\cdot\delta w=-w\cdot h_u/|X_u|.
\]
Consequently \(\delta w=\sigma w+\tau e,\ \tau=-w\cdot h_u/|X_u|\). Only the term \(\sigma\) may involve \(h_r\). In the derivative of \(p\) at fixed fields the part \(\sigma w\) cancels exactly. Scaling \(w\) scales the inverse root parameter reciprocally without changing the ratio. Equivalently the total displacement of the marked point, writing \(\dot F\) for the field response at fixed ambient target, is
\[
       \delta Z_*=h+\lambda_*\tau e
            -w\frac{\dot F+\nabla F\cdot(h+\lambda_*\tau e)}{F_\lambda}.
\]
The change of the explicit vector \(w\) in \((w\cdot\nabla G)/(w\cdot\nabla F)\) also annihilates \(\sigma w\). Differentiation in the direction \(e\) of the **vector** \(w\), including movement of the root with fixed fields and foot, gives \(p_\theta/i\) when the angular orientation is chosen by \(\partial_\theta v=e\). This follows by the complex linear jet rule, since changing the angle gives \(i e\). In particular
\[
                    A_X h_u=-\frac{p_\theta}{i\,|X_u|}\, w\cdot h_u .      \tag{3}
\]
The other terms involve pointwise multiples of \(h\), and at the marked target the values \(\dot F,\partial_\lambda\dot F,\partial_\lambda\dot G\), with smooth coefficients. At open-side shifts \(s n\) the same differentiation at fixed target is the response of the appendix with respective traces \(-aV,-bV\); the target drift includes \(s\delta n\) which drops out in the limit. For smooth variations one can pass derivatives through this limit by uniform holomorphic dependence or the integral bounds of the appendix. This justifies the chain rule with limiting jets. The low-norm assertion about field responses is proved next.

### 3. The unaveraged response at a fixed covector

It suffices to prove the fixed-target layer bounds on a slightly larger contour neighborhood for each \(\lambda\) near the marked disk, before composition with \(T_X^{-1}\). Cauchy integration then gives also one ruling derivative and evaluation at \(\lambda_*(x)\), using only products with smooth contour coefficients, analytic in the high space. Off the source diagonal the bounds are immediate. Use a local cutoff at the diagonal. With real source displacement \((a_1,a_2)\) in the \(u,r\) coordinates and \(q=Q_t/(2\lambda c)\) of the appendix, one has
\[
       q=-i a_2+O(|a|^2),\qquad |q|\ge c_1 (|a_2|+a_1^2),
       \quad a=(a_1,a_2).
\]
These bounds, with the exact fixed linear term, hold for small complex perturbations of \(X\). After incorporating all smooth factors the only nonintegrable kernel is \(q^{-3/2}\). In the limiting distribution this is
\[
             -2(\partial_{a_2}q)^{-1}\partial_{a_2}(q^{-1/2})
\]
as in the appendix. Thus the kernel is a sum of integrable terms and derivatives \(\partial_{a_2}(D q^{-1/2})\) with smooth compactly supported \(D\). The derivatives here act on products, including at the origin. There is no deletion of an undetermined point mass.

For completeness, localize \(D q^{-1/2}\) by a smooth dyadic partition for the dilations \(a=(\delta A_1,\delta^2 A_2)\), \(\delta=2^{-j}, j\ge0\), after a smooth outer part. For example use differences of nested cutoffs in \(a_1^4+a_2^2\). On the resulting fixed annulus the scaled kernel has \(C^N\) norm \(O(\delta^{-1})\) for any fixed \(N\), also with fixed base derivatives at fixed displacement. This follows from the exact linear term, Taylor expansion in displacement, the lower bound and the branch choice. The volume factor is \(\delta^3\). By integration by parts the Fourier transform in displacement of each such derivative of a product is bounded by
\[
  C_N\,\delta^2|\xi_2|(1+\delta|\xi_1|+\delta^2|\xi_2|)^{-N}.
\]
We differentiated the partitioned product as a distribution so the sum gives precisely the preceding kernel. These bounds sum uniformly for \(N>1\) by splitting at \(\delta^2|\xi_2|=1\), and the integrable terms need only the undifferentiated \(O(\delta^2)\) mass bound. Fixed base derivatives obey the same estimates. Fourier transformation also in the base point after a smooth cutoff equal to one on \(Q\) now gives a frequency kernel bounded by \(C_N(1+|\xi-\eta|)^{-N}\) for arbitrarily large fixed \(N\) at a smooth base. This proves all the stated Sobolev bounds and in particular the low bound for a fixed finite number of derivatives.

All estimates for the latter hold uniformly on a small complex ball of \(H^L\) increments, for \(L\) large fixed. Holomorphic dependence in operator norm follows by the bounds and scalar testing on smooth inputs and outputs. Indeed Cauchy's formula on each complex line gives locally uniformly bounded Taylor coefficients as operators by duality, and polarization gives the Banach power series on a smaller ball. This proves (2) with all asserted mapping properties. In particular there is no need for an average over the direction circle.

### 4. An analytic map with just one extra directional derivative

Choose the preceding \(L\) once, giving both the original \(H^L\) analyticity into \(L^2(Q)\) and the analytic coefficients of (2) in their stated low norms. The bounded derivative formula uses a full neighborhood of real embeddings. Differentiating (2) there in \(j-1\) slots and using analytic bounds at smooth bases near \(X_0\) gives
\[
  \|D^j B(X)[h_1,\ldots,h_j]\|_{L^2(Q)}
    \le C^{j+1} j!\,
       \big(\|h_i\|_2+\|\partial_u h_i\|_{L^2(Q)}\big)
                                \prod_{k\ne i}\|h_k\|_{H^L},          \tag{4}
\]
for any slot \(i\), by symmetry. Only a slightly enlarged output rectangle is needed in choosing the neighborhoods.

For an integer \(m>2L+4\) take the completion \(E_m\) of smooth vector increments supported in a fixed small closed rectangle \(Q_0\) strictly inside \(Q\), in the norm
\[
                      \|h\|_{H^m}+\|\partial_u h\|_{H^m}
\]
with zero extension. We claim that \(B\) is analytic on \(X_0+E_m\) near \(X_0\) into \(H^m(Q)\). Here simply asking for higher \(L\) after increasing the output norm would not suffice.

To prove this, on a slightly larger patch take real relabelings \(\chi_s(x)=x+\zeta(x)s\) for a fixed smooth cutoff \(\zeta=1\) near \(Q\), extended as identity and with small constant two-vector \(s\). By invariance under change of variables, locally on \(Q\),
\[
 D^j B(X_0)[h_1,\ldots,h_j](x+s)
      =D^j B(X_0\circ\chi_s)
             [h_1\circ\chi_s,\ldots,h_j\circ\chi_s](x).
\]
The chosen frame at the target is unchanged under this pure translation on the larger rectangle. For smooth real inputs the equality follows by relabeling the actual fields and their chosen markings before taking variations. The same holds for nearby real embeddings even if the determinations are specified by perturbation from the base, by continuous choice of the kernel branches. The formula can first be differentiated on smooth data by the high-space results of the appendix.

Differentiate up to \(m\) times in \(s\) at zero. The new slots coming from \(X_0\) are fixed smooth vectors supported inside the original chart with bounded norms depending on \(m\). Each original slot has been differentiated some number \(l_i\) of times with smooth multipliers, \(\sum l_i\le m\). At most one \(l_i\) exceeds \(m/2\). Apply (4) to the original slot with largest \(l_i\) as the low-norm slot. On \(Q\) its additional \(u\)-derivative is bounded by \(\|\partial_u h_i\|_{H^m}\) since \(\zeta=1\) there. The other slots have \(l_i+L\le m\). The number of terms is at most \(C_m(j+m+1)^m\), with the differentiated base slots of order at most \(m\); the factorial in (4) is at most \((j+m)!\). Thus for \(j\ge1\)
\[
     \|D^j B(X_0)[h_1,\ldots,h_j]\|_{H^m(Q)}
                     \le C_m^{j+1} j!\prod_i\|h_i\|_{E_m}.
\]
The Taylor series converges near zero in the required norms and represents \(B\) by the original analyticity into \(L^2\). This proves the claim.

### 5. Analytic dependence on a relabeling of the leaves

Restrict unknown increments to the closed real Hilbert subspace \(E'_m\) with first component zero. At \(X_0\), (3) acting on the two other components of \(\partial_u h\) is a real isomorphism to \(\mathbb C\) pointwise. Indeed the kernel of \(w\cdot{}\) on real vectors is the line of \(X_{0,u}\) with nonzero first component, and \(p_\theta\ne0\). On a sufficiently small fixed output rectangle the inverse is smooth and bounded in the needed norms. By (2),
\[
       \|\partial_u h\|_{H^m}
          \le C_m\big(\|DB(X_0)h\|_{H^m(Q)}+\|h\|_{H^m}\big)
                            \quad(h\in E'_m).
\]
The norms of the compactly supported derivatives can be taken on \(Q\). For all such increments \(\|h\|_{H^m}\le C_m'|\operatorname{proj}_u Q_0|\|\partial_u h\|_{H^m}\) by the one-dimensional Poincaré inequality on each derivative. We may take \(Q_0\) narrow enough for absorption, since the previous constants use the larger fixed patches. This gives a bounded left inverse \(J:H^m(Q;\mathbb C)\to E'_m\) of \(DB(X_0)|_{E'_m}\) by orthogonal projection onto the closed range and inversion there, taking real spaces.

Choose a smooth real cutoff \(\eta\) supported in the interior of \(Q_0\) and equal to one on a smaller rectangle about the point. For real \(s\) small the embedding
\[
                X_s(u,r)=X_0(u+s\eta(u,r),r)
\]
has \(B(X_s)=0\) throughout \(Q\). In fact the surface is unchanged, and the frame is precisely the old frame at the moved point since \(r\) is unchanged and the first coordinate change is increasing. This holds even where the cutoff varies. Its first component changes by \(s\eta\). The equation
\[
                  J B(X_0+s\eta e_1+h)=0,\qquad h\in E'_m
\]
with \(e_1\) the first coordinate vector has identity derivative in \(h\) at zero. By the analytic implicit function theorem its small solution is analytic in \(s\). The given smooth relabeling supplies that solution by uniqueness. Thus on the smaller rectangle the actual translates \(X_0(u+s,r)\) are analytic in \(s\) with values in the indicated Sobolev norm.

For any fixed desired finite transverse norm take \(m\) sufficiently large. Restriction at a fixed \(u\) and Sobolev embedding yield the asserted local analyticity. The other functions in the statement are analytic functions of the increments in sufficiently high Sobolev norms into each prescribed fixed finite smooth norm by the appendix and the formulas for \(v,n\) and the simple root. On the same relabeling these are their actual translates. This proves the result. A different Euclidean projection with nonzero derivative on a curve can equally be used as first coordinate from the start.

### Appendix. Physical operators and high norms

In the following estimates \(\nu=n,\ Y=(F,G)^t\), and the coordinate covector is the fixed one used above. Label a smooth ambient perturbation by \(h\), and put \(b_X[h]=-(n\cdot h)(a,b)^t\). All real charts use the original coordinate surface as the fixed parameter space. Only the chosen smooth chart is changed. Input orders for any fixed finite high-norm assertion may be increased as needed.


We use the combined layers
\[
 \mathcal L_\pm\varphi(Z)=\int_{\partial H}
    \big(\partial_{\nu_p}\Phi_\pm(Z,p)\mp i\Phi_\pm(Z,p)\big)
                                                 \varphi(p)\,dS_p,
 \qquad \Phi_\pm=\frac{e^{\pm ik\sqrt{(Z-p)^2}}}{4\pi\sqrt{(Z-p)^2}},
\]
with \(H\) here the currently parametrized solid and \(p\) the source. Denote their two exterior Dirichlet traces, pulled back to the fixed surface, by the diagonal operator \(T_X\). Use componentwise \(\mathcal L_X=\operatorname{diag}(\mathcal L_+,\mathcal L_-)\). Put \(\Pi=(e^{ikd\cdot Z},e^{-ikd\cdot Z})^t\) and compute the actual fields by
\[
          Y_X=\Pi+\mathcal L_X T_X^{-1}(-\Pi|_X).
\]
Use the layers on the fixed determinations also at all contacts. For nearby parametrizations it suffices to define the branch locally by the continuation of the kernels in the perturbations from the chosen one at the base. No global complex geometry for perturbed surfaces is required.

### A. Real boundary operators and dependence on the embedding

Here are the operator estimates we use. In a two-dimensional chart a compactly localized kernel in source displacement \(t=\rho\theta\) of the form
\[
                     \rho^{-\alpha} b(x,\theta,\rho),
                          \qquad 0<\alpha<2 ,
\]
with smooth polar amplitude has order \(\alpha-2\), its leading term obtained by taking the amplitude at \(\rho=0\). Indeed on dyadic annuli of radius \(s\le1\) a frequency derivative of order \(l\) of the symbol costs at most
\[
                     C s^{2-\alpha+l}(1+s|\xi|)^{-N}
\]
by scaling and integrating by parts on a fixed annulus. This holds with any fixed number of base derivatives. Summing gives the symbol bounds, and a factor of \(\rho\) gains one order. A homogeneous leading term may be transformed on the whole plane for its high-frequency symbol, since truncation away from the origin changes it by a rapidly decreasing high-frequency term by the same argument on outer annuli. For compactly supported symbols of order \(a\) the frequency kernel is bounded by \(C_N(1+|\xi-\eta|)^{-N}\langle\eta\rangle^a\) by Fourier transformation in the base variable. Thus the operator maps \(H^s\) into \(H^{s-a}\) by convolution bounds. Composition gives the product of leading symbols modulo one lower order: replace the outer symbol at frequency \(\eta+\zeta\) by its value at \(\eta\), using the frequency derivative for \(|\zeta|\le\langle\eta\rangle/2\) and rapid decay of the inner symbol in its base Fourier variable \(\zeta\) otherwise. All estimates at any fixed list of Sobolev orders require only finitely many derivatives of the amplitudes. We will also use them with amplitudes holomorphic in a parameter into a sufficiently high finite \(C^j\) space. The bounded linear operator estimates then give holomorphic dependence into the stated operator norms. Regular kernels away from the diagonal need just the elementary differentiated integral bounds.

By the usual single and double layer trace formulas, with our exterior normal convention, each diagonal entry of \(T_X\) is \(I/2+K_\pm\mp i S_\pm\), where the real boundary kernels of \(K_\pm,S_\pm\) have the preceding form with \(\alpha=1\). The jump \(+I/2\) on the exterior side of the double layer is the limiting plane kernel of mass \(1/2\), \(s/(4\pi(|t|^2+s^2)^{3/2})\), \(s\downarrow0\). The normal numerator in the on-surface kernel vanishes to second order. In polar coordinates the squared difference of embedded points is \(\rho^2\) times a function uniformly near a positive one, and the normal numerator is \(\rho^2\) times a smooth polar function by Taylor's formula. These factorizations depend holomorphically on \(X\) in arbitrarily large fixed finite norms by taking sufficiently many derivatives of \(X\). This proves analyticity of the trace operators on \(L^2\) and any fixed high \(H^s\) near the smooth undeformed wall.

At the real base the \(I/2\) plus compact operators are invertible. Indeed a null density is smooth by the order gain. The potential vanishes outside by radiation uniqueness and its interior trace is the negative density, by the double-layer jump. Its interior normal derivative satisfies a homogeneous impedance condition with coefficient \(i\) or \(-i\) by continuity of the double-layer normal trace and the single-layer derivative jump (interior minus exterior is the density). The imaginary part of Green's identity forces the trace to vanish. In particular the density is zero. The trace formulas used here are the classical Helmholtz jump relations; changing outgoing to incoming changes only a smooth kernel on the real surface. Invertibility on the indicated spaces follows by the Fredholm alternative and persists with analytic inverse on a small complex neighborhood by the Neumann series. At the smooth base \(T_X^{-1}=2I+\mathcal R\) with \(\mathcal R:L^2\to H^1\) bounded by the same order gain.

For completeness \(q_X\) is also analytic into any fixed finite smooth norm on increasing the input regularity. One way to see this directly is to use the identity, with \(N\) a fixed target normal and the source normal held outside the differentiations,
\[
 (N\cdot\nabla_Z)(\nu_p\cdot\nabla_p)\Phi
 = k^2(N\cdot\nu_p)\Phi
       -(N\times\nabla_Z)\cdot(\nu_p\times\nabla_p)\Phi .
\]
It follows from \(\nabla_p\Phi=-\nabla_Z\Phi\) and the equation away from the surface. Each component of \(\nu_p\times\nabla_p\) is a tangential derivative with zero surface divergence of its coefficient field (surface rotation of the gradient of a linear function). Transfer it to the density by integration by parts on the closed surface. At the target take the exterior limit with \(N=\nu\); the cross product differentiates the single-layer trace tangentially. This expresses the double-layer normal trace by single layers and at most one tangential differentiation on each side. The single-layer normal trace itself has a constant jump term and an order \(-1\) boundary kernel as before. These formulas and the incident term give the assertion by Sobolev embedding. For complexified embeddings they define the analytic extensions from real ones.

We also recall the shape derivative at fixed ambient position for a smooth real displacement \(h\), extended by zero. It is the radiating or incoming homogeneous solution of the corresponding sign with trace \(b_X[h]\). To justify differentiating up to the moving wall, extend the displacement to a smooth compactly supported ambient vector field and pull back by the identity plus the small displacement. On the fixed exterior the pulled-back total satisfies the constant Helmholtz equation plus a compactly supported small second-order perturbation, with unchanged Dirichlet trace. The difference from the base total is radiating or incoming and has zero trace. The fixed solution operator for compact sources with this boundary condition is bounded from \(H^s\) sources in a fixed compact region of the closed exterior to \(H^{s+2}\) on each fixed bounded subregion up to the wall, for fixed nonnegative integer \(s\). Indeed extend the sources across the smooth boundary by a bounded Sobolev extension with compact support, take the whole-space volume potential and correct its trace by the fixed Dirichlet solution. The local \(L^2\) bound follows from the integrable volume kernel and the fixed combined layer inverse on smooth enough traces (for the present use take \(s\ge4\)); the layer with bounded density is bounded locally up to the real wall by the integrable curvature remainder and the plane jump bound. The \(H^{s+2}\) bound follows by ordinary interior and smooth Dirichlet elliptic regularity, or by the same estimates for the volume potential and homogeneous correction separately. The perturbation maps this latter space back to the source space with norm tending to zero. A Neumann series on a fixed region containing the perturbation therefore gives differentiability of the pullback there in each required finite norm. Subtracting the material transport term gives the derivative at fixed position, whose boundary trace is \(-\nabla Y_X\cdot h\) as claimed since the total has zero trace. Away from the wall the differentiated layer formula at fixed \(Z\) agrees with this solution. It consequently agrees with \(\mathcal L_X T_X^{-1}b_X[h]\) on the indicated continuations as well: along each compact path of strict circle avoidance the same signs and differentiations of the layer are valid, and the identity propagates.

### B. Smooth traces and analytic dependence at contact

Use \(X\) for the variable embedding, \(t\) for a small source displacement in the real chart, \(Z=X(x)+\lambda(\nu+i v)+s\nu\), and let \(s\ge0\) tend to zero. Other source points off the small neighborhood of \(x\) have squared distances bounded away from zero by the compact single-touch hypotheses. Roots there depend holomorphically on small changes of the embedding, by taking the perturbation of their fixed determinations. Locally, at \(s=0\), put
\[
        Q_t=(Z-X(x+t))^2,\qquad
        q_t=\frac{Q_t}{2\lambda c}
               =-i\omega\cdot t+O(|t|^2).                             \tag{9}
\]
For \(\omega\cdot t=0\) the real part of the quadratic term is positive, uniformly on the compact charts. In fact it is
\[
       \frac{1}{2c}
       \left(\Re(1/\lambda)|DX\,t|^2-\nu\cdot D^2X[t,t]\right)
\]
at the real base. This is strictly positive for those nonzero \(t\) by the ordinary second variation: a real circle displacement \(p\) from the touching point satisfies \(\nu\cdot p=\tfrac12\Re(1/\lambda)|p|^2\), and its tangent there is perpendicular to \(v,\nu\). That identity follows from the circle equation by projecting \(\nu\) onto the circle plane.

For \(s>0\) we add \(s/c+O(s|t|+s^2)\) to (9). In a uniform neighborhood in the complex embedding variables we have
\[
                  |q_t|\ge c_1\big(s+|\omega\cdot t|+|t|^2\big).       \tag{10}
\]
Indeed the coefficient of the linear displacement is exactly fixed by the fixed covector formula, and the perturbation of the rest is small relative to \(s+|t|^2\). Near \(\omega\cdot t/|t|=0\) the real quadratic term has a fixed positive margin; outside such a neighborhood either \(s\) dominates the quadratic term or the imaginary linear term dominates the errors. This proves (10) after shrinking the charts. One may use the square root of \(q_t\) cut along the negative real axis, since whenever its imaginary part vanishes the real part is positive off the singular point by these same bounds, and include a fixed consistent sign and the factor \(\sqrt{2\lambda c}\). This gives the local lift at \(s>0\), up to a constant sign on a connected chart, and the corresponding limits. These statements also give uniform bounds for the perturbed formulas for real \(s\downarrow0\).

For the unaveraged combined layers against smooth densities, split the kernel into the analytic sine part and powers of \(Q_t\) times analytic functions from the cosine. The worst power is \(-3/2\). On a small displacement disk transfer one derivative in \(\omega\cdot\partial_t\) to smooth amplitudes by
\[
       q_t^{-3/2}=-2(\omega\cdot\partial_t q_t)^{-1}
                                      \omega\cdot\partial_t(q_t^{-1/2}).
\]
The denominator is uniformly nonzero. Insert a smooth cutoff in \(t\) first. Only an integrable singularity \(O(|t|^{-1})\) remains by (10), so all these operations from positive \(s\) have the asserted limits. Arbitrary fixed ambient derivatives at the base are treated by repeating the same integration by parts on the more negative powers. For fixed chart derivatives in \(x,\omega,\lambda\) write \(t=t_1\omega+t_2\omega^\perp\) before taking derivatives in the angular variable. At fixed \(t_1,t_2\) every positive-order parameter derivative of \(q_t\) in these variables is \(O(s+|t|^2)\) by the exact leading term. The same is true of variations in \(X\) after normalization. Thus differentiated integrands after transfer remain dominated by \(C|t|^{-1}\) in all fixed parameter norms needed, with appropriate fixed higher input regularity. The holomorphic dependence on \(\lambda\) for the entire disk follows by uniform convergence on subdisks. Uniformity for derivatives and small complex perturbations follows from the formulas by domination, using a small displacement region first, then ordinary convergence off it.

In particular the contact values, considered as maps of the embedding increment, are holomorphic into any prescribed finite \(C^j(x,\omega)\) on each circle after choosing \(M\) sufficiently large. This follows also by local boundedness on a complex Banach ball and the holomorphic dependence along lines given by the integral formulas and the analytic real boundary operators. This argument only differentiates smooth chart functions in their real parameters; it does not require holomorphic angular cutoffs or evaluating an arbitrary Sobolev input at complex coordinates. The denominator on each circle stays separated from zero. 


