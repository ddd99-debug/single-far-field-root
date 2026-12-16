# NIC32-4. A full pressure alternation bound for any nested geometry and robust large-radius growth

No cavity, no spectral simplicity and no common extension across the material are assumed. Let $m$ be the **first** index occupied by $k^2$ in the actual axial Dirichlet spectrum of the shell counted with multiplicity. Under a strict nesting match, there is such an eigenvalue, and the innermost and outermost complete walls have the same axis by the original symmetry result. The meridian of the outer wall is an arc if it meets the axis and a circle otherwise. For any complex scalar $c$, take a list of points in order on the open arc, or on a single traversal of the circle, where the real numbers $\Re(c q_B)$ are strictly alternating in sign. Then the length $N$ satisfies
\[
                                N\le 2m-1.                              \tag{1}
\]
In particular any $2M$ strictly alternating measurements force at least $M$ axial shell eigenvalues **strictly below** $k^2$, counting multiplicity.

Indeed the real projection of the actual field is a nonzero shell eigenfunction, since it has some nonzero conormal on the outer wall. It has at most $m$ nodal domains: if there were more, its truncations to any $m$ of them admit a nonzero combination orthogonal to the $m-1$ lower states. As in NIC32-1, that combination would minimize the form on the orthogonal complement and vanish on the unused component. This works for arbitrary multiplicity and even if there were infinitely many components. Axisymmetric nodal domains correspond to the connected components of the ordinary open meridian sign sets, by the argument of NIC32-1. Label every selected boundary point by the adjacent meridian nodal domain. Such a domain is well defined by the strictly nonzero derivative. Consecutive labels differ. Two different labels cannot occur in the subsequence order $a,b,a,b$, since the corresponding two connections in disjoint domains would cross. The ambient planar disk for this argument is the outer body meridian closed by the axial interval when needed. Removing the inner obstacle, including a toroidal hole, cannot make two paths crossing in this disk disjoint.

A word on at most $m$ labels with neither equal adjacent labels nor a subsequence $a,b,a,b$ has length at most $2m-1$. For a direct induction, remove all occurrences of its first letter. The alphabets in the resulting gaps, including the possible final gap, are pairwise disjoint by the forbidden pattern. If the first letter occurs $h$ times there are at least $h-1$ nonempty gaps. Apply the induction bound in each nonempty gap and add back $h$. This proves (1). No argument with unsigned pressure magnitudes or a global lift of phase is involved.

## Growth for the original pure exterior

For each fixed positive integer $M$ there exists $X_M<\infty$ with the following property. Take a sphere centered on the axis at any radius $R$ with $x=kR>X_M$. For all sufficiently small parallel-body inclusion neighborhoods of this sphere, **every** actual axial outer obstacle $B$ in the neighborhood and every legal inner obstacle $A$ in a matching strict pair have at least $M$ lower axial shell eigenvalues. Both topologies of $A$ are allowed. No uniform smoothness of the varying surfaces is needed, and the neighborhood may depend on the sphere. The following finite rational moment test can be used instead of a large-$x$ threshold whenever its indicated signs hold.

Use $\mu=\cos\theta$, $t=1+\mu$ and the complex spherical pressure functional $m_q(f)=\int f q/\int q$, with the same interval and measure as in NIC32-1. For each fixed integer $s\ge0$,
\[
                       m_q(t^s)=s!(i/x)^s+O_s(x^{-s-1}).             \tag{2}
\]
To prove this, let $w=i/x$ and $L_l=l(l+1)$. The exact Hankel formula gives
\[
    m_q(P_l)=(-1)^l
      \left(\sum_{a=0}^l
        \frac{\prod_{j=0}^{a-1}(L_l-j(j+1))}{2^a a!}\,w^a\right)^{-1}.
\]
The finite polynomial follows either from the spherical Hankel recurrence with the two initial terms in NIC32-1, or by substituting $h_l=(-i)^{l+1} e^{ix}x^{-1}$ times a polynomial in $i/x$ in the radial differential equation. Terms beyond $a=l$ in the product expression vanish. The coefficient of $w^a$ in the reciprocal is a polynomial $Q_a(L_l)$ of degree $a$ with leading coefficient $(-1)^a/(2^a a!)$. Indeed taking the top degrees in the formal product of the series and its reciprocal is exactly inversion of the exponential series $\exp(L_lw/2)$.

On polynomials in $\mu$ write $\mathcal L=-\partial_\mu((1-\mu^2)\partial_\mu)$. Since $P_l(-1)=(-1)^l$ and $\mathcal L P_l=L_l P_l$, the coefficient of $w^a$ in $m_q(f)$ for any fixed polynomial $f$ is $(Q_a(\mathcal L)f)(-1)$. The exact identity
\[
                 \mathcal L t^s=-2s^2 t^{s-1}+s(s+1)t^s
\]
shows these coefficients vanish for $a<s$ on $f=t^s$. At $a=s$ they equal $(-2)^s(s!)^2(-1)^s/(2^s s!)=s!$. The expansion only involves finitely many spherical degrees for that fixed polynomial, so the error in (2) is ordinary Taylor remainder at zero.

In particular for all large enough $x$ the $2M$ odd moments
\[
           I_j=\Im m_q(t^{2j+1}),\qquad 0\le j\le 2M-1,
                    \qquad (-1)^j I_j>0                              \tag{3}
\]
have strictly alternating signs. Condition (3) itself is an exact sufficient test at any $x$. The real continuous density $r=\Im(q/\int q)$ then has at least $2M$ strictly alternating values in the open interval. Otherwise its ordered nonzero signs have at most $h\le2M-2$ transitions. Choose separators $0<t_1<\cdots<t_h<2$ at these transitions and put $P(t)=\prod_{i=1}^h(t^2-t_i^2)$. Such separators exist by continuity, allowing an intervening zero interval. The product $r P(t)$ has one weak sign and is nonzero somewhere. Thus the two integrals against $tP(t)$ and $t^3P(t)$ have the same nonzero sign. But the coefficients of $P$ in $t^2$ have signs $(-1)^{h-j}$ at degree $j$, so (3) makes the two integrals have opposite signs. This proves the assertion.

The sign persistence argument of NIC32-1 applies to **any fixed finite** number of alternating points. Choose pairwise disjoint collar boxes, one per point. The positive-component truncation and the distributional conormal comparison there produce disjoint sign paths from the ordered exterior offset to the true moving wall. Planar separation preserves their order, irrespective of the arclength or oscillation of the actual moving meridian. Combining with (1) proves the growth statement.

The appearance of $kR$ and the exact moment signs comes from the genuine exterior of the prescribed coefficient-one plane. A known mixed double wall such as R998 has to satisfy the purely nodal bound (1) but does not inherit these pure moments. Conversely, (1) is a lower bound on the required spectral position, and unrestricted shells can have many lower levels. This proves no general contradiction merely from their number.
