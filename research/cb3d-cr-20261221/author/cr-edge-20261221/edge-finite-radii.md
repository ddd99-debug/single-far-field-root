# Genuine finite pressure agreement on a shrinking analytic neighborhood

## FR1. A radius estimate with linear dependence on the grade

Use PD1, OP and FC. We estimate the **actual two pressure errors** with the original unit plane and the two actual real Dirichlet solutions, allowing their norms in the estimates. The circular radius $b>0$ is fixed. Write $y=b(\theta-\theta_*)$ at a chosen point, use the signed displacement $H$ in OP1, and use real signed pressure derivative $D(u,y)$ as in FC3, before the common normal factor. We give the local assertion for either component.

Let $0<R\le R_0$ be allowed to depend on the experiment and the grade. Suppose that in
$$
                          |u|<R,\quad |y|<R
$$
the actual **signed graph** is given by a holomorphic function with $|H(u,y)|\le C|u|^2$ and fixed $C$. A fixed constant change of the two radii is harmless. Use the same graph on the incident face and the signed reflected wall as in OP1. No such analyticity elsewhere on the buried arm is required. Use the actual weak finite-energy Dirichlet fields in the two real quadrants with their own real boundary data. Suppose on the real face
$$
               D(u,y)=O_{\rm member}((u+|y|)^N),\quad N\ge1.
                                                               \tag{FR.1}
$$
The implicit constant and the radius of this last estimate need not be uniform. Sufficient are the vanishing mixed jets of orders below $N$ with individual regularity through $N$, and the same conclusion holds with any smaller integer order if a last log is present. Write $L_*$ for one plus the sum of the physical field energy norms in the two collars (an upper bound suffices). All common estimates below except for $L_*$ are independent of the unknown constants in (FR.1).

**Theorem FR.** There are fixed $a,c>0$, a fixed integer $p$ and a fixed $\tau_0>0$ such that on both short complex arcs
$$
        aR/2\le |u|\le aR,\qquad |\arg u|\le \pi/2,
                    \quad y=\tau u^2,\quad |\tau|\le\tau_0,
$$
one has
$$
                          |u^p D(u,\tau u^2)|\le C L_* e^{-cN}.
                                                               \tag{FR.2}
$$
The continuation is the one from the positive real meridian, with $\tau$ real. The assertion is local and uses no positive continuation prior beyond the stated signed box.

Assume also the positive continuation of FC3 with the uniform real chart priors used there (in particular the cubic bound on the positive complex collar). Choose the small fixed $h$ of FC4. Then on the **fixed** physical patch
$$
            h/2<u<h,\qquad |y|<\tau_0 u^2,
$$
the true conormal error has bound
$$
                             C L_* e^{-c N R}.                    \tag{FR.3}
$$
On compact subfaces in the setting of FC1 the same conclusion holds with new constants. If all rim points have these hypotheses with common $R$, the estimate holds uniformly on the **entire** face. In the safe fixed-envelope family of FC1, for $N R$ sufficiently large the factor $L_*$ can be removed using that chapter's mode compactness argument. The real entire-face Robin loss then has $\sqrt{\Phi}\le C e^{-c N R}$ in the whole-rim case and $\sqrt{\Phi}\le C(1+N R)^{-a_1}$, $a_1>0$, in the one-point case. These implications for the norms use the safe family, not merely a moving graph at one point.

An independent consequence below controls characteristic pressure coefficients across grades. In particular the bounds for powers **a fixed fraction below** the matched order are exponential in the grade in scaled coordinates, without an analyticity assumption on the true field across the edge.

## FR2. The local angle variable and two independent characteristic values

We justify the estimates from the actual fields, including for a single local angular disk. Rescale $(u,a,y)=R(U,A,\eta)$ and flatten the two graphs as in PD2. Rotating the transverse coordinates to use the bisector of either fluid quadrant gives complex transverse coordinates $z_1,z_2$ conjugate on the real slice. Their real-subspace convention is such that the bisector has argument zero, with the two tangent rays at angles $\pm\pi/4$. Put $W=\sqrt{\rho/b}$ times the physical field. Its local equation is
$$
       \partial_{z_1}\partial_{z_2} W=-\mathcal L(z_1,z_2)W,
 \qquad
       \mathcal L=\frac14\left[R^2+
             \frac{b^2\partial_\eta^2+R^2/4}
                         {(b+R\ell(z_1,z_2))^2}\right],        \tag{FR.4}
$$
where $\ell$ is the real radial displacement in scaled units, a fixed linear form with bounded coefficients in $z_1,z_2$. In particular all coefficients of the angular differential operator are independent of $\eta$. The analytic graph heights in the scaled chart are $O(R|U|^2)$ with uniform bounds on smaller disks. The weak energy on a smaller real chart is bounded by $C R^{-2} L_*$ after scaling, by the volume and gradient factors. We may absorb extra fixed powers of $1/R$ below. For the next two steps divide by $C R^{-2} L_*$ with a sufficiently large fixed constant.

The proof of (A1)–(A2) of the analytic-edge chapter gives a bound for $|W|+r|\nabla_\perp W|$ on a slightly enlarged real transverse sector with a fixed complex $\eta$ disk. Here $\nabla_\perp$ is the two-dimensional transverse gradient, $r$ the scaled radius. We detail the local modifications. On a fixed smaller real box use nested $\eta$ intervals as well as the nested transverse tubes, with cutoff derivatives $O(n)$ for order $n$. The same cutoff energy inequality (A2) holds since both actual Dirichlet traces are zero, coefficient derivatives are bounded by $K^{j+1}j!$ and the tangential cutoff contributes only the existing $C n$ factor. There is no boundary term from an angle endpoint. On the radial strips the angular cutoff gradient is even multiplied by the small local radius. The Poincaré estimate in the transverse argument, induction in the angular derivative of the transverse argument by the equation, and Sobolev embedding in A §1 are unchanged. Thus on scaled dyadic annuli there are uniform complex neighborhoods in log radius, transverse argument and $\eta$, up to and slightly across the sides. This argument needs no periodic extension from a small angle interval.

After a further fixed narrowing there is also a uniform bound
$$
               |W|+r|\nabla_\perp W|\le C r^\alpha,\qquad \alpha>0 .
                                                               \tag{FR.5}
$$
Indeed on the real quadrant the local $H^2$ estimate of FC2, using the orthogonality and the uniform real chart bounds, gives $C^{0,1/2}$ control and zero value at the vertex. On a fixed interior angular subinterval and a log-radius interval of fixed length the bound for the value is thus $C r^{1/2}$. Continue first in each of the three strip variables in a smaller complex neighborhood by the half-disk and three-circle argument of HL4. A fixed number of overlapping disks suffices, independent of the annulus, to reach the slightly enlarged sector. This leaves a fixed positive power of $r$. Cauchy's estimates give the stated derivatives after one more fixed narrowing.

Use the construction of (A4)–(A5) with the Riemann function now an **operator** $\mathcal R$ in $\eta$ formed by iteration against $\mathcal L$ of (FR.4). It acts on the field or its derivative in (A5). Here is a direct justification replacing the periodic Fourier expansion. The term of order $j$ in $\mathcal R$ is a polynomial in $\partial_\eta$ of degree at most $2j$. At radii at most $s$ all its coefficients are bounded by $(C s^2)^j/(j!)^2$ by the two independent integrations. On an angular disk narrowed by $\delta$, Cauchy's bound for each derivative is at most $(2j)!\delta^{-2j}$ times the original norm for $\delta<1$. Hence there is normal convergence after a fixed loss at small $s$, also after any fixed further derivatives on smaller polydisks. In particular the derivatives of $\mathcal R$ in the two transverse integration variables are uniformly bounded, by taking a fixed small larger radius. The products in (A5) become $\mathcal R(\partial_{z_i}W)-(\partial_{z_i}\mathcal R)(W)$. The closed form calculation there holds termwise after shrinking disks since $\mathcal L$ at any two points commute. At the two endpoints $\mathcal R=1$ is the identity operator with the same vanishing tangential derivatives as in (A5). Thus the same cancellation proves holomorphy of the independent continuation. The arcs and central ray are integrable up to zero by (FR.5). This proves a bounded continuation on a product $S_0\times S_0\times\{|\eta|<d\}$ as in (A3), with fixed constants, without Fourier modes. In general there are **two** characteristic values $f(z_1,\eta),g(z_2,\eta)$ obtained at the other coordinate zero, with $f(0)=g(0)=0$. The radial integral equation (A6) uses $f(z_1)+g(z_2)$ and is uniquely solvable by the same double integration estimate.

## FR3. Many turns of a nonsymmetric quadrant

Write $z_2=G_1(z_1,\eta)$ on the upper curved side, $z_1=G_2(z_2,\eta)$ on the lower side. Both graphs have $G_i(z,\eta)=-iz+O(z^2)$, with (A7) uniformly on scaled disks. This follows from the two real analytic graph parametrizations and their orthogonal tangents. The identity
$$
       W(z,G_1(z),\eta)=0,\qquad W(G_2(z),z,\eta)=0
$$
holds for $z$ near argument $\pi/4$ by the real zero values and holomorphic identity. Neither a relation $G_1=G_2$ nor an equality $f=g$ is needed.

To see explicitly how to iterate A §3, suppose the identities hold near $\gamma+\pi/4$ in a sector pair centered at $\gamma$. Apply (A9)–(A13) with $f$ and $G_1$. The diagonal condition alone gives (A9), so the new output is $g_{\rm new}$ on the sector centered at $\gamma-\pi/2$. It agrees with $g$ in the common band. Interchanging the two variables and using $g,G_2$ gives $f_{\rm new}$ in the same way. Reconstructing by (A6) gives both identities near $\gamma-\pi/4$. For the first, the first variable there is in the common band so that $f_{\rm new}=f$. The equality of the reconstructed solution to the (A11) solution with second variable $G_1^{-1}(z_2)$ first holds on an open overlap where both arguments are old. It extends for the second variable throughout the new sector, as in the gluing step of A §3. The diagonal condition therefore proves the required identity. Interchanging the variables proves the second one. Counterclockwise iteration uses the two inverse graphs. Every narrowing and estimate in (A10)–(A14) applies to the larger of the two characteristic norms, since $G_{i,\eta}/G_{i,z}=O(z^2)$ and the angular variable in that proof uses only Cauchy estimates. In particular the bound multiplied per step is at most $1+C(r_*/\delta)^2$, for sector radius $r_*$ and per-step loss $\delta$.

For $P\ge1$ successive turns take $\delta=\delta_1/P$ and $r_*=r_1 P^{-3/2}$, with sufficiently small fixed $\delta_1,r_1$. The total loss of sectors and angular disks stays within the original margins and the final radius is at least $r_*/2$. The total norm factor is bounded since $P(r_*/\delta)^2$ is bounded. Uniqueness on overlaps as in A yields both characteristic values on the covering in the variable $\lambda=-\log z$, on
$$
                \Re\lambda>A+\tfrac32\log(1+|\Im\lambda|),
                                                               \tag{FR.6}
$$
with a fixed angular disk and uniform bounds. The power $3/2$ here merely uses (A14), without any sharpness claim. In particular it does not require an all-order compatibility assumption.

We explain the continuation of the actual boundary derivative. For scaled meridian $s=u/R$ the two characteristic coordinates on the observed arm have the form $z_i=c_i s+O(R s^2)$ with $|c_i|=1$. On increasing $A$ the two endpoints belong to the lifted domains (FR.6) for $\lambda=-\log s$, with uniform smaller sectors about them, and fixed margins for their radial segments toward zero. Reconstruct the solution from $f,g$ by (A6) separately on these segments, with a fixed angular disk loss. The bound is uniform by the same double integration estimate as in FR2 and the solution varies holomorphically with both endpoints, since the sectors overlap and the radial formulas agree. This step does not require the two endpoints to belong to a single sector centered at a multiple of $\pi/2$. The construction agrees on the initial real arm by (A5)–(A6) and the analytic neighborhood across that side. Cauchy's estimate costs at most $C/|s|$ for one scaled transverse derivative. The factor $\sqrt{b/\rho}$ for undoing the conjugation is uniformly analytic there. In particular, after restoring normalization and the physical scale,
$$
      |s D(R s,R\eta)|\le C R^{-3} L_*
$$
on (FR.6) for $-\log s$, with $\eta$ in a fixed disk. The proof works separately for the two real fluid sectors even though one is not bisector-symmetric. For $y=\tau u^2$ one has $\eta=\tau R s^2$, inside the angle disk for the fixed small $\tau_0$ of FR1. Multiplying by $u^p$ for any fixed $p\ge3$ therefore gives a bounded lifted holomorphic function with bound $C L_*$.

## FR4. A finite half-plane estimate

For clarity we give the quantitative half-plane argument. Suppose $F(\lambda)$ is holomorphic and bounded by one on (FR.6), and $F(x)=O_{\rm member}(e^{-N x})$ as $x\to+\infty$ on the real axis. For a sufficiently large fixed $B$ use
$$
                   \lambda=\mu+\tfrac32\log(1+\mu)+B ,
                         \qquad \Re\mu\ge0 .
$$
The image lies in (FR.6) because $|\Im\lambda|\le|\Im\mu|+3\pi/4$ and $|1+\mu|\ge\max(1,|\Im\mu|)$. Then
$$
                  |F(\lambda)|\le e^{-N\Re\mu}.                 \tag{FR.7}
$$
Indeed $F(\lambda)e^{N\mu}$ is bounded on the imaginary axis by one and on the positive real axis by a possibly member-dependent finite constant. In each quarter-plane it grows at most as $e^{N|\mu|}$. For the upper quarter-plane apply the maximum principle on large quarter-disks after multiplying by $\exp[-\epsilon (e^{-i\pi/4}\mu)^{3/2}]$. The real part in the exponent's power is bounded below by $c|\mu|^{3/2}$. Use the opposite rotation on the lower quarter-plane and then let $\epsilon$ tend to zero. Thus the product $F(\lambda)e^{N\mu}$ is bounded on the half-plane. Apply the same disk argument now on the full right half-plane with multiplier $\exp[-\epsilon\sqrt{\mu}]$. The imaginary-axis bound alone gives (FR.7). These maximum principles require no bound on the original asymptotic constant uniform over the members.

For $x=\Re\lambda$ large and $|\Im\lambda|\le 4\pi$ this substitution is invertible with
$$
              \Re\mu\ \ge\ x-\tfrac32\log(1+x)-C .
                                                               \tag{FR.8}
$$
For example iterate $\mu=\lambda-B-\frac32\log(1+\mu)$ in a disk of radius $C_1\log x$ around $\lambda$ with fixed $C_1$ sufficiently large. The map carries the disk into itself and is contracting for large $x$. The claimed bound follows by estimating $|1+\mu|$ there. One can replace $4\pi$ by any fixed angle bound.

Apply this to $u^p D(u,\tau u^2)/(C L_*)$ with $u=R e^{-\lambda}$. By (FR.1) the required real estimate holds. Taking $a$ sufficiently small makes the right side of (FR.8) at least one at $|u|\le aR$, and proves (FR.2). In fact for this choice it is bounded below by $c(1+\log(aR/|u|))$ throughout that region.

## FR5. The estimates on the fixed face

Use the actual estimate (FC.3) for the continuation of $D$, with normalization by $L_*$. After decreasing $\tau_0$, $y=\tau u^2$ lies in its domain on the tangent disk $|u-h|<h$, $h$ sufficiently small and fixed. Indeed $|\Im y|\le2|\tau||\Im u|\Re u$. Increase $p$ if needed and multiply by a fixed constant so that $u^p D/L_*$ has norm at most one. By holomorphic identity this continuation agrees with the one in FR4 on the short arcs of the circle $|u-h|=h$ with $aR/2\le|u|\le aR$. The common domain connects to real arguments by moving the argument of $u$ to zero at fixed modulus, taking $h$ sufficiently small relative to the disk constant in (FC.3). Their lengths are comparable to $R$. We decrease $R_0$ once so these arcs are present for every member.

At $h/2<s<h$ the Poisson kernel is bounded below by a fixed positive constant. Apply the supermean inequality for minus the logarithm of the modulus, as in FC4, using (FR.2) on the arcs. This gives (FR.3) before the common bounded real conormal factor, and hence also with that factor. The real parameter $\tau$ gives the indicated open patch. Continuation to compact subfaces and the bound on the normalized field sizes in the safe family are exactly the argument in FC4–FC5, with $N R$ in place of $S_J$. The local energy entering the argument is bounded by a constant times one plus the two global chamber $L^2$ norms since the exterior is fixed in that application.

For completeness the whole-rim estimate is direct. Use $\tau=0$ at all meridians. At $aR\le s\le h/2$ the Poisson kernel at each point of those arcs is bounded below by $c/s$. Hence
$$
             |D(s,y)|\le C L_* s^{-p} e^{-cN R/s}
$$
uniformly about the circle. When $N R$ is sufficiently large this is at most $C L_* e^{-c' N R}$. For $0<s\le a R$ the end of FR4 gives
$$
          |D(s,y)|\le C L_* s^{-p}
                      e^{-cN(1+\log(aR/s))}.
$$
Here $R^{-p}\le N^p$ once $N R\ge1$. Absorb both that factor and $(aR/s)^p$ for large $N$, proving the same exponential conclusion. For bounded $N R$ one can use the ordinary uniform collar bound (FC.7) and the compact subface estimates with the original $L_*$. In the one-point case the final interpolation with (FC.7) in FC gives the stated negative power of $1+N R$. Finally use the imaginary part comparison of the Robin solutions with the two modes as there. This proves FR.

## FR6. Coefficient growth with a margin of ordinary expansion

Here is a separate consequence for the angular trace coefficients. On any fixed meridian in the smaller angular box, take either true signed derivative and put
$$
                F(s)=(C L_*)^{-1} R^3 s\,\partial_a W^{\rm phys}
                                      (R s,H(Rs,y),y)
$$
where $W^{\rm phys}$ denotes the real physical field before conjugation. Equivalently one may use either scaled characteristic value divided by its uniform upper bound in FR3. The statement applies to any function bounded by one on the logarithmic domain (FR.6) and having on the positive ray an ordinary expansion
$$
           F(s)=\sum_{j<N} a_j s^j+O_{\rm member}(s^N)
                                                               \tag{FR.9}
$$
for an integer $N$. Then with a fixed $C$ independent of the coefficients and the remainder constants,
$$
       |a_j|\le C^N\left(\frac{N}{N-j}\right)^{3N/2}
                                \qquad (0\le j<N).              \tag{FR.10}
$$
For example, the estimates are at most exponential for **all** orders $j\le(1-\varepsilon)N$ with $\varepsilon>0$ fixed. This upper estimate also controls a one-order separation, with a superexponential bound there. It does not require that higher logarithms vanish.

To prove it write $V(\lambda)=F(e^{-\lambda})$. For any fixed $T>2\pi$ use the half-strip $x>x_T,\ 0<y<T$ for $\lambda=x+iy$, with $x_T$ large enough for (FR.6). For $P(\lambda)=\sum a_j e^{-j\lambda}$ the difference $V-P$ is bounded there by a member-dependent constant and has size at most $C_{\rm member} e^{-N x}$ on the bottom. Thus
$$
         |V-P|\le C_{\rm member,T}\exp[-N x(1-y/T)] .
$$
Indeed $x(1-y/T)$ is harmonic. For truncation at infinity a positive harmonic barrier $\epsilon e^{a x}\cos(a(y-T/2))$ with $aT<\pi$ dominates the possible linear growth of the corrected logarithm on the right. Let the right edge tend to infinity and then $\epsilon$ decrease to zero. Since $P$ is periodic, the jump
$$
                 J(\lambda)=V(\lambda+2\pi i)-V(\lambda)
$$
is $O_{\rm member,T}(e^{-N(1-2\pi/T)x})$ on the real axis. It is bounded by two on (FR.6) with a larger fixed $A$, independent of $T$. Apply (FR.7) to $J/2$ and let $T\to\infty$. This gives
$$
            |J(x)|\le 2\exp[-N(x-\tfrac32\log(1+x)-C)]
                                                               \tag{FR.11}
$$
for large real $x$ with fixed constants. The half-plane argument is valid for the noninteger exponents in this limit.

Use the rectangular contour with vertical sides at $x_0$ and $x$, $x_0$ fixed sufficiently large, horizontal sides at imaginary parts $0,2\pi$, and integrand $e^{j\lambda}V(\lambda)$. The half-strip estimate with $N(1-2\pi/T)>j$ gives the limit $2\pi i a_j$ for the upward integral at $x$ as $x\to\infty$. The other vertical side costs at most $2\pi e^{j x_0}$. The horizontal difference by (FR.11) costs at most
$$
       2e^{CN}\int_{x_0}^\infty
                         e^{-(N-j)t}(1+t)^{3N/2}\,dt .
$$
Taking half the exponential to bound the power by its maximum and the other half for integrability proves (FR.10). If (FR.9) holds for each real angular center with common lifted bounds, the result is automatically uniform over those centers. It remains an estimate for the actual trace or the actual characteristic data specified, not an estimate for a putative arbitrary formal inverse.

For interpretation, a family with $R=N^{-\sigma}$, $0<\sigma<1$, in FR1 already pays a factor $\exp[-cN^{1-\sigma}]$ on a fixed open patch under the uniform FC3 priors. Constant radius is unnecessary. On the other hand the scaled bound (FR.10) for the last accessible coefficients still has a power of $N$ in its exponential base, and switching back to physical radius costs additional powers of $R^{-1}$. Neither (FR.10) nor the all-highest-log estimates in HC establish a uniform bound for the genuine **full** inverse at such radii. The shrinking boxes must be produced or inherited from the actual geometry, and the real costs and the legal limit remain independent issues.
