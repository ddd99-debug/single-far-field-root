# NDD42-01. A hyperbolic return admits an exact Volterra normalization, including an unbounded trace

Use the actual one-sheet interior setting of NBC41-01. In the common physical meridian coordinate let $p\in L\cap K^\circ$ and let $h$ be a holomorphic return fixing $p$ with $0<|h'(p)|<1$. Assume the word is available on a local component approaching $p$ and returns into that component, with the actual trace on the same determination up to its allowed sign. Here are precise local hypotheses.

Use a holomorphic coordinate centered at $p$ in which $h(z)=\lambda z$, $0<|\lambda|<1$. Such a coordinate exists by the iteration argument in NGP40-05, also for complex $\lambda$ (take $|\lambda|<q<\sqrt{|\lambda|}$ there). Shrink an initial disk $\Delta_R$ in this coordinate inside the physical material. Use a component $W$ of $D\cap\Delta_R$ approaching $0$, writing the pulled-back domain also as $D$. Require
\[
   \lambda W\subset W,\qquad
   \lambda W\ \text{a component of }D\cap\Delta_{|\lambda|R}.
\]
Smaller copies $\lambda^j W$ are likewise components when the same full-component rule holds on each copy. This is the rule of NBC41-01 for genuine through maps with the stated invariant access. Such an access is not inferred merely from equality of the limiting coordinate. Take $R$ small enough that the missing continuum also meets the outside of this coordinate disk.

Let $F$ be the genuine two-entry trace of NBC41-01, expressed on $W$, with a fixed determination. A finite word of through steps as in that note gives
\[
   F(\lambda z)=\gamma F(z)+A(z)+
                      \int_{z_0}^z K(z,t) F(t)\,dt,\qquad z\in W,    \tag{1}
\]
where $z_0$ is an ordinary interior anchor, $A$ an analytic vector through the disk, $K$ an analytic scalar kernel on its square, and $\gamma$ a fourth root of unity. Indeed use the ordinary-anchor argument of NBC41-06, substituting the composed coordinate charts, including the linearizing coordinate. No convergence at the boundary was used there. In shrinking to a copy $\lambda^j W$, the anchor can be moved to any point in that copy by an analytic addition; this leaves the kernel unchanged. All kernels below are scalar, so there is no mixing of the actual two entries.

## 1. Normal form

On some such smaller disk, relabeled $\Delta_R$, there are analytic $B,L_0$ on the disk and its square such that
\[
   G(z)=F(z)+B(z)+\int_{z_0}^z L_0(z,t)F(t)\,dt,\qquad
                         G(\lambda z)=\gamma G(z)+c,                 \tag{2}
\]
where $c$ is constant and can be taken zero if $\gamma\ne1$. The first transformation has an inverse of the same analytic Volterra form.

To prove this, first solve
\[
 L_0(z,t)=\gamma^{-1}K(z,t)+\lambda L_0(\lambda z,\lambda t)
    +\lambda\gamma^{-1}\int_t^z L_0(\lambda z,\lambda s)K(s,t)\,ds .
 \tag{3}
\]
This is a contraction on bounded analytic kernels when
$|\lambda|(1+2R\|K\|)<1$. The kernel is bounded on smaller closed disks and does not change under recentering the anchor. Such a shrink is therefore possible. The inverse Volterra operation exists by the kernel composition estimate of NBC41-03, or by the ordered simplex bound $(2R)^{n-1}\|L_0\|^n/(n-1)!$ for the $n$-fold kernel.

In evaluating $G(\lambda z)$ separate the integral from $z_0$ to $\lambda z_0$ on a fixed compact path in $W$, and in the remaining part substitute $t=\lambda s$ and use (1). The terms multiplying the variable input cancel in $G(\lambda z)-\gamma G(z)$ by (3), using ordered integration along interior paths. The remaining term besides $B(\lambda z)-\gamma B(z)$ is
\[
 C(z)=A(z)+\int_{z_0}^{\lambda z_0}L_0(\lambda z,t)F(t)\,dt
                  +\lambda\int_{z_0}^{z}L_0(\lambda z,\lambda s)A(s)\,ds .
\]
It is analytic through the disk since the first path is fixed and the other integral uses analytic functions on the whole disk. Solve $\gamma B(z)-B(\lambda z)=C(z)-c$ coefficient by coefficient. For positive degree $m$ the denominator has modulus at least $1-|\lambda|^m$. For degree zero use $c=C(0)$ if $\gamma=1$, and otherwise $c=0$. This proves (2).

## 2. Consequences on the returning component

On every compact subset of $W$ and its iterated copies,
\[
 G(\lambda^j z)=\gamma^j G(z)+c_j,\qquad
              c_j=\sum_{i=0}^{j-1}\gamma^i c,\qquad |c_j|\le j |c|.  \tag{4}
\]
In particular compact paths from $z_0$ to $\lambda z_0$ and their scaled copies have finite total weighted length when the weight is $1+|G|$. We may integrate from $0$ along this descending chain by a limit; the compact additions in such integral formulas are analytic on smaller evaluation disks. The same statements for $F$ with an $O(1+j)$ bound follow from the inverse transformation. This controls the full interval of scales along a fixed interior access without assuming a finite terminal trace. It does not assert a global bound on approach tangentially near other parts of $L$.

The pair $G$ cannot admit analytic continuation along every path of the punctured disk starting at an interior point of $W$. If it did, the inverse Volterra transformation would continue $F$ along those paths by ordinary continuation and primitive extension. The continuum $L$ has points of the disk other than zero. Such a path staying inside the physical material and avoiding zero can reach one, contradicting the full-profile maximality of NBC41-01: a continued horizontal germ with the initial vertical profile continues the actual full opposite profile. In particular $G'$ cannot be constant on an interior open disk, and $G$ cannot locally be a constant vector plus a constant vector times a branch of $\log z$.

An arbitrary hyperbolic return is not yet excluded by (2). Nonconstant holomorphic inputs with dilation symmetry on a one-sided punctured sector need not have a limit at its vertex. The nondegenerate missing continuum and the comparison with additional genuine words are used below.
