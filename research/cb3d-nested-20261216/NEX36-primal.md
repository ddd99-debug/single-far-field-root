# NEX36-4. Sharp nonlinear correction costs on genuine matched walls

The estimates in this note vary an entire angular function under an error constraint on the **whole** pressure experiment. They do not impose finitely many angular output conditions. Use all the hypotheses of NEX36-3 (2), including any smooth atom-free basis there, and take $h=h_+$ to minimize $J$ among matching diffuse corrections to the prescribed atom at these walls. In particular this applies to the genuine analytic strictly separated mixed pair of R998. Let $h\ne0$; hence these walls do not admit the pure illumination. Continue to use the complete trace $T$ and its $X=H^{1/2}_{\rm ax}(\partial B)$ norm.

Write $r=R/\log R$, where $R\to\infty$ sets the accuracy. Define
\[
       j_R(L)=\inf\{ J(h+g):\quad
             \|g\|_2\le L,\qquad \|Tg\|_X\le e^{-R}\}.               \tag{1}
\]
This is exactly the remaining cost for the total illumination $\delta_d+h+g$ because $T(\delta_d+h)=0$. The coefficient of the point mass stays one. For any constant $L_0>0$ one has
\[
\begin{array}{ll}
 J(h)-j_R(L)=\displaystyle(2\sqrt{4\pi}J(h)+o(1))\,L/r
                         & (L_0\le L=o(r)),\\[2mm]
 j_R(L)\not\longrightarrow0\ \text{along any bounded-}L/r\text{ sequence},\\[1mm]
 j_R(L)=\displaystyle\frac{1+o(1)}{4\pi\log(L/r)}
                         & (L/r\longrightarrow\infty).
\end{array}                                                        \tag{2}
\]
More precisely every sequence with $L/r$ bounded has positive lower limit in the second line. These are sharp statements at fixed actual geometry. The third line describes hiding the prescribed atom, not realizing it physically. We also prove the corresponding precise distinction in §5.

## 1. Low coefficient extraction

First suppose $L$ is bounded by a fixed power of $r$. Take a small fixed $\epsilon\in(0,1/4)$, $N=\lfloor(1-\epsilon)r\rfloor$ and $n=\lfloor(1-2\epsilon)r\rfloor$. For each admissible $g$ in (1), (6) of NEX36-3 gives
\[
       \|\Pi_N D(g-\alpha(w))\|_2\le e^{-c_\epsilon R}
\]
for some $w\in E$. The coefficients of $\alpha(w)=t_+\alpha_++t_-\alpha_-+\sum u_j\eta_j$ are bounded by $C(1+L)$ because the actual solution has shell $H^1$ norm at most $C\|g\|_2$ and the finite basis of restrictions is independent. We may remove $D$ in returning to the lower cutoff:
\[
    \|\Pi_n(g-t_+\alpha_+-t_-\alpha_--u)\|_2\le e^{-c'_\epsilon R},
                    \qquad u=\sum u_j\eta_j.                        \tag{3}
\]
Indeed approximate $D^{-1}=e^{-ik\omega\cdot x_0}$ by its Taylor polynomial of order $N-n$. Its sup error is at most $(C/(N-n))^{N-n}$, and multiplying a degree $n$ test by this polynomial stays within degree $N$. The full difference $D(g-\alpha(w))$ has total variation $O(1+L)$ and a unit $L^2$ polynomial test of degree at most $n$ has sup norm $O(n+1)$ by the addition formula. These prove (3) by duality. The choice of an off-axis test ball is thus harmless.

Projection away from the span of the smooth $\Pi_n\eta_j$ in (3), using (4) of NEX36-3 and the bounded couplings to that smooth block, yields
\[
      \sqrt{|t_+|^2+|t_-|^2}
          \le (1+o(1))\frac{\sqrt{4\pi}}n
                            (L+e^{-c'_\epsilon R}).                 \tag{4}
\]
Since $a=Wh$ is smooth and annihilates this diffuse block before truncation, for each fixed $m$,
\[
            \langle a,g\rangle=t_+J(h)+t_- b_-+
                                       O_m((1+L)n^{-m}).            \tag{5}
\]
These formulas hold for arbitrary admissible $g\in L^2$, with no regularity of the perturbation assumed.

## 2. The reverse atom has a full quadratic penalty

Use the real vector multiplier $V=(\omega-d)/\sqrt2$. Then $J(g)=\|Vg\|_2^2$, $V(d)=0$ and $|V(-d)|=\sqrt2$. Applying $\Pi_{n-1}V$ componentwise to (3) kills the positive point exactly and preserves the entire projected negative point. All its tests have degree at most $n$ before applying (3). The smooth parts form a vector subspace from $Vh_+,Vh_-,V\eta_j$. Project away from this whole fixed smooth span after truncation, dropping dependent generators if needed. The norm of the truncated negative point times $V(-d)$ is $\sqrt2\, n/\sqrt{4\pi}$ and its projection to that smooth span stays bounded. Thus
\[
                      J(g)\ge c n^2 |t_-|^2-e^{-c''_\epsilon R}.    \tag{6}
\]
This argument needs a vector multiplier of degree one, since multiplication by the scalar square root of $W$ would not preserve the angular cutoffs.

Apply (4)–(6) to
\[
             J(h)-J(h+g)=-2\Re\langle a,g\rangle-J(g).
\]
The terms involving $t_-$ together are at most $O(n^{-2})$ by completing the square. The remaining part gives the upper bound for the first line of (2), sending $\epsilon\downarrow0$ after the limit. Although the linear dual constant of NEX36-3 contains both atoms, the nonlinear descent at bounded cost only sees the forward one.

## 3. Sharp descent and the critical norm

For a finite zonal series $K=\sum c_l Y_l(d)Y_l$, put $c_l=0$ after its final degree. Directly from the three-term Legendre recurrence,
\[
 \|K\|_2^2=\frac1{4\pi}\sum_{l\ge0}(2l+1)|c_l|^2,\qquad
             J(K)=\frac1{4\pi}\sum_{l\ge0}(l+1)|c_l-c_{l+1}|^2.     \tag{7}
\]
The identity extends by $L^2$ approximation, or by continuity of multiplication by $V$. Take $N=\lceil(1+\epsilon)r\rceil$ and the point kernel $K$ equal to one in these multipliers through $N$, tapering linearly to zero over $m=\lceil\sqrt{N(1+L)}\rceil$ additional degrees. If $L=o(r)$ and $L\ge L_0$, then $1+L=o(m)$ and $m=o(N)$. We have
\[
 \|K+h\|_2=(1+o(1))N/\sqrt{4\pi},\qquad
 J(K+h)=O(1+N/m),\qquad
 \langle a,K+h\rangle=J(h)+o(1)
\]
by (7) and smoothness of $a$ with $a(d)=0$. Put $g=-L(K+h)/\|K+h\|_2$. The unattenuated trace $T(K+h)$ is $O((C/N)^N)$ by the tail estimate of NEX36-3. Thus this choice is admissible, and its quadratic cost is $O((L/N)^2(1+N/m))=o(L/N)$. The linear term gives the reverse inequality of the first line in (2) after $\epsilon\downarrow0$.

For the critical obstruction and the larger budgets we first record a general fact. Whenever the pure column at the fixed pair is nonmatching,
\[
 \|T(\delta_d+f)\|_X\le e^{-R}\quad\Longrightarrow\quad
     \left|1+\int f\,d\omega\right|\le C(\sqrt{J(f)}+e^{-R}).        \tag{8}
\]
Indeed $T$ has a smooth kernel in direction with values in $X$. Before axial averaging one can use the full trace space. Its difference from its value at $d$ is bounded in norm by $C|\omega-d|$. Integrating this difference against $f$ gives $O(\sqrt{J(f)})$, and the vector $T\delta_d$ is fixed nonzero. The identical computation works for every fixed spatial derivative of the incident field on every fixed compact set.

If $L/r$ is bounded and $f=h+g$ had $J(f)\to0$, (8) would imply $H(\delta_d+f)\to0$ in all such local norms. In particular the actual field $U_A[Hg]$ would converge on the shell to $-U_A[p+Hh]$. By (5) of NEX36-3 and independence of the basis this gives
\[
                    t_+\to-1,\qquad t_-\to0,\qquad u\to0             \tag{9}
\]
in the representation (3). It would follow that $\|\Pi_n f\|_2/n\to1/\sqrt{4\pi}$ from (3) and (4) of NEX36-3. This is impossible. In fact on $W<\delta/n^2$ the $L^1$ norm of $f$ is $O(\sqrt\delta)$ since $\|f\|_2=O(n)$ and the cap area is $2\pi\delta/n^2$. Its contribution to the projected $L^2$ norm is at most $C n\sqrt\delta$ by the addition formula. Off this cap the full $L^2$ norm is at most $n\sqrt{J(f)/\delta}$. First pass to the limit and then let $\delta\downarrow0$. This proves the second line.

## 4. Supercritical budgets

If $L/r\to\infty$, take $N=\lceil(1+\epsilon)r\rceil$, $m=\lfloor L\rfloor$. For large $R$, $m>N$. Choose $K$ as in (7) with $c_l=1$ through $N$, $c_m=0$ and
\[
 c_l-c_{l+1}=\frac{1}{(l+1)H_{N,m}},\qquad
                H_{N,m}=\sum_{l=N}^{m-1}\frac1{l+1}
                 \quad(N\le l<m).
\]
Then $g=-h-K$ has norm at most $\|h\|_2+m/\sqrt{4\pi}<L$ for large $R$, the entire trace is admissible by the same tail estimate, and $J(h+g)=J(K)=1/(4\pi H_{N,m})$. This proves the claimed upper bound even without any spanning condition. In fact its residual incident wave is $p-HK$, which converges to zero in every local smooth norm.

For the lower bound take any sequence of admissible choices with $J(f)\to0$, $f=h+g$. Otherwise the lower bound is immediate along a subsequence bounded away from zero. First consider sequences on which $L$ is bounded by some power of $r$. Formula (9) still holds, using the argument based on (8) and the fixed geometry. Let $a_l=\langle Y_l,f\rangle/Y_l(d)$. By (3) at $l=n$ and (9),
\[
                              a_n=-1+o(1).
\]
On the other hand from $\|f\|_2\le L+\|h\|_2$ and the first formula of (7) there is an index $l_*$ between $m'$ and $2m'$ with $a_{l_*}=o(1)$, where $m'=\lceil L\log(L/r)\rceil$. The second formula of (7) and Cauchy–Schwarz give
\[
          J(f)\ \ge\ \frac{|a_n-a_{l_*}|^2}
                    {4\pi\sum_{l=n}^{l_*-1}1/(l+1)}
                =\frac{1+o(1)}{4\pi\log(L/r)} .                    \tag{10}
\]
For sequences where $\log L/\log r\to\infty$, (8) gives $a_0=-1+o(1)$ directly, using the constant harmonic normalization. Use (10) starting at 0 instead of $n$. The denominator has the same asymptotic because $\log(L/r)\sim\log L$. Every sequence has a subsequence of one of these two types, proving the last assertion in (2).

## 5. Physical interpretation and precise limitations

The second and third lines give the exact escape threshold of the permitted angular norm for making this weighted residual vanish for the specified complete chambers. Identity (8) applies more generally and shows why the apparent weighted success would have no force as an original counterexample. At nonmatching geometry the total incident field of every such near-minimizing sequence with $J(f)\to0$ actually converges to zero on compact sets. This is distinct from removing the additional incidence in the original experiment, which fixes $p$.

For varying walls in a smooth compact family retaining the full clearance, the kernel constants before division by $\|T\delta_d\|_X$ in (8) can be uniform by exterior stability. Thus a vanishing $J(f)$ and a vanishing trace force either a true pure matched limit, or the same incident collapse on each subsequence whose pure gap stays positive. Neither the weak correction measure nor the assigned coefficient of the atom alone protects against this collapse. The original problem requires actual removal of the whole correction. No proof of a pure matched limit or universal lower bound for arbitrary geometries follows here.
