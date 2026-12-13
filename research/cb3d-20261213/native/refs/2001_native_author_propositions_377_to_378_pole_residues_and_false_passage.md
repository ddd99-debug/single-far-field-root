# Proposition 377. All crossings of the normalized compression on a strictly expanding path and the residues seen by the measured column

## statement

Let \(D_s\), \(0\le s\le1\), be a smooth family of original solids with smooth material-outward normal speed \(v_s\ge0\), not identically zero on any individual wall. Fix a real \(t\) regular at the two endpoints in Proposition 372. On \(X_0(D_s)=\{\mu\in X_{\bar D_s}:E\mu(d)=0\}\) write \(A_s\) for the compression of \(R+t E^*E\). There are finitely many exceptional \(s\), and
\[
          \sum_s\dim\ker A_s=n_-(A_1)-n_-(A_0)
                       \ \ge\ N_{D_1\setminus\bar D_0}.
                                                                    \tag{377.1}
\]
For sufficiently large \(t\) the difference on the right before the inequality equals \(N_{D_1}-N_{D_0}\).

At a crossing \(s_0\), each \(\rho\in\ker A_{s_0}\) is a smooth wall charge, with density denoted also by \(\rho\). Define
\[
 \begin{split}
 (R+t E^*E)\rho&=\gamma(\rho)g\quad\text{in }D_{s_0},\\
 C(\rho)&=\gamma(\rho)-(t+ib)\langle f,E\rho\rangle,\\
 G(\rho,\rho)&=\int_{\partial D_{s_0}} v_{s_0}|\rho|^2\,dS.
 \end{split}
\]
Here \(g=p/\bar a\) as in Proposition 372. The metric \(G\) is positive definite on this kernel. The response as a function of position on the path has the exact local form
\[
             \lambda_{D_s}(t)=\frac{\|C\|_{G^*}^2}{s-s_0}
                                      +\text{a smooth function}.     \tag{377.2}
\]
For a vanishing numerator, the normalized charge also extends smoothly in moving coordinates and strict decrease continues through the crossing. Two endpoint matches require at least one **nonzero** residue for every such \(t\).

## proof

Use a collar transport \(\Phi_s\) from a fixed nearby domain, equal to the identity near a large housing sphere. Transport a charge by pushing it forward with the factor
\(e^{ikd\cdot(\Phi_s(x)-x)}\)
in original coordinates. This gives bounded isomorphisms on the supported \(H^{-1}\) spaces, preserving \(E\mu(d)\) exactly. The pulled-back forms are smooth in operator norm. To see this for the singular part, solve the outgoing or incoming free-space equation with source in the housing by the exact spherical exterior condition. On \(H^1\) of the housing ball the form is invertible by the coercive plus compact argument of Proposition 375, now with no interior boundary. Its kernel is zero by uniqueness of the entire outgoing or incoming solution. In the weak equation after pullback the metric coefficients, volume factor and phase multiplication depend smoothly in operator norm, the boundary condition is fixed and inversion is smooth by the Neumann series. Average the two solutions for \(R\). The angular and all finite-rank terms have smooth kernels on the housing. This proof concerns the forms on a fixed Hilbert space after transport and does not require norm differentiability of the pushforward itself.

A kernel element \(\rho\) satisfies the first displayed interior equation by the codimension one constraint. It is supported on the wall by applying \(L\) in the interior. Also
\[
        S^+\rho=\gamma(\rho)g-(t-ib)E^*E\rho\quad\text{in }D_{s_0}.
\]
The right side is entire. Subtracting the potential from it gives a hard total, so \(\rho\) is its smooth conormal, nonzero on a dense open subset if the charge is nonzero. This proves positivity of \(G\).

We compute the derivative on this entire kernel. Use normal velocity \(V=v_{s_0}\nu\) at the crossing. With \(P=R+tE^*E\), the derivative of the quadratic form on a transported \(\rho\) is
\[
          2\Re\int_{\partial D_{s_0}}\bar\rho
             \big(V\cdot\nabla^{\rm av}P\rho-ik(d\cdot V)P\rho\big)\,dS.
\]
In the double integral the derivative of the singular translation kernel is paired with \(V(x)-V(y)\), so the resulting integrable singularity is \(O(1/|x-y|)\), also a bound on the difference quotients along the smooth motion. Splitting symmetrically after deleting the small diagonal gives the principal value, equal to the average of the two traces of the gradient. For the normal component this last fact follows by subtracting the tangent-plane constant-density kernel on a small graph disk. At normal offset \(\epsilon\) its singular integral for the constant part tends to \(-\operatorname{sgn}(\epsilon)\rho/2\), by integrating \(-\epsilon/(4\pi(r^2+\epsilon^2)^{3/2})\) over that plane. The graph height error \(O(r^2)\) against a second derivative bounded by \(C/r^3\), and the density error \(O(r)\) against a first derivative bounded by \(C/r^2\), give an integrable bound \(C/r\). The smooth corrections to the fundamental singularity have no gradient jump. The interior derivative of \(P\rho=\gamma g\) cancels the phase derivative. The exterior normal derivative differs from the interior one by \(-\rho\). Thus the crossing form is exactly \(-G\), also as a Hermitian form by polarization.

Split the reference Hilbert space at \(s_0\) into its kernel and the orthogonal complement. The complementary block stays invertible locally by the Fredholm gap. Eliminating that block leaves on the kernel
\[
                 -(s-s_0)G+O((s-s_0)^2)
\]
with smooth coefficients, since the cross blocks vanish at \(s_0\). Every crossing is isolated and increases the negative index by its dimension. Compactness with regular endpoints gives finiteness. For the lower bound, the smaller constrained space sits in the larger one. It is orthogonal for this form to \(L H^1_0(D_1\setminus\bar D_0)\) by (370.3), since these zero-extended functions vanish in \(D_0\). The two spaces intersect trivially: if \(Lv\) were supported in \(\bar D_0\), the compactly supported \(v\) would vanish throughout the connected exterior of \(D_0\) by continuation. Add the nonpositive Dirichlet spectral subspace of this last open difference and use invertibility at \(D_1\). This gives (377.1), and the large \(t\) claim is Proposition 372.

For the scalar choose any affine charge with \(\ell=1\) and transport it by the same rule. The stationary value is its quadratic form minus the inverse-compression quadratic form on the mixed functional pairing that affine charge with \(X_0\). On the kernel at the crossing, this functional is precisely \(C\), since for \(\ell(\rho)=0\)
\[
                 K(t)\rho=P\rho-(t+ib)g\langle f,E\rho\rangle .
\]
The inverse of the reduced block has singular part \(-G^{-1}/(s-s_0)\) and smooth remainder. The complement elimination does not alter the value of the functional on the kernel at \(s_0\). This proves (377.2). If \(C=0\) the reduced right side vanishes to first order and the normalized charge extends smoothly in the pulled-back space. In particular the scalar is continuous, and strict decrease on either side by Proposition 375 gives strict decrease across that point. With every numerator zero strict decrease holds along the full path, incompatible with two endpoint matches.

# Proposition 378. Arbitrarily many nonzero residues for every real parameter on one false passage from a genuine endpoint

## statement

For any positive integer \(m\) and the prescribed \(k,d\) there is a smooth strictly expanding path of balls, beginning at a true source of the target \(F\) and ending at a different column, with the following property. For **every** real \(t\) a centered portion of the path has at least \(m+1\) distinct crossings with nonzero residue (377.2). The scalar continued through removable crossings takes the value zero at least \(m\) times on that portion, without any of its balls giving the target FF4. The assertion is simultaneous in \(t\). It concerns the scalar on its real regular set with removable values filled in, and does not equate a removable value with an invertible compression.

## proof

Take \(e\) a real unit vector perpendicular to \(d\) and \(Y(\theta)=e\cdot\theta\). Choose as the initial body a sufficiently small ball centered at \(c_0=\delta e\) with \(\delta>0\) small, so that \(f=-F\) satisfies \(\langle f,Y\rangle\ne0\). Here is a direct check of the choice. For a centered ball of small radius \(r\) the outgoing expansion of Proposition 376 yields
\[
                     f_r(\theta)=4\pi r+O(kr^2)
\]
uniformly. The zeroth term is \(4\pi e^{-ikr}\sin(kr)/k\), and the higher terms have total magnitude bounded by
\(4\pi r\sum_{\ell\ge1}(2\ell+1)(kr)^\ell/(2\ell+1)!!\),
using \(|x h_\ell^{(1)}(x)|\ge1\) from Proposition 219 and the regular Bessel integral. For the shifted ball \(f=e^{-ik\delta Y}f_r\) by translation of the physical solution, since \(d\cdot e=0\). At \(\delta=0\) the pairing is zero by symmetry. Its first derivative is \(ik\int Y^2\overline{f_r}\ne0\) for small \(r\), as claimed. No centered ball can have this \(f\), by rotational invariance of the actual solution around \(d\).

Use the increasing radius \(R\) as path parameter, smoothly moving the center to zero before a chosen large radius and then keeping it zero. The center velocity can be made of norm less than \(1/2\) everywhere by taking \(\delta\) sufficiently small, so the normal speed is positive. On a centered sphere of radius \(R\) take \(\rho=Y(\hat x)\,dS_x\). Then
\[
 E\rho=-4\pi i R^2 j_1(kR)Y,\qquad
 (R_{\rm op}+tE^*E)\rho(x)=R^2 j_1(k|x|)Y(\hat x)
                [-k y_1(kR)+16\pi^2t j_1(kR)]\quad (|x|<R).
\]
Here \(R_{\rm op}\) denotes the cosine-kernel operator called \(R\) in Proposition 370, and \(y_1\) is the spherical Neumann function. The first formula follows by differentiating the sphere plane integral. For the second, the outgoing potential has inside coefficient \(ikR^2 h_1^{(1)}(kR)\) multiplying the displayed regular radial harmonic. This follows by continuity at \(R\), unit negative derivative jump and \(j_1(x)y'_1(x)-j'_1(x)y_1(x)=x^{-2}\). Take its real kernel part and add \(t E^*E\rho\) using the first formula.

Choose \(m+1\) successive open intervals between consecutive positive zeros of \(j_1\) after the center has stopped, and extend the path past them in the variable \(kR\). There are infinitely many such zeros by \(j_1(x)=\sin(x)/x^2-\cos(x)/x\). On each interval \(y_1/j_1\) increases from \(-\infty\) to \(+\infty\) by the Wronskian and the simple zeros. Thus for every real \(t\) each interval contains a root of the bracket, with \(j_1(kR)\ne0\). At this position \(\rho\) belongs to the compressed kernel since \(Y(d)=0\), and its \(\gamma\) is zero. But
\[
                       C(\rho)=-(t+ib)\langle f,E\rho\rangle\ne0 .
\]
This gives a strictly positive residue, even if other modes cross at exactly the same position. The local proof of Proposition 377 does not require the path endpoints to be regular. Crossings on the compact centered segment are isolated and finite by the same negative derivative argument, including at the ends by a short extension. Between consecutive nonremovable poles the continued scalar decreases from \(+\infty\) to \(-\infty\), so has a zero. Every centered ball fails the target angular test already at \(Y\). Neither the number of scalar resets nor nonvanishing of their coupling for every real \(t\) forces the endpoint equality.
