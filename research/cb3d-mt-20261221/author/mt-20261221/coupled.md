# A coupled inverse for the two phases of the actual exterior total

We use one real graph displacement to control two consecutive, differently normalized degrees of the two phases. There are two essential issues. The allowable wall jets may change, and the value of the displacement on the tangent plane cannot be replaced by an independent complex function. The one lost row at each step is accounted for on the **actual curved wall**.

## 1. The variables and the one dependent row

Write
$$
             F=\Re U,\qquad G=\Im U-\Re U,\qquad
             j_B(t,s)=(\partial_x B)(0,t,s)
$$
for $B=F,G$, using coordinates $(x,t,s)$ centered at $P$ on the right. In $(a,u,s)$, $M$ interchanges $a,u$. An order denotes total degree, and brackets $[\,]_i$ denote the homogeneous Taylor component of order $i$, with factorials. Taylor identities at $P$ use fluid-side derivatives. Equivalently one may use any smooth extension through a wall to compute the jet. For $B$ satisfying Helmholtz, $[j_B]_i=0$ for $0\le i\le m-1$ is equivalent to invariance of the full jet of $B$ through order $m$ under interchange. In fact $B-B\circ M$ has zero value on the mirror formally and first derivative $2j_B$, so all further derivatives follow by the equation. At each homogeneous degree $n$, the antisymmetric part of a harmonic polynomial in three variables has dimension $n$, via its arbitrary first normal derivative of degree $n-1$ on that plane. The inverse is the finite odd Cauchy series.

Use the graph $a=H(u,s)$ with $H(0)=0$, $dH(0)=0$. In the proof our real and second-phase fields start with $au$ and $aus$ respectively. Throughout the induction $n\ge n_0$, where we can and do take a fixed $n_0\ge8$. Suppose that
$$
               j_F=O_{n-1},\qquad j_G=O_n,                       \tag{D20}
$$
where $O_k$ means vanishing in degrees $<k$. The next independent targets are
$$
 [j_F]_{n-1}=0,\qquad [j_G]_n=0\ \text{except for the coefficient of }t s^{n-1}.
                                                                  \tag{D21}
$$
When these targets hold the omitted coefficient is zero as well. We prove this without imposing any symmetry on the geometry beyond its marked tangent and the mirror operation.

The seam has $u=a=\zeta(s)=H(\zeta(s),s)$, where $\zeta=O_2$, its mirror coordinate $t=\sqrt2\zeta(s)$. At the seam let $p=H_u$, $w=H_s=(1-p)\zeta'$, $Q=B_a$ evaluated there. Differentiating the trace gives
$$
 j_B(\sqrt2\zeta(s),s)=-(1+p)Q/\sqrt2.
$$
After (D21), $Q_F=O_n$, $Q_G=O_{n+1}$, including the latter estimate because the only permitted degree-$n$ term has a factor $t$. Also
$$
 \begin{split}
 B_{uu}&=-2p B_{au}-p^2 B_{aa}-H_{uu}Q,\qquad
 B_{ss}=-2w B_{as}-w^2 B_{aa}-H_{ss}Q,\\
 B_{as}&=Q'-\zeta'(B_{aa}+B_{au}),\qquad
 B_{aa}+B_{uu}+B_{ss}=0 .
 \end{split}                                                     \tag{D22}
$$
Consequently
$$
 (1-p^2-w^2+2w\zeta')B_{aa}
       =(2p-2w\zeta')B_{au}+(H_{uu}+H_{ss})Q+2wQ'.
$$
Dividing by the unit on the left and substituting into $(B_{uu}-B_{aa})/2=\partial_t j_B$ shows that on the seam
$$
             \partial_t j_B=C(s)B_{au}+O_k
                  \quad\text{if }Q=O_k ,
$$
where the same $C(s)$ works for both fields since $w=O_1$. For $F$, $F_{au}(0)=1$ and $\partial_t j_F=O_{n-1}$ there, so $C=O_{n-1}$. For $G$, $G_{au}(0)=0$, so $\partial_t j_G=O_n$ there. But its degree $n-1$ coefficient on the seam is the omitted coefficient, proving the assertion. This calculation applies only after the retained equations are exact. It does not require differentiating a projected equation on an unknown parametrization.

## 2. Exact rank of the joint blow-up

Use the upper half-space $a>0$ and let $h$ be a real smooth rapidly decreasing profile on $(u,s)$ vanishing through degree $n-2$ at zero. Put $f(u,s)=-u h(u,s)$ and
$$
 \begin{split}
 T(a,u,s)&=-\frac1{2\pi}\int_{\mathbb R^2}
         \frac{f(y_1,y_2)}{\sqrt{a^2+(u-y_1)^2+(s-y_2)^2}}\,dy,\\
       F_h&=T_a,\qquad G_h=sT_a-aT_s.                            \tag{D23}
 \end{split}
$$
These are the two harmonic Poisson extensions of $f,s f$, by differentiation of the kernel. The Neumann potential $T$ is smooth up to the plane: in tangential Fourier variables its multiplier is $-|\xi|^{-1}e^{-a|\xi|}$ acting on $\widehat f$, as follows by integrating the Poisson multiplier from infinity. This is locally integrable in two dimensions, and all jets depend continuously on Schwartz data. All coordinates in this section are scaled, and the Helmholtz-to-harmonic limit will be proved in §4.

The polynomials $T_{n+1}=[T]_{n+1}$ obtained this way are exactly all harmonic homogeneous polynomials of degree $n+1$ satisfying
$$
               \partial_a T_{n+1}(0,0,s)=0.                       \tag{D24}
$$
Indeed any degree-$n$ prescribed normal derivative divisible by $u$ is obtained by choosing $[h]_{n-1}$. The remaining freedom is the value of $T_{n+1}$ on $a=0$, an arbitrary homogeneous polynomial of degree $n+1$. It is supplied by profiles supported in any disk of $1<|y|<2$, $y_1<-1/2$. To see this, the order-$n+1$ derivatives of $|y|^{-1}$ are linearly independent there. In the basis $(\partial_{y_1}+i\partial_{y_2})^j(\partial_{y_1}-i\partial_{y_2})^{n+1-j}$ they have distinct angular characters with nonzero coefficients, as is seen on $(z\bar z)^{-1/2}$, $z=y_1+i y_2$. The common multiplier $y_1$ does not affect this conclusion. Harmonic Cauchy extension gives the assertion, including dimension $2n+2$ in (D24).

The linear map from (D24) to (D21) using $F_h,G_h$ has rank $2n$. For this purpose, the omitted coefficient of $j_{G_h}$ equals the corresponding coefficient of $s j_{F_h}$ independently of (D21). Indeed, in the expression for $\partial_t\partial_x=(\partial_u^2-\partial_a^2)/2$ at $a=u=0$, the extra term from $-a(T_{n+1})_s$ is $(T_{n+1})_{as}(0,0,s)=0$. If all retained rows vanish, $(T_{n+1})_a$ and $a(T_{n+1})_s$ are thus symmetric. For the second assertion, apply harmonic Cauchy uniqueness first to the two harmonic polynomials $F_{h,n},G_{h,n+1}$ and then subtract $s F_{h,n}$. Hence
$$
                (T_{n+1})_s=u Z,\qquad Z(a,u,s)=Z(u,a,s)
$$
with $Z$ homogeneous of degree $n-1$. Both $uZ$ and $aZ$ are harmonic. Subtraction of their Laplacian equations after multiplication by $a,u$ gives $a Z_u-u Z_a=0$. Thus $Z$ is a polynomial in $a^2+u^2$ and $s$. For $R=\sqrt{a^2+u^2}$ its equation is
$$
                  Z_{RR}+3R^{-1}Z_R+Z_{ss}=0.
$$
The coefficients of successive even powers of $R$ are determined by the term at $R=0$, a multiple of $s^{n-1}$. This gives at most one dimension. When $(T_{n+1})_s=0$, the derivative in $a$ is an injective map on the resulting two-dimensional space of planar homogeneous harmonics of degree $n+1$, since $u^{n+1}$ is not harmonic. Its symmetric image has dimension at most one by the ordinary angular sine and cosine basis. The kernel therefore has dimension at most two, proving the rank claim by the output count. In particular using annuli **only**, which would suppress the first set of boundary data, would miss rows for $n>2$.

We will append to these rows arbitrary finite lists of mirror readings with length derivatives at distinct rays, all at scaled length one. Use both $j_{F_h}$ and $j_{G_h}$, subtracting their Taylor polynomials through degrees $n-2$ and $n-1$, respectively, at zero before taking readings. On each ray include all length derivatives from zero through any prescribed finite index. They remain independent together with (D21).

Here are details. On the profile disk in the preceding argument the kernels from jets at zero are derivatives of the Newton kernel at the origin or zero. For an observation of scaled length $\ell$ and direction angle $\lambda$ the denominator has quadratic
$$
      Q=a^2+(u-y_1)^2+(s-y_2)^2,\quad
    a=u=\ell\cos\lambda/\sqrt2,\qquad s=\ell\sin\lambda .
$$
At $\ell=1$ these are distinct irreducible complex conics with no component on $y_1^2+y_2^2=0$. Indeed after translation the constant term is nonzero and their homogenized matrices are nonsingular. Before subtraction and after removing the profile multiplier the two kernels are $\partial_x\partial_a Q^{-1/2}$ and $y_2\partial_x\partial_a Q^{-1/2}$ up to the same nonzero factor. Here $\partial_x$ is taken before restricting to $x=0$. After $d$ length derivatives their leading numerators at $Q^{-5/2-d}$ are proportional on the conic to
$$
            a\, y_1(\partial_\ell Q)^d \,(1,\ y_2).
$$
Indeed $\partial_x Q=-\sqrt2 y_1$ at the observation. Thus no nonzero combination of these two leading numerators vanishes identically there. A relation on the disk would continue along complex paths to a generic point of any selected conic, avoiding all other singularities. Such paths exist off a finite union of complex algebraic curves, for instance by using generic complex lines and detours around finitely many intersections. Approaching transversely and descending from the highest order eliminates both coefficients at every order, including in the presence of the subtracted Taylor terms. The joint rank just proved handles the remaining relation.

We may use profiles of the form $h(y)=e^{-|y|^2}p(y)$ with $p$ a real polynomial vanishing through degree $n-2$. Indeed polynomials times this Gaussian are dense in Schwartz space. For detail, the scaled Hermite basis diagonalizes $-\Delta+4|y|^2$ by the raising and lowering formulas, with eigenvalues $4(|j|+1)$ in two dimensions. Completeness follows since an $L^2$ function orthogonal to all polynomial Gaussians has zero entire Fourier transform after Gaussian multiplication by the vanishing of every Taylor coefficient. Iterating the oscillator on a Schwartz function gives faster than power decay of the Hermite coefficients by integration by parts. Multiplication by coordinates and differentiation change indices by one with coefficients $O(\sqrt{1+|j|})$ by the same formulas. This gives convergence in every weighted derivative $L^2$ norm and hence every Schwartz seminorm by Sobolev embedding. Subtract the small finite Taylor error times a Gaussian, correcting the polynomial by the Taylor jet of $e^{|y|^2}$, to retain the exact vanishing. The maps proved onto are continuous in this topology. We therefore fix a finite square invertible list of these profiles for the specified new rows.

## 3. A finite legal start and the new chart

Take the finite base just given using (K8), i.e. the central body and thickened plates with pressure coordinates and spectral controls, including the outer arc modification. In the two-phase induction there is no infinite correction with a fixed flat graph jet. The following specifies exactly which finite coordinates are needed.

* Prescribe the pressure of $F$ through degree $n_0-2$ and of $G$ through degree $n_0-1$ in the $(u,s)$ chart to those of the symmetric regular Helmholtz solutions with leading harmonics $au$ and $aus$, zero on $a=0$. In each case multiply the leading harmonic by a radial power series in $a^2+u^2+s^2$ with constant one, using the equation recursively. The denominators for degree $l$ harmonic and radial power $j\ge1$ are $2j(2l+2j+1)$ by differentiation, so the series converge. The wall at the start has plane jet. Graph coordinates, zero trace and pressure determine the jet through one order above the pressure by solving for the second normal derivative and differentiating the equation. Thus (D20) holds at $n=n_0$.
* Use both endpoint readings for the finite prefix (both real coordinates), the full symmetric spectral matrix and the independent reflected check. The arc construction uses every distinct prefix point in the finite list. Including both points costs just a larger finite list in the independence proof, since they are disjoint from each other and the arc. The two pressure sets are obtained by an invertible real linear change on complex coefficients followed by a projection. Retain the strict margins $>1/2$ on the arc and for the modulus on the independent wall test.

These coordinates have a regular exact solution by the supplied finite construction. After the analytic approximation off $P$ and finite recalibration as there, an entire family near this solution has fixed marked point, tangent and Gaussian flat agreement of the parametrization at $P$ with the affine one from (K8). Fix the positive length parameters and all widths now. No new external control device will be needed.

Suppose at stage $n$ all these equations and (D21) for prior stages and all previous endpoint blocks hold at a regular zero. The physical conclusions in (D20) then follow by §1, provided the initial pressure specifications still determine the claimed starting field jets, which we check. All changes from the finite start have height of order at least $n_0-1$. When the pressure conditions are imposed, changing to that graph from the planar jet affects the trace of a field beginning with $au$ only from order $n_0$ onward, and with $aus$ only from order $n_0+1$. This follows by substitution and the factors of orders one and two in their first derivatives. The conormal data change from orders at least $n_0-1$ and $n_0$, respectively, by the same calculation with one derivative lost. Equivalently compare the specified regular solutions restricted to the actual graph with the prescribed Cauchy data and use the graph recurrence. This verifies the initial statement through the needed degrees at every subsequent exact stage, including the leading terms.

In transported sphere coordinates $(v,w,z_0)$ near the north pole as in (K8), let $Y^\circ=(\sqrt2 b v,bw)$. Use the following additive displacement of the sphere parametrization, with $\mathbf e_a$ the fixed physical direction of increasing $a$:
$$
   r^{n-1} h(Y^\circ/r)\exp[-(1-z_0)^2/r^2]\,\mathbf e_a ,
   \qquad h=\sum_i d_i h_i .                                    \tag{D25}
$$
The profiles are from §2. They make this formula global and analytic on the parameter sphere. The height and every parameter derivative have physical $C^j$ norm at most $C_j r^{n-1-j}$ on bounded parameter balls, for each fixed $j$, and vanish through order $n-2$ at $P$. In the local physical tangent coordinates the leading scaled height tends to $h(y)$, $Y=r y$, smoothly on compact sets because the parametrization derivative is fixed there. Everywhere away from $P$ all fixed derivatives are smaller than every power of $r$. In a fixed small chart, scaled derivatives of every fixed order have a Gaussian bound times a fixed polynomial in $|y|$, since the two tangential coordinates are uniformly comparable to $Y^\circ$, and $1-z_0=O(|Y^\circ|^2)$. These estimates include fixed old family derivatives: the old local tangent projection has identical value and differential at the pole. We use no cutoff creating a flat open part on the actual wall.

In the old finite family take as parameters the old residuals themselves (real coordinates) by an invertible minor. Use the following scales **before** adding (D25), with independent bounded coordinates called $c$:
$$
 \begin{array}{c|c}
 \text{old residual} &\text{scale multiplying the coordinate}\\ \hline
 q_F(P)&r^{n-1}\\
 q_G(P)&r^n\\
 [q_G]_1 & r^{n-1}\\
 \text{all others}&r .
 \end{array}                                                       \tag{D26}
$$
Here $q_B=\partial_\nu B$, $B=F,G$, and all pressure coefficients use the physical chart. The old fields at $P+r X$ divided by $r^2$ for $F$, by $r^3$ for $G$, converge smoothly in scaled coordinates on compact sets up to the wall to $au$, $aus$. This holds with two bounded-parameter derivatives, the limiting polynomials being constant in those parameters. Indeed the value and first pressure scales for $G$ eliminate the lower-order terms after division by $r^3$, the value scale does the same for $F$, and the old smooth finite family controls the remainders. The old graph divided by $r$ in the scaled coordinates tends to the plane.

## 4. The two physical scales, including the radiation coupling

We prove that the leading scaled changes in $F$ and $G$, divided respectively by $r^n$ and $r^{n+1}$, are (D23). At the moving wall a change in a jet is always taken in **physical** coordinates at the fixed point $P$. All convergences in this section hold with up to two derivatives in the bounded $(c,d)$ sets. In particular no reality assumption on the outgoing resolvent is used.

Pull the new problem back by a diffeomorphism equal near the pole to vertical translation by the actual added height times a cutoff in the normal graph coordinate $(a-H(Y))/r$ on the old domain, equal to one at the wall. Off the chart use a smooth collar extension with the same scale, interpolating in a fixed overlap. There the displacement with all fixed derivatives is smaller than every power of $r$. Write the truncated sesquilinear operator of the old problem as $\mathscr A$, with exact outgoing operator, and the change as $\mathscr B$. It is a **real** volume form supported in the collar; the forcing on the outer sphere is unchanged. Its norm from energy space to its dual is $O(r^{n-2})$. More precisely the coefficient changes have scaled smooth bounds $O(r^{n-2})$ with rapidly decreasing tails as in (D25), since one derivative of the displacement is involved. We use energy space $H^1$ with zero inner trace on the fixed truncation, with the old family identified smoothly for parameter differentiation. Local charts can use $Y$ and the signed vertical displacement from the old graph, so rescaling and parameter differentiation preserve these bounds. The old family, including parameters varying old jets, has fixed tangent at $P$ and uniformly bounded fixed-order derivatives before the new motion.

Let $D$ temporarily denote the change of the pulled-back complex field. It satisfies
$$
 D=-\mathscr A^{-1}\mathscr B U_{\rm old}
             -\mathscr A^{-1}\mathscr B D .
$$
The energy dual bounds for $\mathscr B F_{\rm old}$ and $\mathscr B G_{\rm old}$ are $O(r^{n+1/2})$ and $O(r^{n+3/2})$. Indeed the gradients have sizes $O(r)$ and $O(r^2)$ times fixed polynomials in the scaled position on the support, by (D26) and Taylor estimates, and the volume gives $r^{3/2}$ in the norm. The undifferentiated terms are smaller. Gaussian decay allows this argument on the entire chart. The energy estimate and small form perturbation give $\|D\|_{H^1}=O(r^{n+1/2})$, so the second term is $O(r^{2n-3/2})$ in that norm. The same estimates after differentiation follow by the product rule and smooth bounded inverse derivatives of the old family.

For either real input $B=F_{\rm old},G_{\rm old}$ let $D_B=-\mathscr A^{-1}\mathscr B B$. Then
$$
           D=(1+i)D_{F_{\rm old}}+iD_{G_{\rm old}}
                      +O_{H^1}(r^{2n-3/2}).
$$
The imaginary part of each $D_B$ solves a **homogeneous** equation throughout the old local graph chart with zero wall trace, since its volume load is real. Its $C^j$ norm on a smaller fixed chart is bounded by $C_j$ times its energy bound by the local boundary estimates. For parameter derivatives use the flattened equation and differentiate it; extra sources there involve only bounded smooth coefficients and already estimated derivatives of the imaginary part, with the same size. Thus the leakage of $D_{F_{\rm old}}$ into the pulled-back second phase is $2\Im D_{F_{\rm old}}$, of size $O(r^{n+3/2})$ in every fixed scaled smooth norm near $P$ by the zero trace and the factor $r$ gained by any scaled derivative. It is negligible even after division by $r^{n+1}$. The other leakage from the imaginary part of $D_{G_{\rm old}}$ is smaller. This use of the old outgoing inverse takes place **before** estimating the higher-order remainder. A common bound at the first scale would not justify the second one.

Here are details on passage to smooth limits. The energy bound $O(r^{n+1/2})$ gives bounded scaled $L^6$ and gradient $L^2$ for $D/r^n$ by extension through the zero wall and Sobolev embedding; use a fixed outer extension or cutoff. The equation with coefficients of the new pulled-back problem has right side $-\mathscr B U_{\rm old}$, bounded in all local scaled smooth norms after the same normalization and scaling the differential equation by $r^2$. This follows from (D25),(D26) in divergence form. Scaled local estimates with zero trace give uniform bounds of each order on smaller compact sets. For the remainder $-\mathscr A^{-1}\mathscr B D$, the energy estimate just given for the remainder gives scaled $L^6$ and gradient size $O(r^{n-3})$ after division by $r^{n+1}$. Its equation has smooth scaled load of that same order by the bound on $D/r^n$ and the additional factor $r^{n-2}$ in $\mathscr B$. Hence the remainder tends smoothly to zero there. Each of the two linear terms separately has scaled smooth bounds at its own scale by exactly the energy and local estimates with its own load. These estimates hold for fixed parameter derivatives as well, by differentiating the pulled-back equations and proceeding in order, including one more parameter derivative for compactness. They also hold for any fixed larger scaled compact set, with constants depending on the set and the stage.

Take subsequential limits of the respective scaled pulled-back changes. Their $L^6$ norms and gradient energies are finite on the full half-space, by the scaled estimates for the real linear terms at their own scales and local disappearance of the leakages and remainder. Subtract from each limit the derivative of its leading polynomial ($au$ or $aus$) along the limiting scaled vector field of the displacement, namely the vertical field $h(u,s)$ times the collar cutoff. This gives the limits of Eulerian changes at interior points by Taylor expansion of the inverse diffeomorphism, since the scaled coordinate displacement is $r^{n-2}$ times that vector field and the scaled old fields are of orders $r^2,r^3$. The adjusted limits are harmonic by the fixed-point equations in the interior, including after taking the parameter derivatives, and have the respective traces $-u h$ and $-us h$. They still have finite gradient energy and $L^6$ norm. The unique such harmonic solutions are (D23): Poisson extensions of Schwartz data have these bounds by the Fourier formula and decay, and the difference extends oddly to a harmonic $L^6$ function on the whole space. This proves convergence without subsequences, also for the differentiated limits by the same argument (or parameter compactness).

At $P$ the change in the Cartesian jet through each fixed order after scaling has precisely the same adjusted limit. Indeed in the scaled charts, compose the old term with the inverse map, whose first variation is minus the scaled vector field at order $r^{n-2}$, and compose the scaled pulled-back change itself with a map tending smoothly to the identity. This chain rule at the fixed boundary point uses only one-sided jets. The same change formula at positive length near one holds with arbitrary fixed length derivatives. Consequently
$$
 \begin{array}{ll}
 \Delta [F]_j=r^{n-j}([F_h]_j+o(1)),&
 \Delta [G]_j=r^{n+1-j}([G_h]_j+o(1)).                       \tag{D27}
 \end{array}
$$
The differences compare members with and without the motion (D25) at the **same** old parameters. In particular the pressure value and linear coefficient changes have the corresponding derivative scalings (one less power, or two less), since the tangent and second wall derivatives at $P$ do not change in this motion. The leading scaled linear pressure changes come from the normal derivative of (D23); any curvature term multiplying a value change carries one extra power of $r$.

At every fixed old interior observation the change with derivatives is $O(r^{n+1/2})$ by the original energy bound and fixed interior estimates. Also the three spectral entries change by $O(r^{n-2})$. In using this last assertion a fixed choice of coordinates on the room suffices: near the seam identify the two defining heights and seam coordinate by the transverse chart, off it use graph charts as in the finite construction. These changes are $O(r^{n-2})$ in $C^1$, hence form small. For clarity regarding derivatives, use a fixed reference embedding near the current finite solution, take the two defining heights, and solve for the two transverse coordinates at fixed reference seam parameter. The functions being inverted change by $O(r^{n-1})$ with first derivatives $O(r^{n-2})$ and with each further spatial derivative costing $r^{-1}$. In coordinates pulled back by the old family the bounds persist on parameter differentiation: old displacements and their derivatives vanish at $P$, and are bounded by $C|X-P|$ there, absorbing each such loss under the Gaussian bound. The new implicit correction and its derivatives cost at most $O(r^{n-1})$ in value and $O(r^{n-2})$ in first spatial derivative, by implicit differentiation. One may interpolate with the outer chart on a fixed overlap where all changes are smaller than every power. In these coordinates use a fixed contour, project a fixed reference basis and evaluate the matrix of the energy form minus the mass form on its projections, as in the finite argument. The resolvent identity and product rule give the asserted bounds with parameter derivatives. The spectral chart can be kept the same throughout the construction by using small neighborhoods of the initial embedding and the same projected vectors. There is no assumption about following two selected eigenvalues through a multiple crossing.

## 5. Exact old equations, clustered endpoints and costs

Use the pressure and field changes in (D27) for the old rows and divide their residuals by the respective scales in (D26). All these old equations take the form
$$
                   c+B d+o(1)                                    \tag{D28}
$$
in $C^2$ on bounded sets, with a fixed real matrix $B$ at this step. The smallest powers at old mirror rows are $r$ from $[j_F]_{n-2}$ and $[j_G]_{n-1}$. For the initial pressures the largest fitted indices are $n_0-2,n_0-1$, and the exceptional scales for the low pressures are exactly those of (D27). Old endpoints and the spectral equations use the last estimates of §4. For any fixed bounded $d$-ball, solve these old equations exactly by a contraction in $c$ on a sufficiently large ball. The solutions are $c=-B d+o(1)$ in $C^2$ by differentiating (D28). The old unscaled parameters and their first two derivatives there are $O_n(r)$.

Now (D21) changes on this exact chart by the specified jet map in §2 plus $o(1)$, with the initial residual tending to that on the old material at $c=0$, by smoothness and (D27). At points $P+r\ell e_m$ near $\ell=1$ the analogous charts for the new readings are
$$
 \begin{split}
 r^{-(n-1)}j_F^{\rm new}(r\ell e_m)
   &= [j_F^{\rm old}]_{n-1}(\ell e_m)+
                   (1-T_{n-2})j_{F_h}(\ell e_m)+o(1),\\
 r^{-n}j_G^{\rm new}(r\ell e_m)
   &= [j_G^{\rm old}]_n(\ell e_m)+
                   (1-T_{n-1})j_{G_h}(\ell e_m)+o(1).             \tag{D29}
 \end{split}
$$
The notation for points uses just their two mirror coordinates. The old terms on the right are at the exact preceding solution. Here $T_j$ on readings is the Taylor polynomial through degree $j$. Indeed by (D20), now exact on the new material after the old solve, we may subtract these polynomials from its readings. Apply the subtraction separately to the smooth family without (D25) at the recalibrated old parameters and to the change at those same parameters. Taylor's theorem on the first and (D27) and its fixed-point version on the second give (D29), with every fixed number of length derivatives near one and two parameter derivatives. This step avoids dividing a small change of an old pressure or angle by the high power at the new point.

Number the given block lengths starting at $n_0$. For $J$ a power of two larger than $2 k_n$ and beyond all older indices choose
$$
        r=(D+(2J)^{1/3})^{-1},\quad
        \ell_{i,v}=\frac1{r(D+(2(J+i)+v)^{1/3})},
               \quad 1\le i\le k_n,\quad v=0,1 .
$$
The assigned direction of $J+i$ is exactly that of $i$. Within each ray the scaled lengths are distinct, tend to one and have mutual gaps comparable with $r^3$ for this fixed block, by differentiating in the argument of the cube root. Use the Newton divided differences on successive length nodes for **each** of the two scaled readings. Their joint vanishing is equivalent to all the exact endpoint equations. For $j$ previous nodes on a ray the divided difference tends to the order-$j$ length derivative at one divided by $j!$, by the integral formula obtained by applying the fundamental theorem of calculus over a simplex. The convergence holds in $C^2$ of parameters by (D29).

Thus on the exact old chart the combined new system has the form
$$
                      b_n+M_n d+o(1)                              \tag{D30}
$$
in $C^2$ on fixed bounded sets, with $M_n$ invertible by §2. In particular the last system uses only the independent equations in (D21). Take the parameter ball of radius $2+2\|M_n^{-1}\|(1+|b_n|)$, choose the old solve on it, then take $J$ large enough that the error and both derivatives there are bounded by $1/[8(1+\|M_n^{-1}\|)]$. Subtract $M_n^{-1}$ times the equations to contract on the unit ball about $-M_n^{-1}b_n$. The solution is exact with derivative invertible and a quadratic Taylor remainder in the equations bounded by $|d-d'|^2/[16(1+\|M_n^{-1}\|)]$. The parameter displacement of the old solution has quadratic remainder at most $C_n r|d-d'|^2$. The full chart is regular by the two invertible blocks, undoing the invertible divided differences and the rescalings. By §1 even the omitted equation holds. This closes the induction step, without any assumption of a uniform inverse as $n$ grows.

Here is a comparison of residuals with genuine gains after dividing out **the same** factors. At each step use Euclidean norm on velocities of the coordinates $(c,d)$ before recalibration. This induces a norm on the corresponding physical normal velocities since an infinitesimal vector with zero normal velocity has zero differential of every physical equation by the shape derivative and by reparametrization invariance, hence is zero by full rank. For the spectral chart use this statement at an exact doublet: a change of the transported frame differentiates its zero defect matrix to zero. We measure costs on the exact old system, which always includes this doublet. Equivalently use the $d$ norm there with constants of equivalence bounded by (D28).

Consider one reading ($F$ or $G$) after retaining the old rows, (D21), the previous nodes of that coordinate on this ray in the block and any other independent equations in (D30) not involving this new node of that coordinate. Take the next divided difference, and do not include later differences involving it in the retained set. The gain in its scaled coordinate, on the tangent kernel of the retained equations, is bounded above and below by positive constants depending on the stage, uniformly for sufficiently large $J$. For the upper bound use (D30), for the lower apply its bounded inverse differential to the coordinate vector and lift via (D28). This is equivalently the dual distance from the retained span by orthogonal projection. Before dividing out the old zeros the raw reading and its constrained differential include exactly the product of the length gaps from the previous nodes on that ray in this block. This is Newton's formula and its derivative with the previous values fixed at zero. For the finite old half-plane Blaschke product $\mathfrak B$ of the retained zeros of the same coordinate on that ray, each fixed earlier-stage factor tends to one in modulus at the new $w=2(J+i)+v$, and each factor from this block has modulus comparable to $r^3$. Thus for $\mathfrak g_B(w)=j_B((D+w^{1/3})^{-1}e_m)/(1+w)$,
$$
 \left|\mathfrak g_B(w)/\mathfrak B(w)\right|\le C_n r^{d_B+3},
 \qquad
 c_n r^{d_B+3}\le
 \sup_{\|\dot z\|\le1,\ \mathrm{D}R\,\dot z=0}
   \left|\mathrm{D}\mathfrak g_B(w)[\dot z]/\mathfrak B(w)\right|
                    \le C_n r^{d_B+3},
 \qquad d_F=n-1,\quad d_G=n .                                     \tag{D31}
$$
Here $R$ is the retained system and the point is on that system in the stated bounded chart. In particular the order for the actual real reading is $r^{n+2}$ and that for the independent second coordinate is $r^{n+3}$. The normalization is used at the nodes; a larger $D$ chosen at the finite start gives also the usual uniform sector of half-angle $\pi/6$ and the holomorphic projections as above, since the wall tangent is fixed, with a common $C^2$ bound. Division at retained zeros is removable for the first variation by the actual layer representation or differentiation on compact subdomains. No small gain is inferred from a small value alone.

A nonzero-price instance on this same physical chart is obtained by setting the new scaled divided difference to a sufficiently small fixed $\epsilon\ne0$ with all other divided differences and (D21) and the old equations at zero. The contraction works with this shifted target. The residual in (D31) then has modulus comparable to $|\epsilon|r^{d_B+3}$ and its linear price is comparable to $|\epsilon|$. The nonlinear cost to return to zero is bounded by $C_n|\epsilon|$ in the chart, with old physical changes at most $C_{n,j}r|\epsilon|$ and new height at most $C_{n,j}r^{n-1-j}|\epsilon|$ in $C^j$ at each fixed order. At the exact zero of course the residual is zero and the gain stays positive. This is a cost estimate on real profiles with both phases retained, not a claim of a uniform gain for unit velocities in every physical norm.

## 6. One nondegenerate limit

At stage $n$ require the total change in each embedding norm $C^j$, $j\le n-2$, to be at most $\epsilon_*2^{-n}$ with fixed sufficiently small $\epsilon_*>0$. This is possible by (D25), (D26) and the bounded-parameter solution. There is also a common analytic domain off the pole on which to arrange convergence. Use complex local sphere coordinates. The initial analytic parametrizations have holomorphic extensions locally uniform for a small closed parameter box away from the pole: the formulas are (K8) and finite polynomial approximations with smooth real parameters. Use neighborhoods where
$$
               \Re(2 b^2 v^2+b^2 w^2+(1-z_0)^2)>0 .
$$
These cover the punctured real sphere. On each compact subset of these fixed neighborhoods the new polynomial Gaussian term tends to zero faster than any power as $r\downarrow0$ for that step. The changes of the old finite family tend uniformly to zero there by its explicit analytic formula and continuity of its finite parameters. Impose also change $\le2^{-n}$ on the first $n$ compact sets of a countable exhaustion. Finally take the contribution of this block to the sum of $j^{-2/3}$ below $\epsilon' 2^{-n}$ for any preassigned $\epsilon'>0$. These finitely many requirements at each step hold for all sufficiently large powers of two $J$. Set $J_n=J$ and keep every endpoint at its exact physical point thereafter.

The limit is smooth on the sphere and analytic off the pole. Small total $C^1$ change keeps embeddedness, the two legal domains and their connected exteriors, connected room and common exterior, and the single transverse seam by the transverse-chart identification already described. The marked point and tangent stay fixed and the first allowed change of height order is $n_0-1$. Only the orthogonality at the marked point, not an exact global angle constraint, is needed. The initial schedule can use a uniform cone and $D$ for a sufficiently small neighborhood of the central marked graph (all finite point and plate operations occur with that cone clear). A positive lower bound on the symmetric difference follows also by retaining a small closed ball strictly in the initial room. The entire sequence with its limit is in a compact smooth family for this construction. The outgoing solutions converge with every fixed required derivative on the pulled-back charts by the variational and local bounds above. The spectral contour stays separated and its exact matrix condition passes to the limit. Each fixed old finite system therefore passes to the limit, giving all jets and all the stated complex endpoints on **one** material. Since $k_n\to\infty$, each direction occurs on infinitely many blocks. No layer in this argument was driven by additional incident waves in the final experiments.

By making the neighborhoods small retain the strict arc test and the exposed reflected-wall test (using the corresponding transported point). Either test rules out an equal complete far field by reflection and continuation. In particular this example separates even complete complex Taylor matching and the simultaneous exact successes from true matching. Its construction provides no uniform bound of the form (10) on the changed wall jets. For any prescribed frequency $k>0$ and unit $d$, take a rotation $P_*$ sending $e_z$ to $d$ and use $X_{\rm phys}=P_*X/k$. The total is the pullback under the inverse map, the incident coefficient remains one, the outgoing FF4 column is $k^{-1}F_A(P_*^T\omega)$, and vanishing derivatives and the geometry transform by the same similarity. The numerical normalizations in the theorem are in model units.

