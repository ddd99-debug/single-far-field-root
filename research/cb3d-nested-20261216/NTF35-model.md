# NTF35-3. A fixed analytic countertest even for the unsquared two-sign angular rule

This is a countertest to an inference from angular and flux data. It is neither a Helmholtz solution nor a counterexample to the physical nesting question. We keep the fixed marked divisor, the two complete real ovals, the unique high root, the horizontal high law and the power-small low total of NFA28-fixed-model. We change its polynomial so that **every** low label in the simultaneous exterior on the first face satisfies the unsquared spin rule of NOR26-1 on both signs, with analytic disk functions obeying the rapid inward decay of NOR26-2. The same works on the swapped face. This distinguishes anti-conjugate displacement from a bound on phase variation of the actual physical profiles.

## 1. Polynomial with only the required phase increments

Let $N\ge1$, $q=2N+1$, and put
\[
 \theta_j=\frac{(4j+3)\pi}{q},\quad j=0,\ldots,N-1,\qquad
 L_N(z,w)=\prod_{j=0}^{N-1}(w-z e^{i\theta_j}).
\]
The roots occur in conjugate pairs with a possible root $-1$. Thus the polynomial is real and symmetric, with coefficient 1 at both pure powers. For $\Delta=\theta_j$ one has
\[
                   e^{iN\Delta}=-i\,e^{-i\Delta/2}.                   \tag{1}
\]
Retaining only the square of (1) would permit the other $N+1$ roots of $1+t^q$, which we do not use.

For $|t|\le1$ there is a uniform lower bound
\[
  |L_N(1,t)|\ \ge\
      c\,\min\bigl(1,q\,\mathrm{dist}(t,\{e^{i\theta_j}\})\bigr).    \tag{2}
\]
To prove it, for $|t|=r\le 1-1/q$ put $g(\theta)=\log|e^{i\theta}-t|$. The angles $\theta_j$ are midpoints of intervals of length $4\pi/q$ covering the circle except $(-\pi/q,\pi/q)$. The error in the midpoint sum relative to the integral divided by $4\pi/q$ is bounded by
\[
               C q^{-1}\int |g''(\theta)|\,d\theta\le C.
\]
Indeed on each interval subtract the first-order Taylor polynomial about its midpoint and integrate the remainder. The second derivative is bounded by $C|e^{i\theta}-t|^{-2}$, with integral $O(1/(1-r))$ by the disk Poisson formula. The full integral of $g$ is zero, and its integral over the missing interval divided by $4\pi/q$ is bounded above by $(\log 2)/2$. This gives a uniform lower bound on the product.

If $1-1/q\le r\le1$, compare to $t'=(1-1/q)t/r$. Each squared factor is $(1-r)^2+4r\sin^2((\theta_j-\arg t)/2)$. Except for the closest angular point, ordering the remaining distances by proximity gives lower bounds $c j/q$ on the respective absolute sines, with $j=1,\ldots,N-1$. The ratios of squared factors for $t,t'$ are therefore bounded below by $(1+C/j^2)^{-1}$ with product bounded away from zero. The closest denominator has modulus at most $C/q$ since the largest angular gap is $6\pi/q$. This proves (2). On $|t|>1$ one can also use reciprocity and homogeneity, $L_N(1,t)=t^N L_N(1,1/t)$.

## 2. A fixed divisor and its real circles

Use the permanent variables $X=1/x,\ Y=1/y,\ Q^2=XY$ of NFA28-fixed-model and
\[
                P(v)=(1-v)(1-v/4)(1+5v/4).
\]
The strip polynomials are those of NFA28-strip-model. For clarity set $a_0=2/k$,
\[
 A(v)=\frac{2a_0}{\pi}\log\frac{1+v}{1-v}
          =v h(v)^2 h(0)^2,\qquad h(0)=(4a_0/\pi)^{1/4}.
\]
There is a holomorphic square root with real coefficients on the disk since $\Re(A(v)/v)\ge 2a_0/\pi$ by integrating $(1-v^2 t^2)^{-1}$ from 0 to 1. Write $L=\log n$, $\tau=1-1/L$ and take $h_n$ the Taylor polynomial of $h(\tau v)$ of degree $\lceil L^3\rceil$. On $|v|\le1+1/(8L)$ it differs from $h(\tau v)$ by $O(e^{-c L^2})$ by Cauchy's estimate at radius $1+1/(2L)$. There $c\le|h_n|\le C\sqrt{\log L}$ on the smaller disk, from the same lower bound and the logarithm formula.

Choose integers $n_i$ sufficiently rapidly increasing. At each scale set
\[
 N_i=n_i,\quad q_i=2N_i+1,\quad R_i=\exp(\sqrt{\log n_i}),
 \quad d_i=1/R_i,\quad C_i=\sqrt{n_i/d_i},
\]
\[
 B_i(X,Y)=C_i d_i L_{N_i}(d_iX,d_iY)
                h_{n_i}((d_iX)^{q_i})h_{n_i}((d_iY)^{q_i}).
\]
The fixed equation on the radial cover is
\[
                   P(Q^2)-Q\sum_{i\ge1} B_i(X,Y)=0.                  \tag{3}
\]
As in NFA28-fixed-model we can prescribe
\[
 \sup_{|X|,|Y|\le\max(8,2R_{i-1})}|B_i|\le \epsilon_0 2^{-i},
 \qquad
 \sup_{|X|,|Y|\le 2R_i}\Big|\sum_{l<i} B_l\Big|\le n_i^{1/i}
\]
with $R_0=1$ and $R_i>4R_{i-1}$. In fact on every fixed bidisk of radius $b$ the product defining $L_{N_i}$ is at most $(2b d_i)^{N_i}$, while the earlier terms are a fixed polynomial in $X,Y$ at that step. This proves convergence to an entire symmetric sum with real coefficients. The value 1 at either axis precludes escape with the other reciprocal coordinate bounded and excludes any constant-projection component. The reduced marked divisor has the required analyticity and symmetry.

For $X=u e^{i\theta},Y=\bar X,Q=u>0$, $1/2\le u\le3$, the perturbation of $P(u^2)$ and its first derivatives are uniformly small by the choices above and Cauchy estimates. Thus two simple, uniformly separated smooth radial ovals persist from $u=1,2$ for fixed sufficiently small $\epsilon_0$. The functions of angle are even and real analytic, so their rotations are smooth at both poles. They bound strictly nested connected bodies, each with connected boundary and connected exterior. These are geometric statements only.

## 3. Whole fibers at the selected circular levels

At scale $i$ abbreviate $n=n_i, q=q_i, N=n, d=d_i, C=C_i$, use $K=\{|x|\le d\}$, $z=dX,\ w=dY,\ r=d Q$, so $r^2=zw$. Fix $|z|=1$ and regard $w=r^2/z$. The $i$-th term $Q B_i$ is
\[
                 C r L_N(z,w)h_n(z^q)h_n(w^q).                      \tag{4}
\]
On $|r|\le1+n^{-1/4}/q$ the remaining terms $Q\sum_{l\ne i} B_l$ have modulus at most $|r|n^{o(1)}$, and $|P(r^2/d^2)|\le n^{o(1)}$. The strip estimates apply since $|w|^q\le \exp(2n^{-1/4})$. On the outer circle of this $r$ disk, (2) and reciprocity show $|L_N(z,w)|\ge c n^{-1/4}$, as the reciprocal point lies a radial distance at least $c n^{-1/4}/q$ from the unit circle. By Rouché the whole equation has precisely $2N+1$ roots in this disk with multiplicities. On $|r|=A_*/C$ with $A_*$ a sufficiently large fixed constant, $L_N(z,w)=z^N(1+o(1))$ uniformly by the product estimate $N |w|=O(d)$. On that circle $P=1+o(1)$ and the other terms are $o(1)$. Thus (4) dominates there also and encloses a unique simple root. For this root the equation gives uniformly
\[
                 \frac{y}{n}=z^q h_n(z^q)^2h_n(0)^2+o(1)
                                      =\frac{A(\tau z^q)}{\tau}+o(1). \tag{5}
\]
Indeed $y=d z/r^2$, $d C^2=n$, and the errors $O(d)$ and $n^{-1/2+o(1)}$ absorb the bounded powers of $\log L$. As $z$ is uniform, (5) has the limiting law on the two horizontal lines of the open strip induced by $A$ as in NFA28-strip-model. There is exactly one large label, of modulus at least $c n$.

For any other root with $|w|\le1$, (4) gives
\[
                   |r|\,|L_N(z,w)|\le n^{-1/2+o(1)} .
\]
If $|r|\le1/2$ then (2) gives $|r|\le n^{-1/2+o(1)}$, whence $P=1+o(1)$ and the lower bounds in (2) and for the two strip polynomials give $|r|\le C'/C$. Choosing $A_*$ larger excludes this. Therefore every remaining exterior root satisfies
\[
        \mathrm{dist}(w/z,\{e^{i\theta_j}\})
                   \le n^{-1/2+o(1)}/q .                              \tag{6}
\]
In particular its Green weight is $O(n^{-1/2+o(1)}/q)$, and the total over the at most $2N$ such roots is $n^{-1/2+o(1)}$. All other labels have $|y|<d$ and zero Green weight. At fixed $n$ the same upper bounds in the approaching-circle limit follow by continuity with multiplicity on the larger compact root disk, which has no zero on its boundary. Reduction can only decrease these bounds, and the simple high root persists.

## 4. Unsquared low phases

Take both auxiliary normalized disk functions to be $f_+(z)=f_-(z)=z^N$. They are bounded by one, are conjugate under reflection, and decay at least as fast as required in NOR26-2 on all the indicated inner radii. For any low root of (6), let $\Delta=\arg(w/z)\in(0,2\pi)$, possible since the nearest prescribed angle is at least $3\pi/q$ from either endpoint. Then
\[
       f_\sigma(w)=-i e^{-i\Delta/2} f_\sigma(z)
                                 +O(n^{-1/2+o(1)}),\qquad \sigma=\pm,
 \qquad |f_\sigma(w)|=1+O(n^{-1/2+o(1)}).
\]
Indeed (6) controls the angular error after multiplication by $N$ and the radial error to the same accuracy. Apply (1). Swapping the two arguments changes $\Delta$ to $2\pi-\Delta$ and conjugates the phase factor, as required. The assertion also holds by symmetry on the other face.

This model is deliberately missing the actual sign distinction of NDT28 at a high contact. There both normalized functions here have modulus one, whereas one genuine physical anchor must be small. The true two-coordinate differential equations, all-level transitions and signed high phase have not been imposed. Nonetheless the fixed model verifies the compatibility of arbitrarily many nearly angularly conjugate low contacts on the actual two-mark geometry with the complete unsquared low increment, fast analytic disk decay and unique high strip law. Consequently an exclusion using only those pieces cannot stand in place of a proof about the prescribed incident wave.
