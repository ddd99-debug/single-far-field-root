# Why one far field can have two sources

[Theorem 1.1, page 2](../paper/main.pdf#page=2) · [source](../paper/sections/introduction.tex) · [guide to checks](../verification/README.md)

![Two alternative central walls with a fixed array of solid tori](geometry.svg)

The two central bodies are alternatives. They are never installed together. The ring array is repeated in the drawing to show what stays fixed. Its count and scale are schematic. The short arrows show feedback between the rings and the centre. The blue arcs on the right denote a common far-field measurement, with no claim of equality inside the intervening shell.

## Statement

Fix any $k>0$ and any $d\in S^2$ **before** choosing the geometry. Use only $p(x)=\exp(ikd\cdot x)$ with coefficient one. The construction gives distinct bounded open materials $D_1=A\cup C$ and $D_2=B\cup C$ in three dimensions. The analytic ball-like central bodies satisfy $\overline A\subset B$ with positive clearance. The common part $C$ is a finite union of mutually separated coaxial solid tori of positive tube radius, separated from $\overline B$. All boundary components are real analytic. Each full exterior $G_j=\mathbb R^3\setminus\overline{D_j}$ is connected.

In $G_j$ the total field satisfies $(\Delta+k^2)U_j=0$. Its trace vanishes on all of $\partial D_j$ and $U_j-p$ satisfies the outgoing Sommerfeld condition. With $r=|x|$ and $\omega=x/r$ the normalization is

$$
U_j(x)-p(x)=\frac{e^{ikr}}{4\pi r}F_j(\omega)+O(r^{-2}).
$$

Then $F_1(\omega)=F_2(\omega)$ for **every** $\omega\in S^2$. The boundaries of the common tori belong to both obstacles' boundaries. Only the central bodies have strict closure inclusion.

## Read backwards from the observable

| Required conclusion | What provides it | Check |
| --- | --- | --- |
| Equal far fields | Full wall conditions and one outgoing field | [§3, (3.10)–(3.11)](../paper/main.pdf#page=9) |
| No auxiliary incident term | Simultaneous root for illumination and both real controls | [Proposition 3.4](../paper/main.pdf#page=8) and [D.4](../paper/appendices/compact_return.tex) |
| A compact return with boundary clearance | Finite torus response, a small feedback estimate and two opposite windings | [§3](../paper/sections/physical_realization.tex) and [Appendix C](../paper/appendices/torus_operator.tex) |
| Continuous central response | Local analytic data and a same-width derivative estimate | [Theorem 2.2](../paper/sections/central.tex) and [Appendix B](../paper/appendices/analytic_foundations.tex) |
| A usable central inverse | Resonant shell, normalized infinite rows and a finite preconditioner | [Appendix A](../paper/appendices/infinite_inverse.tex) and [Proposition E.1](../paper/appendices/certificate.tex) |

### 1. From a finite calculation to an infinite inverse

In units $k=1$ a spherical shell resonates at degrees 0 and 3. The radial run eliminates degrees 1, 2, 4, 5 and 6. The energy inequality $\ell(\ell+1)>b^2$ handles $\ell\ge7$ because $b^2<49$. Multiplication by the degree-three polynomial gives a banded real system. The shifted row $n$ only uses columns $n-3$ through $n+9$, truncated at zero. Thus the first 32 rows need columns through 40.

The [certificate](../verification/README.md) checks this finite rectangle. For all remaining rows, (A.8) keeps the denominator away from zero. Lemma A.5 bounds the **entire** off-diagonal sum, including backward entries, by 0.035965. Extending $P$ by the identity on the tail gives

$$
\|I-P\mathcal B(u)\|_\infty < 0.288140,\qquad \|P\|_\infty<5.623
$$

on the closed interval $[0.08,0.09]$. Read [Lemma A.5 and Proposition A.6](../paper/main.pdf#page=14) for the two-sided inverse and (A.9) for the forcing beyond shifted row 203. At $u=0,0.08,0.09$ the degree-200 approximants acquire a full solution error below $3\cdot10^{-63}$. The passage to the weighted Hilbert inverse has its own argument in [Proposition A.9](../paper/main.pdf#page=16).

### 2. The input has to be local

The real Banach space $X_L$ consists of complex axisymmetric Helmholtz fields with $\sum_\ell |a_\ell|L^\ell<\infty$ in the regular basis of Definition 2.1. Theorem 2.2 selects two walls, an outgoing response and two real controls continuously over a ball of such inputs. A choice of a zero for every parameter would give no such continuity. The [line 1364 correction](../paper/erratum.md) preserves the angular width while charging for the differentiated input. Check [Lemma B.11 and (B.17)–(B.20)](../paper/main.pdf#page=25), particularly [(B.19)](../paper/appendices/analytic_foundations.tex#L673), and Appendix F together.

### 3. The rings respond differently to the two fields

The incident plane has order-one amplitude at a remote torus. Contributions around its circumference add coherently at the centre. With fixed small positive tube radii, bounded real shifts in the major distance tune the phases $kR_j(1-\cos\beta_j)$. The target is approximated by a finite sum of axisymmetric beams. A central outgoing field reaches those tori with amplitude of order $1/R$.

The [block estimates (C.12)–(C.13)](../paper/main.pdf#page=37) control the full interacting combined-field operator in the invariant sector. The difference from the invertible disk blocks is $O(R^{-1/2})$. After inversion, [estimate (3.5)](../paper/main.pdf#page=7) bounds the return of the outgoing response with its control correction by $C_K(M+|c|)/R$. Before the joint root is found, the loads on the tori also include the finite regular controls $c\cdot Q$ alongside the global plane and the outgoing response. At the root the controls vanish. The local input $g$ stays near the centre.

### 4. Choose the apparatus before taking a limit

Fix the annulus, boundary margins, finite beam family, positive tube radii and phase offsets. Choose a single sufficiently large **finite** $R$ before projecting the return $T$ onto modes through $N$. See the [order of choices](../paper/sections/parameter_order.tex).

In [the proof of Proposition D.4](../paper/main.pdf#page=43), the first component of the homotopy (D.6) stays nonzero on the ball boundary. On the annulus boundary the second has a strict margin, including the corners. At the simple end of the homotopy the outer winding minus the inner winding is $-1-(+1)=-2$. Projected roots therefore exist. The uniform tail on the compact image is at most $2^{-N-1}K_R$. A convergent subsequence gives $v=T(v,\lambda)$ in the full space and $c(v,\lambda)=0$. The limit concerns the projection order alone.

### 5. Eliminate the auxiliary illumination

At that very root, [equation (3.11)](../paper/sections/physical_realization.tex#L265) identifies the local input,

$$
g=p+\mathcal S_C[p]+\mathcal S_C[w]=p+\mathcal S_C[p+w].
$$

Hence $U=p+w+\mathcal S_C[p+w]$ equals $g+w$ near the centre. It vanishes on either entire central wall. On $C$ the torus scattering problem cancels $p+w$. The two outgoing terms have no incoming part. Restricting this field to each obstacle's own exterior gives the same outgoing field near infinity. The final rotation sends the axis to $d$ and spatial scaling by $1/k$ recovers the prescribed wavenumber. Equality survives the common normalization change.
