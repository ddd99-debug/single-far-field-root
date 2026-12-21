# A real buried oscillation and its transverse datum for the actual intersection field

## RC1. Physical preparation and the claimed accuracy

Use the **initial finite members** of RA2 with the stronger comparison in MV2, before any reentrant restoration. In particular the true incoming plane is $e^{iz_{\rm phys}}$, the auxiliary intersection is $D=A\cap MA$, and the field $Y=Y_D$ in this chapter is the actual outgoing total for that plane. We move the buried wall and its mirror only. We do not retune the initial room spectrum or assert exact reentrant jets after this perturbation. All estimates below are for the true change of the field, with zero change of incident part.

Use the physical length variables of NS1,
$$
    u=(\rho-b-x_{\rm phys})/\sqrt2,\quad
    v=(\rho-b+x_{\rm phys})/\sqrt2,\quad
    \sigma=b\theta,\qquad
    r=-v>0,\quad u=f(r,\sigma)=B(-r,\sigma)
$$
on the buried graph, with fluid on the side $u>f$. Write $\widetilde Y=\sqrt{\rho/b}\,Y$ and identify its two real components in the fixed orthogonal coordinates given by a constant phase. Choose this phase so that $G_1>0$ on the entire circle, where $G$ is the corresponding leading pair from NS1. This choice is available on these particular members: the real linear normalization of F3, U2, FA2 gives the positive first component close to one after that normalization. Its first linear functional divided by its Euclidean length, with sign adjusted for the coordinate convention, gives the stated real projection. Use the orientation-preserving second projection. This changes no physical field. One can moreover use any such fixed phase on a selected arc if the controls are supported there.

Set $\eta=a^{D_0}$ with a fixed $D_0>1$ and $x=r/\eta$ in this chapter. On an enlargement of $1<x<2$ put
$$
 p=(p_1,p_2)=\partial_u\widetilde Y|_{u=f},\qquad
 \mu=p_2/p_1,\qquad \mu_0=G_2/G_1.
$$
All coefficients in the effective datum below use the **actual** $p$. In fixed scaled derivatives $\partial_x,\partial_\sigma$ we have
$$
 \begin{split}
 p&=rG-\tfrac1{12}r^3\mathcal L G+O(r^4),
               \qquad \mathcal L=1+1/(4b^2)+\partial_\sigma^2,\\
 \mu&=\mu_0+r^2\mu_2+O(r^3),\qquad
      \mu_2=-\tfrac1{12}\left(\mu_0''+2G_1'\mu_0'/G_1\right).
                                                               \tag{RC.1}
 \end{split}
$$
Indeed the volume comparison of MV2 holds on the larger vertex chart, and (RA.3)–(RA.5) give the physical field comparison there in energy up to $O(a^\infty)$. Ordinary homogeneous estimates on $c\eta$ balls at this wall, missing the other boundaries and the interface, give the comparison through any fixed order, losing only powers of $1/\eta$. The logarithm-free polynomial of NS2 has leading term $-Guv$, next particular term $(\mathcal L G)uv(u^2+v^2)/12$, with the side-correcting fourth cosine having no derivative on the straight ray. Its derivative displaced to the cubic graph adds only higher orders. This gives (RC.1), and in particular $p_1\ge c\eta$ on the working annulus. The comparison also bounds all the fixed field derivatives needed in its enlarged wall chart.

Let
$$
 g^{ij}=\operatorname{diag}(1,b^2/\rho^2),\quad
 v^i=g^{ij}f_j,\quad
 H=1+g^{ij} f_i f_j,\quad C=g^{ij}f_{ij},
 \qquad \rho=b+(u-r)/\sqrt2
$$
with the coefficients evaluated at the wall and indices in $(r,\sigma)$. Here $v^i$ denotes a tangential vector. Use ordinary coordinate gradient and divergence in $(r,\sigma)$.

Take a smooth real symmetric tensor with compact annular support
$$
              T=\begin{pmatrix} X(x,\sigma)&rU(x,\sigma)\\
                                  rU(x,\sigma)&D_1(x,\sigma)
                   \end{pmatrix},\quad 1<x<2.                   \tag{RC.2}
$$
Take $X,D_1$ nonnegative with smooth compactly supported square roots, and $U$ supported in a compact subset of their joint positivity region. Either diagonal entry may be identically zero when $U=0$. For $J$ symmetry use even diagonal root profiles and odd $U$. The entries and their square roots for the diagonal construction may be taken fixed in the scaled variables. A finite sum of squares on the diagonal is also allowed as explained below. Write
$$
       q=\eta^2 t,\qquad  \eta^{2B_0}\le t\le\eta^{B_0}.
$$

In addition allow the ordinary buried height
$$
            h_0=t L(x,\sigma)+q P(x,\sigma)
$$
with arbitrary fixed smooth real profiles compactly supported on $1<x<2$, even when $J$ symmetry is imposed. Either may be zero. No radial moments are required.

**Theorem RC.** For any prescribed finite error power $N>0$ and any prescribed finite order of small graph cost, choose a sufficiently large fixed $A_0$ and then $B_0$ sufficiently large. There are real smooth graph changes supported on this annulus with its mirror for which the following holds. In the original exterior of $D$ let $W$ be the outgoing solution of the homogeneous physical equation with **zero incident part** and with its weighted real pair of Dirichlet data on the two buried patches given by reflection of
$$
                \widetilde W|_I
                    = -h_0p + q\left(0,\frac1{H p_1}
                                  \operatorname{div}(p_1^2 T\nabla\mu)
                       \right),                                 \tag{RC.3}
$$
and zero elsewhere. Use the same orthogonal coordinates as above; the outgoing condition is imposed on the reconstructed complex field. There is a pullback of the changed physical exterior, identity off a pair of wall charts of transverse size $O(\eta)$ at distance $\ge c\eta$ from the exposed faces and the rim, such that
$$
          Y_{\rm new}^{\rm pull}-Y=W+W_{\rm loc}+E,\qquad
             \|E\|_{\mathcal X}=o(t\eta^N).                     \tag{RC.4}
$$
The norm is (RA.4) on the original finite member, allowing the displayed nonhomogeneous fields in the corresponding energy decomposition. The term $W_{\rm loc}$ is supported inside these same charts. In particular **off the charts** the physical difference from the single-response calculation (RC.3) has this error, including on $E$ of RA and across the exposed interface. The exponent $N$ can first be increased to absorb any prescribed finite losses from interior extraction on protected polynomial scales. We give the proof to retain the full transverse smallness after the genuine radiation inverse.

On the annulus the second entry of the **carrier term** in (RC.3), before adding $-h_0p$, is
$$
 \begin{split}
 t\eta^3 x G_1 \bigg[&
        (3+x\partial_x)(2\mu_2 X+\mu_0' U)
          +G_1^{-2}\partial_\sigma(G_1^2 D_1\mu_0')\bigg]
                                 +O(t\eta^4).                   \tag{RC.5}
 \end{split}
$$
This follows by (RC.1), $H=1+O(r^4)$ and the two coordinate derivatives of the divergence. In particular the sign of the differential term in (RC.3) is positive. The $O(t\eta^4)$ in (RC.5) is a lower-order part of the input and is **not** counted as the arbitrarily small error in (RC.4).

## RC2. Shape expansion with a uniform physical remainder

Use (RA.4)–(RA.5) on the initial rooms in the mirror-even space with the true outgoing sphere operator. The local energy on the enlarged chart is controlled uniformly by $\mathcal X$ since it lies in $V_{3a/4}$. The MV2 preparation also gives the corresponding bound on its shrinking exposed collar. Extend a graph change $h$ vertically by moving $u$ by $h(r,\sigma)\chi((u-f)/\eta)$ and reflecting. Here $\chi$ is one near zero and supported in a sufficiently short fixed interval. Write
$$
          d(h)=C(\|\nabla h\|_\infty+\eta^{-1}\|h\|_\infty).
$$
The chart change in first-order norm is bounded by $d(h)$; it misses the exposed faces and rim. There is no spectral retuning. The form perturbation from $\mathcal X$ to its dual is $O(d(h))$ by this local energy bound and supported off the sphere. The inverse and total solution on the reference truncation are analytic with uniform bounds in this norm for small complex perturbations by (RA.5) and the initial comparison there. All local conjugations are by a fixed smooth positive weight.

Use a sum $h=F+h_{\rm av}+h_0$, with $F$ the oscillation and $h_{\rm av}$ a mean correction. Retain the linear terms in all three and the pure quadratic coefficient of $F$ in the material solution. For $d_0=d(h_{\rm av})+d(h_0)$ Cauchy's estimate bounds the remainder in $\mathcal X$ by
$$
                C\{d(F)^3+d(F)d_0+d_0^2\}.                      \tag{RC.6}
$$
The Eulerian coefficients are the corresponding variations at fixed physical points. Their differences from the material coefficients consist of transport terms supported only on the chart extensions. For instance the second coefficient for $F$ differs by first transport of its first Eulerian response and half the second derivative of the initial field on the chart vector twice. This follows by the chain rule on the smooth wall patches, with ordinary smooth estimates for each fixed scale. Off these charts the coefficients are identical. Differentiating on interior tests gives homogeneous equations in the original fluid and zero incident part. These statements also apply to the weighted solutions with the weight evaluated at the actual physical point.

Write $V_1,V_2$ for the weighted Eulerian **coefficients** of the parameter and its square for $F$. On the buried wall,
$$
          V_1=-F p,\qquad
          V_2=-F\partial_u V_1-\tfrac12 F^2\partial_u^2\widetilde Y .
$$
The other linear terms have boundary values $-(h_{\rm av}+h_0)p$. The operator for the weighted fields is
$$
      \partial_u^2+\partial_r^2+1+(4\rho^2)^{-1}
                                         +(b^2/\rho^2)\partial_\sigma^2 .
$$
Its increasing inward conormal for the graph in $dr\,d\sigma$ measure is $\mathcal N=H\partial_u-v^i\partial_i$ with the last derivatives on the trace. Differentiating the zero trace twice and using the equation gives $H\partial_u^2\widetilde Y=C p+2v^i\partial_i p$. Therefore
$$
 H V_2=F\mathcal N(Fp)+F(v\cdot\nabla F)p-\tfrac12 C F^2p ,     \tag{RC.7}
$$
where $\mathcal N(Fp)$ is the actual conormal of the solution with sign opposite to $V_1$. Terms with $F^2 v\cdot\nabla p$ cancel. No free-field derivative relation has been imposed on the physical solution.

## RC3. Oscillatory extensions and actual inverse estimates

Take $\lambda b$ an integer nearest $b\eta^{-A_0}$, so $\lambda\asymp\eta^{-A_0}$. Use the covectors
$$
        \xi=(1,0),(0,1),(1,1),(1,-1)
$$
on $(r,\sigma)$ and, if needed, positive integer multiples of them, with no repetitions up to sign. Define
$$
 \ell(\xi)=\sqrt{H g^{ij}\xi_i\xi_j-(v\cdot\xi)^2},\qquad
 F=2\sqrt{q\lambda}\sum_j A_j(r/\eta,\sigma)
                      \cos(\lambda\xi_j\cdot(r,\sigma)).         \tag{RC.8}
$$
Choose the real smooth amplitudes with uniformly bounded fixed scaled derivatives on a compact subinterval of $(1,2)$ so that
$$
                    \sum_j A_j^2\ell_{\xi\xi}(\xi_j)=T.          \tag{RC.9}
$$
Indeed the Hessian in the covector has kernel the covector direction and is positive in the transverse direction. The two coordinate Hessians give independent diagonal entries. The other two Hessians have opposite nonzero mixed entries $h_\pm$ by their Euclidean limits. Take a small square bump positive throughout the support of $U$ and compactly supported where both diagonal entries are positive. Divide it by $|h_\pm|$ in the respective mixed weights and add $rU/(2h_\pm)$. The combined mixed entry is exactly $rU$ and the remaining diagonal entries are still positive where changed for small $\eta$. Fill them by the two coordinate waves. Smooth roots follow from strict margins on supports of adjustments and the given smooth roots elsewhere. For multiple diagonal squares one uses integer multiples of the coordinate covectors and rescales by their fixed Hessian factors, distributing the adjustment by a common smooth factor where the sum is positive. When $U=0$ only diagonal waves are needed. For reflection use symmetric cutoffs and the specified even roots, interchanging the two mixed carriers. 

We give the local series for the conormal of a boundary input $e^{i\lambda\xi\cdot(r,\sigma)}d$. Put $y=u-f$ and $z=\lambda y$. Use the extension
$$
 e^{i\lambda\xi\cdot(r,\sigma)}e^{-\beta z}
       \sum_{j=0}^J\lambda^{-j} U_j(z,r,\sigma),\qquad
                   \beta=(\ell(\xi)-i v\cdot\xi)/H .
$$
The leading normal polynomial after removing the tangential exponential is $H\partial_z^2-2i(v\cdot\xi)\partial_z-g^{ij}\xi_i\xi_j$. Conjugation by the decay gives $H\partial_z^2-2\ell(\xi)\partial_z$. Set $U_0=d$ and invert this last operator successively on polynomials, with value zero at zero for each correction. This is invertible by descending coefficients. The sources are polynomials by Taylor expansion of the normal coefficients at $y=0$ and differentiation of the decay. At frequency loss $j$ at most $j$ extra derivatives fall on the tangential amplitude. The conormal after removing the exponential is therefore
$$
   \sum_{j=0}^J\lambda^{1-j}N_j(\xi)d,\qquad
   N_0=-\ell,\quad
   N_1=i\ell_{\xi_i}\partial_i+\text{order zero},\quad
   N_2=\tfrac12\ell_{\xi_i\xi_k}\partial_i\partial_k
                                            +\text{lower orders}. \tag{RC.10}
$$
For the principal symbols substitute an additional tangential exponential of fixed covector $\zeta$ into $d$ and compare the highest degree in $\zeta$ with the construction for $\xi+\zeta/\lambda$ on a constant amplitude. Uniqueness of the polynomial recursion gives the Taylor coefficients of $-\ell(\xi+\zeta/\lambda)$ at these orders.

Cut off at a small fixed multiple of $\eta$ in $y$, remaining wholly in the stated charts. For amplitudes bounded in scaled derivatives by $C_j\eta^{-M}$, the resulting volume error through fixed derivative order $k$ is at most
$$
          C_{J,k}\lambda^{1-J+k}\eta^{-M-J-2-k}
$$
plus an exponentially small cutoff term with a fixed polynomial factor. Indeed the uncancelled terms start at $\lambda^{1-J}$, with at most $J+2$ tangential derivatives and an extra $k$ for the norm. Polynomial factors in $z$ multiplying the exponential are bounded by a constant times a smaller exponential, including in the Taylor remainders. This proves the bound also for the actual smooth metric, with coefficient derivatives bounded in the initial collars. Taking $A_0>1$ it can be made $O(\eta^{K})$ for any preassigned fixed $K$, by increasing $J$. The use of $d$ here includes the actual coordinate derivatives $p$ of (RC.1), for which the required finite bounds hold by MV2.

Reflect, remove the weight and extend by zero, keeping the exact boundary trace. The residual has the same smallness in $\mathcal X'$ because tests have uniformly bounded local energy on these patches. Thus the true solution differs in $\mathcal X$ by $O(\eta^{K})$ by (RA.5). Its conormal error through any prescribed finite number of derivatives on the enlarged annular patch has the same arbitrarily high fixed accuracy after increasing $K$ first. For this, use the zero boundary value of the error and the residual estimate just given on ordinary balls of radius comparable to $\eta$, wholly away from the other walls. Local scaled elliptic estimates cost fixed powers of $1/\eta$ only. This proves that replacing the local calculation by the radiating solution creates no hidden large-mode term. In particular the first oscillatory response itself can be subtracted as a field supported on the buried charts, up to the indicated arbitrary accuracy.

## RC4. Separation of the effective boundary value

Insert (RC.10) in (RC.7). Terms in products with nonzero covector have a phase from the finite set $\pm \xi_j\pm\xi_k$. Apply RC3 once more to their boundary values (after division by $H$), using these nonzero covectors and their product amplitudes. These amplitudes and every fixed scaled derivative have a fixed polynomial cost, since the powers for $j\ge3$ are decreasing after the scaled derivative losses. Thus the corresponding fields too can be localized to the buried patches up to arbitrary prescribed accuracy in $\mathcal X$. In using the first conormal expansion in these products, choose its accuracy large enough for multiplication by $F$ in one boundary derivative and for a simple boundary lift. One may first retain its finite series and estimate the difference in one differentiated boundary norm, and then extend the explicit terms. There is no need to extend the difference by another asymptotic series.

Terms with zero covector come only from the two opposite phases of the same carrier. In $F\mathcal N(Fp)$ they have factors
$$
            q\lambda^{2-j} A_l
                 \big[N_j(\xi_l)+N_j(-\xi_l)\big](A_l p).
$$
At $j=0$ these are scalar multiples of the pair. At $j=1$ the first derivatives cancel between the two phases. At $j=2$ the principal tensor after taking out $q$ is (RC.9). The differential expression at that order is $\operatorname{div}(T\nabla\,\cdot\,)$ plus a scalar multiplier. Here is the verification of the first-order part. Apply the bilinear Green identity to two local extensions with opposite phases and arbitrary fixed smooth amplitudes in an interior graph patch. The residual can be made smaller than any prescribed power of $1/\lambda$ for a fixed patch. Comparing the coefficient at each power gives that $N_j(\xi)$ and $N_j(-\xi)$ are formal transposes for $dr\,d\sigma$. This local identity holds for every smooth amplitude and so also at the scaled profiles used here. The sum sandwiched by the amplitudes is formally symmetric. Subtracting its divergence form with the same principal tensor leaves order at most one, and a formally symmetric scalar operator of order at most one is a multiplication. The coefficients in the opposite-phase sum are real by conjugation of the local equations. This argument is purely local and does not claim that the outgoing map is real.

Include the scalar contributions of the last two terms of (RC.7), and write the net multiplier through $j=2$ after taking out $q$ as $\mathcal C$. Equivalently take the zero-phase terms of (RC.7) with (RC.10) through $j=2$, applied to the scalar input $p=1$, and divide by $q$. The retained nonoscillatory quadratic **boundary value** is
$$
                   \frac{q}{H}
                      \{\mathcal C p+\operatorname{div}(T\nabla p)\}.
$$
The multiplier has cost $O(\lambda^2)$ in any fixed scaled derivatives for $A_0>2$. All the terms $j\ge3$ omitted **at zero phase** have boundary size at most $C q\lambda^{-1}\eta^{-2}$ in any prescribed fixed scaled derivative order. Indeed their terms cost $C q\lambda^{2-j}\eta^{1-j}$ by the tangential count and the $O(\eta)$ bounds on $p$ in those derivatives, with ratio $\lambda^{-1}\eta^{-1}$ at each further power. This estimate does not rely on any vanishing moment.

Choose the real mean graph change
$$
                  h_{\rm av}=
                  \frac{q}{H}\left[
                      \mathcal C+\frac{\operatorname{div}(T\nabla p_1)}{p_1}
                                    \right].                     \tag{RC.11}
$$
It is smooth with the required support, since $p_1\ge c\eta$ there. Adding its linear boundary value cancels the full first component, while the other component left by the differential term is precisely
$$
 \frac{q}{H}
 \big\{\operatorname{div}(T\nabla p_2)-
                 \mu\operatorname{div}(T\nabla p_1)\big\}
           =\frac{q}{H p_1}\operatorname{div}(p_1^2T\nabla\mu).
$$
This proves (RC.3) including the ordinary linear addition from $h_0$.


## RC5. Powers, admissibility and scope

A boundary value of size $e$ in scaled first derivatives, supported on the annulus, lifts on a chart of thickness comparable to $\eta$ with $H^1$ norm $O(e)$: the two transverse variables give volume $O(\eta^2)$, and the derivative costs at most $\eta^{-1}$. Its form residual is $O(e)$ in $\mathcal X'$ by the local energy control. Thus its true outgoing extension has $\mathcal X$ norm at most $Ce$ by (RA.5). This applies in particular to the omitted zero-phase terms with $e=C q\lambda^{-1}\eta^{-2}=O(t\eta^{A_0})$. All other local expansion errors can be made smaller than $\eta^{2B_0+N+1}$ after their fixed polynomial losses, as $J$ and the subsequent extension orders can be chosen after $A_0,B_0,N$. The lower end of the allowed $t$ range then suffices.

For instance fix $A_0>N+10$. The chart costs satisfy
$$
       d(F)\le C\sqrt t\,\eta^{1-3A_0/2},\qquad
       d_0\le C t\,\eta^{1-2A_0}.
$$
For the second bound use (RC.11) and the height $h_0$, with $A_0>2$. In (RC.6) the ratios to $t$ are consequently bounded by a constant times
$$
  \sqrt t\,\eta^{3-9A_0/2}
       +\sqrt t\,\eta^{2-7A_0/2}
       +t\eta^{2-4A_0}.
$$
Choosing $B_0> 12A_0+4N+20$ makes these $o(\eta^N)$. Increasing $B_0$ further allows any preassigned power of smallness of the graph in any preassigned finite order $k$: the carrier has cost at most $C_k\sqrt t\,\eta^{1-A_0(k+1/2)}$ in that order, and the mean and ordinary heights at most $C_k t(\eta^{2-2A_0-k}+\eta^{-k})$. The choice can be made uniform on the stated interval in $t$. In particular the two boundary charts remain embedded and strictly ordered, with a small displacement compared to $\eta$, unchanged near the seam. The support is disjoint from all internal passages. The reference material and individual exterior topology are preserved by the local graph diffeomorphisms, and the positive nonsymmetric volume lower bound persists.

Gather the localized oscillatory extensions and the chart transport terms of RC2 into $W_{\rm loc}$, expressed in the original unweighted variables. The remaining Eulerian solution is the real physical response (RC.3), plus the errors estimated above, and the material remainder satisfies (RC.6). This proves (RC.4). In particular on any part of the exposed observation region at a polynomial distance from these supports and from the physical walls, fixed derivatives of the error can be estimated by the interior equation and the same power allowances using the protected local energy norm. No interface is added at $\Sigma$. The term (RC.3) is an effective boundary response in the perturbation calculation, not an imposed physical source on the new material. Only the real heights (RC.8), (RC.11) and $h_0$ are implemented.
