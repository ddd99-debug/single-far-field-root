# A wave equation across three real and imaginary rays of the true pressure problem

HM author theorem. The target is a geometric exclusion at the **exposed** side. The radial displacement on that side may be any smooth flat function, including changes of sign with arbitrary frequency. The other side need only admit a narrow sector of holomorphy, with no calibrated rate or prescribed leading profile. The argument works by comparing two solutions on a real diamond in the characteristic variables of the actual three-dimensional equation. Separate proofs of the analytic large-order estimates are in diamond-weight.md.

## 1. Statement

Use the parabolic coordinates and the circular transverse intersection of rim-moments.md at arbitrary $k>0$. On a whole collar of the circle assume the lower own wall is $\xi=h(t,\phi)$, $t=\upsilon$, own fluid $\xi>h$, the mirror interchanges $\xi,t$, and the exterior plane is visible as in that file. Assume $h$ is smooth and flat at $t=0$. We use the following hypotheses.

* On $t<0$ the graph $h(-s,\phi)$ is holomorphic for small $0<|s|$, $|\arg s|<\delta$, $|\Im\phi|<\delta$, uniformly flatter than any power there. Any positive $\delta$ suffices.
* On $t>0$ suppose
$$
 -h(t,\phi)=\sum_{\ell=1}^b H_\ell(t)D_\ell(t,\phi).
 \tag{D1}
$$
The $H_\ell$ are arbitrary real smooth flat functions, the vector $H$ not identically zero as a germ. The $D_\ell$ are real analytic through zero and periodic in $\phi$, and $D_\ell^0=D_\ell(0,\cdot)$ are independent. The finite set is of arbitrary size and is a requirement only on this representation of the **actual graph**. No field or matching space is truncated.

Consider smooth real germs on the lower mixed wedge satisfying the true equation, Dirichlet data on the buried ($t<0$) face and Neumann data on the visible plane. Require also that the fields vanish on the exposed ($t>0$) face in the following sense. Inside the sector the reflected face $t=h(\xi,\phi)$, $\xi>0$, has zero trace. 
This is the actual condition supplied by $Ta=\beta$: the glued field is smooth up to the own rim, it vanishes on $\Sigma$ and the real exterior experiment is mirror even. We use no extension through a hidden component. The two real quadratures of that experiment are independent by continuation from $E$ and the prescribed plane. If the apparatus is $J$ symmetric both are $J$ even.

Write
$$
 P=2k^2 c^2+2c^{-2}(\partial_\phi^2+1/4),\qquad c=\sqrt a.
$$
A level is called exceptional here if $P$ has a kernel, equivalently $k^2a^2+1/4$ is a positive integer square.

**Theorem.** For two independent real germs of common reflection parity, the following are necessary.
1. Their leading angular functions are proportional.
2. One can choose a basis of their span with unequal leading degrees, and the level must be exceptional.
3. At an exceptional level their two leading angular functions must be proportional to one function $A\in\ker P$. Moreover, some nonzero $D$ in the span of the $D_\ell^0$ must satisfy $\int D A^2=0$.

Consequently **every such $J$-symmetric body fails the first pressure equation at every nonexceptional level**. For a single amplitude in (D1) with $D_1^0$ of one weak sign the conclusion holds at **all levels**. In both conclusions one may omit the $J$ assumption if every real member of the leading span has a zero somewhere on the circle. In this version at the exceptional level take the same sign hypothesis, or more generally require exclusion of condition 3 for every nonzero real $A\in\ker P$.

This applies to a single finite real material and every completion retaining the collar, exposure and the indicated symmetries. No bound on the input or choice of the positive chamber is needed. In particular this gives a new way to design or test both-sided nonanalytic collars after all formal zeros have been made compatible. A concrete choice with genuine chamber resonances is given at the end. Neither opposite sign of the phases nor an estimate for the relative size of two different unknown fields is assumed.

## 2. The actual smooth wave on the diamond

Use $w=\sqrt r\,U$ and in this section $z=-t+i\xi,\ b'=-t-i\xi$ (the prime is a label). After even reflection across the mirror the real sector has $0<\arg z<3\pi/2$ at the tip. There are smooth Taylor estimates on it, also on a slightly enlarged sector about these angles, with uniform angular analyticity in $\phi$. Use critical.md §2 on each mixed sector, which requires only the narrow strip at the buried face. In detail one straightens the perturbed angle in logarithmic radius, shifts that variable and $\phi$ in the mixed variational form away from its outer truncation, obtains energy strip estimates by small-radius coercivity and then uses analytic angular evolution over a short transverse angle. For the Taylor polynomial bound in $\phi$, after straightening, each Fourier coefficient on the real closed sector is $O(e^{-\tau|n|})$ by the strip estimate. Its derivatives to order $2j$ in radius are uniformly bounded for every fixed $j$ by smoothness and the flat chart. Interpolation on radial intervals, or one-sided finite differences of step $e^{-\tau|n|/(2j)}$ with $2j$ points, bounds the $j$-th derivative at zero by $C_j e^{-\tau|n|/2}$. Use finitely many interior angles to recover the Cartesian coefficients. The analytic two constants estimate then propagates the remainders to the enlarged angles as in critical.md.

The characteristic construction of turn-transfer.md §1 gives a solution in the product of this enlarged $z$ sector and its conjugate $b'$ sector. Here both sectors are slightly wider than $3\pi/2$ and strictly narrower than $2\pi$. Convexity is unnecessary for this step. The closed-form integral defining the two characteristic data runs on radii, or on real-slice paths in the simply connected sector, and the Goursat double integral from these data uses two straight radial segments only. One can equivalently construct on overlapping sectors of width less than $\pi$ and identify their characteristic data on common rays. All Taylor estimates on closed smaller sectors with fixed derivative losses and the uniform angular strip persist.

In this product $w$ respects the interchange of $\xi,t$ wherever used below. Indeed interchange sends $(z,b')$ to $(-i b',i z)$, taking argument $\theta$ in the $b'$ sector to $3\pi/2+\theta$ in the $z$ sector and conversely. The product is invariant on choosing the same enlargement at both ends. The identity follows by analytic uniqueness from the real overlap and even reflection.

Use $V(v)=k^2(c+v)^2+(c+v)^{-2}(\partial_\phi^2+1/4)$, so $2V(0)=P$. With $\xi=i X$ and real $X,t$ on a small diamond $|X|+|t|\le r_0$, both $z,b'$ are real with either sign. Use arguments $0,\pi$ for $z$ and $0,-\pi$ for $b'$. The product solutions are smooth across the two real characteristic axes. Indeed the two independent holomorphic data have the same Taylor expansions to all orders at the two arguments of their respective axes. Restriction of their double-integral formula to signed real segments then gives a smooth solution, with each fixed derivative summable by the angular strip estimates. Thus $v(t,X)=w(iX,t)$ satisfies
$$
  (\partial_t^2+V(t))v=(\partial_X^2-V(iX))v .
 \tag{D2}
$$
Its two real characteristic-axis extensions here are mathematical continuations, with no change in physical fluid. With
$$
 f(t)=w(0,t),\quad t>0,\qquad g(r)=w(0,-r),\quad r>0 ,
$$
the axis values $v(t,0)$ are $f(t)$ or $g(-t)$ according to the sign of $t$. Crucially $v(0,\pm r)=f(\pm i r)$ by interchange and the continuation of the **positive** profile in $|\arg t|<\pi/2+\delta_1$. The notation $r$ now denotes a small positive parameter, not physical distance to the axis.

## 3. A trace identity with every angular order

For each angular Fourier order use the scalar value of $V$. For an analytic one-variable potential $q$ set
$$
 S_q u(x)=u(x)+\int_{-x}^x K_q(x,y)u(y)\,dy,\qquad
 (\partial_x^2-\partial_y^2)K_q=q(y)K_q,
$$
$$
  K_q(x,x)=\tfrac12\int_0^x q(v)\,dv,\qquad K_q(x,-x)=0.
$$
Double integration in $(x+y)/2,(x-y)/2$ yields the analytic kernel on a small bidisk. The successive terms have the two ordered factorials as in turn-transfer.md. Two integrations by parts give $\partial_x^2 S_q=S_q(\partial_x^2+q)$ with $S_q$ fixing the value and derivative at zero. The inverse is the operator of rim-wave.md §2 with potential $q$. For instance the composition commutes with $\partial_x^2$ and fixes Cauchy data, so fixes each exponential $e^{\lambda x}$ and therefore polynomials by differentiation in $\lambda$. The kernels are bounded on each fixed small interval, so the identities hold on continuous functions by uniform approximation.

Apply both transmutations to (D2). Each stays on the diamond, since in either coordinate it uses no larger absolute value. The free one-dimensional wave satisfies the sum identity for the four axis values at distance $r$, by its decomposition into functions of $t+X$ and $t-X$. Therefore
$$
 (I+J_V)(f,g)(r)= (I+J_{-V(i\,\cdot)})(f(i\,\cdot),f(-i\,\cdot))(r),
 \tag{D3}
$$
where
$$
 (I+J_q)(a,b)(r)=a(r)+b(r)
 +\int_{-r}^{r} (K_q(r,y)-K_q(-r,y))u(y)\,dy,
 \quad u(y)=\begin{cases}a(y)&y>0,\\b(-y)&y<0.\end{cases}
$$

At Fourier index $j$ write $M=1+|j|$. Uniformly where $M r\le1$ the integral operator in (D3) has the expansion
$$
          J_q(a,b)(r)=\frac{r^2 q(0)}2\int_0^1(a+b)(rx)\,dx
                    + r^3\int_0^1(E_1(r,x)a(rx)+E_2(r,x)b(rx))\,dx .
$$
The $E$ and their $r\partial_r$ derivatives at fixed $x$ are bounded by $C M^{C}$ there. Indeed $K_q(r,y)=q(0)(r+y)/4+O(M^2 r^2+M^4 r^3)$ for $|y|\le r$. The first error is from the diagonal datum, the second from the double integral with cost $O(M^2 r^2)$ against $O(M^2 r)$. The same estimates on a slightly larger scaled complex disk give the differentiated errors. In particular the **full** kernels after the substitution $y=rx$ and their fixed-$x$ logarithmic derivatives are bounded by $C M^2 r^2$.

## 4. Recovering the positive displacement on its sector

The finite nonzero order and analytic jets of §2 give, as in critical-shift.md (C9), for each nonzero solution of degree $m$,
$$
 \partial_\xi w(0,t)=t^{m-1}(A+t^2 B+t^3 C+O(t^4)),\qquad
 B=-\frac{P A}{4(m+1)},\qquad C=-\frac{T A}{4(m+1)},
 \quad T=4k^2c-P/c.                                             \tag{D4}
$$
Here $A$ has the sign for positive $t$ and the cubic coefficient changes sign on replacing $s$ by $-t$. This expansion holds also for complex $t$ along and just beyond the two imaginary rays, with a common angular strip. The positive graph zero gives $w(h(t,\phi),t)=0$ by reflection. In particular $f(t)$ is flat and its analytic continuation in that sector is uniformly flat on a smaller sector containing the closed right half-plane near zero, by the Taylor estimates.

Choose $b$ real angles with $A\ne0$ at which the evaluation matrix of the $D_\ell^0$ is invertible. They exist by analytic independence. At each solve $w(\xi,t)=0$ for $\xi$ uniformly flat and holomorphic in the sector just given. For example use $|\xi|=|t|^{m+2}$, where the linear term dominates both the flat value and the quadratic error by the characteristic product estimates. On the real ray the root is the given $h$. Invert the evaluation matrix at $t$ to continue $H$. This operation supplies a common sector $|\arg t|<\pi/2+\delta_2$ and **every** component is uniformly flat there. For small complex angular strip the equation $w(h(t,\phi),t)=0$ follows by uniqueness of analytic continuation, first radially, then angularly. No comparable extension of the negative displacement to a large sector is used.

For two solutions index the coefficients in (D4) by $i=1,2$. Define the angular-valued functions
$$
 a(r)=D(r)H(r),\quad b_+(r)=D(ir)H(ir),\quad b_-(r)=D(-ir)H(-ir),\quad
 Z=-i b_++i b_-,\quad Y=Z-2a-b_+-b_- ,
$$
using row notation for the $D_\ell$ and suppressing $\phi$. Set $\mathcal I_m F(r)=\int_0^1 x^{m-1}F(rx)\,dx$. On the negative side write
$$
 L_i(r)=(-r)^{1-m_i}\int_0^1
       \partial_\xi w_i(\tau h(-r,\phi),-r)\,d\tau
     = A_i+r^2B_i-r^3 C_i+O(r^4).
$$
The $L_i$ and their fixed logarithmic derivatives have the expansions with differentiated remainder by real smoothness and flatness. They obey the exact identity
$$
               L_2 G_1-L_1 G_2=0,\qquad G_i=r^{1-m_i}g_i .       \tag{D5}
$$

## 5. Quantitative expansion on the true angular spectrum

We record the estimates with their large-order parameter so that the possible loss at large angular frequencies is explicit. Use the sequence of diamond-weight.md for $H$, with $n=3\bmod4$, $R=R_n=n^{-1-\epsilon}$, $0<r<R$. The norm $\|\cdot\|_n$ is $L^2(r^{-2n}dr/r)$, with the angular sup inside the norm for angular functions. Estimates below in fact hold with the sum of absolute angular coefficients. Put $N$ equal to the sum of the norms of $H(r),H(ir),H(-ir)$ and $\partial=r\partial_r$. We use the following consequences proved in that file:
$$
 \|e^{-c_0/r} r^{-j}\|_n+R^{-n-j}=o(N)\quad(c_0>0,\ j\text{ fixed}),\qquad
 \|r\partial H(\sigma r)\|_n=o(N)\quad(\sigma=1,\pm i).
$$
In addition $\|\mathcal I_m\|\le1/(n+m)$ by dilation. The same bound holds for integrands multiplied by bounded kernels with an extra factor of their sup. We claim
$$
 \begin{split}
 G_i={}& (Z-a) A_i+r^2(-Z-a) B_i+r^3(-b_+-b_--a) C_i\\
       &-\tfrac{r^2}{2}\mathcal I_{m_i}\big(P(A_i Z)\big)+e_i,\\
 \|e_i/r^3\|_n+\|\partial(e_i/r^2)\|_n&=o(N). 
 \end{split}                                                     \tag{D6}
$$

Indeed $f_i(t)=D(t)H(t)\int_0^1\partial_\xi w_i(\tau h,t)\,d\tau$. After division by $r^{m_i-1}$ on each of the three rays, the bracket has the expansion (D4) multiplied by $(t/r)^{m_i-1}$. The remainder $O(r^4)$ holds also for a logarithmic derivative, uniformly on a fixed angular strip.
The powers on the two imaginary rays are $-i,i$ since $m_i=2\bmod4$. This proves the three local terms in (D6) for the expression $r^{1-m_i}(f_i(ir)+f_i(-ir)-f_i(r))$ with the required error bounds. The corresponding input coefficients after division obey $\|\cdot\|_n\le C e^{-\tau M}N$ and $\|r\partial(\cdot)\|_n=o(1)e^{-\tau M}N$ by strip analyticity.

For index $j$ first restrict to $r<\min(R,1/M)$, a range closed under dilation by $0<x<1$. Divide (D3) by $r^{m_i-1}$. In this normalization the full integral kernels act with factor $x^{m_i-1}$ and bounds $CM^2r^2$ from §3. Thus their norm on this subinterval is at most $C/(n+m_i)$ uniformly in $j$. Absorb the term with $G_i$ on the left. This gives the same $C e^{-\tau M}N$ bound for its coefficient. Differentiate the normalized equation in $\partial$, multiply by $r$ and absorb again. For derivatives inside the integral the factor $r$ changes the power to $x^{m_i-2}$ on moving the weight to $rx$. It still costs $O(1/n)$. Thus $r\partial G_i$ has the same little-oh bound as the inputs. The norms are finite in advance for each order since the negative side trace is smooth flat.

One substitution of the leading local expression for $G_i$ into the integrals now suffices. For precision, $G_i$ minus its three-ray combination before Taylor expansion, divided by $r^2$, has norm $\le C M^2 e^{-\tau M}N/n$, as follows immediately from the full kernels. Its $r\partial$ norm after this division is bounded by $C M^2 e^{-\tau M}N$ by the differentiated integral formulas. In the two leading $J$ terms the sums of normalized inputs, left and right, are therefore both $A_i Z$ up to errors of order $r^2$ in these last norms.
Since $V(0)=P/2$ and the other transmutation has potential $-V(0)$ at zero, the two leading integrals combine into the displayed negative term. The $r^2$ substitution errors get a second factor $r^2$ and hence have the required bounds after summation. The $r^3$ integral kernel errors of §3 cost at most $C M^C e^{-\tau M}N/n$ after division by $r^3$. After division by $r^2$ and logarithmic differentiation use the bounded differentiated kernels there and the same $r\partial$ bounds on the inputs. This gives $o(1)M^C e^{-\tau M}N$. Angular derivatives from $P$ cost only polynomial factors.

On the remaining part $M r>1$ **do not** use the kernel bounds. All terms of (D6) separately have unconditional angular exponential bounds before division by fixed powers of $r$, also for logarithmic derivatives, from the solution and the positive graph continuation. Thus summing there gives $C r^{-C} e^{-\tau'/r}$ for both errors, negligible in the indicated norms. We have estimated values of derivatives in two regions and have not differentiated any sharp truncation. This proves (D6).

## 6. Two real phases cannot be freely assigned

Substitute (D6) in (D5) and divide by $r^2$. With $m=m_1,\ l=m_2$, write
$$
 B_*=A_2 B_1-A_1 B_2,\qquad C_*=A_2 C_1-A_1 C_2 .
$$
The result is
$$
 -2B_* Z+r C_* Y
 -\tfrac12\left(A_2\mathcal I_m P(A_1 Z)-A_1\mathcal I_l P(A_2 Z)\right)+e=0,
 \quad \|e/r\|_n+\|\partial e\|_n=o(N).
 \tag{D7}
$$
For example the fourth-order local terms after division have norms after one further division by $r$ bounded by $CRN$, and their logarithmic derivatives cost at most $CR(RN+\sum\|r\partial H\|_n)$.
In the undifferentiated equation all but the first term are $o(N)$. Put $Z_H=-iH(ir)+iH(-ir)$ and $Y_H=Z_H-2H(r)-H(ir)-H(-ir)$. We can always replace $Z,Y$ by $D^0 Z_H,D^0 Y_H$ at error $O(RN)$ in norm, also after any fixed angular derivatives. Both $\|Z_H\|_n,\|Y_H\|_n$ are bounded below by $cN$ by diamond-weight.md. For an injective linear map from $\mathbb C^b$ to continuous functions on the circle the sup norm of its value is bounded below by a fixed multiple of the vector norm. Thus $B_*=0$ identically, since otherwise multiplication by $B_*$ on the analytic leading span would be injective.

Apply $\partial$ to (D7) with this exact cancellation. The local $r$ term costs $o(N)$ by the weighted derivative estimate, the same being true of the error. Since $\partial\mathcal I_m=1-m\mathcal I_m$, this forces a nonzero $D$ in the leading span with
$$
           A_2P(A_1D)-A_1P(A_2D)=0 .                             \tag{D8}
$$
Indeed otherwise injectivity of this map would contradict the lower bound on $Z_H$. A real $D$ is obtained by taking real or imaginary part. Equivalently, for $W=A_1 A_2'-A_2 A_1'$ the function $D^2 W$ is constant. Common parity implies $W=0$ at a fixed angle and hence everywhere. Without parity, if $m=l$ then $B_*=0$ already forces $W$ constant. For arbitrary $m,l$ in the version without parity, the zero hypothesis on every nonzero real $D$ gives $W=0$ as well.

The $A_i$ are nontrivial analytic functions. Thus $W=0$ gives proportionality. If the degrees agree, subtract a real multiple to cancel the leading term. By independence and finite order this gives two nonzero solutions with different degrees and we can apply all the preceding steps to this new pair. Therefore take $m\ne l$ with $A_1=A_2=A$ after rescaling. The identity $B_*=0$ now forces $PA=0$, requiring the exceptional level.

Finally integrate (D7) in angle with unit weight. Both terms involving $\mathcal I$ vanish exactly since $PA=0$. The constant in front of $r A^2 Y$ is nonzero by (D4), because $TA=4k^2 c A$ and $m\ne l$. Divide by $r$ and use the error bound, then the lower bound on $Y_H$. This forces a nonzero member of the leading span with $\int A^2 D=0$. One real profile with a fixed weak sign cannot satisfy this last equation. This proves the theorem.

## 7. A body on which to use the test

In critical-body.md §4 replace profile 3 in the $(\xi,t)$ coordinates by
$$
 h(t,\phi)=H_*(|t|)(1+\tfrac14\cos\phi),\qquad
 H_*(s)=\exp(-(\log s)^2)\sin(3(\log s)^2),\quad s>0 .
$$
Set $h(0)=0$. This is holomorphic and uniformly flat on every fixed sector of the logarithmic cover, since the growth from a bounded imaginary part of $\log s$ costs only a power of $s^{-1}$. The replacement is real analytic off the seam and smooth through it. Its factor prevents any open rotation, by the paraboloid check, and the same analytic-transition reasoning applies.
All size, legality, spectral persistence and aperture rank arguments of that construction remain valid on choosing fresh small parameters. The scalar calibration in critical.md §5 is no longer claimed for this replacement. For the new body (D1) alone on the exposed side, with the narrow analyticity assumption on the buried side, suffices to exclude the entire first pressure equation. Neither the relative size of the two profiles nor any particular rates in this example are used. The example can also be made without $J$ by using $1+\sin\phi$ on the positive side, with the same exclusion by the zero and sign conditions. In this last variant do not infer the two $J$-even spectral statements from the perturbation of a nonsymmetric body.
