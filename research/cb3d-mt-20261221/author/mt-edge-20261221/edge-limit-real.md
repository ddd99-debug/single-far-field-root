# The same exponential lower bound from a single real phase

Author supplement to **edge-limit-one-path.md** and **edge-limit-collar.md**. Keep their fixed clean spherical collar, nonzero fixed tilt, single clear path, enclosing radius, compact positive frequency interval and physical complex total $U=e^{iK n\cdot X}+U^s$. Fix any $|\eta|=1$. Suppose now only that
$$
       \Re(\eta\,\partial_x U)|_{x=0}
$$
has zero jet of degrees below $m$ at $P$. In particular $m$ distinct mirror rays through $P$ with this **real** reading zero suffice. Then the same bound holds for the actual **complex** field,
$$
             1+\|U\|_{L^2(G_A\cap B_{R'}(C))}\ge c e^{a m} .       \tag{R}
$$
The constants can be taken independent of the phase. The proof cannot project onto a single fixed low angular frequency of the real field and use the complex outgoing-span argument there. A real component of an outgoing wave already contains both radial directions. We use a growing angular frequency and retain the full outgoing complex solution simultaneously.

## 1. A power saving in the exceptional count

Set $V=\Re(\eta U)$ as a real field on the physical variables. It satisfies Helmholtz and zero Dirichlet boundary data. Its complex extension near the collar is understood by complexifying this real analytic field, equivalently by taking the half sum of $\eta U$ and its coefficientwise conjugate there in real local coordinates. Its analytic bounds are controlled by the bounds for $U$ on conjugation-invariant neighborhoods.

In the rational even-denominator case, take $N=\lfloor\delta m\rfloor$ as in §4 of **edge-limit-one-path.md**. Its estimate (B) applies to $V$ without any change since radiation was not used in that estimate. For the bad indices (D) the following suffices:
$$
                      \#\mathcal B_N=O(N^{1-\beta})               \tag{R1}
$$
for some fixed $\beta>0$. We supply details to quantify the little-oh in (E) of that note.

When $d=0$ the set is empty for large $N$. For $d\ge1$, the proof by real threshold roots (F) costs $O(\sqrt N)$ for $l<\sqrt N$, since there are boundedly many bad integers per $l$. For $l\ge\sqrt N$ the coefficients in $t=j/l$ converge with $O(N^{-1/2})$ error by (C). The roots are bounded, and every real root satisfies $|J(t^2)|\le C N^{-1/2}$. Thus real branches are within $C N^{-1/(4d)}$ of one of the finitely many real roots $r$ of $J(r^2)$ by the polynomial degree $2d$. If there are no such roots there are no more branches. The bounded monotone partition proved there by resultants gives total variation $O(N^{1-1/(4d)})$ for the differences $j(l)-rl$ on the corresponding pieces, uniformly in $K$. As there, every bad integer is within $C N^{1-A/(2d)}$ of such a threshold, with $A>2d+2$.

All these $r$ are irrational algebraic numbers: the coefficients of $J$ are algebraic by (Sph9) of **sp5-circle.md**, and irrationality follows from the angle conjugation in §2 of **edge-limit-one-path.md**. Let $D_0\ge2$ bound their algebraic degrees. For every positive integer $h$,
$$
              \operatorname{dist}(rh,\mathbb Z)\ge c h^{1-D_0}.
$$
Indeed the integer minimal polynomial of $r$ at the nearest rational with denominator $h$ has nonzero magnitude at least $h^{-D_0}$, and its derivative is bounded near $r$. Take $\beta=1/(8dD_0)$ and blocks of $\lfloor N^\beta\rfloor$ consecutive abscissas on each monotone piece. Blocks with variation below $(c/3)N^{-\beta(D_0-1)}$ have at most one bad abscissa for that branch, since the threshold error above is smaller than this separation for large $N$. Their total cost is $O(N^{1-\beta})$. The remaining blocks cost at most
$$
                O(N^{1-1/(4d)+\beta(D_0-1)+\beta})
                      =O(N^{1-1/(8d)})
$$
even counting every abscissa in such blocks. This proves (R1).

## 2. A high surviving frequency in the stronger parity

Write $\gamma=\eta e^{-iKb}$ for the fixed translation phase, $C=-bn$. Choose the parity of $j$ so that
$$
                        |\Re(\gamma i^j)|\ge 1/\sqrt2 .
$$
For a sufficiently small constant $\lambda>0$, independent of $m$ and to be fixed at the end, choose an integer of this parity with
$$
     \frac{\lambda m}{\log m}\le j\le \frac{2\lambda m}{\log m},
                               \qquad j\notin\mathcal B_N .         \tag{R2}
$$
For all large $m$ this is possible by (R1), and $j\le N$. Apply the polynomial operator $Q(\mathcal R)$ of §5 of **edge-limit-one-path.md** to $V$, normalized at this $j$ in place of $j_*$. Its cost remains $\exp(o(N))$ uniformly in this choice: the denominator estimate there uses only distinct integer distances. The operator kills all bad angular frequencies, and the estimate on the collar follows from (B). If the angle is irrational or the reduced denominator odd, there is no need for this construction. Take $\mathcal B_N=\varnothing$, $Q=1$, and start from the ball at $P$ by the jet argument of §2 of **edge-limit-collar.md**.

Put $\mathcal M=1+\|U\|_{L^2(G_A\cap B_{R'}(C))}$. The physical continuation and one-path argument of the two companion notes now give, on a smaller concentric shell with a fixed positive margin on both sides,
$$
 \sup\big(|Q(\mathcal R)V|+|\nabla Q(\mathcal R)V|\big)
                     \le C\mathcal M e^{-a_0 m},\qquad a_0>0.       \tag{R3}
$$
Indeed the propagation first bounds the field on the larger shell, then one interior derivative is controlled on a smaller one by the same harmonic lift. All rates before choosing $\lambda$ are fixed independently of $j$. On each complete sphere there put $Y_j(\omega)=(\omega\cdot n+i\,\omega\cdot n^\perp)^j$ and
$$
                   G_j(r)=\int_{S^2} V(C+r\omega)\,
                                      \overline{Y_j(\omega)}\,d\omega .
$$
Since $Q(ij)=1$, both $G_j$ and its radial derivative obey (R3) up to $4\pi$, by angular integration and $|Y_j|\le1$.

## 3. Exact split of the real field at infinity

Use spherical Bessel functions $J_j(t)=j_j(t)$, $Y_j^{\rm rad}(t)=y_j(t)$ and $H_j=J_j+iY_j^{\rm rad}$. Keep the azimuthal test $Y_j(\omega)$ distinct from the radial function. The incident coefficient against $\overline{Y_j}$ is exactly
$$
                    4\pi e^{-iKb} i^j J_j(Kr).
$$
For an elementary verification, it solves the regular radial equation of degree $j$ because $Y_j$ is a spherical harmonic. Its first Taylor coefficient is $e^{-iKb}(iKr/2)^j \int |Y_j|^2/j!$ by angular expansion, and $\int|Y_j|^2=4\pi\,2^j j!/(2j+1)!!$ by integrating $(1-\omega_x^2)^j$. This agrees with the coefficient displayed, since $J_j(t)\sim t^j/(2j+1)!!$. The same incident coefficient holds against $Y_j$.

For the scattered component let $s_j H_j(Kr)$ and $s_{-j} H_j(Kr)$ be its two tested coefficients against $\overline{Y_j}$ and $Y_j$, respectively. These identities hold on the shell by the genuine outgoing condition outside the enclosing ball and the radial equation. Hence
$$
 \begin{split}
   G_j(r)&=a_j J_j(Kr)+b_j Y_j^{\rm rad}(Kr),\\
   a_j&=4\pi\Re(\gamma i^j)+
                       (\eta s_j+\overline{\eta s_{-j}})/2,\\
   b_j&=i(\eta s_j-\overline{\eta s_{-j}})/2 .                    \tag{R4}
 \end{split}
$$
Both scattered coefficients are retained. In particular an exact real cancellation by scattering in that degree would require a coefficient of order one in the complex outgoing field.

We record elementary upper bounds uniformly on the fixed interval of positive arguments $t=Kr$:
$$
 \begin{split}
   |J_j(t)|+|J_j'(t)|&\le \exp(-j\log j+C j),\\
   |Y_j^{\rm rad}(t)|+|(Y_j^{\rm rad})'(t)|
                                  &\le \exp(j\log j+C j).         \tag{R5}
 \end{split}
$$
For the first use the regular series with leading factor $t^j/(2j+1)!!$; the successive coefficients after factoring the leading term obey the recursion with denominator $2a(2j+2a+1)$ in power $t^{2a}$. Summation and one differentiation give the bound. For the second use the recurrence $y_{j+1}=(2j+1)y_j/t-y_{j-1}$ and its derivative on the interval, starting at $y_0=-\cos(t)/t$ and $y_1=-\cos(t)/t^2-\sin(t)/t$. Each step costs at most $C(j+1)$. The Wronskian of $J_j$ and $Y_j^{\rm rad}$ in $t$ is $1/t^2$, by the radial equation and the leading terms at zero, or the same spherical recursions. In $r$ the factor is $K/(Kr)^2$, bounded below by a fixed positive number.

There are two alternatives.

* If $|s_j|\ge1$ or $|s_{-j}|\ge1$, use the Wronskian of the corresponding **complex scattered coefficient** with $J_j(Kr)$. This coefficient and its first derivative on the shell are bounded by $C\mathcal M$ by ordinary interior estimates on $U$ and the fixed incident wave. The first bound of (R5) gives
$$
                           \mathcal M\ge c e^{j\log j-C j}.
$$
* Otherwise the chosen parity gives $|a_j|\ge4\pi/\sqrt2-1$. Use the Wronskian of $G_j$ with $Y_j^{\rm rad}(Kr)$. By (R3) and the second bound of (R5),
$$
                           \mathcal M\ge c e^{a_0 m-j\log j-C j}.
$$

Choose, for example, $0<\lambda<a_0/8$. By (R2), for large $m$ both alternatives imply (R) with a fixed positive exponent. The harmless additive one allows bounded $m$ by adjusting the prefactor. This argument uses the unit incident plane wave quantitatively. It does not recover an outgoing condition for the real phase component, which in general would be false.
