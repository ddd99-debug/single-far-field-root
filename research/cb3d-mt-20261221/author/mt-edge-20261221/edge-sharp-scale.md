# A physical lower bound outside the correction scale

The estimates below apply to the finite geometry in **sharp-close.md** and its variation in **../mt-cost-20261221/cost9-start.md**, **cost9-ring.md**, **cost9-close.md**. In particular the variation with no open planar patch on the exposed side is included. The argument does not use a fixed nonzero endpoint, arc, independent wall check, pressure at a different point of the seam, or a spectral discrepancy. It identifies an obstruction for this calibration scheme, not one for arbitrary mirror pairs.

## 1. Which cubic is present

Use physical displacement coordinates centered at $P$,
$$
  a=(z-b-x)/\sqrt2,\quad u=(z-b+x)/\sqrt2,\quad s=y,\qquad M(a,u,s)=(u,a,s).
$$
The model has $k=1$ and the sole incident wave $e^{iz}$. Use $\rho>0$ for a physical distance and $X$ for a scaled displacement at scale $\delta$. Set
$$
  e_\lambda=(\cos\lambda/\sqrt2,\cos\lambda/\sqrt2,\sin\lambda)
     \quad\text{in the }(a,u,s)\text{ frame},\qquad
  0\le\lambda\le\pi/12 .
$$
The direction label $\lambda$ here is unrelated to the logarithmic weight. Write
$$
   A_2=au,\qquad
   A_{3,c}=-a^3+3au^2+c(as^2-a^3/3),\qquad
   \Omega=a\partial_u-u\partial_a,\qquad
   D_3=\Omega(\Omega^2+1)(\Omega^2+4).
$$
For the original reference in **sharp-close.md** use $c=0$; for the revised one use the fixed small $c>0$ of (A1) of **cost9-start.md**. The selected reference family has real pressure through order two equal to $u+3u^2+c s^2$ on the flat chart, with zero value of the real total there. Consequently its real total $F^0$ has
$$
                     F^0(P+X)=A_2(X)+A_{3,c}(X)+O(|X|^4) .       \tag{S20}
$$
Indeed the leading terms are harmonic by the Helmholtz equation, and the stated normal data and plane trace give exactly these two harmonics. This Taylor estimate is uniform for the fixed finite family, with the ordinary differentiated estimates by smoothness and compactness.

At the indicated mirror directions the two diagnostics of this cubic are
$$
 \begin{split}
  \partial_x A_{3,c}(\rho e_\lambda)
      &=C_1(\lambda)\rho^2,\qquad
 C_1(\lambda)=\frac{(3+c/2)\cos^2\lambda-c\sin^2\lambda}{\sqrt2},\\
  D_3(A_{3,c}-A_{3,c}\circ M)(\rho e_\lambda)
      &=C_3(\lambda)\rho^3,\qquad
 C_3(\lambda)=120\sqrt2(1+c/12)\cos^3\lambda .                    \tag{S21}
 \end{split}
$$
Both coefficients are bounded below by positive constants. For the first computation use $\partial_x=(\partial_u-\partial_a)/\sqrt2$. For the second put $(a,u)=R(\cos\phi,\sin\phi)$. The order-three azimuthal part is $-(1+c/12)R^3\cos(3\phi)$, and its reflected value is $(1+c/12)R^3\sin(3\phi)$. The remaining azimuthal mode has order one. $D_3$ kills it and acts on order three as $40\partial_\phi$. Evaluation at $\phi=\pi/4$ gives (S21). The quadratic term is symmetric.

## 2. Uniform physical interval

For either construction fix the receiver, the finite parameter neighborhood, the large auxiliary length $L$, and the inner dimensionless radius $r$. Let $\delta$ decrease subject to their estimates. Let $F_\delta$ be the real component of the actual physical scattering solution at the final return. For some fixed $C_r<\infty,\rho_0>0,c_0>0$ and all sufficiently small $\delta$, one has at every prescribed direction in the **whole** interval
$$
 \begin{split}
      C_r\delta\le\rho\le\rho_0,\qquad
      \partial_x F_\delta(P+\rho e_\lambda)&\ge c_0\rho^2,\\
      D_3(F_\delta-F_\delta\circ M)(P+\rho e_\lambda)&\ge c_0\rho^3 .
                                                                    \tag{S22}
 \end{split}
$$
The action of $M$ on physical points in this formula is its affine action about $P$. Here $\rho_0$ may depend on the entire finite chart, in particular on the finite prefix, and need not contain any of its points. In contrast, $C_r$ is independent of sufficiently small $\delta$ after these choices. The comparison is always on the actual visible cone. A fixed smaller cone about each of these directions is clear by transversality and the uniform small slopes. No value of the physical field inside the material is used for (S22).

We give the estimates from the stated return equations to clarify the roles of the far rings and tail. In a fixed physical upper half-ball write the continued real field as
$$
       F^0(P+X)+B_{\rm err}(X)+\mathscr P_1 G_\delta(X)
                                    +T_{\rm tail}(X),             \tag{S23}
$$
where $\mathscr P_1$ is the exact real half-space Poisson operator (E20) at frequency one. On the common cone this is the actual field at the return. The central reference trace is
$$
             G_\delta(Y)=\delta^2 g(Y/\delta),\qquad
      \operatorname{supp}G_\delta\subset\{|Y|\le C_L\delta\},
      \qquad \|G_\delta\|_{L^1}\le C_r\delta^5 .                   \tag{S24}
$$
Indeed $g=O_r(\delta)$ on the fixed support by (E23)–(E24),(H27)–(H28), or in the revision by (C2),(C4)–(C6) and the resulting $\|y\|=O_r(\delta)$. The area scales by $\delta^2$. The carrier $B_{\rm err}$ is physical, odd across the reference plane, with
$$
           \|B_{\rm err}\|_{C^5}\le C_r\delta^{13/4}
$$
in a smaller fixed ball. For the original return, (R23) gives a physical $L^2$ bound $C_r\delta^{7/2}$ on the difference from $F^0$ and (R24) gives $C_r\delta^{9/2}$ for the Poisson term. Their difference has zero plane trace and solves the homogeneous equation there. Odd extension and interior estimates yield even the bound $C_r\delta^{7/2}$ for this carrier. In the revision, decompose (C3) as in (C4). The real source inverse on the distant support has $H^1$ size $O(\delta^{13/4})$ and zero trace on the reference plane. The far-ring input has size $O(\delta^{100})$ in the fixed trace norms needed here and is separated from the plane chart, where its solution also has zero trace. The central trace lift has $H^1$ size $O_r(\delta^{7/2})$ by its height $O_r(\delta^3)$, first derivatives $O_r(\delta^2)$ and volume $O(\delta^3)$. After subtracting the Poisson term its returned solution likewise has zero plane trace. The fixed uniform inverses and odd extension as above give the displayed bound. All of these estimates take place inside the distant source-free region. The remaining term is $T_{\rm tail}=0$ in the original version and $\Re P_A g_e$ in the revised one. Its physical $C^5$ norm near this half-ball is $O_r(\delta^{80})$ or smaller by $\|g_e\|_{C^j}\le C_j\delta^{100-j}$ and the fixed-order boundary estimates (using through order ten suffices). Thus no assumption is needed that $g_e$ vanishes throughout the plane chart.

For clarity, at a point $\rho e_\lambda$ the kernel of $\mathscr P_1$ is
$$
   K(X,Y)=\frac{a(\cos l+l\sin l)}{2\pi l^3},\qquad
   l^2=a^2+(u-Y_1)^2+(s-Y_2)^2 .
$$
Here $l\ge c_1(\rho+|Y|)$ uniformly, by the positive $a$ component and the triangle inequality. On the fixed bounded region its derivatives of order $j\le5$ cost at most $C_j(\rho+|Y|)^{-2-j}$. Each term of $D_3$ consists of derivatives of order $j$ with homogeneous coefficients of the same degree $j$, $1\le j\le5$. Thus at these mirror points, using also the reflected derivatives,
$$
     |\partial_x\mathscr P_1 G_\delta|\le C_r\delta^5/\rho^3,
     \qquad
     |D_3((\mathscr P_1G_\delta)-(\mathscr P_1G_\delta)\circ M)|
                            \le C_r\delta^5/\rho^2 .
$$
Taylor's theorem and the carrier and tail bounds now give both limits with explicit errors
$$
 \begin{split}
  \rho^{-2}\partial_x F_\delta(P+\rho e_\lambda)
      &=C_1(\lambda)+O_r(\rho+\delta^{13/4}\rho^{-2}
                                        +(\delta/\rho)^5),\\
  \rho^{-3}D_3(F_\delta-F_\delta\circ M)(P+\rho e_\lambda)
      &=C_3(\lambda)+O_r(\rho+\delta^{13/4}\rho^{-2}
                                        +(\delta/\rho)^5).
                                                                  \tag{S25}
 \end{split}
$$
In the second estimate one power of $\rho$ is available on the carrier since every angular term contains such a factor. For the Taylor remainder in (S20), derivatives through order four are bounded by the usual powers and the fifth derivative is bounded before multiplication by $\rho^5$. Choosing the upper endpoint small, the lower multiplier large, and finally $\delta$ small gives (S22). In particular on every intermediate scale $\rho\to0,\ \delta/\rho\to0$ the normalized readings tend to the two prescribed cubic coefficients, uniformly in the directions.

## 3. The actual inner limit

For fixed logarithmic weight above the endpoint, fixed $r,L$ and any sequence of the returned solutions with $\delta\downarrow0$, one can take a subsequence such that
$$
 \frac{\delta^{-2} F_\delta(P+\delta X)-A_2(X)}{\delta}
           \longrightarrow A_{3,c}(X)+\mathscr P_0 G(X)             \tag{S26}
$$
in every fixed interior derivative on compact subsets of $a>0$. For the compact sets the fields refer to the physical exterior once $\delta$ is small, as the scaled wall tends to the plane. In this formula $\mathscr P_0$ denotes the ordinary harmonic Poisson integral. The limit trace is
$$
     G(u,s)=\psi(u)\{-\chi(s)u^3+u^4 b_1(s)\}
                     +\theta(u,s)V^{(0)}_{\bar x}(0,u,s),          \tag{S27}
$$
where $b_1$ is a subsequential limit of $b(s)/\delta$ in (E24) and $V^{(0)}_{\bar x}$ is (H20) with cosine replaced by one and input $\bar x$, a weak subsequential limit of $x/\delta$. The symbol $\bar x$ here denotes a real Hilbert vector.

Indeed the fixed Hilbert bounds in (H27) or (C2) give weak subsequential compactness. For a fixed $r$, the differentiated kernel estimates of (H21) and Cauchy–Schwarz show that $\delta^{-1}V_x$ converges with every fixed number of derivatives on compact subsets of the closed upper half-space: the kernels converge strongly for each evaluation and the next derivatives are uniformly bounded. The bounds on $y$ or (E23) make $w\to0$ and $b/\delta$ precompact in $C^1$ on its fixed support by one-dimensional Sobolev embedding. This proves convergence of $g/\delta$ to (S27), in particular in $L^1$ on the fixed support. Scaling the kernel gives $\delta^{-2}(\mathscr P_1 G_\delta)(\delta X)=\mathscr P_\delta g(X)$. Its further quotient by $\delta$ therefore converges to the asserted harmonic integral on all fixed upper compact sets. The carrier and tail in (S23) are $o(\delta^3)$ there with each fixed scaled derivative by the same estimates, or by interior estimates on fixed scaled balls for their homogeneous equations. Equation (S20) supplies the other terms. This proves (S26). It does not require uniqueness of the subsequential functions $b_1,\bar x$.

No limit in (S26) can be symmetric under $M$ on a nonempty open subset of the positive quadrant. Analyticity of both terms in the upper half-space would give symmetry throughout $a,u>0$. Along the positive bisector the Poisson correction is $O(|X|^{-2})$ and its first derivatives are $O(|X|^{-3})$ because of bounded support and finite mass. This contradicts (S21). Thus even at the inner scale the entire rescaled obstruction is nonzero, although no specific inner endpoint is asserted nonzero.

## 4. What must be spent in a modified scheme

For a different central input $G$ supported in a fixed physical disk, the same estimates give the following necessary costs at a radius $\rho$ if the other terms of (S23) retain a fixed positive fraction of the normalized coefficients (S21). To cancel the first reading at this point one needs
$$
                \int\frac{|G(Y)|}{(\rho+|Y|)^3}\,dY\ge c_2\rho^2 .
                                                                    \tag{S28}
$$
To cancel the second one needs
$$
                \int\frac{|G(Y)|}{(\rho+|Y|)^5}\,dY\ge c_2 .       \tag{S29}
$$
For the stronger kernel estimate in (S29), if $|Y|\le4\rho$ the derivative bounds already give $C\rho^3/(\rho+|Y|)^5$. Otherwise subtract the Taylor polynomial in $X$ at zero through degree two from $K(X,Y)$. It has no modes of order three or above and is killed by $D_3$. On the segment from zero to the observation point the denominator stays comparable to $|Y|$, so Taylor's theorem through the first three derivative orders, and direct kernel bounds for the higher ones, give the same estimate. Reflection changes no bound. Thus (S28)–(S29) are necessary tests on **whole** inputs; the second also applies after arbitrary modifications of terms in the kernel of $D_3$.

Either test requires $\|G\|_{L^1}\ge c_2\rho^5$. For support of radius $R$ and $|G|\le B R^3$, this forces $R\ge c B^{-1/5}\rho$. Equivalently, if the support stays in radius $R$ while $\rho/R\to\infty$, the required supremum is at least $c\rho^5/R^2$. If $G$ is the trace on the old plane of a continued real solution with a zero graph of height $h$, and its first vertical derivative on the intervening segments is bounded by $B_1 R$ over that support, then the fundamental theorem of calculus gives $\|h\|_\infty\ge c\rho^5/(B_1 R^3)$. The derivative bound in this last conversion is an additional hypothesis, not a consequence of a desired small displacement. In the setups of §§1–2 one can choose $\rho$ fixed small independently of $\delta$. These costs then preclude all bounded-amplitude $O(\delta)$-radius controls of the indicated cubic size, regardless of sign. To evade this test one must lose the size or support control, or change the other terms which supplied the nonzero cubic at the tested scale.

There is also an intrinsic estimate with no reference plane required for the returning field. Suppose a baseline real solution $F^0$ obeys (S20) through the displayed order on common interior cones, and the new real solution $F$ and the baseline both solve the physical Helmholtz equation on a ball of radius $c_3\rho$ about $P+\rho e_\lambda$. Write
$$
              \varepsilon=\|\nabla(F-F^0)\|_{L^2(\text{ball})}.
$$
Scaling this ball, the interior estimates for each Cartesian derivative of $F-F^0$ give
$$
 |D^j(F-F^0)(P+\rho e_\lambda)|
                 \le C_j\rho^{1-j-3/2}\varepsilon,\qquad 1\le j\le5 .
$$
They follow also by harmonic lifting, with the scaled wave number bounded. The same bound holds for the reflected derivatives at the center, which is fixed by $M$. Thus the change of either normalized expression in (S25) is bounded by $C\varepsilon\rho^{-7/2}$. In particular to reach a true mirror equality on this common cone requires $\varepsilon\ge c_4\rho^{7/2}$. For a uniform bound $O(\delta^{7/2})$ on the gradient change, the obstruction still starts at a sufficiently large multiple of $\delta$. This comparison permits changing a nonplanar reference and uses no assumption on an angular projection.

## 5. Consequence for the complete critical high rows

For this final application assume the analytic input $E$ and compact correction $V_x$ of (H20) and (H23), so that on the local upper chart
$$
                  E(X)=\delta^{-2}F_\delta(P+\delta X)-V_x(X)
$$
using the continued real field in (S23). The actual $E$ is analytic in a ball larger than the radius $r$ of the test sources in (L2) of **edge-sharp-escape.md**. Alternatively impose this ball hypothesis explicitly for any proposed realization. Assume $V_x$ has the estimates (H21) and the bounds (H27) or (C2), in particular $\|x\|\le C_r\delta$. No hypothesis about the low angular modes of $E$ is necessary in this section.

If (L4) holds with $\lambda\le1$ in the weight, $m=3$ and $N=2$, then (L8) gives $D_3(E-E\circ M)=0$ on the ball. Indeed no degree at most two contributes in this gap, so the auxiliary $U_*$ is zero. Continue this identity along the positive bisector in the common local upper chart. The field $V_x$ is analytic there, as is the continued $F_\delta$. At $|X|=T>2r$ on that ray, direct kernel bounds in (H20) give
$$
          |D_3(V_x-V_x\circ M)(X)|\le C_r\,\delta/T
                            \qquad(\delta T\le\rho_0).
$$
For example each differentiated kernel of order $j$ costs $C_j r/(R T^{1+j})$ there since $\delta T$ is bounded and the sources are of radius $\le r$. The angular coefficients pay $T^j$ and Cauchy–Schwarz pays the integral. But (S22) gives the lower bound $c_0\delta T^3$ for the same derivative of the scaled physical difference. Choosing $T$ large fixed and then $\delta$ sufficiently small contradicts the continued identity. This excludes **any** representative norm for the full high tail with the stated source radius, even if its coefficient is not required to be small. The small bound on $x$ here concerns the subtraction already present in the actual input, not the putative representing vector.

In particular, merely tuning the axis traces in (E24) more generally while retaining the physical support, mass and error orders does not remove the obstruction. This estimate treats the amplitude scales of a particular family of real fields, with any actual aperture checks omitted. It neither proves that every wall satisfying the critical Taylor remainder has a representation (L4) nor fixes the cubic for a general unknown wall. The first inequality of (S22) and the energy test are physical obstructions independent of the representation or of the weight.
