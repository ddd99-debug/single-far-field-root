# NSP49-02. Nonconstant intrinsic limits force inner maps of locally integrable angular dilation

Suppose (3)–(4) of NSP49-01 hold with $H$ nonconstant. Suppress terms with zero limiting coefficient. Use the Cayley maps taking $i$ to $0$ on source and target; denote the resulting disk self-map by $f$, the univalent physical profiles by $P_i$, and the output test by $h$. Thus $f(0)=0$ and
\[
          h\circ f=\sum\alpha_i P_i,\qquad
 \operatorname{osc}_{B_{\rm hyp}(f(z),R)}h
                 \le C_R (1-|z|^2)\sum_i|\alpha_i||P_i'(z)|.        \tag{1}
\]
Here we may allow a factor two to bound the oscillation over a disk by increments from its center. One fixed $R>0$ suffices.

Then $f$ is an inner function with **finite angular derivative almost everywhere**. More precisely on the set
\[
              E_M=\{\xi\in\partial\mathbb D:\ \max_i|P_i^*(\xi)|\le M\}
\]
of radial limits the angular dilation has finite integral for each finite $M$. There are only finitely many terminal preimages in $E_M$ above almost every output angle, up to angular null exceptions. These claims are for the *limit* of the actual rescalings, not yet for the unscaled map at a first loss.

## 1. Compact targets and bounded profiles

Let $K$ be a compact subset of the open output disk. For $f(z)\in K$, the left side of (1) is bounded below by a fixed positive constant. Indeed at every possible center $h$ is nonconstant on the given disk; compactness, or passing to a convergent sequence of centers and a smaller disk, gives the uniform lower bound. In particular $f$ cannot be constant: otherwise the argument below with radial $P_i$ limits gives a contradiction.

For a univalent $P$ on the disk, at any sequence $|z_j|\to1$ with $|P(z_j)|\le M$,
\[
                     (1-|z_j|^2)|P'(z_j)|\longrightarrow0 .         \tag{2}
\]
By Koebe a contrary subsequence yields disks of a fixed positive radius about $P(z_j)$ inside $P(\mathbb D)$. A convergent subsequence of their centers then has an interior limit, contradicting continuity of the inverse. Consequently uniformly on $\max|P_i|\le M$ we have $|f(z)|\to1$ as $|z|\to1$.

Each $P_i$ has finite radial limits almost everywhere. For example outside a compact disk $1/P_i$ is bounded since $P_i(0)=0$ and it is univalent. Subtracting its pole yields a bounded holomorphic function throughout the disk, and $z/P_i$ has nonzero radial limit a.e. by bounded analytic uniqueness. Fatou gives the assertion. Thus the union of the $E_M$ has full measure and the above uniform escape implies innerness of $f$. This derivation does not use any claim that inner maps form a closed family under compact convergence.

## 2. A Dirichlet estimate using genuine univalence of the physical profiles

Fix $M$. Take a smooth real cutoff $\chi=\prod_i \chi_0(P_i)$, values in $[0,1]$, with $\chi_0=1$ on $|v|\le M+1$ and $\chi_0=0$ outside $|v|\le 2M+3$. By area and univalence,
\[
              \int_{\mathbb D}|\nabla\chi|^2+
                         \int_{\mathbb D}|\Delta\chi|<\infty .      \tag{3}
\]
Indeed the gradient is a finite sum of bounded multiples of derivatives $P_i'$ on bounded image sets. Their squared integrals are at most the corresponding areas. The Laplacian terms have the same squared bound or products of gradients by the product rule and conformality. By §1 there exists $r_0<1$ such that on the support of $\chi$ for $|z|\ge r_0$ one has $|f(z)|\ge1/2$. There $g=-\log |f|$ is bounded and harmonic in a neighborhood of the support. Also $g\to0$ uniformly on this support toward the outer circle.

Take a smooth radial cutoff vanishing up to a radius slightly larger than $r_0$ and equal to one near the outer circle. Denote its product with $\chi$ by $\eta$. For every $t>0$, $\eta^2(g-t)_+$ has compact support in an open region of harmonicity of $g$ by uniform escape. Test the harmonic equation with that function, using the ordinary positive-part approximation:
\[
      \int_{\{g>t\}}\eta^2|\nabla g|^2
              \le4\int_{\{g>t\}}(g-t)^2|\nabla\eta|^2 .
\]
This is uniformly finite by (3). Decrease $t$ to zero to get $\int\eta^2|\nabla g|^2<\infty$. Thus the smooth function $U=\eta^2 g$, extended by zero off the support where needed, has integrable Laplacian. The product term $\eta\nabla\eta\cdot\nabla g$ uses Cauchy–Schwarz. Also $U\to0$ uniformly at the outer circle. Its circular mean $m_U(r)$ has bounded derivative for $r>1/2$, since $2\pi r m_U'(r)=\int_{|z|<r}\Delta U$. Consequently
\[
             0\le m_U(r)\le C_M(1-r).
\]

At every $\xi\in E_M$, eventually $\eta(r\xi)=1$. Fatou for the nonnegative radial quotient gives
\[
          \int_{E_M}\liminf_{r\uparrow1}
                         \frac{-\log|f(r\xi)|}{1-r}\,|d\xi|<\infty . \tag{4}
\]
By Julia–Carathéodory this is the angular dilation $|f'(\xi)|$ almost everywhere there. For completeness the finite-liminf test follows from Schwarz–Pick by taking radial interior points to the circle, obtaining a finite Julia bound. In the positive half-plane transform at the resulting target angle the corresponding positive harmonic function then has an atom at the source angle. Removing the atom leaves a Herglotz integral whose product with the nontangential distance tends to zero, giving the finite positive angular derivative and the radial quotient limit. Formula (4) gives the promised integral estimate.

## 3. Finite multiplicity on the bounded terminal classes

Here are details to make the boundary counting statement precise. On a point of finite angular derivative denote the boundary value by $\eta_\xi$ and the dilation by $d_\xi$. Fix $l>0$ and retain $d_\xi\le l$. Julia's inequality gives
\[
       \frac{|f(z)-\eta_\xi|^2}{1-|f(z)|^2}
             \le l\,\frac{|z-\xi|^2}{1-|z|^2}.
\]
On $z=r\xi$ this implies $1-|f(r\xi)|^2\le 4l(1-r)$ by $1-|f|^2\le2|\eta_\xi-f|$, and $|\eta_\xi-f(r\xi)|\le 2l(1-r)$. For another retained point $\xi'$ at small chord distance $s$, take $r=1-s$ and apply the inequality at $\xi'$ to the same $z$. It gives $|\eta_\xi-\eta_{\xi'}|\le C l s$. This is a Lipschitz restriction in circle charts. Partition $E_M$ up to its null exceptional set into measurable dyadic ranges $l/2<d_\xi\le l$. The one-dimensional area inequality for a Lipschitz restriction bounds the integral of its multiplicity by $Cl$ times the source length of the range. Equivalently cover by small equal grid intervals in an open set containing the range, count a target at most once per interval, and let the mesh vanish using Fatou. Summing by (4) proves finiteness of the total count a.e. The statement does not count arbitrary exceptional preimages at which no finite angular derivative or finite radial profile limits are known.

## 4. Further scope

Along any inverse sequence of a compact target leaving compacta in the input, at least two distinct active physical profiles must become unbounded on a subsequence. Indeed at least one must go to infinity after extraction by §1, and the identity in (1) bounds their weighted sum. In particular if all but one of the active $P_i$ are bounded, $f$ is proper, hence a finite Blaschke product. To see the last assertion, divide by the finite Blaschke product of its zeros; the remaining zero-free function has log modulus harmonic with uniform limit zero at the boundary. It is constant of modulus one.

The full result costs whole-half-plane information. A bound solely at the original center would not give §1. The estimate does not assert an angular derivative bound uniform in $M$ or an absence of branching for the unscaled map. In particular the previous filtered countertest supplies no family of deterministic holomorphic charts satisfying (1).
