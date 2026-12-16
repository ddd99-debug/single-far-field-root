# NPJ57-4. A sharp strict difference of radiation costs on the physical pressure pair, at every small regularization parameter

Assume the actual nested match. Retain the full finite-dimensional forms $G_D^\lambda$ on $E$ from NPJ57-1. The following holds uniformly for $u=\alpha u_*+\beta\bar u_*$:
\[
 \boxed{c(|\alpha|^2+|\beta|^2)\frac{n^2}{\log n}
      \ \le\ G_B^\lambda(u)-G_A^\lambda(u)
      \ \le\ C(|\alpha|^2+|\beta|^2)\frac{n^2}{\log n},\qquad
          2n\log n=\log(1/\lambda).}                               \tag{1}
\]
Here $n$ is sufficiently large, with constants depending on the fixed pair. The common leading order $4\pi n^2(|\alpha|^2+|\beta|^2)$ cancels. The strict lower bound holds pointwise in the parameter, without averaging over $\lambda$ or passing to a subsequence. In particular by (2) of NPJ57-2,
\[
 \|Z_B^\lambda(u)-Z_A^\lambda(u)\|^2+
  \lambda(\|H_B^\lambda(u)\|^2+\|H_A^\lambda(u)\|^2)
                \asymp (|\alpha|^2+|\beta|^2)n^2/\log n.            \tag{2}
\]
No positive lower bound of this order is claimed on the rest of $E$.

Normalize the common functional as in (1) of NPJ57-3. That note gives the upper estimate in (1). For the lower estimate use the inner maximizing field $V$ with $h=H_A^\lambda$, $z=Z_A^\lambda$. Suppress the argument $u$ after normalization. We use a real polynomial of degree $2(m-1)$, with $m=\lfloor\gamma_0 n/\log n\rfloor$ for sufficiently small fixed $\gamma_0>0$:
\[
     P(\cos\theta)=\left(\frac{\sin(m\theta)}{m\sin\theta}\right)^2,
          \qquad \cos\theta=\omega\cdot d.
\]
At both poles $P=1$, $0\le P\le1$, and the coefficient sum is at most $9^{m-1}$ by the second-kind Chebyshev recurrence. For $W=1-P^2$,
\[
                    W\ge c_0\min(1,m^2\sin^2\theta).               \tag{3}
\]
For $m\sin\theta\ge2$ use the explicit formula. Otherwise the distance $\theta'$ to the nearer endpoint of $[0,\pi]$ is at most $\pi/m$. Use $P=m^{-2}|\sum_{a=0}^{m-1}e^{2ia\theta}|^2$ and retain pairs with $m/8\le|a-b|\le m/4$ in $1-P$. There $1-\cos(2(a-b)\theta')\ge c m^2(\theta')^2$, proving (3).

We need the loss
\[
                    \int W|z|^2\,d\omega\ge c n^2/\log n.           \tag{4}
\]
An angular supremum bound alone would give too small an estimate. Work in the centered coordinates of NPJ57-3, which do not affect $|z|$. Put $H=\lfloor n/\log n\rfloor$. Of the two parities choose one on which the pole coefficients in $\widetilde{\mathcal L}$ obey $|\widetilde a+(-1)^\ell\widetilde b|\ge1$. Let $I$ be the integers of that parity in $[j_--H,j_-]$. Choose an even $M=O(H)$ so that every $\ell+M$ for $\ell\in I$ exceeds $j_+$. With $L_\ell$ the Legendre polynomial normalized at 1, take the paired blocks
\[
                 Y(\omega)=\sum_{\ell\in I}(2\ell+1)
                     [L_\ell(\cos\theta)-L_{\ell+M}(\cos\theta)].
\]
Both poles of $Y$ vanish. Orthogonality gives $\|Y\|^2=O(nH)$. The inner product with $\widetilde Z=e^{ik\omega\cdot Y_0}z$, where $Y_0\in A$ is the expansion center, has absolute value at least $c n H$. In fact the first block pairs with the two evaluations in $\widetilde{\mathcal L}$ with amplitude at least $\sum_{\ell\in I}(2\ell+1)$, its bounded remainder costs $O(\sqrt{nH})$, and the errors on the low and high blocks are exponentially small by (2) of NPJ57-3.

The cancellation at each pole admits an efficient weighted estimate. The Legendre derivative identity and its orthogonality give
\[
 \begin{split}
 L_{j-1}(x)-L_{j+1}(x)&=\frac{2j+1}{j(j+1)}(1-x^2)L'_j(x),\\
 \int_{-1}^1\frac{|L_\ell-L_{\ell+M}|^2}{1-x^2}\,dx
    &=\sum_{j=\ell+1,\ell+3,\ldots,\ell+M-1}
            \frac{2(2j+1)}{j(j+1)}\le C\,M/n .
 \end{split}
\]
The second line follows by telescoping the first and integrating the Legendre equation by parts. Thus by Cauchy-Schwarz in the $\ell$ sum,
$\int |Y|^2/\sin^2\theta\le C n H^2 M$.
With (3) this yields
$\int |Y|^2/W\le C n H(1+HM/m^2)\le C' n H$.
Weighted Cauchy-Schwarz against $\widetilde Z$ proves (4).

Now apply the spatial operator $P(-i\partial_d/k)$ to the actual outgoing inner test $V$ and take its trace on $B$. By the positive clearance and NPJ57-2 its $\sqrt\lambda$-weighted trace norm is exponentially small times $\sqrt{G_A^\lambda}$. The actual far amplitude is $P z$. Thus by (4) the squared outer cost is at most
$G_A^\lambda-c_1 n^2/\log n$.
On the other hand the tested outer pressure applied to $Pz$ has value
\[
               \mathcal L(Pz)=\mathcal L(z)+O(\|z\|)
                              =G_A^\lambda+O(n).
\]
Here the two evaluations are preserved exactly and the common smooth contribution is retained. Taking the quotient gives
\[
 G_B^\lambda\ge
       \frac{(G_A^\lambda-C n)^2}{G_A^\lambda-c_1 n^2/\log n}
        \ge G_A^\lambda+c_2 n^2/\log n
\]
for large $n$, since $G_A^\lambda\asymp n^2$. Undoing the normalization proves (1) and hence (2).

The result uses actual spatial propagation across the gap, not just an angular moment formula. The lower estimate persists for every common functional of form (1) of NPJ57-3, including a smooth mixed correction. Even the free evaluation functional at one pole can be tested on both unrelated bodies by taking their separate pressure representers. Therefore (1) by itself does not contradict a true matching pressure. The exact smooth term and the actual simultaneous shell equations still matter.