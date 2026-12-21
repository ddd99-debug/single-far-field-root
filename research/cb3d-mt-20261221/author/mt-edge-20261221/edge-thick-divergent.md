# A sharp obstruction to the Kelvin estimates on a divergent oblique list

Use the fixed normalization of kelvin.md and lattice.md in the sibling directory mt-20261221. The scale $r>0$ is arbitrary and fixed. The conclusion concerns the actual Helmholtz-corrected **test space**. It does not exclude another nonlinear method of producing physical equality.

## 1. Statement

Fix one of the oblique directions and write
$$
 0<\gamma=\sin\frac{\pi}{12(m+1)},\qquad
 a=\frac{\sqrt{1-\gamma^2}}{\sqrt2},\qquad
 \psi=\arcsin a,\qquad \alpha=\frac{\pi}{2\psi}.
$$
The source direction in $(a_{\rm coord},u,s)$ is $(a,a,\gamma)$ and $e_x=(-1,1,0)/\sqrt2$. Consider distinct positive radii $\rho_j\to\infty$ with
$$
                            \sum_j \rho_j^{-\alpha}=\infty. \tag{V1}
$$
Use the original Hilbert weight
$$
 W(\xi)=|\xi_1|^2|\xi|^{(B-3)/2}e^{-\Psi(|\xi|)},\qquad B\ge8 ,
$$
and $\|q\|_{\mathcal H}=\|Wq\|_2$. Let $\mathcal S$ be just the real finite linear span of the individual $Q_{\rho_j}$ of (L3) on this ray. We need no polynomial rows. For every integer $N\ge0$ there are $q_h\in\mathcal S$ with
$$
 \|q_h\|_{\mathcal H}\to0,\qquad
 \partial^\delta q_h(0)=0\quad (|\delta|<N),\qquad
 (\partial_{\xi_1}+i\partial_{\xi_2})^N q_h(0)\to C_N\ne0 . \tag{V2}
$$
At $N=0$ the last assertion concerns $q_h(0)$. In particular evaluation at zero is unbounded, and for every positive order the whole order-$N$ jet at zero is unbounded even on the exact kernel of all lower Taylor rows. This is sufficient to disprove any uniform real compact pointwise bound near zero, hence every local analytic estimate of type (K1), (S15) or (O2). We do not assert that each prescribed individual partial derivative is nonzero on this system. For example the first $u$ coefficient of the uncorrected kernels vanishes.

The same assertions hold with the regularized $v_*$ weighted norm from arbitrary.md, or with any weight $w_0$ for which $(1+|\xi|)^k w_0(\xi)$ belongs to $L^2(\mathbb R^2)$ for all finite $k$. The graph proof even works for the norm combining finitely many such weights. The schedule $\rho_j=r(D+(2j+v_j)^{1/3})$, $0\le v_j\le1$, makes (V1) precisely divergence of $\sum j^{-\alpha/3}$ on the selected disjoint intervals. No estimate on the separation inside or between pairs is needed.

## 2. Sector analyticity in the graph norm

Put $V=(a,\gamma)$, so $|V|=\cos\psi$. The uncorrected kernel in (L3) and the exact corrected one are
$$
 \begin{split}
 D_\rho(\xi)&=\rho^2-2\rho\,V\cdot\xi+|\xi|^2,\\
 Q^0_\rho(\xi)&=\frac{\rho^3}{2\pi\sqrt2}
      \big[-D_\rho(\xi)^{-3/2}+3a\rho\,\xi_1 D_\rho(\xi)^{-5/2}\big],\\
 Q_\rho(\xi)&=Q^0_\rho(\xi)+\int_0^1 L_\rho(b)Q^0_\rho(b\xi)\,db,\\
 L_\rho(b)&=\sum_{j\ge1}
   \frac{(-r^2/(4\rho^2))^j}{j!(j-1)!}b^{3/2}(1-b)^{j-1}.
 \end{split} \tag{V3}
$$
For the derivative formula, the half-space Poisson numerator is the source height $a\rho$ and its $x$ derivative is $-1/\sqrt2$. The $x$ derivative of the squared distance is $-\sqrt2\,\xi_1$ because the source is on the mirror. The radial scaling $Q^0_{\rho/b}(\xi)=Q^0_\rho(b\xi)$ gives the third line. Thus the correction uses the whole series, including all powers of the true frequency scale.

For real $\xi$ the roots of $D_\rho(\xi)$ as a polynomial in $\rho$ are
$$
 V\cdot\xi\ \pm i\sqrt{|\xi|^2-(V\cdot\xi)^2}.
$$
When nonzero their arguments have absolute value at least $\psi$. They therefore lie outside the open sector $S=\{|\arg\rho|<\psi,\ \rho\ne0\}$. Use the holomorphic square root continued from positive real $\rho$. This is well defined since the sector is simply connected and the quadratic has no zero there. On compact subsets of $S$ the distance from $\rho$ to both roots is uniformly bounded below, including when $\xi$ is replaced by $b\xi$ for $0\le b\le1$. The same is true on the shifted sector
$$
 \rho=A+w^{1/\alpha},\qquad \Re w>0,\qquad A>0
$$
with the principal power. Indeed the Euclidean distance to the complement of $S$ is at least $A\sin\psi$ on that shifted sector. It follows from (V3) that there
$$
 |Q^0_\rho(b\xi)|\le C_A(1+|\rho|)^4(1+|\xi|),\qquad
 |L_\rho(b)|\le C_{A,r} b^{3/2}.
$$
The order-$k$ derivatives at $\xi=0$ of the uncorrected part there are bounded by $C_k b^k|\rho|^{-k}$, by homogeneity first for real positive $\rho$ and then by continuation. These estimates imply, for the real jet $J_N$ through order $N$ and its complexification, that
$$
 \mathcal G_N(\rho)=(Q_\rho,J_N Q_\rho),\qquad
 \mathcal G_N^0(\rho)=(Q_\rho^0,J_N Q_\rho^0)
$$
are holomorphic into $L^2(W^2\,d\xi)\oplus\mathbb C^{\binom{N+2}{2}}$ on $S$ and grow at most polynomially in $|w|$ on the shifted sector. One may use the scalar Cauchy formula under the integral and in the weighted norm by the displayed local domination. The same proof applies to the other weights in §1.


## 3. From the discrete graph to the whole uncorrected ray

Let $\ell$ be any continuous complex linear functional annihilating all $\mathcal G_N(\rho_j)$. For fixed $A>0$ and a sufficiently large integer $k$, the function
$$
 w\longmapsto (1+w)^{-k}\ell(\mathcal G_N(A+w^{1/\alpha}))
$$
is bounded and holomorphic on the right half-plane by §2. Its positive real zeros include $(\rho_j-A)^\alpha$ for all sufficiently large $j$. The necessary Blaschke condition for a nonzero bounded holomorphic function there is $\sum \Re w_j/(1+|w_j|^2)<\infty$, which follows by mapping to the disk and applying Jensen's formula. For this positive sequence the condition fails by (V1). The function vanishes identically. In particular $\ell(\mathcal G_N(\rho))=0$ on the entire positive ray by analytic continuation in $S$.

Now put $F(\rho)=\ell(\mathcal G_N^0(\rho))$. On positive radii it satisfies exactly
$$
                  F(\rho)+\int_0^1 L_\rho(b)F(\rho/b)\,db=0.
$$
Indeed (V3) holds in the graph norm and $Q^0_\rho(b\xi)=Q^0_{\rho/b}(\xi)$ including their jets in $\xi$. The function $F$ is bounded on the positive tail $\rho\ge1$, since $Q^0_\rho(\xi)=Q^0_1(\xi/\rho)$ is uniformly bounded there and the jets scale by nonpositive powers. On $\rho\ge R$ the integral of $|L_\rho|$ is bounded by $C_r R^{-2}$ for $R\ge1$ by its series. Taking the supremum of $|F|$ on this tail forces that supremum to be zero when $R$ is large. Analyticity in $S$ gives $F(\rho)=0$ at every positive radius, however small.

By separation this proves
$$
   \mathcal G_N^0(\rho)\in
    \overline{\operatorname{span}\{\mathcal G_N(\rho_j):j\ge1\}},
                  \qquad \rho>0, \tag{V4}
$$
in the graph norm, with real span for real $\rho$ by taking real parts. The graph component is essential to the conclusion about point evaluation. A weighted $L^2$ closure by itself identifies values only almost everywhere.


## 4. A nonzero limiting jet with vanishing norm

As $\rho\downarrow0$ the real functions $Q^0_1(\xi/\rho)$ tend to zero almost everywhere and are bounded by a constant. Hence $\|\rho^N Q^0_\rho\|_{\mathcal H}\to0$ by dominated convergence for every $N\ge0$. By homogeneity, the jet through order $N$ of this scaled function at zero tends to zero in all lower orders and to the fixed order-$N$ derivatives of $Q_1^0$ in the last order. This latter vector is nonzero. Indeed on the complex line $\xi=(z,iz)$ near the origin, using the bilinear extension of the squared norm and $h=a+i\gamma$, one gets
$$
 Q^0_1(z,iz)=\frac1{2\pi\sqrt2}
      \left[-(1-2hz)^{-3/2}+3az(1-2hz)^{-5/2}\right].
$$
The constant term is $-1/(2\pi\sqrt2)$. For $N\ge1$ the $z^N$ coefficient equals
$$
 \frac{(3/2)_N(2h)^N}{2\pi\sqrt2\,N!}
               \left(\frac{Na}{h}-1\right),
$$
which cannot vanish because $\gamma>0$. The complex directional derivative in (V2) is $N!$ times this coefficient. Its nonvanishing certifies a nonzero real component of the order-$N$ jet.

Taking the scaled limit in (V4) yields a sequence $\widetilde q_h\in\mathcal S$ approaching the zero function in the weighted norm while its jet tends to this prescribed vector. For $N>0$ let $E$ be the image of the lower jet map $J_{N-1}$ on $\mathcal S$. It is a finite-dimensional linear subspace. Choose a real basis of $E$ and fixed representatives in $\mathcal S$ to obtain a right inverse $R:E\to\mathcal S$ continuous into the weighted norm **and** through the order-$N$ jet, by finite dimensionality. Subtract $R J_{N-1}\widetilde q_h$. This subtraction tends to zero in both norms and enforces all lower vanishing exactly. The result proves (V2), with no subtraction needed at $N=0$.

Thus a divergent list in a single oblique direction destroys the original local Kelvin boundedness at the marked center of the inverted plane. On convergent lists the delayed interpolation argument of arbitrary.md addresses the opposite estimate after discarding sufficiently many initial indices. This contrast concerns a specified linear analytic interface, and does not imply any assertion about equality of far fields on the divergent side.
