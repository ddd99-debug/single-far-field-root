# Unmodified (W5) and arbitrary smooth real velocity jets

HM author proof. The complete real test in mirror-full-real.md applies to the two specified modifications (F1) and (F14). Here we retain the entire original oscillatory (W5) and make **no** profile assumption on an actual real velocity. We prove a necessary vanishing of its entire jet around the rim, using the nonlocal real constraint and the true pressure. This complements the separate exclusion of many flat controls in mirror-wave-affine.md. It does not exclude all flat controls.

## 1. Claim and true traces

Use the notation of those two proofs for the coordinates $(\xi,s,\phi)$ with $s=\upsilon$ and the real-pair determinant $[X,Y]$. Take $s>0$. Write the **actual** wall $\xi=h(s,\phi)=-d(s,\phi)$, and put
$$
 u=\alpha s^{-1/3},\qquad b=40^{1/3},\qquad \kappa=2^{1/3},\qquad
 d_0(s)=\Im\{a_+(s)e^{(-1+ib)u}\},
$$
with the constants and amplitude of (A2). Thus $a_+(s)=s^2(A+O(s^{2/3}))$, $A>0$, and
$$
     d=d_0+O(s^{-N}e^{-\kappa u}).
     \tag{J1}
$$
The estimate holds on a fixed complex angular strip, with $d_0$ independent of angle. Indeed the very same disk $|\xi|\le s^2$ and holomorphic contraction of mirror-full-real.md §2 apply on the positive side using $S=\gamma s(1+O(s))$. The first substitution at $\xi=0$ gives $d_0$ plus the term of rate $\kappa$, and the remaining error is bounded by $s^{-N}e^{-2u}$. Fixed derivatives of $h$ there cost only powers of $s^{-1}$ times $e^{-u}$.

Use the actual $w=\sqrt r\,U$ of the original (W5), and set
$$
 Q(s,\phi)=w_\xi(h,s,\phi)(1+h_s^2+q_0 h_\phi^2),\qquad
 q_0=(c+h)^{-2}+(c+s)^{-2}.
$$
This is a nowhere-zero **real factor** times the physical pressure, using zero Dirichlet trace. It is the full area-weighted derivative for the Green side in the conjugated coordinates, up to the orientation sign. In particular no interpretation of $U$ at $(0,s)$ is needed when this point is inside the material.

Let $W$ be any complex Helmholtz field smooth locally in the own fluid up to the rim. Define real pairs
$$
 F(s,\phi)=w_W(s,0,\phi),\qquad T(s,\phi)=\partial_\upsilon w_W(s,0,\phi),
                    \qquad w_W=\sqrt r\,W.
$$
The reflected-wall condition $[W(MX),q_A(X)]=0$ gives
$$
               [F,Q]=d[T,Q]+O(d^2).                              \tag{J2}
$$
Both observations have polynomially bounded holomorphic extensions in $s$ through the sector $|\arg s|\le1.36$, uniformly for real angles, by mirror-full-real.md §5. They are smooth in the real variables up to the vertex.

**Claim.** Under (J2), $F$ has zero transverse jet to every order along the full rim. Consequently (10) on the unmodified (W5), with arbitrary real smooth $H$, forces $H$ flat on the full rim. In fact the true pressure has a first nonzero transverse coefficient analytic in angle, as proved below. A nonzero transverse coefficient of $H$ at some angle would then force a nonzero jet of $F$ by $w_W(s,h,\phi)=-\sqrt r H q_A$, since $h$ is flat and the product of a nonzero smooth function with a nonzero real analytic function on the circle cannot vanish identically. This conclusion also holds for any real projected affine cancellation by the outgoing mirror argument.


## 2. Actual slanted wedge and all angular orders

Choose $\theta=1.1$, $L(s)=s\tan\theta$. Use the wedge
$$
       0<s<R,\qquad h(s,\phi)<\xi<L(s).
$$
The derivative traces of the physical solution on its three sides are analytic in angle on a common strip, with bounded extensions including near zero. We record the justification since an extension into an artificial gap could lose this property.

Use the self-map argument of mirror-full-real.md §2 with $\phi'=\phi+\lambda\zeta$, $s'=s$, and shift $\big[h(s,\phi')-h(s,\phi)\big]\Psi$. Here $\zeta$ is one on a neighborhood of the entire small wedge, supported in the chart. On $s>0$ take
$$
      \Psi=\frac{L(s)-\xi}{L(s)-h(s,\phi)}\ \chi_0(\xi/s),
$$
with a smooth compactly supported cutoff equal to one on $[-1,\tan\theta+1]$. On $s<0$ take $\Psi=1$, with zero shift at $s=0$. The powers of $s^{-1}$ from any fixed number of derivatives are harmless by the angular strip estimates on both sides. On the wedge in variables
$$
     \xi=(1-\rho)h(s,\phi)+\rho L(s),\qquad 0\le\rho\le1,
$$
the map acts exactly by $\phi\mapsto\phi+\lambda$ at fixed $s,\rho$. The same $H^1$ argument for the true exterior solution applies. The pullbacks of its first derivatives are also analytic in the parameter in $L^2$ by the inverse derivative matrix. Thus the angular coefficients of $w$ and its two meridian and angular derivatives composed with these coordinates are exponentially small in absolute order in $L^2(s\,ds\,d\rho)$, since the Jacobian is comparable to $s$. This implies exponential smallness in unweighted $L^2$ with a smaller exponent. For example if the weighted norm is $\le C e^{-\tau m}$ split at $s=e^{-\tau m}$, use a uniform sup bound below and the weight above. The resulting functions of $(s,\rho,\phi)$ are smooth on the fixed closed rectangle, even where the parametrization collapses at $s=0$. Sobolev interpolation as in (F5) gives exponential bounds in every fixed $C^j$ norm. In particular the wall flux $Q$ and its fixed-order transverse derivatives have exponential Fourier bounds. Every nonzero real combination of its components has a finite nonzero transverse coefficient by the finite boundary order argument for $U$ in mirror-full-real.md §6.

Fix any real trigonometric polynomial $\Phi$. Write $e_m$ for the real orthonormal angular functions, with the index recording both order and sine/cosine type when necessary. Consider the test profile
$$
    g(s)=s^\mu e^{-p u},\qquad
    f_m(s)=g(s)(\Phi F)_m(s),\qquad \mu\in\mathbb R.
$$
For each $m$ and each component use the exact Goursat test $Y_m$ of mirror-full-real.md §3 with this $f_m$ and integration base point $R$, times $e_m(\phi)$. Its operator is exactly the angular projection of the full conjugated operator. Thus $Y_m e_m$ itself solves the full equation. We use the skew Green identity, taking the determinant of the test and the physical vector, equivalently subtracting the two cross-component identities.

The kernel $L_m$ of that construction and each fixed derivative cost at most $C_R(1+m)^C e^{C R(1+m)}$ on the required disks, enlarging the disk constants by fixed factors depending on $\theta$ since $|s+iL(s)|\le R/\cos\theta$. $R$ can be chosen small enough that the cost is absorbed by the angular exponential gains just proved, which are first obtained on a fixed larger rectangle.


For positive real $p$ each test is bounded with first derivatives at the tip. Indeed the holomorphic input decays faster than any power in the wedge near the tip, including the small negative arguments when $h<0$, and the kernel representation uses a bounded integral from the base point. Apply Green on a truncation and let its inner face tend to zero. The wall contribution for each order is exactly
$$
      \int_0^R\int e_m(\phi)
      [Y_m(s+i h,s-i h),Q(s,\phi)]\,d\phi\,ds ,
$$
since $w=0$ there. The outward covector is $(-1,h_s,h_\phi)$ in the coordinates $(\xi,s,\phi)$ and the two tangential derivatives of $w$ give the displayed factor in $Q$. The other two faces use the slanted ray and $s=R$.

We detail convergence when continuing the parameter. On the ray the integral in $Y_m$ can run from $R$ to $R+iL(R)$ and then down that ray. There $f_m$ decays with exponent $\Re(p e^{-i\theta/3})$, so the slanted face contribution and differentiated tests there are holomorphic locally where this is positive. On $s=R$ parametrize by $\rho$ as above. When the angular variable moves in a small fixed strip, the arguments $R\pm i\xi$ remain in a fixed compact portion of the input sector away from zero by (J1), and the paths for $Y_m$ can stay there. These face integrals can be summed in $m$ on compact parameter sets. In fact one may shift the angular contour by a fixed small imaginary amount with the decaying sign for each exponential in $e_m$, using the analytic physical traces just proved and the holomorphic kernel representation. Differentiation of the angular basis costs only polynomial factors.

On the wall the Taylor expansion of the test is
$$
 \begin{aligned}
 Y_m(s+i h,s-i h)
   &= f_m(s)-d\left(i f_m'(s)
           +2i\int_s^R L_{m,2}(s,s;t) f_m(t)\,dt\right)+E_m .
 \end{aligned}                                                     \tag{J3}
$$
For $p$ in compact subsets of $\Re p>-1-\eta_0$, where $0<\eta_0<\kappa-1$, the remainder on a fixed angular strip is bounded by
$$
      C_R(1+m)^C e^{C R(1+m)}
          s^{-N} e^{(1+\eta_0)u}\, |d|^2 .
$$
Indeed the segment from zero to $h$ is exponentially short, and Cauchy estimates on complex disks of radius comparable to $s^2$ about $s$ cost powers of $s^{-1}$. On those disks the power $\alpha z^{-1/3}$ differs from $u$ by $O(s^{2/3})$. The kernel integral can first use the real interval down to $s$, then the same small disks. This proves the bound also with complex angular shift in $h$, without any such shift of the unknown $F$ used in the coefficients $f_m$. Consequently the remainders multiplied by $Q$ and integrated against $e_m$ can be summed as before, and the sum is holomorphic through $p_*=-1+ib$. Replacing $d$ by $d_0$ in (J3) costs a further holomorphic error since $\eta_0<\kappa-1$.

These comparisons justify summing the Green rows for positive $p$ and continuing the resulting integrals. Pointwise convergence of the tests as full angular fields without pairing against the actual traces is not asserted.


## 3. The pole of the actual side term

The zeroth term of (J3) after angular integration is $g\int\Phi [F,Q]$. Use (J2) and (J1) there. The $g'[F,Q]$ part from $f_m'$ has an extra $d$ and gives another holomorphic error. Thus the following integral, defined for $\Re p>-1$, $\Re(p e^{-i\theta/3})>0$, has a holomorphic continuation to a neighborhood of $p_*$:
$$
 \begin{aligned}
 I(p)=\int_0^R d_0(s)\ \bigg(
     &g(s)\int\Phi\Lambda(s,\phi)\,d\phi \\
     &-2i\sum_m\left[\int_s^R L_{m,2}(s,s;t)g(t)(\Phi F)_m(t)\,dt,\ Q_m(s)\right]
                                      \bigg)ds,\\
 &\Lambda=[T,Q]-i[F',Q].
 \end{aligned}                                                     \tag{J4}
$$
Here $\Re(p_*e^{-i\theta/3})=b\sin(\theta/3)-\cos(\theta/3)>0$. The right side after Green is the other two faces and the errors estimated above, holomorphic in the larger intersection with $\Re p>-1-\eta_0$. The left side converges locally uniformly in the stated smaller intersection by the exponential decay in $d_0$ and the estimates above. These connected half-plane intersections contain positive real $p$, so analytic uniqueness applies.

Assume
$$
        F=s^l(f+O(s)),\qquad Q=s^j(q+O(s)),
$$
with nonzero leading real vectors as coefficient functions (not necessarily nonzero at every angle). Use $p=p_*+\eta$, $0<\eta<.1$. Inside the parentheses of (J4) the second term, divided by $g(s)$, is
$$
 -\frac{3i}{2p\alpha}\,s^{l+j+4/3}
       \int\Phi [f,\mathcal P_0^{\rm ang}q]\,d\phi
       +O(s^{l+j+4/3+1/3}).                                     \tag{J5}
$$
To verify it, for any fixed real $b_0$ one has uniformly along this approach
$$
 \int_s^R t^{b_0}e^{-p\alpha t^{-1/3}}dt
   =-\frac{3}{p\alpha}s^{b_0+4/3}e^{-pu}
                   (1+O(s^{1/3})).
$$
Substitute $\alpha t^{-1/3}$ and integrate by parts once. The integral of the differentiated power has the bound for the leading term times $O(1/u)$ by splitting the interval at $u/2$ and using $\Re p\le-.9$. The same absolute bound for the leading order holds with the absolute value inside the integral. Thus replacing $(\Phi F)_m(t)$ by $t^l(\Phi f)_m$, $Q_m(s)$ by $s^j q_m$, and $L_{m,2}(s,s;t)$ by $-\mathcal P_m(0,0)/4$ costs at most the indicated error. Indeed $F$ has smooth uniform Taylor bounds, the kernel replacement costs $O((s+t)(1+m)^C e^{CR(1+m)})$, and $Q$ and its fixed derivatives supply the exponential angular gain. Summation yields (J5) by the real orthonormal expansion. If corresponding components of $F$ and $Q$ have different orders the same estimate applies to each cross product at its own sum of orders.


The elementary consequence of holomorphy needed below is as follows. If the parentheses of (J4) divided by $g(s)$ have leading term
$$
              s^\beta(C(p)+o(1)),\qquad C(p_*)\ne0,
$$
with uniform remainder along this approach, continuous coefficient, and the exponent and nonzero leading coefficient valid for the choice $\mu=-10/3-\beta$, then (J4) is impossible. In fact $s^{\mu+2+\beta}=s^{-4/3}$, so the substitution $u=\alpha s^{-1/3}$ and (J1) give
$$
                  \lim_{\eta\downarrow0}\eta I(p_*+\eta)
                       =\frac{3A}{2i\alpha}C(p_*)\ne0 .
$$
The other oscillation has frequency $-2b$ and contributes zero. Uniform little-oh errors contribute zero by splitting at fixed large $u$. This contradicts holomorphy. All explicit leading coefficients in (J4)–(J5) are independent of $\mu$.

## 4. Exclusion of a finite $F$ jet

If any coefficient of the smooth complex function $\Lambda$ of order below $l+j+4/3$ is nonzero, choose the least such order and a real trigonometric polynomial $\Phi$ detecting its integral. This gives the forbidden integer leading exponent in (J4). Otherwise (J5) is the first possible term, and $l+j+4/3$ is noninteger. Testing all such $\Phi$ at this exponent forces
$$
                   [f,\mathcal P_0^{\rm ang}q]=0 .
$$
But $[f,q]=0$ from (J2). On a nonempty open interval both $f$ and $q$ are nonzero since $q$ is analytic. There $[q,q_{\phi\phi}]=0$. Analyticity gives this on the whole circle. Thus $[q,q_\phi]$ is constant and evenness of the actual (W5) pressure gives zero for that constant. As before $q$ lies on one real line everywhere.

Rotate the pair to write
$$
 Q_1=s^j(q_1+O(s)),\qquad Q_2=s^n(q_2+O(s)),\qquad n>j,
$$
with both coefficients analytic and nonzero as functions. Since $[F,Q]$ is flat, the first component $F_1$ has order $l$ with coefficient $f_1\not\equiv0$, and $F_2$ has order $l+n-j$ with coefficient $f_2$ satisfying $f_2 q_1=f_1 q_2$. This follows first on intervals where $q_1\ne0$ by division of the Taylor series there, then everywhere by smoothness and density. In particular
$$
             [F',Q]=(j-n)s^{l+n-1}f_1 q_2+O(s^{l+n}).
$$
The coefficient is nonzero somewhere. The angular correction in (J4) now has order at least $l+n+4/3$ by the componentwise version of (J5). Yet $\Lambda$ has a nonzero coefficient by order $l+n-1$, because its imaginary part is $-[F',Q]$ and its other bracket is real. Again choose the least such order and a detecting $\Phi$. This gives the forbidden Abel limit. Thus $F$ is flat as claimed.

With $F$ flat the same reasoning applied at any fixed order in (J4) also forces $[T,Q]$ flat. This last condition alone gives no contradiction when $T$ has a jet formally parallel to the pressure. The alternative of fully flat reflected data is not eliminated by integer coefficients. For the flat profiles of (A1), mirror-wave-affine.md uses the separate negative-side rows and the second exponential rate.

