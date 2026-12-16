# NWC33-04. A compact time filter with superexponential suppression of all other shell frequencies

Let $\Omega=B\setminus\bar A$ with the actual full Dirichlet spectrum $\lambda_j^2$ including all multiplicities. Fix $0<\beta<1/4$ and $0<\epsilon<1/3$. There exist even real kernels $\psi_T$ supported on $[-\beta T,\beta T]$ with Fourier transforms $J_T(s)$ satisfying
\[
 \begin{split}
 &J_T(\pm k)=1,\qquad \sup_{s\in\mathbb R}|J_T(s)|\le1+o(1),\\
 &\sup_{j:\lambda_j\ne k}(1+\lambda_j)^q |J_T(\lambda_j)|
                        \le e^{-cT^{1+\epsilon}}
                       \quad\text{for each fixed }q\ge0.
 \end{split}                                                           \tag{1}
\]
No gaps between distinct high frequencies are required. In particular one can afford the growth $(C T)^{C T}$ of radial continuation for angular orders proportional to the horizon.

Indeed put $\Lambda=T^\epsilon$, $\tau=4/\Lambda$, $N=2\lfloor\beta T/(2\tau)\rfloor$, $b(s)=\sin(\tau s)/(\tau s)$ and
\[
 P(s)=\prod_{\lambda_j\le\Lambda,\ \lambda_j\ne k}
                  \frac{\lambda_j^2-s^2}{\lambda_j^2-k^2},
 \qquad
 J_T(s)=P(s)\frac{b(s-k)^N+b(s+k)^N}{1+b(2k)^N}.
\]
These are transforms of real even compactly supported kernels by the $N$ convolutions of normalized interval indicators, frequency shifts, and the differentiations represented by $P$. The degree is $O(\Lambda^3)$ by comparison with an enclosing cube; the available order of continuous differentiability tends to infinity because $N\asymp T\Lambda$.

The bound $\sum_{\lambda_j\le\Lambda,\ \lambda_j\ne k}|\lambda_j^2-k^2|^{-1}\le C(1+\Lambda)$ follows by dyadic counting and the fixed isolation of $k$. Hence
$|P(s)|\le\exp(C\Lambda|s^2-k^2|)$. On $|s|\le\Lambda$ each sinc power is at most $\exp(-cT(s\mp k)^2/\Lambda)$ by the ordinary sinc bound on a fixed interval. Near either center the exponent of the product is bounded above by $C'\Lambda^3/T=o(1)$ by completing the square, and outside that fixed small neighborhood its own term is exponentially small in $T/\Lambda$. More explicitly write $|s^2-k^2|\le |s\mp k|^2+2k|s\mp k|$ and absorb the square by the negative Gaussian. This proves the uniform estimate on the interval since the two center neighborhoods are disjoint. For $|s|\ge\Lambda$ use $|b(s\pm k)|\le\Lambda/(2|s|)$ for large $T$ together with $\log^+|P(s)|\le C\Lambda^3\log(2+|s|)$. As $\Lambda^3\log\Lambda=o(T\Lambda)$, this proves (1) there even with the indicated fixed polynomial weights. The remaining shell frequencies are exact zeros except at the specified $k$.

## Dynamic consequence of the entire control interval

Let $f_T$ on $G_A$ have local $L^2$ norm bounded by a fixed power of $T$ on balls of radius $C T$ for each fixed $C$. Suppose in distributions
\[
             \Gamma S(t)f_T=0\quad(|t|<T).                            \tag{2}
\]
The wave is defined locally by finite propagation and $S$ as in NWC33-01. All dual annihilators of the controls have (2), by oddness in $t$, with $f_T=p+g_T$. Any polynomial bound on the modulated gradient energy of $g_T$ gives the required local estimate by Hardy's inequality. Define
\[
 W_T(t)=\psi_T*_{t}\partial_t S(t) f_T,\qquad
 \phi_T=\Pi_k(f_T|_\Omega),
\]
with $\Pi_k$ the complete shell projection. Then the restriction of $W_T$ to $\Omega$ satisfies
\[
   W_T(t)|_\Omega=\cos(kt)\phi_T+
                         O_{H^q(\Omega)}(e^{-c' T^{1+\epsilon}})
          \quad(|t|<(1-\beta)T)                                       \tag{3}
\]
for every fixed spatial order, also with any fixed number of time derivatives. First restrict $S(t)f_T$ to the shell. This is its Dirichlet wave evolution there, since it has zero trace on both walls, finite local energy and the stated initial velocity. The identity holds for the entire interval by energy uniqueness on the bounded shell. Differentiation and convolution within the time margin now give the exact spectral multipliers in (1). The spatial estimates follow from the spectral theorem for fixed powers and the ordinary Dirichlet elliptic estimates. This argument is valid for the given finite horizon and uses no comparison of delayed waves across different obstacles.
