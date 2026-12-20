# Does the full complex far field of one prescribed unit plane determine every legal three-dimensional Dirichlet obstacle?

## Pressure and tail checks for the directed estimate

Author-side countercheck only. The object is §§1–4 of [directed-tail.md](directed-tail.md), including their use of [directed.md](directed.md) and [tilted-integrated.md](tilted-integrated.md), denoted by D. I have not checked the §5 closure here. The checked tail file had SHA-256 88514655abdb4a374afa666a7c8d394ae0f8018b3d36b7f9423e8ab693c449a2.

I found no counterexample to (318), (321) or the passage through (323) under the stated extra hypothesis (304). There are two places where the precise choices matter. In (321) the quotient in (314) should use a larger cutoff equal to one on whole intervals meeting the support of the test. In §3 the tail of a product of two fields can be kept at the stronger exponential size before introducing the chart errors involving $S^{-1}$. Details follow.

### 1. Scope and large radius

Keep the actual pair of distinct smooth positive common-center radial graphs of D with the same complex far field for the sole incident $p$, the physical volume equation and all outgoing modes. Use $R,S,P,e$ and $Y=(y,z)$ of the directed notes. In particular the translated longitudinal coordinate points in direction $e$ and generally differs from the incident axis. Write $d=|Y|$ and
\[
 \gamma=R^{-.10},\quad L=R^{.64},\quad D_0=R^{.70},\quad
 \delta=R^{-.14},\quad T=R^{.31},\quad \ell=5T .
\]
The extra premise $P(e)\ge\gamma$ matters. D(26) involved a contradiction assumption that need not hold for an actual matched pair.

I rechecked the use of $N\lesssim S^3$ in discarding polynomial factors of $R$ times $S^{-1}$. On the final backward boxes in D §5.3 write $s$ for the box radius. D(10), (12) and the discarded bounds there leave an absolute sum at least $cN$. For $s\ge C_2S$ all contributing intervals lie in $r\ge C_2S/4$ and the caps fit a fixed enlargement of the backward cap of radius $C/\sqrt R$. Use a common smooth angular cutoff to this enlargement. An eligible center there would have score at least $r/2>P_*$ by increasing $C_2$. The disk argument in D(22) bounds the mass on each slice by $C R^{.94}$ times the physical angular energy of the angularly cut off field. Its additional cutoff derivative is at most $C\sqrt R/r$. Integration with the $r$ weight of $N$ gives $O(R^{-.06}N)$ for the large boxes' squared masses by D(14) and $S\gtrsim R$. D(14), (15) and (18) make their absolute sum $o(N)$. For $s<C_2S$, the radial segments of (18) lie inside $r<C_2S$, so their weighted volume sum is $O(S^3)$ by bounded overlap. The direct estimate (15) leaves $cN\le C S^{3/2}\sqrt N$. This does not use an upper bound on the new norm $H$. D §10 gives $H\le C(1+N)$, while D(42) gives $\log H\ge cR^{.01}\log R$. Thus $R^B S^{-1}=O(S^{-1/2})$ for each fixed $B$.

### 2. Tails of the actual room and conormal

Use $h,\Phi,V,\mathcal W$ of the tail draft and let $E(d)=(d/R^2)^{.15}$. The pointwise envelope on $w$ is $H e^{E(d)}$. It gives a unit-ball envelope $C H e^{C E(d)}$ for its $H^1$ norm and the local variation of $\beta$ by a slightly larger cutoff, the zero-trace equation and D(2).

For $P(Y)\le\gamma d/2$ and $z>0$,
\[
     \gamma z-2|y|\le P(Y)\le \gamma(z+|y|)/2,\qquad
                          z\le 5|y|/\gamma .
\]
Thus $h\ge c d/L$. For $z\le0$ this is direct. On this side with $d\ge c_1D_0$, $\sqrt V\le \exp(-c(d/L)^{1/4})$. The two needed comparisons are
\[
  (d/L)^{1/4}\ge c R^{.015},\qquad
  (d/L)^{1/4}/E(d)=d^{.10} R^{.14}.
\]
They permit any fixed polynomial in $1+d$ and any fixed multiple of $E(d)$ in the growth exponent, leaving decay for summation over unit covers.

For $P(Y)>\gamma d/2$ and $d\ge c_1D_0$ the gain above $P_*$ at $x_*+Y$ is at least $\gamma d/2$. D(22) uses the initial envelope only before the repeated cutoffs. Hence the amplitude $H$ is charged once. With $D=\gamma d\ge c_1R^{.60}$ and $n=\lfloor d^{.16}\rfloor$ the norm factor per step is at most
\[
    C R^{.57}d^{-.84}\le C_{c_1}d^{-.84+.57/.70}
                           = C_{c_1}d^{-9/350}.
\]
At $d\asymp D_0$ this is $O(R^{-.018})$. The factor after all cutoffs is bounded by $\exp(-c d^{.16}\log d)$, absorbing all fixed polynomial losses and $e^{C E(d)}$. Here $V\le1$ suffices. No factor involving $S$ appears in a unit cover centered at the translated point.

In $d\le C_1D_0$, $h>c_2 R^{.06}$ gives $\sqrt V\le e^{-cR^{.015}}$ directly. For $h<-c_2R^{.06}$ the first case is impossible, and $z>c_2R^{.70}$ so the preceding high-side argument applies. Unit covers can be centered on the portion of a shell in question. The local weight is uniformly comparable on each such ball by (317), and the gain in the high-side case is available at its center. Combining the estimates proves
\[
 \begin{split}
  &\|(1+d)^B e^{C_0 E(d)}\sqrt V(|w|+|\nabla w|)\|_{L^2(\mathcal W^c)}
       +\int_{\mathcal W^c}(1+d)^B e^{C_0 E(d)}\sqrt V\,d|\beta|\\
  &\hspace{35mm}\le C_{B,C_0}e^{-cR^{.015}}H
 \end{split}                                                       \tag{A}
\]
for fixed nonnegative $B,C_0$. The estimate persists on replacing the window constants by fixed smaller positive numbers. In particular (318) does not yet require a chart displacement error. Inside $\mathcal W$ the volume is polynomial in $R$ and $E(d)=o(1)$, hence $M\le R^C H$. This pays for multiplicative chart errors of size $O(R^C/S)M^2$ in §4 of the draft.

### 3. Projected amplitudes and products

One has $V_z>0$, $V/V_z=4L\sqrt{1+h^2}/\Phi(h)$. The worst power in the window is $.64+(5/4)\cdot .06=.715$ at its negative end. The difference bounds of (317) follow from $|\nabla h|\le C/(\gamma L)$ and the global $1/4$-Hölder estimate for $\Phi$. The additional logarithms of $\Phi$ and $\sqrt{1+h^2}$ have differences bounded by $C\operatorname{arsinh}(C|h-h'|)$, hence by $C|h-h'|^{1/4}$. This applies also to reciprocal weights.

For $D_z=-i\partial_z$ the partial Fourier kernel of the outgoing fundamental solution on the band is $i e^{is|z-z'|}/(2s)$ with derivative jump $-1$. The operator $(s-D_z)/i$ leaves precisely $e^{is(z'-z)}$ below the source and zero above, with no first-derivative delta. This gives (309) after smoothing. In (319) the commutator error is at most
\[
       C\gamma^{-1}\left(\int |x|\,|k_\delta(x)|
                    e^{C(|x|/(\gamma L))^{1/4}}\,dx\right)\|a\|_{V_z}^2
                              = O(R^{-.04})\|a\|_{V_z}^2,
\]
since $s-1$ has size $\delta^2$ on a band of radius $O(\delta)$, with uniform Gevrey-2 profile. This is absorbed in the positive derivative term. The bottom boundary vanishes by decay of $\sup_y V$ and transverse unitarity there at fixed geometry. The group bound in (320) costs $\exp(C T\delta/(\gamma L))=\exp(O(R^{-.37}))$, and factoring one transverse derivative out of $s-1$ costs $O(\delta)$. The comparison to the scalar phase requires the derivative of the input because $T\delta^2=R^{.03}$ itself grows.

For the pointwise estimate on $b$, the rescaled factor $e^{-i\ell(s-1)}$ on the band has derivative bounds $C^{n+1}n!(1+T\delta^2)^n$ before the Gevrey cutoff. Use a complex radius $c/(1+T\delta^2)$ in the rescaled variable for the analytic root. The imaginary part of the phase is then bounded. The transverse decay scale is $O(R^{.17})$. This and the vertical support $O(T)$ give the stated $C R^C H e^{C E(d)}$ bounds with the derivative on the convolution kernel.

For $\int_{\mathcal W^c} V\bar f b$, apply (A) before weakening the error convention. Outside the half-window convolve the weighted charge using (317) and subadditivity of $E$. The decay is preserved up to polynomial factors of $R$. Inside the half-window the unweighted variation is $\le R^C H$. To arrive at $\mathcal W^c$ one needs displacement $\gtrsim\min(D_0,\gamma L R^{.06})\asymp R^{.60}$, larger than the vertical scale, so the remaining transverse tail is harmless. The same reasoning uses weighted $L^1$ to weighted $L^2$ for the convolved measure. For $Jv$ the chart is a smooth change of variables with small displacement. Points outside a fixed shrunk window still lie outside a further shrunk one after the chart change, the weights are comparable, and $J$ is vertically compact. Thus these tail products have size $O(R^C e^{-cR^{.015}}H^2)$, legitimately within $\mathfrak e^2 H^2$. Merely knowing an unspecified $O(S^{-1})H$ error for one factor would not justify squaring that error in the product.

### 4. Independent check of the pressure comparison

Let $I_y=(t_a,t_b)$ be the single occupied interval of the ray in the chart at $y$, with the empty case understood. The width is at most four. Use the cutoff $\psi$ of the preceding note for $v=\psi\widetilde w$, $\widetilde w=w\circ\Theta$. Take a second smooth cutoff $\eta=1$ through $3D_0$, zero beyond $4D_0$, with $|\nabla\eta|\le C/D_0$. In the pressure quotient below use
\[
                   H_1=\eta\sqrt{V(Y)}\,\widetilde w .
\]
All intervals meeting $\operatorname{supp}\psi$ lie wholly in $\{\eta=1\}$. This makes the endpoint comparison unambiguous even when $\psi$ is small. Use $\sqrt V v$ separately for the diagonal test. Weights evaluated at $\Theta(Y)$ and at $Y$ are uniformly comparable with relative error $O(R^C/S)$ on the chart.

#### 4.1. Deficit and vertical gain

The exact chart metric satisfies
\[
 g_{zz}=1,\quad g_{iz}=0,\quad
 g_{ij}=(1+z/S)^2\left(\delta_{ij}
                   +\frac{y_i y_j}{S^2-|y|^2}\right).
\]
In particular the volume factor differs from one by $O(D_0/S)$. The physical angular gradient is uniformly comparable to the chart $y$ gradient. For either of the two weighted cutoff fields $F_1=H_1,\sqrt V v$, D(13) applied with the corresponding multiplier gives
\[
  \|\nabla_y F_1\|_2^2+\int Q_y(F_1)\,dy\le C M^2/R,\qquad
  \|F_1\|_2+\|\partial_z F_1\|_2\le CM,
 \quad
  Q_y(g)=\int_{I_y} (|g'|^2-\lambda_0|g|^2)\,dz .                  \tag{B}
\]
Indeed the gradients of the multiplier cost squared order $(\gamma L)^{-2}+D_0^{-2}\le C R^{-1}$. D(13) first gives the deficit of $(S+z)F_1$. Integrating the derivative cross term gives $\int|\partial_z((S+z)F_1)|^2=\int(S+z)^2|\partial_z F_1|^2$. Replacing the remaining volume weight by one costs $O(D_0/S)$ times an $O(M^2)$ energy bound. Here one must bound the absolute radial energy plus mass before using the error in the weight since the deficit density need not have a sign. The rough energy bound follows either directly from D(13) or from the globally weighted equation for $w$.

On each contributing interval $Q_y^{1/2}$ is a seminorm on $H^1_0(I_y)$ by the radial Dirichlet inequality. Write $V_b=V(y,t_b)$. For either $g=\widetilde w$ on intervals meeting the support of $\psi$, or $g=v$, one has
\[
  \sqrt{V_b}\, Q_y(g)^{1/2}\le
       Q_y(\sqrt V g)^{1/2}+ C L^{-1}\|\sqrt V g\|_{H^1(I_y)} .
\]
Indeed the factor $\sqrt{V_b/V}-1$ and its derivative on the interval are $O(L^{-1})$. Squaring after this inequality costs $O(L^{-2})=O(R^{-1.28})$, as required in (B). A direct absolute variation estimate on the squared energy would cost order $L^{-1}=R^{-.64}$ and would be insufficient. Subtracting the multiplier derivative in (B) gives the corresponding $V$-weighted bound for $\nabla_y\widetilde w$ on retained intervals and for $\nabla_y v$.

The weak transverse derivatives of $v$ vanish almost everywhere off the intervals by zero trace. For $g=v$ or $g=\nabla_y v$, use comparability of $V$ over the $J$ shifts, vertical $L^1$ to $L^2$ convolution and the four-unit support at each $y$. This gives $\|Jg\|_V\le C T^{-1/2}\|g\|_V$ and the first line of (321).

#### 4.2. Weighted dual estimate

For the bilinear transpose take a test $g$ with $\|g\|_{1/V}\le1$ and put $G=(JC_\delta)^\top g$. Let $D$ denote the convolution of $\|g(y,\cdot)/\sqrt{V(y,\cdot)}\|_{2,z}$ with a large fixed multiple of $\delta^2(1+\delta^2|y|^2)^{-3}$. Then $\|D\|_2+\|D\|_\infty\le C$, $|\nabla D|\le C\delta D$. The estimates used here are
\[
     |G|+\delta^{-1}|\nabla_y G|+T|(\partial_z-i)G|
                 \le C T^{-1/2}\sqrt V\,D(y).                       \tag{C}
\]
The positive carrier is fixed by
$e^{-iz}J^\top g=\int T^{-1}\kappa((u-z)/T)e^{-iu}g(y,u)\,du$.
Hence the differentiated envelope gains $T^{-1}$. Vertical Cauchy gives $T^{-1/2}$ and the transverse Gevrey bound absorbs (317) before replacement by the positive polynomial kernel. Absorbing the weight after the polynomial replacement could lose this domination.

By (A) outside the chart and the displacement bound inside it,
\[
  \int G\,d\beta
       =\int (\psi G)\circ\Theta^{-1}\,d\beta +O(\mathfrak e H),      \tag{D}
\]
where the composite is extended by zero off the chart. Indeed throughout the physical support of the change, $|G(\Theta(Y))-G(Y)|$ is at most $C R^C/S$ by (C), and the variation in a ball of radius $O(D_0)$ is at most $R^C H$. A point in the omitted region near $|Y|=D_0$ is still outside the half-window, up to changes of fixed constants.

Put $a=\|H_1(y,\cdot)\|_2$, $e_1=Q_y(H_1)^{1/2}$, $\tau=R^{-1/4}$ and use
\[
    F(y,z)=\frac{c_W\int_{-\infty}^z|H_1(y,t)|\,dt}{a+\tau MD(y)},
                    \qquad l=1-F(y,\infty).
\]
Assume $g\ne0$, $M>0$. The denominator has a positive lower bound at fixed geometry on the compact chart. D(16) and direct differentiation give the following more explicit versions of (314):
\[
 \begin{split}
 |F|+|l|+\|F_z\|_{2,z}&\le C,\qquad
 a|l|\le C(e_1+\tau MD),\\
 D\big(|\nabla_y F|+|\nabla_y l|\big)
   &\le C\left(\frac{\|\nabla_y H_1\|_{2,z}}{\tau M}
                                         +|\nabla D|\right).
 \end{split}                                                        \tag{E}
\]
The last right side has $L^2_y$ norm $\le C(R^{-1/2}/\tau+\delta)$. It is essential that this is a single bound uniform in $z$ on each ray, because the interval location changes with $y$. The estimates also give $H^1$ admissibility of the products with $\psi G$ and of their moduli at fixed geometry. The radial traces of $F$ are $0$ and $1-l$ on contributing intervals.

The missing upper trace against $\psi G l$ costs at most
\[
  CT^{-1/2}M\left(\tau+R^{-1/2}
                    +R^{-1/2}(\delta+D_0^{-1}+R^{-1/2}/\tau)\right). \tag{F}
\]
Here one must go back to the signed derivative pairing behind D(2). For nonnegative $\varphi$ the sum over real components of
$\int(|w_i|\varphi-\nabla|w_i|\cdot\nabla\varphi)$
majorizes the variation pairing. Put absolute values separately on the radial part and the transverse part of each dot product in the chart, after using $g_{iz}=0$. The terms with a radial derivative of $\varphi=|\psi G l|$ or with no derivative have, after taking out $C T^{-1/2}$, the bound
\[
                C\int D(y)(a+e_1)|l|\,dy
                         \le C M(\tau+R^{-1/2}),
\]
since $\|\sqrt V\,\partial_z\widetilde w\|_{2,I_y}\le C(a+e_1)$ on the retained rays. For the transverse terms (C), (E) give
\[
 \|V^{-1/2}\nabla_y(\psi G l)\|_{2,\rm occupied}
          \le C T^{-1/2}(\delta+D_0^{-1}+R^{-1/2}/\tau).
\]
This is paired only with $\sqrt V\,\nabla_y\widetilde w$, whose norm costs $C R^{-1/2}M$. This proves (F). Replacing the dot product by a product of full gradient moduli earlier would lose precisely the factor needed to absorb $\delta=R^{-.14}$.

#### 4.3. Radial coefficient and removal of the transverse cutoff

Test the room equation against $(\psi G F)\circ\Theta^{-1}$. The transverse energy term has the same bound as the transverse part of (F). The radial integrand after replacing the volume factor by one is
\[
          \partial_z\widetilde w\,\partial_z(\psi G F)
                                  -\widetilde w\,\psi G F .
\]
The Jacobian error is at most $C(D_0/S)T^{-1/2}M$ using (C), (E) and Cauchy first in the interval. There is no differentiation of the Jacobian. By (C), on the full contributing interval $\psi G$ and $\psi(y,t_b)G(y,t_b)e^{i(z-t_b)}$ differ in value and first radial derivative by at most
$C T^{-1/2}\sqrt{V_b}D (T^{-1}+D_0^{-1})$. This costs at most $C T^{-1/2}M(T^{-1}+D_0^{-1})$ in the pairing.

Keep $F$ fixed and replace $\widetilde w$ by its first sine on lengths $h_1\ge\pi/2$, with radial $H^1$ cost $C Q_y(\widetilde w)^{1/2}$ by D(16). Short intervals cost the same for the whole field. For a sine $A\sin(\pi(z-t_a)/h_1)$ integration by parts against $e^{iz}F$ gives the upper derivative $-(\pi/h_1)A e^{it_b}(1-l)$ plus the term with $\pi^2/h_1^2-1$. Its $l$ term is controlled by (E), and the latter term costs $C(Q_y(\widetilde w)^{1/2}+R^{-1}\|\widetilde w\|_2)$ by D(16). At $h_1=\pi$,
\[
        -A e^{it_b}=-\frac{2i}{\pi}
                 \int_{t_a}^{t_b} e^{iz} A\sin(z-t_a)\,dz ,
\]
since $\int_0^\pi e^{it}\sin t\,dt=i\pi/2$. Rescaling to a fixed unit interval gives uniform Lipschitz dependence in $h_1\in[\pi/2,4]$ for both coefficients after factoring out $e^{it_a}$. The error is again bounded by the preceding radial estimate because $W-\pi=O(1/R)$. Restore $\psi G$ inside the final integral at the same carrier error as before. Integrating with $D(y)\sqrt{V_b}$ and (B), (D), (F) proves
\[
   \left|\int G\,d\beta+\frac{2i}{\pi}\int G v\,dy\,dz\right|
                      \le C T^{-1/2}R^{-1/4}M+\mathfrak e H.
\]
Since $f_0=-(2i/\pi)Jv$ this gives (321) with $C_\delta f_0$ in the second line. The normalized transverse kernel has weighted first moment $O(\delta^{-1})$. The segment derivative estimate with (317) gives an additional cost $C T^{-1/2}\delta^{-1}R^{-1/2}M$, acceptable since $.14-.50=-.36<-.25$.

For (322) the same dual majorant with $\delta$ replaced by the annular scale $\lambda\le C$ has its first derivatives bounded by $C T^{-1/2}\sqrt V D$. D(2) then suffices directly in the chart, as the test and its derivative are integrated over vertical intervals of length at most four. Above scale one, using D(2) globally and weighted Young costs $C(1+\lambda)M$ because $\|\sqrt V\nabla w\|_2\le CM$ by the weighted zero-trace equation. No estimate of a wall slope is needed.

### 5. Diagonal conclusion through (323)

The ordered operator in (311) has $L^2(V)$ norm $O(T)$ by the weighted group bound, the vertical shift and integration in $t-z$. Therefore (321) gives replacement cost at most $C R^{-.25}M^2+C\mathfrak e H(M+\mathfrak e H)$, absorbing fixed polynomials in the error convention. On $f_0$ the group comparison (320) costs $C T\delta R^{-1/2}M^2=O(R^{-.33})M^2$. Each remaining ray is supported in an interval of length $\le4+2T<\ell$. Freezing $V$ there costs $O(T/L)M^2$ by comparability and the first line of (321). The ordered scalar real part on that ray equals
\[
  \tfrac12 V_b\left|\int e^{iz} f_0(y,z)\,dz\right|^2
                    =\frac{2}{\pi^2} V_b\left|\int e^{iz}v(y,z)\,dz\right|^2 .
\]
The coefficient at length $\pi$ above gives a fixed positive multiple of the squared weighted mass by (B) and D(16), with a vanishing relative error. By (A), chart comparability and $M\le R^C H$, this mass is $M^2+O(\mathfrak e H(M+\mathfrak e H))$. Finally (319) contributes $\tfrac14 A_1^2$, and Young absorption gives (323). This check does not supply a bound on the true exterior amplification or establish (304).
