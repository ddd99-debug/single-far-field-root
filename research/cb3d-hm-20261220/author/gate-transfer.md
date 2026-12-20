# A budget on the complete real velocity load, with no separate outer bound

This proves (G4) in gate.md. We give the loss scales. No finite angular-order assertion about the incident, scattered or shape-derivative data is made. A finite multipole emerges only after propagation, rescaling the norms and passage to a limit.

Fix $\gamma>0$. Assume a sequence contradicting (G4) under (G2). Put $W=U+V_h$, $D'=W-W\circ M$ in the common exterior. This difference is outgoing. By (P4) we have polynomial bounds through every fixed number of derivatives on fluid sets with distance from the true wall bounded below by any fixed power of $a$. The powers in estimates can change with derivative order and distance exponent, but are independent of the sequence. The real observation phase may vary.

## 1. Recovery of the complex difference on a free annulus

For any $0<\beta<\gamma$, on a suitable fixed large spherical annulus in free space the complex difference, through one derivative, is eventually at most
$$
                       \exp[-\exp(a^{-\beta})].                   \tag{G6}
$$
We spell this out because a real projection on a finite sphere alone has no such direct coercivity.

In the real test put $v=\Re(\eta D')$. On a fixed planar disk it has zero value and the derivative has $L^2$ norm at most twice the assumed small error. The derivative has polynomial sup and Lipschitz bounds in a larger neighborhood of a smaller disk by (P4). Thus its sup on a smaller disk is at most a fixed positive power of that error times a polynomial, by the elementary cone bound around a maximum. Analytic interior estimates give holomorphic extension of this real derivative to a fixed complex polydisk with a polynomial bound. One can use the harmonic extension $e^t v(X)$ and the ball Poisson kernel on a fixed interior ball to obtain this. Smallness on the real disk passes with fixed power to a smaller complex polydisk: in each variable separately apply the two constants principle on a half disk with real diameter, on half the radius, using the positive minimum of the harmonic measure of the diameter there. With this bound the zero-value Cauchy expansion
$$
              v(x,u)=\sum_{j\ge0}\frac{x^{2j+1}}{(2j+1)!}
                    (-1-\Delta_u)^j v_x(0,u)
$$
is small with a fixed power in a fixed ordinary ball by Cauchy estimates.

Pass from this ball to a full free annulus by fixed chains inside the limiting common exterior. The local estimate used here and subsequently is the supremum three-ball inequality with fixed radius ratios and a fixed exponent $0<\vartheta<1$ up to a uniform multiplicative constant, on balls of bounded radius. For clarity, lift harmonically as above, use the log convexity of normalized squared ball integrals in the log radius by harmonic expansion, then the interior mean bound on a slightly smaller ball. This proves the estimate for sup norms on the three-dimensional balls. One can take successive centers within a small fraction of the current radius and radii comparable by a factor two, keeping a fixed large enlargement in the fluid. For $n$ links with uniform bound $B$ the result is $C B(\mathrm{error}/B)^{\vartheta^n}$ after increasing $C$, by summing a geometric series in the logarithms. Interior estimates cost fixed powers of the inverse radius for derivatives. The path from the initial patch can first stay on the plane away from zero and then enter the selected large annulus. A fixed number of chains covers it.

Use real orthonormal spherical harmonics for $D'$, with exterior coefficients $c_{lj}h_l^{(1)}(r)$. At a middle sphere of fixed radius $r_0$ the real projected value and radial derivative give a two-by-two system for the real and imaginary parts of $\eta c_{lj}$. Its determinant in absolute value is $r_0^{-2}$ by the Wronskian of $j_l,y_l$. Each entry and each radial solution on the fixed annulus are bounded by $\exp[C(l+1)\log(l+2)]$ by the finite Hankel formula. Thus through degree $L$ the complex sup at the sphere costs $\exp[C(L+1)\log(L+2)]$ times the propagated real error, including the polynomial sum by the addition theorem. In the far-field test we can instead estimate $c_{lj}$ directly from the measured complex difference, since the far radial factor is a fixed nonzero modulus.

For the remaining degrees take the polynomial a priori bound at a smaller fixed free sphere. Uniformly for radii near $r_0$ the ratio of the outgoing radial solutions to their values at that smaller radius is $O(e^{-cl})$ by the fixed-argument large-order estimate. The entire tail thus costs at most $C a^{-C}e^{-c'L}$ there. The same reasoning gives the low estimate throughout a smaller annulus. Take $L=\lceil\exp(a^{-\beta'})\rceil$ with $\beta<\beta'<\gamma$. Both losses allow (G6), also on using the interior derivative estimate again. The truncation has only balanced the two estimates, without discarding either contribution.

## 2. A continuation down to a shrinking planar collar

Fix $0<\alpha<\min(1/4,\beta/3)$ and let $d_a=a^\alpha$. On $x=0$, $d_a\le|u|\le r_0$ we obtain
$$
                       |W_x(0,u)|=o(a^n) \quad\text{for every fixed } n .
 \tag{G7}
$$
Indeed the distance from this part of the plane to both bodies is at least $c d_a^2$. For small $r=|u|$ use the graph (G5): the true lower outer height at comparable radii is at least $c r^2$ and the material is above it. At substantially smaller or larger lateral radii use the lateral distance. Outside this neighborhood use the positive clearance for the two limiting tangent spheres away from zero and compactness. Hence radial chains on the plane cost at most $C d_a^{-2}$ links, with uniform polynomial a priori bound from (P4) in the enlarged balls. The negative logarithm in (G6) is at least $\exp(a^{-\beta})$, and after this propagation it still dominates every power of $1/a$. This proves (G7) since $D'_x=2W_x$ there. At a fixed positive distance from zero, we will also use the following version on the own outer wall. In any fixed compact chart off zero with the mirror point free, $D'$ is negligible to every power inside the exterior collar at normal distances from $a$ up to a sufficiently small fixed value. Use a fixed chain to the collar in the limiting common exterior, then geometric normal chains of length $O(1+|\log a|)$ down to distance $a$. The fixed chart Jacobians and radii are uniform by (G5) and its smooth convergence there.

## 3. Reconstructing the comparison field from the actual negative side

Inside $B_{r_0}$ reflect $W$ from $x<0$ evenly, cutting the result to zero by a radial multiplier zero for $|X|<d_a$, one for $|X|>2d_a$. This uses only true negative-side values outside $B_{d_a}$, where there is no negative material. Outside $B_{r_0}$ use $W$. The resulting piecewise solution has incident $p$. Its distributional source for $-\Delta-1$ consists of three parts.

1. On the large sphere the trace and normal derivative jumps on its positive part are negligible to every power by (G6), and zero on its negative part. These give the usual single and double layers.
2. The included plane has only a single layer, of density up to sign twice the cutoff times $W_x$, negligible by (G7). There is no line source at the meeting circle, as is seen by Green testing each Lipschitz region separately.
3. The differentiated cutoff in the two open halves gives volume terms in $d_a\le |X|\le2d_a$, of polynomial $L^1$ cost by (P4) and the same distance estimate. For off-plane negative points in this shell either the lateral distance is at least $d_a/2$ and the plane clearance argument applies, or $-x$ is comparable to $d_a$.

The piecewise field is the plane plus the outgoing convolution of this compact source, by free outgoing uniqueness. Thus on compact subsets inside $B_{r_0}$ with strictly negative $x$, the first two contributions are negligible in all fixed smooth norms. Taylor-expand the last convolution in the **source position** to an order $J$ with $\alpha(J+1)$ larger than its fixed polynomial loss exponent. The remaining error is $o(1)$ through all fixed derivatives on each such compact. We have proved there
$$
                         W=p+v_a+o(1),                          \tag{G8}
$$
where $v_a$ is a finite point multipole at the origin of order bounded by $J$. The same $v_a$ works on all these sets. In particular (G8) is valid on the reflected images of every remote patch of the true outer disk and a neighborhood of that image. No trace of the physical solution inside the aperture has been replaced by the even extension.

Use independent outgoing spherical coefficients for $v_a$, avoiding any kernel of a Cartesian derivative representation. Divide by $L_a$ equal to the maximum of 1 and their vector norm and extract limits. On the indicated compact sets $W/L_a$ converges smoothly to a **nonzero** $Y=\lambda p+v$ of the form in ball-law.md. Indeed if the limit of $1/L_a$ is zero the coefficient vector has norm one, otherwise the nonzero incident term cannot be canceled. For the wall test below use $Y\circ M$, which has the same form since $p\circ M=p$.

## 4. Testing (10) without a positive trace bound

On a compact outer patch away from zero, let $\varphi_a$ be smooth tests supported on that patch with uniform bounds through all fixed orders after identification by the charts. We claim
$$
                         \int D'\varphi_a\,dS=o(1).             \tag{G9}
$$
Extend the tests to smooth functions $b_a$ in a fixed exterior collar with zero boundary values and the prescribed normal derivative. Arrange $(\Delta+1)b_a$ to vanish to order $N$ at the wall by solving for the successive normal Taylor coefficients with the smooth equation, through order $N+1$, and multiplying by a fixed collar cutoff. This recursion is triangular by the unit principal normal coefficient. It preserves support in a fixed compact tangential chart, and gives uniform smooth bounds for any fixed $N$.

The trace pairing equals up to sign the integral of $D'(\Delta+1)b_a$ by Green. Split this integral with a smooth normal cutoff into the layer of width at most $2a$ and the region at distance at least $a$. The latter integral is negligible by §2. For the former use (P4) on $W$ and the interior polynomial bound on $W\circ M$. The norm through $s+2$ derivatives of the layer test is at most $C_N a^{N-s-2}$ by the imposed vanishing, including derivatives of the splitting cutoff. Take $N$ larger than the fixed polynomial exponent plus $s+3$. This proves (G9). In particular no positive-order control on the actual trace has been assumed.

For each real compact smooth test on the limiting patch take its transport times $q_A$ or $\bar q_A$ in (G9), using the true pressure compactness of gate-tail.md §1. The trace of $W$ is exactly $-h q_A$, with **real** $h$. Thus after division by $L_a\ge1$, the trace comparison gives
$$
           \Im\big(\overline{Y(MX)}q(X)\big)=0
                      \quad (X\in\partial D\setminus\{0\}).
$$
First this is distributional on the patches by (G8)–(G9), then pointwise by smoothness. The subtracted law uses the two components of the actual field at each point, rather than treating them as independently adjustable. Ball-law.md now contradicts nonzero $Y$. This proves (G4).
