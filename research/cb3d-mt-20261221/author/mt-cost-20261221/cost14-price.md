# Appendix to the Airy calculation. A sharp derivative cost at the comparison collar

This appendix concerns the linearized rows of **airy-collar**, at the fixed circular comparison (AR3a)–(AR5). It gives a necessary price for arbitrary row control. It puts no lower bound on the size of the special defects of a nonlinear construction.

## 1. Statement and normalization

Fix $N\ge1$ and use the exact Euler response with local wall datum
$-e^{i\theta}P(U)H(U,\theta)$ for $Y$, with $H$ real. Here $H$ is the displacement in the $A$ coordinate. The physical datum includes the conversion from $Y$. Use a cutoff identically one near the seam, supported in a slightly larger strip still inside (AR4). The rest of the datum $g$ can be arbitrary smooth complex data supported a fixed positive distance from the seam. One can also include finitely many fixed columns with smooth traces near the seam and coefficients $\zeta$. The domain outside the chart can be nonsymmetric. Keep the domain and columns fixed in this linear test.

Take $H$ smooth with zero transverse jets through $N+1$ on the seam. In the material version extend constantly in $A$ near the wall, or use a volume extension with the same vanishing jets as in (AR13). The material term $H T_A$ then has zero jets through $N+1$. This is a constraint on the allowed variations. We do not vary the contact jet or the reference field $T$ in this estimate.

Let $\mathscr J_N(n)$ be the column of Fourier coefficients at $n>1$ of the two real rows of (AR18) for the response, normalized by $h^j$, $h=1/n$, and put into the basis (AR8). Thus take
$$
 (h\partial_U)^a(1-h^2\partial_U^2)^l\partial_A
$$
at the seam on each of the two dephased real coordinates. This uses the sign in the paragraph defining the multiplier in (AR19), with the negative Euler datum. Call the two families $P_l^a,Q_l^a$ in real, imaginary order. Their minimum weights are $2l+1,2l+2$ respectively. Put $q=\lfloor N/2\rfloor$ and $d_N=q+1$. The bounds $0\le l\le q_a$ are
$$
  (q_0,q_1)=
   \begin{cases}(q,q-1),&N=2q,\\
                 (q,q),&N=2q+1 .
   \end{cases}                                                     \tag{AP1}
$$

For all sufficiently large $n$ there is a complex row vector $r_n$ with
$$
 c_N\le |(r_n)_{Q_q^0}|\le \|r_n\|\le C_N.
$$
There is a finite $K_N$ such that for integers $s\ge K_N$ and $0\le\beta<1$,
$$
 |r_n\mathscr J_N(n)|\le
 C_{N,s,\beta}\,n^{-s-\beta-d_N}
 \left(\|H\|_{C^{s,\beta}}+\|g\|_{L^1}+|\zeta|\right).              \tag{AP2}
$$
Use $C^s$ for $\beta=0$. One can equally use $\|B\|_{C^{s,\beta}}$ for the height term for the family (AR13). The estimate is for the exact outgoing map, with both signs of the input frequency allowed. We give the proof and the scope of its sharpness below.

## 2. A row of the scaled inverse

Write $L_n=\mathbf L_n$ for the **truncation** on the selected dual profiles in **airy-collar** through $J=4N+20$. Set
$$
  M(h)=\operatorname{diag}(h^{-w/3})\,L_n\,
                     \operatorname{diag}(h^{p/3}),
$$
using the row weights $w$ and the exponents $p$ of the selected columns, separately in the two parities. Its limit is the two invertible matrices from (AR2), with the factors of (AR10). Use the column $*=(a'=0,p_*=-q-1)$, and define
$$
 r_n=h^{d_N} e_*^t L_n^{-1},\qquad
 (r_n)_i=h^{d_N+(p_*-w_i)/3}(M(h)^{-1})_{*,i}.                     \tag{AP3}
$$
All displayed exponents are nonnegative. For $i=Q_q^0$ the exponent is zero. The limiting entry of the inverse there is nonzero by its cofactor. In block zero delete row $Q_q^0$ and column $-q-1$. The column $2q+1$ then has only the nonzero leading coefficient in row $P_q^0$. Expanding leaves (AR2) with parameter $q-1$, or the empty determinant for $q=0$. The other block is intact, including in the case of the two equal-size blocks for odd $N$. This proves the asserted two-sided bounds.

Consider a general input profile $\varphi$ with $t\varphi(t)$ zero through order $N+1$ at zero, at first of fixed compact support. A term in the reduced symbol of row $i$ has form
$$
    \mathrm{const}\ h^j (i\xi)^{a'}d^p,\qquad
              3j+p\ge w_i,\qquad p+a'\le 2l+a+1\le N+1.            \tag{AP4}
$$
The first bound is the weight count of (AR7)–(AR10). For the second, count both $d$ and $\xi$ with ordinary degree one and $dy$ with degree zero before taking the trace. Every insertion costs two degrees through $L_0^{-1}$ and gains at most one from a slow derivative term. A power $y^r$ lowers degree by $r$. The normal derivative gains one, and (AR8) gains at most $2l+a$. Reduction by $\xi^2=d^2-1$ cannot increase the degree.

Nonnegative even $p$ give local derivatives which vanish. By (AP4), all positive odd $p$ belong to the selected list for their own parity $a'$. Every unselected nonlocal term therefore has
$$
            p\le -q_{a'}-2\le -q-1=p_* .
$$
The last equality case in this inequality is possible for the smaller block at even $N$. For the selected moments of $t\varphi$, the truncated map is precisely $L_n$ applied to their vector, since the dual profiles kill all unselected moments through $J$. Thus $r_n$ on this part gives exactly $h^{d_N}$ times moment $*$. For an unselected term, (AP3) and (AP4) give the exponent bound
$$
       j+d_N+(p_*-w_i)/3\ge d_N+(p_*-p)/3\ge d_N .
$$
Consequently the truncation against $r_n$ is bounded by $C_N h^{d_N}$ times the sum of the absolute values of finitely many moments. This argument does not require any lower bound on the norm of an input in terms of its selected moments.

## 3. Locality and the two shifted modes

For this comparison use a bounded rotational tube in the actual fluid with a piece of its boundary equal to the chart wall over the full circumference. It can be made by rotating a smooth meridian domain with a flat bottom segment in $(U,A)$ coordinates and rounded ends beyond the local data. Keep the supports of those data and the seam strictly inside the common boundary patch. The tube is chosen thin enough to have first Dirichlet eigenvalue greater than one, by the one-dimensional Poincaré inequality in the thin direction, with bounded metric factors. Solve the tube Dirichlet problem there for the local physical datum and zero elsewhere.

After converting back to $Y$ in the observation chart, the difference between this response and the physical response to the local datum has every fixed smooth norm on a smaller seam neighborhood bounded by $C_l\|H\|_{C^0}$. Indeed cut off the tube solution inside the common chart, identically one near both seam and data, and zero near the artificial boundary. Its commutator is supported a fixed distance from the data and the seam. On that support the tube solution and its first derivatives are bounded by a constant times the $L^1$ norm of the data, by the smooth Poisson kernel off the boundary diagonal. The true outgoing zero-boundary inverse applied to this commutator has all the claimed local bounds by interior and boundary estimates. Equivalently the separated kernel bounds follow by taking the source normal derivative of the Dirichlet Green function, which is smooth up to the two separated boundary patches in both variables. The same separated kernel argument on the exterior applies directly to the far datum $g$. The incoming conjugate satisfies the conjugate estimates. Hence errors in the normalized rows, also after multiplication by $r_n$, are bounded for every fixed $L$ by
$$
 C_{N,L}n^{-L}(\|H\|_{C^0}+\|g\|_{L^1}+|\zeta|).                 \tag{AP5}
$$
This follows by integrating in $\theta$ by parts on the output. The constants need not be uniform as columns, separation distances, domains or $N$ change.

In the tube, the dephased complex response at $n$ uses only input $H_n$ at shifted mode $n+1$. Its conjugate at $n$ uses $\overline{H_{-n}}=H_n$ at mode $n-1$. The two real components use their half-sum and difference divided by $2i$ as in (AR10). No independence of the two conjugate coefficients has been introduced. All further mixing, including $n$ to $-n$ beyond this real-coordinate rule, is included in (AP5). This separation is needed even if only one positive-frequency output is tested.

## 4. Profiles whose rescaled support grows

Absorb the local cutoff into $H$. Write
$$
 \varphi_n(t)=\frac{P(t/n)}{t/n}H_n(t/n),\qquad
 b_n=\|\varphi_n\|_{C^{K_N}(\mathbb R)}.
$$
Use the smooth extension of the quotient. These profiles are supported in $|t|\le u_0 n$ with $u_0$ strictly less than the radius of the transverse chart cutoff of the parametrix. The datum after removing angle and sign is $h t\varphi_n(t)$, $t=U/h$. At zero, $t\varphi_n$ has all the vanishings in §2.

Each of the finitely many moments there is bounded by $C_N b_n$ uniformly in $n$ if $K_N$ is large enough. On $|t|\le 2$ use a fixed smooth cutoff and the Fourier decay from finitely many derivatives. On $|t|\ge1$ the inverse Fourier distributions of the symbols are smooth and rapidly decreasing, by taking sufficiently many derivatives in $\xi$ to get integrability, also after multiplication by any fixed power of $\xi$. This controls the integral against $t\varphi_n$ without a support loss.

For the parametrix remainder of (AR12), a loss of $n^2$ suffices. In fact
$$
  |\widehat{t\varphi_n}(\xi)|\le C_{K_N}n^2 b_n
                                      (1+|\xi|)^{-K_N}
$$
by direct differentiation and integration. Choose $K_N$ to dominate all polynomial degrees needed for the finite residual calculation through $l=N+2$ derivatives, in addition to the moment requirement. On the cutoff transitions with $A$ separated from zero the argument of (AR12) is unchanged with this loss. On transitions in $U$ near $A=0$, take the inverse kernel of each amplitude first, with phase $\xi(nU-t)$. The gap gives $|nU-t|\ge c n$. For each amplitude after removing the explicit powers of $h$, $r$ derivatives in $\xi$ are bounded by $C_r(1+|\xi|)^{D-r}$ with a fixed finite $D$, uniformly in $y\ge0$. Indeed differentiating $e^{-dy}$ and the polynomials in $dy$ has this property after absorbing powers of $dy$ into the exponential. The same holds for finitely many scaled spatial derivatives. Hence the kernels away from zero decay to arbitrary power by the preceding integrability argument. Integrate against $|t\varphi_n|$ at cost $C n^2 b_n$. This avoids differentiating a growing-support Fourier transform on these transitions.

The tube inverse with zero data consequently gives an error bounded in $C^{N+1}$ by $C_N h^{J-N-4}b_n$, using the relaxed bound after (AR12). This is $O_N(h^{d_N+1}b_n)$, also in the normalized rows. With (AP5) this proves
$$
 |r_n\mathscr J_N(n)|\le C_N h^{d_N} b_n+
 C_{N,L}n^{-L}(\|H\|_{C^0}+\|g\|_{L^1}+|\zeta|).                  \tag{AP6}
$$
For $j\le K_N\le s$ the $j$th derivative in $t$ costs $n^{-j}$, and a coefficient at frequency $n$ of the resulting wall derivatives is bounded by $C n^{-(s-j)-\beta}\|H\|_{C^{s,\beta}}$. This follows by angular integration by parts and, for $\beta>0$, differencing by $\pi/n$. Hence $b_n\le C n^{-s-\beta}\|H\|_{C^{s,\beta}}$. Choose $L>s+\beta+d_N$ to obtain (AP2). For (AR13) directly use $\varphi_n=\sum_i B_{i,n}\varphi_i$ in (AP6) and the sup norm bound on $H$ from (AR14). In this fixed-profile case one does not need $s\ge K_N$ when using the coefficient norm, provided the displacement and its jets are defined as in (AR13).

## 5. Consequences and limitations

Prescribe at $n$ the target $n^{-s-\beta}e_{Q_q^0}$ in normalized coordinates and its conjugate at $-n$. For arbitrarily large $n$ its unnormalized components have uniformly bounded $C^{s-j,\beta}$ norms for $s\ge\max(K_N,N)$. Any realization, even with all other output frequencies left free, costs at least $c_{N,s,\beta}n^{d_N}$ in the norm on the right of (AP2). On increasing the regularity of the target by $l$ derivatives the same test divided by $n^l$ gives the lower cost $c_{N,s,\beta}n^{d_N-l}$. Thus no derivative loss bounded independently of $N$ can work for right inverses on arbitrary rows in these scales. The exponent is sharp for the diagonal calculation by (AR11). On the dual profile $*$ with unit positive Fourier coefficient and its real partner, the tested exact response is $h^{d_N}+O_N(h^{d_N+1})$ by §§2–4, with the sign convention of §1.

In (AP5) the rapidly decreasing estimate is for bounded far inputs in the indicated norms, or after increasing $L$ for polynomially growing inputs of fixed exponent. It cannot discard a family of arbitrarily expensive new columns or a shrinking separation without further estimates. The conclusion concerns a fixed linear comparison and arbitrary normalized targets. It does not obstruct special correlated defects, unbounded derivative losses in a smooth topology, a change of the contact jet, or a nonlinear construction by another mechanism. In particular it does not decide infinite-order matching for the actual single plane wave.
