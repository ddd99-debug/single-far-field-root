# A sharp physical decay scale on proper interior cones

The zero count on a ray and the order of decay strictly inside the visible opening are different measurements. Here we treat the true difference, and keep the real projection fixed. In particular a real-quadrature measurement on the mirror is not a measurement of both phases on the wedge.

## 1. An obstruction for any tangent opening

Let $A$ be a legal body, $B=MA$ with $M$ a plane reflection preserving the given unit plane wave, and suppose $P$ on the mirror is an exposed transverse crossing. Choose orthonormal coordinates $(x,t,s)$ there, with $M$ reversing $x$ and the actual fluid tangent region $t>\kappa x$, $\kappa>0$, reversing the sign of the coordinate $x$ if needed. Thus the common tangent opening is
$$
     \mathscr C=\{t>\kappa |x|\},\qquad
     \psi=\arctan(1/\kappa),\quad \alpha=\pi/(2\psi).
$$
Take any one constant $|\eta|=1$, write
$$
     V(X)=\Re\{\eta(U_A(X)-U_A(MX))\},\qquad
     f(t,s)=\partial_x V(0,t,s)/2 .
$$
Let $K$ be any compact subset of the open cone $\mathscr C$ containing a nonempty open set. With origin at $P$, set
$$
              m_K(h)=\sup_{X\in K}|V(hX)|.
$$
All these small scaled compact sets lie in the true unbounded common fluid. This follows by transversality as for the positive quadrant in tracks §2. If the far fields differ then for all sufficiently small $h$
$$
                    m_K(h)\ge \exp(-C_K h^{-\alpha}).             \tag{C1}
$$
There is also a corresponding estimate for
$$
              m_I(h)=\sup_{(t,s)\in I}|f(ht,hs)|
$$
on every compact $I\subset\{(t,s):t>0\}$ with nonempty interior. Constants may depend on the body, frequency, phase and the selected set.

We give the proof and spell out the continuation used in both directions. If the far fields differ the fixed real projection $V$ cannot vanish on a fluid ball, and $f$ cannot vanish on a visible open patch by the Cauchy and flux argument in mirror.md. There is a fixed nonnegative integer $j$ such that
$$
        F(\tau)=\frac{d^j}{d\lambda^j}
            f(\tau\cos\lambda,\tau\sin\lambda)\Big|_{\lambda=0}
$$
is not identically zero for small positive $\tau$. Otherwise the angular Taylor series gives a zero patch. On
$\tau=(D'+z^{1/\alpha})^{-1}$, $\Re z>0$, $D'$ sufficiently large, $F$ is holomorphic of at most polynomial growth in $|z|$. For clarity, the critical-sector proof in tracks §2 applies to the straight line $s=0$ with direction $e=e_t$ and $e\cdot\nu_A=\sin\psi$. Use the Green representation of the real field of the single material on its local graph box, analytically continuing the real kernel. A fixed number of observation derivatives costs at most a fixed additional power since the same squared distance has the lower bound $c|\tau|^3$ and avoids the cut. Multiplication by powers of $\tau$ from the angular derivatives causes no loss. Division by $C(1+z)^p$ thus gives a nonzero disk-bounded function on the right half-plane.

It follows from tracks §1, (P1), that for each small $h$ the values of $F$ on $[h,2h]$ have supremum at least $\exp(-C h^{-\alpha})$. Indeed one can take $R=(1/(2h)-D')^\alpha$ and $x\in[1,2]$, since $2^{1/\alpha}<2$. The integral bound in (P1) supplies an $x$ where the normalized negative logarithm before division by $R$ is at most $C R$. Restoring the polynomial factors preserves the lower bound with an enlarged constant.

On compact subsets of $\mathscr C$ the functions $V(hX)$ are uniformly bounded and solve Helmholtz with frequency $kh$. Smallness on a fixed ball propagates to any fixed compact in this cone up to fixed positive powers and constants independent of small $h$. Indeed adjoining a variable $v$ with the factor $e^{kh v}$ gives a four-dimensional harmonic function, and the squared spherical mean on balls is a sum with nonnegative coefficients in even powers of radius by homogeneous harmonic orthogonality. Log-convexity in log radius and the interior mean estimate propagate a positive power over each ball of a finite overlapping chain. Such chains with enlarged balls in the cone exist by compactness and connectivity. Fixed derivatives obey the same bounds on smaller balls. Applying this from an interior ball of $K$ to a neighborhood of $(0,t,0)$ for $1\le t\le2$ gives
$$
                \sup_{h\le\tau\le2h}|F(\tau)|
                           \le C h^{-1} m_K(h)^\delta
$$
for some $\delta>0$: the $x$ derivative costs $h^{-1}$ and the other derivatives are angular derivatives in fixed scaled coordinates. This proves (C1).

## 2. A uniform passage from real mirror disks to interior balls

To start with $m_I(h)$ we explain the needed real-to-complex estimate. On a fixed smaller real bidisk in the interior of $I$, $f(ht,hs)$ extends holomorphically to fixed complex polydisks with a polynomial bound $C h^{-N}$. For instance the scaled harmonic lift of $V$ on an interior ball is given by its ball Poisson formula; the kernel extends to a fixed smaller complex ball by its explicit power denominator and is uniformly bounded there after scaling to a ball of fixed size. Differentiation and the factor $h^{-1}$ give the claim.

For a one-variable holomorphic function bounded by $M$ on a disk of radius $R$ and by $0<\epsilon\le M$ on its central real segment $[-R/8,R/8]$, the supremum on the disk of radius $R/8$ is at most $C M^{1-\delta}\epsilon^\delta$ for some fixed $\delta>0$. For example interpolate at $l+1$ equally spaced points in the segment. On this smaller disk the interpolation polynomial costs $C_1^{l+1}\epsilon$ by the factorial products of the gaps, while Cauchy's contour on radius $3R/4$ bounds the remainder by $C M(2/5)^{l+1}$. Balancing by a choice $l+1$ proportional to $1+\log(M/\epsilon)$ proves the estimate. Use this twice with the other variable fixed, shrinking the real and complex neighborhoods if necessary. The case $\epsilon=0$ follows by uniqueness.

Now on a smaller complex bidisk,
$$
             |f(ht,hs)|\le C h^{-N'} m_I(h)^{\delta'} .
$$
The $x$-series for $V(hX)$ starts with zero constant term, the linear term $2h x f(ht,hs)$, and has successive terms given by
$$
          2h \frac{x^{2l+1}}{(2l+1)!}
                    (-\partial_t^2-\partial_s^2-k^2h^2)^l f(ht,hs).
$$
Cauchy estimates on a still smaller bidisk bound their sum for sufficiently small fixed $|x|$ by $C h^{-N''} m_I(h)^{\delta'}$. The series there is the true field by its equation and analyticity. This provides an initial ball and proves the claimed mirror version of (C1) as well.

In the other direction, if $f(ht,hs)$ is bounded by $C\exp(-c h^{-\alpha})$ on even one such fixed real bidisk, then the same bound, with changed positive constants, holds for $V(hX)$ on **each** compact subset of the interior cone. Combine the two-variable estimate, the $x$-series and ball propagation. All fixed derivatives (in physical coordinates as well) satisfy estimates of this type. This deduction only transfers a real near-field bound; it does not establish a global zero. The constants can deteriorate without bound as the compact sets approach the faces.

## 3. What scale can force equality

Consequently if on one such $K$ or $I$ the quantity $h^\alpha\log(1/m(h))$ has infinite limsup as $h\downarrow0$, the physical columns agree. Conversely agreement makes each such reading identically zero by Rellich. The criterion permits a sequence of scales. Changing the measurements on a single radius to measurements on a compact set with interior is essential to the proof.

In the right-angle construction, the common opening is $\pi/2$. The collective angular estimate below will give
$$
                  |f(ht,hs)|\le C e^{-c/h^2}
$$
on a fixed bidisk about $(1,0)$. Thus (C1) is sharp even for one actual exterior total under the coefficient-one plane, the true room doublet, a fixed phase, and one positive-volume asymmetry. The constructed field has unequal far fields. In particular even the critical exponential rate on **every proper interior cone** with all fixed derivatives, in addition to (9), must not replace the complex-sector or uniform wall hypotheses in an endpoint theorem.
