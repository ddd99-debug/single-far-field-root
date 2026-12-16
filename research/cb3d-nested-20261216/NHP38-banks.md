# NHP38-4. Signed bank moments without truncating the two strip ends

Use NHP38-1–3 and the notations of NHP38-2. In particular \(h=(2q-\log N)/k\), \(S=s(t_*)\), \(s(t)=\tanh(\pi t/4)\), \(V^2=S/\zeta\), with its genuine choice of sign, and \(Q\) uses the actual radial lift. We retain both contacts together. Let \(m\) be normalized Haar measure on the unit circle. For any complex function \(f\) that is bounded by one and Lipschitz with constant at most one on **each open semicircle separately**, we have
\[
 \boxed{\displaystyle
 \mathbb E_q[{\bf1}_H \sqrt{dh}\,V f(S)]
                        =\frac{r_0}{\psi(0)}\int f\,dm+o(1).}           \tag{1}
\]
As before the error is in mean absolute value over common uniform levels \(q\in[N,2N]\) on the selected blocks, with a common majorant, so that \(f\) may depend on \(q\). The two independent jumps at \(1,-1\) are allowed. Actual \(S\) is never one of these endpoints. The corresponding formula with \(V\zeta\) in place of \(V\) has center \(\overline{r_0}\int S f(S)\,dm/\psi(0)\), by \(V\zeta=\overline V S\). The claim is not deduced from convergence of fixed Fourier coefficients of measures of possibly growing variation.

### Proof

Write \(f\) as a uniformly Lipschitz function on the circle plus bounded complex multiples of
\(\arg(1-S)\) and \(\arg(1+S)\). Indeed each argument has a nonzero jump at its own endpoint only and bounded angular derivative on both semicircles; subtracting the two jumps gives a continuous Lipschitz remainder. For the Lipschitz part write the decomposition
\[
              f(S)=F(S)+\overline{S G(S)}
\]
with \(F,G\) analytic in the disk and \(\int f\,dm=F(0)\). Both analytic parts have uniform \(C^\alpha\) bounds on the closed disk for \(\alpha=0.999\). For example Cauchy projection of a Lipschitz function has derivative bounded at \(z\) by \(C(1+\log(1/(1-|z|)))\), by subtracting its value at \(z/|z|\) in the derivative integral and bounding
\(\int_0^\pi u/((1-|z|)^2+u^2)\,du\). Moving both points radially to a depth at least their mutual distance and then connecting gives modulus \(C\delta(1+\log(1/\delta))\). This also gives bounded continuous limits, with the asserted decomposition by Fourier coefficients. Apply the same argument to the conjugate for the negative part, subtract its constant and divide by \(z\) to obtain \(G\).

Use a temporary line stop at \(|\Im X|\) or \(|\Im Y|\) first reaching \((1+\epsilon)h\), with \(\epsilon=N^{-0.504}\). It costs
\[
         o((N\epsilon)^{-1.02})=o(N^{-0.50592})                       \tag{2}
\]
by NHP38-1 (5), including the larger safety stop considered there. On this strip \(|s(t)|\le1+C\epsilon\). Choose \(\lambda=1-C'\epsilon\) with \(C'\) fixed large enough that \(\lambda(1+C\epsilon)<1\). Use \(F_N(t)=F(\lambda s(t)),\,G_N(t)=G(\lambda s(t))\) for the Lipschitz part. The shrinkage error on the ideal circle costs \(O(\epsilon^\alpha)\), which is \(o(N^{-1/2})\).

For an argument term, use instead the **unshrunk** analytic functions of \(t\)
\[
 F_N(t)=\frac{\log(1\pm s(t))}{2i},\qquad
 G_N(t)=\frac{\log(1\pm s(t))}{2i\,s(t)}.
\]
These continue holomorphically throughout the indicated strip, removing the singularity at zero. The logarithms are continued from zero as \(\pm\pi t/4-\log\cosh(\pi t/4)\). They and \(G_N(t)\) grow at most as \(C(1+|\Re t|)\), and have bounded first derivatives through \(|\Im t|\le1.5\), by the elementary formulas and the exponential decay of the derivative of \(s\) at either horizontal end. The combination \(F_N(t_*)+\overline{S G_N(t_*)}\) is the required boundary argument with zero mean. For a complex scalar multiplying the argument, multiply \(F_N\) by the scalar and \(G_N\) by its conjugate.

Now use (1) of NHP38-3 for the holomorphic \(W\), and test the complex harmonic expression
\[
 \sqrt{dh}\left(
 W [F_N(X/h)+F_N(Y/h)-F_N(0)]
   +\overline{\,W[z(X)G_N(Y/h)+z(Y)G_N(X/h)]\,}\right).               \tag{3}
\]
At the fixed start it has the right center in (1) up to \(O(\ell+1/N)\). For the argument terms the growth is linear horizontally. The fixed-level martingale is integrable up to the line stop by (4) of NHP38-3 and the strip tail. More precisely \(|\sqrt{dh}W|\le C\sqrt N\) along the stopped path: if one coordinate is large the other is bounded by R2243, and otherwise both are bounded, so that (4) there implies the estimate after multiplying by \(dh\). On a line event where the horizontal extent of both coordinates is at most \(C_*N\log N\) this costs at most \(C\sqrt N\log N\) for (3). The remaining event contributes \(o(1)\) by the strip tail with \(C_*\) large. Hence (2) deletes both the actual line contribution and the ideal statistic on that event at \(o(1)\) cost.

On a low hit (3) costs \(O(\sqrt d)\). On a genuine high, use \(x\) for the contacting projection and \(y\) for the other. The extra terms involving \(F_N(x/h)-F_N(0)\) and \(z(y)G_N(x/h)\) cost \(o(1)\) as in NHP38-2: the arguments near zero have uniform derivative bounds, and \(|\sqrt{dh}W|\le C\sqrt{d|y|}\) there. The remainder is
\[
     \sqrt{dh}\big(W F_N(t)+\overline{W\zeta G_N(t)}\big).
\]
We may discard \(|y|>C_*N\log N\) on these stopped paths at \(o(1)\) cost. On the remaining contacts put \(b=|q-p_j(y)|/N\), bounded by a fixed constant inside the temporary strip. Then \( |t-t_*|\le C b\). We have
\[
 |W-V|\le C(\ell/N+b),\qquad
 |F_N(t)-F_N(t_*)|+|G_N(t)-G_N(t_*)|\le C b^\alpha .
\]
The first is the comparison in NHP38-3, and the second uses the two kinds of tests above. On using \(\overline V\bar\zeta=V\overline S\), the replacement by \(\sqrt{dh}\,V f(S)\) therefore costs at most
\[
 C\sqrt N\left[\epsilon^\alpha+
                 (\ell/N+b^{0.503})\,\log(eN)\right].
\]
Its averaged mean tends to zero by NHP38-1 (1) since \(0.504\alpha>1/2\) and \(0.503>1/2\). This proves (1). The same proof permits separate bounded piecewise Lipschitz norms by linear scaling.

### Two one-sign versions, including the actual square-root lift

In particular for each short sign \(j\), irrespective of how far horizontally the actual endpoint lies,
\[
 \mathbb E_q[{\bf1}_{H,j}\sqrt{dh}\,V]
                    =\frac{\sqrt\pi}{4}r_0+o(1),\qquad
 \mathbb E_q[{\bf1}_{H,j}\sqrt{dh}\,\zeta V]
                    =-\frac{ij}{2\sqrt\pi}\overline{r_0}+o(1).         \tag{4}
\]
Here \(S\) is in the lower semicircle when \(j=+1\), in the upper one when \(j=-1\). The two normalized integrals of \(S\) there are \(-ij/\pi\).

Use the lift of N247 with \(U^2=X,\ V_{\rm lift}^2=Y,\ U V_{\rm lift}=r\), relabeling the two coordinates at the contact as before. Let \(\eta^2=\zeta\) be determined by \(U\eta=\sqrt{x z(x)}\), and let \(\widehat V_{\rm lift}\) be the nearer square root of \(y^\flat=\Re y-ij h\) to \(V_{\rm lift}\). Then
\[
 \mathbb E_q\left[{\bf1}_{H,j}\sqrt{dh}\,
             \frac{\operatorname{sgn}\Re\widehat V_{\rm lift}}{\eta}\right]
                 =\frac{1+ij}{2\sqrt\pi}\,r_0+o(1).                  \tag{5}
\]
Indeed on \(|t-t_*|<c\) with a sufficiently small fixed \(c\), the sign giving \(V\) is exactly
\(V=(\operatorname{sgn}\Re\widehat V_{\rm lift})\sqrt S/\eta\), taking the root of \(S\) with positive real part. To verify this, \(Q/(\sqrt{dh}\psi(t))=(V_{\rm lift}/\sqrt h)\sqrt{D(y)}/(\eta\psi(t))\). The factor \(\sqrt{D(y)}=1+O(\ell/N)\) here. On the ideal bank the unit root \(\sqrt{t_*}/\psi(t_*)\) for the root of \(t_*\) with positive real part equals the positive-real-part root of \(S\), by continuity from the positive real axis in the corresponding half-plane. The vertical perturbation transports that root to the nearer lift, and the resulting root of \(s(t)\) remains close to the original unit root by the bounded derivative of \(s\) and separation from zero there. Hence the sign is as stated. Off that event the cost after multiplying by \(\sqrt{dh}\) is \(o(1)\) by NHP38-1 (2). Now apply (1) to \(\mathbf1_{\Im S\text{ of sign }-j}/\sqrt S\); its normalized integral is \((1+ij)/\pi\). This proves (5) without assigning a global sign to either individual coordinate.

These are joint marked moment statements. The test does not prescribe the way a high angular mark is reached from any other interior point. The monomial model in NHP38-3 still warns against using oscillatory angular moments as a substitute for a physical proof.
