# Proposition 247. Oscillatory Dirichlet energy along curves on an arbitrary wall

## statement

Let \(\Gamma\) be a smooth original wall, \(\Lambda\) the outgoing exterior Dirichlet-to-Neumann map with material outward normal, and \(P=-(\Lambda+\bar\Lambda)/2\), with \(\bar\Lambda v=\overline{\Lambda\bar v}\). Use \(\langle u,v\rangle=\int\bar u v\). Take \(\theta,\chi\) smooth real on a patch, \(\chi\) compactly supported there, \(a=|\nabla_\Gamma\theta|>0\). Put \(e=\nabla_\Gamma\theta/a\), and let \(f\) be the perpendicular unit tangent to a level curve. Write \(S=\nabla_\Gamma\nu\), \(p_1=S(e,e)\), \(q_1=S(f,f)\), \(\tau=S(e,f)\), \(g=\chi/a\). With \(\kappa\) the Euclidean curvature of the curve and \(s\) its arclength, the energy at \(v_N=\chi e^{iN\theta}\) has an expansion in decreasing integer powers of positive \(N\) beginning with
\[
 \langle v_N,P v_N\rangle
 =N\int_\Gamma a\chi^2+\frac12\int_\Gamma q_1\chi^2
 +\frac1{2N}\int d\theta\int_{\{\theta=\mathrm{const}\}}
       \left[|\partial_s g|^2+
                 \left(\tau^2-k^2-\frac{\kappa^2}{4}\right)g^2\right]ds
 +O(N^{-2}).
\]
The expansion can be differentiated along any smooth one-parameter change of the phase on a relatively compact region with gradient bounded away from zero. One may use a band of closed regular levels as well.

## proof

Use exterior normal distance \(t\) and put \(\sigma=Nt\). The volume multiplier is \(1+Ht+Kt^2\), with \(H=p_1+q_1\), \(K=p_1q_1-\tau^2\); the tangential inverse metric relative to its initial value is \(I-2tS+3t^2 S^2+O(t^3)\). Write the solution as \(e^{iN\theta}\) times an amplitude with leading term \(A=\chi e^{-a\sigma}\). The normal distance energy form is the integral of \(|\nabla u|^2-k^2|u|^2\) with this metric and volume.

We justify use of this expansion at the boundary. At each further order the equation after division by \(N^2\) requires solving \((-\partial_\sigma^2+a^2)A_j=e^{-a\sigma}P_j(\sigma)\) with zero trace, where \(P_j\) is polynomial in \(\sigma\) with smooth coefficients supported on the patch. For a polynomial \(T\) the reduced operation is \(2aT'-T''\), onto the polynomials with \(T(0)=0\) imposed on the input, by descending degree. Cut off the resulting finite sum at fixed normal depth. The cutoff error is exponentially small. Expanding the smooth metric through the needed degree bounds every remaining error by the corresponding power of \(N^{-1}\) times a polynomial in \(\sigma\) times \(e^{-c\sigma}\), with at most two powers of \(N\) restored in the equation. Thus any desired inverse power in the volume \(L^2\) norm is obtained by taking sufficiently many terms. The construction persists after a fixed number of parameter derivatives, each losing at most a fixed power of \(N\). The fixed-frequency outgoing estimate of Proposition 241 controls the solution error in \(H^1\) locally and its normal trace in \(H^{-1/2}\) by Green's identity. The same applies to the incoming problem. Hence integration by parts on the cutoff solution computes the displayed energy to arbitrary algebraic order. Flux through a remote sphere is absent for this compact comparison; the residual term is arbitrarily small. Oppositely oscillating packets have pairings smaller than every inverse power by integration by parts on the patch. The expansion also works with a smooth complex amplitude. In particular the incoming and outgoing maps have identical local expansions.

Divide the energy by \(N\). Its leading amplitude form is \(\int (|A_\sigma|^2+a^2|A|^2)d\sigma\,dS\), stationary for the specified \(A\) against zero-trace variations. Its term at \(N^{-1}\), evaluated first at a variable amplitude \(V\), is
\[
 \int\big[\sigma H|V_\sigma|^2+\sigma(H-2p_1)a^2|V|^2+
               2a\Im(\bar V D_e V)\big]\,d\sigma\,dS .
\]
At \(A\) this gives \(\int q_1\chi^2/2\). Write
\(m=\operatorname{div}_\Gamma e\), \(\alpha=D_e\log a\), \(\beta=D_f\log a\), \(y=a\sigma\), with subscripts on \(\chi\) denoting directional derivatives. The first variation of the last display at \(A\) is \(2\Re\langle \delta V,F\rangle\), where integration by parts gives
\[
 F=a e^{-y}\{(H-2p_1 y)\chi
            -i[2\chi_e+(m+\alpha-2\alpha y)\chi]\}.
\]
The first solution correction is \(-(-\partial_\sigma^2+a^2)^{-1}F\) with zero trace by the order-one equation. The coefficient at \(N^{-2}\) of the divided energy therefore equals the direct metric term evaluated at \(A\) minus the quadratic inverse form of \(F\). The second solution correction contributes zero by leading stationarity.

For completeness the direct term, as density against \(dS/a\), is
\[
 (p_1^2+\tau^2)\chi^2/4+|\nabla_\Gamma\chi|^2/2
 -\chi(\alpha\chi_e+\beta\chi_f)/2+
 (\alpha^2+\beta^2)\chi^2/4-k^2\chi^2/2.
\]
Here \(2K-2Hp_1+3(p_1^2+\tau^2)=p_1^2+\tau^2\) and the gradient of \(A\) produces the two logarithmic derivatives. For \(-\partial_y^2+1\) the zero-trace decaying inverse on \(e^{-y}(c-2d y)\) gives \(e^{-y}[(c-d)y/2-d y^2/2]\). The inverse form to subtract in the same density is
\[
 \tfrac18\left[
 ((q_1-p_1)^2+p_1^2)\chi^2+
 (2\chi_e+(m-\alpha)\chi)^2+\alpha^2\chi^2\right].
\]
Integrate \(-m\chi\chi_e/2\) by parts against \(dS/a\). The frame identities
\(\nabla_e^\Gamma e=\beta f,\ \nabla_f^\Gamma e=m f\)
follow from symmetry of the Hessian of \(\theta\) and the definition of \(m\). The surface curvature identity is
\(D_e m-D_f\beta+\beta^2+m^2=-K\), obtained by commuting these covariant derivatives. The difference after integration is
\[
 \int_\Gamma \left\{\frac12(\chi_f-\beta\chi/2)^2+
 \frac18(4\tau^2-q_1^2-m^2+2D_f\beta-\beta^2-4k^2)\chi^2\right\}\frac{dS}{a}.
\]
Finally \(dS/a=ds\,d\theta/a^2\). Substitute \(\chi=ag\) and integrate \(\beta g\partial_s g\) by parts on the curve. All \(\beta\) terms cancel, and \(\kappa^2=m^2+q_1^2\) by the tangential and normal parts of \(D_f f\). This proves the formula.

# Proposition 248. A necessary global topology at a local extremum of the physical discrepancy

## statement

Fix any original \(A,B\) and set \(J=\|F_A-F_B\|_{L^2(S^2)}^2\) at the prescribed pure plane. Suppose \(J>0\) and it has a local minimum or maximum under arbitrary smooth small normal deformations of \(A\) alone. Write \(q_A=\partial_\nu U_A\). On any regular phase arc of \(q_A\ne0\), set \(\theta=\arg q_A\) locally, and use \(e,f,\tau,\kappa,s\) from Proposition 247. Then for all smooth real \(g\) compactly supported along the arc, or periodic on a closed regular level component,
\[
            \int\left[(g')^2+(\tau^2-k^2-\kappa^2/4)g^2\right]\,ds\ge0.     \tag{248.1}
\]
If \(q_A\) is nowhere zero, the entire wall of \(A\) must be a torus. Thus at a body of any other genus with nowhere-zero pressure, an attained local extremum of this norm forces exact equality of the original far fields. No relative location or geometric assumptions on \(B\) are needed.

## proof

Put \(D=F_A-F_B\) and let \(Z\) be the mathematical total field at \(A\) with Herglotz density \(\overline{D(-\omega)}\) in the convention \(\int e^{ik\omega\cdot x}g(\omega)d\omega\). The adjoint pressure is \(q_Z\). If \(w\) is outgoing with trace \(t\), Green's identity with the total field of incidence \(-\theta\) gives \(w^\infty(\theta)=\int_{\partial A}q_{A,-\theta}t\) in FF4. For a straight normal graph of speed \(h\), the first and second outgoing derivatives of the true field have traces
\[
       -h q_A,\qquad 2h\Lambda(hq_A)+Hh^2q_A ,
\]
where \(H=\operatorname{div}_\Gamma\nu\). These follow by twice differentiating the complete zero condition and using \(\partial_\nu^2 U_A=-Hq_A\). To justify the differentiations, extend the motion smoothly into a collar, identically fixed near a housing sphere. The pulled-back problem has fixed Dirichlet trace zero and the same outgoing sphere condition. Its coefficients depend smoothly on the small motion parameter, and its inverse near zero is smooth by the bounded inverse and Neumann series for the perturbed form. Local boundary regularity, or differentiation of this equation with the smooth coefficients and elliptic estimates, gives the same dependence in every fixed smooth norm on a smaller collar after pullback. This permits the ordinary chain rule for traces. These are the actual shape derivatives used in native record 72-U2B3.

Stationarity therefore gives \(\Re(q_Z q_A)=0\) pointwise. On a nonzero patch write \(q_A=r e^{i\theta}\), \(q_Z=i b\bar q_A\) with smooth real \(b\). It is impossible for \(b\) to be constant on an open patch. Otherwise by zero Cauchy data \(Z=i b\overline{U_A}\) throughout the connected own exterior. The smooth incident density of \(Z\) gives \(O(|x|^{-1})\) at infinity by spherical integration, incompatible with the plane unless \(b=0\). Then its incident field is entire outgoing, hence zero, so \(D=0\) by Fourier uniqueness.

The Hessian on speeds \(h=\chi\cos(N\psi)/r\) supported on a regular real phase patch of \(\psi\) is, up to terms decaying faster than all powers of \(N^{-1}\),
\[
             4\Im\langle b h q_A,P(h q_A)\rangle .
\]
Indeed the second trace term with \(H\) drops by stationarity. The squared first far derivative term is rapidly small by the smooth full kernel and nonstationary phase. The remaining term is \(4\Re\int h q_Z\Lambda(h q_A)\), and the outgoing and incoming expansions agree by Proposition 247. Define
\[
 E_N(\psi)=\langle\chi e^{iN\psi},P(\chi e^{iN\psi})\rangle .
\]
Real symmetry and self-adjointness of \(P\) follow from exterior Green reciprocity. Consequently
\[
       \Im\langle b\chi e^{iN\psi},P(\chi e^{iN\psi})\rangle
          =\frac1{2N}\left.\partial_t E_N(\psi+t b)\right|_{t=0}.
\]
Separating the two cosine packets, reversing the sign in the second by conjugation and discarding their rapidly small cross terms gives the Hessian as
\[
 \frac1{2N}\partial_t
   \big[E_N(\psi+\theta/N+t b)-E_N(\psi-\theta/N+t b)\big]_{t=0}
 \quad\text{modulo rapidly decreasing terms}.
\]
Its leading \(N^{-1}\) coefficient is
\(\int\chi^2 (D_l b)(D_l\theta)/|\nabla\psi|\,dS\), where \(l\) is a unit tangent perpendicular to \(\nabla\psi\). Thus at every point and for every tangent \(l\), the two derivatives have product nonnegative at a minimum, nonpositive at a maximum. At regular points of \(\theta\) this forces \(db\) proportional to \(d\theta\) with the corresponding sign. In any small level band with connected fibers, \(b=B(\theta)\) with \(B'\ge0\) or \(B'\le0\), nonzero on a dense set of levels since \(b\) cannot be constant on an open set. Such a band exists about any compact embedded regular subarc, or about a closed regular component, by the flow of \(\nabla\theta/|\nabla\theta|^2\).

Now take \(\psi=\theta\). For \(n>0\) put \(I(n)=(2n)^{-1}\partial_t E_n(\theta+t B(\theta))|_{0}\). The Hessian is \(I(N+1)-I(N-1)\) to all algebraic orders. Under this change of phase the order-zero coefficient in Proposition 247 stays fixed, the leading density is multiplied by \(1+tB'\), and the \(n^{-1}\) density including its level measure is multiplied by \((1+tB')^{-1}\). In fact the curves stay fixed and \(g=\chi/a\) is divided by \(1+tB'\). Hence
\[
 I(n)=\tfrac12\int a B'\chi^2\,dS
 -\frac1{4n^2}\int B'(\theta)\,d\theta
       \int\left[(\partial_s g)^2+(\tau^2-k^2-\kappa^2/4)g^2\right]ds
 +c_3 n^{-3}+O(n^{-4})
\]
for a coefficient \(c_3\) independent of \(n\). The Hessian at order \(N^{-3}\) is exactly the weighted double integral. By its required sign and localization in \(\theta\), (248.1) holds where \(B'\ne0\) and hence by continuity everywhere on the band. Any prescribed level amplitude is obtained by smoothly extending it to the band and multiplying by \(a\) and a transverse cutoff.

Suppose finally \(q_A\) has no zeros. The circle-valued phase cannot be constant on any open patch, by Cauchy uniqueness for a real quadrature and its incident behavior at infinity. Regular points are therefore dense. The regular level circles belonging to globally regular values are dense as well by Sard's theorem and openness of a submersion near every regular point. Let \(C\) bound the norm of \(S\) on the compact wall. On each such circle of length \(L\), (248.1) with \(g=1\) gives \(\int\kappa^2 ds\le 4C^2 L\). The unit tangent has zero mean and derivative of length \(\kappa\), so the periodic Poincaré inequality gives \(4\pi^2/L\le 4C^2 L\). In particular \(L\) is bounded below. A fixed smooth cutoff in arclength, one on a short interval about any chosen point and zero outside a slightly larger interval shorter than this lower bound, gives from (248.1) a uniform bound on \(\int\kappa^2 ds\) on every such short interval.

Thus the unit-speed curve segments about any sequence of these points have uniformly \(1/2\)-Hölder tangents, by Cauchy–Schwarz. At each limiting point of the wall there is a unique possible limiting unoriented tangent line. Indeed two different lines would give, by subsequences, two \(C^1\) limiting arcs crossing transversely in a surface chart. Such a transverse intersection persists under small \(C^1\) perturbations with intersections interior to both intervals, contradicting disjointness or the unique tangent to a common regular level. This gives a continuous tangent line field on the entire compact wall, by uniqueness of limits on a dense set and compactness of the projective tangent bundle. On its orientation double cover it gives a nowhere-zero tangent vector, so the cover has Euler characteristic zero and so does the wall. A connected compact embedded boundary in three-space is orientable, hence has genus one. This proves the claim.

This extremum criterion does not produce an extremizing pair. At an actual equality the adjoint vanishes, and the argument that \(b\) cannot be constant is no longer available.

# Proposition 249. A nonzero discrepancy extremum requires actual pressure zeros

## statement

Keep the setting of Proposition 248. For a positive local extremal value of \(J\) write \(u=q_A\) and \(v=i\overline{q_Z}\). Off their simultaneous zeros these two functions have a common phase modulo \(\pi\). Locally write
\[
      (u,v)=r e^{i\theta}(\cos\beta,\sin\beta),\qquad r>0 .
\]
Both differentials \(d\theta,d\beta\) are nowhere zero on this open set. They are parallel. This implies that the pressure \(q_A\) must have a zero on the actual wall, regardless of its topology. If the two pressures have no common zero, each must vanish along smooth closed curves.

## proof

Stationarity gives \(\Im(\bar v u)=0\). The nonsmoothing part of the Hessian from Proposition 248 is
\[
                     4\Im\langle h v,P(h u)\rangle .                     \tag{249.1}
\]
Here the omitted terms have smooth kernels. The squared first variation has this property by smoothness of the far kernel. For the contribution from the imaginary part of the outgoing map this follows by Green flux and polarization, since \((\Lambda-\bar\Lambda)/(2i)\) pairs Dirichlet traces by the \(L^2\) product of their smooth angular radiation maps times \(k/(16\pi^2)\). Equation (249.1) is unchanged by a constant real rotation of the two functions, by self-adjointness of \(P\).

At a point where the pair is nonzero choose a rotation giving \(u_1=c u+s v\ne0,\ v_1=-s u+c v\), \(c^2+s^2=1,\ c\ne0\). Locally write \(u_1=R e^{i\theta}\) with \(R>0\), \(v_1=b u_1\), \(b\) real. Neither \(\theta\) nor \(b\) can be flat modulo constants at that point. For \(\theta\) such flatness would give a real quadrature of \(cU_A+s i\bar Z\) with identically zero Dirichlet trace and flat pressure. All its jets would be zero there by the equation in normal coordinates. The finite boundary order lemma in reference 17 (Lemma 1, harmonic lift of the Helmholtz solution) forces the quadrature to vanish throughout the connected own fluid, impossible because \(c\ne0\) and \(Z=O(1/|x|)\). For \(b\), flatness would similarly force the entire field
\[
       (-s-b_0c)U_A+(c-b_0s)i\bar Z
\]
to vanish, where \(b_0\) is its value at the point. The independent fields cannot satisfy this relation: the plane forces the first coefficient to vanish, and \(Z\) is nonzero since \(D\ne0\). In particular \(b\) cannot be constant on any patch. The proof of Proposition 248 using (249.1) now gives \(db\) parallel to \(d\theta\) and (248.1) on every compact regular phase arc.

Take orthonormal surface coordinates centered at the point. Write \(A,B\) for the first nonconstant terms of \(\theta,b\), homogeneous polynomials of degrees \(m,n\ge1\). We claim \(A\) is a pure power of a linear form up to a scalar. For each \(a_0\ne0\) the level \(A=a_0\) is regular by Euler's homogeneous identity. Dilate the surface chart by \(1/\epsilon\). The phases
\((\theta(\epsilon x)-\theta(0))/\epsilon^m\)
converge smoothly on compact sets to \(A\). Thus compact regular arcs of the polynomial level are smooth limits of level arcs on the dilated walls, by normal projection and the implicit function theorem. Apply (248.1) to the corresponding test on the original wall and multiply by \(\epsilon\). The \(k^2\) and \(\tau^2\) terms disappear, since the original shape tensor is bounded. Arclength and curvature in rescaled variables converge, giving
\[
                      \int (|g'|^2-\kappa^2 g^2/4)\,ds\ge0
\]
on the plane level, with the same assertion for closed components. Each component is complete since it is a closed regular plane curve. Nonzero curvature anywhere would contradict the inequality: take \(g=1\) on a fixed curved arc, decreasing to zero over arclength tending to infinity at both ends, or take the constant on a closed component. Thus all these components are full straight lines. Any two such lines are parallel, since otherwise different level values meet or a regular level crosses itself. The directional derivative of \(A\) along them vanishes on an open set, hence identically. After rotation \(A=a_1 x_1^m\). The first homogeneous equation \(dA\wedge dB=0\) gives \(B=b_1 x_1^n\), where \(a_1 b_1\ne0\).

It remains to exclude \(m+n>2\). For real compact smooth tests \(\chi\) on the coordinate plane having zero moments through a fixed sufficiently large order, take speeds \(h_\epsilon(y)=\chi(y/\epsilon)/R(y)\) in the chart. We will use the scaled form limit
\[
 \epsilon^{-1}\langle \phi(\cdot/\epsilon),P\psi(\cdot/\epsilon)\rangle
           \ \longrightarrow\ \langle\phi,|D_{\mathbb R^2}|\psi\rangle.  \tag{249.2}
\]
This holds also for tests converging smoothly on a fixed compact support. Here \(|D_{\mathbb R^2}|\) is the Fourier multiplier \(|\xi|\). To prove it, extend each rescaled boundary test by the decaying flat half-space Poisson solution at scale \(\epsilon\), cutting off inside a chart at distance \(\sqrt\epsilon\) from the center. The flat extension at unit scale has finite gradient energy and decays as \(O(|x|^{-2})\) with gradient \(O(|x|^{-3})\) at infinity by the half-space Poisson kernel. Its scaled gradient norm is \(O(\sqrt\epsilon)\), and the cutoff changes it by \(o(\sqrt\epsilon)\), including the differentiated cutoff term by the same decay. Its volume \(L^2\) norm is \(O(\epsilon^{3/2})\). In the flattened metric the residual against zero-trace tests of unit \(H^1\) norm is \(o(\sqrt\epsilon)\): the metric error is \(O(\sqrt\epsilon)\) on the support, the zeroth-order term has the volume bound just given, and the flat harmonic extension has zero form on such tests before cutoff. In this last comparison one may localize the tests by a fixed larger chart cutoff and use the same tail bound. The fixed outgoing estimate makes the correction \(o(\sqrt\epsilon)\) in \(H^1\) on a housing ball. Pairing with the other cutoff extension in Green's identity gives (249.2), since the flat extension has Fourier multiplier \(e^{-t|\xi|}\) in the normal variable. The incoming estimate is identical.

In (249.1) subtract \(b(0)\) and remove the constant phase. The test factors are now \((b-b(0))e^{i(\theta-\theta(0))}\chi(\cdot/\epsilon)\) and \(e^{i(\theta-\theta(0))}\chi(\cdot/\epsilon)\). Only one sine and one cosine enter the imaginary part. The scaled sine divided by \(\epsilon^m\) and the scaled \(b-b(0)\) divided by \(\epsilon^n\) converge smoothly to \(A,B\). Formula (249.2) shows that the Hessian divided by \(\epsilon^{1+m+n}\) tends to
\[
 4\{\langle B\chi,|D_{\mathbb R^2}|(A\chi)\rangle
             -\langle AB\chi,|D_{\mathbb R^2}|\chi\rangle\}.
\]
All smooth terms disappear by Taylor expansion of their kernels and the prescribed moment cancellations, for example through order \(m+n+2\). By the half-space Poisson kernel this is a nonzero real multiple of the quadratic form with locally integrable symmetric kernel
\[
       K(x,y)=\frac{(x_1^m-y_1^m)(x_1^n-y_1^n)}{|x-y|^3}.
\]
Indeed the off-diagonal kernel of \(|D_{\mathbb R^2}|\) is \(-1/(2\pi|x-y|^3)\); subtraction and symmetrization give the two differences, which also justify the integral at the diagonal. This form must have one sign on all the moment-canceling tests.

Choose a nonzero real \(C^\infty_c\) function \(h\) on the line killing those same moments, and a smooth probability bump \(\rho\) near zero. Use
\(\chi_t(x)=t^{-1}\rho(x_1/t)h(x_2)\).
All the required moments vanish. Its diagonal form is \(O(t^{m+n-2})\), since the numerator is bounded by \(C t^{m+n-2}|x_1-y_1|^2\) and the integral of the denominator's reciprocal in \(y_2\) is \(2/|x_1-y_1|^2\). If \(m+n>2\) Cauchy–Schwarz for the one-sign form forces the mixed limit against every such test supported in \(x_1>0\) to be zero. Hence the function
\[
         x_1^{m+n}\int\frac{h(y_2)\,dy_2}
                      {(x_1^2+(x_2-y_2)^2)^{3/2}}
\]
is a polynomial on that half-plane: the corresponding distribution factors through the finite list of moments. For each \(x_1>0\) decay as \(|x_2|\to\infty\) makes this polynomial zero. But the convolution kernel in that coordinate has nonzero integral and hence nonzero Fourier transform near zero. The entire Fourier transform of \(h\) would vanish there, a contradiction. Thus \(m=n=1\).

We have shown \(d\theta\ne0\) and \(db\ne0\) at every point of the patch. Since \(b\) is the tangent of the rotated real angle, this proves the differential assertions. If \(u\ne0\) everywhere, \(v/u\) would be a smooth real function with nowhere-zero differential on a compact wall, impossible. If \((u,v)\) is nowhere simultaneously zero, the real projective ratio is a submersion from the compact connected surface onto the projective circle. Its two coordinate fibers are nonempty compact smooth one-manifolds, proving the last claim.

The positive discrepancy assumption is essential in the proof. No extremum is inferred from a sequence of small mismatches.

# Original target

## statement

# 三维固定单位平面波声软障碍的 CB 唯一性问题

任意预先固定实数 \(k>0\) 和方向 \(d\in S^2\)。唯一物理入射是系数严格为一的 \(p(x)=e^{ikd\cdot x}\)。

障碍 \(D\subset\mathbb R^3\) 是非空、有界、路径连通的开集。它的整个边界是一侧嵌入的紧致连通 \(C^\infty\) 曲面，自身的完整外域 \(G_D=\mathbb R^3\setminus\overline D\) 连通。允许一切符合这些条件的嵌入和拓扑。两个物体的共同流体可以有有界分支。

在整个 \(G_D\) 上取声软总场 \(U_D=p+s_D\)，满足 \((\Delta+k^2)U_D=0\) 和 \(U_D|_{\partial D}=0\)。散射场 \(s_D\) 满足出射 Sommerfeld 条件。固定远场约定
\[
s_D(r\theta)=\frac{e^{ikr}}{4\pi r}F_D(\theta;d,k)+O(r^{-2}),\qquad \theta\in S^2 .
\]

解决以下数学问题。证明对于每对这样的障碍，在所有观察方向上 \(F_{D_1}(\theta;d,k)=F_{D_2}(\theta;d,k)\) 推出 \(D_1=D_2\)，或构造满足上述全部条件、在同一预设入射下有完全相同复远场的两个不同障碍。若使用标准化频率和方向，须给出返回给定 \(k,d\) 的精确变换。两种结论都要求完整论证和独立的全链核验。

## proof

**OPEN.** C023 (references 25–26) gives finite fibers. For a distinct pair, e069ec44db95bf21 (reference 27) gives strict nesting or exposed transverse crossings. The conormal condition in 9c6765dbbdd8695f (reference 29) removes the crossing case at its stated scope. References 31–32 prove a residual singleton fiber after perturbation in any prescribed wall patch, including the rank-one case. References 33–34 use C054(B) and 788781(T1) to produce a same-genus singleton by a localized change. The fixed exceptional pair in the target has undergone no such change. The comparison zero modes of reference 20 and the mixed incidence of references 15 and 24 retain their printed scopes. References 35–36 give sectorwise energy divergence for the toroidal limits under their stated hypotheses.

For fixed equal-data bodies, (26) constrains their two actual continuations even on hidden fluid. If the materials are disjoint above a level below \(b_F(n)\), a connected piece of one differing chamber must reach both physical walls there. In the strictly nested case reference 14 reduces equality to a complete shell eigenfunction reproducing \(p_d\) throughout \(D_+\). Proposition 14 shows that even exact interior and exterior agreement for all four real incoming and outgoing layer components can be realized by two displaced sheets. A single physical inner sheet still requires a complete zero wall of the actual continued field.

The complex-zero and focal constraints apply to fixed measured fields. They force the convex carrier to contain the centerline hull for round tubes around arbitrary space curves. Corollary 13a gives singleton data with arbitrarily many distinct cap heights passing the full paired-zero test. Formula (23) bounds the angular order of an exceptional match and allows an isolated zero at the prescribed incidence. The finite azimuthal spectrum theorem excludes that construction for a nonaxial body, while general scattered fields can have infinitely many modes. For a regular planar section, (27)–(28) determine the difference of the physical Cauchy data from the capped conormal transform. A full far-field match does not give this split. Proposition 22 obstructs a small deformation of the original integration cycle, and Proposition 23 exhibits a single atomic term acquired by continuation of a true unit-plane response. The visible-planar-patch result in Proposition 24 requires a reflecting patch on both candidates. The relative kernel in Proposition 25 loses its common output immediately for the stated mixed illumination. Proposition 26 excludes a finite real multipole representation, including at multiple centers, while leaving arbitrary physical conormals admissible. In Proposition 27 a continuation of a matched mixed-incidence field recovers the exact unit plane and the same outgoing field but loses both real wall traces. Proposition 28 does carry the zero hypersurface through a contact when the actual field extends through every real wall point touched by its circle. An arbitrary fixed pair need not supply those extensions. Propositions 29–30 distinguish the two signs at a nonreal contact without producing a physical continuation through it. The boundary jet in (32) applies on the accessible contact line, and rank two in the fluid allows exceptional zero surfaces. The nonumbilic case in Proposition 36 gives actual source area for every strictly nested hypothetical pair. Under a different illumination Proposition 37 has two radiating legal walls and distinct source and target phase ratios on an open grazing family. Proposition 38 excludes some continuously distributed source phases. A small shared material forces a discrepancy in a hidden chamber by Proposition 39; the data alone do not give equality in that chamber. The energy in Proposition 34 vanishes on a repeated level. Neither an unconditional uniqueness chain nor an exact distinct pair at the prescribed pure plane is available. No candidate has been submitted to the original verifier.
