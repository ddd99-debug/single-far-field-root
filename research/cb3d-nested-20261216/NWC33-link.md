# NWC33-03. A causal wall pulse recovering the linking of the two real signs

Fix a real vector $\alpha$ with $|\alpha|<1$. Replace the modulation in $K^w(T)$ by $e^{-ik\alpha\cdot x}$ and denote the cost by $K^w_\alpha(T)$. The original plane is unchanged. With
\[
 w_\alpha(\theta)=|\theta-\alpha|^2,\qquad
 S_A=I+\frac{ik}{8\pi^2}F_A,\qquad
 l(\eta)=S_A(\delta_d+\eta)-\delta_d,
\]
where $F_A$ is the FF4 far-field operator at the given $k$, one has
\[
 \lim_{T\to\infty} K_\alpha^w(T)/T
 =4\pi^2\min_{\eta\in\mathcal H}
       \int_{S^2} w_\alpha(\theta)
        \big(|\eta(\theta)|^2+|l(\eta)(\theta)|^2\big)d\theta .            \tag{1}
\]
An empty minimum is infinite. In particular both terms involve one and the same physical density. The lower bound is again approached with a fixed finite collection of spatial loads as the time horizon grows, then taking the supremum over those choices. The new point is the exact pulse at the initial time needed to join the two signed tests, including all shell resonances. Without it, optimizing independently in the two different amplitude spaces may lose this constraint.

## Amplitudes and their missing subspace

In the notation of NWC33-01 normalize directions by momentum, writing
$b_\pm(f,\theta)=a(\pm k,\pm\theta)$ for the fixed spatial load $f$. These symbols in this note omit the temporal envelope. Allow both actual surface loads $\Gamma^*h$ and compactly supported $L^2$ volume loads. The expansion and pairing of NWC33-01 apply also to the latter, by the same compact resolvent argument. The plane reciprocity identities are
\[
 4\pi b_-(f,\theta)=\langle U_A^{+,\delta_\theta},f\rangle,\qquad
 4\pi b_+(f,\theta)=\langle U_A^{-,\delta_\theta},f\rangle ,
\]
where the two totals keep the same incident plane in direction $\theta$ with respectively outgoing or incoming correction. Hence
\[
                        b_+(f)=S_A b_-(f).                              \tag{2}
\]
In fact on smooth Herglotz densities $g$ the incoming-determination total $U_A^{-,g}$ equals $U_A^{+,S_A^*g}$: at infinity both have the identical outgoing coefficient by the signed spherical expansion, and a difference satisfying the incoming radiation condition and the zero wall is zero. Unitarity and the coefficients here are those of NWE-4 or follow by the flux identity and compact Fredholm perturbation of identity. Pairing on the compact load proves (2).

Put $\mathcal M=\overline{\{b_-(\Gamma^*h)\}}$ in $L^2(S^2)$. By reciprocity $\mathcal N=\mathcal M^\perp$ consists of Herglotz directions with zero total trace on $\partial B$. Restriction of such a total to $\Omega$ is injective into the complete shell eigenspace $E_k$; a zero restriction forces the total to vanish everywhere by continuation and its entire incident wave to vanish by outgoing uniqueness. Consequently
\[
       P_{\mathcal N}\{b_-({\bf1}_\Omega\phi):\phi\in E_k\}
                      =\mathcal N .                                    \tag{3}
\]
Indeed a direction orthogonal to the displayed finite-dimensional range has its own shell total orthogonal to every mode, and is zero.

## The linked control

Let $\phi\in E_k$ and $f={\bf1}_\Omega\phi$, zero extended to $G$. Then $(H-k^2)f=\Gamma^*\partial_{\nu_B}\phi$ in the form dual. For an envelope $\psi$ constant near $0$ and zero near $1$ one has the exact identity
\[
 V_\sigma^{(H-k^2)f}(T,\psi)
   =\psi(0) f-\frac{2i\sigma k}{T}V_\sigma^{f}(T,\psi')
                 -\frac1{T^2}V_\sigma^f(T,\psi'').                       \tag{4}
\]
It follows by using $H S=-S''$, $S(0)=0$, $S'(0)=I$ and integrating twice. All terms are justified first spectrally on bounded intervals of $H$ then by convergence in the form dual and $L^2$. Choose $\psi'=\chi\in C_c^\infty(0,1)$ arbitrarily and take the **single actual surface drive**
\[
     -\frac{T}{2ik}
       (e^{ikt}-e^{-ikt})\,\psi(t/T)\,\partial_{\nu_B}\phi.
\]
The two compact terms in (4) cancel exactly. The resulting field is
\[
  V_+^f(T,\chi)+V_-^f(T,\chi)
        +\frac{1}{2ikT}[V_+^f(T,\chi')-V_-^f(T,\chi')] .                 \tag{5}
\]
This drive is allowed in the supremum by smooth truncation near $t=0$ for each fixed $T$. The $L^2$, Newton and pairing errors tend to zero by the finite propagation estimates in NWC33-02. In particular no volume control is actually added. The last pair in (5) is of lower order in the estimates below.

## Passage to the sharp norm

Superpose (5) with any two independent wall pulses $e^{\pm ikt}\chi(t/T)h_\pm$. Their leading amplitudes, in negative then positive order, are
\[
   g_-=m_-+b,\qquad g_+=S_A(m_++b),\qquad
   m_\pm=b_-(\Gamma^*h_\pm),\quad b=b_-(f).
\]
By (3) their closure is precisely
\[
 \mathcal L=\{(g_-,g_+):g_--S_A^*g_+\in\mathcal M\}.                   \tag{6}
\]
The limit of the plane pairing divided by $T$ is
\[
   \frac{2\pi}{ik}\,[\overline{g_+(d)}-\overline{g_-(d)}]\int_0^1\bar\chi .
\]
This formula is first on the generated smooth pairs. The squared Newton norm divided by $T$ tends to
\[
   k^{-2}\|\chi\|^2
       \int_{S^2}\frac{|g_-|^2+|g_+|^2}{w_\alpha}.
\]
To verify the latter apply the last proof of NWC33-01 to phases $\pm kr-k\alpha\cdot x$. On the scaled annulus the squared length of each phase gradient is bounded below by $k^2(1-|\alpha|)^2$. Use its reciprocal for the leading inverse Laplacian amplitude and one more smooth correction. Cross terms are oscillatory with phase $2kr$ on the annulus, so vanish in the scaled limit.

If $\mathcal H$ is empty the independent negative pulses already give unbounded limiting ratios by the equivalence of weights and NWC33-02. Otherwise on the generated subspace and for every $\eta\in\mathcal H$ one has
\[
   \overline{g_+(d)}-\overline{g_-(d)}
                  =\langle g_-,\eta\rangle-\langle g_+,l(\eta)\rangle .   \tag{7}
\]
Indeed $\delta_d+\eta$ annihilates every $m_\pm$ by the true vanishing trace. Substitute $S_A(\delta_d+\eta)=\delta_d+l(\eta)$ to cancel the common $b$. The entire set of representatives of the continuous functional (7) is obtained this way since $\mathcal L^\perp=\{(n,-S_A n):n\in\mathcal N\}$ and $\mathcal H$ has direction space $\mathcal N$. The norm of the functional on (6) with weight $1/w_\alpha$ is thus the minimum of the dual norm with weight $w_\alpha$. Taking envelopes approaching the constant one proves the lower bound of (1). Its upper bound follows from the cutoff argument of NWC33-02 with the two oscillations now both retained. Their remodulated leading gradients have squared factors $k^2 w_\alpha$ in momentum directions, the incoming and outgoing coefficients have moduli $(2\pi/k)|\eta|$ and $(2\pi/k)|l(\eta)|$ respectively, and the cross term averages to zero. Approximation of rough densities uses the same Schur estimate.
