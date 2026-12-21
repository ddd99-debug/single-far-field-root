# A nonlinear induction at one physical crossing

## Statement of the intermediate result

Use the coordinates and finite start of receiver.md. It is possible on **one** legal smooth solid, for $p=e^{iz}$, $\eta=1$, to have all of the following simultaneously.

1. The mirror mate has just one transverse circle of contact, with positive symmetric difference, connected common exterior and a connected Lipschitz difference room with full Dirichlet multiplicity exactly two at 1. Both phases of the true pressure satisfy (R1).
2. Every real row $J_{ab}=\partial_t^a\partial_s^b\partial_x\Re U_A(P)$ is zero, using fluid-side derivatives. No model values are imposed on the free high-order coefficients.
3. In addition to a fixed finite prefix, there are blocks of **consecutive** pairs of the prompt schedule, with lengths tending to infinity, on which both endpoints are exact zeros of the true real reading. Each prescribed direction occurs infinitely often. For any list of finite block lengths tending to infinity, the lengths can be those on the list. Their starting indices are chosen in the construction and may be very large. The available weight in this result is summable. We make no claim about arbitrary block locations.
4. At an exposed point of the reflected wall the actual total has modulus greater than $1/2$. The far fields differ. This is a physical countertest for inferring a match from the unweighted infinite successes or from the full real jet without the point remainder. We do not use these plates as a candidate after that test.

The induction step applies also from other regular finite starts with the same formal seam and local solvability of the specified finite rows. For the stress version we use *one* start with its own fixed controls and bounds. All further changes near the marked point are on the buried side. We give the cost with stage-dependent constants. The statement does not assert a uniform inverse across jet orders.

## The independent rows in three dimensions

Let $x,t=z-b,s=y$ be the physical coordinates near the marked point. The tangential coordinates of the tangent plane of the wall are $(u,s)$ and the normal is $N$, as in (R1). Reflection exchanges $u,N$. Zero of all $J_{ab}$ is equivalent to zero of the whole jet of $V=\Re(U_A-U_A\circ M)$: the value on the mirror plane vanishes to all orders, the first $x$ derivative has jet twice the specified rows, and the Helmholtz equation determines higher normal derivatives successively. All comparisons are between one-sided jets computed from the corresponding smooth fluids. No continuation across the wall has been assumed.

The formal boundary is the paraboloid $|X|-x=b$ to every order at $P$. The actual surface need not be that paraboloid on either side. For a formal solution with zero boundary trace, the pressure jet through degree $n$ in the two tangential variables determines the field jet through degree $n+1$ and conversely. Indeed in graph coordinates the coefficient of the second normal derivative in the equation is positive, and the zero trace and true normal derivative determine the coordinate Cauchy data. Differentiating successively gives the assertion, with the differences at the first new degree given by the flat homogeneous harmonic Cauchy problem. At each step all reference geometry jets are fixed.

There is a possible extension obstruction: a partial symmetric jet might cease to admit symmetric extensions at higher degree. We verify explicitly that it does not occur for this *formal* wall. Use
$$
 x=(S^2-T^2)/2,\quad (z,y)=ST(\cos\phi,\sin\phi),
 \qquad S=\sqrt b+\xi,\quad T=\sqrt b+\zeta .
$$
Then the wall has formal equation $\zeta=0$, the mirror swaps $\xi,\zeta$, and $(u,N,s)$ at first order are $(\sqrt{2b}\,\xi,\sqrt{2b}\,\zeta,b\phi)$. For $F=\sqrt{ST}\,U$ the Helmholtz equation becomes
$$
 (\partial_\xi^2+\partial_\zeta^2+V(\xi)+V(\zeta))F=0,\qquad
 V(a)=(\sqrt b+a)^2+(\sqrt b+a)^{-2}(\partial_\phi^2+1/4).
$$
This follows by first removing $\rho^{-1}\partial_\rho$ with the square root of $\rho=ST$ and then multiplying the planar Laplacian equation by $S^2+T^2$.

Write $D_c(a)$ for the formal solution operator of
$(\partial_a^2+V(a)+c)D_c=0$, $D_c(0)=0$, $D'_c(0)=1$.
Its coefficients are polynomials in $\partial_\phi^2,c$ and commute. Hence for $j,l\ge0$
$$
 [c^{2j}]\,D_c(\xi)D_{-c}(\zeta)\phi^l
$$
is a symmetric formal solution with zero trace. Its least total degree is $4j+2+l$, with first transverse degree $4j+2$. To see this, a term $c^p\partial_\phi^{2q}$ in one factor requires power at least $1+2p+2q$ by the ODE recurrence. The term of degree $1+2p$ at $q=0$ has coefficient $(-1)^p/(2p+1)!$ for $c^p$. The transverse monomial $\xi^{4j+1}\zeta\phi^l$ therefore has nonzero coefficient and there is no lower total degree.

Conversely at homogeneous degree $d_0$ a harmonic polynomial symmetric under the swap and zero on the tangent wall is zero on both coordinate planes. Decompose by powers of $s$. At its least transverse degree $m$ the coefficient is harmonic in $(u,N)$, hence proportional to $\Im(u+iN)^m$ after imposing zero on $N=0$. Swapping $u,N$ preserves precisely the even degrees $m\equiv2\pmod4$ among the sines also zero on $u=0$. Equivalently the missing mirror-odd factor in the angular coordinates of the question is $\cos(m\pi/4)$. The formal elements above supply each allowed leading term with $l=d_0-m$. Subtract the corresponding leading homogeneous polynomial and repeat at larger transverse degree. This gives a basis including all the three-dimensional corrections forced by the $s$ derivatives. By subtracting the full formal solutions one degree at a time, any partial symmetric field jet satisfying the equation and wall to that order extends formally. In particular at stage $n$ (field degree $n+1$) there are
$$
 p_n=n+1-\lfloor(n+3)/4\rfloor
$$
new real independent rows. Subtract the extension selected linearly from the already symmetric lower degrees, then project the degree $n$ real pressure to a complement of the allowed leading subspace. Denote this map by $F_n$. Extend the linear row definitions to all lower jets by any fixed linear splitting. On changes with zero lower jet, its principal map is a surjective linear map $T_n$ on homogeneous real pressure polynomials of degree $n$. This construction lets every compatible free coefficient respond to the actual plane. The only extra low equations here are the finite start (R1), which includes both phases.

## The actual shape derivative and its scale

On a smooth wall with $\nu$ pointing toward the fluid, a real displacement field $\mathcal X$ induces speed $h=\mathcal X\cdot\nu$. For fixed fluid points the Eulerian derivative $V_h$ of the total is outgoing, solves the homogeneous equation and has whole-wall trace $-h q$. This follows by differentiating the pulled-back variational problem of sector.md, undoing the pullback at fixed interior points, and differentiating the zero trace. There is no incident derivative. In a height chart $N=H(u,s)$ a vertical variation $\delta H$ has $h=\delta H/\sqrt{1+|\nabla H|^2}$, and $dS$ cancels this denominator. Let $G(X,Y)$ be the outgoing zero-wall Green function with $-(\Delta_Y+1)G=\delta_X$, constructed by correcting the free kernel. The outgoing boundary term at infinity cancels in bilinear Green's formula; the outward normal of the fluid along the wall is $-\nu$. Thus
$$
 DL_X[\mathcal X]=-\Re\int_{\partial A} h(Y)q(Y)
                  \partial_{X_x}\partial_{\nu_Y}G(X,Y)\,dS_Y.          \tag{D1}
$$
The observation points and the angle schedule are fixed. At a single stage the parameter chart will include a finite set of old calibration controls and profiles on a shrinking patch.

Let $n\ge2$ be fixed for the moment. Assume the previously imposed finite system is a regular zero in old real parameters $a$ near $a=0$. The old system includes (R1), the complete spectral equations, all $F_j$ for $2\le j<n$ and any previous endpoint equations. The old chart is smooth, with identical full wall jets at $P$. Any earlier local patches at a positive distance from $P$ can be avoided by going to a smaller radius. Use coordinates $Y=(u,s)$ in the tangent plane, with a fixed open disk $B_*$ compactly contained in
$$
 \{1<|Y|<2,\ u<-1/2\}.
$$
In the old wall height chart add
$$
 \delta H(Y)=r^n h(Y/r),\qquad h=\sum_{i=1}^m t_i h_i,\qquad
       h_i\in C_c^\infty(B_*;\mathbb R).                           \tag{D2}
$$
Here $t_i$ are real controls, independent of the physical length variable. The support is on the buried side since $x=(u-N)/\sqrt2<0$ there, with clearance of order $r$ from the other wall. The amplitudes range over any fixed bounded set. The chart is exactly the old chart near $P$ for each fixed $r$. It preserves the seam and its tangent data without adding dependent equations.

A useful precaution is to rescale the old outputs **before** solving for their correction. Choose the old parameters themselves to be the old outputs minus their targets, using an invertible minor. Split $a=(a_0,a_*)$ with $a_0$ the two real entries of $q(P)$ before adding (D2). Set
$$
 a_0=r^n c_0,\qquad a_*=r c_* .                                 \tag{D3}
$$
On every fixed bounded set in $(c_0,c_*,t)$ the old field, without (D2), in scaled coordinates $(X-P)/r$ divided by $r^2$ tends smoothly on bounded charts to $(1+i)Nu$. Indeed the scaled linear term is $O(r^{n-1})$, the quadratic term follows from (R1), and the smooth old solution family controls the Taylor remainder. This convergence holds with two parameter derivatives (the limit is independent of the parameters). We also use these letters $N,u,s$ for the orthonormal scaled coordinates when no confusion results.

We claim that the *change* in the field, after division by $r^{n+1}$, converges in the scaled half-space to the harmonic Poisson extension
$$
 Z_h(N,u,s)=-\frac{1+i}{2\pi}\int_{B_*}
          \frac{N\,Y_1 h(Y)}{(N^2+|(u,s)-Y|^2)^{3/2}}\,dY .         \tag{D4}
$$
The convergence is smooth near zero up to the unchanged wall under flattening, and on interior compact sets disjoint from the support. It holds with two derivatives in the bounded parameters of (D2)–(D3). The change at any fixed old observation away from the patch, including fixed field derivatives at interior points, is $O(r^{n+3/2})$. We give details because source multiplication by the *true* pressure and control of nonlinear interactions matter here.

Pull the new solution back to the old domain by the vertical translation (D2) times a cutoff in $(N-H(Y))/r$ equal to one at zero and supported in a fixed scaled collar. The map differs from the identity by $O(r^n)$ with first derivative error $O(r^{n-1})$. The difference of the pulled-back and original fields has zero wall value. Its equation in the fixed enclosing ball has right side the negative form difference applied to the old field. In the support of volume $O(r^3)$ that field is $O(r^2)$ with gradient $O(r)$, and the coefficients of the form difference are $O(r^{n-1})$. Hence the right side is $O(r^{n+3/2})$ in the energy dual. The inverses are uniformly bounded by a norm-small perturbation of the old inverses. This gives the asserted energy bound and the fixed-point estimates away from the support by local regularity. For parameter derivatives one may first identify the old domains by smooth maps equal near the marked point to the height difference with a fixed collar cutoff. All old height differences and their parameter derivatives are flat at zero. In these coordinates the moving support has the same scaled smooth bounds; the form differences and their derivatives up to any fixed order are $O(r^{n-1})$ and the differentiated old fields obey the same size estimates. Differentiation of the inverse, whose coefficient derivatives are bounded, proves the same energy bound through two parameter derivatives, and through three if needed for compactness.

After scaling and division by $r^{n+1}$ the pulled-back difference has bounded gradient in $L^2$ and bounded $L^6$ norm on the expanding truncated domain. The latter follows by the fixed-ball Sobolev inequality after zero extension through the old wall. In scaled charts the uniformly elliptic equations have bounded smooth coefficients at every fixed order and smooth bounded right sides in divergence form: the coefficient differences divided by $r^{n-1}$ have this property, the remaining factor is the scaled old solution divided by $r^2$. Ordinary local estimates including zero Dirichlet boundary estimates give smooth compactness. This holds also after differentiation in the parameters, using the undifferentiated estimates first. Write $X_h$ for the limiting scaled displacement field, $h$ times the normal coordinate direction with the collar cutoff, and $U_2=(1+i)Nu$. Subtract $X_h\cdot\nabla U_2$ from any limit of this pulled-back difference. The result is harmonic in the open half-space: on compact interior sets this is the ordinary fixed-point difference, by Taylor expansion undoing the pullback. Its boundary trace is $-(1+i)u h$, and it still has finite gradient energy and finite $L^6$ norm. The unique such solution is (D4). Indeed the difference from that Poisson solution extends oddly across the plane to a globally harmonic $L^6$ function, which is zero by the mean value bound. The same limit and derivatives follow by compactness with higher parameter derivatives and uniqueness. In the unchanged charts no subtraction term is present. This also derives the sign independently of (D1). In particular the degree $j$ pressure terms change by
$$
 r^{n-j}\big([\partial_N Z_h(0,\cdot)]_j+o(1)\big),                \tag{D5}
$$
where brackets mean the homogeneous Taylor component in the tangent variables. The normalizing graph metric tends to the flat one in scaled smooth norms. Formula (D5) applies to $j\le n$ and includes two parameter derivatives with the scales in (D3).

The change in the three full spectral entries is $o(r)$ with the same derivatives. To check the borderline case $n=2$, pull back the old room with the localized map on its inner face, taking the identity on the outer face. More precisely the map from the old room to the new one agrees with the height change at the buried part of the $A$ wall and is cut off a small fixed multiple of $r$ into the room. It is the identity away from that collar. The reflected patch is at $x>0$ strictly inside $A$, hence does not move the boundary of $Q=MA\setminus\overline A$. The uniform angular separation on the support ensures such a collar fits. The supports of the changed coefficients lie in shrinking neighborhoods of $P$. The coefficients change in $L^\infty$ by $O(r^{n-1})$ as do all fixed parameter derivatives in the chart. For a selected old resolvent solution on the contour with a fixed smooth reference input, this form difference applied to the solution is $o(r^{n-1})$ in the dual: the old solution has vanishing local $H^1$ norm on the shrinking support, uniformly by compactness of the old solutions in $H^1$. This applies to each fixed parameter derivative and contour point, uniformly on the compact contour. The old family is identified by smooth maps also for the room; one may choose maps flat at $P$ relative to the identity by solving the two height constraints in the transverse coordinate chart. Invert the perturbed form by a small operator perturbation on the contour. Subtraction and differentiation now give $o(r^{n-1})$ in $H^1$ for the changes of the projected reference vectors. The explicit energy and mass integrals on these vectors change by the same bound. In making this comparison define the room matrix in the transported frame obtained by projecting the same fixed reference vectors after pullback; no differentiation of an arbitrarily rotating basis is needed. After normalization this proves the assertion.

## Eliminating the entire old system

Divide the old pressure value row by $r^n$ and all other old rows by $r$ in the coordinates (D3). On bounded parameter sets the resulting map is
$$
 (c_0,c_*)+B h+o(1)
$$
in $C^2$, with fixed finite linear $B$. Indeed only (D5) at $j=0$ for the first group and at $j=n-1$ for the other group can survive. The endpoint and spectral changes obey the smaller bounds above. For any fixed bounded ball of $t$ choose a sufficiently large ball of $c=(c_0,c_*)$. Persistence or the uniform contraction solving for $c$ gives $c(t)=-B h+o(1)$ in $C^2$. This is an exact old-system chart, with $a=O(r)$ including its first two derivatives. In particular $q(P)=0$ before the new motion up to an error $O(r^n)$, a condition that would be lost by replacing all controls indiscriminately by $O(r)$.

On that chart
$$
 F_n^{\rm new}=F_n^{\rm old}+T_n\big([\partial_N\Re Z_h(0,\cdot)]_n\big)+o(1),
                                                                    \tag{D6}
$$
with the same $C^2$ convergence, where “old” on the right means the original member at $a=0$. For a new point $P+r\ell e_\lambda$ with $\ell$ near one, its scaled real reading has the form
$$
 r^{-n}L_{\rm new}(P+r\ell e_\lambda)
 =\ell^n A_\lambda
 +\mathcal R_n(\partial_x\Re Z_h)(\ell e_\lambda)+o(1).             \tag{D7}
$$
In this formula $\mathcal R_n$ subtracts the mirror Taylor polynomial through degree $n-1$ at zero before evaluation, and $A_\lambda$ is the original degree $n$ coefficient in that direction. The scaled $\partial_x$ on the right is $(\partial_u-\partial_N)/\sqrt2$. To verify (D7), the *new* reading's Taylor polynomial through $n-1$ vanishes by the exact old rows. Apply the subtraction to both the old smooth family at $a$ and the scaled change (D4); the former has uniformly bounded higher derivatives so only its limiting degree $n$ term remains. The formula holds with every fixed finite number of length derivatives near one and two parameter derivatives. Thus clustered readings must be tested as divided differences, not treated as independent copies of their common limit.

## Why the limiting matrix is onto

The row kernels in (D6) are independent functions on $B_*$. After division by the common never-zero $Y_1$ there, they are selected combinations of the derivatives of order $n$ of $|Y|^{-3}$. All those derivatives are independent. For example decompose their homogeneous differential polynomial over $\mathbb C$ into the basis $(\partial_1+i\partial_2)^k(\partial_1-i\partial_2)^{n-k}$. Acting on $|Y|^{-3}=(z\bar z)^{-3/2}$ locally gives distinct angular characters times nonzero constants at the same radial power, using complex derivatives with $z=Y_1+iY_2$. The projection $T_n$ is surjective.

Add any finite list of distinct angles in the prescribed interval and the evaluation and successive length derivatives through any fixed finite multiplicity at $\ell=1$ in (D7). They remain independent together with (D6). In the complexified tangent source plane put
$$
 (N_\lambda,u_\lambda,s_\lambda)
   =(\cos\lambda/\sqrt2,\cos\lambda/\sqrt2,\sin\lambda),\quad
 Q_{\lambda,\ell}(Y)=|Y|^2-2\ell(u_\lambda Y_1+s_\lambda Y_2)+\ell^2 ,
$$
where $|Y|^2$ now denotes the bilinear polynomial. Each $Q_{\lambda,1}=0$ is a smooth irreducible conic, since its translated quadratic has nonzero constant $N_\lambda^2$. These conics are distinct, and none is a component of $|Y|^2=0$. The singular part of the kernel before the Taylor subtraction is $\partial_x(N Q^{-3/2})$ evaluated at $(N,u,s)=\ell(N_\lambda,u_\lambda,s_\lambda)$. Its highest singular coefficient on that conic is a nonzero constant times $N_\lambda Y_1$, since $\partial_x Q=-\sqrt2 Y_1$ on the mirror. The $d$-th length derivative has highest exponent $-5/2-d$ with additional factor a nonzero constant times $(\partial_\ell Q)^d$ there. None of the indicated linear factors vanishes identically on the conic. Taylor subtractions have singularities only on $|Y|^2=0$.

Any linear relation valid on the real open disk continues as a local analytic identity along paths avoiding this finite union of algebraic curves. Such paths to a punctured neighborhood of a generic point of any selected conic exist, for instance via complex lines avoiding the curves except at finitely many points. Continue the square roots along the path and approach that point transversely. The highest exponent present for that conic cannot be canceled. Descend the exponents and then apply the previous pressure argument. This proves real linear independence, without assuming any complex physical sources. Testing against real smooth profiles supported in $B_*$ therefore gives a square invertible matrix on some finite family $h_i$: the image is a subspace of a finite real space with zero annihilator.

## Exact blocks on the actual schedule

At stage $n$ let $k_n$ be the requested finite length. Take $J$ a sufficiently large power of two, larger than $2 k_n$ and all earlier indices. For $1\le i\le k_n$ take both endpoints of $j=J+i$. The direction of $j$ is exactly that of $i$. Choose
$$
 r=\tau(2J),\qquad \ell_{i,v}=\tau(2(J+i)+v)/r,\quad v=0,1 .
$$
All scaled lengths tend to one, and within each ray they are distinct. For fixed stage their pairwise gaps are comparable with $r^3$, by differentiating $\tau$. Within each ray replace successive scaled readings (D7) by their Newton divided differences in $\ell$, including the initial value. Their common zero is equivalent to zero of all the supplied readings. By the integral formula for a divided difference (iterate the fundamental theorem of calculus on the simplex), these rows converge in $C^2$ of the profile parameters to the corresponding length derivatives divided by their factorials. This uses precisely the length derivative convergence in (D7), with no precision loss from nearly equal nodes in the proof.

Thus the new equations consisting of (D6) and these divided differences, in the **exact old chart**, have form
$$
 b_n+M_n t+o(1) \quad\text{in } C^2
$$
on each fixed bounded ball, where $M_n$ is a square invertible real matrix of the limiting kernels just proved. Both the old-chart solution and these estimates hold on the ball of radius $2+2\|M_n^{-1}\|(|b_n|+1)$ by taking $r$ sufficiently small after fixing $n,k_n$ and the profiles. A quantitative version is useful. Around $-M_n^{-1} b_n$ take a ball of radius one. Require the error and its first two derivatives there to be less than $1/(8(1+\|M_n^{-1}\|))$. The contraction from illumination.md then solves the exact equations with an invertible derivative and quadratic remainder at most $\|t-t'\|^2/(16(1+\|M_n^{-1}\|))$ after linearization at $t'$. The old corrections stay $O_n(r)$ in their old coordinates, and the shape remainder from their reparametrization is bounded by $C_n r\|t-t'\|^2$ on that chart. The added graph has $C^a$ norm at most $C_{n,a}r^{n-a}$ for every fixed $a$. Constants include the chosen profiles, length, receiver and previously calibrated family. Regularity for the next stage follows from the invertible old block and this invertible reduced block, undoing all nonsingular rescalings and divided differences. The proof selects a finite $J$ at each step and does not allow the body to grow with it.

## Actual gain, dual distance and weak signs

Here is more detailed cost accounting for one extra row in such a block. It also specifies a norm for which the row comparison has two-sided bounds. Use as coordinates on the finite family the pre-motion old outputs scaled as in (D3) and the profile coefficients $t$, with the Euclidean norm on parameter velocities. These give a norm on the associated real normal speeds: the derivative of the complete equations in these parameters is invertible in the stated neighborhoods for small $r$, so no nonzero velocity has zero normal field. This is a stage-dependent, explicitly parametrized norm. Its physical $C^a$ consequences are the bounds above. Retaining old outputs, $F_n$ and any earlier rows in this block restricts the tangent to the kernel of their differentials. The gain in an independently scaled new divided-difference coordinate is between two strictly positive finite constants depending only on this stage, uniformly for all sufficiently large choices of $J$. Indeed the full rescaled differential and its inverse are bounded: first use the old block in the $c$ variables, then the reduced $M_n+o(1)$ in $t$. For this comparison the new differences need only be differentiated **on** the old constraint chart. Equivalently extend them constantly in transverse old output coordinates; adding multiples of retained rows changes no gain. The coordinate changes from $(c,t)$ to (scaled old outputs, $t$) have bounded derivatives and inverses. The dual distance statement for any differential row $b'$ is
$$
 \sup_{\|v\|\le1,\ DF\,v=0}|b'v|
   =\inf_\lambda\|b'-\lambda DF\|_*.
$$
In the chosen norm this is orthogonal projection onto the kernel. More generally a norm-preserving Hahn–Banach extension from the kernel gives the equality for finite retained rows on a real normed space. The upper estimate follows by the bounded row norm in the reduced chart, the lower by applying the bounded inverse to a coordinate vector. Rank alone would not give the bounds after rescaling.

Suppose $d_0$ length nodes on this same direction in the current block are retained at exact zero, and the other retained nodes on that direction are from earlier fixed stages. Use $w=2j+v$ for the new endpoint and let $B_{\rm old}$ be the finite half-plane Blaschke product over these retained nodes. Each earlier-stage factor tends in modulus to one at the new node. Each current-block factor is comparable to $r^3$, as is each corresponding scaled length gap. With previous values zero the undivided new value equals the divided difference times the product of its scaled length gaps, and exactly the same identity holds upon tangent differentiation. Therefore, writing $g=f(\tau)/(1+w)$ as in sector.md, for the restricted family,
$$
 \left|\frac{g(w)}{B_{\rm old}(w)}\right|\le C_n r^{n+3},
 \qquad
 c_n r^{n+3}\le
 \sup_{\|v'\|\le1,\ DF\,v'=0}
 \left|\frac{Dg(w)[v']}{B_{\rm old}(w)}\right|
 \le C_n r^{n+3}.                                                \tag{D8}
$$
Here $v'$ denotes a parameter velocity. The result uses $1/(1+w)\asymp r^3$ and exact zeros at fixed endpoints. The letter $F$ in this formula includes all retained constraints, in particular the full spectral conditions. The constants for earlier-stage products may be made uniform in the current $J$ by enlarging its threshold. The same scaling is explicit before division, with the extra $r^{3d_0}$. If needed, the quotient of the first variation is genuinely holomorphic after division: the derivative field with smooth boundary data has the usual exterior Green representation on the real smooth wall, and its layer potentials extend along the same strict sector, with at most extra polynomial growth. Zeros at the retained real points are removable after division. No uniform $H^\infty$ bound on its derivatives is assumed in (D8).

In particular this estimate is not a claim that the row price tends to zero in profile coordinates. To exhibit a nonzero price on an actual material, operate in the regular inverse chart about the simultaneous zero, retaining all earlier rows and prescribing the scaled next divided difference to be a fixed small real $\epsilon\ne0$. The same contraction bounds on a smaller ball give an actual material at this value, and the left side of (D8) is then comparable to $|\epsilon|r^{n+3}$. Its linear price $|b|/G$ lies between $c_n'|\epsilon|$ and $C_n'|\epsilon|$, and the nonlinear chart returns to exact zero at profile displacement $O_n(|\epsilon|)$ with the stated $C^a$ costs multiplied by $|\epsilon|$. The gain is paid physically by the shrinking graph height and old recalibration, not by a common factor in the quotient. At $b=0$ the row needs no payment. A positive residual with $G=0$ would have no finite linear price, a case excluded here by the row proof. Vanishing $G$ at a zero would in general give no regularity conclusion.

The stronger endpoint equalities also give feasible weak signs in these blocks. For a direct local sign test one can prescribe sufficiently small values of either sign to all endpoints at each fixed finite step: the divided-difference change of coordinates is invertible, so take a cube small enough that its image fits the inverse chart. For example for $m_*$ the largest count of nodes on one ray in this block, a raw-reading cube of radius $c_n r^{n+3(m_*-1)}$ suffices by the gap bound. An opposing choice on each pair has nonnegative oriented readings. At the zero, no nonzero nonnegative combination of the signed rows vanishes on the tangent to the earlier equality system, by the same full-rank proof. The curvature control supplies genuine feasible points; no permanent strictly positive sign margin is used. For the infinite statement take exact zeros on both ends.

## One legal limit and the lost weight

At the finite start choose positive tolerances in a fixed finite smooth norm (large enough to include $C^2$) for embeddings, chart radius, angle margin, compact housing, positive-volume difference, connected topology, spectral isolation and the independent reflected wall test. Existence follows by the transverse chart estimates and fixed-solid continuity above. For instance choose the volume lower bound as half the positive starting volume difference and retain the reflected value above $1/2$. Work in embedding coordinates on a single abstract sphere. At each step keep a bounded control chart as specified above, make earlier changes by moving its finite parameters, and insert the additional height in the common physical coordinates. Earlier supports can be kept disjoint from the new annulus. All old families preserve the same wall jet at $P$. The estimates imply that for each $n$ one can impose arbitrarily small $C^a$ increments for all integers $0\le a<n$, including the old-family correction, by choosing $J$ sufficiently large. There is a minor point about early stages if the fixed tolerance uses order $a\ge n$. Only small $C^1$ is needed for embedding, ordering, volume, spectral isolation and the reflected test: for the latter the variational pullback and interior estimates suffice. For the uniform cone use the $C^1$ tangent slope margin and a common chart, not a small second derivative change. Thus choose summable $C^1$ tolerances from the start, and from step $n$ require also a bound $2^{-n}$ in every $C^a$, $a<n$, decreasing these numbers by a fixed factor as needed. Every fixed higher order has just finitely many initial exceptions, all smooth. After any step the remaining freedom consists of its regular finite old controls and the real profiles on a smaller buried disk. No growth in the number of plates, the diameter or the number of handles occurs. All distances used by the earlier fixed readings have positive clearance in the limit by the uniform cone. We have a convergent sequence in every smooth norm, in particular a compact family formed by the sequence and its limit. The same summability may be imposed throughout the bounded correction balls at each step.

The limit is legal, and all the exact equations persist individually by smooth dependence and the spectral contour argument. At each stage the exposed face is modified only through the original finite design variables, since every new annulus lies on the buried side. Those original variables may be kept in a closed interior box by requiring their increments summably small as well, which is possible by (D3) in each previous finite chart. This retains the exposed-side properties of receiver.md. The reflected test point can be followed in that family. Finally impose $k_n/J\le2^{-n}$ and disjointness of the blocks. For each fixed $m$, $i=2^m$ occurs for all sufficiently large $n$ with the required direction. But $\sum_j1/j$ on the selected intervals is finite, even summed over all directions. If all passing intervals of some subset of directions accumulated with divergent weights on a set of angles having an interior limit, sector.md would contradict the independent reflected test. In fact, by tail.md this compact family cannot even pass arbitrarily late *complete* dyadic blocks. Continuity and compactness give a strictly positive infimum of the complete mirror far-field norm since the full-wall test remains separated.

In this proof (10) means the following estimate in tangent graph coordinates at $P$, with one constant $C>0$, on one fixed disk for all integers $N\ge1$:
$$
 |H(Y)-T_{N-1}H(Y)|\le C^{N+1}\sqrt{N!\,(\log(e+N))^N}\, |Y|^N.     \tag{10}
$$
Here $T_{N-1}$ is the Taylor polynomial at zero through degree $N-1$. Put $r=|Y|$ and $N=\lfloor c/(r^2\log(1/r))\rfloor$. For all sufficiently small $r$, $N\ge c/(2r^2\log(1/r))$ and $\log(e+N)\le3\log(1/r)$. With $N!\le N^N$ the bound is at most $C(C\sqrt{3c})^N$, hence at most $C2^{-N}$ if $c$ is small enough. The convergent paraboloid graph has Taylor tail bounded by $C_0(C_0 r)^N$ on a smaller disk by analyticity. Its jet is identical to this wall's. Thus (10) would force a bound $C'\exp[-c'/(r^2\log(1/r))]$ for their difference. Along the positive meridian $r$ is comparable with $v$ by the immersion and the difference has a lower bound $c_0\exp(-1/\sqrt v)$ by the nonzero normal component proved in receiver.md. This contradicts the forced bound. Only this direct proof of failure of (10) on the constructed body is used here. Neither the fixed-stage $o(1)$ errors nor the constants in (D8) supply the simultaneous critical estimate. The mechanism proves a nonlinear physical all-orders result with a specific loss.
