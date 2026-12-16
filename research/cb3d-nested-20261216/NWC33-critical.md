# NWC33-06. A linear-in-time angular test at the exact characteristic gradient

Keep the sole prescribed pure plane wave $p$ and use the costs $K_d^w(T)$ of NWC33-03 now at $\alpha=d$. Write $p=e^{ikd\cdot x}$ with its known phase factor if the origin used in NWC33-05 is selected. Define
\[
    L(\eta)=4\pi^2\int_{S^2}|\theta-d|^2
                   (|\eta|^2+|l(\eta)|^2)d\theta .
\]
One has
\[
 \limsup_T K_d^w(T)/T \le 4\pi,\qquad
 \limsup_T K_d^w(T)/T \le \frac{4\pi L(\eta)}{4\pi+L(\eta)}
                      <4\pi \quad(\eta\in\mathcal H).                   \tag{1}
\]
For pure matching $L(0)=2k^2\int(1-d\cdot\theta)|a(\theta)|^2d\theta$ where $a=F_A(\delta_d)/(4\pi)$, the physical amplitude. Thus a full capacity subsequence would exclude the entire mixed set as well. Below we give necessary large-angular-order conditions for any lower cost. The conclusion uses the whole shell eigenspace and not a chosen mode.

## The two finite-dimensional tests

Use (1) of NWC33-05 and write $Z_{\ell m}[\phi]/r$ as the formal angular coefficients of $\mathcal U[\phi]$ outside a fixed ball. For each spherical harmonic individually this is an exact combination of the two radial Hankel solutions. Denote its coefficients of $e^{\pm ikr}/r$ by $b^\pm_{\ell m}(\phi)$. They define formal spherical series $b^\pm$ acting on finite harmonic sums, without assuming convergence. Multiplication by $\omega_j$ makes sense on such series. Put
\[
 \begin{split}
 D_M(\phi)&=\sum_{\sigma=\pm}\sum_{j=1}^3
            \sum_{\ell\le M,m}
         |[(\sigma\omega_j-d_j)b^\sigma(\phi)]_{\ell m}|^2,\\
 A_M(\phi;r)&=\frac1{4\pi}\sum_{\ell\le M,m}
                   \overline{p_{\ell m}(r)}\, Z_{\ell m}[\phi](r)/r .
 \end{split}                                                           \tag{2}
\]
There exist positive constants $a_1,a_2,C$ fixed by the geometry and frequency such that for all large $T$ a single $\phi_T\in E_k$ satisfies
\[
 \begin{split}
 \|\phi_T\|_{L^2(\Omega)}^2
       &\le C D_{\lfloor a_1 T\rfloor}(\phi_T)
        \le C^2(K^w_d(T)/T+o(1)),\\
 |A_{\lfloor a_2 T\rfloor}(\phi_T;r)-1|
       &\le (1+o(1))\sqrt{\frac{K^w_d(T)}{4\pi r}}+o(1)
       \quad (T/2\le r\le T-2T^{4/5}).
 \end{split}                                                           \tag{3}
\]
All errors may be taken uniform on the indicated radial interval. In particular if $K^w_d(T)/T$ is at most $4\pi-\delta$ along a sequence, the real part of the second test is bounded strictly above zero on a fixed positive-length fraction of each large interval, for modes with the first bound. If for infinitely many $T$ every mode with $D_{\lfloor a_1T\rfloor}\le C'$ has vanishingly small second test somewhere at $r/T\to1$ in the stated range (with sufficiently large fixed $C'$), then $\mathcal H$ is empty by (1). Nonresonance is just the zero-dimensional example. No such universal failure of the tests is assumed here.

## Capacity and a dual annihilator

The least $\|\nabla(\bar p g)\|^2$ of corrections $\bar p g\in\dot H^1(\mathbb R^3)$ with $\Gamma S(t)(p+g)=0$ on $0<t<T$ equals $K^w_d(T)$ by Hilbert space duality, as in N231. The correction $g=-p h_R$, where $R=T+C$ contains the whole causal propagation region and $h_R=\min(1,R/r)$, has energy $4\pi R$. In the presence of a matched amended total $U$ use instead
\[
                 g=(c-1)p h_R+c\,\chi_R(U-p)
\]
with any real $c$, extending the second term as in NWC33-02, and $\chi_R$ equal to one on the ball and zero past $R+1$. Finite propagation proves admissibility. The leading energy per unit $T$ is $4\pi|1-c|^2+c^2 L(\eta)$, since the gradient of $h_R$ is outside the ball and has bounded squared norm on the transition shell. The smooth-amplitude calculation and rough-density approximation of NWC33-03 work for this upper bound even at the endpoint. Minimizing proves (1).

Take a minimizing $g_T$ and $f_T=p+g_T$. Use the sublinear filter of NWC33-05 with $\gamma=4/5$, $\epsilon=6/25$. Then (2) of NWC33-04 holds by oddness, and the required local growth estimates follow from Hardy's inequality. Write $U_T=W_T(0)$ for the filtered field. At radii $r\ge T^{4/5}+C$ one has
\[
                 U_T=p+\widetilde g_T,\qquad
 \widetilde g_T=J_T(\sqrt{-\Delta})g_T,\qquad
 \|\nabla(\bar p\,\widetilde g_T)\|_2^2\le(1+o(1))K_d^w(T).              \tag{4}
\]
Indeed all backward cones to the support of the filter miss $A$, so the wave there is free. The free filter preserves $p$ exactly. The bound follows by free Fourier multiplication and the uniform supremum in NWC33-04 since the constant-coefficient gradient $\nabla-ikd$ commutes with the filter. For data without finite mass this is justified by approximating $\bar p g_T$ in $\dot H^1$ by smooth compact functions, using local $L^2$ convergence for the wave identity. Thus (4) gives a full-space energy bound on the correction agreeing with the actual filtered wave on the annulus.

## The angular derivative estimate

Take $T/2\le r\le 3T/4$. By (2) of NWC33-05, coefficients of $(\nabla-ikd)U_T$ of angular degrees up to $a_1 T$ equal those of $(\nabla-ikd)\mathcal U[\phi_T]$ with exponentially small errors. Indeed each Cartesian derivative uses angular degrees shifted by at most one, their radial derivatives and angular derivatives divided by $r$. This follows by writing a spherical harmonic as a homogeneous harmonic polynomial restricted to the sphere and differentiating its homogeneous extension. Angular factors contribute at most polynomial growth. For each resulting component its radial coefficient times $r$ satisfies
\[
        v''+q_\ell(r)v=0,\qquad q_\ell=k^2-\ell(\ell+1)/r^2
\]
outside the fixed ball, since differentiation commutes with the free equation. Its two remote coefficients are precisely $ik$ times the two coefficients in $D_M$. Choose $a_1>0$ small so $q_\ell\ge k^2/2$ on $r\ge T/2$ for all these degrees. For $e=|v'|^2+q_\ell|v|^2$,
$0\le e'=q_\ell' |v|^2\le q_\ell' e/q_\ell$.
Consequently $e$ is uniformly comparable to its limit $2k^2$ times the sum of squares of the remote coefficients. Integrate
$(\Re(\bar v v'))'=e-2q_\ell|v|^2$
on the annulus, bounding both endpoint terms by $C e(\infty)$. This gives
$\int_{T/2}^{3T/4}|v|^2dr\ge cT e(\infty)$ for large $T$. Summing and applying (4) proves the upper estimate on $D_M$.

To see the positive lower bound in finite dimension, suppose every moment of $D_\infty$ vanishes. In particular $b^-$ as a linear functional on restrictions of polynomials is annihilated by multiplication by every $\omega_j+d_j$. Every polynomial minus its value at $-d$ lies in the ideal generated by those linear factors. Thus $b^-$ is a constant multiple of evaluation at $-d$, exactly the incoming coefficient of some $c p$ (including the coordinate phase), by spherical stationary phase on each harmonic. The true free field
\[
                  U_*= c p+G_k^+*F_\phi
\]
therefore has the same incoming coefficient as the formal solution. Their difference at each harmonic is a homogeneous free radial solution on all radii: extend the formal solution by zero near the origin, using (1) of NWC33-05. At zero the difference is regular and at infinity it is outgoing, so each coefficient vanishes. Thus $U_*$ vanishes on the inner ball. On $B$ the field $U_*-\zeta\phi$, with the cutoff product extended through $A$, is homogeneous and vanishes on that ball. It vanishes throughout $B$, so $U_*$ has zero outer wall trace. The formal derivative moments with both signs zero give $(\nabla-ikd)U_*=0$ outside a ball by the radial equation for the derivatives. Thus $U_*$ equals a multiple of $p$ there and throughout $G_B$. Its outer trace forces this multiple to be zero. The free equation across a collar of the outer wall now gives $\phi=0$. The decreasing kernels of the finite tests on the finite-dimensional $E_k$ therefore have a zero member. Norm equivalence proves the first inequality in (3).

## The plane average

For each radius on the second line of (3) the mean of $\bar p\,\widetilde g_T$ has modulus at most $\|\nabla(\bar p\,\widetilde g_T)\|_2/\sqrt{4\pi r}$ by the radial fundamental theorem of calculus and Cauchy–Schwarz, initially on compact tests and then by the trace theorem. The whole trace of $\bar p\,\widetilde g_T$ on the unit angular sphere at radius $r$ is bounded in $L^2(d\omega)$ by the same estimate without the $\sqrt{4\pi}$ factor. The plane $p(r\omega)$ is approximated with exponentially small error by angular polynomials of degree $a_2 T$ if $a_2$ is a sufficiently large constant. This follows by Taylor expansion of the exponential and the factorial bound for its uniform remainder. Consequently the full mean of $\bar p U_T$ differs from the truncated moment of $U_T$ by an exponentially small error. NWC33-05 replaces every retained coefficient by the corresponding formal one, with superexponential precision. This proves (3). The two controls on $\phi_T$ are simultaneous at the actual horizon. No branch of a formal infinite series has been treated as a solution without proof.
