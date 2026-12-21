# Exact whole-circle matching of the two real leading conormals

## W1. The theorem

**Theorem W.** In the model mirror problem there are genuine finite smooth one-seam pairs $A,MA$ with no hidden common fluid, with both individual exteriors connected, with $JA=A$ and with the fixed five-jet of O1, for which the following assertions hold on the **same** difference chamber and outer envelope.

1. The complete chamber Dirichlet spectrum satisfies
$$
                  \lambda_1<1=\lambda_2=\lambda_3=\lambda_4<\lambda_5 .
$$
Its even part at one with respect to $J$ has dimension two.
2. The true exterior pressure under the sole unit wave $e^{iz}$ has leading coefficient $G(\theta)$ in $g=sG+O(s^2)$, with two independent directions. Here $s$ is distance on $\Sigma$ from the edge. There are two independent real functions $v_1^*,v_2^*$ from the genuine even part of that complete eigenspace such that
$$
       \partial_{\nu_Q}(v_1^*,v_2^*)^{\mathsf T}|_\Sigma
                              =s G(\theta)+O(s^2)
                  \quad\text{on the entire circle}.                \tag{W.1}
$$
The agreement is exact in every angular frequency at this order, including the constant mode. Neither pure-wave quadrature is replaced by freely chosen exterior data.
3. At the time of the leading-order alignment the graph displacements on the central wall may be taken flat at the seam, including on the buried side. The chamber and the true exterior are recomputed at all steps, including the distant end movements restoring the spectrum.

This statement concerns the first coefficient in the distance variable, not the entire face or infinitely many distance orders. The proof alone does not enforce $T_{10}=0$ or any analytic continuation criterion on the open exposed face. In particular it is distinct from the all-order *exterior-only* theorem. Here we use smooth controls compactly supported on successively smaller annuli. A positive-side analyticity requirement of an exact mirror solution would be a further issue for those controls.

## W2. Solving the principal two-function system with one real basis rotation

Use F and G. We seek $R=c_E-c_Q=0$. Take current even functions $c=(c_E+c_Q)/2$, $c_Q$ close to $1+i\cos\theta$ in $C^2$, as in F5 on a smaller fixed neighborhood. For the estimates first replace $c,c_Q,R$ by trigonometric polynomials $\widetilde c,\widetilde q,\widetilde R$ of bandwidth $N$ by Fourier truncation. We shall control the discarded tails below. The two approximating amplitudes are assumed close in $C^2$ to $1+i\cos\theta$. Write $\omega=\Im(\overline{\widetilde c}\,\widetilde c')$ so that $\omega/\sin\theta$ is strictly negative and bounded away from zero with smooth extension at the endpoints.

We solve the principal equation exactly for these truncated inputs:
$$
 \widetilde c X_1+\frac14 L_0(\widetilde c Y_1)
                 -\frac1{12} Y_1 L_0\widetilde c
              =-\frac{\pi}{16}(\widetilde R-i\mu\widetilde q).      \tag{W.2}
$$
Projecting by the imaginary part against $\overline{\widetilde c}$ gives
$$
      \omega Y_1'+\frac13\omega'Y_1=F,\qquad
 F=-\frac\pi8\left(\Im(\overline{\widetilde c}\,\widetilde R)
                               -\mu\Re(\overline{\widetilde c}\,\widetilde q)\right).
                                                                    \tag{W.3}
$$
On $0<\theta<\pi$ this is equivalent to
$$
          (|\omega|^{1/3}Y_1)'=\frac{F|\omega|^{1/3}}{\omega}.
$$
Thus take
$$
           \mu=
           \frac{\int_0^\pi \Im(\overline{\widetilde c}\,\widetilde R)
                                      |\omega|^{-2/3}\,d\theta}
                {\int_0^\pi \Re(\overline{\widetilde c}\,\widetilde q)
                                      |\omega|^{-2/3}\,d\theta}.
$$
The weight is integrable and the denominator is bounded below since the real product is strictly positive. Integrate from zero and divide by $|\omega|^{1/3}$. The choice of $\mu$ also permits integration from the right endpoint with the reversed sign, so there is a regular solution at both ends. Finally solve for the real $X_1$ by taking the real part of (W.2) against $\overline{\widetilde c}$ and dividing the resulting difference by $|\widetilde c|^2$.

We verify uniform regularity and bandwidth estimates for this solve. Use a complex strip $|\Im\theta|<a/N$ with fixed small $a>0$. Real products with conjugation on the real axis are continued by the polynomial $P^\#(\theta)=\overline{P(\bar\theta)}$. The uniform $C^2$ closeness of $\widetilde c,\widetilde q$ on the real circle persists with a bounded factor on the strip by the trigonometric maximum estimate in F6. In particular their products have the needed nonvanishing and $\omega/\sin\theta$ stays close to $-1$ there. Near either endpoint this last assertion follows by factoring the zero using the integral of the derivative on a straight segment. The zeros at the endpoints hold by evenness. The same analytic bounds give $\|\widetilde R\|_{\rm strip}\le C N E_0$ where $E_0=\|R\|_\infty$.

Near a zero use the signed angular coordinate $x$ centered there and write $\omega=xw(x)$. Then $w$ is even and uniformly close to a nonzero real constant on a fixed small real interval thickened to the strip. Put $W=|w|$ on the real interval, analytically extended with its fixed sign. The regular solution is
$$
       Y_1(x)=W(x)^{-1/3}
               \int_0^1 t^{-2/3}
                      \frac{F(tx)W(tx)^{1/3}}{w(tx)}\,dt .         \tag{W.4}
$$
This is holomorphic, even, and bounded by $C N E_0$. Away from the zeros ordinary integration in a zero-free strip gives the same bound using paths of bounded length and the already bounded endpoint values. The two solutions agree by the compatibility integral and uniqueness of analytic continuation. Thus $Y_1$ is a real even circle function with this strip bound, and the equation for $X_1$ by Cauchy estimates gives
$$
    |\mu|+\|X_1\|_{\rm strip/2}+\|Y_1\|_{\rm strip/2}
                                      \le C N^3 E_0.               \tag{W.5}
$$

## W3. A convergent sequence of actual deformations

Let $N_0$ be large and define integers
$$
         M_j=\lceil N_j(\log N_j)^2\rceil,\qquad
         N_{j+1}=\lceil N_j(\log N_j)^4\rceil .
$$
At step $j$ take $N=N_j$, $M=M_j$, $N'=N_{j+1}$. The accumulated central graph perturbation has angular bandwidth at most $M_{j-1}$ with initial bandwidth zero. While it and the basis displacement remain in a sufficiently small fixed neighborhood, F5–F6 show that the true current $c_E,c_Q$ are uniformly close to $1+i\cos\theta$ in $C^2$ and their tails beyond $N$ are bounded in $C^2$ by
$$
                             C e^{-c_1(\log N)^2}.                 \tag{W.6}
$$
Indeed for a holomorphic bounded function of strip width $\sigma$ the Fourier coefficients are bounded by $C e^{-|l|\sigma/2}$ by shifting the contour. Here $\sigma\ge c_*/M_{j-1}$ for $j>0$, and $N_j/M_{j-1}$ is bounded below by a fixed multiple of $(\log N_j)^2$. The polynomial losses in $N$ in summing the tail with two derivatives are absorbed by decreasing $c_1$. For the initial step use the fixed strip in F6. This proves the assumptions made for the truncated inputs in W2.

Solve (W.2), and truncate its resulting $X_1,Y_1$ at $M$ to get $X_1^\flat,Y_1^\flat$. By (W.5) their discarded tails through two angular derivatives are bounded by
$$
                           C e^{-c_2(\log N)^2}E_0 .               \tag{W.7}
$$
Each retained input has $C^k$ norm at most $C_k N^{2k+5}E_0$ for fixed $k$ by the mode count, enlarging $N_0$ if needed since $M\le N^2$. The choices of the truncations concern only the proposed motions. The actual PDE is never projected onto these modes.

Take $\delta=N^{-D_0}$ with a fixed integer $D_0>4k_0+40$ for the Fourier loss $k_0$ of (G.3). Add the displacement (G.1) built from the retained inputs, update $B$ by adding $i\mu B$, and use the **actual** four-control retuning at the new graph. The $\mathcal X$ norm of the central displacement plus the Euclidean norm of the basis change is bounded by
$$
                              C N^{L} E_0                          \tag{W.8}
$$
for a fixed $L$, for instance $L=D_0(K+1)+2K+6$ with the collar norm order $K$ of F1. In every other fixed $C^r$ norm the same bound holds with $K$ replaced by $r$ and a constant depending on $r$. Each pulse vanishes on an open seam neighborhood.

Let $E_{\rm new}$ be the supremum norm of the new *true* residual. We claim
$$
 E_{\rm new}
      \le C\left(e^{-c_3(\log N)^2}
                        +N^{-4} E_0+N^{2L} E_0^2\right),            \tag{W.9}
$$
with fixed $c_3>0$ and constants independent of the small prototype parameters. Assume the update has norm small enough to stay in a closed smaller neighborhood of F5. Taylor's formula with the uniform analytic bounds there supplies the quadratic remainder $C N^{2L} E_0^2$ in $C^2$, hence in the sum norm of Fourier coefficients by two integrations by parts. Apply (G.2)–(G.3) to the genuine linear term. In frequencies $|l|\le N'$, the sum of the weak errors in (G.3) is bounded by
$$
           C (1+N')^{k_0+1} N^{-D_0/2}N^5 E_0\le C N^{-4} E_0
$$
since $N'\le N^2$. Substituting the truncated amplitude data and the untruncated controls into the principal expression costs at most $C e^{-c_3(\log N)^2}$ on those frequencies in sum norm: use (W.6)–(W.7), the two derivatives in $L_0$, the retained polynomial bounds, and sum at most $2N'+1$ coefficients. The small neighborhood bounds $E_0$ by a constant. With these substitutions the new first-order residual cancels by (W.2), up to the old residual tail in (W.6). This estimates the low part of the updated residual. Its complement beyond $N'$ is estimated directly on the new solution by F6 with bandwidth $M$, giving (W.6) at the next scale. This proves (W.9).

Set $P=2L+8$. Choose $N_0$ sufficiently large in terms of the preceding **uniform** constants that (W.9) maps $E_0\le N^{-P}$ into $E_{\rm new}\le (N')^{-P}$. Indeed $N'/N$ is only a power of $\log N$ up to rounding, whereas the extra powers of $N$ on the right are strict and the exponential is smaller than any fixed power of $N^{-1}$. Also require the series of the bounds (W.8) with $E_0=N^{-P}$ to fit strictly into the chosen small neighborhood. Now choose the small $b$ and subsequently $\eta$ by F2–F5 so the initial mismatch from (F.3) is at most $N_0^{-P}$. These are **fixed positive** parameters from this point on. No limit of vanishing central scale or disconnected bodies is taken in the solution.

Induction proves these bounds at every step. Moreover for every $p\ge P$ the current residual is eventually bounded by $N^{-p}$. Starting from $P$, if the assertion holds for $p$, (W.9) gives it for $p+1$ after increasing the first index, since $(N')^{p+1}$ times the right side tends to zero. This proves the assertion for arbitrarily large integers $p$. Thus (W.8) at every fixed order gives summable changes in that norm. The central graph converges smoothly to a graph flat **relative to the starting one** at the seam. The finite far parameters converge by continuity of the same retuning map, and the basis stays invertible and converges by the total cost. The uniformly gapped cluster remains the complete triplet and all physical solution coefficients converge by F5. In particular the limit has $R=0$ pointwise on the entire circle. The angle between the two leading directions near $\theta=0,\pi$ stays nonzero by $C^2$ closeness of the normalized pair to $1+i\cos\theta$ and the invertibility of $T_b$.

The deformations preserve the single crossing, the tree attachment topology, absence of hidden fluid, positive asymmetric volume and both individual connected exteriors as in O4. They occur only on the chosen fixed scaled central collar and distant end patches, away from the very thin tube. The common smallness radius here is valid even as $\eta$ is initially chosen small: both kinds of patches have uniform clearance in their own units and do not meet the attachment neighborhoods, and the local crossing is protected by its fixed first jet. The opposite arms of $A$ join smoothly, and $J$ is preserved by the even inputs and the parity-preserving full retuning. By F1 the two physical comparison modes are the entries of $-T_b^{-1}(\Psi_0,\Psi_1)^{\mathsf T}$ after the solved basis change. Converting from the scaled distance to physical distance multiplies both leading coefficients by $b^{-2}$. This proves (W.1).

## W4. The next row

The sign conversion in F1 permits one additional direct check. In chamber coordinates $p=-u$, $q=a$ the necessary continued Taylor polynomial of the *normalized chamber pair* is $-W_E(-p,q)$. In (G.7) the cubic graph coefficient changes sign between the two quadrants and $\sin(2\varphi)$ changes sign under this reflection while $\cos(4\varphi)$ does not. Thus after (F.2) all degree-four terms in (G.7) already agree except the free chamber coefficient
$$
                              d_Q(\theta)=0 .                      \tag{W.10}
$$
This is the next required equation. It contributes at order three of the normal pressure, with no new arbitrary choice of a mode outside the complete triplet. The argument above cancels $d_Q$ in a derivative formula; it does **not** cancel its actual value in the field. No claim of full-face compatibility follows.
