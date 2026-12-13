# Proposition 511. A quadratic onset at a maximal tilted value in a true room

## statement

Let \(U,H,f,m\) be as in Proposition 509, with \(U\) nontrivial. At any positive local maximum of \(r=|f|\) inside \(W\) the physical phase satisfies
\[
                 |\nabla\arg U| < K .
\]
In particular the gradient of \(\arg f\) there is nonzero. For the strict inequality we use the compact Dirichlet hypothesis on \(U\).

Suppose \(r\) has a unique global maximum \(M>0\) at \(x_*\), with strictly negative Hessian. Write \(z_*=f(x_*)=M\zeta\), \(|\zeta|=1\), \(t=\Im(\bar\zeta z)\), \(s=\Re(\bar\zeta z)\), and put
\[
 a(x)+i b(x)=\bar\zeta f(x),\qquad c=|\nabla b(x_*)|,\qquad
 B=-D^2a(x_*)\big|_{(\nabla b(x_*))^\perp}.
\]
Then \(c>0,\ B>0\). Near \(z_*\) the range of \(f\) is the side \(s\le h(t)\) of an analytic graph with \(h(0)=M,\ h'(0)=0\). The continuous function \(D_H\) is zero on the outside and has the joint limit
\[
       \lim_{\substack{(s,t)\to(M,0)\\s<h(t)}}
       \frac{D_H(\zeta(s+it))}{(h(t)-s)^2}
              =\frac{2\pi^2 m(x_*)c}{\sqrt{\det B}}>0 .              \tag{511.1}
\]
Its support has maximum modulus \(M\), attained only at \(z_*\). This conclusion holds for every admissible choice of \(\alpha\) at the given \(\beta\).

## proof

At the maximum let \(V=\nabla\arg U\) and use the weighted equation for \(r\) in Proposition 510. It gives \(|V|\le K\), strictly at a nondegenerate maximum. Here are details excluding equality also at a degenerate maximum. This is the real-drift version of the local test in native 71-DE11–12. If equality holds, write \(x_0\) for the maximizing point. Set \(g=\log(r/r(x_0))\) and \(\varphi=\arg U\) locally. Then
\[
 \Delta g=|\nabla\varphi|^2-K^2+2\beta\cdot\nabla g-|\nabla g|^2,
 \qquad
 \Delta\varphi=2(\beta-\nabla g)\cdot\nabla\varphi .
\]
Equality of the speeds gives \(D^2g(x_0)=0\) by the maximum and the trace. Suppose \(g\) has first nonzero homogeneous term \(G_j\), nonpositive and of even degree \(j\ge4\). Put \(P=\Delta-2\beta\cdot\nabla\). Applying \(P\) to the first equation gives
\[
                  P^2 g=2|D^2\varphi|^2+O(|x-x_0|^{j-2}).
\]
Indeed \(P\nabla\varphi=-2\nabla(\nabla g\cdot\nabla\varphi)\) and \(P|\nabla g|^2=O(|x-x_0|^{2j-4})\). The degree \(j-4\) term on the right is zero or a sum of squares, since the square has no terms below that degree. On the left the integral of \(\Delta^2 G_j\) on the unit sphere is \(j(j+1)(j-2)(j-1)\int G_j<0\), by twice using the angular Laplacian. This is impossible. Real analyticity now gives constant \(r\) locally. The displayed equations then give \(|D^2\varphi|^2=0\), hence a single complex exponential for \(U\) on this connected open component of \(W\). By analytic identity and continuity this contradicts zero boundary values on a bounded component. This proves strictness.

At the nondegenerate maximum \(\nabla a=0,\ \nabla b=M(V-\alpha)\ne0\). Moreover
\[
              D^2a=D^2r-M^{-1}\nabla b\otimes\nabla b
\]
there. In local orthonormal spatial coordinates use \(t=b(x)\) as the third coordinate and let \(y\) be the first two, tangent to its level at the center. The spatial Jacobian relative to \(dy\,dt\) is \(1/c\) at the center. The function \(a(y,t)\) has a unique nearby maximum \(h(t)\) in \(y\), analytically varying by the implicit function theorem. After translating to that maximum we can use analytic variables \(Y\) in which \(a=h(t)-|Y|^2/2\), with Jacobian \(1/\sqrt{\det B}\) for \(dy/dY\) at the center. Indeed the quadratic Taylor integral matrix of \(h-a\) is positive definite nearby and factors analytically by triangular square completion. Its factor acting on the translated variable gives the required coordinate. No other portion of \(\bar W\) maps into a sufficiently small target box by compactness and uniqueness.

In these real target coordinates the second derivative is
\[
                 \partial_s^2 D_H=2\pi(T_{tt}+2 A),
\]
with \(T\) rotated accordingly. The density of \(T_{tt}\) on the inner side is the integral around the unit circle of the smooth weight \(m|\nabla b|^2\) times the spatial Jacobian in \((Y,t)\), evaluated at \(Y=\sqrt{2(h(t)-s)}\,\omega\). This follows from the polar integral \(d^2Y=\rho\,d\rho\,d\omega\). It tends to \(2\pi m(x_*)c/\sqrt{\det B}\). The same computation gives bounded densities for both components of \(L\), with no measure on the graph. Therefore \(A\) is locally Lipschitz and zero at the graph, since it is constant on the neighboring unbounded complementary side and zero near infinity. More directly \(-\partial_s A=L_t\) and integration inward from the outside gives \(A=O(h(t)-s)\). The exterior side reaches infinity by increasing \(s\) locally until outside \(|z|\le M\).

Integrate the distributional second derivative twice from that side, where \(D_H=0\). The formula applies initially for almost every \(t\), then everywhere by continuity of the integrated densities and of \(D_H\). The coefficient tends to that in (511.1). No other point of modulus \(M\) can be in the support, since any such point outside the compact range lies in the unbounded complementary component. This proves the claim.

# Proposition 512. Every distinct equal pair has an uncancelled quadratic edge for almost every real exponential tilt

## statement

Use the actual two zero-extended totals \(U_j^0\) at a putative original match. For \(H\) of Proposition 509 use the signed difference
\[
 {\cal D}_H(z)=\int_{\mathbb R^3}
 \left\{K^2(|U_1^0|^2-|U_2^0|^2)
 -m\left(\big|\nabla|U_1^0/H-z|\big|^2-
          \big|\nabla|U_2^0/H-z|\big|^2\right)\right\}dx .
\]
The differences under this integral have bounded support. Let \(E'\) be the union of **all** joint-fluid components on which the totals agree. Let \(W_j=G_j\setminus\overline{E'}\), with \(V_j=U_j\) there and zero off \(W_j\).

If the bodies are distinct, on an open full-measure set of \(\beta\in\mathbb R^3\), for **every** associated \(\alpha\), \({\cal D}_H\) is continuous, compactly supported, and nonzero. Its maximal support radius is precisely
\[
        M(\beta)=\max_{j=1,2}\max_x e^{\beta\cdot x}|V_j(x)|.
\]
At this radius there is either one support point or two distinct points. Each is a one-sided edge as in (511.1), with positive sign for side 1 and negative sign for side 2. In the two-point case the two spatial maximizers coincide in an unmatched hidden fluid component. The points and their signs, on a small open set of tilts, determine the actual complex field of each winning side on a spatial open set. These conclusions do not assume smoothness of the boundaries of the hidden components.

## proof

Each component of joint fluid is open with boundary in the union of the two closed materials. Both continuous extensions vanish on \(\partial E'\), since on \(E'\) they coincide. The restrictions \(V_j\) are compactly supported Lipschitz functions: along each segment use the original gradient bound on the subintervals in \(W_j\) and the vanishing at their endpoints. They lie in \(H^1_0(W_j)\) by truncating their modulus away from zero, then using interior smooth approximation. Thus \({\cal D}_H=D_{H,1}-D_{H,2}\) with the two room potentials of Proposition 509, taking zero for an empty region. In fact the integrals cancel on \(E'\) and the extensions and their gradients are zero almost everywhere on their zero sets. A difference of the closed materials gives an open piece of one material inside the other's fluid by one-sidedness. That piece lies in the other's \(W_j\), where the field cannot vanish identically by connectedness of the own exterior and the plane at infinity. Hence \(M(\beta)>0\).

On \(\{|V_j|>0\}\) let \(b_j=\log|V_j|\), real analytic there. All maxima of \(b_j+\beta\cdot x\) are interior when that field is nontrivial. Except on a null set of \(\beta\), they are nondegenerate, since critical values of the smooth map \(x\mapsto-\nabla b_j(x)\) have measure zero. For this equal-dimension case one can cover compact subboxes by cubes of side \(\delta\); a cube meeting a singular derivative has image in a box of dimensions \(O(\delta),O(\delta),O(\delta^2)\) by Taylor expansion at that point. Sum over \(O(\delta^{-3})\) cubes and exhaust the open set. The compact maximum set at each such parameter is finite. Its members persist analytically as local maxima, and for nearby parameters all global maxima lie among these branches by compactness. On each branch \(x_j(\beta)\), the gradient of the maximal log value along the branch is \(x_j(\beta)\), and the map to this point has invertible derivative by nondegeneracy.

Consequently ties of distinct spatial branches are null, since the value difference has nonzero differential there. Use countably many parameter neighborhoods. Where the two winners coincide spatially and also \(V_1(x)=V_2(x)\), the point must lie in a joint fluid component outside \(E'\). The difference of the analytic fields there has a null zero set. Indeed a nonzero real analytic function has its zeros covered by countably many regular level patches of its derivatives, classifying a point by its first nonzero Taylor order. Apply this to a nonzero quadrature on each component. The local diffeomorphisms \(\beta\mapsto x_j(\beta)\) preserve these null exceptions. Finally, ties of the winning *values of the log modulus* between sides may be confined to a null set of parameters or may persist on an open set. On each analytic chart remove the zero set of any such difference that is not identically zero. The remaining good properties are open, and the union of the resulting charts has full measure.

By Proposition 511 the support at radius \(M\) consists on each winning side of the one value \(V_j(x_j)/H(x_j)\). Equal radii in an open tie give the same spatial point by differentiation, and these complex values differ by the preceding exclusion. Consequently near each such point the other potential is zero, and its quadratic edge cannot cancel. To recover the actual open germ, the derivative of \(\log M(\beta)\) supplies the spatial point, and multiplication of the signed edge location (identified by the sign of the coefficient) by the known \(H\) there gives the complex value. The points vary over an open set. One can choose \(\alpha\) smoothly on a small chart away from \(\beta=0\).

The formula uses the spatial integral over the full hidden and private fields. Even determining agreement of the potentials on the unbounded complementary region of their target supports, where their difference is identically zero, would not determine their boundary edges.
