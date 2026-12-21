# One-point cost of an actual pressure match at all orders

## OP1. A terminal series for the signed wall

Use the physical model and notation of PD1 with one fixed room $Q$ and its two real modes $v_l$. The open interface $\Sigma$ is analytic and connected. In the reflected coordinates
$$
    u=(\rho-b-x)/\sqrt2,\qquad a=(\rho-b+x)/\sqrt2,\qquad
    y=b(\theta-\theta_0)
$$
use the **same** signed wall graph $H$ for $a=H(u,y)$ on the interface and $u=H(a,y)$ on the physical wall of $A$. It is smooth through zero, $H(0,y)=H_u(0,y)=0$. Require the positive extension of (PD.1) near this arc. Precisely, use fixed $D,c,d>0$ with $H(z,y)$ holomorphic for
$$
 \Re z>D|z|^2,\quad |z|+|\Re y|<d,\quad
      |\Im y|<c\Re z,\qquad |H(z,y)|\le C|z|^2 .               \tag{OP.1}
$$
The negative side is used on real arguments only. Assume the four Dirichlet fields from PD1 are smooth up to their respective closed quadrants near the point. Assume both discrepancies $f_l$ have **all mixed derivatives zero at the point**. These are the true exterior and chamber conditions.

Let $\mathcal X$ consist of the signed real arguments $|z|+|y|<d$ and, with **real** $y$, the region in (OP.1), omitting the origin in both sets. Use constants of (OP.1) with fixed margins inside a slightly larger such region. For $h=\partial_z^i\partial_y^j H$, $0\le i+j\le2$, use the real Taylor polynomial $T_{m-1}h$ of total degree at most $m-1$ at that one point. Put
$$
 B_N=\max\left\{2,\max_{h,\ 1\le m\le N}
       \left(\sup_{\mathcal X}
       \frac{|h(z,y)-T_{m-1}h(z,y)|}
       {(|z|+|y|)^m m!\,\log^m(e+m)}\right)^{1/m}\right\}.       \tag{OP.2}
$$
A value $+\infty$ is allowed. The hypothesis on the actual Taylor bounds below is additional to (OP.1).

**Theorem OP.** If
$$
                     \sum_{j\ge1}\frac1{j B_{2^j}}=\infty,        \tag{OP.3}
$$
then both pressure identities hold on $\Sigma$ and the two legal materials give a counterexample to complete CB. In particular a nonmatching member meeting the other hypotheses and all-order identities must have a convergent series. Where all terms are finite, $B_N/\log\log(e^e+N)\to\infty$ in this latter case.

This is conditional. The exponential scale tested by it is determined by the **radius**, not the radius squared. For example uniform remainders through degree $m-1$ bounded by $C^{m+1}m!\log^m(e+m)$ times the $m$th power of distance in (OP.2) suffice. Unlike a condition in one real tangent disk, we charge the complex positive graph too. No uniform high derivative bounds of factorial type are imposed on the fields.

The quantitative point is as follows. Set $A_N=B_N\log(e+N)$. On a fixed tangent disk the continued derivatives of the discrepancies of each fixed arclength order grow at most polynomially in $1/|z|$. After removing this polynomial by a fixed power of $z$, they are $O_l(\exp(-c_l N))$ on boundary arcs of length comparable to $1/(N A_N)$ of an interior tangent disk. The estimates are for one geometry, one plane and fixed modes.

## OP2. An estimate in the full spatial cone

Use quadrant charts $(X,Y,y)$ as in PD2 with arclength instead of angle,
$$
 u=X+H(\sigma Y,y),\qquad a=\sigma Y+H(X,y),
           \qquad \sigma=+1,-1 .
$$
The frames at the origin are orthonormal, and both near sides are Dirichlet. Write $r=|(X,Y,y)|$ and
$$
  \mathcal C=\{X,Y>0\},\qquad \|F\|_*^2=\int_{\mathcal C}|F|^2
                                      r^{-3}\,dX\,dY\,dy .
$$
This integrates against $d\log r$ and spherical area. For $n\ge1$, $p=n-1/2$ and $R$ vanishing on the two planes put
$$
 \mathcal E_n(R)=
 \|r^{-p}n^2 R\|_*+\|r^{-p}nr\nabla R\|_*+
                              \|r^{-p}r^2\nabla^2 R\|_* .
$$
Then
$$
        \mathcal E_n(R)\le C n\,\|r^{-p} r^2\Delta R\|_* .       \tag{OP.4}
$$
It suffices that $R$ be smooth on closed real annuli of the cone with finite left side. Reflect oddly in both planes. The zero trace gives matching first derivatives across each plane and hence weak second derivatives in $L^2$ on compact annuli, with no interface measures. In $s=\log r$, after conjugation by $e^{-ps}$, the multiplier of $r^2\Delta$ at Fourier variable $\xi$ and spherical degree $l$ is
$$
                       (p+i\xi-l)(p+i\xi+l+1).
$$
Its modulus dominates $c(n^2+\xi^2+l^2)/n$. The first factor is bounded below by $1/2$ and comparable in modulus to $n+|\xi|+l$ when $|\xi|+l>4n$. The second always dominates a constant times this sum. Plancherel and the spherical gradient and Hessian bounds give (OP.4). Integration by parts on the unit sphere gives the gradient norm squared with weight $l(l+1)$ and the integrated Hessian square bounded by the Laplacian square (the curvature term is the gradient square). Cartesian derivatives multiplied by the corresponding powers of $r$ are bounded by these derivatives and the first two $s$ derivatives including mixed ones, with $\partial_s$ shifted to $\partial_s+p$. One may truncate in $s$ and pass to the limit by finiteness of the left side. Only the comparison Laplacian was reflected.

## OP3. Field constants controlled by wall estimates through a prescribed order

Assume $B_N<\infty$ for all $N$. Use constants independent of $N,A=A_N$. Pass temporarily to variables $\xi'=A(X,Y,y)$, writing $r=|\xi'|$ in the scaled estimates. The strong equation of any of the four fields has the form
$$
     \Delta W=\mathcal D W
               =\sum_{|\gamma|\le2}a_\gamma\partial^\gamma W .    \tag{OP.5}
$$
The second-order coefficients on the right vanish at zero. Order-$j$ coefficients have the scaling factor $A^{j-2}$. They are rational expressions in the cylindrical coordinates and graph entries including derivatives through order two, with denominators separated from zero in a small chart. Multiply by a fixed radial cutoff on a small scaled ball equal to one near zero. Cut off the right-hand coefficients in the scaled unit ball, retaining them on the support of the field. Write $W$ also for the cut-off field. There is now an additional forcing $f$ supported on a fixed annulus and uniformly bounded using ordinary smooth estimates on the original field. Dirichlet traces are unchanged.

For $1\le k\le N$ the coefficient remainders of degree $k-1$ are bounded by
$$
                     C_0^k k!\, r^k                              \tag{OP.6}
$$
on the scaled unit ball. Their homogeneous terms of degree $k$ obey the same estimate by taking the real-ray limit. The estimates hold also for the non-cutoff coefficients on complex arguments $(AZ,AY,Ay)$ with $Z$ in the positive disk, $Y,y$ real, using the sum of absolute values for the radius, on a sufficiently small scaled chart.

Indeed (OP.2) gives this for the basic entries since $B_k\log(e+k)\le A$. Passing from real homogeneous terms to complex ones costs at most an exponential by polarization with factor $k^k/k!\le e^k$ and complexification. In a product take the first remainder times the bounded second input, and expand the second input against each first term of degree $i$ only through $k-1-i$. The sums of $i!(k-i)!$ are at most $3k!$. For a reciprocal with denominator $d$ bounded away from zero, convolution against the positive-degree coefficients of $d$ and division by $d(0)$ determine the formal coefficients. Induction gives bounds $C C_1^k k!$, taking $C_1$ large so that $\sum_{i\ge1}(C_0/C_1)^i$ is sufficiently small. Multiply the truncated reciprocal by $d$, apply the same remainder bounds, then divide by the actual $d$. There are only finitely many such operations. On the complex region the denominators stay separated by the low-order Taylor estimates. Fixed cutoffs leave the estimates valid by increasing $C_0$ on the fixed annulus.

Write $P_i$ for the scaled homogeneous Taylor terms of $W$ and put
$$
      R_n=W-\sum_{i<n}P_i,\qquad D_n=\mathcal E_n(R_n).
$$
They have zero traces and $P_0=P_1=0$. These norms are finite since the remainder starts at degree $n$ and grows only as degree $n-1$ at infinity. The first $D_1,D_2$ are bounded independently of $A$. We claim
$$
                    D_n\le K^n n!\qquad(1\le n\le N)             \tag{OP.7}
$$
for a fixed sufficiently large $K$. The terms not cut off at infinity in $R_n$ avoid having to pay for an unknown new term on a fixed outer annulus.

Let $P_i^*$ be the sum of spherical $L^2$ norms of Cartesian derivatives of $P_i$ through order two at radius one on the spherical quadrant. Since $P_i=R_i-R_{i+1}$, integration on $1/i<r<2/i$ gives
$$
                P_i^*\le C(\sqrt i D_i+i^{-1/2}D_{i+1}).          \tag{OP.8}
$$
Indeed divide the homogeneous quantities $r^j\partial^j P_i$ there by $r^i$. The two weight differences are $r^{-1/2}$ and $r^{1/2}$ and the log length is fixed. Hence $P_i^*\le C\sqrt i K^{i+1} i!$ for $2\le i<n$ under the induction through $n$.

For $2\le n<N$, taking the equation through degree $n-2$ and using the vanishing of the second-order coefficients of $\mathcal D$ at zero gives globally on the cone
$$
 \Delta R_{n+1}=f+\mathcal D R_n+
        \sum_{i=2}^{n-1}(\mathrm{Id}-T_{n-2})(\mathcal D P_i).    \tag{OP.9}
$$
In the right-hand norm of (OP.4) with index $n+1$ before the factor $C(n+1)$ the first two terms cost $C^n+C D_n$. Indeed multiplication by $r^2$ and the coefficient bounds gain at least one power on the fixed support. For a summand put $k=n+1-i\ge2$. For a derivative of order $j\le2$ the required coefficient remainder starts at degree $k+j-2\ge0$ (zero means just the coefficient). Thus on $r<1$ the term after multiplication by $r^2$ is bounded in spherical norm by $C_2^k k! P_i^* r^{n+1}$. On $r\ge1$ only the polynomial of degree at most $n$ remains after that multiplication, with bound $C_2^k k! P_i^* r^n$. Both norms after weighting are bounded by $C C_2^k k! P_i^*$ by integration of the half-power margins.

Divide the resulting estimate from (OP.4) by $K^{n+1}(n+1)!$. The first terms can be made uniformly small by choice of $K$. The sum is bounded by
$$
       C(n+1)\sum_{k=2}^{n-1}
              \frac{\sqrt{n+1-k}\ C_2^k K^{1-k}}{\binom{n+1}{k}} .
$$
Every binomial in this sum is at least $n(n+1)/2$, and the geometric tail starting at $k=2$ tends to zero uniformly as $K\to\infty$. This proves (OP.7).

For later use, the ordinary monomial coefficient norms of $P_i$ are at most $C_3^{i+1}i!$ for $i<N$. Indeed on a fixed small real cube in the cone inside the unit ball the $L^2$ norm is bounded by $C P_i^*$ by homogeneity. Expand in tensor Legendre polynomials on the cube. Their monomial coefficient sums after affine change grow at most exponentially in the degree by the three-term recurrence and normalization. The number of terms costs a polynomial. This proves the claim by (OP.8). On the scaled real cone inside a radius $\rho_0<1$, (OP.7) gives for $0\le j\le2$
$$
      \|\nabla^j R_N\|_{L^2(r<\rho_0)}
                 \le C K^N N!\rho_0^{N+1-j},\qquad N\ge2,        \tag{OP.10}
$$
by multiplying the squared weighted norm by at most $\rho_0^{2N+2-2j}$. In particular this estimate is uniform up to both planes simultaneously.

## OP4. Crossing the complex part of the cost estimate

Return to unscaled variables. We compare the true solution on the complex charts with
$$
              P(X,Y,y)=\sum_{i<N}P_i(A(X,Y,y)).
$$
Use an interval in $y$ about zero instead of the entire circle. With parameter $t>0$ small and $\delta=\kappa\sqrt t$, choose
$$
 f_t=\delta\,\eta(X/t)\,\beta(Y/(L\delta))\,\psi(y/(L\delta)),
 \qquad Z_\lambda=X+\lambda f_t,\quad
           |\Re\lambda|<c_0 t/\delta,\quad |\Im\lambda|<1 .
$$
The smooth cutoffs have absolute value at most one and equal one near $1,0,0$, with supports in $(1/2,2),[0,1),(-1,1)$ in their respective variables. Here $L$ is a large fixed number so $|\nabla_{Y,y} f_t|\le1/10$, and $\kappa,c_0$ are fixed small. Derivatives of each fixed order have polynomial bounds in $1/t$. The change is the identity on the far and lateral sides of a fixed small box. On its support $(Z_\lambda,Y,y)$ has size at most $C_L\delta$ with $\Re Z_\lambda\asymp t$ and satisfies (OP.1) with margins comparable with $t$ in both holomorphic variables. The estimates (OP.2) at fixed low orders give $|H_z|+|H_y|\le C_L\delta$ here, also for the other real graph.

The coercivity and holomorphic solution argument of PD3–4 holds on this box. To check the only extra term, write $h=\lambda\nabla_{Y,y} f_t$ and $d_1=1+\lambda (f_t)_X$. For the central identity matrix the new blocks are $(1+h^t h)/d_1,-h^t,-h,d_1\mathrm{Id}$. Weight the first variable by $|d_1|$. Since $\Re d_1=1+O(c_0)$ and $|\Re\lambda|\,|d_1|\le C c_0$, the real part dominates a fixed positive multiple of the identity in these weights. Indeed the weighted first entry is
$$
   (1+\Re(\lambda^2)|\nabla_{Y,y} f_t|^2)\Re d_1+
     2\Re\lambda\Im\lambda |\nabla_{Y,y} f_t|^2\Im d_1
$$
and the real mixed entries are $O(c_0)$. The actual matrix error in this comparison is bounded by $C_L |d_1|\delta\le C_L(\delta+\kappa^2)$. The real mass stays bounded, absorbed by Poincaré in $Y$. Thus the zero-boundary inverse costs a fixed power of $1/t$. The true deformed solution $W_\lambda$ with the real boundary lift has polynomial bounds in every fixed Sobolev order on a smaller half-ball about $(t,0,0)$ of radius comparable to $t$, as in PD4. In this application the equation for the solution correction has zero boundary conditions on all six sides. The real lift gives the same box boundary data under real changes, since there is zero trace on the two near walls. No spectral inverse on the whole chamber is needed.

The signed $Y$ derivative at $(t,0,y)$ for $y$ near zero is the physical $a$ derivative on the test surface for real $\lambda$, with sign $\sigma$ as in PD4. Its derivatives of each fixed order $l$ in $y$ at zero therefore give holomorphic continuations in $z=t+\lambda\delta$. Use the differences of these two signed derivatives for the exterior and chamber fields of each phase and call their continued $y$ derivatives at $y=0$ $D_l(z)$, suppressing the phase label. They differ from the corresponding derivatives of the conormal test only by the product rule with a common nonvanishing smooth factor on the real arm. As in PD4 they are well-defined on a common disk $\Re z>D_1|z|^2$ after increasing $D_1$ and have at most polynomial growth in $1/|z|$, allowed to depend on $l$. All real jets in the two variables vanish by the hypothesis on $f_l$ (there the subscript denotes phase).

We establish
$$
 |D_l(z)|\le C_l |z|^{-M_l}e^{-c_l N}
 \quad\text{if }\quad t=\Re z,\quad
   |\Im z|<\delta,\qquad \sqrt t\le c_*/(N A),\quad N\ge4 .      \tag{OP.11}
$$
In (OP.11) we restrict to the common disk just selected. Choose $c_*$ small, independent of $N$. For each real field $W$ on its quadrant use the comparison
$$
      W_\lambda^{\rm app}
             =W+P(Z_\lambda,Y,y)-P(X,Y,y).
$$
It has the required boundary values since every $P_i$ vanishes on both axes. Its residual for the deformed divergence-form operator is supported at $X\asymp t$, $Y,|y|\le C L\delta$. On this support (OP.10) with $\rho_0=C_L A\delta$ controls $W-P$ in real $H^2$ by $C t^{-M} e^{-c' N}$ after unscaling, since $A\delta\le C c_*/N$ and $A\le C t^{-1/2}$. Work inside the region where the scaled cutoff is one by reducing $c_*$. Here and below fixed constants and powers may change. Multiplication by the coefficients and their first derivatives and the derivatives involved in the operator costs at most a polynomial in $1/t$.

For the polynomial part, the deformed operator on $P(Z_\lambda,Y,y)$ is the original operator evaluated on $P$ at those arguments times $d_1$, by the algebraic change of variables. On the real chart the original operator is the strong equation times a smooth nonvanishing density with these same algebraic extensions. In scaled variables terms of the strong equation on the polynomial vanish through degree $N-3$. For a derivative of order $j$ acting on degree $i$ in this polynomial, retain the coefficient up to degree $N-3-i+j$, interpreted as no term for a negative upper index. By (OP.6) the remainder times that derivative is bounded by
$$
           C_4^{N+1} N!\,\rho_0^{N-2}
$$
on the complex support. Indeed the needed remainder starts at $k=\max(0,N-2-i+j)\le N$, $k+i\le N$, and $i-j+k\ge N-2$, with polynomial derivative factors absorbed in the exponential. Here $i\ge2$, terms differentiated to zero can be omitted and a zeroth remainder uses the bounded actual coefficient. The monomial norm estimate after (OP.10) in the sense of the preceding paragraph of OP3 gives the bound for each differentiated $P_i$. Thus the residual is exponentially small in $N$ up to a polynomial in $1/t$, after reducing $c_*$, including the scaling factor $A^2$. This and the preceding $H^2$ bound prove
$$
          \|W_\lambda-W_\lambda^{\rm app}\|_{H^1}
                              \le C t^{-M}e^{-c' N}              \tag{OP.12}
$$
by the zero-boundary inverse. The support and the boundary values were essential for this use of coercivity.

On the local half-balls both $W_\lambda-W_\lambda^{\rm app}$ and $W-P$ have polynomial bounds in $1/t$ in every **fixed** smooth norm. For $W_\lambda$ this was proved above, for $W$ it is ordinary fixed-order smoothness, and for $P$ it follows by summing $C_3^{i+1}i!\rho_0^i$ with fixed powers of $i$ and the scale factors from differentiation. One may enlarge $\rho_0$ by a fixed factor to make this estimate by Cauchy's formula, decreasing $c_*$ first. Interpolation with (OP.10) and (OP.12) gives the exponential bounds for the evaluated first derivatives and their fixed $l$ derivatives in $y$, with a smaller positive exponent and a polynomial in $1/t$. Explicitly rescale to a unit half-ball, interpolate $L^2$ with $H^m$, $m>l+4$, to reach $H^{l+3}$, and apply embedding. The replacement of $t^{-1}$ by a polynomial in $1/|z|$ follows from the disk. At the evaluation point the only remaining terms are the signed derivatives of $P(Z_\lambda,Y,y)$. Their differences cancel exactly before estimation, since the signed real $Y$-derivative Taylor polynomials agree by the assumed all-order conormal equality and common geometric factor, and $f_t$ is constant locally. This proves (OP.11).

## OP5. The series and the true equality

Suppose one $D_l$ is not identically zero. Multiply it by a power of $z$ sufficient both to bound it on a small tangent disk and to absorb $|z|^{-M_l}$ in (OP.11). Normalize its absolute value to be at most one. Choose $h>0$ sufficiently small with nonzero center value at $z=h$ and with the closed disk $|z-h|\le h$ except for zero inside the continuation. Choose it also with $\sqrt{2h}<\kappa$, ensuring $|\Im z|<\delta$ on its boundary away from zero, since $t=|z|^2/(2h)$. The boundary integral of minus the log modulus is finite. Indeed the submean inequality for the log modulus on smaller concentric circles bounds these nonnegative integrals from above, then Fatou's lemma applies. No boundary value at the single zero endpoint is needed.

For $N=2^j$ select arcs in the upper half of this boundary with
$$
       \frac{c_*\sqrt{2h}}{2NA_N}
       <|z|<
       \frac{c_*\sqrt{2h}}{NA_N}.
$$
They are pairwise disjoint since $A_N$ is nondecreasing. Each has length at least a fixed multiple of $1/(NA_N)$ for all sufficiently large $j$. By (OP.11) the integral there is at least $c_l'/A_N$. This contradicts (OP.3). Hence all $D_l$ vanish identically for both phases. Returning to conormals on the positive real face, the product rule gives vanishing of all angular derivatives at the fixed angle on an open interval of positive radii. The actual conormals are real analytic at every open point by analytic boundary regularity for the homogeneous equation with analytic zero Dirichlet data. Identity continues first on an open patch and then throughout the connected $\Sigma$. The physical gluing, actual boundary conditions, outgoing behavior and scaling are exactly those of PD6.

Finally convergence of the series with finite constants forces $\log j/B_{2^j}\to0$: use the tail from $\lceil\sqrt j\rceil$ through $j$ and monotonicity. Dyadic bracketing gives the stated necessary rate. Infinite terms in the running bound cause no ambiguity since the reciprocal is zero thereafter.

The proof needs a sequence of scales with the divergent total weight in (OP.3) on **one** geometry. Neither smoothness with no rate nor a construction changing with the order supplies this. There is no claim of necessity of (OP.3) for matching.
