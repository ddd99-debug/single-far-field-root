# NDD42-06. An angular contraction excludes a persistent small-commutator system, even without continuity of the boundary parametrization at its fixed angle

Work on the actual one-sheet Green surface of NBC41-01. Let $Y$ be the disk uniformization in the direction from the disk to $X=D\cup\{\infty\}$, with the pole at the center. Its inverse is denoted by $\Phi$. The physical material contains all the small disks below. This note uses an open cap of the disk as a **domain for the coordinate comparison**, not a smooth boundary parametrization. The uniformization need not extend continuously at the eventual fixed angle.

## 1. Open caps from component comparison

Take a physical through element $f$ of NBC41-01 with $f(P)=Q$, for a component $P$ of $D\cap U$ and a component $Q$ of $D\cap f(U)$. On an open angular cap whose open-side image by $Y$ lies in $P$ and stays in a compact subset of $U$, the expression
\[
                             T=\Phi fY                              \tag{1}
\]
extends to an increasing real analytic boundary comparison in oriented angular coordinates. Indeed as one approaches the circle on a smaller cap, the physical image stays in a compact set and every cluster point belongs to $L$. Its image under $f$ lies in $L$ by equality of components: a point of $D$ in the closure of $Q$ inside the image disk would be in $Q$ and have preimage in $P$. Thus $|T|\to1$ uniformly there. Also $|T|$ is bounded away from zero by the finite physical image bound. Reflect the harmonic logarithmic modulus with zero boundary values on a smaller arc and use a local harmonic conjugate. This gives analytic continuation of $T$, with nonzero positive boundary derivative by the boundary point lemma. No boundary values of the argument were assumed in this construction. Equivalently the reflected formula is $1/\overline{T(1/\bar z)}$ in disk coordinates. For a sequence of physical near-identity maps on the same buffers carrying the component in this manner, the angular maps converge analytically to the identity on smaller fixed caps by these uniform bounds and interior convergence.

A terminal angle where $Y$ has a singleton unrestricted cluster set supplies such a cap for every individual through edge at that angle: shrink the cap so its image lies in the physical disk and it meets the designated final component. Connectedness gives containment. The inverse comparison also gives singleton continuity at the transported angle. This does not assert that almost every angle has singleton impression.

## 2. Hypotheses for a dynamical obstruction

Suppose a word of through steps, acting as in (1) on open caps throughout the word, has a hyperbolic fixed **angle** on such caps. Every intermediate physical image stays within the respective analytic buffers, and the full component rules and ordinary analytic Volterra transfers apply. Reverse the word if necessary. Linearize the angular return near the fixed angle by the real analytic coordinate of NGP40-05. Write $z$ for the local upper half-plane variable at that angle, reusing $Y$ in this coordinate. Then for $z$ in a small upper half-disk
\[
                  Y(\alpha z)=h(Y(z)),\qquad 0<\alpha<1,             \tag{2}
\]
with $h$ the physical return, holomorphic and locally invertible on the corresponding buffered region. More explicitly, begin with any sequence on the radial access and use the compact buffers to obtain disks of uniform radius for the finitely many physical compositions. The physical elements are those of the fixed word. Shrinking the angular input makes (2) valid on a forward invariant half-disk. No hypothesis on a physical multiplier at a putative boundary point has been made.

Assume on the same physical region there are near-identity maps $g_n$ with their inverses, obtained as actual local returns, converging analytically to the identity there, with uniformly bounded analytic transfer data on a common neighborhood. The maps and their inverses have a common open angular cap at the fixed angle, with (1) holding there; write $S_n$ in the same linearizing coordinate. This applies in particular to the high levels of NDD42-05 when a cap is compactly inside the preserved physical component region. The uniform bounds can be taken with the original interior anchor of that note; changing to an anchor in any fixed smaller component costs only a fixed compact path. We claim:

* $S_n(0)=0$ eventually.
* All angular return germs fixing zero that arise with these physical charts commute there.
* Therefore a system of the nontrivial commutators of NDD42-05 persisting to arbitrarily high levels on this region is impossible.

## 3. A physical fixed point and a rescaled disk limit

For any compact subset of the upper half-plane, $Y(\alpha^m z)$ has diameter tending to zero as $m\to\infty$. Indeed from all sufficiently large $m$ the images are bounded, so this family is normal there. A nonconstant subsequential limit would give an open set of limiting values meeting $D$, impossible by interior continuity of $\Phi$ at such a value. To justify the open-set point even if $L$ has interior, all limits lie in $\bar D\setminus D=\partial D$, which has empty interior. The same argument works on a countable compact exhaustion. It follows that any cluster point of $x_m=Y(\alpha^m i)$ fixes $h$. These fixed points are isolated near the compact cluster set: an identity element would contradict the nontrivial angular return by injectivity on the open side. Here the word is a fixed analytic composition on the union of its physical buffers, and any cluster point lies in the interior of that union. Since $x_{m+1}-x_m\to0$, the compact cluster set consists of one point $p$. Thus $Y(\alpha^m z)\to p$ locally uniformly, $p\in L$ and $h(p)=p$. Put $\mu=h'(p)$; $0<|\mu|\le1$ by convergence of the nonstationary orbit.

Define
\[
        b_m=x_{m+1}-x_m,\qquad
        L_m(z)=\frac{Y(\alpha^m z)-x_m}{b_m}.
\]
This is a normal family on compact subsets of the upper half-plane, with univalent limits normalized at $i,\alpha i$ by $0,1$. For example use the ordinary univalent distortion estimates on increasing simply connected relatively compact neighborhoods of the two normalization points, then exhaust. Every such limit $L$ satisfies
\[
                              L(\alpha z)=1+\mu L(z).                 \tag{3}
\]
This follows by Taylor expansion of $h$ at $x_m$ in (2). Along a subsequence with limit $L$ the shifted sequence $L_{m-j}$ has this same limit for each fixed $j\ge0$, by evaluating $L_m$ at $\alpha^{-j}z$ and renormalizing at $i,\alpha i$ using (3).

## 4. A moving angular return forces an analytic physical chart

Suppose $S_n(0)\ne0$ along a subsequence. By §1 the angular germs converge analytically to the identity on a fixed neighborhood. Take $m_n\to\infty$ so that
\[
              S_n(0)/\alpha^{m_n}\longrightarrow c\in\mathbb R
                                       \setminus\{0\}
\]
on a subsequence with $L_{m_n}\to L$; this is done by keeping the absolute value between two fixed positive bounds with ratio $1/\alpha$. At $m=m_n-j$ for fixed $j\ge0$, the normalized angular maps $S_n(\alpha^m z)/\alpha^m$ converge locally uniformly to $z+\alpha^j c$. Using $g_nY=YS_n$ and subtracting at two arguments $z,w$, divide by $b_m$. On the physical side the difference tends to $L(z)-L(w)$ since $g_n'\to1$ uniformly on a disk about $p$. On the angular side §3 gives
\[
                L(z+\alpha^j c)-L(w+\alpha^j c)=L(z)-L(w).
\]
Divide the resulting increment identity by $\alpha^j c$ and let $j\to\infty$. All derivatives $L'(z)$ are equal, hence $L$ is affine. Equation (3) forces $\mu=\alpha$.

Now $h$ has a genuinely hyperbolic physical fixed point, with the **same** multiplier as the angular one. The radial access to $p$ selects a component as in NDD42-01: in a small linearizing disk for $h$ take the component containing a sufficiently late radial tail. Its image in the smaller disk meets it along that tail and is a whole component by the step rules. The full word transfer is available there. To see this, use the compact physical buffers at the limiting orbit points and continue from the actual angular access over the component as in NBC41-01. If $k$ denotes the physical linearizer with $k(p)=0$, then
\[
        k(Y(\alpha^m z))=\alpha^{m-m_0} k(Y(\alpha^{m_0}z))
\]
for $z$ in an ordinary neighborhood of $i$ and $m\ge m_0$ sufficiently large. Consequently the normalized limits of the left side at $i,\alpha i$ agree both with $L$ (by $k'(p)\ne0$) and with the normalization of $k(Y(\alpha^{m_0}z))$. Since $L$ is affine, this proves analytic continuation of $Y$ through zero with nonzero derivative. The identity initially on an ordinary open disk gives it on the smaller half-disk by analytic uniqueness after applying the local inverse of $k$. In particular $S_n(0)\ne0$ implies $g_n(p)\ne p$ eventually. This is impossible by NDD42-03 on the physical access. Its component requirement follows from the common open-side continuation at the angular cap and a smaller ordinary anchor disk there. This proves the first claim of §2.

## 5. Stabilizers and termination

For a fixed angular germ $S$ with $S(0)=0$ and actual physical element $g$, (2) and the locally uniform approach in §3 give $g(p)=p$. If $|\mu|<1$, use the physical linearizer of $h$ and the component containing the late radial tail as above. Both $g$ and $g^{-1}$ preserve this access in the sense of NDD42-02. Indeed $S(\alpha^m i)/\alpha^m\to S'(0)i$ lies eventually in a compact upper half-plane set joined to $i$ by a fixed compact region. Its image under $Y(\alpha^m\cdot)$ lies in every fixed small physical disk for large $m$, and is joined to the radial point inside it. For a sufficiently small physical copy the full component comparison and the bounded derivative of $g$ therefore give inclusion in the desired larger copy. Apply the same reasoning to its inverse. The stabilizer commutes by NDD42-02.

If $|\mu|=1$, then $|x_{m+1}-p|/|x_m-p|\to1$, and $|x_m-p|=\exp(o(m))$. If also $S'(0)=1$, then $S(\alpha^m i)-\alpha^m i=O(\alpha^{2m})$; by Cauchy on the bounded angular cap,
\[
                      |g(x_m)-x_m|=O(\alpha^m).
\]
A nonidentity analytic germ fixing $p$ has a first nonzero displacement term of some finite order $d$, hence displacement comparable to $|x_m-p|^d$ along this sequence. This contradicts the preceding estimate. The angular derivative is therefore injective as a homomorphism on the angular stabilizer. Products and inverses fixing zero preserve the access by their angular formulas, so the stabilizer is abelian in this case as well.

For the high levels in NDD42-05 the first claim forces every element at sufficiently late levels to fix the same angle (otherwise take a sequence). All subsequent commutators of two such elements are the identity by the stabilizer claim. An angular identity on an open cap entails a physical analytic identity on the connected physical disk of the return maps. This proves the last claim.

The proof did not replace the physical omitted continuum by a smooth curve or assume a finite limit for $F$. It requires the actual open comparison in §1, which is not automatic for an arbitrary non-singleton prime-end impression. It rules out an angular hyperbolic return in a persistent-commutator region; it does not show that the indicated iterated commutator levels must be nontrivial for every family with large measured charge.
