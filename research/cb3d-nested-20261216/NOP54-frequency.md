# NOP54-8. Localization of every low-frequency ordinary pole measurement to the omitted continuum

Use NOP54-2 to NOP54-5 on the actual one-sheet finite expanding correspondence. Work in the real disk chart of N287, $x=z+i\rho$, $x=\psi(X)$, $b=b(\xi)$. Fix the common holomorphic weight of NOP54-3. If $g$ is entire with $|g(z)|\le C\exp(C|z|)$ and $j$ is any integer, put
\[
  T_j(g)=\lim_{\epsilon\downarrow0}
      \int_M (H^*(\xi)H(b))^\epsilon\,\xi^j\,g(\psi(b))\,d\ell .
                                                                    \tag{1}
\]
Use the same individual holomorphic powers as NOP54-5. Then the limit exists, is independent of that weight, and for every $\delta>0$
\[
  |T_j(g)|\le C_\delta
       \bigg(1+\int_M |b|^{-|j|}\,d\ell\bigg)
                     \sup_{\operatorname{dist}(z,L)\le\delta}|g(z)|. \tag{2}
\]
Here $C_\delta$ is independent of $j,g$ and the growth constants of $g$. The same formulas define continuous functionals of entire functions by compact convergence. For arbitrarily large growth the extension is by that convergence without a claim that the particular weights of (1) suffice.

With N452 one obtains, for $|T|\to\infty$ in the complex plane and $|j|=o(|T|/\log|T|)$,
\[
  \big|T_j(e^{iTz})\big|
            \le\exp\left(\max_{z\in L}\Re(iTz)+o(|T|)\right).        \tag{3}
\]
For real $T$ the exponential rate is at most $\rho_L$, strictly below each of the two physical maximal transverse radii in NOP54-5. The same bound holds upon replacing $\xi^j$ in (1) by trigonometric polynomials of that degree bound with coefficient sum $\exp(o(|T|))$ or smaller.

## 1. Fixing the regularization of an ordered measurement

For a holomorphic $f(Y)$ on $0<|Y|<1$ bounded near the circle with $|f(Y)|\le C\exp(C/|Y|)$ near zero, apply (2) of NOP54-4 to the symmetric expression
\[
 (H(X)H(Y))^\epsilon [X^j f(Y)+Y^j f(X)] .
\]
On the active collar its size is bounded at fixed $j,\epsilon$ by (7) of NOP54-3. On the joint terminal part both powers have unit modulus, so no inverse moment is required there. As in NOP54-5 the contour identity passes to the outer angular law. On $M$ the exchanged term $b^j f^*(\xi)$ is absolutely integrable without the weight by N444. Thus the limit as $\epsilon\downarrow0$ of the first ordinary term equals the unweighted tie integral less the joint angular integral and the exchanged ordinary integral. This uses bounded convergence on ties and the joint term and dominated convergence on the exchanged ordinary term. It fixes the value of the ordered limit uniquely. In particular for $f(Y)=g(\psi(Y))$ this proves existence in (1). All values used in the resulting contour expression belong to a fixed compact physical set, because the argument of $f$ on the ties stays away from zero and angular physical values lie in $L$. Thus convergence locally uniformly in $g$ suffices for convergence of these ordered limits. There is no absolute assertion on $M$ for the first unweighted term.

## 2. Transferring the growing principal part to the input circle

Write the Laurent splitting
\[
         f(Y)=g(\psi(Y))=P(1/Y)+Q(Y), \qquad P(0)=0,
\]
where $P$ is entire and $Q$ is holomorphic on the disk. Write $u=\bar\xi$ and put
\[
 B_j(\xi)=
 \begin{cases}
   D_{|j|}(b)/|j| & j<0,\\
   2t(b)&j=0,\\
   \overline{D_j(b)}/j & j>0
 \end{cases}
 \quad\text{on }M,\qquad D_n(b)=b^{-n}-\bar b^n.
\]
The exact formula is
\[
 T_j(g)=
    \int_M \xi^j\,[P(\bar b)+Q(b)]\,d\ell
       +\int_M u P'(u) B_j(\xi)\,d\ell .                           \tag{4}
\]
For $P$ a polynomial this is (2) of NOP54-2 applied termwise, since each fixed power is absolutely integrable. For a general $P$ one passes from Taylor polynomials by uniform convergence on compact sets in its argument. On the left, use Section 1 with $f(Y)=P(1/Y)$, so only fixed compact arguments of $P$ occur after the transfer to the contour. On the right, both $P$ and $P'$ are tested only on the closed unit disk, and $B_j$ is integrable. The $Q$ term is bounded on the whole disk as shown next. This proves (4) without exchanging the power series of the principal part with the original mark integral.

Every angular cluster point of $\psi$ at the unit circle belongs to $L$, and $\psi$ is bounded near that circle. Choose a fixed $r<1$ close enough to one so that $\operatorname{dist}(\psi(Y),L)<\delta$ on $r\le |Y|<1$. Indeed a conflicting sequence would have a limit outside $L$ with continuous inverse in the open disk. Put $A=\sup_{\operatorname{dist}(z,L)\le\delta}|g(z)|$. Cauchy on $|Y|=r$ gives $|[w^n]P(w)|\le r^n A$ for $n\ge1$. Hence $|P|+|P'|\le C_r A$ on $|w|\le1$, and $|P(w)|\le C'_r A$ up to $|w|\le2/(1+r)$. Then $|Q(Y)|\le(1+C'_r)A$ on $(1+r)/2\le |Y|<1$, and throughout the disk by the maximum principle. Formula (4) proves (2), including $j=0$ since the first height moment is finite. Approximation by polynomials proves the assertion on extension to arbitrary entire functions.

## 3. The frequency range and its limitation

By N452 there are $c,\alpha>0$ with $\int_M\exp(c|b|^{-\alpha})\,d\ell<\infty$. Maximizing $v^m e^{-cv^\alpha}$ over $v>0$ gives
\[
          \log\left(1+\int_M |b|^{-m}\,d\ell\right)
                      \le C(1+m)\log(2+m),\qquad m\ge0 .
\]
Insert this in (2) with $g(z)=e^{iTz}$, first keeping $\delta$ fixed and then letting it decrease. This gives (3) and the polynomial variant by the triangle inequality. In particular the integral's effective complex support for each fixed harmonic is in the omitted continuum in the sense of (2), despite the possibly unbounded support of the physical survivor values.

For example at $T=\sigma jk/2$ with a positive integer $j$ and either sign $\sigma$,
\[
        e^{iT\psi(b)}
          =e^{-iT\psi^*(\xi)}
             [\epsilon_\sigma W_\sigma(\psi^*(\xi),\psi(b))
                         -S_\sigma(\psi^*(\xi),\psi(b))]^j .
\]
This ordinary identity uses the actual pure plane, as in (3) of NOP54-5. Thus (3) constrains exact complex measurements of a pressure combination even when the high end cannot be absolutely integrated.

The angular test for NOP54-5 also contains a large frequency in the input and a Laurent filter in the **output** of order $j^4$. One cannot replace it by the one-variable low-frequency tests of (3). Formula (2) does not control either the missing angular orders or this dependence on $b$ at the required exponential scale. The same obstruction is present already on the bounded geometric examples of NOP54-7. In particular this frequency gap is not itself a contradiction.
