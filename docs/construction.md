# How two obstacles share a far field

[Theorem 1.1, page 3](../edition/main.pdf#page=3) · [TeX source](../edition/sections/introduction.tex) · [Computations](../verification/README.md) · [Other constructions](comparison.md) · [中文](zh.md)

![The same blue rings surround A on the left and B on the right. The two central bodies are alternatives.](cover.png)

In the [axial section](geometry.svg), the dashed axis points in the direction $d$ of the incident wave. Each pair of blue disks is a cut through one solid torus. The disks stay in exactly the same places when $A$ is replaced by $B$. We draw three rings to represent the finite array. Their number, sizes and positions are schematic.

## Why the far fields agree

Fix $k>0$ and $d\in S^2$ and let $p(x)=e^{ikd\cdot x}$. We seek two bounded open obstacles in three dimensions,

$$
D_1=A\cup C,\qquad D_2=B\cup C.
$$

The central bodies are ball-like, with $\overline A\subset B$ and a positive gap between their boundaries. The common part $C$ consists of finitely many disjoint coaxial solid tori with positive tube radii, all separated from $\overline B$. Both obstacles have real-analytic boundaries and connected exteriors $G_j=\mathbb R^3\setminus\overline{D_j}$.

In $G_j$ the total field $U_j$ solves $(\Delta+k^2)U_j=0$ and vanishes on $\partial D_j$. The scattered field $U_j-p$ satisfies the outgoing Sommerfeld condition. With $r=|x|$ and $\theta=x/r$, the paper uses the normalization

$$
U_j(x)-p(x)=\frac{e^{ikr}}{4\pi r}f_{D_j}(\theta)+O(r^{-2}).
$$

Suppose the solution for $D_1$ also vanishes on $\partial B$. Since $G_2\subset G_1$, we can restrict this solution to $G_2$. It already has the correct trace on the tori and the correct radiation condition at infinity. Uniqueness for the exterior Dirichlet problem gives $U_2=U_1|_{G_2}$, hence

$$
f_{D_1}(\theta)=f_{D_2}(\theta)\qquad(\theta\in S^2).
$$

Only $G_1$ contains the shell between $\partial A$ and $\partial B$. A Dirichlet eigenfunction on that shell would give the two zeros. Its normal derivative at the outer surface must also match the scattering solution driven by the prescribed plane wave. The tori give us a way to tune that solution.

## A route through the proof

| Step | Reference |
| --- | --- |
| Invert the linear system at a resonant spherical shell | [Appendix A](../edition/appendices/infinite_inverse.tex) and [Proposition E.1](../edition/appendices/certificate.tex) |
| Vary both surfaces continuously with the field near the centre | [Theorem 2.2](../edition/sections/central.tex) and [Appendix B](../edition/appendices/analytic_foundations.tex) |
| Produce that field with distant rings and estimate the wave returning from the centre | [Section 3](../edition/sections/physical_realization.tex) and [Appendix C](../edition/appendices/torus_operator.tex) |
| Solve the feedback equation and set both auxiliary controls to zero | [Proposition 3.4](../edition/main.pdf#page=8) and [Proposition D.4](../edition/appendices/compact_return.tex) |
| Check all the boundary conditions with the prescribed wave | [Proposition 3.5, equations (3.10)–(3.11)](../edition/main.pdf#page=9) |

### 1. Inverting the shell problem

Work first with $k=1$ and $d=e_3$. A spherical shell resonates in degrees 0 and 3. The radial calculation rules out degrees 1, 2, 4, 5 and 6. For $\ell\ge7$ the energy inequality $\ell(\ell+1)>b^2$ applies because $b^2<49$.

Multiplication by a degree-three polynomial gives a banded real system. In the shifted matrix, row $n$ uses only columns $n-3$ through $n+9$, starting at zero if $n<3$. The [finite calculation](../verification/README.md) therefore needs columns through 40 for the first 32 rows.

For the remaining rows, (A.8) bounds the denominator away from zero. Lemma A.5 bounds the full off-diagonal row sum, including backward entries, by 0.035965. Extending the finite preconditioner by the identity on the tail gives an operator $\mathcal P$ with

$$
\|I-\mathcal P\mathcal B(u)\|_{\infty\to\infty}<0.288140,\qquad \|\mathcal P\|<5.623
$$

throughout $[0.08,0.09]$. [Lemma A.5](../edition/main.pdf#page=14) and [Proposition A.6](../edition/main.pdf#page=15) yield a two-sided inverse. Equation (A.9) controls the forcing beyond shifted row 203. At $u=0,0.08,0.09$ the degree-200 approximations differ from the full solution by less than $3\cdot10^{-63}$. [Proposition A.9](../edition/main.pdf#page=16) treats the weighted Hilbert space separately.

### 2. Choosing the surfaces continuously

The field supplied by the rings will itself depend on the central body. To solve for both together we need the surfaces to vary continuously with the local field.

In the regular basis of Definition 2.1, the real Banach space $X_L$ consists of complex axisymmetric Helmholtz fields with $\sum_\ell |a_\ell|L^\ell<\infty$. For inputs in a ball in this space, Theorem 2.2 gives a continuous choice of the two surfaces, an outgoing response and two real controls.

The [correction to line 1364](../paper/erratum.md) matters here. Differentiating the product of the operator and its input also differentiates the input. Including those terms preserves the angular width in the estimate. See [Lemma B.11, equations (B.17)–(B.20)](../edition/main.pdf#page=25), especially [the product rule in (B.19)](../edition/appendices/analytic_foundations.tex#L673), and Appendix F.

### 3. What reaches a distant ring

The prescribed plane wave still has unit amplitude at a remote torus. Contributions around its circumference add coherently at the centre. The outgoing wave from the central body reaches the torus with amplitude of order $1/R$.

The proof approximates the desired local field by a finite sum of axisymmetric beams. In the [coordinates of Section 3.1](../edition/main.pdf#page=6), the centre circle of a torus has radius $R_j\sin\beta_j$ and height $-R_j\cos\beta_j$. A bounded change in $R_j$ tunes the phase $R_j(1-\cos\beta_j)$ at $k=1$ while the tube radius stays fixed and positive.

[Estimates (C.12)–(C.13)](../edition/main.pdf#page=37) include interactions among all the rings. In the axisymmetric sector, the combined-field operator differs from the invertible disk blocks by $O(R^{-1/2})$. Once this operator is inverted, [estimate (3.5)](../edition/main.pdf#page=7) bounds the returning field due to the outgoing response and the controls by $C_K(M+|c|)/R$. Here $M$ bounds the Cauchy data of the outgoing field on a fixed sphere about the centre.

At this stage the rings see the plane wave, the outgoing response and the two auxiliary terms $c\cdot Q$. The local input $g$ need only be defined near the centre.

### 4. Keeping the array finite

The [order of choices](../edition/sections/parameter_order.tex) matters. Fix the annulus, boundary margins, beam family, positive tube radii and phase offsets. Choose one sufficiently large finite $R$. Only then project the return map $T$ onto modes through $N$.

In [Proposition D.4](../edition/main.pdf#page=43) the first component of the homotopy (D.6) stays nonzero on the ball boundary. The second stays away from zero on the annulus boundary, including the corners of the product. At the decoupled end of the homotopy the outer winding minus the inner winding is $-1-(+1)=-2$.

This nonzero degree gives a root for each projection. The tail on the compact image is bounded by $2^{-N-1}K_R$. As $N$ increases, a subsequence of roots converges to a solution of $v=T(v,\lambda)$ and $c(v,\lambda)=0$. The ring count and distance scale stay fixed throughout this limit.

### 5. Recovering the prescribed wave

Write $w$ for the outgoing response of the centre and $\mathcal S_C[h]$ for the outgoing field whose trace is $-h$ on the rings. With both controls zero, [equation (3.11)](../edition/sections/physical_realization.tex#L265) gives

$$
g=p+\mathcal S_C[p]+\mathcal S_C[w]=p+\mathcal S_C[p+w].
$$

The total field $U=p+w+\mathcal S_C[p+w]$ thus equals $g+w$ near the centre and vanishes on both central surfaces. On every torus boundary, $\mathcal S_C[p+w]$ cancels $p+w$. Both scattered terms are outgoing. The restriction argument above now applies.

Finally, rotate the common axis to $d$ and scale both obstacles by $1/k$. This restores the prescribed incidence and changes both far fields by the same transformation.
