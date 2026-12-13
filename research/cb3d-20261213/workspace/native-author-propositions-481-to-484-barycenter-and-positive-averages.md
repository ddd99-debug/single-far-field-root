# Proposition 481. A uniformly separated family of simultaneous supporting points over every interior transverse barycenter

## statement

Let \(Q\) be any nonempty connected component of \(G_j\setminus\bar E\) for a distinct original match. Use the true field \(U_j\) there, including its own values in any common hidden fluid. For \(e\in S^2\) write \(x=y+ze\), \(y=\pi_e x\in e^\perp\), and
\[
        g_\theta(x)=\Re\big(e^{-i\theta-ikz}U_j(x)\big).
\]
Fix \(\epsilon>0\). For **every** \(e\) and every \(b\) in the planar convex hull of \(\pi_e\bar Q\) at distance at least \(\epsilon\) from its boundary, and every real \(|s|\le s_0\), there exist \(\theta\), \(p\in e^\perp\), and a probability measure \(\sigma\) on at most four points of \(\bar Q\) such that
\[
\begin{split}
 &\operatorname{supp}\sigma\subset
     \arg\max_{x\in\bar Q}\{g_\theta(x)+s z+p\cdot(y-b)\},\qquad
               \int y\,d\sigma=b,\\
 &\int g_\theta\,d\sigma\ge c,\qquad
     \int\left|x-\int x\,d\sigma\right|^2d\sigma\ge c,\qquad |p|\le C .
\end{split}                                                        \tag{481.1}
\]
The constants \(s_0,c>0,C<\infty\) are uniform for this \(Q,U_j,k,\epsilon\). At least one supporting point lies strictly in the fluid within \(Q\). The conclusion permits other points on any part of its boundary. The demodulation by \(e\) is just a mathematical operation on the actual physical solution.

## proof

This uses strict curvature at a maximum as in native 71-DE13, here with affine tilts. We give the argument including the global necessity of separated contacts.

On \(Q\) the trace is zero everywhere and the field is continuous on the closure. Every \(g_\theta\) takes positive values. Otherwise the nonzero values of \(e^{-i\theta-ikz}U_j\) lie in a closed half-plane with edge through zero, so on each nonzero component the phase of \(U_j\) lifts to a bounded smooth real function \(\beta\). Indeed use one argument branch around the closed semicircle and add \(\theta+kz\). For \(r=|U_j|\), the current \(J=\Im(\bar U_j\nabla U_j)=r^2\nabla\beta\) is divergence free. Test it by \(\beta\) cut off to zero for \(r<\delta\) and to full value for \(r>2\delta\) on that component. The support is compact in the component, and the error is bounded by a constant times \(\int_{0<r<2\delta}|\nabla U_j|^2\), tending to zero. This forces \(\nabla\beta=0\). A constant real quadrature of \(U_j\) would vanish on an open set, hence throughout the connected own exterior, impossible by the plane at infinity. The field is nonzero somewhere by the same continuation. Compactness in \((e,\theta)\) gives a uniform positive lower bound for \(\max g_\theta\).

For each \(\theta,e,b,s\) maximize \(\int (g_\theta+s z)\,d\sigma\) over all probabilities on \(\bar Q\) of transverse barycenter \(b\). Call the maximum \(M\). The barycenter constraint can keep a fixed fraction \(\eta>0\) of the mass at an unconstrained maximizing point of \(g_\theta\), uniformly in the indicated parameters. The remaining prescribed barycenter differs from \(b\) by at most \(\eta\,\operatorname{diam} Q/(1-\eta)<\epsilon\), and can be obtained from points of \(\partial Q\) where \(g_\theta=0\). In fact the convex hull of the projected boundary is the whole projected convex hull, by taking endpoints on lines parallel to \(e\). Thus for sufficiently small \(s_0>0\) every optimizer satisfies
\[
                         \int g_\theta\,d\sigma\ge c_0>0.            \tag{481.2}
\]
There is a supporting plane to the upper convex hull of the points \((y,g_\theta(x)+sz)\) at \((b,M)\). Its last normal component is strictly positive since \(b\) is interior, using a supporting plane from above. Equivalently
\[
             M=\min_{p\perp e}\max_{x\in\bar Q}
                       (g_\theta+s z+p\cdot(y-b)).
\]
Minimizing \(p\)'s are bounded by a uniform constant, since the linear term has maximum at least \(\epsilon|p|\) and the other terms are bounded. Every optimizer is supported where the displayed bound is attained. The value \(M\) varies continuously with all parameters, by this formula and compactness in local orthonormal coordinates. The equilibrated mean heights \(\int z\,d\sigma\) of the optimizers constitute a nonempty compact interval for each \(\theta\), and these intervals have closed graph.

Suppose that the largest variance among optimizing measures over all \(\theta\) tends to zero along a sequence of admissible \(e,b,s\). Pass to limiting parameters, and take a Hausdorff limit \(T\) of the compact graphs of mean heights over the circle. It projects onto the circle and has interval fibers. To verify the latter, on a closed arc the restricted graph at any stage is connected, since a separation into compact pieces would separate either a fiber or the base arc. Two approximating points tending to different heights over the same angle can thus be joined in the sense that all intermediate heights occur over the short arc between their angles. This proves the assertion in the limit.

Every \((\theta,z)\in T\) represents a single-point optimum at \(x=b+ze\). Indeed extract weak limits of the corresponding probabilities, using continuity of the objective and value and their vanishing variances. By (481.2) every such \(x\) belongs to \(Q\). A fiber cannot contain a nontrivial interval, since \(g_\theta(b+ze)+s z=M\) there would continue on the full connected open segment in \(Q\) by real analyticity. At both finite endpoints \(g_\theta=0\), which would force the entire affine function \(g_\theta\) on that interval to be zero. Consequently \(T\) is the graph of a continuous periodic function \(z(\theta)\).

Put \(h_\theta=\partial_\theta g_\theta\). Then \(\Delta g_\theta=2k\partial_z h_\theta\), \((\Delta^2+4k^2\partial_z^2)g_\theta=0\). At each of the supporting points on this graph,
\[
                   \partial_z h_\theta<0,\qquad
                   \partial_z g_\theta=-s .                        \tag{481.3}
\]
For the strict inequality, the tilted \(g_\theta\) has an interior maximum in all three variables, so its Hessian is nonpositive. If the trace were zero the Hessian would vanish. The first nonzero homogeneous Taylor term after the constant would have even degree \(m\ge4\), would be one-signed, and would be biharmonic by the fourth-order equation, which also holds after the affine tilt. This is impossible: the spherical mean of that polynomial is nonzero, whereas applying the Laplacian twice to its rotational average multiplies its leading coefficient by \(m(m+1)(m-1)(m-2)\). Local constancy of the tilted function is also impossible, since on the vertical segment it would give the same forbidden affine profile. This proves (481.3).

On the vertical line at \(b\), \(z(\theta)\) maximizes \(g_\theta+s z\). In a neighborhood of any graph point \(\partial_\theta\partial_z g_\theta<0\). Two nearby angles \(\theta_1<\theta_2\) therefore satisfy \(z(\theta_2)<z(\theta_1)\). Indeed if the height increases, integrate the strict mixed derivative over the rectangle of the two angles and heights to contradict the two maximizing inequalities. If the heights agree, integrate at that height to contradict \(\partial_z g_\theta=-s\) at both ends. This would make a continuous periodic function locally strictly decreasing everywhere, impossible. The variance bound follows.

Finally, to reduce the support, keep the mean point of a measure with the required variance and maximize its second moment among probabilities on its compact supporting contact set with that same mean. The maximizing point of the convex hull of \((x,|x|^2)\) belongs to a face of dimension at most three, or the hull itself has that dimension or less. The elementary convex hull bound in that face gives at most four points, by deleting an affinely redundant point at each step. Their mean and optimality are unchanged and the variance has not decreased. This proves (481.1).

The separation concerns the complete family of *affine* tests with a barycenter constraint. It gives neither two contacts on the same individual vertical line nor two contacts of the untilted field.

# Proposition 482. A positive equation for all centered averages of the actual phased fields, through every switching contact

## statement

Use as \(V\) any one of the physical totals extended by zero, the common \(f\), or any of the omitted \(W_j\) (also restricted to one whole component and extended by zero). In the last three cases use a distinct original match. Regard complex values as real two-vectors. Take a linear subspace \(L\) of physical space of any dimension from one to three, a centered Gaussian probability \(dG_\tau\) of covariance \(\tau I\) on \(L\), and a probability \(\omega\) on the real unit circle with zero vector mean. These are tests on the one given field. Put \(g_\eta(u)=\eta\cdot V(u)\) and for \(\lambda>0\) define
\[
 A(x,\lambda,\tau)=\min_{\alpha\in L}
   \log\iint \exp\{\lambda g_\eta(x+y)+\alpha\cdot y\}\,
                                         dG_\tau(y)\,d\omega(\eta).
\]
The minimum is unique and the normalized weight there is a probability \(\mathbb P\) with \(\mathbb E Y=0\), writing \(Y=y\). For fixed \(\tau\), in distributions and almost everywhere,
\[
 (\Delta_x+k^2\lambda\partial_\lambda)A
       =\lambda^2\min_{c,T}\mathbb E
          |\nabla g_\eta(x+Y)-c-TY|^2 ,                              \tag{482.1}
\]
with arbitrary \(c\in\mathbb R^3\) and real linear \(T:L\to\mathbb R^3\). In addition
\[
             D^2_{L}A=\tau^{-1}I-(\mathbb E YY^t)^{-1}.              \tag{482.2}
\]
For the uniform circle law or any spanning \(\operatorname{supp}\omega\), \(A_{U_j^0}\ge A_f\). At any fixed \(x,\lambda,\tau\) this is strict exactly when \(W_j\) is not identically zero on \(x+L\).

## proof

The physical fields used are globally bounded and Lipschitz. Their first two derivatives on the individual open pieces are bounded for fixed geometry, by smooth boundary regularity on each own exterior, equality from \(E\), and the outgoing expansion on the free end. The cuts inside the own exterior are just smooth zero faces, with exposed transverse rims by reference 27. For these extensions \(V\) is zero at every actual cut. In the \(\eta\)-integral of \(\exp(\lambda g_\eta)\) both the constant value one and the gradient zero therefore match across every cut: the first moment of \(\omega\) vanishes. The integrated function has locally bounded distributional second derivatives with no surface part. One can integrate on each piece excising thin tubes about the exposed rims, whose surface areas tend to zero. Equivalently its gradient on each piece is Lipschitz with a uniform bound and extends by zero on the cuts. The same applies with fixed further smooth weights in \(y\) independent of \(\eta\).

The log integral \(M(x,\lambda,\alpha)\) before minimization is strictly convex in \(\alpha\), with positive definite Hessian equal to the covariance of \(Y\) under its weight of full spatial support. It is bounded below by \(\tau|\alpha|^2/2-\lambda\|V\|_\infty\), and is smooth in the parameters \(\alpha,\lambda\). Its first derivatives in \(x\) are locally Lipschitz, by the preceding cancellation and Gaussian integrability. Hence the unique minimum is characterized by \(M_\alpha=\mathbb E Y=0\) and the minimizer is continuously differentiable in \(x,\lambda\). With \(G=\nabla g_\eta(x+Y)\), at that minimizer the derivatives are
\[
 M_\lambda=\mathbb E g_\eta,\quad
 \Delta_x M=-k^2\lambda\mathbb E g_\eta
                   +\lambda^2\mathbb E|G-\mathbb E G|^2,\quad
 M_{x\alpha}=\lambda\mathbb E(GY^t).
\]
The second formula uses the true free equation inside each piece including the zero pieces. These expressions hold at almost every \(x\) simultaneously for bounded parameter ranges: for almost every \(x\), almost every \(y\) misses the cuts by Fubini. Difference quotients of the first derivatives of the circle integral are uniformly dominated and converge there inside each piece. This justifies substitution even for the \(x\)-dependent minimizer.

Differentiating the minimized expression subtracts
\(M_{x\alpha}M_{\alpha\alpha}^{-1}M_{\alpha x}\) from its fixed-parameter spatial Hessian, while \(A_\lambda=M_\lambda\). Completing the square for least squares regression on \(1,Y\) gives (482.1). To verify (482.2), use \(u=\pi_L x+y\) in the integral. Apart from the term \(|\pi_Lx|^2/(2\tau)\), the minimum becomes
\[
 \min_{\beta\in L}\left\{
 \log\iint e^{\lambda g_\eta(\pi_{L^\perp}x+u)+\beta\cdot u}
                      dG_\tau(u)d\omega(\eta)-\beta\cdot\pi_Lx\right\}.
\]
The Hessian of the minimized part along \(L\) is minus the inverse of the covariance of \(u\), proving (482.2).

Finally on every line or plane slice, \(U_j^0=f+W_j\) with pointwise disjoint nonzero sets. The circle integral of the exponential is at least one at every value by Jensen, strictly greater on nonzero values for a spanning law by strict convexity. Thus the integrand after circle averaging only increases on adding \(W_j\), for **every** tilt. If the slice contains a nonzero value of \(W_j\), a relatively open set does too. Test the two expressions at the minimizing tilt for the larger one to obtain strictness. This also proves the zero case. In particular for \(L=\mathbb R^3\) any nonempty omitted field increases the average at every point, even in the common exterior. No equality of these averages follows from the measured FF4 alone.

# Proposition 483. The limiting equation at a quadratic spatial cost and a uniform two-sided bound on the envelope Hessian

## statement

For \(V,L,\omega\) as in Proposition 482 put \(h(x)=\max_{\eta\in\operatorname{supp}\omega}\eta\cdot V(x)\ge0\). For \(t>0\) define
\[
 C_t^L h(x)=\sup\left\{\sum_i a_i
       (h(x+y_i)-|y_i|^2/(2t)):\ 
     y_i\in L,\ a_i\ge0,\ \sum_i a_i=1,\ \sum_i a_i y_i=0\right\}
\]
over finite sums. This is the quadratic upper compensated convex transform on each translate of \(L\), with coefficient \(1/(2t)\). Then \(C=C_t^L h\) obeys
\[
 \lambda^{-1} A(x,\lambda,t/\lambda)\longrightarrow C,\qquad
 \Delta_x C+k^2(C+t\partial_t C)\ge0,\qquad
                 D^2_L C\le I/t                                      \tag{483.1}
\]
with locally uniform convergence and distributional inequalities. In the full-dimensional case the following bounds hold at every fixed \(t>0\) in distributions, and \(C\) is \(C^{1,1}\) in space:
\[
              -(2/t+k^2\|h\|_\infty)I\le D_x^2 C\le I/t .            \tag{483.2}
\]
The inequalities cover all tied maximizers. The real positive part and the full modulus are useful variants. The full modulus is obtained with the uniform circle law. For a single positive part the zero-mean circle restriction may be bypassed as explained below.

## proof

First let \(h\) be any bounded Lipschitz function, of either sign. We use the elementary formula
\[
 C_t^L h(x)=\min_{p\in L}\ \sup_{y\in L}
                 \{h(x+y)-|y|^2/(2t)+p\cdot y\}.                   \tag{483.3}
\]
The right side is coercive by testing \(y=tp\) and is attained. The compact set of active \(y\)'s at a minimum contains zero in its convex hull. Otherwise a separating direction strictly decreases the supremum under a small change of \(p\), by compactness of all near-maximizers. Thus a convex combination of at most \(\dim L+1\) active points suffices, by eliminating affine dependence. This proves (483.3) and attainment in the original definition. If \(M\) is a Lipschitz constant then \(|y/t-p|\le M\) at each active point, by testing small increments in every direction. Taking the combination gives \(|p|\le M\) and \(|y|\le2tM\). In particular
\[
              h\le C_t^L h\le h+tM^2/2,                             \tag{483.4}
\]
and the operator is local on the radius \(2tM\) for functions with that Lipschitz bound. It preserves that bound in space and is locally Lipschitz in \(t>0\) by the variance formula in its definition. At differentiability in \(t\), every optimizing combination gives
\[
                     C+t C_t'=\sum_i a_i h(x+y_i).
\]
This follows by testing the same combination at neighboring costs on either side.

For the stated circle model put \(\alpha=\lambda p\) in Proposition 482. Dividing the log integral by \(\lambda\) gives, in the limit, the inner supremum in (483.3) with \(h\) as stated. Indeed on compact \(x,t,p\) ranges with \(t>0\) the exponent after division by \(\lambda\) is uniformly dominated outside a large ball by a negative quadratic in \(y\), and the Gaussian normalization has logarithm \(o(\lambda)\). On the compact part, a fixed sufficiently small neighborhood of any maximizer in \(L\times\operatorname{supp}\omega\) has mass bounded below uniformly before the exponential and Gaussian normalization, by compactness of the support and positivity on its relative neighborhoods. This proves locally uniform convergence. The minimizing \(p\)'s are bounded on those \(x,t\) ranges by completing the Gaussian square and bounding \(|g_\eta|\le\|V\|_\infty\). The first limit follows.

Write \(B=\lambda^{-1}A(x,\lambda,t/\lambda)\). By (482.1) and the chain rule,
\[
          \Delta_x B+k^2(B+\lambda B_\lambda+t B_t)\ge0 .
\]
Average with \(d\lambda/\lambda\) over \([R,2R]\) and divide by \(\log 2\). The derivative term in \(\lambda\) tends to zero by the proved convergence. The rest passes in distributions. The spatial upper bound follows from (482.2) or from the concavity of \(C-|x|^2/(2t)\) along \(L\), directly by the barycenter formula. The trace bound \(\Delta_x C\ge-k^2\|h\|_\infty\) holds first for almost every \(t\) and then for all \(t>0\) by continuity against spatial tests. In dimension three with full \(L\) subtract the upper bounds in two orthogonal directions to get (483.2). Mollifying gives bounded Lipschitz gradients on compact sets and hence \(C^{1,1}\) by passage to the limit.

For \(h=(P V)_+\) with \(P\) any real unit projection, use selectors \(P\) and the zero functional with equal weights. The unintegrated value after averaging is now \((1+\exp(\lambda P V))/2\); for signed \(PV\) it can have a wall term of either sign. Instead apply the positive calculation to the scalar \(v=(PV)_+\) itself with the two selectors \(+1,-1\). The weight after averaging is \(\cosh(\lambda v)\), a \(C^{1,1}\) function of the real \(PV\), with zero first derivative at zero. On each smooth fluid piece its weak Laplacian obeys exactly the formula used in Proposition 482 with gradient \({\bf1}_{PV>0}\nabla PV\) for \(v\). Indeed smooth the scalar function, use the chain rule and pass by bounded second derivatives, using \(\nabla PV=0\) almost everywhere on the zero set. There is no wall term, and the same proof applies. This gives (483.1)–(483.2) for the positive part.

For terminology the upper transform is that of K. Zhang, *Compensated convexity and its applications*, paper_id doi:10.1016/j.anihpc.2007.08.001, Definition 1.1, restricted to the affine plane in question. No regularity or locality theorem about that transform is needed here.

# Proposition 484. Pressure from the volume alone of the sets where a signed upper envelope separates

## statement

Use any real unit projection \(P\) and \(g=PV\), for any of the physical zero extensions in Proposition 482. Use the **signed** function in (483.3), with \(L=\mathbb R^3\), replacing \(|y|^2\) by \(y^t M^{-1}y\) for a fixed positive definite symmetric matrix \(M\). Write \(C_{t,M}\) for the operator, \(R_t=C_{t,M}g-g\ge0\). Let \(\Sigma\) be the one-sided zero faces of the extension, \(\nu\) pointing into the field, \(q\) its complex conormal in that direction. For one individual total \(V=U_D^0\), \(\Sigma=\partial D\); interior smooth zero sheets are not cuts. For every \(p\ge0\), as measures with a fixed compact support for small \(t\),
\[
 \frac{R_t^p}{t^{p+1}}\,dx\ \rightharpoonup\
        \frac{(\nu^t M\nu)^{p+1}(Pq)_+^{2p+1}}{8^p(2p+1)}
                                      \,dS_\Sigma .                 \tag{484.1}
\]
Here \(R_t^0\) means the indicator of \(R_t>0\), even at \(p=0\). In particular the scaled volume of strict separation gives the positive projected pressure measure, and subtraction for the two signs gives the signed projected pressure. For the individual total and \(M=I\) put \(P_1=\Re\), \(P_2=\Im\), and denote by \(\Lambda_{j,\pm}(t)\) the separation sets for \(\pm P_jU_D^0\). Then in every smooth spherical norm
\[
 F_D(\theta)=
 -\lim_{t\downarrow0}\frac1t\sum_{j=1}^2 i^{j-1}
       \int e^{-ik\theta\cdot x}
             ({\bf1}_{\Lambda_{j,+}(t)}-{\bf1}_{\Lambda_{j,-}(t)})\,dx .
                                                                    \tag{484.2}
\]
This is the full FF4 normalization. The individual activation sets are tests of the complete extension and are not presumed observed.

## proof

First take \(M=I\). By the locality in Proposition 483 only displacements of size \(O(t)\) contribute to an optimum. Off a tube of that thickness about the cuts, the field is smooth with bounded Hessian on the entire testing ball. The tangent plane plus the upper quadratic then dominates there and \(R_t=0\). The cut faces lie on a finite smooth wall collection, with finitely many smooth transverse edges on the boundary of \(E\) by reference 27. The tube volume is \(O(t)\), and \(0\le R_t\le Ct\) by (483.4).

At a smooth face point \(y\) away from the edges, use normal coordinates with last direction \(\nu(y)\). Write \(a=Pq(y)\). Then \(g(y+tX)/t\to a(X_3)_+\) uniformly on compact sets. The gradients tend to the corresponding one-sided limits off the tangent plane. Locality and rescaling show that \(R_t(y+ts\nu)/t\) tends to the gap of the unit-cost transform of this ramp at height \(s\). For \(a\le0\) that gap is zero by concavity. For \(a>0\) it is
\[
                            \tfrac12(a/2-|s|)_+^2.                 \tag{484.3}
\]
Indeed tangential displacements only cost energy in this model. Subtract the quadratic \(s^2/2\) and take the least concave majorant. The two parabolas have a common tangent at \(-a/2,a/2\); the joining segment and the original outer parts give exactly this majorant.

To handle the **indicator**, it is necessary to rule out tiny positive gaps outside this profile. At a differentiable point \(x\) equality \(C_{t,I}g(x)=g(x)\) holds exactly if
\[
                  g(x+v)-g(x)-\nabla g(x)\cdot v
                                      \le |v|^2/(2t)
                                  \quad\text{for all }v.
\]
This follows from (483.3) and the necessary first derivative at the maximizing displacement zero. If the inequality fails there is a violating \(|v|\le4t\operatorname{Lip}(g)\). For \(x=y+ts\nu\) with fixed \(s\ne0\), violations at \(v/t\to0\) are impossible by the smooth Hessian bound on the same side. A subsequential nonzero limit of \(v/t\) requires the limiting ramp inequality to fail or to have equality at a nonzero displacement. For \(a\le0\) strict domination holds there by concavity and the nonzero quadratic. For \(a>0,\ |s|>a/2\) it holds by the strict outer parabolas in the preceding calculation. Thus the indicators converge except possibly at zero and the two threshold heights. This includes pressure zeros.

Integrate in the normal tube by dominated convergence. First keep face portions away from the edges, then let this exclusion shrink: an edge strip of width \(\epsilon\) on the smooth walls has tube volume \(O(\epsilon t+t^2)\) by smooth charts or normal coordinates. There are no other cut edges for a whole omitted piece. Off \(\partial E\) the own wall has only one local fluid side, and in \(G_j\) the exposed faces are pieces of the other wall. The integral of the \(p\)-th power of (484.3), with the indicator convention, is \(a^{2p+1}/(8^p(2p+1))\) for \(a>0\). This proves the isotropic assertion.

Pass to \(x=M^{1/2}X\). The normal in \(X\) is \(M^{1/2}\nu/|M^{1/2}\nu|\) and the conormal is multiplied by \(|M^{1/2}\nu|\). In converting volume and surface measure back the ratio of the two Jacobians contributes one more factor \(|M^{1/2}\nu|\). This proves (484.1). Taking \(p=0\) and subtracting the two signs for each projection gives \((\Delta+k^2)U_D^0=q\,dS\). Fourier restriction with the outgoing sign gives (484.2). Bounded variations and fixed compact support permit all angular derivatives and uniform convergence, by compactness of the corresponding smooth test families.

For context, K. Zhang, E. Crooks and A. Orlando, paper_id and arXiv id 1610.01451v1, Theorem 1.4(i) treats an open convex domain, a locally semiconvex function \(f\), a singular point \(x_0\), and any bounded open \(G\) containing \(x_0\) compactly inside the domain. The local upper transform gap \(V_{\lambda,G}(f)\) formed with quadratic coefficient \(\lambda\) satisfies \(\lim_{\lambda\to\infty}\lambda V_{\lambda,G}(f)(x_0)=r_{x_0}^2/4\), with \(r_{x_0}\) the radius of the least enclosing ball of the lower Fréchet subdifferential. In the positive ramp case this agrees with (484.3) at zero for \(\lambda=1/(2t)\). That pointwise result is not used for (484.1): our signed pressure may change direction of bending, and a small positive gap still counts fully in the volume. The nonzero displacement argument above is essential.
