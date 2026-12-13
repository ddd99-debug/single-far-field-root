# Proposition 298. Two different radiation scales in the stress of a single complete exterior

## statement

Fix a physical body \(D\), let \(p=e^{ikd\cdot x}\), and regard \(v=U_D/p=(v_1,v_2)\) as a map to the complex plane. On that plane away from the point \(1\), use pushforwards from the entire own exterior
\[
   T_{ij}=v_*[(\nabla v_i\cdot\nabla v_j)\,dx],\qquad
   A=v_*\left[\tfrac12(d\times x)\cdot
                          (\nabla v_1\times\nabla v_2)\,dx\right],
                      \qquad S=T+2k A I .
\]
Then in distributions there,
\[
                \operatorname{div} S=-(\Re F(d),\Im F(d))\delta_0.      \tag{1}
\]
Write \(z=1+t e_r(\beta)\) for target polar coordinates about \(1\), \(e_\beta=\partial_\beta e_r\), and \(T_{r\beta}=e_r^t T e_\beta\). The torque is exact:
\[
                \int t\,\eta(t)\,dT_{r\beta}
                       =-\Im F(d)\int_0^1 \eta(t)\,dt                  \tag{2}
\]
for smooth tests of compact support in \(t>0\).

For a measure \(L\) let \(L^{(\epsilon)}\) denote its pushforward by \(z\mapsto(z-1)/\epsilon\). On the punctured rescaled plane with polar coordinates \((t,\beta)\) and area \(dA_2\), put
\[
     a(\omega)=|F(\omega)|/(4\pi),\quad \mu=\omega\cdot d,\quad
     M=\frac{1}{2\pi}\int_{\mathbb S^2}(1-\mu)a^3\,d\omega>0 .
\]
The following local weak limits hold:
\[
 \begin{split}
   \epsilon T^{(\epsilon)}
       &\longrightarrow 2k^2 M\,e_\beta e_\beta^t\,t^{-3}dA_2,\qquad
   \epsilon A^{(\epsilon)}
          \longrightarrow -\tfrac13 k M\,t^{-3}dA_2,\\
   T_{r\beta}^{(\epsilon)}
       &\longrightarrow -\frac{\Im F(d)}{2\pi}\,t^{-2}dA_2,\qquad
   T_{rr}^{(\epsilon)}\longrightarrow0 .
 \end{split}                                                          \tag{3}
\]
In particular the first nonzero mixed radial-angular term is one full scale smaller than the leading stress. At the next radial scale there is the lower bound for nonnegative continuous compactly supported tests \(\psi\) on this punctured plane
\[
 \liminf_{\epsilon\downarrow0}\frac{1}{\epsilon}
           \int\psi\,dT_{rr}^{(\epsilon)}
   \ \ge\ \frac{1}{2\pi}\int_{\{a>0\}}
              \left(a+\frac{|\nabla_{\mathbb S^2}a|^2}{a}\right)d\omega
                         \int_0^\infty\int_0^{2\pi}\psi(t,\beta)\,d\beta\,dt .
                                                                         \tag{4}
\]
The bound allows infinity. No nonvanishing assumption is made on \(F\).

## proof

Compact target sets away from \(1\) restrict the integral to bounded spatial sets. Put \(C=v_*[(\partial_d v_1,\partial_d v_2)dx]\), where \(\partial_d=d\cdot\nabla\). The calculation in native 53-H2 on compact differences gives \(C=(\partial_2 A,-\partial_1 A)\) here as well. Indeed \(d=\operatorname{curl}((d\times x)/2)\); integrate against a linear combination of the gradients of \(v_i\) with coefficients smooth functions of \(v\) supported away from \(1\). The wall term vanishes because the gradients are normal there. Taking the curl of the combination yields the stated signs. Since \(\Delta v_1=2k\partial_d v_2,\ \Delta v_2=-2k\partial_d v_1\), integration by parts against the same class of scalar tests gives (1). Here the end contributes nothing and the integral of the outward normal derivative for the **fluid** on its finite boundary is
\(-\int_{\partial D} \bar p\,\partial_\nu U_D=F(d)\)
with the problem's far-field normalization. This term is present for an individual body.

For (2) take the test vector \(J(z-1)f(t)\) where \(J\) is positive right-angle rotation, \(f(t)=\int_0^t\eta(s)\,ds\). Cut off beyond the bounded range of \(v\). The skew derivative pairs trivially with \(S\), and the remaining term tests \(t f' T_{r\beta}\). Its wall value in (1) gives \(-\Im F(d) f(1)\).

At spatial points \(x=R\omega\), use \(w=v-1,\ f_0=F/(4\pi),\ \Phi=kR(1-\mu)\). The compact outgoing layer yields
\[
         w=R^{-1} e^{i\Phi}\left(f_0(\omega)+O(R^{-1})\right).
\]
The coefficient in parentheses is smooth in \((R^{-1},\omega)\) up to zero, with all fixed derivatives bounded, by expansion of the source distance after extracting \(e^{ikR}\). In particular
\[
 \begin{split}
    \nabla w&=ik(\omega-d)w+O(R^{-2}),\\
    \nabla v_1\times\nabla v_2
       &=\frac{k}{2R^3}
                (-2a^2\omega+\nabla_{\mathbb S^2}a^2)
                            \times(\omega-d)+O(R^{-4}).
 \end{split}                                                          \tag{5}
\]
For the second formula write \(w=e^{i\Phi}g\); the exact cross product is the one for the two entries of \(g\) plus \(\frac12\nabla|g|^2\times\nabla\Phi\). These formulas are uniform even at far-field zeros.

First restrict to \(\delta\le u=\epsilon R\le L\) with fixed \(\delta>0\) and \(L\) large depending on the compact target annulus. Larger \(u\) never contributes by decay. On this restricted interval a contributing point has \(a\) bounded below for small \(\epsilon\). The rescaled target radius is \(a/u+O_\delta(\epsilon)\), and its angle is \(\Phi+\arg f_0+O_\delta(\epsilon)\). In the integrals below we may replace the periodic angle dependence by its uniform average. Indeed approximate the continuous tests including any angular factors uniformly by trigonometric polynomials in the angular variable, using convolution in that variable. For each fixed \(\omega\ne d\) every nonzero mode oscillates in \(u\) with frequency tending to infinity, so its integral tends to zero by step-function approximation in \(u\). The amplitudes at fixed \(\delta\) are bounded, giving the integrated assertion by dominated convergence. Where \(a\) is too small for the annulus both the test and its limiting expression vanish. A single direction \(\omega=d\) has zero area.

For \(T\) the leading matrix in the spatial integrand is
\(2k^2(1-\mu)a^2 R^{-2} e_\beta e_\beta^t\), with \(O(R^{-3})\) error. For \(A\), the leading spatial density by (5) is
\[
       \frac{k}{4R^2}(1-\mu)
           \big[-2(1+\mu)a^2+\nabla_{\mathbb S^2}\mu\cdot\nabla_{\mathbb S^2}a^2\big].
\]
The volume factor is \(R^2dR\,d\omega\), and \(\epsilon dR=du\). The omitted \(u<\delta\) contributes \(O(\delta)+o(1)\) in the first two rescalings by (5) and boundedness on compact spatial sets. Thus we may decrease \(\delta\) to zero and use \(t=a/u,\ |du|=a\,dt/t^2\). The coefficient of \(T\) is as stated. For the second coefficient use
\[
 a\nabla_{\mathbb S^2} a^2=\tfrac23\nabla_{\mathbb S^2}a^3,\qquad
 \operatorname{div}_{\mathbb S^2}((1-\mu)\nabla_{\mathbb S^2}\mu)
                   =-(1-\mu)(1+3\mu).
\]
The integral of the square bracket times \((1-\mu)a\) is consequently
\(-\tfrac43\int(1-\mu)a^3\), proving the first line of (3).

For the other scales put \(\rho=|w|\). At nonzero values
\[
       |\nabla\rho|\le C R^{-2},\qquad
       \rho\nabla\arg w=k(\omega-d)\rho+O(R^{-2})
\]
uniformly at large \(R\), by (5). The radial density \(|\nabla\rho|^2\) is integrable on the entire fluid, yielding its unscaled zero limit by dominated convergence (tests avoid zero). On a fixed \(u\)-interval as above we may use the finer expansion
\[
               \nabla\rho= R^{-2}(-a\omega+\nabla_{\mathbb S^2}a)
                                          +O_\delta(R^{-3})
\]
where the test contributes. For the mixed density \(\nabla\rho\cdot(\rho\nabla\arg w)\) this gives
\[
            \frac{k}{R^3}
                 \left(-(1-\mu)a^2-\tfrac12
                    \nabla_{\mathbb S^2}a^2\cdot\nabla_{\mathbb S^2}\mu\right)
                         +O_\delta(R^{-4}).
\]
The small-\(u\) contribution from \(R_0\le R<\delta/\epsilon\) has absolute value at most \(C(\delta+1/R_0)\): on the test support \(\rho=O(\epsilon)\), so integrate \(C(\epsilon+R^{-2})\,dR\). The fixed spatial region has vanishing contribution by dominated convergence. Thus the averaging and radial substitution apply with \(dR/R=|dt|/t\). Integration by parts on the sphere gives the angular coefficient \(-k\int a^2\,d\omega\) before averaging, since \(\Delta_{\mathbb S^2}\mu=-2\mu\). It equals \(-\Im F(d)\) also directly by (2), testing with \(\eta(t/\epsilon)/\epsilon\) and passing to the limit. This proves the mixed term.

Finally keep only the compact \(u\)-interval for the nonnegative last test. The radial density has leading coefficient \(a^2+|\nabla_{\mathbb S^2}a|^2\) at order \(R^{-4}\). Now \(dR/(\epsilon R^2)=du/u^2\), which changes to \(|dt|/a\). Averaging and increasing the retained interval give (4) by monotone convergence. No estimate on the omitted small-\(u\) contribution at this last scale has been assumed.

# Proposition 299. A radial limit retaining both the measured radiation and every physical zero sheet

## statement

Keep \(v=U_D/p,\ w=v-1,\ a=|F|/(4\pi)\) as in Proposition 298. Use either of the two fixed entire functions
\[
                  H(w)=w,\qquad H(w)=w(1+w)e^{-w-w^2},
\]
and put \(W=H(w)\). The second choice detects the actual Dirichlet value as well as the radiating end. Suppose the angular integral
\[
           I=\int_{\{a>0\}}\left(a+\frac{|\nabla_{\mathbb S^2}a|^2}{a}\right)d\omega
\]
is finite. For a continuous test \(\psi\) supported compactly in the punctured complex plane, write \(B(\xi)=\int_0^\infty\psi(t\xi)\,dt\) for unit \(\xi\). Let \(\Sigma\) consist of all regular interior real zero sheets of \(W\) in the own fluid, taking each portion once. Choose either local normal and put \(b=\partial_\nu W\) there. Write \(q=\partial_\nu U_D\) with the normal into the fluid. Then
\[
\begin{split}
 \lim_{\epsilon\downarrow0}\frac1\epsilon
      \int_{G_D}\psi(W/\epsilon)|\nabla |W||^2\,dx
   ={}& \frac{I}{2\pi}\int_0^{2\pi}B(e^{i\beta})\,d\beta\\
     &+\int_{\Sigma}|b|\,[B(b/|b|)+B(-b/|b|)]\,dS\\
     &+\mathbf1_{\{H\ne{\rm id}\}}\int_{\partial D}
                    |q|\,B(-\bar p q/|q|)\,dS .                     \tag{1}
\end{split}
\]
Use zero contribution where \(q=0\). The integrals are absolutely finite. For the second choice, the interior term includes the scattered zero sheets and every missed regular real total zero sheet, with weights \(|\partial_\nu s_D|\) and \(|\partial_\nu U_D|\), respectively. If \(I=\infty\), the left side tends to infinity for every nonzero nonnegative test. The finite terms on a fixed compact spatial region can always be evaluated as below regardless of \(I\).

## proof

The two zeros of the second entire function are simple, with \(H'(0)=1,\ H'(-1)=-1\), and \(H(w)=w+O(w^3)\) at zero. These coefficients explain the two pressures in the statement and are also needed for the end calculation.

**Bounded spatial regions.** Work first with a continuous compact spatial weight. On a regular interior sheet use signed normal distance \(t\). There \(W=b t+O(t^2)\), \(|\nabla|W||^2=|b|^2+O(|t|)\) off the sheet. Rescaling \(t\) gives the two terms by dominated convergence on small charts. At a regular boundary point the second choice gives \(b=-\bar p q\) and only the positive half of the normal coordinate occurs. The first choice has no boundary zeros.

Here is a justification that no residual measure at singular zeros has been omitted. On a small real box use a \(C^2\) extension at a smooth boundary for this estimate, available by smooth extension of the exterior jets. For real and imaginary components \(f\) of \(W\), the absolute densities in (1) are dominated, up to a fixed factor, by sums of
\[
             \epsilon^{-1}\mathbf1_{\{|f|<L\epsilon\}}|\partial_j f|^2
\]
on this box, with fixed \(L\). Each of these scalar measures has a weak limit on the interior of the box supported on \(\{f=0,\partial_j f\ne0\}\) in the sense of full measure there, and absolutely continuous with respect to surface area on these regular graphs. To see this integrate first on a coordinate line. Split \(\{f'\ne0\}\) into disjoint monotonicity intervals. The sum of the suprema of \(|f'|\) on them is at most \(2\|f'\|_\infty+\int|f''|\), by the endpoint zeros on the interior intervals. After substitution of \(f\) on each interval this gives a summable majorant uniform in \(\epsilon\). The contribution in the limit at a regular zero is \(2L |f'|\) times the test there; intervals ending in a critical zero give zero by continuity of \(f'\). Integrating in the other coordinates is justified by the uniform box bound. Ordinary graph coordinates give the asserted absolute continuity. This argument proves local boundedness of the masses and dominates every subsequential limit for the original tests.

Any such limit must also be on \(W=0\). In the open fluid, on each regular component graph of \(f=0\) the other real component is analytic, thus either zero on an open graph or zero only on an area-null set there. The latter fact follows by separating a nonzero Taylor derivative and using line slicing locally. Points with both gradients zero have zero limiting mass by the domination. The same domination at the real wall excludes critical zeros there; the regular collar calculation already covers the others. This establishes the local formula including all orders of singular zeros.

**The far region.** Use \(b_0=1/R\) for inverse spatial radius in this paragraph, distinct from the sheet derivative. Write
\[
             w=b_0 e^{i\Phi}g(b_0,\omega),\qquad
             g(0,\omega)=f_0=F/(4\pi)
\]
as in Proposition 298, with bounded derivatives of all orders at \(b_0=0\). In the region \(\delta\le\epsilon R\le L'\) for fixed positive \(\delta,L'\), the proof of (4) there applies to \(W\) as well. Indeed the derivative error in \(\nabla|W|\) is \(O(R^{-3})\) since \(|W|=|w|(1+O(|w|^2))\) with the derivative of the smooth multiplicative factor \(O(|w|)\) in the complex input. The target difference is \(O(R^{-3})\). Hence this part limits to the indicated angular average restricted by \(\delta\le a/t\le L'\). This already proves the infinite case by monotone convergence. Large \(L'\) includes the whole upper tail of \(\epsilon R\) that can meet the test.

We must bound the intervening region \(R_0<R<\delta/\epsilon\) uniformly as \(R_0\to\infty,\delta\downarrow0\). Two facts for \(I<\infty\) will be used:
\[
       \int_{\mathbb S^2}|\log a|\,d\omega<\infty,\qquad
       \int_{\{a>0\}}\frac{|\nabla_{\mathbb S^2} f_0|^2}{a}\,d\omega<\infty .
                                                                         \tag{2}
\]
For the first, at each zero a real component of \(f_0\) has a nonzero derivative of some finite order \(m\) along a real coordinate direction, uniformly bounded away from zero in a small chart. Along parallel lines the sublevel length is \(O(t^{1/m})\) for threshold \(t\): choose \(m+1\) points spaced by a fixed multiple of the length of the sublevel set, using its successive measure quantiles, and apply the divided difference mean value theorem. The divided difference is bounded by a constant times \(t\) divided by that length to power \(m\). Finite covering proves the log bound and nullity of the zeros. For the second fact integrate the Laplacian of \(a_\tau=(|f_0|^2+\tau^2)^{1/2}\) on the sphere:
\[
       \int \frac{|\nabla f_0|^2-|\nabla a_\tau|^2}{a_\tau}
              =-\int\frac{\Re(\bar f_0\Delta f_0)}{a_\tau}
              \ \le\ \int|\Delta f_0| .
\]
The subtracted term is integrable uniformly by \(I<\infty\), since \(\nabla a_\tau=(a/a_\tau)\nabla a\) almost everywhere. This gives (2).

For small \(b_0\), the support of the tested density requires \(b_0|g|\le C\epsilon\), and
\[
       |\nabla|W||^2 dx
       \ \le\ C\big(|g|^2+b_0^2|\partial_{b_0}g|^2+
                       |\nabla_{\mathbb S^2}g|^2+b_0^2 |g|^6\big)
                                                db_0\,d\omega .          \tag{3}
\]
Indeed \(|w|=b_0|g|\) and the gradient of the additional modulus factor contributes at most \(C |w|^2|\nabla w|\), where \(|\nabla w|\le C(b_0|g|+b_0^2)\). The term \(b_0^2|g|^6\) in (3) may be absorbed in \(|g|^2\).

Split the intervening range into dyadic intervals \(b_0\sim B_0\), using \(t_0=\epsilon/B_0\). In the fixed rescaled coordinate \(s=b_0/B_0\in[1,2]\) put \(G=g(B_0s,\omega)\). Each contribution after division by \(\epsilon\) is bounded by
\[
         \frac C{t_0}\int_{\{|G|\le C t_0\}}
                    (|G|^2+|\nabla_{s,\omega}G|^2)\,ds\,d\omega .
\]
When \(B_0\le t_0\), we have \(a\le C't_0\) there and the estimate is at most
\[
         C t_0+\frac C{t_0}\int_{\{a\le C't_0\}}|\nabla f_0|^2 .
\]
Summing these terms for dyadic \(t_0\lesssim\delta\) gives a quantity tending to zero by (2), since \(\sum_{t_0\ge a/C'}1/t_0\le C/a\) over this dyadic sequence.

When \(B_0>t_0\), use a smooth cutoff in \(s\in(1/2,3)\) equal to one on \([1,2]\) and one in \(a/B_0\) equal to one for \(a\le C'B_0\) and zero for \(a>2C'B_0\). This covers the required region. For each real component \(G_j\) integrate \(\nabla G_j\) against the gradient of its truncation to \([-Ct_0,Ct_0]\) with these cutoffs. The result bounds the corresponding squared derivative integral from above in the sense that the integral on the desired region is at most this full nonnegative cutoff integral. Integration by parts bounds the latter by
\[
                   C t_0\int_{\{a\le 2C'B_0\}}
                              (1+|\nabla f_0|^2/B_0)\,d\omega .
\]
In detail the second derivatives of \(G\) are bounded, its first derivatives have size \(O(|\nabla f_0|+B_0)\), and the angular cutoff derivative is \(O(|\nabla f_0|/B_0)\). Lipschitz truncation is justified by smooth approximation. The \(|G|^2\) term after division is \(O(t_0)\). The dyadic sum of the remaining bounds for \(B_0\lesssim 1/R_0\) tends to zero by (2): the number of terms at each nonzero \(a\) is \(O(1+|\log a|)\), and their reciprocal radii sum to \(O(1/a)\). This proves the required uniform intermediate estimate.

Finally split with a compact spatial cutoff equal to one on the radius-\(R_0\) ball and vanishing beyond \(2R_0\). The annular bound just proved also covers the transition. Taking nonnegative tests and increasing the cutoff radii shows the sheet integrals over the full fluid are finite: the bounded-region limit is bounded above by the total upper limit, finite by fixing one small \(\delta\) and sufficiently large \(R_0\) in the estimates. The cutoffs, the far limit and the vanishing intermediate estimate now give (1), first for nonnegative tests and then by linearity.

# Proposition 300. The compact difference of small-level radial energies has a visible sign on every exposed port

## statement

Suppose the prescribed data agree for \(A,B\). Use \(v_D=U_D/p\) in each own fluid. For a nonnegative continuous function \(\psi\) supported compactly in \((0,\infty)\), of integral one, put
\[
 L_{D,\epsilon}=\mathbf1_{G_D}\epsilon^{-1}
         \psi(|v_D|/\epsilon)\,|\nabla |v_D||^2\,dx .
\]
Then \(L_{A,\epsilon}-L_{B,\epsilon}\) converges weakly to a compact signed measure \(\Lambda\), with no assumption on the angular zeros of the far field. More precisely
\[
 \Lambda=
  |q_A|dS_{\partial A}-|q_B|dS_{\partial B}
    +2|\partial_\nu U_A|dS_{\Sigma_A}
    -2|\partial_\nu U_B|dS_{\Sigma_B},                              \tag{1}
\]
where \(\Sigma_D\) is the union of the regular interior total zero sheets in \(G_D\). Use each term only on its own domain, including the true branches in any hidden joint fluid.

At each exposed regular wall patch of \(A\) in \(G_B\), \(\Lambda\) equals \(-|q_A|dS\) in a small neighborhood; at a corresponding patch of \(B\) it equals \(+|q_B|dS\). Under strict nesting \(\bar A\subset B\) the measure is nonnegative and dominates the **sum** of the two full boundary measures. Where both types of exposed ports exist it has both strict signs.

Let \(h_D(n)=\sup_{x\in D} n\cdot x\). Whenever \(h_A(n)\ne h_B(n)\),
\[
     \lim_{t\to+\infty}\frac1t
            \log\left|\int e^{t n\cdot x}\,d\Lambda(x)\right|
                       =\max(h_A(n),h_B(n)).
\]
The eventual sign of the transform is the sign of \(h_B(n)-h_A(n)\). In particular the transform does not suffer the cancellation of a signed oscillatory source in such directions.

## proof

Apply the local argument of Proposition 299 to \(W=v_D\). The small-level measure is compactly supported uniformly as \(\epsilon\downarrow0\), since \(v_D\to1\), and the derivative on any regular zero has modulus equal to the original pressure there. This gives (1). At an exposed \(A\) patch, the \(B\)-solution is analytic through the patch and agrees on the exterior side by Rellich and unique continuation. The pressure is nonzero there. A real component with nonzero derivative gives a local zero graph by the implicit function theorem, which must be the given patch. There are no other zeros of either field in a sufficiently small neighborhood of a regular point. Thus the two contributions in (1) are once and twice the same positive element, giving the negative sign. Interchanging the bodies gives the other sign.

For strict nesting the fields agree everywhere in \(G_B\). On \(\partial B\), the preceding exterior calculation applies on its regular part, and at zeros of \(q_B\) both first jets vanish. In \(B\setminus\bar A\) only the positive \(A\) term occurs. On \(\partial A\) only its own boundary term occurs. This proves the assertion, and both full pressures have positive total mass by Cauchy uniqueness.

For example suppose \(h_A>h_B\) at \(n\), and \(x_*\) maximizes height on \(\bar A\). In a neighborhood of \(x_*\) the \(A\) wall is an exposed graph: the supporting tangent plane is horizontal for this height, and sufficiently close upper graph points can escape to infinity by the upward vertical ray. To see the latter, use a small vertical cylinder of the graph with a top strictly above the maximum, chosen entirely above \(h_B\). The analytic \(B\) field is thus zero on the whole local graph and agrees with \(A\)'s exterior germ. The regular portion is dense there by boundary Cauchy uniqueness. On the upper open side all real sheet contributions cancel. On the material side only negative terms occur, and on the graph itself the regular part has the negative sign, with no remaining mass where its pressure vanishes. Hence \(\Lambda\) is nonpositive throughout this neighborhood and has strict negative mass arbitrarily close to the maximum. A finite cover of all maximizing points and compactness give the same one-sided sign in a full upper height strip of the support: in the half-space above \(h_B\), every support point outside \(\bar A\) must be in a bounded component cut off by \(\bar A\), since in the unbounded common exterior the difference cancels. In particular any support point at height at least \(h_A\) must belong to the maximizing set, by upward escape. Thus the positive part is supported below some \(h_A-\delta\). Integrating on any thinner upper strip of nonzero negative mass gives the asserted lower growth bound and eventual sign, while compact support gives the upper bound. Interchange \(A,B\) for the other case.

The fields in (1) at positive depth have not been reconstructed from the common column. Coincidence of the far radiation terms in Proposition 298 alone puts no equality constraint on the two small-level energies here.
