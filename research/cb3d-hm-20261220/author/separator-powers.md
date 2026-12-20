# When both quadratures have the stronger area tuning

HM author addition to separator-phase.md. Under exactly the shrinking tangent-housing hypotheses there, the following dichotomy holds.

* On any subsequence with $s=|I|^{1/2}\ge c\epsilon^p$ for some fixed $c,p>0$, (W1),(W2) hold uniformly for **every** normalized real projection. Thus the interval $[1-o(s^3),1+o(s^3)]$ can be taken with rank at least two on $C$ and in each mirror parity of $H$. One can use the same interval and retain the physical two-dimensional space up to vanishing relative error on every open intermediate region $O$.
* If a sequence has a projected aperture value $T\ge c_0s$ with fixed $c_0>0$, then $s=o(\epsilon^p)$ for every fixed $p$. At the intermediate scale $\sqrt{\epsilon}$ the projection has just one surviving sign, after reversal if necessary. The opposite sign is smaller there than every power of $\epsilon$ in physical chamber units. This latter fact requires no hypothesis on $s$ beyond $s\le\sqrt\pi\epsilon$.

The condition in the first assertion can allow arbitrary algebraic flattening and fragmentation. There is still no uniform inradius or regularity bound. The unconditional result for one phase in separator-phase.md includes the remaining case of superpolynomially small area.

## 1. A sign contraction on most intermediate annuli

Use the notation of separator-phase.md. Suppose $T\ge c_0s$ along a sequence of normalized real projections, reversing sign to take the large value positive. The proof of (W7),(W8) makes no use of the moment choice (W6). In the following argument we use $r$ for a variable radius centered at the contact point zero, not the point $Y$ of that proof. Its subharmonic function
$$
           Q=(v_+-\mathcal P h+B x^2)_+
$$
on the positive half satisfies $0\le Q\le C x+B x^2$. The moment about **zero**
$$
      m(r)=r^{-1}\int_{\omega_x>0}\omega_x Q(r\omega)\,d\omega
$$
is bounded and nondecreasing for $0<r<1/4$. It is also bounded below by some $c_1>0$ for every intermediate $r$ with $\epsilon\ll r\to0$. Indeed a half-ball at $Y$ of radius $r/2$ is in the half-ball of radius $r$ at zero, and the monotone lower bound from (W8) therefore gives $\int_{B_r^+}x Q\ge c r^5$. The last integral is $\int_0^r m(t)t^4dt$. This proves the lower bound on the moment at zero.

Take dyadic radii between $2\sqrt\epsilon$ and $\epsilon^{1/4}$, starting at the latter and halving until the first radius smaller than $2\sqrt\epsilon$. For any prescribed $\beta>0$, all but a **bounded number** of these radii have
$$
    |\{X\in B_{2r}^+\setminus B_{r/2}^+: v_+(X)=0\}|
                                      \le\beta r^3 .            \tag{PA1}
$$
Here the zero extension of the sign to the whole positive half is used. The bound on the number can depend on $\beta,c_0$. To prove this first consider radii in the indicated range with
$$
                        m(4r)-m(r/4)\longrightarrow0 .
$$
Their rescalings $Q(rX)/r$ are bounded in local energy on half-annuli by subharmonicity and the linear upper bound near the plane. For example use the squared-cutoff energy test away from the plane and send the plane cutoff to zero as in separator-phase.md §3. A strong local $L^2$ limit has strictly positive constant first moment on $1/4<|X|<4$. The equality argument for that moment in §3 there makes the limit harmonic and strictly positive in the open upper half-annulus. Since
$$
                  v_+(rX)/r\ge Q(rX)/r-B r x^2
$$
in the scaled variables, the zero fraction in the smaller half-annulus tends to zero. This proves by contradiction that failure of (PA1) costs a fixed positive increment of $m$ over $[r/4,4r]$ for all sufficiently late members. The dyadic intervals have bounded overlap and $m$ is bounded, proving the assertion.

## 2. Smallness inside the good annuli

On the negative side, at all radii in $[\sqrt\epsilon/4,2\epsilon^{1/4}]$, $W$ is smaller than every fixed power of $\epsilon$, uniformly. To verify this independently of the aperture width, use the real spherical expansion in gate-spectrum.md §2. Each fixed low singular coefficient is bounded by a constant before division by the chamber norm, which dominates all powers by the uniform real-projection theorem in that file. The regular part has the same smallness on compact balls after normalization. At $2\epsilon$ each singular harmonic coefficient in the value is bounded by $C\sqrt{l+1}(L_\epsilon+o(1))$ by the harmonic sup bound, where $L_\epsilon$ here is normalized. This quantity without the angular factor is bounded by (W4) or (W5) of separator-phase.md. For larger radii $t$ up to one half the entire order-$l$ term gains a factor $C(2\epsilon/t)^{l+1}$ by the small-argument ratio for the spherical Neumann functions. Summing all degrees above any sufficiently large fixed index gives the specified power, since $2\epsilon/t\le8\sqrt\epsilon$. Fixed-index inverse powers are absorbed by the chamber normalization. Denote an upper bound on this annulus by $b_\epsilon$ with $b_\epsilon=o(\epsilon^n)$ for every fixed $n$.

Let $F(r)$ be the supremum of the opposite nonnegative sign on $\mathcal D\cap B_r$. Outside $B_\epsilon$ the upper sign extended by zero through its walls and plane is a subsolution, because there is no window there. At a positive-side point of radius $r$ in (PA1) apply the lifted mean-value estimate with ball radius $r/4$. The opposite sign is supported in the zero set of $v_+$ there, so this gives the bound $C\sqrt\beta\, F(2r)$ by the squared mean estimate. The negative side costs at most $b_\epsilon$. Comparison on the **whole mixed domain** in the ball of radius $r$ with a multiple of $j_0$ gives
$$
          F(r)\le C_2\sqrt\beta\, F(2r)+C_2 b_\epsilon
                                                  \quad\text{at (PA1)} .
$$
This uses the real transmission and the same radial Neumann comparison as in throat-sign.md. At a bad radius simply use $F(r)\le F(2r)$. At the initial larger radius $F$ is bounded by (W4). For each fixed $n$ choose $\beta$ so small that $C_2\sqrt\beta<2^{-4n-8}$. There are $\frac14\log_2(1/\epsilon)+O(1)$ halvings and only a bounded number of bad radii. Iteration gives
$$
                         F(2\sqrt\epsilon)=o(\epsilon^n)
                                    \qquad(n\text{ fixed}).    \tag{PA2}
$$
To see the endpoint precisely, one can stop at the first dyadic radius between $2\sqrt\epsilon$ and $4\sqrt\epsilon$. The last bound follows by monotonicity. The sign energy identity with a cutoff now gives the same smallness in $H^1$ on the separate halves inside $B_{3\sqrt\epsilon/2}$. All fixed powers from the cutoff derivatives are allowed. This proves the second sign assertion, with no power comparison between $s$ and $\epsilon$.

## 3. Reflection and trace closure at every fixed power

Set $r=\sqrt\epsilon$ and take a radial cutoff $\theta$ equal to one on $B_{r/2}$ and zero off $B_r$, with derivative bounded by $C/r$. Write $Z(X)=W(MX)$ on $C$, permitted by $MC\subset D_-$. Use $E$ for the signed Helmholtz form at wavenumber one on physical coordinates. The signed fields $W,v,Z$ are bounded in local energy within $B_{3r/2}$ by a fixed polynomial in $1/\epsilon$, directly by (W4) and the true mixed energy identity. Their negative parts have negligible energy there by (PA2), where negligible means $o(\epsilon^n)$ for every fixed $n$. Both signs of $W$ and $Z$ are negligible in value and energy on the cutoff annulus, by the spherical estimate of §2 and a cutoff energy test on the slightly larger free annulus. In this annulus the continuation is genuine on the negative side, with Neumann plane.

Repeat the two reflected tests explicitly. Put $A=E_{D_-}(W,\theta W)$. Testing by $(\theta W,\theta v)$ and then by the reflection of $\theta v$ in $MC$ with $\theta v$ on $C$ yields
$$
                     A=E_C(Z,\theta v).
$$
The chamber reflection has the correct aperture trace and zero extension on the rest of the negative side by the real Dirichlet faces. For the positive-part subsolution use instead $(\theta W_+,\theta Z_+)$, with matching traces at the aperture. This pair need not itself vanish on Dirichlet faces. The convex approximation with derivative vanishing at zero justifies the inequality as in throat-reflect.md §2. Hence
$$
      E_{D_-}(W_+,\theta W_+)+E_C(v_+,\theta Z_+)\le0.
$$
The negligible negative parts and the polynomial energy bounds allow replacing the positive parts by the signed functions with negligible cost. Also
$E_C(v,\theta Z)-E_C(Z,\theta v)$ is negligible, since the commutator is supported on the cutoff annulus. Thus $2A$ is bounded above by a negligible quantity.

Let $\theta_1$ be a second cutoff equal to one inside $B_{5r/8}$ and supported inside $B_{7r/8}$. The quantity $E_{D_-}(\theta_1 W,\theta_1 W)$ differs from $A$ by a negligible amount by the annular bounds. It is coercive uniformly by zero extension through the walls, even reflection of the energy test and the Poincaré inequality in $B_r$. We conclude that the full negative-side $H^1$ norm in $B_{r/2}$ is negligible. In particular
$$
                        \|w|_I\|_{L^1(I)}=o(\epsilon^n)
                                     \qquad(n\text{ fixed}) .   \tag{PA3}
$$
Indeed take the trace of the true negative restriction times $\theta_1$ after zero extension through walls, using the full half-space trace bound and bounded aperture area.

If $s\ge c\epsilon^p$ along any further subsequence, (PA3) contradicts the assumed large aperture amplitude $T\ge c_0s$. Here are details without differentiating the trace. In (AW5) of separator-area.md at the previously chosen $Y$, take $R=\gamma s$ for a sufficiently small fixed $\gamma>0$. This lies inside $B_{r/2}$ after centering at $Y$ for late members. The negative contribution is negligible even after multiplying by $R^{-3/2}$ in the three-dimensional squared mean bound, since $s$ is now bounded below by a power. The upper contribution uses (AW4) and the actual trace in (AW2), giving
$$
       0.99 T\le C\gamma s+C(\gamma s)^{-2}\|w|_I\|_1
                                   +o(s)= C\gamma s+o(s).
$$
This is impossible when $C\gamma<0.9c_0$. Thus on a sequence with $T\ge c_0s$ no positive power lower bound holds even on a subsequence. Equivalently $s=o(\epsilon^p)$ for each fixed $p$.

Conversely under any fixed power lower bound, the preceding contradiction proves $T=o(s)$ uniformly for every normalized phase by the sequential criterion. The proof of (W2) in separator-phase.md §4 uses only this estimate, (W5) there and the true mixed tests. It therefore gives (W2) uniformly on the full two-dimensional space. The high spectral estimate and parity argument of separator-area.md then prove the first assertion. In the regime $s$ smaller than every power, (PA3) alone does not control the ratio needed at radius $\gamma s$. We do not assert a second little-oh area eigenvalue there.
