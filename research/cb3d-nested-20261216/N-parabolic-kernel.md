# N357. Subexponential Riemann transfer from either endpoint, for every collar depth

Use the disjoint legs of N353 §3, with the same parameter $\tau$ from either terminal end and $|\phi(y)|\ge 2r_*$. Uniformly on either initial leg of NAP36-kernel (2), for each $\epsilon>0$,
\[
      |\mathcal R|+|\partial_\tau\mathcal R|\le C_\epsilon
                                                     e^{\epsilon \tau}.       \tag{1}
\]
Moreover if $d_x=\operatorname{dist}(x,L)=o(|x-y|)$ then on every fixed $\tau$ interval on the first leg $\mathcal R\to1$, $\partial_\tau\mathcal R\to0$, and conversely for the second leg with $d_y$. This is uniform in the **two** terminal distances and turning of the chosen physical images. The estimates are for the actual continuation on the product rectangle. No principal-branch choice at intermediate points is assumed.

## Zeroth kernel

Use the notation $A,D,\theta=A/D$ in N353. After the small terminal interval used there,
\[
             |d\log\theta|+|d\log(1-\theta)|\le C\,d\tau .
\]
For each fixed pair of endpoints the function $z\mapsto\theta(\psi(z))$ is a univalent meromorphic function on the disk, being a Möbius transformation after the univalent map. On parts where $\theta$ belongs to a fixed compact set $K\subset\mathbb C\setminus\{0,1\}$, we have the stronger estimate
\[
         \int_{[0,T]\cap\{\theta\in K\}}\!|\theta'(\tau)|\,d\tau
                                               \le C_K\sqrt{1+T}.             \tag{2}
\]
Indeed at a point of the leg with chart parameter $z$ of modulus $r$, $|z'(\tau)|\le C(1-r)$. The meromorphic map omits the value $\theta(\infty)$ only off the point $z=0$, but the pole of $\theta(\psi(z))$ is the **opposite** starting point, uniformly separated there. Choose disks of radius $c(1-r)$ for a sufficiently small fixed $c$. The map is holomorphic and univalent there, and when the center value lies in $K$, its derivative times the disk radius is uniformly bounded, for example by Koebe covering using one of the two terminal values omitted on that disk away from the small terminal interval. Thus its image on a concentric half disk lies in a fixed bounded set by distortion. Submean bounds $|\theta'(\tau)|^2$ by $C$ times the area of that image. Integrate: each chart point belongs to the disks for a set of $\tau$'s of bounded measure by comparing $1-r$. Univalence bounds the total by a fixed bounded area. The short terminal interval has bounded velocity already. Cauchy–Schwarz gives (2).

Write $F=F_0$ and use $Y=(F,\theta F')$ where the prime here means $d/d\theta$. The system is
\[
  dY=\begin{pmatrix}0&1/\theta\\1/(4(1-\theta))&1/(1-\theta)\end{pmatrix}
                                                       Y\,d\theta .
\]
Near zero the residue is nilpotent. Near one use $(F,\theta(1-\theta)F')$ instead: its second component has differential $F\,d\theta/4$ and the first derivative is the second component divided by $\theta(1-\theta)$, again giving nilpotent residue. Near infinity, in $d\log\theta$ the constant part of the first system is
$\left(\begin{smallmatrix}0&1\\-1/4&-1\end{smallmatrix}\right)$,
a single Jordan block with eigenvalue $-1/2$. Multiply $Y$ by a continued $\theta^{1/2}$ there to remove the scalar part. Only its norm matters.

Given $\eta>0$, in the indicated frames give each nilpotent part norm $\le\eta$ by a constant basis rescaling, then work sufficiently near the relevant puncture that the remainder has norm $\le\eta$ in its logarithmic differential. The resulting positive Hermitian norms of $Y$ are single-valued on the punctured neighborhoods, including at large modulus. Interpolate their squared norms smoothly in the compact intervening region. The scalar $|F|$ is bounded by $C_\eta$ times this norm everywhere. Its logarithmic norm growth along the leg (for the solution vector) is bounded by $2\eta$ times the sum of the two logarithmic speeds in the three neighborhoods, and by $C_\eta|\theta'|$ elsewhere. The same norm bounds $|\partial_\tau F|$ up to a constant by the log speed bound, in particular in the frame at one. Start the estimate at the fixed small terminal time when the solution is still in the series region. Its norm there is uniformly bounded even if $\theta$ is arbitrarily small. It follows by (2) that
\[
             |F|+|\partial_\tau F|
                  \le C_\eta\exp(C\eta\tau+C_\eta\sqrt{1+\tau}).
\]
This gives (1) with any smaller prescribed exponent for the zeroth kernel. The change of frame at one is needed: the residue there in the original frame has a nonzero integer eigenvalue.

## Full equation

Use exactly the primitive identity
$A^n F_n=D^n n\int_0^\theta(\theta-u)^{n-1}F_0(u)\,du$
on the already traversed portion, for $n\ge1$. As in N353, the suprema of $|\theta|,|\theta'|$ are at most $C/|x-y|$, $|D|\le C|x-y|$, $|D'/D|\le C$. Thus the expression and its derivative cost at most
$C_\epsilon C^n(1+n)^3(1+\tau)e^{\epsilon\tau/2}$. Sum with the two factorials in the actual kernel. This proves (1). For the last assertion, on each fixed interval the physical displacement and velocity from $x$ are $O_T(d_x)$ by univalence, and the opposite anchor distance is bounded below. Hence $\theta,\theta',A,A'$ all tend uniformly to zero under the indicated condition. The regular kernel series gives the limit. The other leg is identical. This last assertion intentionally compares the separation to the **own** scale of the leg in question.
