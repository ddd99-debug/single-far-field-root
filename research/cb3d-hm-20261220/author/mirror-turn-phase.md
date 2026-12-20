# A complex angular phase removes the parity assumption from the rim test

HM author extension of the physical union argument. We give a finite body without $J$ symmetry and a real derivative obstruction using the full angular pressure operator. We keep the true negative collar and hidden aperture of (W5). The mirror identity is tested throughout, without identifying a half-turn with the reflection on this new shape.

## 1. Actual geometry

In wave-body.md use the **original** (W5) on $S\le0$. On $S>0$ change only the sine to
$$
                 \sin\big((.02/S)^{1/3}+\delta y_{\rm cart}\big),     \tag{J10}
$$
where $y_{\rm cart}$ is the Cartesian transverse coordinate reversed by the question's $J$, and $\delta$ is any sufficiently small nonzero real number. Use $y_{\rm cart}=r\sin\phi$, $z_{\rm cart}=r\cos\phi$. Below, the signed mirror coordinate $y=-x$ and characteristic $z$ keep the conventions of turn.md, not these two transverse Cartesian coordinates. Keep $K=8$ and the actual incident plane $e^{iK z_{\rm cart}}$.

The size estimates and $|S m_S|$ estimate of wave-body.md §1 are unchanged, differentiating the signed formula at fixed transverse Cartesian coordinates. The order and signs of both sheets and the regular fold thus persist. The negative sheet over $S<0$ is untouched, so the inner contour is unchanged. Flatness along $S=0$ preserves the entire right-angle rim germ to every Taylor order. The signed-sphere parametrization and affine fiber extension remain smooth since the extra dependence is analytic in $y_{\rm cart}$ off that rim. This proves the same legality and common-fluid topology. At $S=C$, $r=1$, $y_{\rm cart}=0$, $\phi=0$ the angular derivative of the new sine is $\delta\cos((.02/C)^{1/3})\ne0$, whereas the derivative of the other angular factor is zero there. For the nonrotation check in §1 the displayed angular derivative remains nonzero at nearby $r<1$ on the graph $S>C$. There the graph normal has nonzero $x$ component, so the rotation vector about the $x$ axis is not tangent. No normal argument at the fold itself is needed. This rules out $J$ symmetry and rotation about the $x$ axis on the analytic $S>0$ piece. The formal paraboloid argument of wave-body.md excludes all other rotational patches, with the $S<0$ component unchanged. Take $B=MA$, with no half-turn assumption. The negative-collar failure of the true first pressure equation from rim-wave.md and its application to (W5) still apply, since they use the negative germ and exterior mirror covariance, not $J$ symmetry of the positive face. The filled exterior pressure is always that of the new shape.

We prove that (J1) of mirror-turn-union.md is impossible for $W\ne0$, with the same physical consequences for the whole real shape derivative. The angular parity argument of turn.md cannot be used here.

## 2. Actual inverse with an angularly dependent exponential

Keep the symbols and contours in §§1–4 of mirror-turn-union.md, including (J5)–(J6) for the **reference**, with $L(t)=\ell_0 v^{-6}e^{\mu v}$ and $\mu=-1+i40^{1/3}$. In the actual graph (J4) the two oscillatory terms are now
$$
       D(t,\phi)L(t)+D(t,\phi)^{-1}L_-(t),\qquad
       D(t,\phi)=\exp(i\delta(a+t)\sin\phi).
$$
The leading angular logarithm is $\Lambda(\phi)=i\delta a\sin\phi$. On a fixed angular strip $D^{\pm1}=1+O(|\delta|)$ and all required derivatives are analytic and bounded for small $t$. Thus the uniform angular and sector arguments in §1 of turn-transfer.md still apply. For the Fourier decomposition without parity take the second Goursat functional by exchanging the two characteristic variables and using the corresponding boundary data, or conjugate the incoming construction for the opposite Fourier index of each real component. The real pair need not be even.

On the reference contour in $b=f_0(t)+it$ use exactly the same angle-independent $f_0$ as in mirror-turn-union.md, retaining **neither** the angular phase shift nor $L_e$ in this reference. The inverse for the actual $m(b,\phi)$ is no longer exponentially close everywhere. We check it at the scale where $|h|$ is comparable with $|d_N|$, in particular before the complex detour.

On (J5) allow the actual root to be $\widehat t=t(h e^\rho)$, where $\rho$ lies in a small fixed complex disk around zero and the logarithm in (J5) changes by $\rho$. The branch is obtained by that formula, since the path remains in a strict sector of the right half-plane with a fixed small relative neighborhood. Set $g(t)=(-1+i)t-t^2/(2a)$ and solve
$$
 \begin{split}
 0=\mathcal F(\rho)
    &=g(\widehat t)-g(t(h))+h e^\rho D(\widehat t,\phi)-h\\
    &\quad +D(\widehat t,\phi)^{-1}L_-(\widehat t)-L_-(t(h))
                                                   +L_e(\widehat t,\phi).
 \end{split}                                                        \tag{J11}
$$
This is precisely the equation that the actual value of $b$ equal the reference value. With $c>0$ fixed, uniform on a fixed angular strip,
$$
 \begin{split}
 |\mathcal F(0)|&\le C|\delta|\,|h|+C e^{-cN},\\
 \mathcal F'(0)&=h+(-1+i)d_N+O(|\delta|\,|h|+N^{-1}\log N\,|d_N|
                                     +|h|\,|d_N|+e^{-cN}),\\
 \sup|\mathcal F''(\rho)|&\le C(|h|+|d_N|).
 \end{split}
$$
Indeed (J5) holds on a slightly larger $\rho$ disk and its derivatives in $\rho$ obey the corresponding bounds by Cauchy estimates. The nonleading two exponentials remain uniformly exponentially small there by their strict real-part bounds. Since $h+(-1+i)d_N$ has modulus at least $c'(|h|+|d_N|)$ on the real $h$ pieces and on (J6) for large $N$, fix the disk sufficiently small, then $|\delta|$ small, and take $N$ large. Linear dominance on its boundary gives a unique inverse branch there, with
$$
 |\rho|\le C\frac{|\delta|\,|h|+e^{-cN}}{|h|+|d_N|},\qquad
          |\widehat t-t(h)|\le C|d_N||\rho| .                        \tag{J12}
$$
The bounds follow also by writing the difference from $\mathcal F(0)$ as the linear term with a small relative error. The branch is holomorphic locally in $h,\phi$ on this contour.


More explicitly the actual $b$ derivative in the logarithmic parameter at the root of (J11) is
$$
                   h+(-1+i)d_N+
                       O\big((|\delta|+o(1))(|h|+|d_N|)\big).
$$
The same formula with $-1-i$ holds for the actual $z$ derivative in that parameter. Both principal moduli are bounded below by positive multiples of $|h|+|d_N|$ by §4 of mirror-turn-union.md. Thus both derivatives stay nonzero. Along the reference path the logarithmic parameter derivative is the ratio of the two $b$ derivatives of actual and reference parametrizations in the appropriate inverse order, hence bounded. This gives an $O(|d_N|/|h|)$ bound on $d\widehat t/dh$. On the circular arc the change in $b$ at fixed $t$ from the new term is $O(|\delta|\epsilon^4+e^{-cN})$. On disks of radius a sufficiently small multiple of $|d_N|$ in $t$ about that arc, $L$ stays $O(\epsilon^4)$ since its exponent changes by $O(N^4|d_N|)=O(1)$. Its derivative there is $O(\epsilon^4/|d_N|)=o(1)$. Thus the change in the inverse on the arc is also $O(|\delta|\epsilon^4+e^{-cN})$ with both derivatives bounded away from zero, and agrees at the join with (J12) by the same uniqueness. The initial real ray uses the uniform flat estimates as before.

These checks give the same $O(l')$ variation estimate with the supremum taken inside the angular strip. In particular $\widehat t=\epsilon(R+iI)+o(\epsilon)$ along (J5), including the detour, so the actual values $y=b-i\widehat t$ satisfy $y=h-t(h)+o(\epsilon)$. This error, although larger than the previous $O(\epsilon^2)$, leaves the fixed margins in (J7)–(J8) unchanged. Thus the Green continuation for the physical union and the moving-limit pressure integral both apply without restricting angular order.

On the late interval $\eta_*=\epsilon^{4/5}\le v\le y$ of §6 of mirror-turn-union.md, with $v$ the integration variable in $b$, one has $h=v+O(\epsilon)$. Equation (J11) divided by $h$ shows $\rho=-\Lambda(\phi)+o(1)$ uniformly on the strip. Indeed $g(\widehat t)-g(t(h))=O(|d_N|)$ there, $|d_N|/\eta_*=o(1)$, and the selected logarithmic branch and $\Lambda$ are small. The continuation to the terminal point having real $y$ works in the same relative disks as before since $|h|\gg|d_N|$. In these disks $d\widehat t/db=O(|d_N|/|h|)$, so $b\mapsto b-i\widehat t$ has derivative close to one and its inverse exists near the fixed $y$. Hence (J9) becomes
$$
 \begin{split}
      m(v,\phi)&=v-2i\big(c_N+d_N(\log v-\Lambda(\phi))\big)+o(N^{-4}),\\
      t_N(\phi)&=c_N+d_N(\log y-\Lambda(\phi))+o(N^{-4}).
 \end{split}                                                        \tag{J13}
$$
The logarithmic branch in the fixed relative neighborhoods after leaving the positive real axis is always the one continued from (J5). The error from the substitution $h=v+O(\epsilon)$ in its logarithm is $O(\epsilon/\eta_*)$ there.

## 3. The angular commutator fixes the direction

Keep (T3), allowing $L(v,\phi)$ inside the angular operator. In particular $P((v-z)/(2i))$ acts on the product $L(v,\phi)A(v,\phi)$. All estimates of the two-order comparison in §6 of mirror-turn-union.md apply to (J13), including the early integral estimate $O(\eta_*^2)$, since the additional $\Lambda$ is bounded analytic in the strip. The angular derivatives in the error terms are paid for by one fixed strip shrink. On the last short segment the endpoint for $Y$ is chosen at a fixed real angle but the free variables of the pressure integral stay fixed during angular differentiation. The endpoint estimate is still $O(\epsilon^2)$ since $m(v,\phi)-v=O(\epsilon)$ uniformly in the angular strip. Thus (T4) holds with the modified $t_N$ of (J13) and
$$
                     L=c_N+d_N(\log v-\Lambda(\phi)).
$$
The first two rows of (T5) are unchanged. Subtracting $\log y-\Lambda(\phi)$ times the constant-displacement row from the new last row gives
$$
              [Y_0,H_{\log(v/y)}-H_\Lambda+\Lambda H_1]=0
                            \qquad\text{at }(y,y).                   \tag{J14}
$$
The factor $\Lambda$ in the last term multiplies the **output**. It cannot simply be commuted through the angular equation.

If $Y_0$ vanishes identically the free-cylinder argument of turn.md proves the conclusion. Otherwise $Y_0$ is a nonzero real pair on a dense open set, and $[A,\bar A]=0$ and (J14) with $Y_0$ replaced by $A$ hold by the first row and continuity. The least model order still has $A(y)=\gamma_j y^j(q(\phi)+O(y))$ with $q$ a real analytic real vector. By (T3) the leading term of the second argument of (J14) is
$$
 \frac{i\gamma_j y^{j+1}}2
       \left(\frac{P(0)q}{(j+1)^2}
              +\frac{P(0)(\Lambda q)-\Lambda P(0)q}{j+1}\right).
$$
This follows by integrating $v^j\log(v/y)$ and $v^j$, with one further order for analytic coefficient errors and two further orders for the double integral. The determinant with $q$ gives
$$
               [q,q_{\phi\phi}]+2(j+1)\Lambda'(\phi)[q,q_\phi]=0 .
$$
Here $\Lambda'=i\delta a\cos\phi$ is purely imaginary and nonzero on a real open interval. Both determinants are real. Taking imaginary parts forces $[q,q_\phi]=0$ there and hence everywhere by analyticity. Thus $q$ lies on a fixed real line, with **no angular symmetry assumption**. The real basis change, two finite orders, and the imaginary part of the unchanged middle row of (T5) give precisely the ratio contradiction of §6 of mirror-turn-union.md. The two orders are finite for the original incident plane by the same real boundary argument. This proves the whole real affine derivative obstruction for the genuine non-$J$ obstacle (J10).

This is a local change of the positive-side oscillatory phase in the defining formula, with the negative-side geometry unchanged. It does not turn this mirror pair into a half-turn pair or give a conclusion for arbitrary nonsymmetric analytic caps.

