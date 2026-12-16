# NPC34-02. Every failure of matching saturates the entire logarithmically boosted capacity

For the actual geometry and the costs of NPC34-01 one has a sharp gap:
\[
 \begin{array}{ll}
 \Gamma U_A^+(p)=0:&
    \mathcal K(T)\uparrow\mathcal E(U_A^0-p),\\[2mm]
 \Gamma U_A^+(p)\ne0:&
    \displaystyle\lim_{T\to\infty}\frac{\Lambda(T)}{T}\mathcal K(T)=1 .
 \end{array}                                                           \tag{1}
\]
In particular the second leading constant is independent of how small the true mismatch is, even if a smooth corrected matching experiment exists. Arbitrary vanishing clearances or varying shapes are not included in this pointwise asymptotic. On the nonmatching branch a single fixed spatial control suffices, with temporal envelopes tending to a constant on $(0,1)$ after taking the long-time limit.

The upper estimates are NPC34-01, using $\operatorname{Cap}(T+C)\sim T/\Lambda(T)$ for the second. For the lower estimate take the negative pulse $V_-(T,\chi)$ of NWC33-01 with fixed $h_0$ and $a_-=a(-k,\cdot)$. Its exact dual energy satisfies
\[
 \frac{\mathcal E^*(V_-)}{T\Lambda(T)}
        \longrightarrow \frac{4\pi^2}{k^2}|a_-(-d)|^2\|\chi\|_2^2.      \tag{2}
\]
We verify the retained radial endpoint including the possibility that the coefficient is zero.

By (3) of NWC33-01 the leading wave is $r^{-1}e^{-ikr}\chi(r/T)a_-(\omega)$. Keep also one further order, which is $T^{-1}$ times a wave of the same form with a smooth angular and scaled-radial coefficient supported in a fixed closed subannulus of $0<r/T<1$. The remaining $L^2$ error is $O(T^{-3/2})$ on the support ball of radius $T+C$, hence its dual norm (square root of (3) of NPC34-01) is $O(T^{-1/2})$ by the local estimate there. Fixed angular expansion coefficients are smooth even for nonaxisymmetric controls.

For $X=x/T,\ Y=y/T$ set
\[
       b(X,Y,\vartheta)=\chi((X+Y)/2)\,
        a_-\!\left(\frac{(2\sqrt{XY}\cos\vartheta,2\sqrt{XY}\sin\vartheta,X-Y)}
                        {X+Y}\right).
\]
The value is zero near $X+Y=0$. The leading term of the primitive in (3) of NPC34-01 is
\[
 \frac{\pi}{ik}
  \left[b(0,Y,\vartheta)-e^{-ikx}b(X,Y,\vartheta)
              +\int_0^X e^{-ikTs} b_s(s,Y,\vartheta)\,ds\right].       \tag{3}
\]
Indeed after division by $p$ the phase is precisely $e^{-ikx}$. Variation in $s$ is uniformly integrable on each line, by monotonicity of the polar angle and the bounded radial variation of $\chi$. Thus (3) is uniformly bounded; the same proof applies with factor $T^{-1}$ to the second term in the expansion. Inside $r<T$ their total squared contribution is at most a constant times
$\int_0^T r\,dr/A_0(r)=O(T\log^{-\beta}T)=o(T\Lambda(T))$.

On $r>T$, the primitive is constant in $x$ for every fixed $y$. It is zero for $y>2T$. For $Y\in(0,2)$ the large bracket tends to $a_-(-d)\chi(Y/2)$ by Riemann–Lebesgue on the derivative, and also in $L^2(dY\,d\vartheta)$ by dominated convergence. The integral over $x>2T-y$ of $1/A_0(r)$ equals $2\Lambda(T)$, independently of $y$. This proves (2) with the displayed constant. By (1) of NWC33-01 the plane pairing is
\[
      \langle V_-,p\rangle
        =\frac{2\pi i T}{k}\overline{a_-(-d)}
                      \int_0^1\overline{\chi}+O(T^{-\infty}).
\]
The nonzero case in (1) supplies a smooth $h_0$ with $a_-(-d)\ne0$ by (3) of NWC33-02, i.e. the real incoming Green reciprocity. Taking the ratio, then cutoffs approaching one in $L^2(0,1)$, gives exactly (1). The analogous positive sign after division by $p$ has phase $e^{iky}$ independent of $x$. Its primitive is of order $T$ on the scaled region unless its partial integral vanishes, so it cannot be treated by discarding the opposite sign and retaining its leading plane pairing. A shell-normal input kills the plane pairing to all orders on both signs by NWC33-01.

The R998 bodies fall on the full-capacity side by their proved absence of pure matching, regardless of their actual smooth-belt match. The saturation argument by itself does not compel the tested coefficient $a_-(-d)$ to be nonzero on an arbitrary geometry.
