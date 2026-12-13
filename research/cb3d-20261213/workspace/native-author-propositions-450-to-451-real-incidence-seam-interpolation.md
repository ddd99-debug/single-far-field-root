# Proposition 450. Reality of the incident field changes the critical rim estimate

## statement

In the transverse geometry of Proposition 449 take both sides. Write \(Jg(\theta)=\overline{g(-\theta)}\), \(D(g)^2=\sum_j\|W_jg\|_{H^1(H)}^2\), \(D_n(g)^2=D(g)^2+\epsilon_n^2\|g\|^2\), and \(Z=\operatorname{Ran}B_{\{A,B\}}^{1/2}\). Use \(F_K\) for the filled far-field operator. On the real-linear test space \(Jg=g\), so the incident field is real, for every fixed \(a\ge0\) one has
\[
 \begin{split}
 \|F_Kg\|_{C^a}&\le (\log n)^{1/4+o(1)} D_n(g),\\
 \|F_Kg-JF_Kg\|_{C^a}&\le C_a\sqrt{\log\log\log n}\ D_n(g)
 \end{split}                                                       \tag{450.1}
\]
for sufficiently large \(n\). This is a strict improvement over the complex cost of order \(\sqrt{\log n}\) in any individual plane evaluation.

For \(\ell_I\) in Proposition 448 with \(I=H_h\), a bound
\[
                |\ell_I(g)|\le C_I D(g)\quad(Jg=g)                  \tag{450.2}
\]
holds exactly when there is \(z\in Z\) with \(H_z=I\) on the whole rim. In particular, if (450.2) holds at the preassigned \(p\), all components of \(\Sigma\) are real analytic. If even one component is nonanalytic the real test costs for \(p\) tend to infinity despite (450.1).

## proof

Write \(S=I_{\rm op}+icF_K\). Conjugating the physical totals maps the incoming density \(g\) on side \(j\) to \(JS_jg\). Hence
\[
 D(JSg)\le C D(g).
\]
Indeed in each \(Q_j\) the new total is the conjugate plus the response to \(J(S-S_j)g\), of angular norm \(O(\|W_jg\|_{H^1})\) by the outgoing trace. Now use (448.3). Reciprocity and unitarity give \((JS)^2=1\), so this is a two-sided estimate. When \(Jg=g\), it gives
\[
             D(v)\le C D(g),\qquad v=JF_Kg=F_K^*g .
\]

Normalize \(D_n(g)=1\). The upper estimate of Proposition 449 tests \(q_K^g\) against any smooth function on a fixed housing with a bound \(C\sqrt{\log n}\) times its \(C^1\) norm, by the lift and near-curve estimates there. Consequently on the degree-\(j\) harmonic block,
\[
          \|v_j\|_2\le \sqrt{\log n}\exp(-j\log j+C(j+1)).
\]
Use the regular-wave estimate (444.4) once more on this tail. For \(N\) satisfying \(2N\log N=\log\sqrt{\log n}+O(\log N)\), by rounding the real root, it follows that
\[
   \|W_A(1-\Pi_N)v\|_{H^1}\le e^{C(N+1)},\qquad
   \|(1-\Pi_N)v\|_{C^a}\le \exp(N\log N+C_a(N+1)).
\]
The truncated \(W_A\) norm is therefore also at most \(e^{C'(N+1)}\). Recover \(H_{\Pi_N v}\) by the second estimate of (444.4) and then its angular coefficients by the small-ball estimate in Proposition 444. With the polynomial derivative cost on degree \(N\), this gives the same \(\exp(N\log N+C_a'(N+1))\) upper bound for \(\|\Pi_N v\|_{C^a}\), proving the first part.

Since \(F_K=S F_K^*\), one has \(F_Kg-v=ic F_K v\). Take \(m=\lceil\log\log n\rceil\), so \(D_m(v)\) is bounded by the first estimate and the bound for \(D(v)\). Apply the upper estimate of Proposition 449 at \(m\) to all differentiated plane tests of fixed orders up to \(a\). This proves the second part.

For the exact criterion let \(b\) denote the Riesz vector of \(\ell_I\). On the fixed space of the conjugation \(J\), boundedness in (450.2) is equivalent to \(b\in Z+JZ\), with the algebraic sum. To see this, decompose the complex functional into real and imaginary parts on that real space, and extend each continuous real functional on the corresponding \(W\)-image by real Hahn–Banach. Each is the real part of a bounded complex-linear functional of \(W\), hence of an angular pairing with a vector \(z\in Z\). On \(Jg=g\), its real part is the pairing with \((z+Jz)/2\). Equality on the real space determines the complex functional on all inputs. Conversely each such sum has the bound by the same conjugation formula. The estimate for \(JS\) gives \(JS Z=Z\) by duality, so \(JZ=S Z\) and
\[
             Z+JZ=Z+F_K Z=Z+F_K^*JZ.
\]
Here \(F_K^* S=F_K\). From (448.1) the Riesz vector is \(F_K^*Jh\), also for distributional \(h\). Proposition 448 applied to \(h-z\) now gives the stated criterion.

For \(h=\delta_d\), \(z\in L^2\) and the entire wave \(p-H_z\) has no real zero patch by reference 38. We detail why any smooth embedded curve in its real zeros is analytic. Write \(f=|p-H_z|^2\), real analytic in real space. Near a point of the curve take \(t\) along its tangent and two independent coordinates \(y,w\) in the normal plane. Choose the coordinate axes there so \(f\) is nontrivial on both of their germs, possible since the normal plane cannot be a zero patch. Weierstrass preparation in \(w\) and reduction to the square-free polynomial over the field of real meromorphic germs in \(t,y\) give a nonzero analytic germ \(D(t,y)\) off whose zeros all distinct roots are simple roots of the reduced polynomial. Indeed include in \(D\) all denominators in the reduction and the nonzero discriminant numerator, so that the original polynomial and the reduced one have the same zero set off \(D=0\) by the polynomial divisibilities in both directions up to a power. A simple real root would give a real analytic surface patch by the implicit function theorem. Hence \(D(t,y(t))=0\). A smooth graph satisfying this nonzero planar analytic equation is analytic, by the one-variable convergent branch argument of Proposition 381 (first divide out any common power of \(t\)). Interchanging \(w,y\) proves analyticity of both graph coordinates. Finally the real test costs increase to the optimal constant in (450.2) by pointwise convergence of denominators. This argument imposes no realization of a second physical input.

# Proposition 451. A quantitative interpolation problem on the whole seam, with a sharp example on actual crossing geometries

## statement

Use the two-sided crossing norm in Proposition 450, and set
\[
 b_n^{\mathbb R}(I)=\sup_{Jg=g,\ g\ne0}|\ell_I(g)|/D_n(g).
\]
On \(Z\) use the quotient norm
\(\|z\|_Z=\inf_{W^*a=z}\|a\|\) for \(Wg=(W_Ag,W_Bg)\). For a fixed \(I=H_h\) one has, uniformly in large \(n\),
\[
 1+b_n^{\mathbb R}(I)\ \asymp\
  1+\inf_{z\in Z}\big(\|z\|_Z+\sqrt{\log n}
                      \|I-H_z\|_{L^2(\Sigma,ds)}\big).               \tag{451.1}
\]
For two intersecting balls with transverse circular rim and center line parallel to \(d\), the real costs for \(p\) stay bounded. If a crossing geometry has an entire circular rim component with plane normal not parallel to \(d\), then
\[
                      b_n^{\mathbb R}(p)=(\log n)^{1/4+o(1)}.       \tag{451.2}
\]
These examples use the reciprocal functional of the filled exterior and the two true chamber maps. No agreement of the original two ball columns is asserted.

## proof

Complexify the real test space. Writing \(g=(g+Jg)/2+i(g-Jg)/(2i)\) shows that the real cost is comparable with the norm of the complex functional tested against
\[
        D(g)+D(Jg)+\epsilon_n\|g\|_2
        \ \asymp\ D(g)+D(F_K^*g)+\epsilon_n\|g\|_2 .
\]
Indeed \(Jg=(JS)S^*g\), \(D(JSf)\asymp D(f)\) by Proposition 450, and \(S^*=1-ic F_K^*\). By extension from the product of the three spaces, the latter dual cost is equivalent to the infimum of
\[
 \|a\|+\|b\|+\|v\|,\qquad
      F_K^*Jh=W^*a+F_K W^*b+\epsilon_n v .
\]
All equalities hold in angular \(L^2\), with distributional action in the displayed left term. The involution \(JS\) is an isomorphism of \(Z\) with its quotient norm by the same estimate and duality. Thus \(F_K W^*b=F_K^*Jz\), \(z=JS W^*b\), and the cost becomes comparable to
\[
            \inf_{z\in Z}\{\|z\|_Z+{\cal D}_{\{A,B\}}(n;I-H_z)\}.
                                                                    \tag{451.3}
\]

Here are uniform details for using Proposition 449 with changing test. Set \(B_z=1+\|z\|_Z\) and \(I'=I-H_z\). The \(C^1\) norm of \(I'\) on the housing, and the local \(H^1\) norms of its filled total and scattered fields, are \(O_I(B_z)\) by \(\|z\|_2\le C\|z\|_Z\). In the upper lift estimate replace the bound for \(|I'|\) near the curve by \(|I'(\gamma(s))|+C B_z r\). The cost of the two outer lifts is then \(O_I(B_z+\sqrt{\log n}\|I'|_\Sigma\|_2)\), by integration in the tube with the same polynomial cutoff. The near term costs \(O_I(B_z)\). Conversely, with \(b'={\cal D}_{\{A,B\}}(n;I')\), the lower estimate for \(w\) holds with \(B_z+b'\) in place of \(1+b_n\). Cover all of the rim by finitely many arcs with closed interior angular sectors of positive width. On the corresponding \(n^{-\tau}\le r\le r_0\) sectors the norm of \(I'/r\) is at least \(c\sqrt{\log n}\|I'|_\Sigma\|_2-C_I B_z\) by the \(C^1\) estimate. Hardy and the propagated exponentially small error bound that norm by \(C_I(B_z+b')\). Applying these two estimates in (451.3) proves (451.1).

For coaxial balls and axial plane, rotations preserve the paired norm, hence also \(Z\) and its norm. The evaluation \(z\mapsto H_z(y)\) at any one point of the rim is a nonzero continuous functional on the axisymmetric angular \(L^2\) space. Indeed averaging its exponential kernel over azimuth gives a continuous function nonzero at the axial directions. Also \(Z\) is dense in \(L^2\) by injectivity of \(W\) on the nonempty rooms. The rotational average maps \(Z\) into \(Z\), by averaging the preimage under \(W^*\) with a rotation-invariant housing and center, which one can use by (448.3). Thus some axisymmetric \(z\in Z\) has nonzero evaluation, constant around the circle. Scaling reproduces the constant \(p|_\Sigma\).

For the oblique case, center coordinates at the center of the component of radius \(r_*>0\). The degree-\(j\) angular block of the recentered input \(z\in Z\) has norm at most \(\|z\|_Z\exp(-j\log j+C(j+1))\) by testing against a recentered unit block and using (444.4) on the true \(W\). Its regular wave contributes another such factorial factor and has azimuthal orders at most \(j\) on the circle. Hence for positive integer \(l\)
\[
       |(H_z|_{\rm circle})_l|
                  \le \|z\|_Z\exp(-2l\log l+C'(l+1)).
\]
On the other hand the corresponding coefficient of \(p\) has modulus \(|J_l(k r_* |d_{\rm tan}|)|=\exp(-l\log l+O(l))\) for large \(l\), by the leading term of the fixed positive argument Bessel series. Here \(d_{\rm tan}\ne0\) is the component parallel to the circle plane. Pick \(l\) with \(l\log l=\tfrac14\log\log n+O(\log l)\). If the \(H_z\) coefficient is at least half the plane coefficient in modulus, the first cost on the right of (451.1) is at least \((\log n)^{1/4-o(1)}\). Otherwise the second cost is that large. Proposition 450 gives the upper bound. Thus the distinction among these real costs can be present already on ordinary, inequivalent smooth bodies.
