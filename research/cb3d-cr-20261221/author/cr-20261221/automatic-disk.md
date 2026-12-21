# A test of every completion using one smooth chamber with critical sampling

## AD1. What is automatic and how to use it

Use the one-room right-angle mirror geometry in the statement. The two faces of the envelope are fixed and $\Sigma$ is connected. No analyticity is assumed, even on the open surfaces. The seam can be any smooth embedded closed curve in the mirror plane. By a completion we mean any admissible choice of the interior wall giving that same one-room exterior and the prescribed smooth join; take the same side for $Q$ throughout.

On $\Sigma$ near the seam take coordinates $(u,y)$ where $y$ is nearest seam arclength and $u$ is the projection onto the inward unit conormal of the surface at that seam point. This is a smooth collar by the inverse function theorem. In **one** completion (called the probe), suppose there are two fixed real Dirichlet modes $w_1,w_2$ of its room at one. For each $l=1,2$ use the actual discrepancy
$$
              d_l(u,y)=g_l-\partial_\nu w_l .
$$
No normalization or basis restriction is needed. Suppose on a dense set of $y$ (allowed to depend on $l$) the sum of the positive zero radii of $d_l(\cdot,y)$ tending to zero, weighted by multiplicities in $u$, diverges. Identity on a short interval $(0,\epsilon)$ counts. In particular it suffices to have exact simultaneous equality on disjoint complete graphs at distances comparable with $r_i\downarrow0$ with $\sum r_i=\infty$. The graphs can also be replaced by disjoint winding curves at these distances since they meet every meridian.

**Theorem AD.** Under these hypotheses one of the following holds.

* Both full equalities on the probe hold, and the probe itself gives a counterexample to complete three-dimensional CB.
* There is no matching completion of this envelope, even with a different interior wall and no restriction on its spectrum.

In particular **one** nonzero discrepancy at **one** open point of this probe decides against every completion. The alternatives use no bound whatsoever on the norms of the wall sequence that might have been used to construct the probe. A further sufficient condition for the first alternative, when the open face is analytic, is the tangent disk condition (PD.1) locally along the seam with a common radius and smooth parameters, as in PD for the circle. Below we need only a local version to prove the dichotomy even without analyticity.

The proof includes an automatic continuation fact at a putative match. On some open subarc of **every** open seam arc, the exposed graph has a bounded holomorphic continuation in $u$ to
$$
                 \Re u>D|u|^2,\qquad |u|<r_*,                 \tag{AD.1}
$$
of order $O(|u|^2)$, with all fixed real arclength derivatives of the same order after arbitrary fixed shrinkages. There are full smooth power expansions in that region. Neither a nonzero second-order coefficient everywhere nor a finite angular rank is required. The estimate follows from the single actual smooth wall of a hypothetical match. This fact is used for a **different** room; a conormal of its own exterior field is never substituted for $g_l$.

## AD2. A true field at an arbitrary order of vanishing

Suppose some completion $A'$ matches. By exterior uniqueness, Rellich and continuation in $E$, $W=U_{A'}$ agrees there with $Z$ and is zero on $\Sigma$ within its own fluid. It is smooth up to the entire physical boundary of $A'$, whose nearby part consists of $M\Sigma$ and the buried wall of this completion. In particular the two sets of jets in this proof come from a single ordinary smooth field. Let $V=\Re W$, which cannot be identically zero because its incoming plane projection takes value one on arbitrarily remote planes, with outgoing correction tending to zero. It has finite order at every point of that smooth boundary.

Indeed, suppose that $V$ were flat at a boundary point. Lift to the harmonic function $e^\tau V$ in four dimensions and use smooth boundary normal coordinates on the product cylinder, orthonormal at the point. Odd reflection of the lifted function and even reflection of the density-weighted inverse metric $A$ give a weak divergence form equation across the plane, because the metric has zero mixed normal entries and the fluxes agree. The matrix is Lipschitz and $A(0)=1$ in matrix notation. Below are details of the elementary frequency bound so that no boundary analyticity assumption enters.

Use $v$ for this real reflected function, $n=4$, and set
$$
 \mu=\hat x^t A\hat x,\quad X=Ax/\mu,\quad
 H(r)=\int_{\partial B_r}\mu v^2,\qquad
 D(r)=\int_{B_r}\nabla v\cdot A\nabla v .
$$
Here $\mu=1+O(r)$ has bounded derivatives, $X=x+O(r^2)$ has derivative $\mathrm{Id}+O(r)$, and $X\cdot\hat x=r$. Neither $D$ nor $H$ can vanish at a small radius by the equation, oddness and nontriviality in the connected exterior. The identities
$$
 \begin{split}
 H'&=((n-1)/r+O(1))H+2D,\\
 D'&=((n-2)/r+O(1))D+2\int_{\partial B_r}(A\nabla v\cdot\hat x)^2/\mu
 \end{split}
$$
hold for almost all radii. For the first use $D=\int_{\partial B_r}v A\nabla v\cdot\hat x$ and integrate the tangential term by parts on the sphere; the tangential part of $A\hat x$ is $O(r)$ with bounded surface derivatives. For the second integrate the divergence of $X(\nabla v\cdot A\nabla v)-2(X\cdot\nabla v)A\nabla v$. The bulk term is $(n-2)D+O(rD)$ by the derivative estimates. These integrations hold on the two smooth halves with matching interface fluxes, or by local $H^2$ regularity. Weighted Cauchy gives $(\log(rD/H))'\ge-C$. Thus $rD/H$ is bounded above as $r\downarrow0$, and integration of the first identity gives $H(r)\ge c r^K$ for some finite $K$. This contradicts flatness.

Let $\Gamma(y)$ be the seam in arclength and use the orthonormal normal frame $e_u(y),e_a(y)$ given respectively by the inward surface conormals of $\Sigma,M\Sigma$. In real coordinates
$$
                X=\Gamma(y)+u e_u(y)+a e_a(y)
$$
the interface is $a=H(u,y)$, $u>0$, and the physical wall is $u=L'(a,y)$ for signed $a$, with fluid $u>L'(a,y)$. A prime on a graph here labels the matching completion. Both graphs start at degree at least two. The same frame applies to the probe with a different $L$ for $a<0$ and identical $L$ for $a\ge0$.

On any open subarc take the least transverse degree $j$ of a nonzero Taylor coefficient of $V$ anywhere on that arc. This exists since otherwise all transverse and hence all mixed jets would vanish. Lower coefficients vanish identically there. Since the normal plane has the Euclidean orthonormal metric at $u=a=0$, the degree $j$ homogeneous part is two-dimensional harmonic by the equation, taking degree $j-2$ for $j\ge2$. It vanishes on the two axes by the two zero faces. Consequently $j$ is even, at least two, and the term is
$$
       P_j(u,a,y)=C(y)\big((u+ia)^j-(u-ia)^j\big)/(2i).
$$
On a smaller arc with compact closure in the first we have $|C|\ge c_0>0$. For every finite order the jets and remainders are uniform there. We will use a subarc of this type.

## AD3. A complex neighborhood from a shrinking real box

Fix a large number $K$. For $z$ in (AD.1) write $r=|z|$, $t=\Re z$. We continue the field at $u=z$ also in the independent variable $a$ for $|a|<2K r^2$, taking $D$ sufficiently large depending on $K$. We give estimates to all fixed orders. No continuation across the real physical boundary is presumed.

At the chosen seam point take the four-dimensional harmonic lift as above. Use the true fluid cylinder cut by the ball of radius $8r$ centered at the lifted point. For complex target $(z,a,0,0)$ in the orthonormal frame at that point (last two coordinates are tangent to the seam and the lift coordinate), use Green's formula with the harmonic kernel in four variables. This kernel is a constant times the reciprocal of
$$
                   (z-p)^2+(a-q)^2+h^2+l^2
$$
at a real boundary point $(p,q,h,l)$. On the spherical part the real part of this denominator is bounded below by $c r^2$. On the physical wall, $|p|\le C_1r^2$ by smoothness and its tangent plane. If $|\Im z|< t/2$, the real part is at least $c t^2$ by $t>Dr^2$. Otherwise the imaginary part has magnitude at least
$$
             2|\Im z|(t-C_1 r^2)-2(8r+2Kr^2)2Kr^2
                        \ \ge\ c r t
$$
for $D$ sufficiently large. In the first case $t\asymp r$, as used in the first estimate. Thus all kernel bounds and any fixed finite derivatives cost at most fixed powers of $1/r$. Green's two boundary terms are ordinary surface integrals; the two boundary portions meet transversely and their junction has surface measure zero.

For clarity one may fix the integration radius in a band $r/2<|z|<2r$, using $8r$ as before and increasing $D$. The same bounds hold. Each such connected parameter region connects to the real interior by decreasing $|\arg z|$ at fixed modulus with $a=0$, after contraction in the $a$ disk. On a real open subset the formula gives the actual field. Thus the holomorphic continuations are compatible on overlaps by uniqueness, as is also seen directly on the overlapping bands. Subtract the ordinary harmonic Taylor polynomial of the lift of high degree $N$ at the base point. It is harmonic term by term by smoothness and the interior equation. The same Green formula gives the polynomial exactly, by continuation. The boundary values and first derivatives of the remainder are $O_N(r^{N+1})$ and $O_N(r^N)$. This proves the full asymptotics of the continued field, to each order by choosing $N$ high enough. In particular we can use all the Taylor terms of the original field on the slice where the extra variable is zero.

The construction also gives the expansions after every fixed number of real $y$ derivatives. For instance differentiate the local representation keeping the physical integration surface fixed in a neighborhood of each chosen center, using the varying target in the chosen moving frame. The margins persist locally at each fixed scale and the differentiated formulas agree on overlaps by the same real identity. At the central parameter subtract the fixed Taylor polynomial of sufficiently high degree there before estimating these differentiated formulas. Its derivatives under this change of frame are precisely the finite-jet expansion of the differentiated field to any prescribed lower order by the ordinary chain rule. Uniformity uses only uniform smooth bounds on the smaller arc.

On $|a|\le K r^2$ the leading part of the continued $V$ is $j C(y) z^{j-1}a$, up to the pure $z^{j+1}$ term from the next degree and $O_K(r^{j+2})$. Choose $K$ so large that on the boundary the displayed term dominates all the others strictly, uniformly for small $r$, and so that the real graph belongs to this disk. Hence there is a unique simple root in the disk, which extends $H$ there by holomorphic uniqueness. The derivative $V_a$ at the root is $j C z^{j-1}+O_K(r^j)$. Successive formal solution is unique: a change in degree $m\ge2$ changes degree $j-1+m$ by $j C$ times that change. Equivalently divide by $z^{j+1}$ after setting $a=z^2 A$, to get a uniformly simple equation in bounded $A$ with full power expansions, including derivatives. Finite Taylor substitution and division by the nonvanishing averaged derivative then give actual asymptotic remainders of any order. Differentiation in $y$ gives the corresponding differentiated bounds by the simple-root formula. This proves the automatic continuation claimed in AD1. In particular $H_z=O(|z|)$ on a smaller region by Cauchy's formula with radius comparable to $|z|^2$ after first subtracting a sufficiently long polynomial.

## AD4. Continuation for the two pressures of the probe

Here we supply the localized variant of the pressure argument. Use a box $0<X,Y<R$, $y\in J$ an interval compactly in the arc above. In the exterior and probe room respectively use the real charts
$$
     u=X+L(\sigma Y,y),\qquad a=\sigma Y+H(X,y),\qquad
                      \sigma=+1,-1 .
$$
These have nonsingular Jacobian at the seam and map the axes onto the actual two boundaries. Each of $\Re Z,\Im Z,w_1,w_2$ has finite energy on its side with zero Dirichlet values on the two near sides. Use the weak gradient matrix $A$ and density $m$ of the Helmholtz form in the box, so for the Cartesian Jacobian $J_0$ they are $|\det J_0|J_0^{-1}J_0^{-t}$ and $|\det J_0|$. In complexifying $X$ retain the fixed real orientation sign, without complex conjugations. Only $H(X,y)$ and its derivatives require continuation. Those are available from AD3. The physical frame is evaluated at real $y$ and the other graph at real $\sigma Y$ throughout.

Take $\delta=\kappa\sqrt{t}$, $0<t\ll1$, with $\kappa>0$ fixed sufficiently small and set
$$
 f=\delta\eta(X/t)\beta(Y/(L_0\delta))\psi(y),
 \qquad X\mapsto Z_\lambda=X+\lambda f,\qquad
        |\Re\lambda|<c_0 t/\delta,\quad |\Im\lambda|<1.
$$
Here $\eta,\beta,\psi$ are smooth real cutoffs between zero and one, equal to one near $1$, $0$ and a smaller interval in $J$, with supports respectively in $(1/2,2)$, $[0,1)$ on the half-line and compactly in $J$. Take $L_0$ large. Then $|\nabla_{Y,y} f|\le1/10$ for small $t$, $|f_X|\le C\delta/t$. For real parameters this gives a box diffeomorphism fixing the four distant or lateral sides and preserving the two near faces. On the support $\Re Z_\lambda\asymp t$, $|Z_\lambda|\le C(t+\delta)$ with the AD3 estimates and Cauchy margins of order $t$ if $c_0,\kappa$ are small. Thus
$$
           |A(Z_\lambda,Y,y)-\mathrm{Id}|+
           |m(Z_\lambda,Y,y)-1|\le C L_0\delta
$$
by the orthonormal frame and the first derivative estimates. Every fixed number of derivatives costs at most polynomial growth in $1/t$.

Write $d=1+\lambda f_X$ and $h=\lambda\nabla_{Y,y} f$, and $J_f$ for the triangular derivative with first row $(d,h^t)$ and lower two rows the identity rows. Use
$$
       A_\lambda=d J_f^{-1} A(Z_\lambda,Y,y) J_f^{-t},
       \qquad m_\lambda=d m(Z_\lambda,Y,y).
$$
For $A=\mathrm{Id}$ the transformed matrix has entries $(1+h^th)/d,-h^t,-h,d\,\mathrm{Id}$ in block order. Its real part dominates $c\,\mathrm{diag}(|d|^{-2},1,1)$, a Hermitian inequality since the matrix is complex symmetric. In fact $\Re d=1+O(c_0)$ and $|\Re\lambda|\,|d|\le C c_0$. After weighting the first variable by $|d|$, the first entry of the real part is
$$
     (1+\Re(\lambda^2)|\nabla_{Y,y}f|^2)\Re d
       +2\Re\lambda\Im\lambda|\nabla_{Y,y} f|^2\Im d,
$$
bounded below by $1-1/100-O(c_0)$, and the real mixed block is $O(c_0)$. In these weights the matrix error is $O(|d| L_0\delta)=O(L_0(\delta+\kappa^2))$ since $J_f^{-t}\mathrm{diag}(|d|,1,1)$ is bounded. The real mass stays bounded by the same estimate. Choose $\kappa$ small, then $t$ small. Off the support the operator retains its real smooth coefficients. Taking the box initially small, one-dimensional Poincaré in $Y$ absorbs the mass on $H^1_0$ tests. The resulting inverse has norm at most a fixed power of $1/t$.

Lift the Dirichlet data on the whole box with the actual field. Solve for the correction with zero boundary on the whole box by coercivity. The solution depends holomorphically on $\lambda$ in $H^1$, by the coefficient formulas and local inverse series. It has polynomial norm bounds and agrees with the exact reparametrization for real parameters. This uses no chamber spectral inverse. Its first derivatives at $(t,0,y)$ in the smaller interval are holomorphic with polynomial bounds as well. Indeed on half-balls there of radii comparable with $t$ the boundary is flat with homogeneous zero values. Tangential difference quotients with nested cutoffs, testing with the differentiated solution times the cutoff squared, give estimates at each fixed order with polynomial losses. The gradient terms from differentiated coefficients use lower orders and the differentiated $L^2$ term is bounded by the preceding gradient estimate. The missing second $Y$ derivative follows from the equation since $\Re (A_\lambda)_{YY}\ge c>0$, and further derivatives by increasing normal order. Scaled Sobolev estimates give the point evaluations, obtained as uniform limits of smooth averages for holomorphy.

At such a point the real reparametrization has $f=\delta$ locally. The signed $Y$ derivative there (multiply by $\sigma$) is the physical $\partial_a$ at the graph, since $L_a(0,y)=0$. It suffices to compare these derivatives because on a Dirichlet face $\partial_a=(e_a\cdot\nu)\partial_\nu$ on the solution, with a common nonzero smooth factor. Thus their differences have exactly the prescribed real zeros and orders. They extend to $|\Re z-t|<c_0t$, $|\Im z|<\delta$ by $z=t+\lambda\delta$, with polynomial bounds. These rectangles glue since overlapping ones intersect on a real interval. They cover a disk $\Re z>D'|z|^2$ after increasing $D'$, where the growth is at most polynomial in $1/|z|$.

## AD5. Transfer from a short arc to the whole probe

For each of the indicated dense meridians multiply the difference by $z^N$ for a sufficiently large integer $N$ to obtain a bounded holomorphic function on that disk. If nonzero, take $h>0$ small with nonzero value at $h$. On $|z-h|<h$ divide by any finite list of the zero Blaschke factors with the indicated multiplicities. The supremum bound persists by the maximum principle on circles approaching the boundary. Evaluating at the center gives
$$
 \sum_{u_i<h/2} m_i u_i\le h\log(\mathrm{supremum}/|\mathrm{value\ at\ }h|)
$$
since the modulus of each factor there is $1-u_i/h$. This contradicts divergence. By density and continuity both derivatives agree on an open surface patch.

On a neighborhood of that patch inside the probe room the complex mode $w_1+iw_2$ agrees with $W$. Indeed $W$ is defined on both sides of every open point of $\Sigma$ and has the prescribed data on that surface. Zero extension of the difference across the patch and interior uniqueness give equality. The open set $Q\cap G_{A'}$ has a single component incident to the whole open $\Sigma$ on the room side: join any two surface points along a compact path in the connected smooth open face, cover by fluid balls of $A'$ with a single local side of the probe room and follow the path by a sufficiently short inward offset. Continuation through that component gives equality next to every open face point. It follows that both pressure identities hold everywhere. This step uses no real analyticity of the rest of $\Sigma$.

Finally glue $w_1+iw_2$ to $Z$ along $\Sigma$ in the probe. The traces are zero and the same-direction normal derivatives coincide. This gives a locally finite-energy field by the Lipschitz decomposition, with zero complete physical trace (the seam is surface-null). Every interior test avoids the seam, so Green's formula gives the homogeneous equation throughout the own exterior. The outgoing correction is unchanged, hence uniqueness gives its true total. Reflection gives the second real obstacle's total, equal in the exterior since $Z$ is even by uniqueness. Their full complex amplitudes coincide and the room is nonempty. For any prescribed wave number $k$ and direction $d$ rotate by $P e_z=d$ and scale materials by $k^{-1}P$. Evaluating the fields at $kP^t X$ gives the unit plane and the far-field amplitudes $k^{-1}F(P^t\omega)$ in FF4. Smoothness, all connectivity assumptions and strict positive difference volume are preserved.

This proves the dichotomy. For the sufficient condition mentioned in AD1 in the circular case, the proof PD below uses only the prescribed positive graph and analytic open face, so does not require any matching completion. In the smooth-frame version of that sufficient condition, require (AD.1) with $H=O(|z|^2)$ and its smooth arclength derivatives of this same order on each smaller region. Cauchy's estimate now gives only $H_z=O(\delta^2/t)$ on the deformation support. Replace $\delta$ by $\kappa t^{2/3}$, making the weighted error $O((1+\delta/t)(\delta^2/t+L_0\delta))$ small, as $\delta^3/t^2=\kappa^3$. The continuation thus reaches $\Re z>D'|z|^{3/2}$, with the same divergent-zero test after $z=w-w^{5/4}$ as in PD5. On the analytic open face the conormals are analytic by analytic elliptic boundary regularity for zero Dirichlet data, so equality on a patch extends throughout without $W$. This sufficient test is separate from the automatic estimates under a match.
