# Propagation of logarithmic growth on a collapsing characteristic graph

## Statement

Write \(Z_\pm=Z_1\pm i Z_2\) and \(a=\pm ik\) for \(k>0\). Consider a holomorphic Helmholtz correction \(S\) to the coefficient-one plane \(e^{a Z_3}\). The application is to either continued sign of an actual sound-soft total, with the third axis along the prescribed direction, arbitrary connected material, connected complete compact smooth embedded one-sided wall, connected own exterior and Sommerfeld normalization \(e^{ikr}F/(4\pi r)\) for the outgoing sign. Only the local solution on the specified determination is used.

Take scales \(R\to\infty,\ \delta\to0,\ M\to\infty\) with
\[
              R,\delta,M>0,\qquad R\delta/M\longrightarrow\lambda
                          \quad(0\le\lambda<\infty).
\]
They may run over a sequence or a continuous range. Use the coordinates
\[
                Z_-=R^2 l,\qquad Z_3=Rz,\qquad Z_+=\delta q,\qquad
                f_R=e^{-aRz} S(Z).
\]
On a domain of the two complex base variables \(X=(l,z)\), take the fiber disk \(|q|<D\), \(D>0\) fixed. Require that on each compact subset of the product, for all sufficiently large scales, the functions are holomorphic near that compact and
\[
                   M^{-1}\log |f_R|\le C_{\rm compact}.
\]
Suppose locally over **each** base point we have a holomorphic graph \(q=Q_R(l,z)\to0\) locally uniformly, with \(f_R(l,z,Q_R)=1\). This is the zero condition on the total. The graph may depend on the base neighborhood. Define the upper semicontinuous upper limit
\[
        J(X,q)=\limsup_{\substack{R\to\infty\\(X',q')\to(X,q)}}
                   M^{-1}\log|f_R(X',q')| ,
        \qquad H(X,r)=\max_{|q|\le r} J(X,q),\qquad 0\le r<D .
\]

* At \(r=0\), \(H(l,z,0)\) is nonnegative and is constant on every connected \(l\)-slice at fixed \(z\). Write it locally as \(\Phi(z)\).
* If \(\lambda=0\), each \(H(l,z,r)\) has the same independence of \(l\) for **all** \(0<r<D\). In particular this gives propagation of the largest growth even when the angular dependence on the disk persists.
* Suppose \(\lambda>0\). If at \(z_0\) a smooth real upper test of \(\Phi\) has nonzero differential, then for every compact product of closed base disks \(K=K_l\times K_z\) inside the base with nonempty interiors and \(z_0\) interior to \(K_z\), using the corresponding branch of \(\Phi\),
\[
        \liminf_{r\downarrow0}\frac1{\sqrt r}
           \sup_{(l,z)\in K}\big[H(l,z,r)-\Phi(z)\big]>0 .           \tag{1}
\]
Consequently, if the liminf is zero locally on such products at all points, \(\Phi\) is locally constant. An upper test means a smooth function touching from above in a neighborhood.

There is no hypothesis of uniform growth in \(q\) on the entire complex plane, or of angular independence of a scaled limit. One application to the axial chart is as follows. Use \(Z_-=W^2 b,\ Z_3=W bY,\ Z_+=b(1-Y^2)\), with \(b\) in a disk missing zero and the projection of the closed material. Use a fixed continuous leading square root on the wall for the chosen correction, of the form \(W\sqrt b\sqrt{b-y_1-i y_2}\) at a real source \(y\). A graph \(Y=1+O(|W|^{-\gamma})\), \(\gamma>0\), of actual zeros on this determination gives the required graphs whenever \(R^{-\gamma}=o(\delta)\) on the indicated charts. Here the graph is holomorphic on a fixed finite cover at infinity, with the bound on all local branches. Work where \(l,z\ne0,\ z^2/l\) is in the disk. Indeed
\[
 b=z^2/l+\delta q,\qquad W/R=\frac lz(1+\delta lq/z^2)^{-1/2},
 \qquad Y=(1+\delta lq/z^2)^{-1/2}.
\]
On dividing the graph equation by \(\delta\), the limit is \(-lq/(2z^2)\). Thus the small root exists by the circle count and implicit function theorem. A bound on \(M^{-1}\log|e^{-a Wb}S|\) on the chart gives the required bound since \(Wb/R=z+O(\delta)\). The conclusion gives no existence of these charts from an arbitrary real match. Original CB remains open.

## Proof

### Differential tests and disks

The function \(J\) is upper semicontinuous, locally bounded above and subharmonic on each complex line, allowing identically minus infinity. The last assertion follows by recovering a finite value with a sequence at nearby centers, using disk submeans on translates and reverse Fatou. In particular the upper limit at \(q=0\) is finite because the graphs give \(J(X,0)\ge0\).

The affine charts give exactly
\[
           (P_R+2aR\delta\partial_z) f_R=0,\qquad
       P_R=4\partial_l\partial_q+\delta\partial_z^2 .               \tag{2}
\]
Here the transverse part of the Laplacian is \(4\partial_{Z_-}\partial_{Z_+}\). Write \(p\) for the differential of a smooth real upper test in the convention \(dT=\Re(p\cdot d(l,z,q))\). At each finite upper contact,
\[
       4p_l p_q+2a\lambda p_z=0.                                     \tag{3}
\]
At a contact on \(q=0\) with \(J>0\) we also have \(p_l=0\).

Here are the details needed for the latter assertion. Make the contact strict by a positive centered quadratic. Take a recovering sequence and on a small closed ball maximize the normalized logarithm minus the test. Maximizers \(X_R^*\) in three complex variables converge to the center with normalized log tending to the contact value, by the upper limit and strictness. They are interior for late scales. Use the test differential \(p_R\) there and put
\[
       g_R(B)=e^{-M p_R\cdot B}\,
                    f_R(X_R^*+B)/f_R(X_R^*).
\]
On a fixed ball \(|g_R(B)|\le e^{CM|B|^2}\), with value one and gradient zero at zero. Let \(A_R\) be the symmetric matrix of \(P_R\), and \(\lambda_R=R\delta/M\). Then
\[
 (\partial_{v_R}+b_R)g_R=-P_R g_R/(2M),\qquad
 v_R=A_R p_R+a\lambda_R e_z,\qquad
 b_R=M(p_R^t A_R p_R+2a\lambda_R p_{R,z})/2 .
\]
Cauchy at radius proportional to \(M^{-1/2}\) gives \(b_R=O(1)\), proving (3). By commutation the coefficient of \(t^n\) in \(e^{b_R t}g_R(t v_R)\) is \((-1)^n(P_R^n g_R)(0)/[(2M)^n n!]\). For \(1\le n\le cM\) this is bounded by \(C_1^n\) by Cauchy at radii proportional to \(\sqrt{n/M}\), using \((2n)!/(n! n^n)\le2^n\) and bounded matrix entries. For larger \(n\) use Cauchy on a fixed small \(t\) circle to obtain \(e^{C_2 M}C_3^n\), again bounded by a fixed exponential in \(n\). Thus on a fixed small disk the whole sum stays within \(1/2\) of one. If the contact value is positive, shrink the disk so that \(|f_R(X_R^*+t v_R)|>1\) there for large scales. If \(p_l\ne0\), the limiting direction has \(q\) component \(2p_l\ne0\), so these disks hit the actual graphs near their centers by the one-variable circle count. This contradicts \(f_R=1\).

### Passing the contact rule to the central trace

The restriction to \(q=0\) may have an upper test without any given smooth upper test in three variables. We prove that every smooth upper test \(T(X)\) for \(u(X)=J(X,0)\) has \(T_l=0\) in the above differential convention. At \(u=0\) this follows from nonnegativity. Suppose at a point \(X_0\) of positive value we had \(T_l\ne0\).

On a fixed small closed base ball use tests
\[
                  T_s=T+s|X-X_0|^2,\qquad 1\le s\le2 .
\]
They touch strictly and their \(l\) differentials stay away from zero. Uniformly for these \(s\), as \(q\to0\) every maximizer defining
\[
           h_s(q)=\max_X\{J(X,q)-T_s(X)\}
\]
tends to \(X_0\), and \(h_s(q)\to0\), provided the lower bound \(h_s(q)\ge-o(1)\) holds. We will not need that lower bound. Instead replace \(h_s\) by
\[
     H_s(q)=\max\{\,h_s(q),\,\Re(p_0 q)\,\},\qquad
               p_0=-a\lambda T_z(X_0)/(2T_l(X_0)).
\]
These functions are locally bounded in both directions near zero, are upper semicontinuous and equal zero at zero. Maximizers for the first branch whenever active tend uniformly to \(X_0\) by upper semicontinuity and strict contact, so are interior. An upper test for \(H_s\) at \(q\) either has differential \(p_0\), or combines with \(T_s\) to be a full upper test for \(J\) at such a maximizer \(X\). In the latter case (3) gives its differential as
\[
            -a\lambda (T_s)_z(X)/(2(T_s)_l(X)).
\]
Its distance to \(p_0\) is at most \(C|X-X_0|\), uniformly in \(s\).

We give the quantitative improvement to a quadratic upper support. If a locally bounded upper semicontinuous function has all smooth upper test gradients bounded by \(B\) on a disk, it is \(B\)-Lipschitz on smaller concentric disks. To verify this on a smaller disk, maximize its value at \(q'\) minus \(N|q-q'|^2\) on a closed intermediate disk. For large \(N\) maximizers are interior by local bounds on that compactum, hence \(2N|q-q'|\le B\). Comparing the suprema at two points costs at most \(B|\Delta q|+N|\Delta q|^2\) in either direction. Subdivision removes the last term. Decreasing convergence of the suprema to the function follows from upper semicontinuity and the bounds. The same proof applies in several variables, and if only one partial differential vanishes identically on upper tests, the suprema are constant along that variable locally by subdividing segments parallel to it.

For fixed small \(r\) let
\[
 D_s(r)=\sup_{|q|<r}\{H_s(q)-\Re(p_0 q)\}.
\]
For \(1\le s'<s\le2\) any active first-branch maximizer at \(|q|<r\) has
\[
 (s-s')|X-X_0|^2\le D_{s'}(r).
\]
Apply the preceding Lipschitz bound after subtracting \(\Re(p_0 q)\), and take the supremum over smaller radii. We obtain
\[
                 D_s(r)\le C r\sqrt{D_{s'}(r)/(s-s')}.              \tag{4}
\]
Starting at \(s=2\), use successively \(s=1+2^{-j}, s'=1+2^{-j-1}\), \(j=0,1,\ldots\). The \(D_s(r)\) are bounded uniformly, and the factors from \(2^{(j+1)/2}\) are raised to powers \(2^{-j}\), with convergent product. The exponent on \(r\) tends to two. Hence \(D_2(r)\le C' r^2\) for every small \(r\). Taking \(r\downarrow |q|\) now gives the smooth upper test
\[
          T_2(X)+\Re(p_0 q)+C'|q|^2
\]
for \(J\) at \((X_0,0)\). Its nonzero \(l\) differential contradicts the disk conclusion. This proves the central trace assertion by the partial-variable version of the supremum argument and then connectivity.

### Positive radii when the first-order term drops out

Suppose \(\lambda=0\) and use \(V(l,z,t)=H(l,z,e^t)\) for \(t<\log D\). This is upper semicontinuous and locally bounded in both directions. For each \(l,z\) it is nondecreasing and convex in \(t\), with limit \(\Phi(z)\) as \(t\to-\infty\). These facts follow from upper semicontinuity at zero and the subharmonic annulus comparison with an affine function of log radius.

Take any smooth upper test for \(V\) at \((l,z,t)\). At equality to \(\Phi(z)\) the \(l\) differential vanishes by the lower bound \(V\ge\Phi\). At a value strictly above \(\Phi\) the test derivative in \(t\) is strictly positive. Indeed an upper support of a finite convex function at an interior point has derivative at least the secant slope from any earlier point. Take a maximizing \(q\) on \(|q|=e^t\), using the subharmonic maximum principle. Replacing \(t\) by \(\log|q|\) in the test gives a smooth upper test for \(J\) with \(p_q\ne0\). Equation (3) gives \(p_l=0\). Once again the partial-variable argument proves the desired constancy.

### The square-root bound

Let \(\lambda>0\) and let \(T(z)\) be the test in the statement. Suppose along a sequence \(r\downarrow0\) the supremum in (1) is bounded by numbers \(E_r>0\) with \(E_r=o(\sqrt r)\). Choose a point \(l_0\) interior to \(K_l\). Use a smaller closed base product centered at \(l_0,z_0\) with \(T\ge\Phi\) there and \(T_z\) bounded away from zero. On this product times \(|q|\le r\) maximize
\[
       J(l,z,q)-T(z)-|z-z_0|^2
             -C E_r |l-l_0|^2-2E_r|q|^2/r^2 .
\]
The maximum is nonnegative by the central point. Take \(C\) larger than twice the reciprocal squared \(l\) radius. Then the maximum is interior for small \(r\), with \(|z-z_0|\le\sqrt{E_r}\). The resulting smooth upper test satisfies
\[
           |p_l|\le C' E_r,\qquad |p_q|\le 4E_r/r,\qquad
                         p_z\longrightarrow T_z(z_0)\ne0.
\]
This is impossible in (3) since \(E_r^2/r\to0\). Thus (1) holds. The final local constancy claim follows from the upper test argument in the \(z\) variable.
