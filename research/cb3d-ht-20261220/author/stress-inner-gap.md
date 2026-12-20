# Countertest and extensions of the physical tangent-ball gap

**Status.** Internal author work on [inner-gap.md](inner-gap.md). No verification service is invoked. The result concerns actual half-turn comparisons of two distinct legal materials at the prescribed single plane, with complete complex far field. It supplies a sufficient full-field test on a fixed geometry. No geometry satisfying the decisive small-band condition is produced here.

## 1. Tested statements

Use the notation and hypotheses of inner-gap.md, including connected real analytic \(S=\partial A\cap G_B\), real analyticity of \(\partial A\) near the transverse seam point \(P\), the smooth graph geometry, and the true scattering total \(U_C\) for \(C=A\cap B\), \(B=RA\). We allow any transverse angle
\[
          \alpha=\angle(\nu_A(P),\nu_B(P))\in(0,\pi),\qquad
          \theta=\min(\alpha,\pi/2),\quad
          \beta=\frac{\pi}{2\theta}\ge1,\quad
          \gamma=\frac{\beta}{1+\beta}.
\]
Normalize \(k=1\) and \(p=e^{iz}\). Choose the same tangent ball of radius \(a<1\) and centre \(y=P+a\nu_A(P)\). It meets the closed material \(\bar A\) only at \(P\). Use the degree norms \(b_l\) of the entire trace on \(|x-y|=a\). Then the following hold.

* For a fixed \(0<\delta<1\), if the two full physical far fields differ, there is \(K<\infty\) such that for all sufficiently large integers \(N\),
\[
               \left(\sum_{\delta N\le l\le N}b_l^2\right)^{1/2}
                            \ge e^{-K N^\gamma}.                      \tag{I1}
\]
This includes the square-root exponent for \(\alpha\ge\pi/2\).
* For each fixed \(0<\epsilon<1-\gamma\) there is \(A_0\) depending on the geometry and \(\epsilon\) such that under the same nonmatch assumption, for all large \(N\),
\[
         \left(\sum_{N-A_0 N/\sqrt{\log N}\le l\le N} b_l^2\right)^{1/2}
                              > e^{-N^{\gamma+\epsilon}}.               \tag{I2}
\]
The window here has shrinking relative width.
* Even a fixed positive \(c\) with the left side of (I1) at most \(e^{-cN^\gamma}\) on an unbounded subsequence forces the true outgoing total restricted to the analytic surface on its positive side to satisfy
\[
        |U_C(X(s,t))|\le C t^{-3}\exp(-c_1/t^\beta),
                    \qquad 0<t\ll1,\quad |s|\le c_2 t^3,                \tag{I3}
\]
in the coordinates below, for some \(c_1,c_2>0\). This is a flatness statement. It does not alone prove a match.

A match instead gives exponential decay of the whole sequence \(b_l\) as in inner-gap.md §1. Indeed the two smooth own totals glue on the common fluid and give \(U_C\) by zero trace and uniqueness. Near \(P\) the ball-side solution equals \(U_A\), analytically continuable through the local smooth analytic zero wall. The remaining sphere is regular, so the solution in the ball extends across the whole sphere and the regular radial factors yield exponential decay.

## 2. The two real sides and the dependence on the width

Take unit vectors \(e_s\) along the seam at \(P\), \(e_t\) along the projection of \(\nu_B(P)\) into the tangent plane of \(A\), and \(n=\nu_A(P)\). They are orthonormal. Use the analytic graph
\[
          X(s,t)=P+s e_s+t e_t+\psi(s,t)n,\qquad
                  \psi(s,t)=O(|s|^2+|t|^2).
\]
For \(|s|\le |t|\) small and real, the signed distance to \(B\) is \(t\sin\alpha+O(t^2)\), so negative \(t\) corresponds to the inner face \(H\) with \(U_C=0\), and positive \(t\) to \(S\) in the actual fluid of \(C\). The excess
\[
                   q=|X(s,t)-y|-a
\]
satisfies \(0\le q\le C t^2\) there. On the larger real chart one has \(|q|\le C(s^2+t^2)\).

As shown by the scaled analytic-wall continuation estimate in inner-gap.md §2, for \(x=X(s,t)\), \(|s|\le |t|\), the true \(U_C\) has a solution representative \(W\) on \(B(x,c|t|)\), bounded by \(C |t|^{-M}\) for fixed constants. On the positive side this is interior regularity. On the negative side use the actual \(A\)-wall and its zero data. The transversality factor \(\sin\alpha>0\) only changes \(c\). The flattening argument there is uniform on the shrinking balls because the analytic chart is fixed before scaling. It does not require analytic regularity at the nonsmooth vertex. We will use this only away from \(t=0\).

Let \(0<\eta\le\eta_0\) be the relative band width, possibly depending on \(N\), with a fixed sufficiently small \(\eta_0\). Larger fixed widths can be decreased. Suppose
\[
       \left(\sum_{(1-\eta)N\le l\le N}b_l^2\right)^{1/2}
                     \le e^{-L_N},\qquad
       T=c_0\min\{\eta^2,\ L_N/(\eta N)\},\qquad
       \lambda=T\exp(-C_0/\eta^2).                                  \tag{I4}
\]
Here \(c_0\) is a sufficiently small fixed positive constant and \(C_0\) is sufficiently large and fixed, chosen later. We use sequences for which \(T\to0\) and
\[
                     N\eta^2\lambda^{1+\beta}\ge c_*>0.              \tag{I5}
\]
Consequently \(\lambda\ge c'N^{-1/(1+\beta)}\), \(\eta^2\gtrsim1/\log N\), and \(\log N=o(N\eta^2\lambda)\). These estimates absorb all fixed polynomial costs used below. In particular \(N^{-1}\ll\lambda\).

Keep degrees \(l<(1-\eta)N\) in the regular interior expansion as the entire solution \(V_N\). From the regular radial factors of inner-gap.md §1, the degree-\(l\) multiplier at real radius \(r\) in a fixed small enlargement of \(a\) is bounded by \(C(r/a)^l\). In the tangent ball at radii at most \(a-d\), \(0<d<a/2\), this gives
\[
       |U_C-V_N|\le C(N+d^{-1})^M\big(e^{-L_N}+e^{-Nd/a}\big).
                                                                    \tag{I6}
\]
Indeed the trace is in \(L^2\) by the \(H^1\) restriction to the ball. Sum the intermediate block using Cauchy–Schwarz and the given norm. The omitted high degrees use just the full trace norm and the tail sum of \((2l+1)e^{-2ld/a}\). Point evaluation at real angles costs \(\sqrt{(2l+1)/(4\pi)}\) by the orthogonal projector identity. Similarly at radii at most \(a+d\) the bound for \(V_N\) is \(C N^M e^{(1-\eta)Nd/a}\).

To make the thin-band estimate explicit let \(D=c_d |t|\) with \(c_d>0\) small relative to the analytic extension radius, and take the shifted centre
\[
       x_0=x+D(y-x)/|y-x|.
\]
Set
\[
       \kappa=\eta/8,\quad d_0=\kappa D,\quad
       r_i=D-d_0,\quad r_m=D(1+\eta^2/128),\quad r_o=D+d_0.
\]
All three balls are in \(B(x,c|t|)\). At inner radius the distance to \(y\) is at most \(a+q-d_0\), and at outer radius at most \(a+q+d_0\). For
\[
                \lambda/2\le |t|\le T,\qquad |s|\le |t|,
\]
choose \(c_0\) small independently of \(\eta\) to get \(q\le\eta d_0/16\) and \(N d_0/a\le L_N\). Thus (I6) controls \(V_N-W\) on the inner ball and the bound for \(V_N\) plus the polynomial bound for \(W\) controls it on the outer ball.

For any regular Helmholtz solution on the outer ball, the squared \(L^2\) norms on the smaller concentric balls are comparable to a single sum \(\sum_{l\ge0} c_l r^{2l+3}\) with nonnegative coefficients independent of the radius. This follows directly by integrating the regular series, with \(J_l(r^2)\) uniformly bounded above and below for all these small real radii. Hölder interpolation gives the three-ball estimate with a fixed multiplicative constant and inner exponent
\[
      \vartheta=\frac{\log(r_o/r_m)}{\log(r_o/r_i)}
          =\frac12-\frac{\eta}{16}+O(\eta^2).
\]
The identity uses \(\log(r_m/D)=\eta^2/128+O(\eta^4)\) and \(\log(r_o/D)=\eta/8-\eta^2/128+O(\eta^3)\). In particular, for sufficiently small \(\eta_0\),
\[
   \vartheta(d_0-q)-(1-\vartheta)(1-\eta)(d_0+q)
                                            \ge c\eta d_0 .
\]
The centre of interest \(x\) lies strictly inside the middle ball with clearance \(D\eta^2/128\). Interior point control by the local mass (or the harmonic mean-value inequality after lifting by \(e^{x_4}\)) therefore costs only a polynomial in \(1/(\eta^2 |t|)\). We obtain
\[
     |V_N(X(s,t))-U_C(X(s,t))|
            \le C N^M\exp(-c N\eta^2 |t|) .                           \tag{I7}
\]
In particular this bounds \(V_N\) itself on the negative face. Simply using \(r_m=D\) with volume norms and evaluating at its boundary would need a further argument. The small enlargement here preserves the needed gain.

## 3. From a one-sided estimate to analytically small surface data

For fixed real \(|s|\le\lambda/4\), put \(u(\zeta)=N^{-1}\log|V_N(X(s,\zeta))|\) on a fixed complex disk \(|\zeta|<r_0\) in the analytic chart. It is subharmonic with the usual value at zeros. Identical zero presents no difficulty. Uniformly in these \(s\),
\[
  \begin{split}
           u&\le C && (|\zeta|\le r_0),\\
           u(t)&\le C(s^2+t^2+(\log N)/N) && (|t|\le r_0,\ t\in\mathbb R),\\
           u(t)&\le C(\log N)/N-c\eta^2 |t| && (-T\le t\le-4\lambda).
  \end{split}                                                       \tag{I8}
\]
Use an initially larger chart so the first bound holds up to the indicated circle. For the complex bound take \(r^2=(X-y)\cdot(X-y)\) with the local branch \(r\approx a\). The regular radial series gives at most exponential growth in degree. On a fixed compact complex angular patch the sum of the squared moduli of the continued angular harmonics is \((2l+1)P_l(\omega\cdot\bar\omega)/(4\pi)\) by the polynomial addition formula, and the Legendre recurrence bounds it by \(C^{l+1}\). For the real diameter use the radial bound at excess \(O(t^2+s^2)\). The final line is (I7).

Here are details of the logarithmic gain including the cost on the outer semicircle. In the upper half-disk choose a continuous cutoff supported on \([-T,-4\lambda]\), bounded between zero and one and equal to one on \([-T/2,-8\lambda]\). Let \(P(\zeta)\) be the upper half-plane Poisson extension of this cutoff times \(|t|\). It is nonnegative. On the fixed outer semicircle it is \(O(\Im\zeta)\) since the negative segment stays away from that arc. On \(|\zeta|\le2\lambda,\ \Im\zeta>0\),
\[
           P(\zeta)\ge c\,\Im\zeta\ \log\big(T/(16\lambda)\big)
\]
by integrating \(c\,\Im\zeta/|t|\) over the indicated subinterval. A harmonic majorant of \(u\) in the half-disk is
\[
 C_1\big(s^2+(\log N)/N+\Re\zeta^2\big)
                  + C_2\Im\zeta -c_3\eta^2 P(\zeta).
\]
Take \(c_3\) small relative to the negative line in (I8), \(C_1\) large enough on the diameter and to cover the near-real ends of the outer semicircle, then \(C_2\) sufficiently large for the rest of the semicircle. These choices are independent of \(\eta\) and \(N\). Use the reflected expression in the lower half. Choose \(C_0\) in (I4) so large that the negative logarithmic gain absorbs the positive linear term with a fixed margin. For \(|\zeta|\le2\lambda\) the resulting estimate is
\[
               u(\zeta)\le C(\lambda^2+(\log N)/N)-c|\Im\zeta| .
\]
Apply the submean inequality on circles of radius \(\lambda\) about any \(|\zeta|\le\lambda\). The mean of the absolute imaginary part is at least \(2\lambda/\pi\), since the average of the absolute value of a translate of a symmetric real random variable is smallest at zero. By (I5) this gives \(u\le -c'\lambda\) on \(|\zeta|\le\lambda\). In particular (I7) on the positive side now implies
\[
            |U_C(X(s,t))|\le e^{-c N\eta^2\lambda}
                 \quad(|s|\le\lambda/4,\ \lambda/2\le t\le\lambda).    \tag{I9}
\]
The fixed constants in the exponents may decrease at each step.

## 4. Complex transverse reach of the genuine field

The narrowing real patch (I9) alone cannot give a vanishing open face. This section gives an exact angular width estimate for continuation inward from its positive side. It uses only a compact real source representation of the **true total**, without any source inside a prescribed common ball.

Write \(\widetilde U_C\) for the extension by zero to the material, and \(\mu=(\Delta+1)\widetilde U_C\). This is a compact complex measure on \(\partial C\). Indeed for each real projection \(f\), the positive and negative parts of its zero extension satisfy \((\Delta+1)\widetilde f_\pm\ge0\). Use a smooth convex approximation of the positive part with derivative zero at zero, testing the equation by that derivative times a nonnegative cutoff. The term \(F_\epsilon(f)-f F'_\epsilon(f)\) tends uniformly to zero, and the second derivative has favorable sign. The test belongs to the zero-trace space. Subtraction gives a locally finite signed measure, supported after subtraction on the wall. The outgoing whole-space equation then gives
\[
      \widetilde U_C=p-\int_{\partial C}
                  \frac{e^{i|\,\cdot-Q\,|}}{4\pi|\,\cdot-Q\,|}\,d\mu(Q)
\]
by uniqueness for the difference, an entire outgoing solution.

Put \(q=Q-P\) for a source point, and write \(q_t=q\cdot e_t\). Near \(P\) the two tangent half-space inequalities for the core are \(q\cdot n\le C|q|^2,\ q\cdot\nu_B\le C|q|^2\). It follows that
\[
                          q_t\le\cos\theta\,|q|+C|q|^2.              \tag{I10}
\]
If \(\cos\alpha\le0\) use \(\nu_B=\sin\alpha\,e_t+\cos\alpha\,n\) and the two inequalities. Otherwise decompose \(e_t\) into the component \(\sin\alpha\,\nu_B\) and an orthogonal vector of length \(\cos\alpha\).

For a small complex \(\zeta\) in
\[
                    |\arg\zeta|<\theta-M_0|\zeta|                   \tag{I11}
\]
with sufficiently large fixed \(M_0\), the complex squared distance
\[
      Q_0(\zeta,q)=(X(0,\zeta)-P-q)\cdot(X(0,\zeta)-P-q)
\]
satisfies \(|Q_0|\ge c|\zeta|^3\), uniformly over all real source points. To verify it, replace \(X(0,\zeta)-P\) by \(\zeta e_t\) at first. For \(\rho=|q|>0\) with \(\cos\chi=q_t/\rho\) the two roots of the squared distance are \(\rho e^{\pm i\chi}\). If \(\rho\) is outside \([|\zeta|/2,2|\zeta|]\), the product is bounded below by \(c\max(\rho,|\zeta|)^2\), also valid for \(q=0\). The actual analytic displacement changes this product by at most \(C|\zeta|^2(\rho+|\zeta|)\). For comparable radii, (I10) gives \(\chi\ge\theta-C'\rho\). Both angular separations are at least \((M_0-2C')|\zeta|\), and one is bounded below by a fixed positive angle depending on \(\theta\). Thus the flat product is at least \(c_\theta(M_0-2C')|\zeta|^3\). Choosing \(M_0\) large absorbs the actual curvature error. This proves the asserted lower bound.

It persists for complex \(|s|\le c |\zeta|^3\) in \(X(s,\zeta)\) by a further small perturbation. The branch of the square root agreeing with positive distance for positive real \(\zeta\) and \(s=0\) therefore continues over the indicated region. The base sector is simply connected, and each variable \(s\) ranges over a disk contracting to zero. Branches can be followed continuously in the real source parameter locally by this prescription. Their moduli are uniformly bounded above because the support is compact. Integrating the holomorphic kernel against the finite measure, followed by Cauchy's estimate in \(s\), gives analytic functions
\[
   a_j(\zeta)=\frac{\partial_s^j}{j!}U_C(X(0,\zeta)),\qquad
          |a_j(\zeta)|\le C D^j|\zeta|^{-3(j+1)}.                    \tag{I12}
\]
The notation means differentiation of the composition \(U_C(X(s,\zeta))\) before setting \(s=0\). The region (I11) has a linear loss in aperture. Replacing it by any fixed smaller angular sector would lose the exact exponent in (I1).

## 5. Recovering a two-dimensional patch

First on the real segment \(\lambda/2\le t\le\lambda\), one has a larger complex \(s\)-disk of radius \(c\lambda\) with a polynomial bound for \(U_C(X(s,t))\). This follows from the true interior distance to \(C\), at least \(c'\lambda\) by the positive signed \(B\)-distance. A sufficiently small complex perturbation of that size keeps each squared distance comparable in modulus to the original positive squared distance. Use the same layer representation. On a real diameter the bound (I9) holds. The two-constants comparison on the upper and lower half-disks in \(s\) gives the exponential bound with a smaller fixed exponent on a disk of radius \(c''\lambda\). Indeed the harmonic measure of the diameter is bounded below on its concentric half-size half-disk by scaling, positivity and continuity up to the interior of the diameter. The polynomial bound is absorbed by (I5). Thus for every \(j\ge0\) simultaneously,
\[
              |a_j(t)|\le (D_0/\lambda)^j e^{-c N\eta^2\lambda},
                        \qquad \lambda/2\le t\le\lambda.             \tag{I13}
\]
This avoids estimating derivatives of a sequence of real functions solely from convergence of its values.

Let \(\sigma=1/\beta=2\theta/\pi\). In a sufficiently small fixed disk \(\mathcal D=\{|w-R|<R\}\) put
\[
                      f(w)=w^\sigma(1-M_1 w^\sigma).
\]
Use the branch real positive on the positive real interval and \(M_1\) sufficiently large. This maps \(\mathcal D\) into (I11). Indeed \(|\arg w^\sigma|<\theta\). When its absolute argument is at least \(\theta/2\), the factor in parentheses reduces the absolute argument by at least \(c_\theta M_1 |w|^\sigma\) for sufficiently small \(R\). For smaller arguments there is a fixed margin. Also \(|f(w)|\asymp |w|^\sigma\) and \(f\) is increasing on the positive real interval after reducing \(R\). In the right-angle case one can instead use the identity on a sufficiently small inner tangent disk.

Define
\[
               H_j(w)=\frac{f(w)^{3(j+1)}a_j(f(w))}{C D_1^j}.
\]
Take \(C,D_1\) sufficiently large, independent of \(j\). By (I12) each \(H_j\) is bounded by one in \(\mathcal D\). On the real interval \(I_\lambda=f^{-1}([\lambda/2,\lambda])\) in this disk we have
\[
                     |H_j|\le e^{-cN\eta^2\lambda}
\]
uniformly by (I13). Its length and its distance to zero are both comparable to \(\lambda^\beta\).

For a direct comparison put
\[
   V_\lambda(w)=\frac{1}{|I_\lambda|}\int_{I_\lambda}
                 \log\left|\frac{R^2-(w-R)(\xi-R)}{R(w-\xi)}\right|\,d\xi .
\]
This average of positive disk Green functions is harmonic off \(I_\lambda\), zero on the circle and bounded by a uniform constant on the interval. For the last assertion rescale by \(\lambda^\beta\), using that the numerator there is \(O(R\lambda^\beta)\) and that the logarithmic singularity is integrable. The same estimate with short removed intervals proves continuity to the slit. Comparison of the subharmonic \(\log|H_j|\) with the negative multiple of this potential yields
\[
             \log|H_j(w)|\le -c' N\eta^2\lambda V_\lambda(w).
\]
For any fixed real \(0<w<R\) and sufficiently small \(\lambda\) the Green function in the integral is
\[
                       (2/w-1/R)\xi+O_w(\xi^2).
\]
Hence for such \(w\), eventually \(V_\lambda(w)\ge c\lambda^\beta/w\) with \(c\) independent of \(w\), although how small \(\lambda\) must be may depend on \(w\).

If \(N\eta^2\lambda^{1+\beta}\to\infty\) on the sequence, the analytic functions \(a_j(t)\), independent of \(N\), vanish for every \(j\) and every small fixed positive \(t=f(w)\). The restricted field thus vanishes on a nonempty open part of \(S\), and by analytic continuation on the entire connected analytic face \(S\). At the inner face \(H\) the core total already has zero trace. Restriction to \(G_A\) gives a true outgoing scattering solution for \(A\), by the zero trace almost everywhere on its complete wall, since the seam has surface measure zero. The core is \(R\)-invariant and the prescribed incident is invariant, so rotation gives the identical solution on \(G_B\) where both restrictions make sense. Exterior uniqueness yields the required match. The real experiment is used both in the gluing direction and in this step.

If only (I5) holds, the same comparison for each fixed \(w\) gives \(|H_j(w)|\le e^{-c''/w}\) with constants independent of \(j\) and \(w\in(0,R)\). Since \(w\asymp t^\beta\), summing (I12) with this extra factor on \(|s|\le c_2 t^3\) proves (I3).

## 6. Choice of scales and countertests

Failure of (I1) gives a sequence with \(L_N/N^\gamma\to\infty\) in (I4) and \(\eta=\min(1-\delta,\eta_0)\) fixed. Truncate \(L_N\) from above by \(N^{(1+\gamma)/2}\) so \(T\to0\). Now \(\lambda\asymp L_N/N\), and \(N\eta^2\lambda^{1+\beta}\to\infty\). By §5 the far fields must agree. At \(L_N=cN^\gamma\) the weaker (I5) holds and gives (I3).

For (I2), suppose the indicated smallness occurred on an unbounded sequence. Use \(\eta=A_0/\sqrt{\log N}\) and \(L_N=N^{\gamma+\epsilon}\) in (I4). Eventually the second entry of the minimum is smaller, so
\[
         N\eta^2\lambda^{1+\beta}
              =c_0^{1+\beta}\eta^{\,1-\beta}
                            N^{(1+\beta)(\epsilon-C_0/A_0^2)}.
\]
Choosing \(A_0^2>C_0/\epsilon\) proves divergence and gives the required contradiction. The constants are chosen once in the estimates on the fixed geometry. This argument does not control one individual isolated degree.

Two limitations are worth retaining.

* The logarithm from the negative interval is needed in (I8). A bound on only one interval comparable in length and location to \(\lambda\) may fail to offset the complex growth on the outer arc. As the relative spectral width decreases, the required scale ratio in (I4) grows exponentially in \(1/\eta^2\).
* Smallness at the critical exponent forces flatness, but bounded holomorphic functions on the right tangent disk can decay as \(\exp(-c/w)\) along the positive real axis without being identically zero. This is a countertest of the complex continuation estimate, not a physical example. The proof of a match requires unbounded growth of \(N\eta^2\lambda^{1+\beta}\), or further information about the real corner beyond this argument.

I found no failure of the original fixed proportional-band claim, or of the square-root strengthening at a right angle, provided the derivative passage, positive-side reach, and patch continuation are carried out as above. There is no argument here for the existence of a nonsymmetric legal geometry with the requisite spectral gap.

**Checks against the specifically scaled proof in inner-gap.md.** Its spherical-norm version of three-ball interpolation uses an intermediate radius larger than the distance to the target point. When choosing the constants there, require \((2+\sigma)b<c\) to keep the entire shifted outer ball in the continuation chart. This follows by choosing \(\sigma\) sufficiently small after the strict inequality \(2b<c\), and the interpolation weight condition also allows this. The normalized upper bound on the fixed complex parameter disk follows from the complex angle rotation estimate with scale \(h=L_N/N\). The half-plane logarithmic comparison uses both real sides and then the full-circle Poisson kernel, so it gives uniform decay on a positive-length real interval of the required scale. The forward-step estimate for each fixed derivative is enough for a vanishing conclusion. The slit potential in the reciprocal variable is equivalent for this purpose to the inner tangent disk Green comparison. No gap in these steps was detected.
