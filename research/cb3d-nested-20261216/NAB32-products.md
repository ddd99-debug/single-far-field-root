# NAB32-5. Full separation by products of waves from one interior pole

This is a local rigidity complement to NAB32-2 and NAB32-4. Fix the true $k>0$. Choose any point $y_0$ strictly inside $A$. A torus needs no point on the axis: use a material point off the axis and allow all angular orders, exactly as in N227. Write $r=|x-y_0|$, $t=kr$, $\omega=(x-y_0)/r$.

**Separation.** Let $a$ be any complex distribution with compact support disjoint from $y_0$. If
\[
         \langle a,\overline f g\rangle_{\rm dist}=0                  \tag{1}
\]
for every pair of outgoing spherical multipoles about this one center, then $a=0$. These are ordinary three-dimensional solutions $h_n^{(1)}(t)Y_n(\omega)$ with $Y_n$ any harmonic of degree $n$. They are smooth outgoing tests on the whole exterior of $A$. No far-zone approximation or translation of the obstacle is used.

## Angular extraction

Fix a spherical harmonic $Y$ of degree $L$ and let $p=0$ or $1$ according as $L$ is even or odd. For every sufficiently large integer $n$, products of harmonics of degrees $n,n+p$ span the full degree-$L$ space within their span. Indeed the product space is finite dimensional and rotation invariant and hence invariant under the spherical Laplacian (sum of squares of the infinitesimal rotations). Projection onto each represented degree is a polynomial in that Laplacian on the space. The degree-$L$ projection is nonzero by the triangle and parity rules, as one can see without any cancellation formula. Use three complex null vectors with all mutual bilinear dot products nonzero, for example $(1,i,0),(1,-i,0),(1,0,i)$. Integrate the product of the corresponding linear powers of degrees $n,n+p,L$. By taking a real isotropic Gaussian and separating its radius, the integral is a positive constant times the sum of Gaussian pairings. Only cross-pairings survive, and their three multiplicities are fixed by the degrees. They are nonnegative integers by the triangle and parity rules. All nonzero terms have the same nonzero product. The degree-$L$ projection is therefore nonzero, and rotations span the full degree by the usual irreducibility of spherical harmonics. Conjugation of one angular slot does not change its available space.

Consequently (1) annihilates $Y(\omega)$ times
\[
  |h_n^{(1)}(t)|^2 \quad(p=0),\qquad
  \Re\big(\overline{h_n^{(1)}(t)}h_{n+1}^{(1)}(t)\big)
                                                        \quad(p=1).
\]
The second assertion uses the orders in both slots to take the indicated sum. No reality condition on $a$ is needed.

## Radial extraction, including the missing finite initial orders

Set $v=t^{-2}$ and $b_j=4^{-j}\binom{2j}{j}$. The two radial factors have the joint formula
\[
        t^{-2-p}\sum_{j=0}^n \frac{(n+j+p)!}{(n-j)!}\,b_j v^j.      \tag{2}
\]
For even parity let $y=t h_n^{(1)}(t)$, $N=n(n+1)$. The function $|y|^2$ is a polynomial in $1/t$ with constant one, by the elementary spherical Hankel recurrence starting with $h_0^{(1)}(t)=-i e^{it}/t$. The equation $y''+(1-N/t^2)y=0$ gives
\[
       (|y|^2)'''+4(1-N/t^2)(|y|^2)'+4N t^{-3}|y|^2=0 .
\]
The $t^{-1}$ coefficient of the polynomial must be zero by its differentiated equation, and all odd coefficients then vanish. The recurrence for the $t^{-2j}$ coefficients is multiplication by
$(2j+1)(N-j(j+1))/(2j+2)$ from $j$ to $j+1$, giving (2). For odd parity use $h_{n+1}^{(1)}= n h_n^{(1)}/t-(h_n^{(1)})'$. The new multiplier on each coefficient is $n+j+1$ with one extra $t^{-1}$.

Push the distribution $Y(\omega)t^{-2-p}a$ forward to the $v$ variable. Its compact support is contained in $[a_0,b_0]\subset(0,\infty)$. Denote this distribution by $H$ and its moments by $m_j=\langle H,v^j\rangle_{\rm dist}$. The numbers
\[
          S_n=\sum_{j=0}^n \frac{(n+j+p)!}{(n-j)!}\,b_j m_j
\]
therefore vanish for all sufficiently large $n$. The first finitely many $S_n$ need not vanish a priori. As a formal power series, the polynomial $P(z)=\sum S_n z^n$ satisfies
\[
       (1-z)^{1+p}P(z)=\sum_{j\ge0}(2j+p)!\,b_j m_j
                           \left(\frac{z}{(1-z)^2}\right)^j .        \tag{3}
\]
This follows by summing the binomial series for each $j$. The substitution $w=z/(1-z)^2$ has an analytic inverse at zero. Thus even though there was no convergence assumption on the right of (3), its coefficients in $w$ are bounded by $C^{j+1}$ for some finite $C$. Since $b_j\ge 1/(2j+1)$, the ordinary series $\sum m_j w^j$ is entire.

For a compactly supported distribution on that real interval this implies $H=0$. Indeed the function
\[
       \left\langle H,\frac1{\zeta-v}\right\rangle_{\rm dist}
\]
equals $\zeta^{-1}\sum m_j\zeta^{-j}$ for large $|\zeta|$, by uniform convergence with the required derivatives on a neighborhood of the support. The right hand side extends holomorphically to $\zeta\ne0$. The two boundary values therefore agree through the positive interval. Their distributional difference is a nonzero constant times $H$, as follows by testing the difference of the upper and lower kernels, which is a multiple of the Poisson approximate identity with convergence through every fixed derivative order on compacta. This proves the assertion. Since the removed radial factor in (2) is invertible away from $y_0$, every smooth compact radial test times every spherical harmonic is annihilated. Smooth spherical harmonic expansions converge with all derivatives on compact annuli, proving $a=0$.

## Rigidity of the exact volume commutators

In particular suppose a compact distribution $w$ supported in the closed shell gives a scalar local alteration of the volume product by the form $L(f,g)=\langle w,\overline f g\rangle_{\rm dist}$ on smooth ambient multipoles, and this alteration preserves the three commutator forms of NAB32-4. Then (1) holds for each of the distributions $\partial_i w$: indeed
\[
             L(T_i f,g)-L(f,T_i g)
               = i\langle w,\partial_i(\overline f g)\rangle_{\rm dist}.
\]
Thus the gradient of $w$ is zero, and compact support forces $w=0$. Even one fixed nonzero directional derivative suffices by the same compact-support argument. In particular none of the nonzero angular metrics in NAB32-4 can be realized as a scalar local change of the shell weight, with or without a signed sheet at either boundary.

This separation uses **two independently varying outgoing slots**. In the physical matching test one slot is the single prescribed derivative $b_j$, and cannot be freely replaced by the multipoles here. No conclusion that a given complete physical mode is absent from the shell follows from (1) alone.