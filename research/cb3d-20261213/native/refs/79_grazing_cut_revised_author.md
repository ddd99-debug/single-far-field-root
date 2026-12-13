# The first derivative lost at an actual characteristic grazing of a sound-soft source

## Statement

Fix the original arbitrary \(k>0,d\in S^2\), coefficient-one plane \(p=e^{ikd\cdot z}\), compact smooth connected complete physical wall \(\Gamma\) with material-outward normal \(\nu\), and its actual complex conormal \(q=\partial_\nu U\). The actual outgoing and reflected layer germs are \(U^\pm=p^{\pm1}-L_\pm\), with \(q_+=q,\ q_-=\bar q\) and kernels \(e^{\pm ikr}/(4\pi r)\) on the same physical root. No relation between the fields on different real hidden components is required.

Consider a complex target \(z_*=x+iv\), \(v\ne0\), reached from a source-free physical lift, with exactly one real contact \(y_0\) of its characteristic circle with \(\Gamma\). At this exterior ordinary tangency write
\[
 z_*-y_0=\lambda(\nu+i\tau),\qquad |\tau|=1,\quad \tau\in T_{y_0}\Gamma,\quad A=2\lambda,\quad w=\nu+i\tau.
\]
Choose a unit tangent \(\sigma\) orthogonal to \(\tau\), and assume \(c=\Re(1/\lambda)-\langle D_\sigma\sigma,\nu\rangle>0\). Put \(\kappa=c/2\). Use the *specific real-source cut* as follows. On a small source patch put \(H=(z-y)^2/A\) (complex bilinear square) and \(r=\sqrt A\sqrt[\rm pr]{H}\), cutting the latter square root on the negative real axis. Choose the sign of \(\sqrt A\) to agree on the arriving side. On the rest keep the local holomorphic continuations of the arriving roots. Write \(U^\pm_{\rm cut}\) for these locally integrable expressions, also on the side with two transverse source punctures. The value on the cut itself can be chosen arbitrarily on a set of surface measure zero.

There is a smooth real function \(m\) with \(m(z_*)=0\) and
\[
 dm(z_*)\,\delta z=\Re(w\cdot\delta z)
\]
such that \(m>0\) is the source-free side and \(m<0\) is the side with a small cut joining the two punctures. Both expressions are continuous and locally Lipschitz across the fold. Their real differentials have one-sided limits. For the positive-sign *layer integral* \(L_\pm\), the limit from \(m<0\) minus the limit from \(m>0\) is
\[
             [dL_\pm]=\frac{q_\pm(y_0)}{2\sqrt A\sqrt\kappa}\,dm.              \tag{1}
\]
For a holomorphic disk with derivative \(V\), the difference of the \((0,1)\) parts of the pullbacks of the two **ambient differential traces** at contact is \(q_\pm(y_0)\overline{w\cdot V}/(4\sqrt A\sqrt\kappa)\). If both open sides of \(m\circ F=0\) accumulate at the disk center, these equal the corresponding one-sided limits along that disk. The sufficient transversality condition \(w\cdot V\ne0\) ensures both sides occur. This formula measures the missing correction when a true analytic continuation is represented using the stated real cut.

Suppose the two arriving fields vanish at contact and their limiting complex differentials satisfy \(dU^-=\rho\,dU^+\) with \(|\rho|\ne1\), \(q(y_0)\ne0\). Along **any** approach \(z\to z_*\) with \(m(z)<0\),
\[
 U^-_{\rm cut}(z)-\rho U^+_{\rm cut}(z)
 =-\frac{\bar q(y_0)-\rho q(y_0)}{2\sqrt A\sqrt\kappa}\,m(z)
       +o(|z-z_*|).                                                          \tag{2}
\]
Its linear coefficient has modulus at least \(|q(y_0)|\,|1-|\rho||/(2\sqrt{|A|}\sqrt\kappa)\). Every crossing sequence of simultaneous cut zeros on that side must approach tangent to the fold in the sense \(m(z)=o(|z-z_*|)\). In particular even a deformation of the target cannot carry such cut zeros across in a fixed transverse cone.

For exactly two separated ordinary exterior contacts \(y_1,y_2\), use the specified local cut at each with its own \(A_j,\kappa_j,w_j,\sqrt{A_j}\). On an immersed holomorphic target disk assume \(h_j=w_j\cdot V\ne0\) and \(h_2=a h_1\) with \(a>0\) real, so there are approaching sectors with both cuts present and sectors with neither. If both restricted cut field expressions are holomorphic across the contact, and both conormals are nonzero, then
\[
 \frac{\bar q(y_1)}{q(y_1)}=\frac{\bar q(y_2)}{q(y_2)},\qquad
 \lambda_1=\lambda_2,\qquad
 \frac{|q(y_1)|}{\sqrt{\kappa_1}}=a\frac{|q(y_2)|}{\sqrt{\kappa_2}}.         \tag{3}
\]
These are necessary conditions for simultaneous cancellation by the two real cuts. Actual analytic transport is allowed to deform source cycles or add correction integrals. Formulae (1)–(3) neither forbid those nor assume that a continued physical field has the uncorrected cut representation. They apply to a hypothetical original nested or crossing pair wherever the stated local hypotheses hold. The unrestricted CB problem remains open.

## Proof

The real characteristic circle consists of points \(y\) with \((z_*-y)^2=0\), so \(x-y\perp v\) and \(|x-y|=|v|\). Its tangent at \(y_0\) is perpendicular to both \(x-y_0\) and \(v\). Tangency to the wall places \(\nu\) in their span. Resolving the null vector along \(\nu\) and the other real unit vector in this plane gives \(\lambda=(z_*-y_0)\cdot\nu\), the specified \(\tau\), and \(|\lambda|=|v|\).

Take smooth surface coordinates \(y=Y(t,b)\) with \(Y(0,0)=y_0,\ Y_t(0,0)=\tau,\ Y_b(0,0)=\sigma\). Write \(J=|Y_t\times Y_b|\). At the center \(J=1,\ H_t=-i,\ H_b=0\). On a rectangle, for all nearby targets, \(\partial_t\Im H\) is bounded away from zero. For small \(b\) let \(t_0(z,b)\) solve \(\Im H(z,Y(t_0,b))=0\), and put \(g(z,b)=\Re H(z,Y(t_0,b))\), using this notation for \(H(z,y)\). At the central point \(g=g_b=0\). Differentiation at fixed target twice in \(b\), using \(t_{0,b}=0\) and \(\Re H_t=0\), gives
\[
 g_{bb}=\Re\bigl(1/\lambda-(\nu+i\tau)\cdot Y_{bb}\bigr)=2\kappa>0 .
\]
Here \(\nu\cdot Y_{bb}\) is the indicated second fundamental form in the stated sign convention, since \(Y_b\) is unit at the point and its tangential acceleration has zero normal projection. The continued local minimum \(m(z)=g(z,b_c(z))\) is smooth by the implicit function theorem. At the center its real differential is \(\Re(H_z\,\delta z)=\Re(w\cdot\delta z)\). The parametric one-dimensional Morse change can be taken as
\(s=(b-b_c)\sqrt{(g-m)/(b-b_c)^2}\), with the positive smooth square root given by the integral Taylor remainder. Then \(g=m+s^2\) and \(db/ds\to1/\sqrt\kappa\) at the center. This proves the stated local description of the contacts and cuts.

Take a smooth source cutoff supported on that chart and one near the contact. At \(z_*\), the negative ray of \(H\) has no preimage in a sufficiently small chart away from the contact, since \(g(z_*,b)>0\) for \(b\ne0\). Thus on the cutoff transition the arriving branches agree with a local holomorphic choice, even after the target moves slightly. On the rest of the compact surface \(Q_y(z_*)\ne0\). For all adjacent targets the arriving roots there have local holomorphic continuations, obtained by expanding \((Q_y(z)/Q_y(z_*))^{1/2}\) about one. Continuous limits of the arriving signs exist there on the chosen lift, equivalently by choosing a fixed near-contact approaching target and continuing off the contact chart. Partition of unity gives a holomorphic integral on the remaining pieces. Those pieces contribute no jump.

Let \(D(t,b)\) denote the cutoff times \(q_\pm(Y(t,b))J(t,b)\), and define \(K(H)=\exp(\pm ik\sqrt A\sqrt[\rm pr]H)/(4\pi\sqrt A\sqrt[\rm pr]H)\). Off the negative ray the ordinary derivatives satisfy the chain rule in the holomorphic variable \(H\). On \(H=-u<0\) the upper boundary value minus the lower is the same function for both signs of the exponent,
\[
 [K]=\frac{\cos(ki\sqrt A\sqrt u)}{2\pi i\sqrt A\sqrt u}.
\]
For any constant real target direction \(X\), write \(H_X=w(z,y)\cdot X\), where \(w(z,y)=2(z-y)/A\). The exact directional derivative of the local integral, in distributions and pointwise away from the fold, is
\[
\begin{split}
 X L_{\rm loc}={}&-\int K(H)\,\partial_t\!\left(D H_X/H_t\right)\,dt\,db\\
 &+\int_{g(z,b)<0} [K]\frac{D}{|\partial_t\Im H|}
 \left((\Im H)_X-(H_X/H_t)(\Im H)_t\right)\Big|_{t=t_0(z,b)}\,db .         \tag{4}
\end{split}
\]
Indeed in the target–source product differentiate \(K\) across its cut. Its ordinary holomorphic derivative \(K'\) is locally integrable as a function of two real \(H\)-coordinates (\(O(|H|^{-3/2})\)); its remaining distributional derivative is the jump times the derivative of \(\Im H\) and \(\delta(\Im H)1_{\Re H<0}\). Excising a disk of radius \(\epsilon\) around the endpoint costs \(O(\sqrt\epsilon)\) in the boundary term, so no point mass occurs. The target map to \(H\) is a real submersion here, since \(2(z-y)/A\) is a nonzero complex covector. The two distributional chain rules in \(X,t\) therefore hold by coordinate change in their product. Subtract \((H_X/H_t)\partial_t K\) from \(XK\); the \(K'\) terms cancel. Integration by parts in \(t\) has no boundary term from the cutoff. Substituting the delta integral in \(t\) gives (4).

The first integral in (4) has the **same** finite limit on both sides. The factor \(H_t\) is nonzero, all differentiated amplitudes are smooth, and except on the measure-zero central contact and cut the roots converge pointwise. Uniform integrability follows for any fixed \(1<p_0<2\) by \(|H|^{-p_0/2}\le|\Im H|^{-p_0/2}\) and the coordinate change \(t\mapsto\Im H\). Exponentials are uniformly bounded on this fixed target and source neighborhood. The same reasoning proves continuity of \(L_{\rm loc}\) itself, including near transverse cuts, where the exceptional source curves still have zero area.

The second integral vanishes for \(m>0\). For \(m<0\) use \(s=\sqrt{-m}\,u\) in the Morse coordinate. Then \(ds/\sqrt{-g}=du/\sqrt{1-u^2}\), \(-1<u<1\). All its other factors are uniformly bounded and converge to their central values. There \(H_t=-i,\ (\Im H)_t=-1,\ |\partial_t\Im H|=1\); the parentheses are \(\Im H_X+iH_X=i\Re H_X\). The arcsine integral is \(\pi\). Hence the new limit in (4) is
\[
 \frac{q_\pm(y_0)}{2\sqrt A\sqrt\kappa}\Re(w\cdot X).
\]
At any nearby fold point the same coordinate calculation, with possibly different but bounded nonzero \(H_t\), shows local uniform boundedness of (4), as does the first integral. The weak first derivatives are therefore locally bounded and the continuous representatives are locally Lipschitz. Away from the seam (4) is continuous by the same uniform-integrability and variable-change arguments. Up to the seam from each side the differentials are continuous one-sidedly. The limit from \(m>0\) is the holomorphic differential of the arriving field in the sense of its boundary values. This proves (1). Pulling back its two ambient differential traces uses \(\partial_{\bar\zeta}\Re(h\zeta)=\bar h/2\). On a disk approaching from both open sides the one-sided continuity already proved gives both limits by the chain rule. A disk lying in the fold need not sample either side; an example is \(F(\zeta)=z_*+\zeta w\), whose circle continues to meet \(y_0\) since \(w\cdot w=0\). Only the ambient trace pullback is asserted there.

For (2) subtract from each cut layer its jump coefficient in (1) multiplied by \(\min(m,0)\). At the central point the first-derivative limits of the remainder coincide from both sides. In the local real chart with one coordinate \(m\), each half-side has paths of length \(O(|z-z_*|)\) from the central point, for instance the images of straight segments in that chart. Integration along these segments gives a common real first-order expansion with an \(o(|z-z_*|)\) error. The entire plane terms have no jump. The constant and the old linear terms cancel in \(U^-_{\rm cut}-\rho U^+_{\rm cut}\), giving (2) and its lower bound by the reverse triangle inequality. For simultaneous cut zeros, divide by \(|z-z_*|\) to get the asserted tangency.

Finally localize separately to the two disjoint contact charts. The disk derivatives in (1) add. In the sector where both cuts are born, holomorphy would require
\[
  c_1 q(y_1)+c_2 q(y_2)=c_1\bar q(y_1)+c_2\bar q(y_2)=0,\qquad
  c_j=\frac{\bar h_j}{\sqrt{2\lambda_j}\sqrt{\kappa_j}} .
\]
Both kernels use the same root sign, and the incoming density is the conjugate of the outgoing density. Both coefficients are nonzero. The determinant forces the two source phases to agree modulo \(\pi\). Thus \(c_2/c_1=-q(y_1)/q(y_2)\) is real. Since \(\bar h_2=a\bar h_1,\ a>0\) and both curvatures are positive, the chosen square roots of \(\lambda_1,\lambda_2\) have real ratio. Their squares have positive real ratio and the common characteristic circle gives \(|\lambda_1|=|\lambda_2|=|v|\). This yields equality of the two \(\lambda\)'s, and taking moduli of the first cancellation gives the final equality in (3).