# NWC33-01. Two delayed wave pulses and sharp Newton costs without a trapping hypothesis

Use $H=-\Delta_{\rm Dir}$ on $G=G_A$, $\Gamma$ the complete trace on $\partial B$, $f=\Gamma^*h$ for $h\in C^\infty(\partial B)$ and $S(t)=\sin(t\sqrt H)/\sqrt H$. All integrals are three-dimensional unless noted. Use the conjugate-linear first slot, $r=|x|$ after an origin choice, $p=e^{ik d\cdot x}$. For $\sigma=\pm1$ and a fixed nonzero $\chi\in C_c^\infty(0,1)$ put
\[
        V_\sigma(T,\chi)=\int_0^T e^{i\sigma k t}\chi(t/T)S(t)f\,dt .
\]
Write $W(s)=(H-(s+i0)^2)^{-1}f$ for real nonzero $s$ with remote phase $e^{isr}$ even at negative $s$. Denote by $a(s,\omega)$ its coefficient of $e^{isr}/r$, $a_\sigma=a(\sigma k,\cdot)$. Error bounds $O(T^{-\infty})$ mean every inverse power for fixed data.

Then
\[
 \langle V_\sigma(T,\chi),p\rangle
   =\frac{2\pi\sigma T}{ik}\ \overline{a_\sigma(\sigma d)}
                    \int_0^1\bar\chi(t)\,dt+O(T^{-\infty}).                \tag{1}
\]
For $h\ne0$ define $j=0$ if $a_\sigma\ne0$ and $j=1$ otherwise. This index is the same for both signs. The profiles
\[
 b_\sigma(y)=\frac{(-i)^j}{|y|}
       \chi^{(j)}(|y|)\,\partial_s^j a(\sigma k,\hat y)
\]
are nonzero. With the test fields extended by zero through $A$,
\[
 \begin{split}
  T^{2j-1}\|e^{-ikr}V_-\|_{\dot H^{-1}(\mathbb R^3)}^2
         &\longrightarrow\frac1{4k^2}\|b_-\|_{L^2}^2,\\
  T^{2j-3}\|e^{-ikr}V_+\|_{\dot H^{-1}(\mathbb R^3)}^2
         &\longrightarrow\|b_+\|_{\dot H^{-1}(\mathbb R^3)}^2 .
 \end{split}                                                           \tag{2}
\]
Thus fixed shell-normal drives have a nonzero derivative profile but a pairing smaller than every inverse power. The latter is true even for any fixed drive whose amplitude vanishes only in the tested direction.

## Expansion of a late pulse

The trace theorem puts $f$ in the dual of the inhomogeneous Dirichlet form domain and the spectral theorem gives $\|S(t)f\|_2\le C(1+t)$. Finite propagation confines $V_\sigma$ to $r<T+C$, by supported smooth approximation in the form dual. With Fourier sign $e^{ist}$ for the causal transform, $1_{t>0} S(t)f$ has transform $W(s)$ in distributions by the Laplace transform and limit. Insert a smooth frequency cutoff equal to one near $s_0=\sigma k$ and supported in a small neighborhood of that frequency. The pairing test is $T\hat\chi(T(s-s_0))/(2\pi)$ where $\hat\chi(\xi)=\int e^{-i\xi t}\chi(t)dt$. Outside the frequency neighborhood all its Schwartz seminorms are rapidly small, so the discarded contribution is $O_{L^2(G)}(T^{-\infty})$ by temperedness.

On the retained interval the compact restrictions of $W(s)$ are smooth in frequency and
\[
       C(s,r,\omega)= r e^{-isr} W(s,r\omega)
           =a(s,\omega)+O(1/r)
\]
has a full smooth expansion in inverse radius with fixed angular and frequency derivatives. These are the local outgoing resolvent and layer facts of 76-DR546 and N231. A free single layer of the compact source is corrected on $\partial A$ by the exterior Dirichlet solution, smooth near either real sign by uniqueness and local analytic inversion of the compact boundary problem. The expansion follows by factoring out $e^{isr}/r$ in the compact kernels. No decay-in-time estimate is used.

In any fixed bounded region the contribution is rapidly small in $L^2$ by Taylor expansion and $\chi^{(l)}(0)=0$ for all $l$. For remote $r<T+C$ expand $C$ in frequency at $s_0$, with $\xi=T(s-s_0)$ and $e^{i\xi r/T}$ left intact. This gives
\[
 V_\sigma=\frac{e^{is_0r}}r\sum_{l=0}^N
       \frac{(-i)^l}{l!\,T^l}\chi^{(l)}(r/T)
                 \partial_s^l C(s_0,r,\omega)
                +O_{L^2}(T^{-N-1/2}).                                \tag{3}
\]
The Taylor remainder after integration against $|\hat\chi(\xi)|$ is bounded by $C_N r^{-1}T^{-N-1}$. The main terms are within the same support ball. The inner-wall trace derivatives are rapidly small by localized elliptic estimates: integration in time gives $(H-k^2)V_\sigma=-2is_0 T^{-1}V_\sigma(\chi')-T^{-2}V_\sigma(\chi'')$ and the same compact $L^2$ bound holds for all differentiated envelopes.

## Exact leading pairing

Stationary phase in (3), or integration by parts in $\omega\cdot d$, gives (1) to $o(T)$ using
\[
 \int_{S^2}e^{ikr\omega\cdot d}g(\omega)\,d\omega
   =\frac{2\pi}{ikr}
      [e^{ikr}g(d)-e^{-ikr}g(-d)]+O_g(r^{-2}).
\]
The nonmatching oscillation averages to zero and the remainders in (3) pair against a plane of $L^2$ norm $O(T^{3/2})$ on the support. For the improved error put $P_\chi(T)=\langle V_\sigma(T,\chi),p\rangle$. Pair the equation above with $p$. Since the remaining boundary integral at $\partial A$ is rapidly small, this gives
$2is_0 P_{\chi'}(T)=T^{-1} P_{\chi''}(T)+O(T^{-\infty})$. Iterating with the polynomial bound for every fixed envelope proves $P_{\chi'}=O(T^{-\infty})$. Differentiation in $T$ gives
$T\partial_T P_\chi=P_{-t\chi'}=P_\chi+O(T^{-\infty})$. Integration for $P_\chi/T$ from infinity proves (1).

## Null drives and the dephased norm

If $a_\sigma=0$, uniqueness at that sign gives $W(s_0)=0$ outside $B$, hence $W(s_0)={\bf1}_\Omega\phi$ for a full shell Dirichlet mode. A layer has continuous trace, and its distributional equation gives $h=\partial_{\nu_B}\phi$. Conversely any such drive realizes the compact solution at both signs. If the far derivative vanished, the differentiated field would also vanish outside $B$ by exterior uniqueness, as the original field is zero there. Its shell restriction would have zero trace and solve $(H_\Omega-k^2)\dot W=2s_0\phi$, impossible by pairing with $\phi\ne0$. This proves the assertions about $j$ and $b_\sigma$. In the null case $C(s_0,r,\omega)=0$ at every remote radius, not only at leading order.

After demodulation the leading term in (3) is
$T^{-1-j}e^{i(s_0-k)r}b_\sigma(x/T)$. There is an expansion to any further inverse powers with smooth compact annular profiles in $x/T$. An $L^2$ error supported at radius $O(T)$ costs at most $CT$ times its norm in $\dot H^{-1}$ by Hardy duality. For $\sigma=+$ the formula follows by exact Newton scaling. For $\sigma=-$ use, for any fixed smooth annular $b$ and $\lambda\ne0$,
\[
 \|e^{i\lambda r}b(x/T)\|_{\dot H^{-1}}
      =T^{3/2}\big(|\lambda|^{-1}\|b\|_2+O(T^{-1})\big).
\]
Indeed an approximate inverse Laplacian is $e^{i\lambda r}[\lambda^{-2}b(x/T)+T^{-1}b_1(x/T)]$ where the smooth annular $b_1$ cancels the order $T^{-1}$ term by multiplication by $\lambda^{-2}$ of its negative. The remaining $L^2$ error has size $O(T^{-1/2})$, hence Newton norm $O(T^{1/2})$ by Hardy duality. The gradient of the approximate solution has the asserted leading norm. This proves both parts of (2).
