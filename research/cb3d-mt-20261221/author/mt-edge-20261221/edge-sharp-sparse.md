# An infinite-rank obstruction at a single mirror point

This is a physical exclusion for the prescribed Dirichlet experiment. It concerns a class of formal **wall** series. It requires no prescribed value at a second point, analytic subtraction, angular projection, sign condition, nonzero pressure slope or bound on the vanishing order of the total field. Its local ingredient also gives a complex sector for the actual exposed graph, including the directions with a multiple leading root. The argument and its limitations are given below.

## 1. Statement

Let $M$ be reflection in a plane $\Pi$, with normal $e_x$. Use the legal three-dimensional obstacles, one given $k>0$, one given real unit $d\in\Pi-\Pi$, the sole coefficient-one incident $e^{ik d\cdot X}$, the true Dirichlet totals with outgoing scattered parts, and the full complex far fields. Take $B=MA$. At $P\in\partial A\cap\Pi$ suppose the two walls cross orthogonally and their local common fluid belongs to the unbounded common component. In particular their common tangent line at that point is in $\Pi$.

Take a real analytic unit-speed planar curve $\gamma(s)$ in $\Pi$, $\gamma(0)=P$, with that tangent at zero and an unbounded image in one parameter direction. For definiteness take $s\ge0$ with $\gamma$ analytic across each parameter including zero. Use a consistent analytic unit normal $N(s)$ to the curve in $\Pi$. Choose the signs so the frame
$$
 X(a,u,s)=\gamma(s)+\tfrac{a+u}{\sqrt2} N(s)+\tfrac{u-a}{\sqrt2} e_x
                                                                  \tag{A1}
$$
has $X_a(0)$ outward normal to $A$. Such signs exist by orthogonality of the mirror normals. The chart is needed locally along the curve, with no global tubular injectivity hypothesis. Its mirror action exchanges $a,u$. Write $\partial A$ near zero as $a=H(u,s)$ with $G_A$ on the larger $a$ side. The wall $B$ has $u=H(a,s)$. Both $H$ and its gradient vanish at zero.

Use the following two hypotheses, each just at $P$.

* For some $\alpha>1$ the one-point remainder holds on a fixed small disk for every integer $m\ge1$:
$$
  |H(Y)-T_{m-1}H(Y)|\le C^{m+1}
             (m!\log^m(e+m))^{1/\alpha}|Y|^m,\qquad Y=(u,s).        \tag{A2}
$$
In particular the requested critical rate (10) works with $\alpha=2$. The condition can equivalently be imposed on the wall in its rigid Cartesian normal frame, as explained in §3.
* In the formal expansion
$$
                  \widehat H=\sum_{j\ge0} u^j h_j(s)              \tag{A3}
$$
one has $h_0=0$. There is a set $J\subset\{1,2,\ldots\}$ with $\#(J\cap[1,L])=o(L)$ such that the formal series $h_j$ for $j\notin J$ span a finite-dimensional space over the constants. The dimension can be arbitrarily large. The rows in $J$ can be wholly independent of one another and of all other rows. The series in the assumed finite-dimensional space need not be convergent.

**Theorem.** Under these hypotheses the two full far fields differ. Equivalently, at an actual match with (A2) and the stated formal seam, deleting any zero-density set of positive transverse powers leaves **infinite** rank in their tangential coefficients.

The simplest choice of curve is a straight line. Its role in (A3) is only that the mirror seam follows that line to infinite order at one point. Actual coincidence on a segment is not assumed. The result is local in the amount of wall data it needs. The contradiction uses the global boundedness of the genuine wall. The same proof works if the curve continues in a finite parameter interval and leaves every bounded set near the other end.

## 2. What actual matching supplies

Assume equality of the far fields. By Rellich and continuation the total fields agree on the unbounded common fluid. All one-sided jets agree at any such visible seam point by smoothness to the separate walls. On an exposed $B$ wall near $P$ in $G_A$, the real part $F=\Re U_A$ vanishes, by approaching from the same common component. With $z$ in place of the coordinate $a$ this says
$$
                   F(X(z,H(z,s),s))=0 .                          \tag{A4}
$$
The corresponding $A$ patch is obtained by reflection. This never identifies totals in a hidden common fluid. The fixed real part suffices because it is nontrivial on its connected own exterior by the given plane and decay at infinity. The argument works for every other fixed real quadrature.

Here are three local facts used in the proof, with details to fix their scope. These also underlie §§1 of the historical HT notes **edge.md** and **one-patch.md**.

1. The one-sided field has finite order at a smooth Dirichlet wall. To see this locally lift $F$ by $e^{k v}$ in a fourth coordinate to a harmonic function. In boundary normal coordinates the metric-density matrix is block diagonal between the normal and tangent blocks. Reflect the function oddly, the matrix blocks evenly. The zero trace gives matching flux and the resulting weak equation is $\operatorname{div}(G\nabla f)=0$ on a ball, with $G$ positive symmetric Lipschitz and $G(0)=I$. Set $\mu=\nu\cdot G\nu$ with $\nu=X/|X|$, $Z=GX/\mu$, $H_f=\int_{\partial B_r}\mu f^2$, $D_f=\int_{B_r}\nabla f\cdot G\nabla f$. Both are positive by the energy identity, nontriviality and interior continuation. In dimension $n=4$ one has for almost every small $r$
$$
 H_f'=((n-1)/r+O(1))H_f+2D_f,\qquad
 D_f'=((n-2)/r+O(1))D_f+
                  2\int_{\partial B_r}(\nu\cdot G\nabla f)^2/\mu .
$$
In the first identity use $\int_{\partial B_r} f\,\nu\cdot G\nabla f=D_f$ and tangential integration by parts on the error vector $\mu\nu-G\nu=O(r)$ whose tangential derivative is bounded. For the second integrate the divergence of $Z(\nabla f\cdot G\nabla f)-2(Z\cdot\nabla f)G\nabla f$, using $Z\cdot\nu=r$ and $\nabla Z=I+O(r)$. The reflected first derivatives match and the matrix is continuous, so the piecewise calculations give the same identities without interface terms. Cauchy–Schwarz in the energy identity implies $(\log(rD_f/H_f))'\ge-C$. The frequency stays bounded toward zero. Integration of the first identity now gives a power lower bound on $H_f$, excluding an infinite-order zero.

2. At a visible transverse crossing the first homogeneous term is a nonzero harmonic polynomial vanishing on both tangent planes. Odd reflection of this polynomial across each plane preserves it up to sign by harmonic normal recursion. The angle of the two planes must therefore be a rational multiple of $\pi$. Otherwise invariance under the generated dense rotations about their line would contradict oddness. In particular on a connected transverse visible seam the angle is constant by continuity. A portion starting perpendicularly stays perpendicular, with the selected signs of the two normals.

3. Interior exposed wall graphs are real analytic, including at zeros of their pressure. Here is a local proof for a smooth graph in the zero set of a nonzero interior analytic Helmholtz field. In rigid coordinates over the tangent plane, the first homogeneous harmonic term has a nonzero normal derivative polynomial on that plane, by the Cauchy recursion. Along an open interval of unit tangential directions where this polynomial stays away from zero, substitute radius $r$ and height $r w$, and divide by the leading radial power. The implicit function theorem gives an analytic solution $w$ at zero with a common radius on a smaller interval, agreeing there with the smooth graph for real radii. Hence the homogeneous Taylor terms of the graph have exponential bounds on that interval. By homogeneity this bounds them on a fixed real box, whence on complex unit arguments at another exponential cost by the tensor Chebyshev formula. They converge to an analytic graph with the same jet and the same vanishing trace. If the smooth graph differed on open sets accumulating at the point, divide the difference of the two zero traces by the graph difference there. The resulting integral of the normal-coordinate derivative is zero there, so all of its derivatives vanish at the point. As the two graph jets agree, this is the entire tangential jet of the normal-coordinate derivative on the analytic graph. Together with the zero trace it kills the full solution jet by elliptic normal recursion, a contradiction. This proves the claimed analyticity.

## 3. Scales and the actual holomorphic normal sector

Put $n=2^l$ and $\rho_l=\delta(n\log(e+n))^{-1/\alpha}$ for small fixed $\delta$. Successive ratios are bounded below and away from one. Let $B_l=T_{n-1}H$. On complex disks of radius $C_0\rho_l$ we have, for any prescribed fixed $C_0$ after reducing $\delta$,
$$
 \begin{split}
 |B_l(Y)|&\le C|Y|^2,\qquad
        |B_{l+1}(Y)-B_l(Y)|\le C e^{-c n},\\
 |H(Y)-B_l(Y)|&\le C e^{-c n}\quad\text{on the corresponding real disks}.
                                                                    \tag{A5}
 \end{split}
$$
Indeed the degree-$m$ Taylor section has real unit bound given by the remainder constant in (A2), by passage to the limit on rays. Polarization costs at most another fixed constant to the power $m$. Up to $2n$ the complex terms on the stated disks are thus bounded by a geometric sequence, and after division by $|Y|^2$ the remaining polynomial factors are summable. The actual real error follows from (A2). For every fixed Taylor order $L$ the terms of order $>L$ up to $n$ have sum $O_L(|Y|^{L+1})$ there. The same holds after any fixed derivatives with the corresponding degree shifts on smaller disks.

For a change of analytic wall frame, one can first approximate in the initial frame. The approximation with polynomial height there, expressed over the new base, gives an analytic height $B_l^*$ on complex disks of radius $c_0\rho_l$, bounded by $C|Y|^2$. Indeed the change of base has invertible linear part and a nonlinear term with derivative $O(\rho_l)$ on these disks by the preceding estimates, so inversion follows by contraction after a fixed shrink. On real disks the error against the new true graph is $O(e^{-cn})$, by the uniform real inverse bounds and the initial error. The Taylor section of $B_l^*$ through order $n-1$ is exactly that of the new graph by formal substitution and inversion. On another smaller disk the error of this truncation is $O(e^{-c'n})$ by Cauchy. Its degree-$m$ terms have bounds $C^{m+1}(m!\log^m(e+m))^{1/\alpha}$ on complex unit arguments by taking the first dyadic $n>m$. Thus (A5) and the fixed-order estimates hold also in (A1) starting from (A2) in Cartesian coordinates, which is all that is needed here. For the all-orders remainder, given $r=|Y|$ select the largest $l$ with $r<c_1\rho_l$, with $c_1$ small fixed. Then $r(n\log(e+n))^{1/\alpha}$ stays between two fixed positive constants. For $m\le n$ the omitted terms from $m$ to $n-1$ are bounded by twice their first majorant by choosing $c_1$ small, using the successive ratio bound $C((m+1)\log(e+m+1))^{1/\alpha}$ of the factorial weights. The additional $e^{-cn}$ term is bounded by $D^m(m!\log^m(e+m))^{1/\alpha} r^m$ for $D$ large, since the last expression is at least $[Dc_2(m/n)^{2/\alpha}]^m$, whose minimum for $m\le n$ is $\ge e^{-cn}$ for sufficiently large $D$. For $m>n$ make the majorants at the enlarged $D$ increase with ratio at least two from $n$ on and sum the intervening terms. This also proves the equivalence stated in §1.

Choose angles
$$
           \pi/(2\alpha)<\psi_1<\psi_2<\pi/2 .
$$
For small complex $z$ with $|\arg z|\le\psi_2$, and $|s|,|v|\le c_*|z|$ with $c_*$ small, the actual field
$$
                  \mathcal F(z,v,s)=F(X(z,v,s))                   \tag{A6}
$$
has one holomorphic continuation on the corresponding open set. On compactly smaller such sectors it has its one-sided formal Taylor expansion to any fixed order with the usual next-order error. These assertions concern the fluid-side field and do not require an analytic true wall.

Here are details. Use rigid coordinates $x_1$ in direction $X_a(0)$ and $Y$ perpendicular to it. For the points above, $\Re x_1\ge c |z|$, $|\Im x_1|\le C|z|$, $|\Re Y|\le C|z|$ and $|\Im Y|\le C(c_*|z|+|z|^2)$, because the first-order $z$ direction is exactly normal. At height $\Re x_1$ all real transverse disks of radius $|\Im x_1|$ centered at $\Re Y$, with a collar of width $c'|z|$, lie in the true fluid by the quadratic wall bound. Local harmonic lifting of $F$ by a fourth variable and the ball Poisson formula give holomorphic extensions in the transverse variables by a small multiple of $|z|$ there, sufficient for these shifts. To see the full normal aperture, evolve the data $F,i F_{x_1}$ at this height, with this transverse shift, by the wave equation
$$
                     W_{\tau\tau}=(\Delta_Y+k^2)W
$$
to time $\tau=\Im x_1$. Real cutoffs outside the disks may be used for the evolution. The energy of $|W_\tau|^2+|\nabla W|^2+|W|^2$ on backward disks has nonpositive boundary flux in forward time and remaining derivative bounded above by a constant times that energy. This gives locality, also for negative time by reversal. Cutoff solutions exist by the Fourier formula. The Cauchy–Riemann difference $W_\tau-i\partial_{\Re x_1}W$ solves the same wave equation with zero data by Helmholtz. The transverse Cauchy–Riemann identities follow from the initial holomorphic extensions in the same manner. Thus the continuations agree wherever the same points are evaluated, and are holomorphic.

For explicit control rescale space and time by the scale $\rho_l\asymp |z|$. The disk, collar and time are now bounded with the collar bounded below. On the real collars the lifted harmonic function minus its Taylor polynomial of any fixed degree $m$ has size $O_m(\rho_l^{m+1})$ by smoothness. That polynomial is harmonic, so the same error and every fixed scaled derivative bound hold on smaller complex balls by the lifted Poisson formula. At fourth coordinate zero its polynomial is the ordinary Taylor polynomial of $F$. Evolve the error from the real normal height by the wave equation, using the analytic evaluation of the polynomial as comparison. The polynomial satisfies this equation with residual $O_m(\rho_l^{m+1})$ in scaled coordinates, also in any fixed derivatives, since lower degrees cancel by Helmholtz. Energy applied after finitely many derivatives and Sobolev embedding give the same error at the desired complex points. Analytic substitution of (A1) proves the expansion assertion. This is the elementary imaginary-normal-time argument used in HT **spectrum-germ.md**, §5, here only on strictly smaller fixed sectors.

## 4. Sectorial analyticity of the graph even in exceptional directions

We prove that for some $\psi>\pi/(2\alpha)$ and $b>0$ the actual exposed graph continues holomorphically into
$$
        0<|z|<r_*,\qquad |\arg z|<\psi,\qquad |s|<b |z| .           \tag{A7}
$$
Uniformly on smaller such sets, at $|z|\asymp\rho_l$ it differs from $B_l(z,s)$ by $O(e^{-c n})$. In particular each fixed derivative has the asymptotic Taylor expansion at every fixed order, also on the central generator. We do not initially assume $\mathcal F_v$ nonzero there.

By (A4), the leading homogeneous term of the one-sided jet of $F$ vanishes on the plane $v=0$ in the linearized coordinates. It is a nonzero harmonic polynomial by §2, and its $v$ derivative is nonzero as a polynomial on that plane. Consequently
$$
             \mathcal F_v(z,B_l(z,\sigma z),\sigma z)
                  =z^h(d(\sigma)+O(|z|))                          \tag{A8}
$$
for a finite $h\ge0$ and nonzero polynomial $d$, by (A5)–(A6). On the same annuli the second $v$ derivative is bounded in the smaller tube, by the fixed-order expansion with derivatives or Cauchy applied after subtraction of its first terms.

The composed value has the stronger estimate
$$
          |\mathcal F(z,B_l(z,\sigma z),\sigma z)|\le C e^{-c n}
                                                                    \tag{A9}
$$
for $|\arg z|\le\psi_1$, all small complex $|\sigma|\le b_1$ and $|z|\asymp\rho_l$. Indeed for positive real $z$ and small real $\sigma$ the exact point with $v=H(z,\sigma z)$ belongs to the exposed side, because both $v=O(z^2)$ and $H(v,\sigma z)=O(z^2)$. Thus (A4), (A5) and the bounded first derivative give (A9) there. With $t=z/\rho_l$ the composed function is uniformly bounded holomorphic on a fixed larger sector annulus in $t$ times a disk in $\sigma$ by (A5)–(A6). The constants in choosing (A5) can cover any fixed annular factors. Exponential smallness on the real rectangle propagates to every smaller connected compact set at the cost of reducing $c$. For completeness, on a small box about an interior real point truncate the uniformly bounded holomorphic function at degree $\lfloor\epsilon n\rfloor$. From a real box of radius $\eta$ to its complex box of the same radius the polynomial costs at most $C_3^{1+\lfloor\epsilon n\rfloor}$ by Chebyshev. The Taylor error costs $C(C_4\eta)^{1+\lfloor\epsilon n\rfloor}$. Choose $\eta$ first to absorb the polynomial factor on this error and then $\epsilon$ small to preserve exponential smallness of the given data. Finally a finite chain of overlapping balls and the three-circles inequality along complex lines propagates the estimate to the indicated compact sets.

Take two small positive radii bounding a closed annulus in $\sigma$ on which $d$ has no zeros, with outer radius $< b_1$. On a slightly smaller open annulus (A8)–(A9) give a unique zero within $|z|^{h+3}$ of $B_l(z,\sigma z)$ by Rouché in $v$. The root differs from that center by $O(e^{-c' n})$ by division using (A8) and the second-derivative bound. It is simple and holomorphic in $(z,\sigma)$. Use overlapping annuli in $z$ with adjacent dyadic scales and factors chosen to cover the sector near zero. Adjacent roots agree by (A5) and the same uniqueness disk. The branch $B_*(z,\sigma)$ agrees with $H(z,\sigma z)$ for positive real $z$ and real $\sigma$ in the annulus by (A4)–(A5).

Fix an intermediate radius in the $\sigma$ annulus. Every negative Laurent coefficient of $B_*(z,\cdot)$ about $\sigma=0$ is holomorphic in $z$ and bounded by $C_m e^{-c n}$, since $B_l(z,\sigma z)$ contributes zero to that coefficient. Any holomorphic function in this sector with such a bound vanishes. Indeed $n\asymp |z|^{-\alpha}/\log(1/|z|)$ there. Choose $\alpha'<\alpha$ with $\pi/(2\alpha')<\psi_1$ and substitute $z=w^{-1/\alpha'}$ on a sufficiently far right half-plane. The result is bounded holomorphic there with bound $C e^{-c'|w|}$. If nonzero, choose a real point of nonvanishing strictly inside, map the disk to a slightly smaller right half-plane with center at that point, and normalize the modulus to be at most one. The circular averages of minus its logarithmic modulus are bounded above by the finite central value. Fatou's lemma contradicts this, since on the boundary line the lower bound is $c''/|\theta|-O(1)$ near the angular preimage of infinity.

Hence the Laurent singularity is removable. Cauchy on the intermediate circle fills the disk holomorphically in both variables, with the same exponential comparison inside by the maximum modulus principle. For positive real $z$ the real exposed graph is analytic throughout the small real interval $|s|<b |z|$ by §2, and agrees on an open subinterval, choosing $b$ inside the annulus. This proves (A7) with any slightly smaller angle and proves the stated approximant bound. Fixed derivatives follow by Cauchy on polydisks of radius proportional to $|z|$. The only divisions by a pressure leading term occurred on the zero-free annulus.

## 5. Euler operators that act on arbitrary real analytic germs off the seam

For the set $J$ in §1 define
$$
    P_0^*(w)=\prod_{j\in J}(1-w^2/j^2),\qquad
    P_j^*(w)=\frac{P_0^*(w)}{(w-j)(P_0^*)'(j)}\quad(j\in J).
                                                                    \tag{A10}
$$
The subscript zero labels the annihilator, not a projector. Empty products are one. For every $\epsilon>0$,
$$
      |P_0^*(w)|\le C_\epsilon e^{\epsilon |w|},\qquad
      |P_j^*(w)|\le C_\epsilon e^{Cj+\epsilon |w|}.                 \tag{A11}
$$
Indeed the products converge locally absolutely. For $R=|w|$, the log of the majorizing product is
$$
 \int_0^\infty \#(J\cap[1,t])\,\frac{2R^2}{t(t^2+R^2)}\,dt=o(R)
$$
by splitting at a fixed large threshold and using the density hypothesis. At $w=j$ the derivative factor from the removed zero is $2/j$ in modulus. The factors with indices below $j/2$ are at least one, and those with indices larger than $2j$ have logarithmic loss at most $C\sum_{l>2j} j^2/l^2\le Cj$. The remaining factors with $l\ne j$ have modulus at least $|l-j|/(2j)$. Each distance occurs at most twice, so the loss is at most $2\sum_{a=1}^j\log(2j/a)\le Cj$. This proves the derivative lower bound $e^{-Cj}$. Dividing away from $|w-j|<1$ and using the maximum principle inside gives (A11).

Let $\mathcal E=u\partial_u$ at fixed $s$. For a real analytic function $f$ at any $u>0$ the meaning of $Q(\mathcal E)f$ for $Q=P_0^*,P_j^*$ is the converging series
$$
       \sum_{\ell\ge0} [w^\ell]Q(w)\,
           \left.\partial_\tau^\ell f(e^\tau u,s)\right|_{\tau=0}.  \tag{A12}
$$
In a small complex neighborhood where the arguments are admissible for $|\tau|\le\eta$, the result has sup norm at most $C_\eta$ times the larger sup norm, with additional factor $e^{Cj}$ for the projectors. Indeed the coefficients for $\ell\ge1$ in (A11) cost $(e\epsilon/\ell)^\ell$ by Cauchy on $|w|=\ell/\epsilon$, while the derivatives cost $\ell!\eta^{-\ell}$, so choose $e\epsilon<\eta/2$. The operator is local on analytic germs, commutes with $\partial_s$ and multiplication by functions of $s$, and multiplying its symbol by $w$ acts by one further Euler derivative, by termwise differentiation on smaller neighborhoods. In particular
$$
              (\mathcal E-j)P_j^*(\mathcal E)
                       =P_0^*(\mathcal E)/(P_0^*)'(j).            \tag{A13}
$$
A fixed real compact set within an analytic chart has the estimates with a common $\eta$, however narrow that chart is.

We spell out the exactness argument used twice below. Starting with (A7), form an expression using finitely many fixed derivatives, addition and multiplication, analytic coefficient functions near the origin, evaluation of fixed $s$ derivatives at $s=0$ as functions of $u$, and any finite number of the operations (A12). On a smaller sector and cone each expression differs from that formed with $B_l$ in place of $H$ by $O(e^{-c' n})$ on $|u|\asymp\rho_l$. Indeed Cauchy loses only powers of $\rho_l^{-1}$, while (A12) uses a fixed log-radius inside a larger cone of (A7), small enough at each of the finitely many steps. Annuli with slightly enlarged fixed factors may be used throughout and the final angle kept strictly greater than $\pi/(2\alpha)$. Its fixed-order asymptotic expansion is computed by formal operations with
$$
                   Q(\mathcal E)u^i s^l=Q(i)u^i s^l .
$$
If the resulting formal series vanishes, the expression itself vanishes in a real cone. To verify the exponential estimate required for this last claim, the expression built from $B_l$ is holomorphic on a full complex polydisk about zero with radius an arbitrarily large fixed multiple of $\rho_l$, with polynomial bounds in $\rho_l^{-1}$. This follows from (A5), Cauchy and (A12), taking the initial disk sufficiently large relative to the final annulus and $\delta$ sufficiently small. Its Taylor coefficients through total degree $n-C_4$ vanish, since the truncation is exact through degree $n-1$ and the fixed derivatives cost at most a fixed shift of degree. The geometric tail on a smaller disk thus gives $O(e^{-cn})$. Apply the half-plane argument of §4 on the lines $s=\sigma u$ for all real sufficiently small $\sigma$. This gives the claimed real cone. In particular no formal series of infinite derivatives is interpreted by convergence at the vertex. The operators are only applied off the vertex or coefficientwise to Taylor sections.

## 6. Finite rank after deleting a set of rows

Write $K=P_0^*(\mathcal E)H$ on the connected local exposed chart with $u>0$. The formal matrix for $K$ has rank at most the bound $d_0$ of (A3), since each row in $J$ is killed. Hence all determinants
$$
         \det[\partial_u^{p_i}\partial_s^{q_j} K]_{i,j=0}^{d_0}
                                                                    \tag{A14}
$$
vanish formally, for arbitrary nonnegative orders. In fact formally $K$ is a sum of $d_0$ products of a $u$ series and an $s$ series. By §5 the determinants vanish on a cone and hence everywhere on the connected local analytic exposed side with $u>0$. Denote the maximal size of a nonzero such minor by $d\le d_0$, allowing $d=0$.

We recall the elementary analytic rank fact used here. On every open rectangle inside the chart one has a representation
$$
                      K(u,s)=\sum_{i=1}^d G_i(u)b_i(s)             \tag{A15}
$$
with independent real analytic $b_i$ that can be chosen as $K(u_i,s)$ at fixed interior $u_i$. Indeed at one interior point the Taylor coefficient matrix has rank at most $d$, by the derivative minors. A finite-rank matrix of a convergent bivariate series factors into convergent one-variable series by selecting independent rows and solving for their coefficients on a finite nonsingular minor. Locally the evaluation determinants of size $d+1$ thus vanish. They vanish throughout the product of the rectangle intervals by analyticity in all the independent arguments. The rank cannot be smaller on any open rectangle, since that would make every size-$d$ derivative minor zero there and by continuation on the entire connected chart. Choosing independent evaluation rows proves the fact. For a basis $b_i$ on a connected interval, at any given $s_*$ there are nonnegative integers $q_l$ such that $[\partial_s^{q_l}b_i(s_*)]_{l,i=1}^d$ is invertible. Otherwise a constant combination of the functions would have zero analytic germ. Its inverse defines linear forms $\ell_i f$ using those derivatives at $s_*$, with $\ell_i b_j=\delta_{ij}$. The representation on that rectangle then has $G_i(u)=\ell_i K(u,\cdot)$. The statements have the evident empty-sum meaning when $d=0$.

Use a rectangle centered at a positive $u_0$ and $s_*=0$ within a small real cone $|s|<b' u$, $0<u<r$, from §4. Shrink $b',r$ or the $s$ interval as necessary so that this cone lies in the domain of the $b_i$. More explicitly one can start with the intersection of the original cone and the $s$ interval about zero for the rectangle, which is connected and contains a smaller cone at zero. The same (A15) holds throughout that intersection by continuation, with $G_i$ evaluated at $s_*=0$.

Set
$$
 F_i(u)=\ell_i H(u,\cdot),\qquad
       D(u,s)=H(u,s)-\sum_i F_i(u)b_i(s) .
$$
The $F_i$ are smooth up to $u=0$ by the original smooth wall. They are analytic on the positive interval by §2. Commutation in (A12) gives
$$
                 P_0^*(\mathcal E)D=0.                            \tag{A16}
$$
The same identity holds formally by the fixed-order asymptotic expansion in §5, so $\widehat D$ has only $u$ rows in $J$. For each $j\in J$ equation (A13) gives
$$
                     P_j^*(\mathcal E)D=u^j b_j^*(s)               \tag{A17}
$$
on the cone intersection, integrating along the positive $u$ intervals at fixed $s$. Each $b_j^*$ is analytic near zero with a **common** complex disk and bounds $\le C_5^{j+1}$. Evaluate (A17) at one fixed positive $u$ in the rectangle and apply (A11)–(A12) on its complex neighborhood. On taking fixed-order asymptotic expansions on real rays we see that $b_j^*$ has as Taylor series exactly the formal row $j$ of $\widehat D$. Equality of all bivariate coefficients follows from comparison of the homogeneous polynomials on an open interval of slopes.

It follows that $\sum_{j\in J} u^j b_j^*(s)$ is analytic on a full polydisk and has exactly the jet of $D$. Apply the formal-zero argument of §5 to their difference, treating the convergent sum as one analytic coefficient. Thus, in a small positive cone the actual graph has the exact form
$$
        H(u,s)=\sum_{i=1}^d F_i(u)b_i(s)
                     +\sum_{j\in J} u^j b_j^*(s).                 \tag{A18}
$$
No convergence of the Taylor series of $F_i$ is asserted. Formula (A18) itself defines a smooth function $H_*$ on a full positive half-rectangle up to $u=0$, analytic for $u>0$ and analytic in $s$ even at the axis. By (A3), $H_*(0,s)=0$ for all small $s$. Also $\partial_uH_*(0,0)=0$, so after shrinking $|H_*|\le u/2$ there.

In these coordinates an $A$ wall point is exposed locally exactly when $u>H(H(u,s),s)$, which is equivalent to $u>H(u,s)$ since $|\partial_u H|<1/2$ after shrinking. In fact
$$
 u-H(H(u,s),s)
      =(u-H(u,s))\left[1+\int_0^1\partial_u H(H(u,s)+t(u-H(u,s)),s)\,dt\right].
$$
The side abutting this local crossing is the visible one. For each small $u>0$, start at $s=0$ where $H=H_*$. Continue in $s$ as long as this side is exposed, using real analyticity of the actual graph and $H_*$. It cannot cease to be exposed on the chosen interval by the strict inequality $H_*\le u/2$. Therefore (A18) holds on a positive half-rectangle, and the actual seam contains $\gamma(s)$ on a real interval about zero. Its angle stays perpendicular by §2. Since $\partial_s H(0,s)=0$ there, orthogonality in the frame (A1) gives $\partial_u H(0,s)=0$ there as well.

## 7. Why the exact decomposition passes every finite endpoint

Continue along $\gamma$ in the unbounded parameter direction. Retain the following property locally around each reached parameter.

* The curve is a visible orthogonal seam with the signs of (A1).
* On a positive half-rectangle formula (A18) holds with smooth $F_i$ analytic for $u>0$, local analytic $b_i$, a convergent analytic sum supported on $J$, and $b_i$ a basis of the rows of $K$ as in (A15).

These properties hold at the start and are open. Suppose the first upper endpoint of the interval is some finite $s_0$. The two walls are closed and smooth, so $\gamma(s_0)$ lies on both with the indicated perpendicular normals by continuity. The local common-fluid wedge there is connected after shrinking, since the two defining functions and a seam parameter give local coordinates by transversality. It intersects the preceding visible wedges, hence is still visible. The wall $A$ is thus a graph $a=H(u,s)$ on a full rectangle near $(0,s_0)$ in (A1). It has
$$
        H(0,s)=\partial_u H(0,s)=0\qquad(s_0-\eta<s\le s_0)
$$
by the preceding properties. For $s<s_0$ in this interval all sufficiently small positive $u$ are exposed, with a common upper bound $u_1$ by smoothness. No one-point remainder estimate at $s_0$ is required.

On the incoming open strip $0<u<u_1$, $s_0-\eta<s<s_0$, the analytic function $K=P_0^*(\mathcal E)H$ has rank exactly $d$, by continuation of the derivative minors from any prior overlap. The strip is connected to a fixed positive rectangle about $(u_0,s_0)$ in the exposed region, $0<u_0<u_1$. Choose the basis $b_i(s)=K(u_i,s)$ on this rectangle by §6, hence analytic on an interval $I$ containing $s_0$. On the incoming strip restricted to $s\in I$, the representation (A15) holds with $\ell_i$ now chosen at any $s_*$ slightly below $s_0$ in $I$. Indeed the representation holds first on the positive rectangle, then extends since the coefficients $\ell_i K$ are analytic in $u$ on the whole incoming interval. Choose $s_*$ sufficiently close to $s_0$ that the following bounds also apply.

On the positive rectangle define $D=H-\sum_i(\ell_i H)b_i$. The coefficients in the proposed sparse sum are
$$
         b_j^*(s)=u_0^{-j}[P_j^*(\mathcal E)D](u_0,s).
$$
These have common complex radius about $s_0$ and exponential bounds $C^{j+1}$, by (A12). The disk can include $s_*$: first take a complex neighborhood of a smaller closed real rectangle where $H,b_i$ are holomorphic, then choose $s_*$ in its central $s$ interval. Only the numerical constants and finite derivative orders of the evaluation functionals depend on that choice. Thus $\sum_{j\in J}u^j b_j^*(s)$ converges on a fixed polydisk about $(0,s_0)$, and the claimed identity (A17) for $D$ holds on the incoming strip by (A13), (A15) and (A16).

To identify the sum, use any open overlap around $s_*$ with a prior representation (A18), for small positive $u$. Its old basis and the new $b_i$ span exactly the same space on that overlap. Both are bases for the rows of the same rank-$d$ function $K$ there. Rank is preserved on every smaller open rectangle by the analytic-minor argument. Therefore subtraction of $\sum(\ell_i H)b_i$ removes the whole prior finite-rank term. Applied to its prior analytic sparse sum, that subtraction leaves another analytic sum supported on $J$, as it affects only $s$. On this converging series (A12) gives ordinary coefficient extraction, either by normal convergence on smaller disks in $u$ or by continuity of (A12) on holomorphic germs. Hence its coefficients are precisely the new $b_j^*$ by (A17). We obtain the new (A18) on the overlap and by analytic continuation on a smaller incoming strip extending up to $s_0$.

The coefficients $\ell_i H$ in this new representation are smooth at $u=0$ because they use the original smooth wall at an incoming parameter. The right side defines $H_*$ on a positive half-rectangle about $(0,s_0)$. Its value and first $u$ derivative at $u=0$ are analytic functions of $s$, zero on the incoming interval. They therefore remain zero across $s_0$. After shrinking, $|H_*|\le u/2$ there. Starting now at an incoming $s$ and continuing at each fixed small positive $u$ as at the end of §6 proves (A18) on the entire new half-rectangle. The seam and its angle extend across $s_0$. The $b_i$ remain a basis of the rows of $K$ there by (A15) and continuation of the rank, so all required properties extend. This contradicts maximality.

Consequently the genuine compact wall contains the unbounded image of $\gamma$, impossible. The proof carries the expansion only on the actually exposed side and uses only smooth one-sided limits at the moving seam. In particular it never assumes that the wall or total field is analytic across an unknown endpoint.

## 8. Scope and counterchecks

The theorem rules out the following candidate mechanism at one orthogonal mirror point. Keep all rows in any fixed finite family of tangential functions except for arbitrary rows on a zero-density list of transverse powers. Impose the critical estimate (10) and give the formal seam the indicated noncompact analytic continuation. Even if **all** formal mirror conditions are met, this cannot produce a matched physical pair. There is no restriction whatsoever on how the pair is changed outside the initial graph neighborhood to tune low phases, other endpoint readings, or the whole room spectrum.

Here are ways to distinguish the hypotheses.

1. A finite sum $\sum f_i(u)b_i(s)$ with both sets of formal factors unknown is included. There is no given linear differential equation in $s$. Adding a convergent or divergent series of free $s$ rows at $u^{j}$ for $j=\lceil n\log(e+n)\rceil$, $n\ge3$, is also permitted. These indices have density zero while their reciprocal sum diverges. In particular there need be no fixed finite rank. For a convergent example take
$$
           H=u^2(1+s^2)+\sum_{n\ge3} 2^{-n}u^{\lceil n\log(e+n)\rceil}s^n.
$$
At $s=0$ and small nonzero $u$ the determinant of its Hessian is $4u^2$. In straight coordinates this is an actual nonzero Gaussian curvature test. Thus the rank hypothesis does not amount to a formal developable sheet. A convergent example alone would not check the divergent case; a nonanalytic choice for the first factor with the critical estimate is given separately below.
2. Conversely, the analytic graph $H=u^2/(1-us)$ has independent rows at every transverse power starting at two. It does not satisfy (A3) even after deletion of a zero-density set. In particular the theorem does not apply to every analytic graph or every actual solution of an arbitrary axis-control scheme. For a general smooth graph even (A2) can fail. No closed or unspecified seam is excluded solely by the argument. A closed analytic seam can have a bounded image, where the last contradiction would be unavailable.
3. The use of the specified incident plane is to guarantee a nontrivial real phase on the connected own exterior. Any genuinely nontrivial total supplied by another illumination would allow some nonzero phase. The exclusion is geometric and local-analytic, and is not a purity discriminator between two nonzero experiments. A compact mirror construction with mixed illumination and all the same local hypotheses would likewise be excluded. The actual field property used in (A4) cannot be replaced by prescribing a Neumann condition for a mixed problem on the mirror. The theorem also does not constrain a compact potential placed on top of a regular background without a true zero on the physical graph.
4. For the real mirror diagnostic (1), zero on an open visible mirror patch implies actual matching. The reflected difference is an outgoing homogeneous solution there and on the unbounded common component. Its fixed real phase has zero Cauchy data on the patch by parity, hence vanishes on the component by analytic continuation. A constant-phase outgoing solution is zero there: its real multiple has zero imaginary radial flux on every large sphere, whereas the outgoing far-field expansion gives a positive constant times the squared far-field norm in the limit. Rellich and continuation give zero. The reflection covariance uses $d$ parallel to $\Pi$ and the same fixed unit incident plane. Thus the theorem also rules out (1) under its hypotheses. It does not infer actual equality from a smooth, unrestricted formal jet.

