# Does one prescribed unit plane and its complete complex far field determine every legal three-dimensional sound-soft material?

## Tilted momentum balance and the upward conversion term

Author-side test of the first open step after [roots-tilted-power.md](roots-tilted-power.md), (T16). All quantities use the normalization and common-center radial-graph hypotheses of [review-proposal.md](review-proposal.md), §§1–4. The fixed input is exactly $p=e^{id\cdot x}$ with $d=e_3$ in these coordinates. We keep the true outgoing field at every step of the balances. The example in §4 tests a proposed sign for the terms of the balance only. For the angle and phase correction see (F8)–(F12). For the weighted physical alternative after removing the off-shell and downward sectors see (F16)–(F18). The resulting obstruction remains open.

Use the unit upward normal $n=(e_1/2-e_3)/\sqrt{5/4}$, height $h=n\cdot x$, horizontal coordinate $y=x-hn$ and the tilted winning point $x_*=S\omega_0$ of (T4). Write $F=F^s=Z-p$ with $Z$ the zero-extended common total, $O=A\cup B$, $q=\partial_\nu Z|_+$, $\nu$ out of $O$, $\beta=q\,dS$. Thus $(\Delta+1)F=\beta$ and $F=-G*\beta$ exactly. Let $A_\infty$ denote the coefficient of $e^{ir}/r$ including the $1/(4\pi)$ of the physical far-field convention.

### 1. Physical signs for a layer

Use the momentum tensor and twice the current
\[
   T_{jk}=2\Re(\partial_j\bar F\,\partial_k F)
                         +\delta_{jk}(|F|^2-|\nabla F|^2),
   \qquad J=2\Im(\bar F\nabla F).
\]
They have zero divergence on each open side. Across an upper face the gradient changes from $-\nabla p$ to $-\nabla p+\nu q$. Direct expansion gives
\[
 [T]\nu=\nu |q|^2-2d\Im(\bar p q),\qquad [J]\cdot\nu=-2\Im(\bar p q).
                                                               \tag{F1}
\]
The jumps are outside minus inside. Smoothness at fixed geometry on each side and the tube argument of §2 of review-proposal remove seam terms.

For a constant vector $a$, scalar $c$, and smooth bounded $g(h)$ rising from zero to one on a bounded interval, the exact identity is
\[
\begin{split}
 &\int_{\partial O} g\,(a\cdot\nu)|q|^2\,dS
      +\int g'\, n\cdot (T a-cJ)\,dx \\
 &=2\int_{\theta\cdot n>0}(a\cdot\theta-c)|A_\infty(\theta)|^2\,d\theta
      +2(a\cdot d-c)\int_{\partial O}g\,\Im(\bar p q)\,dS .
\end{split}                                                      \tag{F2}
\]
For $a=n$, $c=1$ the far term is nonpositive. At an upward propagating plane wave of direction $v$ with $\kappa=n\cdot v>0$, the layer integrand before $g'$ equals $2\kappa(\kappa-1)|F|^2$. This has the wrong sign for every oblique upward ray. For general $a$ with $a\cdot n>0$, making the far integrand nonpositive everywhere requires $c\ge|a|$. The upward layer factor $2\kappa(a\cdot v-c)$ is then strictly negative except possibly at a single direction. Also $n\cdot\nu$ is not guaranteed positive on a layer about a winning point. The support uses an angular energy condition, and the actual normals are constrained in the radial direction.

### 2. The exact star-shaped weight

One can retain the positive wall factor of §4 of review-proposal. For its $b_0(r)$ put
\[
 \mathcal Q= T x-b_0J+\nabla |F|^2,\qquad
 \mathcal D=|\nabla F|^2+|F|^2-2 b_0'\Im(\bar F F_r)\ge0 .
\]
The flux at infinity vanishes even with $g$ by the differentiated outgoing expansion. Its layer identity is
\[
\begin{split}
 &\int_{\partial O} g\,(x\cdot\nu)|q|^2\,dS+\int g\mathcal D\,dx\\
 &=2\Re\int g\,[1+i(b_0-z)]\bar p\,d\beta
                  -\int g'\,n\cdot\mathcal Q\,dx .
\end{split}                                                      \tag{F3}
\]
The derivative of $|F|^2$ gives the real constant $1$ in the pressure pairing. There is no estimate of the last integral by its sign. On an upward local plane mode it is $n\cdot\mathcal Q=2\kappa(x\cdot v-b_0)|F|^2$. Within distance $D=o(S)$ of $x_*$ this is $2S\kappa(\omega_0\cdot v-1)|F|^2+O((D+1)|F|^2)$. For fixed oblique directions separated from $\omega_0$ and fixed $\kappa>0$, the factor $g'$ in a transition of thickness $T_0=o(S)$ can make the adverse density of order $S/T_0$ times the squared amplitude, whereas $\mathcal D$ on that mode is bounded by $4|F|^2$. Pointwise absorption in the layer therefore fails.

A horizontal taper $\chi(y)$ on a disk of radius $D$ replaces $g'n$ in (F3) by $\chi g'n+g\nabla_y\chi$ and multiplies the other integrands by $\chi$. The extra term has no fixed sign and the factor $x$ still occurs in it. For the distance weight of (T16), an equivalent smooth choice up to a fixed ratio is
\[
 \rho=\exp[-(1+|x-x_*|^2/R^4)^{.075}].
\]
The same product rule adds $-\int g\nabla\rho\cdot\mathcal Q$ on the right. Although $|\nabla\log\rho|\le C/R^2$, the ratio against local positive bulk can be of order $S/R^2$ in the distance band comparable with $R^2$. In particular this small gradient alone does not justify absorption. The source term retains the full factor $1+i(b_0-z)$ and $q\,dS$, including where a cutoff varies.

For a purely lower outgoing field the cost in the layer can cancel against a far flux or bulk. One should therefore test whether keeping the full flux removes the difficulty. The next calculation performs that test.

### 3. Propagating and evanescent modes at a regular cut

Take a regular cut $h=h_0$ transverse to all encountered open wall faces and seams. Such cuts suffice almost everywhere and (F2) is recovered from them by averaging against $g'(h_0)$. For measurable cuts write a subscript $+$ for the portion $h>h_0$. Use the unitary horizontal Fourier transform with factor $(2\pi)^{-1}$ and phase $e^{-i\xi\cdot y}$. Set
\[
 \kappa=(1-|\xi|^2)^{1/2},\qquad \Im\kappa\ge0,\quad \Re\kappa\ge0,
 \qquad \widehat\beta(ds,\xi)=(2\pi)^{-1}
         \int_{h\in ds}e^{-i\xi\cdot y}\,d\beta(x).
\]
For $|\xi|\ne1$ define the lower upward contribution $L$ and upper downward contribution $B$ by
\[
 L=\frac1{2i\kappa}\int_{s<h_0}e^{i\kappa(h_0-s)}\,\widehat\beta(ds,\xi),
 \qquad B=\frac1{2i\kappa}\int_{s>h_0}e^{i\kappa(s-h_0)}\,\widehat\beta(ds,\xi).
\]
For $|\xi|<1$ only put
\[
 C=\frac1{2i\kappa}\int_{s>h_0}e^{i\kappa(h_0-s)}\,\widehat\beta(ds,\xi).
\]
These expressions follow from the one-dimensional outgoing inverse of $\partial_h^2+\kappa^2$ with source $+\widehat\beta$. On the cut,
\[
                \widehat F=L+B,\qquad \widehat{F_h}=i\kappa(L-B).
\]
On a plane above all sources the propagating upward coefficient extrapolated to the cut is $L+C$. Write $\int_{\rm p}$ for integration in $d\xi$ on $|\xi|<1$ and $\int_{\rm e}$ on $|\xi|>1$, with $\lambda=\sqrt{|\xi|^2-1}$ there. For $a=n$ use $\Phi_c=n\cdot(Tn-cJ)$. Its integral on the cut is
\[
 \int_{\rm p}2\kappa\big[(\kappa-c)|L|^2+(\kappa+c)|B|^2\big]
  -4\int_{\rm e}\big[\lambda^2\Re(\bar L B)+c\lambda\Im(\bar L B)\big].
                                                               \tag{F4}
\]
In particular the evanescent contribution is a cross term. For verification at $\kappa=i\lambda$, the normal derivative is $-\lambda(L-B)$, giving normal stress $-4\lambda^2\Re(\bar L B)$ and current $4\lambda\Im(\bar L B)$. Above the housing the flux consists only of $\int_{\rm p}2\kappa(\kappa-c)|L+C|^2$.

Here is a justification of these planar identities despite the grazing frequency. At fixed geometry, locally along the cut, the two truncated layers have bounded potential and gradients bounded by a constant times one plus the absolute logarithm of distance to the intersected faces. This follows by integrating the absolute kernel derivative using the local smooth graph area bound. Transversality makes those logarithms locally square integrable on the plane. At large $|y|$ the normal derivative is $O(|y|^{-2})$ at fixed height, whereas the potentials can decay only as $O(|y|^{-1})$. In particular one should not apply Plancherel separately to the unregularized potential and its horizontal gradient. Use $-G_{1+i\delta}*\beta$ for the trace calculation and the same split of the fixed sources, $\delta\downarrow0$. The two normal derivatives converge strongly in planar $L^2$ by these bounds. In the regularized Fourier formula the square root is $\kappa_\delta=((1+i\delta)^2-|\xi|^2)^{1/2}$ on the outgoing branch. On bounded frequency disks $|L_\delta|+|B_\delta|\le C/|\kappa_\delta|$ and $|\kappa_\delta|^2\gtrsim |1-|\xi|^2|+\delta$. Thus the combined term $(1-|\xi|^2)|\widehat F_\delta|^2$ is bounded there and the mixed term is bounded by an integrable constant times $|1-|\xi|^2|^{-1/2}$. Above frequency two the strong convergence of the two normal derivatives controls $\kappa_\delta L_\delta,\kappa_\delta B_\delta$ separately in $L^2$ and the remaining multiplier ratios are uniformly bounded and converge. On the physical plane the combined density also converges in $L^1$. At infinity the horizontal gradient equals $(i-\delta)y F_\delta/|y|+O(|y|^{-2})$ uniformly there, so the cancellation leaves $O(|y|^{-3})$ plus $O(\delta^2e^{-2\delta|y|}|y|^{-2})$, dominated by an integrable function. This proves (F4) by passage to the limit. No absorbing wave is used to replace the actual source in (F1)–(F3).

Integrate the unregularized flux between the cut and a plane above all sources. The far cylindrical side contributes zero by the $O(|y|^{-2})$ flux at fixed bounded heights. Define
\[
 P_+=\int_{\partial O,\ h>h_0}(n\cdot\nu)|q|^2\,dS,\qquad
 I_+=\int_{h>h_0}\Im(\bar p\,d\beta).
\]
Taking $c=1$ yields the exact identity
\[
\begin{split}
 P_+ &+2\int_{\rm p}\kappa\big[(1-\kappa)|L+C|^2+(1+\kappa)|B|^2\big]\\
 &=2(n\cdot d-1)I_+
      +2\int_{\rm p}\kappa(1-\kappa)|L|^2
      +4\int_{\rm e}\big[\lambda^2\Re(\bar L B)+\lambda\Im(\bar L B)\big].
\end{split}                                                        \tag{F5}
\]
In expanded form the propagating term after exact cancellation of the lower self-energy on both sides contains
\[
                    -4\int_{\rm p}\kappa(1-\kappa)\Re(\bar L C).    \tag{F6}
\]
The current balance imposes
\[
 2\int_{\rm p}\kappa\big[2\Re(\bar L C)+|C|^2+|B|^2\big]
       -4\int_{\rm e}\lambda\Im(\bar L B)=-2 I_+.                 \tag{F7}
\]
This controls the unweighted change of power, with the measure $2\kappa d\xi$. Its weight does not determine (F6).

### 4. A stress test for the spectral sign

Take smooth disjoint horizontal spectral packets $L,H$ of unit upward current $\int_{\rm p}2\kappa|L|^2=\int_{\rm p}2\kappa|H|^2=1$, supported respectively in $.1<\kappa<.2$ and $.98<\kappa<.99$. They may be chosen rotationally symmetric in $\xi$ so both have zero net horizontal momentum. Put $B=0$, $C=H-L$, with no evanescent modes. The resulting change of current is zero. The gain in vertical momentum exceeds $.78$ and the linear incident pairing can be zero. Multiplication of both packets by a common scalar makes the gain arbitrarily large. For arbitrary $a$ the mean momentum gain is the same vertical gain multiplied by $a\cdot n$, so optimizing constant current weights does not remove it.

The test can even use true outgoing Helmholtz propagation between smooth source layers. For a packet $K$ let $f_K$ be the inverse horizontal transform of $e^{i\kappa(h-h_0)}K$. Choose $\psi(h)$ rising smoothly from zero to one strictly below the cut and $\theta(h)$ rising similarly strictly above it, both transitions in compact height intervals. Set
\[
             F_{\rm test}=\psi f_L+\theta(f_H-f_L).
\]
The source $(\Delta+1)F_{\rm test}$ is supported in the two transitions and is Schwartz in horizontal coordinates. The lower transition emits exactly the upward packet $L$ at the cut, and the upper one adds $C$ above it without sending a downward packet. This follows also by solving the one-dimensional outgoing equations for each $\xi$. Each packet is supported away from the horizontal frequency of $p$, since $|n\cdot d|=2/\sqrt5$. The incident pairing with each transition vanishes identically. Radiation follows directly from the outgoing potential of these rapidly decaying sources, or by stationary phase for the upward packets on the upper hemisphere. Thus even exact free propagation, zero incident pairing and current conservation are compatible with the adverse transfer. These smooth volume sources do not realize $\beta=q\,dS$ or the filled Dirichlet shadow. They test only a proposed elimination of (F6) using the listed flux data. They do not give a scattering counterexample.

### 5. A second-moment identity that uses the true wall

Return to the actual field. There is an extra constraint on (F6) obtained by annihilating the specified plane. Put $\tau=n\cdot d$, $\nu_n=\nu\cdot n$ and $n^\top=n-\nu_n\nu$. Define the signed pressure term
\[
       D_+=\int_{\partial O,\ h>h_0}
             \nu_n\,\Im\big(\bar q\,n^\top\cdot\nabla_{\partial O}q\big)\,dS.
\]
All wall derivatives are on the open faces. Define lower moments and signed upper moments by
\[
 \begin{split}
  M_j &=2\int_{\rm p}\kappa^{1+j}|L|^2,\qquad j=0,1,2,\\
  U_j &=2\int_{\rm p}\kappa^{1+j}
                       \big(|L+C|^2+(-1)^j|B|^2\big).
 \end{split}
\]
The sign records the downward direction of $B$. Then
\[
 \begin{split}
  U_0-M_0 &= -2I_+ +4\int_{\rm e}\lambda\Im(\bar L B),\\
  U_1-M_1 &= P_+-2\tau I_+-4\int_{\rm e}\lambda^2\Re(\bar L B),\\
  U_2-M_2 &= 2D_+-2\tau^2 I_+
                   -4\lim_{m\to\infty}\int_{\rm e}
                      e^{-|\xi|^2/m^2}\lambda^3\Im(\bar L B).
 \end{split}                                                        \tag{F8}
\]
The first two lines are the current and momentum balances already proved. In the last one the indicated regularized limit suffices.

To verify it, use
\[
            V=(\partial_h-i\tau)F=(\partial_h-i\tau)Z .
\]
Here $\partial_h=n\cdot\nabla$, and the exact equality uses the pure incident plane. The function is identically zero inside $O$. On an upper face its fluid-side value and derivative are
\[
        V_+=\nu_n q,\qquad
        \partial_\nu V_+= n^\top\cdot\nabla_{\partial O}q
                          -(\operatorname{div}_{\partial O}\nu)\nu_n q
                          -i\tau q.
\]
Indeed mixed normal-tangent Hessian entries of $Z$ are the tangential derivatives of $q$, while the tangential trace of the Hessian equals $(\operatorname{div}_{\partial O}\nu)q$ by the zero boundary value. The Helmholtz equation gives the remaining Hessian entry. At fixed geometry these traces are bounded up to the seam from each open side. The top minus cut flux of the current $2\Im(\bar V\nabla V)$ is consequently $2D_+-2\tau P_+$. Use ordinary side gradients for this current.

The cut formula for this new current requires care because $V$ jumps. The appropriate Fourier expressions are
\[
 \begin{split}
 L'&=i(\kappa-\tau)L,\qquad B'=-i(\kappa+\tau)B,\\
 \widehat V&=L'+B',\qquad
 \widehat{\partial_hV-\beta}=i\kappa(L'-B').
 \end{split}
\]
In the last line $\partial_hV$ is distributional and the equation for $F$ is used. Restricting to the transverse cut, $\partial_hV-\beta$ is the ordinary piecewise derivative plus the curve measure
\[
          (\nu_n^2-1)q\,
                \frac{d\mathcal H^1}{|\nabla_{\partial O}h|}.
\]
This follows from the jump $[V]=\nu_n q$. Pair with $\bar V$ after multiplying the Fourier transform of $\partial_hV-\beta$ by $e^{-|\xi|^2/m^2}$. The even Gaussian averages the two values of $V$ at almost every point of the cut curve in the limit. Its limiting value there is $\nu_n q/2$, so the curve term has zero imaginary part. Integrability on the compact transverse cut curves and bounded one-sided values justify this limit. The ordinary derivative term converges by local boundedness and the $O(|y|^{-1})$, $O(|y|^{-2})$ bounds on $V$, $\partial_h V$ at infinity.

For rigor in the Fourier pairing at each fixed $m$, one can first use $F_\delta=-G_{1+i\delta}*\beta$ as in §3 and $V_\delta=(\partial_h-i\tau)F_\delta$. The equation gives the same Fourier relations with $\kappa_\delta$. The Gaussian handles all high frequencies and at grazing the product is bounded by $C_m|1-|\xi|^2|^{-1/2}$ locally. On compact subsets of the physical cut $V_\delta$ converges in local $L^2$, and
\[
 (\partial_hV_\delta-\beta)|_{h=h_0}
       =-\big(\Delta_y+(1+i\delta)^2\big)F_\delta
                                        -i\tau\partial_h F_\delta
\]
converges distributionally, hence after fixed Gaussian convolution locally uniformly by transferring derivatives to the kernel and using the uniform local bounds and decay. At large $|y|$ the convolution decays as $O_m(|y|^{-2})$ uniformly, by the ordinary derivative formula away from the compact source and Gaussian decay on the remaining compact part. This verifies passage first in $\delta$ and then in $m$.

Thus the change in the new current is
\[
 (U_2-M_2)-2\tau(U_1-M_1)+\tau^2(U_0-M_0)
 -4\lim_{m\to\infty}\int_{\rm e}e^{-|\xi|^2/m^2}\lambda
       \big[(\tau^2-\lambda^2)\Im(\bar L B)+2\tau\lambda\Re(\bar L B)\big].
\]
For the evanescent sign, $\overline{L'} B'=(\tau^2-\lambda^2+2i\tau\lambda)\bar L B$. Equate this expression to $2D_+-2\tau P_+$ and substitute the first two lines of (F8). The last line follows, including existence of its regularized limit.

### 6. The angular spread needed for conversion

Let $E_j$ denote the evanescent term on the right of line $j+1$ of (F8), including its sign. Cauchy–Schwarz for the signed-direction moments gives $U_1\le\sqrt{U_0U_2}$. Therefore
\[
 \boxed{\quad
 P_+\le 2\tau I_+-E_1-M_1+
   \sqrt{(M_0-2I_++E_0)(M_2+2D_+-2\tau^2 I_++E_2)} .
 \quad}                                                           \tag{F9}
\]
Equivalently, for any $\alpha>0$, the tangent inequality $U_1\le(U_2+\alpha^2 U_0)/(2\alpha)$ yields
\[
 \begin{split}
 P_+\le\;&\frac1\alpha\int_{\rm p}\kappa(\kappa-\alpha)^2|L|^2
   +\frac{D_+}{\alpha}
   -\frac{(\alpha-\tau)^2}{\alpha}I_+
   +\frac{E_2+\alpha^2 E_0}{2\alpha}-E_1 .
 \end{split}                                                       \tag{F10}
\]
This replaces the weight $\kappa(1-\kappa)$ in (F5) by a squared deviation at any chosen strictly positive upward cosine, at the expense of the signed pressure phase and evanescent terms. In particular, with $I_+=E_j=D_+=0$, a single narrow lower angular band gives only its squared width divided by its central cosine times the incident power as an upper bound for positive momentum gain. The two-packet test in §4 has large second moment change, so a true physical analogue of that specific transfer would require a corresponding source or pressure term.

Even the strengthened scalar moments leave a spread obstruction. For a purely spectral test take unit-current, disjoint rotationally symmetric packets $K_1,K_2,H$ supported within $.001$ of upward cosines $.1,.98,.70$ respectively. Let $m_j(K)=2\int_{\rm p}\kappa^{1+j}|K|^2$. Choose $t\in(0,1)$ so that
\[
    (1-t)m_2(K_1)+t m_2(K_2)=m_2(H).
\]
Then $L=\sqrt{1-t}K_1+\sqrt t K_2$ and $H$ have equal zeroth and second moments. The formula for $t$ gives $t<.52$, hence $m_1(L)<.56$ and $m_1(H)>.69$. With $B=0$, $C=H-L$ there is positive first-moment gain even with $D_+=I_+=E_j=0$ in the moment equations. A common amplitude scales the gain quadratically. The free packet construction of §4 still realizes the propagation with zero total current change and zero second-moment change. This tests only the moment constraints. The actual wall phase term and exact trace conditions of a matched pair cannot be assigned from these packets.

#### 6.1. Directional version at the same tilted cut

The same calculation separates the normal of the spectral cut from the direction in which momentum is tested. Let $a\in\mathbb R^3$ be any constant, $a_n=a\cdot n$, $\tau_a=a\cdot d$, $\nu_a=a\cdot\nu$. Use $P_+(a)$ and $D_+(a)$ defined by replacing $\nu_n,n^\top$ by $\nu_a,a-(a\cdot\nu)\nu$ in the wall integrands, keeping the original cut. For a real polynomial $f$ of degree at most two on directions put
\[
 \begin{split}
 M[f]&=2\int_{\rm p}\kappa f(\xi+\kappa n)|L|^2,\\
 U[f]&=2\int_{\rm p}\kappa\big(f(\xi+\kappa n)|L+C|^2+
                                      f(\xi-\kappa n)|B|^2\big),\\
 E[f]&=4\lim_{m\to\infty}\int_{\rm e}e^{-|\xi|^2/m^2}
                          \lambda\Im\big(f(\xi-i\lambda n)\bar L B\big).
 \end{split}
\]
Then for every real $\alpha$ and $f(v)=(a\cdot v-\alpha)^2$,
\[
 \alpha P_+(a) =
     D_+(a)-(\alpha-\tau_a)^2 I_+
                   +\tfrac12\big(M[f]+E[f]-U[f]\big).              \tag{F11}
\]
In particular $U[f]\ge0$. Taking $a=\omega_0$ and $\alpha=1$ leaves the quartic angular weight $|v-\omega_0|^4/4$ on the lower upward power. The direction of the cut is still the tilted $n$.

For the linear moment, $n\cdot T a$ on the cut contributes $a_n T_{nn}$ and the horizontal momentum, which in horizontal frequency is $(a\cdot\xi)$ times the current density. This proves $U[a\cdot v]-M[a\cdot v]=P_+(a)-2\tau_a I_++E[a\cdot v]$. For the quadratic step use $V=(a\cdot\nabla-i\tau_a)F$. The Fourier factors on $L,B$ become $i(a\cdot(\xi\pm\kappa n)-\tau_a)$ respectively. The transformed derivative to pair is $\partial_h V-a_n\beta$. The cut curve term now has coefficient $(\nu_n\nu_a-a_n)q$ and the averaged jump value is $\nu_a q/2$, still giving zero imaginary part. In the regularization of §5 the extra horizontal derivative on $\partial_hF_\delta$ transfers to the Gaussian, and its ordinary far decay at fixed height is still $O(|y|^{-2})$. In the evanescent range the product of the conjugated first multiplier and the second is $(a\cdot(\xi-i\lambda n)-\tau_a)^2$. The true current jump is $2D_+(a)-2\tau_a P_+(a)$. Therefore (F11) follows first with $\alpha=\tau_a$ and then for every $\alpha$ from the linear and constant moments. This argument verifies existence of the indicated limits, also for all degree-two polynomials by polarization.

The three-packet example also preserves the full second moment tensor. Its off-diagonal entries vanish by rotational symmetry, the vertical entry is fixed by construction and the two equal horizontal entries are then fixed by the total power. Thus even this directional refinement leaves a first-moment transfer possible at the level of the moment constraints. Moreover $P_+(\omega_0)$ lacks the exact sign of the variable star weight $x\cdot\nu$ on the entire upper graph.

#### 6.2. A star-shaped quartic correction with unchanged positive bulk

An angular correction can retain the exact star-shaped wall coefficient in (F3). This avoids replacing $\omega$ by $\omega_0$ on facets whose radial normal component may be arbitrarily small. Write
\[
  a_j=e_j\times x,\quad R_j=a_j\cdot\nabla,\quad
  \gamma_j=a_j\cdot\nu,\quad a_j^\top=a_j-\gamma_j\nu,\qquad
  \lambda_r=\omega\cdot\nu,\quad
  D_r=\lambda_r\,\Im\big(\bar q(\omega-\lambda_r\nu)
                                     \cdot\nabla_{\partial O}q\big).
\]
Here $D_r$ denotes a surface density. For the same fixed supporting radius $S$ define
\[
 \mathcal Q_S=\mathcal Q+\frac1{2S}
       \sum_{j=1}^3 2\Im\big(\overline{R_j F}\nabla R_j F\big).
\]
The rotation operators commute with the Helmholtz equation. Thus the ordinary divergence on either side is exactly the same $\mathcal D\ge0$ as in (F3). On a local unit-direction plane mode with $t=\omega\cdot v$, one has
\[
   \mathcal Q_S=\left[-r(1-t)\Big(2-\frac rS(1+t)\Big)
                              -2(b_0-r)\right]v |F|^2 .
\]
In particular the first term at $r=S$ is $-S(1-t)^2$, which is $-S|v-\omega|^4/4$. This multiplies the original coefficient $-2S(1-t)$ by $(1-t)/2$. The identity uses $\sum_j(a_j\cdot v)^2=r^2(1-t^2)$, with the derivative of $a_j\cdot v$ contributing only real terms to $\overline{R_j F}\nabla R_j F$.

For a real smooth compactly supported weight $G_0$ away from the origin the exact balance is
\[
\begin{split}
 &\int_{\partial O}G_0 (x\cdot\nu)|q|^2\,dS
                 +\int G_0\mathcal D\,dx\\
 &=2\Re\int G_0[1+i(b_0-z)]\bar p\,d\beta
          -\int\nabla G_0\cdot\mathcal Q_S\,dx
          +S^{-1}\int_{\partial O}G_0 r^2D_r\,dS\\
 &\hspace{6mm}
          -S^{-1}\Im\int\left(G_0\Delta_{S^2}\bar p+
                \sum_j(a_j^\top\cdot\nabla G_0)\overline{R_jp}\right)\,d\beta .
\end{split}                                                        \tag{F12}
\]
Here $\Delta_{S^2}$ acts at fixed $r$. In particular
$\Delta_{S^2}\bar p=(2iz-r^2(1-\omega_3^2))\bar p$.
One may take $G_0=g(h)\rho(x)$ with the weight of §2, provided the rising transition starts at positive height. Indeed the stretched exponential decay removes all far terms at fixed geometry. For $G_0=g(h)$ alone one must **add**
\[
                S^{-1}\int_{\theta\cdot n>0}
                                  |\nabla_{S^2} A_\infty(\theta)|^2\,d\theta
\]
on the right. The rotation currents have a nonvanishing outward far flux. In this last version the bulk and cut integrals are limits with spherical truncation.

To prove the wall calculation, use $[R_j F]=\gamma_j q$ and
\[
 [\partial_\nu R_j F]=a_j^\top\cdot\nabla_{\partial O}q
                           -(\operatorname{div}_{\partial O}\nu)\gamma_j q .
\]
The coefficient derivative in the normal direction contributes zero since $(\partial_\nu a_j)\cdot\nu=0$. The quadratic part of the new jump is $S^{-1}\sum_j\gamma_j\Im(\bar q\,a_j^\top\cdot\nabla_{\partial O}q)=-S^{-1}r^2 D_r$. For its linear part use $R_j F|_-=-R_j p$ and integrate the derivative of $q$ by parts on the face. The surface divergence of $a_j^\top$ is $-(\operatorname{div}_{\partial O}\nu)\gamma_j$ by skew symmetry, canceling the curvature term. The tangential derivative acting on $\overline{R_jp}$ joins its normal derivative from the other linear term to give $R_j^2\bar p$. There is no seam boundary term because the two distinct tangent planes force the common gradient there to vanish. Summing gives the last integral in (F12) after moving the jump to the right. The sum of the three squares of the rotations is the spherical Laplacian.

This adjustment improves the directional zero while retaining exactly the positive bulk and wall factors. It still leaves an adverse tangential layer. At $r=S$ an upward mode with $t$ separated from one has a negative $n\cdot\mathcal Q_S$ of order $S\kappa |F|^2$. In addition the wall phase and the derivative of the localization weight in (F12) are genuine terms. No uniform bound for either by a small multiple of the left side follows here.

### 7. Removing strictly evanescent waves with the actual room estimate

There is an absolute estimate for the evanescent part away from the circle $|\xi|=1$, including with the distance weight of (T16). It uses the true pressure relation to the rooms. Let $R^{-2}\le\delta\le1/4$ and let $\chi_\delta(\xi)$ be zero for $|\xi|\le1+\delta$, one for $|\xi|\ge1+2\delta$, with a fixed smooth transition of Gevrey order two scaled to the intervening annulus. Denote the horizontal high-frequency part by
\[
               F_\delta^>=\chi_\delta(D_y)F,\qquad
               F_\delta^<=F-F_\delta^>.
\]
This $\delta$ is a frequency width. The outgoing wavenumber stays real. Let $b$ be any of $1$, $\rho$ of §2, the height weight
\[
     b_I(x)=\exp\big[-(1+\delta^2\operatorname{dist}(h,I)^2)^{.075}\big]
\]
for an interval $I$, or the product $\rho b_I$. Then
\[
 \begin{split}
  \|b F_\delta^>\|_\infty &\le C\delta^{-7/2}\|b w\|_\infty,\\
  \|b F_\delta^>\|_2+\|b\nabla F_\delta^>\|_2
                          &\le C\delta^{-7/2}\|b w\|_2 .
 \end{split}                                                       \tag{F13}
\]
Here and below $w$ is the zero-extended sum of the two true room fields. In particular the constants do not depend on a wall norm or the spatial extent of the sources.

All fixed cutoffs here can be built from the function $e^{-1/t}$ for $t>0$ continued by zero. Cauchy estimates on disks of radius $t/2$ and maximization of $t^{-j}e^{-c/t}$ give the derivative bound $C^{j+1}(j!)^2$. Integrate the normalized product of this function and its reflection about the midpoint of a unit interval to form a smooth step. Dilations, finite products and radial composition away from the origin preserve these bounds by the product rule and the analytic change of variable estimate used in §7.2.

For the proof the high-frequency potential is the convolution against $\beta$ of the inverse horizontal transform kernel of
\[
             -\chi_\delta(\xi)\frac{e^{-\lambda|h|}}{2\lambda}.
\]
With the ordinary convolution normalization this means integrating the symbol against $(2\pi)^{-2}e^{iy\cdot\xi}d\xi$. The formula follows by the same one-dimensional Green function as in §3. In the full spatial variable $X=(y,h)$ this kernel has the bound
\[
     |K_\delta(X)|\le C\delta^{-3/2}|X|^{-1}
                                  e^{-c\sqrt{\delta|X|}}.         \tag{F14}
\]
Indeed use a smooth dyadic decomposition on $|\xi|\asymp L$, $L=1,2,4,\ldots$, using differences of dilates of fixed order-two Gevrey cutoffs. On each relevant part, in scaled coordinates the outgoing $\lambda$ has a holomorphic choice on balls of radius $c\delta$ about real frequencies in the support, with $\Re\lambda\ge c'\sqrt\delta\,L$ and $|\lambda|^{-1}\le C\delta^{-1/2}/L$. This follows from $\lambda^2=|\xi|^2-1$ with bilinear continuation. The differentiated scaled symbol in order $j$ is therefore bounded by
\[
        C^{j+1}(j!)^2\delta^{-j-1/2}L^{-1}
                                      e^{-c\sqrt\delta\,L |h|}
\]
by the product rule and Cauchy estimates, since the transition is rescaled on the bounded first annuli only. Integration by parts $j$ times along the horizontal displacement, optimizing at a small multiple of $\sqrt{\delta L|y|}$ when large, gives the bound
\[
       C\delta^{-1/2}L
         \exp\big[-c\sqrt\delta\,L |h|-c\sqrt{\delta L|y|}\big]
\]
for each inverse transform. The exponential is at most $C\exp(-c'\sqrt{\delta L |X|})$. Summing the geometric scales by splitting at $L=(\delta|X|)^{-1}$ proves (F14). The estimates apply also to the absolute sum of the dyadic kernels. In particular no term supported at $X=0$ is lost, since this sum is locally integrable and gives the inverse transform in distributions.

Use unit cubes $Q_j$ centered at $j\in\mathbb Z^3$, and put $m_j=\|w\|_{L^2(B_5(j))}$. By (2)–(3) of review-proposal we have
\[
   |\beta|(Q_j)+\sup_{x\in Q_j}\int_{|x-x'|\le1}
                                  |x-x'|^{-1}d|\beta|(x')\le C m_j .
\]
Consequently the supremum of $|F_\delta^>|$ on each cube is bounded by discrete convolution of the $m_j$ with
\[
         C\delta^{-3/2}(1+|j|)^{-1}e^{-c\sqrt{\delta |j|}} .
\]
The same estimate works for the weighted quantities with altered constants. Indeed $|\nabla\log b|\le C$ almost everywhere, and
\[
         b(x)/b(x')\le C\exp\big[C(\delta|x-x'|)^{.15}\big]
\]
by the power difference inequality and $\delta\ge R^{-2}$. The kernel keeps a positive fraction of its exponential after this cost. Its discrete $\ell^1$ norm is at most $C\delta^{-7/2}$. Young's inequality in $\ell^\infty$ and $\ell^2$ gives the first line of (F13) and the bound on the squared sum of weighted cube suprema for the second line. At fixed geometry the potential is continuous, also directly since it equals the difference of $F$ and a smooth horizontal convolution.

For the gradient use $(\Delta+1)F_\delta^>=\beta_\delta^>$ with $\beta_\delta^>=\chi_\delta(D_y)\beta$. The complementary horizontal kernel of $1-\chi_\delta$ is bounded by $Ce^{-c\sqrt{\delta |y|}}$ by the same integrations on bounded frequencies. Thus the sequence of $b(j)|\beta_\delta^>|(Q_j)$ has $\ell^2$ norm at most $C\delta^{-2}\|b w\|_2$ by horizontal discrete convolution and the unit cube estimate. Testing the equation against $b^2\overline{F_\delta^>}$ and absorbing half the gradient square bounds the remainder by
\[
     C\|b F_\delta^>\|_2^2+
               C\sum_j b(j)|\beta_\delta^>|(Q_j)
                                 \sup_{Q_j}|b F_\delta^>|.
\]
This test is legitimate first with a spatial cutoff. The field is locally $H^1$ and continuous by the actual layer and the smooth complementary horizontal convolution, so smooth approximation on compact sets permits the measure pairing. Use cutoffs tending to one with bounded gradient and then Fatou. The two discrete estimates give (F13).

For example, let $E_j^{>}(h_0)$ for $j=0,1$ denote the evanescent terms of (F8) restricted by inserting $\chi_\delta^2$. For any regular cut these are respectively the planar current and normal stress of $F_\delta^>$ since it has no propagating spectrum there. Hence for $g'$ supported in $I$,
\[
 \int |g'(h_0)|\left(|E_0^{>}(h_0)|+|E_1^{>}(h_0)|\right)dh_0
       \le C\delta^{-7}\|g'\|_\infty\int b_I^2 |w|^2\,dx .         \tag{F15}
\]
This controls the high-frequency evanescent part in (F5) after layer averaging. The estimate does not apply to the third power of $\lambda$ in (F8) by the same argument, since that would require additional derivative control.

#### 7.1. The full spatial frequencies of a large response

One can place the entire remaining large field in a much narrower region of the three-dimensional frequency space. With $\zeta\in\mathbb R^3$, put
\[
  \Psi_\delta(\zeta)=\psi((|\zeta|-1)/\delta),\qquad
  F_{\rm band}=\Psi_\delta(D_x)F,\qquad F_{\rm off}=F-F_{\rm band},
\]
where $\psi$ is a fixed even smooth function of Gevrey order two, equal to one on $[-1,1]$ and zero outside $[-2,2]$. For every weight $b$ as above one has
\[
 \boxed{\quad
  \|b F_{\rm off}\|_\infty\le C\delta^{-1}\|b w\|_\infty,\qquad
  \|b F_{\rm off}\|_2+\|b\nabla F_{\rm off}\|_2
                          \le C\delta^{-2}\|b w\|_2 .
 \quad}                                                            \tag{F16}
\]
All three coordinates are in the physical units of the normalization, and the cutoff works even with $\delta=R^{-2}$.

Indeed the distributional equation gives $F_{\rm off}=K*\beta$ exactly because the multiplier vanishes in a neighborhood of the characteristic sphere. At $r=|x|>0$,
\[
       K(x)=\frac1{2\pi^2 r}\int_0^\infty
                \frac{s(1-\psi((s-1)/\delta))}{1-s^2}
                                               \sin(rs)\,ds .
\]
The integral is uniformly bounded. Above $s=2$ the leading term is $-1/s$ with absolutely integrable remainder. On $|s-1|\le1/2$ split $s/(1-s^2)$ as $-1/(2(s-1))-1/(2(s+1))$. Pairing the two sides of one in the first term leaves a bounded factor times
$\int_0^{1/2}(1-\psi(t/\delta))\sin(rt)\,dt/t$.
The primitives of $\sin u/u$ are bounded by splitting at one and integrating by parts thereafter. The cutoff has uniformly bounded variation. The other pieces are uniformly integrable. The same estimates with a finite upper frequency truncation above two give domination by $C/r$, proving the inverse transform in distributions.

Extend the sine integrand coefficient oddly to the real line. It is smooth near zero. The $L^1$ norm of its derivative of order $j\ge1$ is at most $C^{j+1}(j!)^2\delta^{-j}$. Near the removed pole integrate the derivative bound $C^{j+1}j!|s-1|^{-1-j}$ starting at distance $\delta$, and use the product rule on the cutoff transition of length $\delta$. At infinity the derivatives are integrable with the same factorial bound. Integrating by parts on the line and optimizing at $j$ comparable with $\sqrt{\delta r}$ when large gives
\[
                       |K(x)|\le C r^{-1}e^{-c\sqrt{\delta r}} .
\]
For the $L^2$ assertion repeat the cube proof of (F13). The potential kernel now has discrete norm $O(\delta^{-2})$. The complementary convolution kernel for $\Psi_\delta(D_x)$ is bounded by $C\delta e^{-c\sqrt{\delta r}}$, by integration by parts as above with the volume $O(\delta)$ of its support. Its discrete $\ell^1$ norm is also $O(\delta^{-2})$. Thus the same energy test proves the second inequality of (F16).

To gain one power for the supremum, use the single occupied radial interval of length at most four. In every ball of radius $D\ge1$, the total room volume is at most $C D^2$. If the center has radius at most $2D$, integrate the radial interval only through $3D$. Otherwise the angular aperture is at most $C D$ divided by the center radius, and all radial factors are comparable to that radius. The first inequality in (2) of review-proposal with a ball cutoff of size $2D$ now gives
\[
     b(x)|\beta|(B_D(x))
                   \le C D^2 e^{C(\delta D)^{.15}}\|b w\|_\infty .
\]
Use the Newton estimate for distances below one. Summing the potential over dyadic shells of radius $D\ge1$ costs at most $C\sum_D D e^{-c'\sqrt{\delta D}}\le C\delta^{-1}$ after absorbing the weight. This proves (F16). The same argument with (F14) improves the supremum bound in (F13) to $C\delta^{-5/2}\|b w\|_\infty$.

In particular take $\delta=R^{-2}$ and the support weight $b=\rho$. Up to constant factors $\rho$ is the exponential of minus the distance term of (T16). Each total on its own fluid is a room value or $p+F$ wherever nonzero. Thus (T16) gives the precise alternative
\[
 \max\big\{\,R^2\|\rho w\|_\infty,\,
                  \|\rho F_{\rm band}\|_\infty\,\big\}
                            \ \ge\ c\,\exp(c_* R^{.01}\log R) .      \tag{F17}
\]
In the second term the Fourier support is confined to
$\big||\zeta|-1\big|\le 2R^{-2}$. Both height signs and near-grazing directions are retained. The projection is an estimate on the original field. It does not replace that field in a wall equation.

#### 7.2. The incoming sector can be removed at every winning support

The tilted selection also controls the downward part of the large response outside a grazing strip. This step uses only a weighted bound on the rooms. It does not assume one on the full fluid prior to the conclusion. Keep $\delta=R^{-2}$ and put
\[
  \gamma=R^{-1/2},\qquad
  b_{\rm wide}(x)=\exp\left[-\left(1+
                 \frac{|x-x_*|^2}{4096^2 R^5}\right)^{.075}\right],
                 \qquad M=\|b_{\rm wide} w\|_\infty .
\]
Let $\chi_-(\zeta)$ be a smooth symbol supported on
$\{1/2\le|\zeta|\le2,\ n\cdot\zeta\le-\gamma\}$, equal to one on
$\{3/4\le|\zeta|\le5/4,\ n\cdot\zeta\le-2\gamma\}$. Use a product of fixed order-two Gevrey cutoffs, rescaling the height variable by $\gamma$. Set
\[
              F_\uparrow=(1-\chi_-(D_x))F_{\rm band}.
\]
Then
\[
 \begin{split}
 \operatorname{supp}\widehat F_\uparrow
 &\subset\{\big||\zeta|-1\big|\le 2R^{-2},\quad
                              n\cdot\zeta\ge-2R^{-1/2}\},\\
 \|\rho(F-F_\uparrow)\|_\infty&\le C R^8 M .
 \end{split}                                                     \tag{F18}
\]
Thus in (F17) one can use $R^8 M$ and $\|\rho F_\uparrow\|_\infty$ on the left with an adjusted constant on the right. In particular, if the room term cannot supply the required amplification at this slightly enlarged distance scale, there must be a large physical component in the upward or near-grazing part of the thin frequency band.

To prove (F18) first estimate $\chi_-(D_x)F$. Its convolution kernel against $\beta$ is given by the outgoing prescription
\[
  K_-(X)=-i(2\pi)^{-3}\int_0^\infty\int_{\mathbb R^3}
       e^{i(\zeta\cdot X+t(1-|\zeta|^2))}\chi_-(\zeta)\,d\zeta\,dt .
\]
This follows by inserting $e^{-\epsilon t}$, which gives the inverse multiplier $(1-|\zeta|^2+i\epsilon)^{-1}$, and passing to the outgoing limit, equivalently the kernel $-G$ of §1. The overall sign is immaterial for the estimates. For all $X$, $|K_-(X)|\le C\gamma^{-3}$ by convolution with $-G$ and the inverse cutoff bound $Ce^{-c\sqrt{\gamma|X|}}$ obtained by integration by parts. For $d'=|X|\ge1$ and $n\cdot X\ge-\gamma d'/8$ one has the stronger estimate
\[
                      |K_-(X)|\le C\gamma^{-4} e^{-c\gamma\sqrt{d'}} .
                                                                    \tag{F19}
\]
Indeed for $0\le t\le d'/8$ the phase derivative along $X/d'$ is at least $d'/2$ on the support. For $t\ge d'/8$ the derivative along $n$ is at least $2\gamma t-\gamma d'/8\ge\gamma t$. Use these coordinates in the frequency integral. On each slice one can change the differentiated coordinate to the phase divided by $\gamma^2(d'+t)$. The derivative of the new coordinate has modulus at least $c/\gamma$ and its second derivative is $O(\gamma^{-2})$. In the first case one can use the enclosing radius-two ball for the slice and in the second its intersection with the half-space $n\cdot\zeta\le-\gamma$. The inverse quadratic function thus extends around each real point of the new interval by a complex disk of fixed small radius with variation $O(\gamma)$, as follows directly by rescaling the original variable by $\gamma$. Its positive-order derivatives of order $j$ are bounded by $\gamma C^{j+1}j!$. The transformed cutoff times the Jacobian has derivative bounds $C^{j+1}(j!)^2$. To see this, in the order-$j$ Taylor coefficient of the composition each inverse increment contributes one factor $\gamma$, canceling the corresponding factor $\gamma^{-1}$ of the cutoff derivative. The sum of the numbers of ordered compositions of $j$ is at most $2^j$, and the remaining factorial from the cutoff is at most $j!$. The Jacobian has the same type of bound by Cauchy estimates. The transformed interval has length at most $C\gamma^{-2}$. Integrate by parts with order a small multiple of $\gamma\sqrt{d'+t}$ when large, using flat cutoff endpoints. This gives $C\gamma^{-2}e^{-c\gamma\sqrt{d'+t}}$ after frequency integration. Its integral in $t$ is bounded by (F19) after decreasing $c$, uniformly under the temporary damping.

For an observation $x$ set $u=|x-x_*|/R^2$, $D=256\gamma^{-1}R^2(1+u)$. For all sources $y'$ with $|y'-x|\le 2D$ one has $\rho(x)/b_{\rm wide}(y')\le C e^{-c u^{.15}}$ by the choice of 4096. On $|y'-x|\le D$ the absolute pressure is controlled by the room in the doubled ball by (2) of review-proposal. Use its volume bound $C D^2$ from §7.1. This part of the convolution, after multiplication by $\rho(x)$, costs at most
\[
           C\gamma^{-3}D^2 e^{-c u^{.15}}M\le C R^7 M .
\]

For $d'=|y'-x|\ge D$ the weight loss for room estimates in a ball of radius at most $d'$ about $y'$ is bounded by $C e^{C(d')^{.15}}$. Where $n\cdot(y'-x)\le\gamma d'/8$, use (F19). Indeed $\gamma\ge (d')^{-.2}$ and hence $\gamma\sqrt{d'}\ge(d')^{.3}$, which beats this loss and the polynomial costs of summing unit-ball pressure bounds on dyadic shells.

In the remaining region,
\[
                n\cdot(y'-x_*)\ge\gamma d'/16 .
\]
There is a ball of radius $c\gamma d'$ about $y'$ on which the score is strictly above the winning score. Its radii are larger than the required eligibility threshold since $P_*\ge 5c_0R$ and $P$ has norm $\sqrt{5/4}$. Use the proof of (T5) of [roots-tilted-power.md](roots-tilted-power.md) from the room identity (T6) on this ball. Specifically the angular lower bound $cR^{-.94}$ holds by ineligibility and the cutoff error $O(R^{-.98})$ is absorbed. The radial part is nonnegative by the one-interval bound. For $\lfloor(d')^{.20}\rfloor$ nested cutoffs the contraction factor for the norm is at most
\[
            C(d')^{.20}R^{.47}/(\gamma d')
                    \le C(d')^{-.412},
\]
using $d'\ge R^{5/2}$. The initial room norm multiplied by $\rho(x)$ costs at most $C(d')^{3/2}e^{C(d')^{.15}}M$. Use (2) with a final unit cutoff. The weighted unit-ball pressure is at most $C e^{-c(d')^{.20}\log d'}M$ in this region, also with fixed unit margins by reducing the geometric constants. Summation against the uniform kernel bound is harmless. This finishes the bound on $\rho\chi_-(D_x)F$.

Finally
\[
    F-F_\uparrow=F_{\rm off}+\chi_-(D_x)F-\chi_-(D_x)F_{\rm off}.
\]
The weighted sup norm of the first term costs $C R^2 M$ by (F16) since $\rho\le b_{\rm wide}$. The cutoff on the last term costs at most $C\gamma^{-3}$ in this norm by the inverse cutoff estimate and the ratio bound for $\rho$. This proves (F18) with room to spare. In particular the downward elimination used the signed outgoing prescription and the actual high-score ineligibility while the room bound remained the only field input. The retained upward and grazing sector includes the directions responsible for the adverse layer flux.

The lower bound for the filtered field can be taken at an actual witness. Write $A_R=\exp(c_*R^{.01}\log R)$. If $R^8M\le c_1 A_R$ with a sufficiently small numerical $c_1$, any point witnessing (T16) lies in the common fluid. Indeed a room value cannot reach the weighted threshold since $\rho\le b_{\rm wide}$. In the common fluid the total equals $p+F$, so (F18) and $|p|=1$ give $\rho(x)|F_\uparrow(x)|\ge c_2 A_R$ there. This use of $\rho$ only changes constants because $0\le (1+t^2)^{.075}-t^{.15}\le1$ for $t\ge0$.

If attention is restricted to $n\cdot(x-x_*)\ge-R^{3/2}/16$, the same bound for $\rho(x)|(F-F_\uparrow)(x)|$ holds with the original room norm $\|\rho w\|_\infty$. In this case split at $D=R^2$. The near-source weight ratio through $2D$ is bounded. In the far cone the same score gain holds because $R^{3/2}\le\gamma d'$. One now has $\gamma\sqrt{d'}\ge(d')^{.25}$ and the room contraction is at most $C(d')^{-.315}$. Both still suffice for the weight loss and shell sums.

### 8. A two-wall check in the grazing regime

There is a separate issue when the winning radial direction $e=\omega_0$ is almost tangent to the tilted plane. Put $\gamma=n\cdot e=p_0/|\nabla P|$. The support selection (T4) only gives $\gamma>0$. The lower bound (T10) was proved under the field growth assumption then contradicted. It cannot here be taken as unconditional.

Consider a local parallel-wall test in Cartesian geometry with upper normal $\nu$, $e\cdot\nu>0$, walls $\nu\cdot X=0,-a$ and length $a/(e\cdot\nu)\le W$ along the straight lines of direction $e$. For a reflected pair with unit directions $v_\pm=t\pm\lambda\nu$ and $t\perp\nu$, the double Dirichlet condition requires $\lambda a$ to be a positive integer times $\pi$. As $W\to\pi$ the integer is one, so
\[
                \lambda(e\cdot\nu)\ge\sqrt{1-1/R}.
\]
Consequently $|t|\le R^{-1/2}$ and $|v_\pm\mp e|\le C R^{-1/2}$. In this test, if $\gamma>C R^{-1/2}$ the incident member has negative height velocity. A single conversion from below by such a pair cannot explain the non-grazing case.

In contrast, for every $0<\gamma<R^{-1/2}$ take $\nu=e$, $a=W$ and
\[
 t= R^{-1/2}\frac{n-\gamma e}{\sqrt{1-\gamma^2}},
 \qquad \lambda=\sqrt{1-1/R},\qquad
 u(X)=M e^{it\cdot X}\sin(\lambda e\cdot X).
\]
This is an exact Helmholtz wave through the room and across the upper wall. The two real projections are independent for $M\ne0$. Its transverse energy fraction on the interval is $1/R$ and its height cosines are
\[
            \kappa_\pm=\sqrt{(1-\gamma^2)/R}\ \pm\lambda\gamma>0.
\]
Thus both plane waves travel toward increasing height, while reflection at the upper wall increases their height velocity. The upper pressure is $M\lambda e^{it\cdot X}$, with arbitrarily large modulus. The ratio of the local densities of $D_+$ and $P_+$ equals $n\cdot t=(\kappa_++\kappa_-)/2$. This directly checks the sign and the phase term in the second-moment balance.

The Cartesian strip has infinite faces and a free incoming amplitude. The test addresses only the local assertion that double zero trace, near-critical width and small transverse energy prohibit upward conversion. It supplies no bounded material, prescribed incident amplitude or Sommerfeld solution of the original problem. The non-grazing observation for a single reflected pair likewise gives no decomposition of a general physical field into such pairs.

### 9. Scope of the remaining gap

The distinction between pressure gain and field amplitude matters for (T16). Even without conversion, suppressing only upper source terms cannot by itself bound an exterior amplitude. In the stress test of §4 take $\theta=0$, place the lower transition of $\psi$ below the support of $g$ and choose a packet phase giving nonzero value at $x_*$. For instance choose a nonnegative smooth spectral bump and cancel the phase of its upward plane waves at $x_*$. In the entire tested region there is no source, and $U[f]=M[f]$ for all directional moments in (F11). Yet the amplitude at $x_*$ can be scaled arbitrarily. With $G_0=g\rho$ the exact volume identity there is
\[
                \int G_0\mathcal D=-\int\nabla G_0\cdot\mathcal Q_S .
\]
Thus the adverse flux can pay for the entire weighted bulk even with the quartic modification. This free-field test omits the material shadow. Imposing that shadow at all actual filled points is precisely extra information beyond this calculation.

For the actual graph source, the star-shaped wall weight and the linear pressure term are available together in (F3). The global version of that estimate has size controlled by $N$ from [review-proposal.md](review-proposal.md), (10)–(15). It has no sufficiently small bound in terms of $R$ alone. The tilted layer introduces a signed lower flux, and keeping both sides exactly still permits (F6) in the constant-momentum balance. In particular a proof that first drops the lower oblique channel and estimates only the downward field generated above the cut would discard a term that can supply positive momentum. The stronger estimate (F10) still contains the lower angular spread, the evanescent coupling and an actual wall phase derivative. The bounds (F13)–(F18) control the contributions away from the physical shell and from the strictly downward sector outside a grazing strip in terms of the true room amplitude. The unproved requirement is an estimate using the actual two-wall pressure and shadow to control that conversion, or a different way to bound the physical fields with the distance weight in (T16). Neither a scale-free exclusion nor a realization of (T16) follows from these balances.
