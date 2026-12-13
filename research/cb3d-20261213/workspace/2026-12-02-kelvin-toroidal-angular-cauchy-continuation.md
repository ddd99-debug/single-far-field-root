# Azimuthal analytic width for the Kelvin-transformed Cauchy problem on a toroidal collar

## Continuation to the full prescribed meridian depth

Let \(f(w)\) be a regular univalent positive-radius meridian parametrization on the annular collar \(|\log|w||<\tau\), with the real wall at \(|w|=1\). Write \(f^\#(w)=\overline{f(\bar w)}\). The coordinate in the meridian plane is \(\alpha=\rho+iz\). Let \(I\) be a three-dimensional real Möbius transformation conformal and regular in an open neighborhood of the rotated real collar. Denote its conformal length factor by \(\Omega\). For inversion in a sphere of radius \(a\) centered at \(c\) the factor is \(a^2/|X-c|^2\). The center may be off the rotation axis.

For a genuine physical total field \(U\) on the fluid side of the transformed analytic wall define \(u=\Omega^{1/2}\,U\circ I\), and \(\psi=\sqrt{\rho}\,u\). Assume its Dirichlet trace is zero. Suppose the inward log-radial Cauchy derivative on the wall,
\[
 h(\theta,\phi)=\left.\partial_t
       \psi\big(f(e^{-t+i\theta}),\phi\big)\right|_{t=0},
\]
is holomorphic for \(|\operatorname{Im}\theta|<\tau\) and \(|\operatorname{Im}\phi|<B\), locally bounded on smaller closed strips. This is a hypothesis on the true physical Cauchy data. Constants for the size of these data may depend on the physical frequency and illumination. On the real wall this derivative is the physical conormal composed with the wall map multiplied, up to the normal orientation, by
\(\sqrt{\rho}\,\Omega^{3/2}|e^{i\theta}f'(e^{i\theta})|\). The terms from differentiation of the scalar factors vanish because the physical trace is zero. The positive length factor on the real circle has its usual periodic holomorphic continuation on a sufficiently thin collar by pairing \(w f'(w)\) with the reflected reciprocal derivative.

For precise geometric bounds fix real \(\theta\) and put
\[
 \alpha= f(e^{i\theta+x}),\qquad
 \beta=f^\#(e^{-i\theta+y}),\qquad
 \rho=(\alpha+\beta)/2,\qquad z=(\alpha-\beta)/(2i).
\]
Consider the real triangles in the \((x,y)\)-plane corresponding to \(0\le t<\tau\), \(|v|<\tau-t\) under \(x=-t+v,\ y=-t-v\). Assume on these triangles and sufficiently small complex neighborhoods of each strictly smaller closed triangle that \(\rho\ne0\) and \(\Omega\) is holomorphic for \(|\operatorname{Im}\phi|<B\). Suppose
\[
                 M=\sup\left|\frac{\alpha_x\beta_y}{\rho^2}\right|<\infty
\]
on the real triangles, uniformly in \(\theta\). The functions are assumed bounded on compact subtriangles and smaller azimuthal strips. In particular one can ensure all geometric hypotheses by taking a sufficiently small fixed \(B>0\) and then a much thinner meridian collar in a uniformly bounded \(C^1\) complex parametrization chart about a fixed positive-radius real wall missing the Möbius pole. For the independent variables on these triangles the two parametrization values stay \(O(\tau)\) from their common physical parameter values. The azimuthal rotation adds \(O(B)\) on a fixed compact collar. Smallness relative to the real separation from the complexified pole divisor and the axis then preserves both denominators. A real pole-free statement about a given collar of arbitrary width alone would not give those complex bounds.

If
\[
                      B>\frac{e}{\sqrt2}\sqrt{M}\,\tau ,             \tag{1}
\]
then the physical field has a single-valued real-analytic Helmholtz continuation through every point \(I(f(e^{-l+i\theta}),\phi)\) of the indicated collar, for all \(0\le l<\tau\). For fixed \(l\) it is holomorphic locally in the two meridian variables and throughout every smaller azimuthal strip of width
\(b<B-e\sqrt{M/2}\,l\). Here this refers to the pulled-back field; applying the analytic, nonsingular coordinate and Kelvin factors gives the real Helmholtz germ in physical coordinates. The same argument with the signs reversed treats the other radial side whenever the analogous geometric bounds hold. The sufficient width (1) is independent of \(k\). In the application in which the physical material is the bounded image of the reference solid and the excluded core is its inner filled leaf \(K\), gluing to the known physical exterior gives a single-valued extension throughout the complement of \(I(K)\).

## The mixed equation

In dimension three the Kelvin identity gives
\(\Delta u+k^2\Omega^2u=0\). This follows from the standard Laplacian covariance under similarities and \(\Delta(|X|^{-1}v(X/|X|^2))=|X|^{-5}(\Delta v)(X/|X|^2)\), then composition. Cylindrical differentiation gives
\[
 \psi_{\rho\rho}+\psi_{zz}+\rho^{-2}\psi_{\phi\phi}
          +\big(k^2\Omega^2+(4\rho^2)^{-1}\big)\psi=0 .
\]
Let \(P(t,v,\phi)\) be the pullback by the independent complex meridian coordinates above, with \(\theta\) temporarily fixed. Since \(\partial_\rho^2+\partial_z^2=4\partial_\alpha\partial_\beta\), it obeys
\[
 P_{tt}-P_{vv}= A P_{\phi\phi}+D_k P,\quad
 A=-\frac{\alpha_x\beta_y}{\rho^2},\quad
 D_k=-\alpha_x\beta_y\big(k^2\Omega^2+(4\rho^2)^{-1}\big).          \tag{2}
\]
On the full initial segment one prescribes \(P(0,v,\phi)=0\) and
\(P_t(0,v,\phi)=h(\theta-iv,\phi)\). Indeed when \(t=0\) the meridian arguments in \(f,f^\#\) are \(e^{i\theta+v}\) and \(e^{-i\theta-v}\). This is the complexified zero trace and physical normal derivative at angular parameter \(\theta-iv\). No rotational invariance of the physical field or of \(D_k\) is used.

## Convergent integral series and its width loss

Set \(H(v,\phi)=h(\theta-iv,\phi)\). The one-dimensional wave formula in \(t,v\) reads
\[
 \begin{split}
 P_0(t,v,\phi)&=\frac12\int_{v-t}^{v+t}H(w,\phi)\,dw,\\
 (\mathcal V F)(t,v,\phi)&=\frac12\int_0^t
       \int_{v-(t-s)}^{v+(t-s)}
       \big(A(s,w) F_{\phi\phi}(s,w,\phi)+D_k(s,w,\phi)F(s,w,\phi)\big)
                       \,dw\,ds,\\
 P&=\sum_{n\ge0}\mathcal V^n P_0 .
 \end{split}                                                       \tag{3}
\]
For complex variables the integrations are along straight affine segments. Equivalently take \(s=ut,\ w=v+(1-u)t\eta\) with \(0\le u\le1\), \(-1\le\eta\le1\). Every evaluation in the nested integrals belongs to the original characteristic triangle. On its real part the boundary data are used only for \(|v|\le l\) when the final point is \((t,v)=(l,0)\). For \(l<\tau\), a sufficiently small complex neighborhood of this point and additional small complex shifts of the base angle have all evaluations inside the available open domains. This uses the positive margin \(\tau-l\).

Fix \(l<\tau\), an output azimuthal width \(b\), and an input width \(b+\delta<B\) with \(\delta>e\sqrt{M/2}\,l\). By compactness one may mildly enlarge the final neighborhood and \(l\), replace \(M\) by a slightly larger upper bound there, and retain the strict inequality. Denote a local bound for \(D_k\) on its input strip by \(N_k\), and one for \(H\) by \(H_0\).

In a word of \(n=m+p\) iterations take \(m\) copies of \(A\partial_\phi^2\) and \(p\) copies of the multiplication by \(D_k\). Only the \(m\) derivative copies consume angular width. At each such copy use a width \(\delta/m\); Cauchy's integral estimate costs at most \(2m^2/\delta^2\). A derivative may fall on an arbitrary earlier coefficient \(D_k\). This estimate applies to the entire previously formed holomorphic product and includes all such derivatives. The other \(p\) copies cost \(N_k\) apiece. For each word the wave integrals contribute \(H_0|t|^{2n+1}/(2n+1)!\). Inductively the absolute scalar integral at one step is
\(\int_0^{|t|}(|t|-s)s^{j}/j!\,ds=|t|^{j+2}/(j+2)!\), starting with \(\|P_0\|\le H_0|t|\).

There are \(\binom{m+p}{m}\) such words and
\[
 \frac{\binom{m+p}{m}}{(2m+2p+1)!}
        \le\frac{1}{(2m)!(2p+1)!}.
\]
For example, choosing \(m\) elements from \(m+p\) embeds by taking disjoint pairs into the choices of \(2m\) elements from \(2m+2p+1\). Consequently a locally uniform majorant for (3) is
\[
 H_0 |t|
 \left[\sum_{m\ge0}
   \frac{(2M m^2 |t|^2/\delta^2)^m}{(2m)!}\right]
 \left[\sum_{p\ge0}\frac{(N_k |t|^2)^p}{(2p+1)!}\right].           \tag{4}
\]
The \(m=0\) term is one. The second series converges at every finite \(N_k|t|^2\); it equals \(\sinh(|t|\sqrt{N_k})/(|t|\sqrt{N_k})\), interpreted continuously at zero. The first converges whenever \(\delta>e\sqrt{M/2}\,|t|\), using \((2m)!\ge (2m/e)^{2m}\). Thus no bound on \(N_k\) independent of the frequency is needed to retain the same meridian and azimuthal domains.

The integrals are holomorphic in \(t,v,\phi\) and the base angle on the small neighborhoods just described. Normal convergence gives holomorphy of their sum. On slightly smaller output strips, ordinary Cauchy estimates justify two derivatives and substitution in (3), or one may first sum the integral equation and then differentiate the wave formula. It follows that the sum solves (2) with the prescribed Cauchy data. Analytic Cauchy uniqueness identifies it near the physical wall with the actual analytic germ from the exterior. Alternatively the Taylor series in \(t\) is determined recursively by (2) from its zeroth and first coefficients. Changes of \(\theta\) are compatible with the shift \(\theta-iv\) throughout (3), as the coefficients also depend on \(\theta,v\) by that combination. Hence overlapping meridian charts agree, and the real-periodicity of the Cauchy data and geometry in both angles gives a single-valued field on the whole real collar. The endpoint \(l=\tau\) is not required.

The linear order of the angular width loss is intrinsic even in a constant-coefficient model. For \(A=-a^2\), \(a>0\), \(D_k=0\) and \(v\)-independent data \(H=\sum_{n\ge1}e^{-Bn}e^{in\phi}/n^2\), the \(n\)-th solution coefficient is \(e^{-Bn}\sinh(a n t)/(a n^3)\). At \(t>0\) its lower azimuthal half-strip has width \(B-a t\) as long as \(at<B\). The factor \(e/\sqrt2\) in the sufficient condition comes from the simple Cauchy majorant above.

The analytic extension of the *physical* conormal to the two independent input strips and any identification of nonremovable singularities on the inner core are separate hypotheses or arguments. This result supplies the continuation in the entire open collar once those Cauchy data and geometric bounds are available.
