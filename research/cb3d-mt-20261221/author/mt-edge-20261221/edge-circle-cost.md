# What the whole-circle pulse does and does not pay at one point

This is a cost and scope check on **edge-circle-signal.md** and **circle-return.md**. The construction there allows widths to be chosen arbitrarily small *at each fixed block*. That operation is harmless in an increasing finite smooth topology but can be expensive in a uniform one-point remainder. We give one quantitative estimate on the chosen profile algorithm and one optional consequence for the actual limit material. Neither is a lower bound against all possible physical matches.

## 1. An exponential loss of the separated skew moment

Consider the restrictions (P6) of **sp16-first.md** as used there, with the displayed choice $B_0$ at the first half-plane inversion. They imply
$$
             \int t^k f(t)\,dt=\int t^k g(t)\,dt=0,
                         \qquad 1\le k\le B_0.                    \tag{P27}
$$
In fact in the zero-shift reference with $\mathcal V=V$, the leading scaled source of the first material response is, up to overall sign, $\Delta_{y,t}(\gamma(y)t h(t,\theta))$. This follows by differentiating the change of variables on the quadratic $p_1 A U$. Equivalently, subtracting the local term $H_1 V_A$ leaves the harmonic leading Euler response. The conditions of (P6) on the individual right-side templates impose their moments on this combination for each angle as well. Test against $\Im(t+i y)^k$ on the upper half-plane. The harmonic polynomial is zero at $y=0$ and its inward derivative there is $k t^{k-1}$. Green's identity gives (P27), first for $h$, then for its cosine and sine components. This argument concerns the specific sufficient restrictions used there. One may also impose (P27) separately by the rank lemma of **edge-circle-signal**, §2.

Let $B$ be any positive integer for which (P27) holds through $k=B$. For the separated supports $(1,2)$ and $(3,4)$ we have
$$
    |\mathcal L_j(f,g)|\le
          \frac{C(j+2)}{p_1}\,3^{-B}\|f\|_\infty\|g\|_\infty.    \tag{P28}
$$
Indeed for $t\in(1,2)$ expand $\log(z-t)$ in the $z$ variable about $7/2$ on $3<z<4$. The expansion parameter has modulus at most $1/3$; its polynomial of degree $B-1$ integrates to zero against $z g(z)$. The remaining kernel is bounded by $C3^{-B}$. Interchange supports and use the center $3/2$ for the other term. In (D5) the outer negative powers have modulus at most one. This proves (P28). In particular if one of the four **limiting** signals has size $s>0$, at least one of the input norms is at least
$$
                   \left(\frac{s p_1 3^B}{C(j+2)}\right)^{1/2}.
$$
This is compatible with every fixed-block rank claim. No uniform bound for the profiles as $r$ grows was used in the induction. The estimate does not apply without the moment and support requirements and concerns the limiting signals, not an assertion that the mean residual of every physical block is bounded below. In particular the targets in (D10) carry powers of the width in the scaled comparison.

## 2. An optional test on a single physical limit

For this statement use the entire construction of **circle-start**, **sp16-first**, **sp16-second**, **edge-circle-resonance**, **edge-circle-signal**, **circle-return**, and the fixed spherical smoothing and passage to the limit of the arc proof. It is conditional on the existence and recalibration assertions proved in those chapters. Fix in advance *any* positive finite sequence $D_N$, with no restriction on its growth. In that construction one can choose the successive pulse widths so that on **the same limiting material**, for every point $P$ of the whole seam and every block $r=128,132,\ldots$, the graph $G_P$ of the actual physical wall in orthonormal Cartesian coordinates about the tangent plane at $P$ satisfies
$$
 \sup_{0<|Y|\le 1/r}
      \frac{|G_P(Y)-T_{N-1}G_P(Y)|}{|Y|^N}>D_N,
             \qquad N=r/2+2.                                    \tag{P29}
$$
Here the supremum is restricted to the graph chart, which can be chosen with a fixed positive radius. This is an *optional choice of the smallness requirements*, not a claim about every possible sequence of widths. For instance one may take $D_N=N^N (N!\log^N(e+N))^{1/2}$. It then violates (10) simultaneously at all seam points, directly in physical tangent coordinates without using the distant discrepancy. The construction still imposes the mirror jets, so the test distinguishes two requirements on one material. It does not provide an obstruction to a different scheme achieving (10).

### Fixed block

Work at $p=r+4$ and $a_*=r/2$. In (D1) the selected $f$ is fixed, real, nonzero, and independent of the finite vector $c$ after the other profile choices. Fix $t_0\in(1,2)$ with $f(t_0)\ne0$. All choices of $g$ have disjoint support. The inputs $k$ selected for the bounded ball containing the new solution remain bounded in a fixed finite-dimensional smooth space as $\delta\downarrow0$. We consider that whole ball with the older variables $x$ in the bounded neighborhoods used in (CS10). The raw previously shifted embedding in the analytic collar is
$$
        X_0=X(H(U,\theta),U,\theta)
$$
in the notation of (AR4); the old $H$ includes the newly installed projected pairs but neither shift of (D1). Its $C^N$ norm is bounded independently of $\delta$ for this fixed block because $N<p$ and the previously chosen widths are fixed. It has the common tangent along the seam.

For each $P$ of angle $\theta_0$, choose $\theta$ either $\theta_0$ or $\theta_0+\delta$ so that $|\cos\theta|\ge\frac12|\sin\delta|$. Such a choice follows from $\sin\delta=\sin(\theta_0+\delta)\cos\theta_0-\cos(\theta_0+\delta)\sin\theta_0$. Take $U=\delta t_0$. The two added shifts there satisfy
$$
          |s_1|\ge c_r\delta^{a_*+1},\qquad
          |s_1|\le C_r\delta^{a_*},\qquad
          |s_2|\le C_r\delta^{r-1}.                             \tag{P30}
$$
Here $U/P(U)$ in (D1) tends to $1/p_1\ne0$, with $P(U)$ denoting the reference pressure function. Constants may depend on the whole finite block, but not on $\theta_0$. The actual new physical point at this parameter is
$$
            X_+=X(H+s_1+s_2,U,\theta)+\Delta .
$$
The fixed smoothing error $\Delta$, including any fixed term of (AR24), is flat at the seam and is $O_r(\delta^N)$ at the point in question, uniformly on the stated neighborhoods. For this last value estimate alone, the direct raw embeddings have uniformly bounded first derivatives. The first absolute moment of the normalized kernel in (AR21) is $O(\sqrt{\sigma})$, hence smaller than any power of $\delta$ here. For equality of Taylor jets at a smooth finite zero, (AR22) applies separately at the chosen positive width.

Use the fixed unit normal $\nu$ and orthogonal tangent projection $\Pi_P$ at $P$. Let $Y_0=\Pi_P(X_0-P)$, $Y_+=\Pi_P(X_+-P)$. Both have size comparable to $\delta$, because $t_0$ is fixed positive, the differential of the reference parametrization is nonsingular and the two parameter changes $U,\theta-\theta_0$ have size $O(\delta)$. Write $T$ for the degree $N-1$ Taylor polynomial of the old raw Cartesian graph at $P$. This is also the Taylor polynomial of the new physical graph at that point: $s_1$ is zero in a full neighborhood, $s_2$ starts at degree $r-1>N-1$, and the smoothing difference is flat. The inverse function for the projection preserves equality of the jets. Uniform local graph and Taylor bounds for the old embedding follow from its bounded $C^N$ norm and the fixed invertible first derivative at the seam, with constants depending on the block. Thus
$$
 \nu\cdot(X_0-P)-T(Y_0)=O_r(\delta^N),\qquad
 |T(Y_+)-T(Y_0)|\le C_r\delta\, |X_+-X_0| .
$$
Also $\nu\cdot X_A(0,0,\theta_0)=b>0$ in the outward chart, so
$$
 \nu\cdot(X_+-X_0)=(b+O_r(\delta))(s_1+s_2)+O_r(\delta^N).
$$
Equations (P30) and $N=a_*+2$ now give
$$
             |\nu\cdot(X_+-P)-T(Y_+)|\ge c'_r\delta^{a_*+1}.
$$
The quotient in (P29) at that point is at least $c''_r/\delta$. Choose $\delta$ after all earlier choices and estimates at this block, small enough to have the quotient strictly greater than $2D_N$ uniformly in $P$, and $|Y_+|<1/(2r)$. The actual solution of (CS10) stays in the stated neighborhoods. Thus the estimate applies at its physical zero.

### Persistence under later recalibrations

The next block is $r+4$. Its permitted small-change norm on the geometry in **circle-return** §4 includes $C^{(r+4)/2-1}=C^{N-1}$, with higher norms for all later blocks. Hence one can retain the strict inequalities just obtained by shrinking all future change allowances in those norms. More explicitly, keep the same parameter choices $U=\delta t_0$, $\theta=\theta_0$ or $\theta_0+\delta$ of the earlier block. The supremum over these two tests is a continuous function of the old wall jets through $N-1$ and the actual point values of the embedding, uniformly for all $\theta_0$. The projected denominators at these two tests are bounded away from zero at the fixed earlier width, and the jets of the projected Cartesian graph depend smoothly on those of the embedding with uniformly invertible base differential. If the allowances are made in the raw parametrization, the smoothing leaves all the jets unchanged and has sup norm at most one as an operator on differences of embeddings. The same finite-test continuity therefore applies. Compactness gives a positive tolerance for the entire circle at each earlier block. At each later step impose the finitely many earlier tolerances with a geometric summability factor, in addition to the ordinary convergence and geometry restrictions. This proves (P29) on the single final material.

The calculation uses the Cartesian graph and the true point of the material, not just the new wall increment evaluated in isolation. The optional high growth arises from choosing the width **after** fixing the block's nonzero profile. It does not say that optimizing the widths, changing the profiles, or changing the whole mechanism could never support a critical remainder.
