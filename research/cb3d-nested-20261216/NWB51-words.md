# NWB51-5. Genuine repeated exterior scattering preserves the selected pressure but has a large negative imaginary part if used to complete the free-wave comparison

Use the physical notation of NWB51-4, $c=2c_0=k/(8\pi^2)$ and $S_D=I+ic F_D$ for either genuine obstacle. The following holds for every actual strict nesting, without symmetry or a restriction on resonances. Use the full angular space $L^2(S^2)$.

Let $\mathcal V$ be any fixed finite product of $S_A,S_B,S_A^*,S_B^*$ in any order. Let $m_B$ be the number of $S_B$ factors minus the number of $S_B^*$ factors. Then for every $\delta>0$ there are subspaces of arbitrarily large finite dimension on which
\[
 \left|\Im\langle g,\mathcal V F_B g\rangle
          -(1+2m_B)c_0\|F_Bg\|^2\right|\le\delta\|F_Bg\|^2,\qquad
              \|F_Bg\|>0\ (g\ne0).                                   \tag{1}
\]
In particular for every fixed positive integer $r$, with
\[
 V=S_A S_B^*,\qquad F^\flat=V^r F_B,
\]
$\Im F^\flat$ has infinite negative index. A correction of finite rank cannot restore nonnegative imaginary part. For $r=1$ the exact identity illustrating (1) is
\[
 \Im\langle g,VF_Bg\rangle
       =-c_0\|F_Bg\|^2+c\,\Re\langle g,F_A F_B^*g\rangle,               \tag{2}
\]
because $S_B^*F_B=F_B^*$.

## High angular subspaces and the strict gap

Write $u_g$ for the entire Herglotz wave of $g$. On a fixed finite-codimensional closed subspace $L_0$ of the angular space,
\[
       -\Re\langle g,F_Bg\rangle\ \ge c_1\|u_g\|_{H^1(B)}^2 .          \tag{3}
\]
Indeed the exact real identity is the interior energy in $B$ minus the real exterior Dirichlet-to-Neumann term, as in NWB51-4. The latter with its minus sign is nonnegative outside finitely many trace constraints by the elliptic harmonic lift comparison. The interior energy controls $H^1$ after orthogonality to sufficiently many low Neumann eigenfunctions in $B$. Pull all constraints back to the angular input. There is also the bound
\[
             |\langle g,F_A f\rangle|
            \le C\|u_g\|_{H^1(A)}\,\|u_f\|_{H^1(A)}                 \tag{4}
\]
by the full interior Green identity on $A$, the trace theorem and the bounded exterior conormal map. Since $\bar A\subset B$, the space of Helmholtz solutions in $H^1(B)$ restricts compactly to $H^1(A)$ by interior elliptic estimates. Consequently for any $\eta>0$, on a further fixed finite-codimensional closed subspace $L\subset L_0$,
\[
 |\langle g,F_A f\rangle|
      \le\eta\sqrt{-\Re\langle g,F_Bg\rangle}\,
              \sqrt{-\Re\langle f,F_Bf\rangle}\quad(g,f\in L).          \tag{5}
\]
This follows by removing finitely many singular directions of the compact restriction. It applies also to $F_A^*$ by transposition with conjugation.

There are singular-value bands $[s,2s]$ of $F_B$ of unbounded dimension as $s\downarrow0$. To see this choose a fixed ball in $B$ with center $b$ and take angular inputs of the form $e^{-ik b\cdot\omega}$ times a spherical polynomial of degree at most $n$. Their waves on that ball have $L^2$ norm at least
$\exp(-n\log(n+1)-C(n+1))\|g\|$. Indeed after translation the harmonic blocks have diagonal radial multipliers $4\pi i^\ell j_\ell(kr)$. On a small fixed annulus the spherical Bessel series bounds $|j_\ell(kr)|$ from below by a fixed positive multiple of $(kr)^\ell/(2\ell+1)!!$, uniformly in $\ell$. Intersecting this $(n+1)^2$-dimensional space with $L_0$ and using (3) and Cauchy-Schwarz gives at least $(n+1)^2-O(1)$ singular values at least $\exp(-2n\log(n+1)-C'(n+1))$. There are only $O(n\log(n+1))$ dyadic bands from there to $\|F_B\|$. Each fixed band away from zero is finite dimensional, proving the assertion. This argument uses all angular orders, which are available as mathematical tests on the same pair.

## Word estimate

In such a band normality gives a joint spectral subspace of $F_B,F_B^*,S_B,S_B^*$. Replace each $S_A^{\pm1}$ by $I$ plus its signed multiple of $F_A$ or $F_A^*$. The term without these far factors is $S_B^{m_B}F_B$. On an eigenvector where $S_B=e^{i\theta}$ use $F_B=(e^{i\theta}-1)/(ic)$. As $s\downarrow0$, the ratio of the imaginary part of $e^{im_B\theta}F_B$ to $|F_B|^2$ is
\[
    \frac{c}{2}\frac{\sin((2m_B+1)\theta/2)}{\sin(\theta/2)}
                 =(1+2m_B)c_0+o(1).
\]
Use the branch $\theta\to0$. This estimate is uniform in the band.

Every other term, paired against $g$, has one or more occurrences of $F_A$ or $F_A^*$. Impose the finitely many constraints that the vectors on either end of these occurrences, after moving exterior powers of $S_B$ to the left or right, belong to $L$. They have the forms $S_B^j g$ and $S_B^l F_Bg$ for finitely many signed integers $j,l$. Their norms are $\|g\|$ and $\|F_Bg\|$. For a single occurrence (5) gives an upper bound $2\eta s\|g\|\|F_Bg\|$. For two or more occurrences use
\[
 \|F_A v\|^2=\|F_A^*v\|^2
       =c_0^{-1}\Im\langle v,F_A v\rangle
       \le (2\eta s/c_0)\|v\|^2
\]
at both ends by (5) in the band, bounding intervening factors by their operator norms. Thus the total error is at most $C_{\mathcal V}\eta\|F_Bg\|^2$ since $s\|g\|\le\|F_Bg\|$. The constraints depend on $\eta$ and the word but not on the band. Choose $\eta$ first and then sufficiently small bands of unbounded dimension. This proves (1).

## Why this applies to the selected column comparison

Consider the comparison outgoing map $D^\flat=V^rD_0$ from the same outer traces. Its norm on every trace is unchanged. By the full Green transpose relation the associated pressure map would have to be
\[
 Q^\flat=Q P (V^\top)^rP=Q(S_B^*S_A)^r,
\]
where $P$ is the linear antipodal reversal and the second equality uses the true reciprocal kernels. If the original plane matches then $Q^\flat\delta_d=Q\delta_d$ for **all** these powers, including the exact conormal, not merely its norm or an angular projection. The hypothetical output for a free input with zero outer total trace would be $-D^\flat H=V^rF_B$. By (1) this cannot satisfy even nonnegative imaginary part on the full angular space. This failure does not rely on the finiteness of the matching incidence space. The actual product of the scattering unitaries is a valid unitary; it is its use to change the outgoing trace map while retaining the same free incident problem that fails.

No implication from one matched column to passivity of this new comparison operator has been proved. The large negative subspaces cannot be treated as additional observed incident fields or as automatic matched directions.
