# A single-frequency lower bound for shell energy, wall pressure difference and collision slope

## Statement

Fix \(k>0\), \(d\in S^2\), \(p=e^{ikd\cdot x}\). Let \(C\) be an original three-dimensional sound-soft body and \(U_C=p+s_C\) its physical total field in its own exterior. The far amplitude \(F_C\) uses \(s_C=e^{ikr}F_C/(4\pi r)+O(r^{-2})\). Suppose \(C\) is in a ball of radius \(R>0\) and \(0<\delta\le R\). There is a numerical \(c>0\), independent of all geometry, \(k,d,R,\delta\), such that
\[
 \int_{\{\delta/4<{\rm dist}(x,\bar C)<3\delta/4\}} |U_C(x)|^2 dx
 \ \ge\ E_* \left(1+\frac{\|F_C\|_\infty}{R}\right)^2,\qquad
 E_*=\frac{c\,\delta^4}{R(1+k\delta)^2}.                            \tag{1}
\]
Here \(C\) may have arbitrary topology and trapped rays. No curvature or wall-area bound occurs.

Let \(\bar C\subset D\) be another original body, with clearance at least \(\delta\), and assume the two full far fields at this prescribed experiment agree, denoted by \(F\). Let \(q_A=\partial_{\nu_A}U_A\) on the complete wall and \(M_A(o)=\int_{\partial A}(x-o)\cdot\nu_A\,|q_A|^2dS\) for any common origin \(o\). Then at this single frequency
\[
 M_D(o)-M_C(o)=2k^2\int_{D\setminus\bar C}|U_C|^2
       \ \ge\ 2k^2 E_*\left(1+\frac{\|F\|_\infty}{R}\right)^2 .       \tag{2}
\]
In addition, set \(H=\partial_k(F_C-F_D)\), differentiating the same unit plane \(e^{ikd\cdot x}\) for the two fixed bodies. A numerical \(c_1>0\) gives
\[
 \|H\|_\infty\ \ge\
 \frac{c_1 k\,\delta^4}{R(1+k\delta)^2(1+kR)}
       \left(1+\frac{\|F\|_\infty}{R}\right).                        \tag{3}
\]
The same bound holds if one adds to \(H\) the difference of the two far fields for an arbitrary common entire Helmholtz correction \(g\) at \(k\), including the differential from changing the direction with frequency. The bound applies at an actual equality. It gives no prior sign of the real-frequency forward amplitude difference.

## Proof

Let \(t(x)={\rm dist}(x,\bar C)\). Take a bounded cutoff zero for \(t\le3\delta/8\), one for \(t\ge5\delta/8\), linear in between, and convolve in space with a fixed nonnegative smooth unit-mass mollifier of support radius \(\delta/16\). Write \(\eta\) for the result. It is zero for \(t\le5\delta/16\), one for \(t\ge11\delta/16\), and \(|\nabla^j\eta|\le c_j\delta^{-j}\) for \(j=1,2\). All derivatives are supported in the measured open collar in (1), away from both of its ends.

Extend \(v=\eta U_C\) as zero through the material. With \(P_k=-\Delta-k^2\), \(P_kv=f=-U_C\Delta\eta-2\nabla\eta\cdot\nabla U_C\). The source is compactly supported in the collar, and \(v-p\) is outgoing on all of \(\mathbb R^3\). Thus \(v=p+\Phi_k*f\) with \(\Phi_k(x)=e^{ik|x|}/(4\pi|x|)\) by free outgoing uniqueness. For any \(x\in\bar C\), \(v(x)=0\); integration by parts without any boundary term gives
\[
 -p(x)=\int U_C(y)\,[\Phi_k(x-y)\Delta\eta(y)+
                         2\nabla_y\Phi_k(x-y)\cdot\nabla\eta(y)]\,dy. \tag{4}
\]
The integration is over the derivative support. It lies where \(\delta/4<|x-y|<3R\), up to immaterial endpoints. Direct radial integration gives
\[
 \|\Phi_k(x-\cdot)\|_{2}\le c\sqrt R,\qquad
 \|\nabla_y\Phi_k(x-\cdot)\|_{2}
       \le c\big(k\sqrt R+\delta^{-1/2}\big)
\]
on that set. Since \(|p(x)|=1\) and \(\delta\le R\), (4) implies \(1\le c\sqrt R\,(\delta^{-2}+k/\delta)\|U_C\|_{L^2({\rm collar})}\).

The far amplitude of \(v-p\) is that of \(s_C\). The same integration by parts, with \(e^{-ik\theta\cdot y}\) in place of \(\Phi_k(x-y)\), gives
\[
 |F_C(\theta)|\le c R^{3/2}(\delta^{-2}+k/\delta)\|U_C\|_{L^2({\rm collar})}.
\]
The whole derivative support lies in a ball of radius \(2R\); this volume bound is independent of the surface geometry. Combining the last two estimates and adjusting the numerical constant proves (1).

For the remaining assertions the exact equality implies \(U_C=U_D\) throughout the exterior of \(D\) by Rellich's lemma and unique continuation on this connected own exterior. Thus \(U_C=0\) on both boundaries of \(W=D\setminus\bar C\), with physical derivative \(q_D\) on its outer wall. For \(V=(x-o)\cdot\nabla U_C\) one has \((\Delta+k^2)V=-2k^2 U_C\) in \(W\). The second Green identity with \(\bar U_C\), summing all components if necessary, yields
\[
 2k^2\int_W|U_C|^2
   =\int_{\partial W}(x-o)\cdot\nu_W\,|\partial_{\nu_W}U_C|^2
   = M_D(o)-M_C(o).
\]
This proves (2).

For reference we derive the frequency identity with its complex normalization. On the exterior of \(D\) let \(Z=\partial_k(U_C-U_D)+U_C[g]-U_D[g]\), with the last two terms optional. Differentiation of the exterior equation shows that \(Z\) solves the homogeneous Helmholtz equation there. It is outgoing at the matching frequency: in the difference of the two differentiated radiating fields the undifferentiated outgoing field cancels identically on that exterior. Equivalently use a representation on a fixed outer sphere and differentiate its density difference, which is zero before differentiation. Its amplitude is \(H\), with the optional correction included. On \(\partial D\) its value equals that of \(V=\partial_k U_C+U_C[g]\); this \(V\) vanishes on \(\partial C\) and satisfies \((\Delta+k^2)V=-2k U_C\) in \(W\). Green's identity with \(\bar U_C\) gives
\[
 \int_{\partial D} Z\,\bar q_D\,dS=2k\int_W |U_C|^2.                \tag{5}
\]
For outgoing \(Z\) and the total \(U_D=p+s_D\), Green's identity in the exterior of \(D\) gives
\(\int_{\partial D}Z\bar q_D=\int_{S_T}(Z\partial_r\overline{U_D}-\partial_r Z\overline{U_D})\) on any enclosing sphere. Against \(\bar p=e^{-ikd\cdot x}\) the last integral is exactly \(H(d)\) by the far-field representation for \(Z\) on that sphere. Against \(\bar s_D\), the limit at infinity is \(-ik(8\pi^2)^{-1}\int_{S^2} H\bar F\). This proves
\[
 2k\int_W|U_C|^2=H(d)-\frac{ik}{8\pi^2}\int H\bar F .
\]
In particular the right side is at most \((1+k\|F\|_\infty/(2\pi))\|H\|_\infty\) in modulus. Combining (1) and \(1+k\|F\|_\infty/(2\pi)\le(1+kR)(1+\|F\|_\infty/R)\) proves (3). All assertions concern the full walls and genuine own exteriors. The quantitative gain in (2)–(3) is the collar estimate (1); the two Green identities themselves are earlier fixed-frequency and frequency-crossing identities.
