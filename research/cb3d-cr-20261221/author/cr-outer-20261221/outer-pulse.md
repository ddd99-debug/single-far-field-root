# Effect of an exterior annulus on the physical free coefficients

## P1. Statement

We retain the model, $W$, $H$, $c=c_2$ and the reflected, five-jet-fixed edge of Theorem O and the expansion theorem E. Put
$$
 L_0=1+b^{-2}(\partial_\theta^2+1/4),\qquad m=6,10,14,\ldots,\qquad
 \sigma=\sin(m\pi/4).
$$
The letter $m$ here is the degree of a free exterior amplitude. Thus $m+4$ is the order at which that amplitude participates in the next obstruction. Use the log-degree-zero center normalization of Theorem E even in the presence of earlier logarithms. All coefficients come from the outgoing solution with the prescribed incident wave.

Choose a real bump $\chi\in C^\infty_c(1,2)$ such that
$$
                   \int s^{-m}\chi(s)\,ds=0,\qquad
                   \int s^{2-m}\chi(s)\,ds=1.                    \tag{P.1}
$$
Two bumps in disjoint subintervals suffice by the strict increase of $s^2$. For a real smooth periodic $D(\theta)$ change the positive arm and its mirror by changing the positive argument part of $H$ to
$$
          H_\lambda(u,\theta)=H(u,\theta)+\lambda F_\delta(u,\theta),
       \qquad F_\delta=\delta^{m-3}\chi(u/\delta)D(\theta).
                                                                    \tag{P.2}
$$
The buried arm is unchanged. For each fixed $\delta$ this motion is flat at the seam.

**Lemma P.** For $\delta\downarrow0$ and $\lambda$ in any fixed bounded interval, the lower free coefficients $c_l$, $l<m$, change by $o(1)$, and
$$
 \begin{split}
 c_m[H_\lambda]-c_m[H]
    &=\lambda\,{\cal D}_m(c,D)
       +{\bf1}_{m=6}\lambda^2 \kappa\,cD^2+o(1),\\
 {\cal D}_m(c,D)&=-\frac{8\sigma}{\pi}
        \left\{\frac{L_0(cD)}{4(m-1)}-\frac{D L_0 c}{12}\right\}.
 \end{split}                                                        \tag{P.3}
$$
Here $\kappa$ is real. Remainders are small in every fixed $C^j(S^1)$ and after one $\lambda$ derivative. The assertion also holds for a baseline varying with $\lambda,\delta$ in fixed smooth charts and tending to a fixed smooth baseline in every required finite norm, including its first two parameter derivatives. In this version the coefficients on the right are evaluated at the varying baseline and a derivative differentiates both the baseline and the annular motion. Only finitely many chart and parameter derivative bounds are needed for any given output norm.

The quadratic term is relevant at $m=6$ but makes no contribution to the projection by $\Im(\bar c\,\cdot)$. In particular
$$
 \Im(\bar c\,{\cal D}_m(c,D))
   =-\frac{4\sigma}{\pi(m-1)b^2}
        \bigg(\omega D'-\frac{m-4}{6}\omega'D\bigg),
                \qquad \omega=\Im(\bar c c').                      \tag{P.4}
$$
This identifies a transport coefficient different from that of a direct jet in the order $m+4$ trace.

## P2. Bounds for localized perturbations

First hold the baseline fixed. In its flattened collar coordinates $(U,A,\theta)$ of E, namely $u=U+H(A,\theta), a=A+H(U,\theta)$, implement (P.2) by
$$
        (u,a)\longmapsto
       \big(u+\lambda F_\delta(A,\theta)\beta(U/\delta),
             a+\lambda F_\delta(U,\theta)\beta(A/\delta)\big),
$$
where $\beta=1$ near zero, supported in $[0,1/2)$ on the nonnegative axis. The angular variable is unchanged. Denote the displacement per unit parameter by $V$. Its support lies at $c_0\delta<r<C_0\delta$ for fixed constants $0<c_0<C_0$ and $r^2=u^2+a^2$. The first derivatives are $O(\delta^{m-4})$, also with any fixed number of $\theta$ derivatives in these charts. The scaled derivatives $\delta\partial_U,\delta\partial_A$ preserve all these bounds. Use the weighted equation (E1) in this collar. One can realize it in the global weak problem by conjugating with the factor $\sqrt{\rho/b}$ near the seam, continued as a smooth positive multiplier equal to one away from the seam and near the enclosing sphere. The change in the weak problem is entirely local.

Pull the perturbed field back by this displacement. For a complex perturbation parameter $z$ in $|z|\le \epsilon\delta^{4-m}$, $\epsilon$ sufficiently small, the pulled-back operator is an analytic small perturbation of the baseline by the Jacobian formulas. For real parameters it is the exact exterior equation. As in O2, the truncated outgoing inverse is uniformly bounded and the incident datum on the enclosing sphere does not change. The unperturbed field and all its tangential derivatives have $H^1$ norm $O(\delta^2)$ on the perturbation shell by the leading degree in E. It follows that the difference of the pulled-back fields has $H^1$ norm $O(\delta^2)$ throughout the truncated domain on this parameter disk. The same holds after any fixed number of angular derivatives in a smaller fixed collar. In fact the right side of the difference equation is the changed form acting on the old field, supported on the shell, with angular derivatives bounded by $C_j\delta^2$ as divergence-form data. Apply angular difference quotients in the baseline chart as in (E10). The coefficient commutators are bounded uniformly in $\delta$ since only angular derivatives of first derivatives of the displacement occur, and the localized energy estimate closes by induction.

Let $Y_j^{\rm mat}$ be the coefficient of $z^j$ for $j\ge1$, with no extra factorial. Cauchy's estimates give
$$
        \|Y_j^{\rm mat}\|_{H^1}\le C(C'\delta^{m-4})^j\delta^2       \tag{P.5}
$$
and the corresponding estimates with finitely many angular derivatives in the collar. The same estimates hold in every fixed scaled $C^k$ on enlarged shells containing the motion and bounded away from the edge in scaled variables. To see this, on such shells scale both transverse variables by $\delta$ and retain $\theta$. Transverse gradient energy is invariant and the transverse $L^2$ bound follows from angular-section Poincaré in the wedge using the zero wall traces. The equation there has uniformly elliptic transverse principal part with bounded scaled derivatives. Tangential and mixed terms can be moved to the right as in (E11) using the already obtained angular bounds. The coefficients are uniformly smooth in the scaled variables, even on the parameter disk after taking $\epsilon$ small. The source for the pulled-back difference has the same scaled smooth bounds of order $\delta^2$ by E. The strip estimates of (E11), differentiation along the sides and solution for the normal second derivative give the stated bounds on smaller shells. The estimates are uniform up to their smooth faces. Cauchy's formula applies first in the energy topology and yields the stronger bounds by the local estimates or weak integration of the uniformly bounded derivatives.

The Eulerian first and second coefficients $Y_1,Y_2$ equal the material ones off the support and satisfy
$$
 \begin{split}
    Y_1&=Y_1^{\rm mat}-V\cdot\nabla W,\\
    Y_2&=Y_2^{\rm mat}-V\cdot\nabla Y_1-\tfrac12 V^{\mathsf T}\nabla^2 W V .
 \end{split}
$$
All derivatives here are in $(u,a)$ at fixed $\theta$. Thus (P.5) and the scaled shell bounds persist for $Y_1,Y_2$, by the scaled bounds on the original field. Each solves (E1) on the baseline domain in the collar. Differentiating the exact Dirichlet trace gives on the positive face
$$
 Y_1=-F_\delta W_a,\qquad
 Y_2=-F_\delta (Y_1)_a-\tfrac12 F_\delta^2 W_{aa},                   \tag{P.6}
$$
and the reflected formulas hold on the other face. In particular the coefficients of these Eulerian fields at the seam are identical to those of the material derivatives there. The equalities use deformation by the straight graph displacement (P.2), with no alteration of the incident field.

We record a direct consequence of the strip proof for extracting coefficients close to the edge. Suppose an even field $Y$ solves (E1) on $r<c_0\delta$, has zero wall traces there, and the energies of the requisite flattened angular derivatives are bounded in norm by $E_0$. For $l\le m$ the extracted free amplitudes satisfy
$$
             \|c_l[Y]\|_{C^k}\le C_k\delta^{-l}
                         (1+|\log\delta|)^N E_0                    \tag{P.7}
$$
for a finite $N$ depending on the extraction order. Indeed rescale $r=\delta R$. The rescaled graph $H(\delta s,\theta)/\delta$ is uniformly smooth in the required finite norms. The scaled equation has angular and potential operator $\delta^2 L(\delta T)$ where $T=t/\delta$. No inverse power of its angular coefficient is needed. The input to (E11) is provided directly by the assumed tangential energy, and the strip equation and all subsequent estimates in E use only transverse ellipticity and upper bounds for the other coefficients. The transformed scaled $L^2$ bound in the inner collar follows from the zero-trace Poincaré inequality in angular sections as above. Thus all scaled log coefficients through degree $m$ are bounded by $C_k E_0$. Undoing $\log r=\log\delta+\log R$ gives (P.7).

Apply (P.7) to (P.5), or to the Taylor remainder by summing the energy estimates on $|z|$ bounded. For $l\le m-4$ all changes are $O(\delta^2(1+|\log\delta|)^N)$. At $l=m$, terms from order two on are $O(\delta^{m-6}(1+|\log\delta|)^N)$ and from order three on $O(\delta^{2m-10}(1+|\log\delta|)^N)$. These estimates allow one derivative on bounded parameter intervals. It remains to calculate the linear term at all $m$ and the quadratic term at $m=6$.

## P3. A local singular test with an integrable residual

For any smooth periodic test $\psi(\theta)$ construct a local even function $K$ with zero face traces, supported in the collar, starting as
$$
 K=r^{-m}\psi\cos(m\varphi)+
 r^{2-m}\left(\frac{L_0\psi}{4(m-1)}\cos(m\varphi)
              -m h_3\psi\cos((m-2)\varphi)\right)
           +O_{\rm ann}(r^{3-m}(1+|\log r|)^N).                    \tag{P.8}
$$
Here $\varphi=\arg(t+ix)$ and $h_3=1/(4b^2)$. The residual $(\Delta_{t,x}+L(t))K$ is in $L^2$ in the collar. To construct $K$, use the angular recurrence (E13) from degree $-m$ through degree $2$. There is no degree $1-m$ correction since the faces have no quadratic wall term and the first lower-order operator is of relative degree two. The particular coefficient at $2-m$ follows from $(2-m)^2-m^2=-4(m-1)$. The leading wall error at that order is $\sigma m h_3\psi$ and $\cos((m-2)\pi/4)=\sigma$, giving the other term in (P.8). At higher orders the same polynomial-in-log recurrence works at negative resonant degrees by invertibility of $2l+\partial_{\log r}$ on polynomials for $l\ne0$. Degree zero has no Dirichlet angular kernel. Choose any fixed zero convention for free terms. Subtract the remaining equal traces on the two actual faces as a function of $(r,\theta)$ constant in $\varphi$. These traces are $O_{\rm ann}(r^3(1+|\log r|)^N)$ since the two faces can be parametrized by $r$. A smooth radial cutoff then gives the claimed test. Its residual is $O_{\rm ann}(r(1+|\log r|)^N)$ near zero. All these constructions are linear combinations of finitely many $\theta$ derivatives of $\psi$ with smooth coefficients away from the edge and the indicated bounds after fixed angular differentiations of the coefficients.

For $Y=Y_1,Y_2$ apply Green's identity on a collar cut at $r=\epsilon$, with volume $du\,da\,d\theta$ in (E1) and bilinear pairings. The conormal on the positive arm times the coordinate measure is $(H_u\partial_u-\partial_a+\rho^{-2}H_\theta\partial_\theta)\,du\,d\theta$. Since $K$ vanishes there, its conormal is $-(1+H_u^2+\rho^{-2}H_\theta^2)K_a$ in this measure. The two arms contribute equally. At the inner cylinder the constant term involving $c_m[Y]$ in the integral of $K\partial_\nu Y-Y\partial_\nu K$ is
$$
 -2m\int_{-\pi/4}^{\pi/4}\cos^2(m\varphi)\,d\varphi
             \int \psi c_m[Y]\,d\theta
                   =-\frac{m\pi}{2}\int\psi c_m[Y]\,d\theta .
$$
All other constant terms are finite differential pairings with free coefficients of strictly lower degrees. Indeed insert E through order $m$ and (P.8) with its finite continuation, expanding the angular endpoints at $r=\epsilon$. The only occurrence of $c_m[Y]$ uses the leading term of $K$ and the constant endpoints. Powers below zero or logarithms at exponent zero cancel in the integrated identity since the remaining integrals have limits. The contribution of all other constant terms tends to zero with $\delta$ by (P.7). The bulk residual paired with $Y$ tends to zero by (P.5). Therefore
$$
 \int\psi c_m[Y]\,d\theta=
        \frac4{m\pi}\int Y(u,H,\theta)K_a(u,H,\theta)
                     (1+H_u^2+\rho^{-2}H_\theta^2)\,du\,d\theta+o(1).
                                                                    \tag{P.9}
$$
Here the error is small in any fixed $C^j$ as a function paired against $\psi$. For the finite lower terms integrate derivatives of $\psi$ by parts on the circle and use (P.7) at higher angular orders. For the bulk residual first pull the integration back to the fixed quadrant, transfer the finite angular derivatives of $\psi$ there and use Cauchy–Schwarz, (P.5) and angular Sobolev embedding. This gives the bound directly in the indicated strong norms.

On the true positive wall,
$$
 \begin{split}
 K_a&=m\sigma u^{-m-1}
        \left(\psi+\frac{u^2L_0\psi}{4(m-1)}
              +O(u^3(1+|\log u|)^N)\right),\\
 W_a&=2cu-\tfrac16 u^3 L_0 c+O(u^4),\qquad W_{aa}=O(u^2).
 \end{split}                                                        \tag{P.10}
$$
Indeed the angular derivative of the last cosine in (P.8) vanishes on the straight face, and evaluation of the leading derivative at $a=H=O(u^3)$ instead of zero gives only relative order four because the leading harmonic is odd across the straight face. For $W$ the degree-three term vanishes and degree four is
$$
       -\tfrac1{12} L_0 c\,r^4\cos(2\varphi)+2c h_3 r^4\cos(4\varphi).
$$
The second term has zero normal derivative at the straight face. These formulas prove (P.10).

Substitute $Y_1$ from (P.6) into (P.9), noting the metric factor is $1+O(u^4)$. The order $\delta^{-2}$ term vanishes by the first moment in (P.1), there is no order $\delta^{-1}$, and the next term is
$$
    -\frac{8\sigma}{\pi}\int D\left(
                     \frac{c L_0\psi}{4(m-1)}
                    -\frac{\psi L_0 c}{12}\right)d\theta .
$$
Moving $L_0$ onto $cD$ gives the first linearly varying term of (P.3). The shell remainder in (P.10) contributes $O(\delta(1+|\log\delta|)^N)$ with any prescribed number of angular derivatives after the same integrations by parts.

## P4. The real quadratic correction

Let $m=6$. On compact meridian annuli in scaled variables $s=u/\delta,\ v=a/\delta$ the functions $\delta^{-4}Y_1$ converge, up to the moving sides and with every fixed number of derivatives in scaled charts, to
$$
                        c(\theta)D(\theta)\,{\cal U}(s,v) .
$$
The real function $\mathcal U$ is harmonic on the positive quadrant, has finite transverse Dirichlet energy, and traces $-2s\chi(s)$ and its reflection. In fact the estimates of P2 give local smooth compactness on the annuli containing the displacement. On any other fixed scaled annulus the same estimates follow from (P.5) and the scaled transverse equation on a larger annulus with zero traces, or with traces given by (P.6) using a smooth lifting. The transverse $L^2$ bound on annuli with nonzero trace follows by subtracting the displayed displacement term $V\cdot\nabla W$ from the zero-trace material coefficient. The coefficients of the meridian equation tend to those of the flat Laplacian, with the other terms suppressed by $\delta^2$. The boundary limit follows from (P.6) and (P.10). The total transverse gradient energy in the limit is finite by (P.5) and scaling, also at each $\theta$ by the angular estimates.

For existence of the finite-energy profile, lift the indicated compact traces in an annulus and solve for the zero-trace correction on the infinite strip in $\log\sqrt{s^2+v^2}$ and the polar angle. Dirichlet energy is invariant under these coordinates and angular Poincaré gives coercivity. Uniqueness of a finite-energy solution follows by the same argument for the difference, which lies in $H^1$ on the strip by Poincaré. This proves convergence of the entire scaled family. In particular on the moving positive wall
$$
      \delta^{-3}(Y_1)_a(\delta s,H(\delta s,\theta),\theta)
            =cD\,{\cal U}_v(s,0)+o(1)
$$
on the support of $\chi$. In (P.6) the $W_{aa}$ term is $O(\delta^8)$. Thus (P.9) for $Y_2$ gives precisely the additional term in (P.3) with
$$
             \kappa=-\frac{4\sigma}{\pi}
                         \int s^{-7}\chi(s){\cal U}_v(s,0)\,ds
                    \in\mathbb R.                                 \tag{P.11}
$$

Finally consider varying baselines as in P1. Label the baseline parameter separately by $\tau$ while taking the Taylor expansion in the annular amplitude $z$. Throughout P2–P4 the estimates at the indicated sizes, before passing to limits, hold also with up to two derivatives in $\tau$ in fixed flattened coordinates. For precision, the unperturbed family and its derivatives are bounded in energy by differentiating the truncated inverse in fixed charts. Estimates in E for the coefficients and scaled strip remainders can be differentiated with respect to smooth charts. One way to see the bounds is to extend the baseline graph in a small complex ball of the required finite mixed norm, use the accretive strip estimates and analytic substitutions in the proof of E, and apply Cauchy's estimates. The same reasoning applies to (P.7) using the rescaled collar. The small size on the perturbation shell persists for the unperturbed fields and their derivatives by the degree-two start in E. For (P.5) pull back simultaneously by the baseline chart and the shell motion above. Even on its complex amplitude disk, the changed form, minus the baseline form, and its baseline derivatives have bounded coefficients supported on a fixed scaled shell, since the motion was defined in the baseline coordinates. Differentiating the inverse difference equation therefore retains the $O(\delta^2)$ energy bound. With the angular difference quotients and scaled shell estimates already proved, this gives the same bounds for derivatives through order two in $\tau$. Equivalently all the bounds through (P.7) before taking real angular projections hold on a small complex baseline neighborhood. The shell cutoffs are functions of the fixed chart variables, and the chosen baseline inverse stays invertible there.

The Green identity (P.9) is only needed on real baselines. Its lower and bulk terms and (P.10) have the same derivative bounds by the explicit finite constructions and integration in the baseline charts. The sole compactness limit in P4 holds in $C^1$ of the real baseline parameter by the two-derivative bounds and uniqueness of the limiting profile. For example every subsequence admits a further subsequence converging on compact scaled annuli with one parameter derivative by the uniform estimates and Arzelà–Ascoli. Its values are fixed by the preceding uniqueness argument, hence so is its derivative. Take $\tau=\lambda$ in the real family after evaluating the Taylor expansion at $z=\lambda$. This proves the varying-baseline statement. Formula (P.4) follows from $\Im(\overline c\, c'')=\omega'$.
