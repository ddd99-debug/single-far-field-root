# Failure of finite coefficient estimates with the exact singular Helmholtz factors

This note concerns a **linear dual space** of finite harmonic tests. The radial multiplier is exactly (K2) of **../mt-20261221/kelvin-01.md**, as in (H3) of **sp7-helmholtz.md**. No part of **review-critical** or the earlier sector Carleman argument is needed. We give a direct complex-line proof using all fixed transverse derivatives along the bisector and the half-plane logarithmic mean inequality. We do not infer impossibility of a nonlinear physical calibration from failure of a uniform bound on this linear space.

## 1. Statement

Use \(X=(a,u,s)\), \(R=|X|\), \(S(a,u,s)=(u,a,s)\) and azimuth \(\phi\) about the \(s\)-axis, so \(a=\rho\cos\phi,\ u=\rho\sin\phi\). Fix any integer \(m\ge1\), including the intended \(m=3\). Let \(\mathcal V\) consist of real finite sums \(P=\sum_n P_n\) of homogeneous harmonic polynomials of degree \(n\), antisymmetric under \(S\), with no full-circle azimuthal modes of absolute index less than \(m\). The conditions hold degree by degree by real dilation. Use
\[
 \begin{split}
   \mathcal H_\kappa P(X)&=\sum_n P_n(X) S_n(\kappa/R),\\
   S_n(q)&=\sum_{j\ge0}
       \frac{q^{2j}}{2^j j!\prod_{\ell=0}^{j-1}(2n-1-2\ell)} ,
 \end{split}                                                       \tag{U1}
\]
with any fixed real \(\kappa\ne0\), including arbitrarily small nonzero values. We take \(\kappa>0\) by evenness. Fix \(\gamma>0,\ \lambda\le1\), and put
\[
  \mathcal A=\{a<0,\ R\ge1\},\qquad
  dM=\mathbf 1_\mathcal A e^{-2\gamma\Phi_\lambda(R)}\,dX,\quad
                    \Phi_\lambda(R)=R^2/\log^\lambda(e+R).
\]

**Theorem.** For every nonzero real linear functional \(\Lambda\) on \(\mathcal V\) supported on finitely many homogeneous degrees, there is **no** constant \(C\) such that
\[
                 |\Lambda(P)|\le C\|\mathcal H_\kappa P\|_{L^2(dM)}
                                     \quad(P\in\mathcal V).       \tag{U2}
\]
The same holds for a nonzero complex-valued real-linear functional by taking a real component after rotation of phase. In particular for each fixed finite collection of coefficients and any prescribed values in their algebraic range, there are finite tests attaining those values whose exact norm on the right tends to zero. This last assertion is justified in §7. No claim of an exact zero norm for a nonzero test is made.

The norm here is larger than the projected one in (H1)–(H2), since both additional weights are at most one and the projection is orthogonal in the angular weight. Thus the negative conclusion also holds for those projected norms. Further shrinking the measured region cannot repair (U2). The proof requires the indicated full testing space. Restricting that space by other conditions is a separate issue.

## 2. The representing measure and its physical-coordinate potential

Suppose (U2) holds. The Hilbert space representation of the induced functional on the closure of the range gives a real \(f\in L^2(dM)\) with \(\Lambda(P)=\int \mathcal H_\kappa P\, f\,dM\). The range is well defined since \(|S_n(q)|\le e^{|q|^2/2}\), by the nonzero odd factors. Use the antisymmetrized measure
\[
                \mu=\tfrac12(f\,dM-S_\#(f\,dM)).
\]
It is supported in \(R\ge1,\ a\le0\) or \(u\le0\), with \(R\ge1\) in both cases. For every degree-\(n\) real harmonic \(H_n\) with angular gap \(|j|\ge m\), including those without antisymmetry,
\[
       \int H_n(X) S_n(\kappa/R)\,d\mu(X)
              =\Lambda\big((H_n-H_n\circ S)/2\big).              \tag{U3}
\]
Moreover for \(g(T)=T^2/\log(e+T)\) and some \(c>0\),
\[
                          \int e^{c g(R)}\,d|\mu|<\infty          \tag{U4}
\]
by Cauchy–Schwarz, since \(\Phi_\lambda\ge g\).

Set \(Y=X/R^2\) and use the real Helmholtz kernel
\[
 V(Z)=\int \frac{\cos(\kappa|Z-Y|)}{R\,|Z-Y|}\,d\mu(X),
                  \qquad Z\in\mathcal C=\{Z_a>0,\ Z_u>0\}.        \tag{U5}
\]
The kernel has no outgoing prescription. Its exact real branch is chosen to match (U1). The sources are at \(|Y|=1/R\le1\) outside \(\mathcal C\). The integral solves the Helmholtz equation, is analytic in \(\mathcal C\) and also is defined and analytic on \(|Z|>1\), where these definitions agree. This follows by uniform analytic bounds on neighborhoods of compact subsets away from the closed source set and finiteness of the measure.

At zero we use a **formal** series obtained by integrating the Taylor coefficients of the individual kernels. For fixed \(X\), in the variables \(W=RZ\), \(\widehat Y=RY\), the kernel in (U5) becomes
\[
              \frac{\cos\big((\kappa/R)
                             \sqrt{(W-\widehat Y)\cdot(W-\widehat Y)}\big)}
                         {\sqrt{(W-\widehat Y)\cdot(W-\widehat Y)}} .
\]
The dot product is complex bilinear and the square root near \(W=0\) is positive there. This is uniformly bounded and holomorphic on \(|W|<1/4\), since \(|\widehat Y|=1\) and \(\kappa/R\) is bounded. Each fixed derivative at zero is thus bounded by a constant times a fixed power of \(R\), integrable by (U4). The coefficientwise series solves the formal Helmholtz equation.

For any homogeneous harmonic \(H_n\), the exact derivative formula is
\[
   H_n(\partial_Z)\frac{\cos(\kappa|Z-Y|)}{R\,|Z-Y|}
                          \bigg|_{Z=0}
             =(2n-1)!! H_n(X) S_n(\kappa/R),                    \tag{U6}
\]
with \((-1)!!=1\). In fact \(H_n(\partial_Z)h(r)=H_n(Z-Y)(r^{-1}\partial_r)^n h(r)\) for \(r=|Z-Y|\). In differentiating a function of \(r^2\), every term with an index contraction vanishes against the trace-free symmetric tensor of the harmonic polynomial, leaving exactly the displayed radial operator. At zero the sign \((-1)^n\) arises from \(H_n(-Y)\). Apply the operator to each term of \(\cos(\kappa r)/r\). After removal of \((2n-1)!!r^{-2n-1}\) the coefficient of \((\kappa r)^{2j}\) is
\[
     \frac{(-1)^j\prod_{\ell=0}^{n-1}(2\ell+1-2j)}
             {(2j)!(2n-1)!!}
       =\frac{1}{2^j j!\prod_{\ell=0}^{j-1}(2n-1-2\ell)} .
\]
For example the equality follows by taking the ratio at \(j+1\) and \(j\), equal on both sides to \(1/[2(j+1)(2n-1-2j)]\), and using value one at zero. Finally \(H_n(Y)=R^{-2n}H_n(X)\), \(r=1/R\), proving (U6).

## 3. Removing the untested angular modes and constructing the comparison wave

For each \(n\) choose the real spherical harmonic \(A_n\) of degree \(n\), antisymmetric under \(S\) and in the full angular gap \(|j|\ge m\), representing the functional in (U3) times \((2n-1)!!\) under the unit sphere inner product. More precisely for every real homogeneous harmonic \(H_n\) of that degree in the angular gap,
\[
         \int_{S^2} H_n(\omega) A_n(\omega)\,d\omega
                    =(2n-1)!!\,\Lambda((H_n-H_n\circ S)/2).
\]
This is finite-dimensional representation; the symmetric subspace is perpendicular to the antisymmetric one by invariance of area. Only finitely many \(A_n\) are nonzero, and some \(A_n\) is nonzero by assumption. Put
\[
             A(\omega)=\sum_n(i\kappa)^{-n}A_n(\omega),\qquad
             U_*(Z)=\int_{S^2} e^{i\kappa Z\cdot\omega}
                                                A(\omega)\,d\omega .
\]
This auxiliary entire Helmholtz solution is real on real \(Z\), by \(A(-\omega)=\overline{A(\omega)}\). It is used solely to represent the putative finitely supported functional. Orthogonality of different harmonic degrees gives
\[
           H_n(\partial_Z)(V-U_*)(0)=0
                   \quad \text{formally for all }H_n
                              \text{ in the angular gap},        \tag{U7}
\]
by (U3) and (U6).

Let \(\Omega=Z_a\partial_{Z_u}-Z_u\partial_{Z_a}\) and
\[
           D=\Omega\prod_{j=1}^{m-1}(\Omega^2+j^2),
                      \qquad W_0=D(V-U_*).
\]
This angular differential operator commutes with the Laplacian. For the pairing at zero,
\[
                 H_n(\partial)(D F)(0)=-(D H_n)(\partial)F(0).
\]
Indeed for a rotation by \(\theta\) in the transverse plane, replacing \(F\) by \(F\circ R_\theta\) replaces \(H_n\) by \(H_n\circ R_{-\theta}\) on the other side. Differentiate at zero and use oddness of the polynomial in \(\Omega\). The polynomial \(D H_n\) is harmonic of the same degree and has the required angular gap, so (U7) gives zero for every harmonic pairing with \(W_0\). The entire formal Taylor series of \(W_0\) vanishes. Otherwise its first nonzero homogeneous term would be harmonic by the Helmholtz equation, and pairing with that term would give the positive sum of squared real coefficients times multi-index factorials. The argument is coefficientwise; no convergence of the series of \(V\) at zero has been assumed.

## 4. Complexification along the bisector and the critical bound

Use orthogonal real coordinates
\[
              t=(Z_a+Z_u)/\sqrt2,\qquad x=(Z_a-Z_u)/\sqrt2,
                         \qquad s=Z_s .
\]
For each fixed pair of transverse derivative orders \(\alpha=(\alpha_x,\alpha_s)\) consider
\[
                 F_\alpha(t)=\partial_{x,s}^\alpha W_0(t,0,0).
\]
We will continue this function in the one variable \(t\). The use of **all** transverse derivatives is important, since one line trace alone would generally be insufficient.

For fixed \(b>0\), consider
\[
           \mathcal D_b=\{t\ne0:\Re t>|\Im t|+b|t|^2\}.
\]
The two roots of the complex squared distance to \(Y\) on the bisector are
\[
                      Y_t\pm i\sqrt{Y_x^2+Y_s^2} .
\]
Both are outside the sector \(\Re t>|\Im t|\), because \(Y_t\le|Y_x|\). For \(t\) in the closure of \(\mathcal D_b\) other than zero, each root is at distance at least \(b|t|^2/\sqrt2\), by the two supporting lines. The squared distance has a holomorphic square root on the larger open sector, fixed by the positive square root on the positive real axis, since the sector is simply connected and the roots are absent. All the indicated derivatives of each kernel at \((t,0,0)\) have this same continuation: differentiate the function of the squared distance near a positive real \(t\) and use the chosen square root in the resulting finite expressions. The angular operator contributes only polynomial coefficients. For \(t\in\overline{\mathcal D_b}\setminus\{0\}\), \(|t|\le1/b\), and the roots remain bounded, so for some constants depending on \(b,\alpha,m,\kappa\),
\[
 \left|\partial_{x,s}^{\alpha}D
             \frac{\cos(\kappa|Z-Y|)}{R\,|Z-Y|}
                               \bigg|_{(t,0,0)}\right|
                    \le C_\alpha(1+|t|^{-M_\alpha}) .            \tag{U8}
\]
Here and below the complex notation denotes that continuation. This follows by the two root distance bounds, the bounded numerator and its fixed derivatives in the squared distance, and \(1/R\le1\). The bound is uniform in \(X\). On compact subsets of the open sector the distance to the roots is bounded away from zero, so the integrals define holomorphic functions there. In particular they are continuous at the finite nonzero boundary points of \(\mathcal D_b\).

For the differentiated kernel in (U8), denote its Taylor coefficients on the bisector at zero by \(c_l(X)\). The scaled expression used in §2 shows that
\[
                |c_l(X)|\le C_\alpha R^{|\alpha|}(C_0 R)^l       \tag{U9}
\]
for a fixed \(C_0>1\). The angular operator has degree zero under dilation, and the fixed transverse derivatives cost \(R^{|\alpha|}\). Cauchy estimates on a smaller common ball in the scaled variables give (U9) and convergence to the individual kernel for \(C_0 R|t|<1\), consistently with the chosen branch. The corresponding coefficients of \(\partial_{x,s}^\alpha D U_*\) are obtained by integrating these \(c_l\), by the vanishing formal Taylor series of \(W_0\).

We claim that for some positive constants, for all sufficiently small \(t\) in the closed domain other than zero,
\[
                          |F_\alpha(t)|
                    \le C_\alpha e^{-c_\alpha g(1/|t|)}.         \tag{U10}
\]
Here is the remainder estimate. Put \(T=1/|t|,\ \delta=1/(2C_0)\), and \(N=\lfloor \eta g(T)\rfloor\) for a sufficiently small fixed \(\eta>0\). Subtract the Taylor polynomials through degree \(N-1\) from the individual differentiated kernels and from the corresponding differentiated comparison wave. Their integrated polynomial difference is zero by §3. The entire comparison wave has remainder \(O_\alpha(2^{-N})\) for \(|t|\le1/2\), by Cauchy on the unit circle. For \(R\le\delta T\), (U9) gives an individual remainder at most \(2C_\alpha R^{|\alpha|}2^{-N}\), integrable with this same exponential factor by (U4).

For \(R>\delta T\), the actual kernel in (U8) is bounded by \(C_\alpha(1+T^{M_\alpha})\). The truncated polynomial is bounded by
\[
             C_\alpha R^{|\alpha|}N
                        \max\!\left(1,(C_0 R/T)^N\right).
\]
There is \(c_\delta>0\) such that for all large \(T\) and \(R>\delta T\),
\[
          g(R)\ge c_\delta g(T)\big(1+\log^+(C_0R/T)\big).
\]
Indeed on \([\delta T,T]\) use \(g(\delta T)\ge\delta^2 g(T)\), and on \([T,\infty)\) use that \(g(R)/R\) increases and the linear ratio dominates the logarithm. Choose \(\eta\) small enough that \(\eta/c_\delta<c/4\), using the constant in (U4). The last maximum is then at most \(e^{c g(R)/4}\). The fixed powers of \(R,T\) and \(N\) are bounded jointly by \(C e^{c g(R)/4}\) since \(T<R/\delta\). Thus both high-\(R\) contributions integrate to at most \(C e^{-c g(\delta T)/2}\) by (U4). This proves (U10) for every fixed pair \(\alpha\).

## 5. Critical flatness forces a true identity on the open wedge

The map \(t=1/(b+\sqrt\zeta)\), with the principal square root, sends \(\Re\zeta>0\) into \(\mathcal D_b\). Indeed \(\Re(1/t)> b+|\Im(1/t)|\) is exactly the defining inequality. Therefore
\[
                         H_\alpha(\zeta)
                            =F_\alpha(1/(b+\sqrt\zeta))
\]
is bounded holomorphic in the right half-plane with continuous boundary values at all finite points. At large boundary parameter \(|v|\), (U10) gives
\[
             |H_\alpha(iv)|\le C\exp(-c'|v|/\log(e+|v|)).
\]
It follows that \(H_\alpha=0\). To verify this step, if \(H_\alpha\) were nonzero choose \(A_0>0\) with \(H_\alpha(A_0)\ne0\), and normalize by a constant so \(|H_\alpha|\le1\). Apply the subharmonic logarithmic mean inequality to \(H_\alpha(A_0(1+z)/(1-z))\) on circles \(|z|=r<1\). Fatou's lemma for the nonnegative negative logarithm as \(r\uparrow1\) gives
\[
   \int_\mathbb R -\log|H_\alpha(iv)|
                       \frac{A_0\,dv}{\pi(A_0^2+v^2)}
                          \le -\log|H_\alpha(A_0)|<\infty .
\]
But the boundary estimate forces divergence by the integral of \(1/(v\log v)\) at infinity. This proves the asserted vanishing.

Consequently \(\partial_{x,s}^\alpha W_0(t,0,0)=0\) on \(0<t<1/b\) for every \(\alpha\). Differentiating in real \(t\) gives the full jet zero at each of those interior points. Real analyticity in the true open wedge \(\mathcal C\) gives \(D V=D U_*\) on a nonempty open subset and then throughout \(\mathcal C\). Since the sources in (U5) lie in the closed unit ball, the equality continues to the entire connected exterior \(|Z|>1\), which meets \(\mathcal C\) in an open subset. This step concerns only the auxiliary potential of (U5).

## 6. Incompatible incoming and outgoing coefficients

For \(r\to\infty,\ \omega\in S^2\), expansion of the distance in (U5) gives
\[
   D V(r\omega)
       =\frac{e^{i\kappa r} B(\omega)+e^{-i\kappa r}B(-\omega)}
                    {2r}+O(r^{-2}),\qquad
       B(\omega)=D_\omega\int e^{-i\kappa\omega\cdot Y}\,\frac{d\mu(X)}R .
                                                                    \tag{U11}
\]
Indeed \(|r\omega-Y|=r-\omega\cdot Y+O(r^{-1})\) and the expansion after removal of \(r\) is uniform with any fixed number of angular derivatives, by the smooth Taylor expansion in \(1/r\) for \(|Y|\le1\). The angular rotation derivative commutes with the antipodal map. This proves the **plus** relation in (U11) also after applying \(D\).

In the sphere integral defining \(U_*\), the rotation derivative transfers to \(A\) by rotating the variable of integration together with the observation point. Write \(C(\omega)=D_\omega A(\omega)\). Then
\[
          D U_*(r\omega)
          =\frac{2\pi}{i\kappa r}
                \left[e^{i\kappa r} C(\omega)
                              -e^{-i\kappa r} C(-\omega)\right]
                                         +O(r^{-2}).             \tag{U12}
\]
For a direct proof, in the sphere integral use \(\tau=\omega\cdot\omega'\) and integrate \(C(\omega')\) first around the latitude, with azimuthal measure \(d\varphi\). The result is a polynomial in \(\tau\), since \(C\) is a polynomial restricted to the sphere and odd powers of the transverse displacement integrate to zero. Its endpoint values are \(2\pi C(\pm\omega)\). Two integrations by parts in \(\tau\in[-1,1]\) give (U12).

Comparing the two coefficients in (U11)–(U12) is legitimate since \(\kappa\ne0\): one may take sequences with \(\kappa r\equiv0\) and \(\pi/2\pmod{2\pi}\). The plus and minus relations force \(C=0\) on the sphere. This is impossible since \(A\ne0\) and all its modes satisfy \(|j|\ge m\), on which the multiplier of \(D\) is nonzero. This proves failure of (U2) for the exact (U1).

## 7. Simultaneously prescribing finitely many rows with arbitrarily small norm

Let \(L:\mathcal V\to E\) collect finitely many real homogeneous coefficient functionals, and take \(E\) to be its range. Write \(\|P\|_*=\|\mathcal H_\kappa P\|_{L^2(dM)}\). Define \(p(y)=\inf_{LP=y}\|P\|_*\). This finite seminorm on \(E\) must be identically zero. If \(p(y_0)>0\), the nonzero linear functional on the span of \(y_0\) taking \(y_0\) to \(p(y_0)\) extends to \(E\) dominated in absolute value by \(p\), by real Hahn–Banach. Composing with \(L\) would contradict (U2). Thus each fixed list in the range has exact finite-test realizations with norms tending to zero. Equivalently tests with any prescribed finite initial block deleted are dense in the full test completion. This density is in the dual test norm; it is **not** an assertion that any physical data can be calibrated with small changes.

## 8. Point values

For comparison with **sp7-sharp.md**, both the value of the exact expression \(\mathcal H_\kappa P(X_0)\) and that of the original polynomial \(P(X_0)\) are unbounded with respect to the norm on the right of (U2), at every \(X_0\) with \(a_0,u_0>0,\ a_0\ne u_0\).

For the exact expression, suppose the evaluation were bounded and construct (U5) as before. In place of \(U_*\) take the potential (U5) of the measure \((\delta_{X_0}-\delta_{S X_0})/2\). This finite difference is analytic in a small ball about zero. Its formal coefficients have the required harmonic pairings by (U6). Sections 3–5 apply with \(b\) sufficiently large so all \(|t|\le 1/b\) used for the comparison potential are inside that ball of analyticity, including a small complex neighborhood. In §4 the Taylor remainder of the comparison potential is bounded using a smaller fixed Cauchy radius as necessary. The equality of the \(D\)-derivatives continues throughout the connected open wedge minus the two distinct source points \(Y_0=X_0/|X_0|^2,\ S Y_0\). But the potential of the representing measure is analytic near \(Y_0\), while the \(D\)-derivative of the comparison potential has a nonremovable singularity there. In fact the highest derivative in \(D\) has order \(d=2m-1\) and principal direction \(v=(-Y_{0,u},Y_{0,a},0)\ne0\) at \(Y_0\). On \(Z=Y_0+\delta v/|v|,\ \delta>0\), its leading effect on \(|Z-Y_0|^{-1}\) is \((-1)^d d! |v|^d\delta^{-d-1}\). Variation of coefficients and all lower derivatives give \(O(\delta^{-d})\), as do the less singular kernel corrections. The nonzero atom therefore contradicts equality.

For the ordinary polynomial value take just \(P_n=\Im z^n,\ n\ge m\), where \(z=(a+u+i(a-u))/\sqrt2\) and \(z_0\) corresponds to \(X_0\). If this evaluation were bounded, the measure \(\mu\) of §2 is real and antisymmetric, so \(\nu=-i\mu\) satisfies
\[
                   \int z^n S_n(\kappa/R)\,d\nu=\Im z_0^n ,
                                    \qquad n\ge m .              \tag{U13}
\]
Indeed the real part of \(z^n\) is symmetric under interchange, and \(P_n\) is precisely its imaginary part before applying \(S_n\). We retain \(X\) as the integration variable since \(R\) also depends on the third coordinate.

Choose \(0<b<\Re z_0-|\Im z_0|\). On the closed sector \(\Re w\ge b+|\Im w|\) and the support of \(\nu\), one has \(|w-t z|\ge b/\sqrt2\) for \(0\le t\le1\). For an integer \(N\ge m\) the series
\[
                 K_N(w;X)=\sum_{n\ge N}\frac{z^n S_n(\kappa/R)}
                                                      {w^{n+1}}
\]
initially at \(|w|>|z|\), extends holomorphically on the open sector, continuously up to these sides, with
\[
                   |K_N(w;X)|\le C_{b,\kappa}|z/w|^N .           \tag{U14}
\]
To verify this, the \(j=0\) term from (U1) is \((z/w)^N/(w-z)\). At \(j\ge1\), separate \(N\le n<j\) from \(n\ge M_j=\max(N,j)\). Before multiplication by \((\kappa/R)^{2j}/(2^j j!)\), the first finite sum has modulus at most \(j b^{-1}|z/w|^N\max(1,|z/w|)^j\). The second part equals by (H15)
\[
     \frac{2^{-j}}{(j-1)!}\int_0^1 t^{M_j-j-1/2}(1-t)^{j-1}
                                   \frac{(z/w)^{M_j}}{w-tz}\,dt .
\]
This is bounded by \(C_b |z/w|^N\max(1,|z/w|)^j\). Since \(R\ge1,\ |z|\le R,\ |w|\ge b\), one has
\(R^{-2j}\max(1,|z/w|)^j\le\max(1,b^{-1})^j\). The resulting series in \(j\) converges absolutely and locally uniformly and proves (U14). The same construction works with a slightly smaller \(b\), giving continuity on the indicated closure. For fixed \(X\) it agrees with the series wherever \(|w|>|z|\) in the sector by the series calculation, and the relation between \(K_m\) and a finite truncation plus \(K_N\) holds throughout by analyticity.

The function
\[
             \int K_m(w;X)d\nu(X)
                    -\frac1{2i}\left(
                      \frac{(z_0/w)^m}{w-z_0}
                        -\frac{(\bar z_0/w)^m}{w-\bar z_0}\right)
\]
has two genuine poles in the sector. By (U13) it equals the same expression with \(m\) replaced by any \(N\ge m\). Hence (U14), (U4) and (J5) of **sp7-sharp.md** with \(N=\lfloor c g(|w|)/2\rfloor\) for large \(|w|\) give the flat bound \(C e^{-c' g(|w|)}\) uniformly on the closed sector at infinity. For the two fixed source terms this also follows directly from their geometric tails. The pole-removing factors and half-plane argument in §3 of **sp7-sharp.md** contradict that bound. This finishes the ordinary-value assertion without replacing \(S_n\) by its static approximation.

The endpoints just proved concern the exact linear norm (U2) and weaker measured norms. They do not exclude a particular infinite collection of prescribed coefficients, nor do they imply uniqueness or nonuniqueness for any obstacle pair.
