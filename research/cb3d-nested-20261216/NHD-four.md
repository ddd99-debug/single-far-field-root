# N-HD. Four Dirichlet cuts, their powers and the actual exterior total field

We use the full three-dimensional spaces, including both materials. All formulas use the ordinary volume form, hence the factor $2\pi\rho$ for axial functions. In the strict setting a pure match would give the common-axis conclusion by differentiating the matching $A$ exterior field along the rotation generator on $B$'s wall, as in R191 and NRL-1. The calculations here do not require a particular topology or an axis regularity hypothesis.

## NHD-1. An exact substitute for a false powers identity

Let $H_D$ be the Dirichlet Laplacian split at all walls in the set $D$, on ambient $L^2(\mathbb R^3)$. Write $F$ for no cut and $AB$ for both cuts. Set $K_D=(H_D+m^2)^{-1/2}$ for any fixed $m>0$. Use
\[
 X=K_F^{-1}K_A,\quad Y=K_F^{-1}K_B,\quad
 C=K_A^{-1}K_{AB},\quad D=K_B^{-1}K_{AB},\quad T=XC=YD .
\]
Here the operator $D$ in formulas is the last one-wall increment. The five operators are isometries by the isometric inclusion of form domains with the same mass energy. On $A$ the operator $C$ is identity, and on $G_B$ the operator $D$ is identity. Thus $Y^*XC=D$, and in fact
\[
     Y^*X=DC^*+Q,\qquad Q=(I-DD^*)Y^*X(I-CC^*),\qquad
                       Q\text{ compact},\quad\|Q\|<1.             \tag{1}
\]
To verify the decomposition multiply by $CC^*$ on the right and by $DD^*$ on the left, using $D^*Y^*X=C^*$. For the other assertions identify free spatial $L^2$ with $H^1(\mathbb R^3)$ by $K_F$ and equip the latter with the mass energy. The ranges of $X,Y$ there are the subspaces of functions with trace zero on $\Gamma_A,\Gamma_B$, respectively, and their intersection is precisely the range of $T$. In this identification the two orthogonal complements consist of Yukawa solutions away from the corresponding wall. Projection onto the first complement restricted to the second is compact: on a collar of the first wall separated from the second, interior elliptic estimates bound every fixed Sobolev norm of a bounded set of such solutions. The trace there is thus compact into $H^{1/2}$, and taking the minimum-energy extension of a given trace is bounded by the trace extension theorem and orthogonal projection. The same compactness holds with the walls exchanged. In particular the product of the two range projections $XX^*$ and $YY^*$ differs from the projection onto their intersection by a compact operator. For a direct proof of this last implication, on a unit sequence $f_j\rightharpoonup0$ in $\operatorname{ran} X\ominus\operatorname{ran} T$ the vector $YY^* f_j$ has zero trace on $B$ and its trace on $A$ tends strongly to zero, since $f_j$ has zero trace on $A$ and $(I-YY^*)f_j$ is a weakly null sequence of solutions there. A small collar extension near $A$ then puts $YY^*f_j$ at distance tending to zero from $\operatorname{ran} T$. Since it is orthogonal to $\operatorname{ran} T$, it tends to zero. This proves compactness of $Q$. Norm one would be attained and would give a common unit vector of $\operatorname{ran} X\ominus\operatorname{ran} T$ and $\operatorname{ran} Y\ominus\operatorname{ran} T$, impossible. This proves (1).

For $n\ge1$ put
\[
          Z_n=D^n C^{*n}+\sum_{j=0}^{n-1}D^j Q C^{*j}.
\]
Then $Z_1=Y^*X$ and
\[
 Z_{n+1}C=D Z_n,\quad D^*Z_{n+1}=Z_n C^*,\quad Z_n C^n=D^n,\qquad
 {\bf1}_{G_B} Z_n={\bf1}_{G_B} C^{*n}.                            \tag{2}
\]
The identities follow by $Q C=D^*Q=0$, and the last uses the support of $\ker D^*$ in $B$. These are contractions, with the quantitative bound
\[
 \|f\|^2-\|Z_n f\|^2
   =\sum_{j<n}\left(\|(I-CC^*)C^{*j}f\|^2-\|Q C^{*j}f\|^2\right)
   \ \ge\ (1-\|Q\|^2)\|(I-C^n C^{*n})f\|^2 .                       \tag{3}
\]
Here and below a sum starting at an unspecified lower endpoint starts at zero. Indeed the different $D^j\ker D^*$ summands are orthogonal to each other and to $\operatorname{ran}D^n$. The corresponding $C$ decomposition yields (3). On $L^2(G_A)$, $C$ is a pure isometry by 76-HK1, so $Z_n$ converges there strongly to the operator given by the infinite sum, with norm at most $\|Q\|$. On $L^2(A)$, $Z_n f=D^n f$; no limit of these powers on the bounded body is assumed.

In particular an exact interlacing in (2) is available. It does not assert $X^n C^n=Y^n D^n$. Its strict contraction acts on actual square-integrable data, not on a plane wave with only its interior removed.

## NHD-2. The outer-body plane, the exact missing energy and both radial signs

Write $v$ for the **actual** total field of $B$ with the designated plane $p=e^{ikd\cdot x}$ and outgoing scattered wave, set equal to zero in $B$. Use $\alpha=(m^2+k^2)^{-1/2}$, $J=K_{AB}$, $\Pi=I-CC^*$, $P_n=I-C^n C^{*n}$ and
\[
 x_n=(I-C^n)v,\qquad
 E_n=\sum_{0\le j<n}\|\Pi C^{*j}v\|^2,\qquad
                  T_n=\frac\alpha\pi\log n .
\]
Quantities involving a non-$L^2$ field are first evaluated on large cutoffs at each fixed $n$. All norms in the following identities are finite.
\[
 \begin{aligned}
         v-C^{*n}v &=\alpha^{-1} J x_n,\\
         E_n=\|P_n v\|^2&=\|x_n\|^2-\alpha^{-2}\|J x_n\|^2,\\
 \frac{m^2\alpha^2}{1+m^2\alpha^2}\|x_n\|^2
                 &\le E_n\le\|x_n\|^2.                            \tag{4}
 \end{aligned}
\]
In particular the ordinary power norm and the loss in the interlaced contractions of (3) are comparable up to fixed constants, **without** taking a high-mass limit.

For the justification let $v_R$ be a smooth cutoff of $v$ through radius $R$, zero past $R+1$. The shell-exterior split has $(H_{AB}-k^2)v_R=f_R$ supported on the distant annulus with polynomial $L^2$ norm, by the true exterior solution and the zero boundary trace. The localization estimate (5) of R2506 for $C$ on $G_A$ shows $x_n(v_R)\to x_n$ in $L^2$. The adjoint difference converges as well since $\|(I-C^{*n})f\|\le\|(I-C^n)f\|$. Also $P_n v_R=P_n x_n(v_R)$ and $\Pi C^{*j}v_R=\Pi C^{*j} x_{j+1}(v_R)$ give the stated cutoff meanings.

We have $C^*J=JC$ by the intertwining in 76-HK1. In applying it to $v_R$ the error in the first line of (4) is
\[
            (I-C^{*n})(I-\alpha^{-1}J)v_R .
\]
This tends to zero. In fact $g_R=(J-\alpha)v_R$ has polynomial global $L^2$ norm and exponentially small norm on $|x|\le R/2$. For the latter use
\[
        g_R=-\frac2\pi\int_0^\infty
             \frac{(H_{AB}+a^2)^{-1} f_R}{a^2+k^2}\,ds,\qquad
                       a=\sqrt{m^2+s^2},
\]
by scalar functional calculus. The positive-mass Dirichlet solution is bounded in modulus by the free Yukawa potential of $|f_R|$, hence the local estimate by separation. For the remaining region $|x|>R/2$ apply the annular estimate of R2506 and sum by Cauchy-Schwarz, using the adjoint inequality above. This proves the first line. Orthogonality of the $C$ wandering layers and $C^{*n}x_n=-\alpha^{-1}Jx_n$ give the second line. To obtain the lower bound, use
\[
   P_n x_n=x_n+\alpha^{-1} C^n Jx_n,\qquad
   \langle J^2x_n,P_n x_n\rangle
       =\|Jx_n\|^2+\alpha^{-1}\langle Jx_n,JC^n Jx_n\rangle
       \ge\|Jx_n\|^2.
\]
Here $JC^n=K_A C^{n+1}\ge0$ by the positive contraction representation of 76-HK1. Since $\|J^2x_n\|\le m^{-1}\|Jx_n\|$, we get $\|P_n x_n\|\ge m\|Jx_n\|$. This gives (4).

The following alternatives hold with all homogeneous matching channels retained.

* If no incident $\delta_d+h$, $h\in L^2(S^2)$, matches the two walls, then $E_n/\log n\to+\infty$.
* If such illuminations exist, then
\[
      \lim_{n\to\infty}\frac{E_n}{T_n}
          =\frac{8\pi^2}{k^2}\min_{\delta_d+h\ \mathrm{matches}}
                                           \|h\|_{L^2(S^2)}^2.       \tag{5}
\]
* For a true pure match write $u=U_A^0$ for the inner total extended by zero in $A$ and $w=u-v$ for the compact nonzero shell mode. Then the entire unscaled loss is
\[
  \Pi C^{*j} v=-\Pi C^{*j} w,\qquad
       P_n v=-P_n w\ \longrightarrow -w,\qquad
       E_n\uparrow\|w\|^2,\qquad C^{*n}v-v\longrightarrow w            \tag{6}
\]
with all vector limits strong in $L^2$. Moreover $Z_n u=v+D^n w$ for every $n$ as a cutoff identity.

Indeed $C$ acts on $G_A$ as the increment in R2506. There $v$ is a permitted probe by the exterior representation and the compact interior correction. In the first alternative use the lower bound in (4) and R2506. In the second, the difference between this probe and any actual retained inner total is on $G_B$ the negative total field of $B$ driven by the Herglotz input $h$. Thus the incoming coefficient of that difference has norm $(2\pi/k)\|h\|$ and the outgoing coefficient has the very same norm by **one-body** unitarity of $S_B$. Interior pieces are compact and do not change the coefficients. In particular the residual pair $q$ of R2506 is here of squared norm $(8\pi^2/k^2)\min\|h\|^2$, without separately projecting away the free homogeneous corrections. That theorem gives $\|x_n\|^2/T_n\to 2\|q\|^2$ and
$\|K_A^{1/2}(x_n-B_{T_n}(q))\|=o(\sqrt{T_n})$. Since $0\le J\le K_A$ and $J^2\le m^{-1}J$, it follows that $\|J(x_n-B_{T_n}(q))\|=o(\sqrt{T_n})$. Also $J B_{T_n}(q)=\alpha B_{T_n}(q)+o(\sqrt{T_n})$ by the same exterior packet calculation as in R2506. Explicitly for smooth angular pairs cut off the packet within a fixed large ball containing $B$ and smoothly in a unit collar of its radial endpoint. This changes its norm by $O(1)$. The residual of $H_{AB}-k^2$ is bounded in $L^2$ because the ends solve the radial equation up to the $O(r^{-3})$ angular term and the two cutoff collars cost $O(1)$. The bounded scalar multiplier $( (\lambda+m^2)^{-1/2}-\alpha)/(\lambda-k^2)$ gives the estimate, and density handles general $L^2$ pairs. The second identity of (4) proves (5).

Under a pure match $(I-C^n)u=0$ by the common cutoff argument of 76-HK2, so $P_nu=0$ and the individual layers vanish on $u$. On $G_A$ the powers $C^{*n}$ tend strongly to zero on square-integrable inputs by 76-HK1, giving (6) since $u=v+w$. Also $C^{*n}u=u$ and $Q C^{*j}u=0$ by the cutoff estimates, so (2) gives $Z_n u=D^n u=v+D^n w$. On the bounded part no assertion of purity of $D$ is needed.

For the R998 pair the second alternative has genuinely positive coefficient. Indeed any matching $h$, even only in $L^2$, has the same axial average as the exhibited smooth correction: compare the corresponding axial shell modes with the independent two atomic states, which exhaust the axial shell space, and use injectivity by exterior continuation. Thus the point is not merely that the norm is logarithmic in the presence of a mixed match. In (5) the coefficient keeps the entire minimum correction and in (6) the actual finite residual is the full shell norm.

## NHD-3. Powers of the original one-step comparison have unbounded error

Put $M=Y^*X$. For **any** Dirichlet shell mode $w$ at $k^2$, extended by zero, we have
\[
 (I-D)w\in\operatorname{ran}_{L^2}(I-M)
 \quad\Longleftrightarrow\quad
 w\text{ extends through }A\text{ to a Dirichlet eigenfunction of }B
                  \text{ at } k^2.                                \tag{7}
\]
For the true match with coefficient-one plane, such extension is impossible. Thus although $Z_n u-u=(D^n-I)w$ is uniformly bounded,
\[
 \|(I-M^n)u\|=\left\|\sum_{j=0}^{n-1} M^j(I-D)w\right\|
                    \longrightarrow\infty.                       \tag{8}
\]
The left side uses cutoff differences. The genuine mixed pair of R998 also satisfies (8).

**The exterior test.** First,
\[
  f\in L^2,\qquad {\bf1}_{G_B} C^* f={\bf1}_{G_B} f
                           \quad\Longrightarrow\quad f=0\text{ on }G_A.
                                                                    \tag{9}
\]
For $\psi$ smooth compactly supported in $G_B$, $K_{AB}^{-1}\psi$ is zero off $G_B$ by split spectral calculus. Since $C K_{AB}^{-1}\psi=K_A^{-1}\psi$, the hypothesis implies equality on $G_B$ of the normal derivatives at $s=0$ of
\[
          e^{-sK_A^{-1}}f,\qquad e^{-sK_{AB}^{-1}} f
\]
in distributions. Their traces there equal $f$. Both solve $(-\partial_s^2-\Delta_x+m^2)U=0$ off the walls. They agree on $(0,\infty)\times G_B$ by extending the difference by zero below $s=0$ there and using interior elliptic regularity and analytic continuation. The trace convergence is strong in $L^2$ and the derivatives converge against compact smooth tests by moving the generator to the test, with dual form-domain norms bounded by $\|f\|$, justifying the boundary terms.

Consequently $e^{-sK_A^{-1}} f$ has zero trace on the entire $\Gamma_B$ for all $s>0$, by the second solution's trace and smoothness of the first through this wall. Its restriction to the split components solves the same Dirichlet extension problem as $e^{-sK_{AB}^{-1}} f$ with the same initial data. The difference is continuous into $L^2$ down to $0$, bounded for $s>0$ and in the split operator domain for $s>0$ by piecewise $H^2$ regularity and zero traces. Its squared norm has nonnegative second derivative by the equation, so convexity, boundedness and zero initial value give zero. Integrating the equal semigroups over positive $s$ gives $K_A f=K_{AB} f$, hence $Cf=f$. On $G_A$ this forces zero by 76-HK1.

**Range and divergence.** Suppose $(I-M)f=(I-D)w$. On $G_B$ the right side is zero and $\mathbf1_{G_B}M=\mathbf1_{G_B} C^*$ by (2). Therefore $f$ is supported in $A$ by (9), so $Cf=f$ and $Mf=Df$. We find $D(w-f)=w-f$. On the bounded body, $Dz=z$ implies $K_B z=K_{AB}z$. Since $K_B-K_{AB}$ is a positive integral of positive resolvent differences as in R2506 (3), all those resolvents agree on $z$ for masses above $m$, first by positivity and then continuity. Equality of spectral projections on $z$ follows by differentiation in the squared mass and polynomial density on the compact interval of inverse spectral values as in 76-HK1. Project $w-f$ onto $k^2$ for $H_B$ and $H_{AB}$. The two projections coincide and on $\Omega$ the second projection is $w$. This proves extension in (7). Conversely any such extension $z$, supported in $\bar B$ after zero extension, is also an eigenfunction of $H_{AB}$ because of its zero trace on $\Gamma_A$. Thus $Dz=z$. Take $f=w-z$ supported in $A$ and use $Mf=Df$.

There are no nonzero fixed vectors of $M$ on $L^2$. Indeed (9) and $Mf=f$ give support in $A$ and $Df=f$. Every $H_B$ spectral projection of this vector in $B$ would also have support in $A$ by the spectral argument above. The projections are Dirichlet eigenfunctions on the connected $B$, so vanishing on the shell forces all to be zero. In fact $M^n\to0$ weakly. A reducing subspace where $M$ is unitary would satisfy $Xf=YM f$ there by equality of norms under $Y^*$. Thus $K_A f=K_B M f$. The compressions to that subspace satisfy $A'=B'M'$ with $A',B'$ positive injective and $M'$ unitary. Taking products with adjoints gives $(A')^2=(B')^2$, hence equality and $M'=I$, impossible on a nonzero subspace. Take any subsequential weak limit of $M^n f$ as $n\to\infty$ and pass to a common subsequence giving limits $f_j$ for every integer shift $n+j$. Consecutive squared norms of $M^n f$ have difference tending to zero by contractivity, so $(I-M^*M)^{1/2} f_j=0$ for all $j$. Then $M f_j=f_{j+1}$ and $M^*f_{j+1}=f_j$. Their closed span would be such a unitary reducing subspace, proving weak convergence to zero.

For the actual match $u=v+w$, extension of $w$ into $B$ would glue to $u$ to give an entire Helmholtz solution equal outside to the plane plus the same outgoing field. The entire scattered difference would vanish, impossible since the plane is nonzero on the inner wall. For R998 the same reasoning uses its nonzero scattered field. Now $Mu=D u$ by (2) and 76-HK2, so $(I-M)u=(I-D)w$. Apply $M C=D$ to the cutoff of $u$ and take the limit of its difference to justify that identity. If a subsequence of (8) were bounded, taking a weak limit and applying $I-M$ would give an $L^2$ solution of (7), since $M^n$ converges weakly to zero. This proves (8).

## NHD-4. Averaging the genuine one-step comparisons over mass gives superlogarithmic loss

There is a quantitative obstruction to another possible way of enforcing commutation. With the squared mass $\tau\ge1$ write $X_{\sqrt\tau},Y_{\sqrt\tau}$ for the increments already defined and put
\[
 N_\tau=X_{\sqrt\tau}-Y_{\sqrt\tau},\qquad
 L=I-\tfrac14\int_1^\infty N_\tau^*N_\tau\,\frac{d\tau}{\tau^2}
   =\tfrac12 I+\tfrac14\int_1^\infty(M_{\sqrt\tau}+M_{\sqrt\tau}^*)
                                                 \frac{d\tau}{\tau^2}.
\]
Here $0\le L\le I$. For any $f=p+s$ on ambient space with $s$ locally square integrable and $\|s\|_{L^2(B_R)}=O(\sqrt R)$, one has
\[
                    \frac{\|(I-L^n)f\|^2}{\log n}\longrightarrow+\infty .
                                                                    \tag{10}
\]
This applies to $u,v$ with the unit plane, and to the corresponding fields in R998, always using zero extensions. It uses both cuts and does not interchange any powers. In particular bounded loss of the interlaced operation in NHD-2 cannot be passed to this symmetrized repeated operation.

**Localization.** The annular estimate of R2506 (5) for adding either wall from free space applies uniformly for masses at least one with an exponential $O(e^{-cR})$ on a distant unit annulus of radius $R$. To check uniformity, in the proof integrate $(1+a)e^{-a(R-R_0-4)}$ in the representation with $a=\sqrt{m^2+t^2}$. The norm of the projection error in mass $m$ is bounded by its norm in mass $a$ and $a\ge\sqrt{1+t^2}$. The free background only removes the initial obstacle from the argument. This proves the same bound for $N_\tau$, hence for $I-L$ since $\|N_\tau^*\|\le2$. Thus cutoff differences are well defined. For $R=\log n$ and a sufficiently large fixed $b$,
\[
            (I-L^n)f=(I-L^n) f_b+o(1),
           \qquad f_b={\bf1}_{|x|<bR} f,
\]
by the sum of the $n$ contraction powers times the annular bound.

Assume a subsequence violating (10), so $\|h_n\|=O(\sqrt R)$ for $h_n=(L^n-I) f_b$. Put $g_n=f_b+h_n=L^n f_b$. By $0\le L\le I$ and $\sup_{0\le x\le1}(1-x)x^{2n}\le1/(2n+1)$,
\[
 \|g_n\|=O(R^{3/2}),\qquad
 \int_1^\infty\|N_\tau g_n\|^2\,\frac{d\tau}{\tau^2}=O(R^3/n).       \tag{11}
\]

**Abel inversion.** Define $D(\tau)=((H_A+\tau)^{-1/2}-(H_B+\tau)^{-1/2})g_n$ in ordinary $H^1(\mathbb R^3)$. Since
$D(\tau)=(H_F+\tau)^{-1/2}N_\tau g_n$, (11) holds also for its $H^1$ norm. Spectral calculus for the two separate Laplacians, using their own mass forms, gives
\[
             \|D^{(j)}(\tau)\|_{H^1}\le C_j R^{3/2}\tau^{-j},
                                     \qquad j=0,1,2,\quad \tau\ge1 .
\]
For $T=n^{1/20}$, (11) implies $\int_1^{3T}\|D\|_{H^1}^2\le C R^3 n^{-9/10}$. The first derivative bound gives
$\sup_{2\le\tau\le 2T}\|D(\tau)\|_{H^1}\le C R^{3/2}n^{-3/10}$: a value $y$ persists above $y/2$ for length at least $c y/R^{3/2}$ by the derivative bound. A difference quotient of length $n^{-3/20}$ and the second derivative bound thus give $\|D'(\tau)\|_{H^1}\le C R^{3/2} n^{-3/20}$ on $[3,T+10]$ for large $n$.

For $2\le a\le3$ the scalar identity
$\frac12\int_0^\infty r^{-1/2}(x+r)^{-3/2}dr=x^{-1}$
yields
\[
 \big((H_A+a^2)^{-1}-(H_B+a^2)^{-1}\big)g_n
               =-\int_0^\infty r^{-1/2}D'(a^2+r)\,dr .
\]
The integral converges in $H^1$. The part before $T$ is $O(R^{3/2} n^{-3/20}\sqrt T)$, and the tail is $O(R^{3/2}/\sqrt T)$, so the left side is $O(e^{-c_1 R})$ uniformly for some $c_1>0$.

**Separating the two walls.** With the mass-$a$ energy inner product let $p_A,p_B$ be the orthogonal projections onto the complements of the two zero-trace subspaces in $H^1$. Their ranges have zero intersection because a common element solves the free Yukawa equation everywhere: the walls are disjoint. The compactness argument in NHD-1 implies $\|p_Ap_B\|<1$. This estimate is uniform on $[2,3]$. Indeed the subspaces of zero trace are fixed, the scalar products vary continuously in uniformly equivalent norms and the constrained orthogonal projections are continuous in operator norm by the coercive variational equation on each fixed subspace. If $z=(H_F+a^2)^{-1}g_n$, the two split resolvents applied to $g_n$ are $z-p_Az,z-p_Bz$. Thus
\[
   \|p_Az-p_Bz\|_a^2\ge
         (1-\|p_Ap_B\|)(\|p_Az\|_a^2+\|p_Bz\|_a^2).
\]
In particular the single cut from the free space at $A$ has
\[
 \big\|((H_F+a^2)^{-1}-(H_A+a^2)^{-1})g_n\big\|_2
                          =O(e^{-c_1 R}) .                        \tag{12}
\]
Replace $g_n$ by $p+\tilde g_n$, $\tilde g_n={\bf1}_{|x|<bR}s+h_n$. The error in (12) is exponentially small by the distant annulus estimate on the omitted plane. We have $\|\tilde g_n\|=O(\sqrt R)$.

**The two physical banks.** Apply the argument of 76-HK3 and 76-HK4 to (12) on $[2,3]$, with the size variable there a sufficiently small fixed positive multiple of $R$. The background here is free space and the bounded chamber is $A$. To specify this use, the particular plane formula is now $(a^2+k^2)(H_F+a^2)^{-1}p=p$; the outgoing and incoming compact resolvents are the free kernels at the two signs, analytic at both nonzero frequencies. Thus the compact-test estimates in HK3 hold with no initial obstacle correction. The split resolvent on the tested chamber has the ordinary finite-rank pole at $k^2$ or no pole, exactly as in HK3. That argument bounds the projection of $(p+\tilde g_n)|_A$ to the Dirichlet eigenspace and continues the tested residual at both $a=\pm ik+z/R'$ with a bound $C(1+z)^N e^{-c z}$ in the limit for $z\ge2$, where $R'$ denotes that reduced size. In HK4 the radial coefficients of $\tilde g_n$ scaled by $R'$ are bounded in $L^2(dt\,d\theta)$ as required. In place of a total incident wave in the far kernel use $e^{ik\omega\cdot x}$. The resulting Laplace-transform estimate and moment uniqueness give an $L^2(S^2)$ density $\eta$ such that $p+\mathcal H\eta$ agrees on $A$ with a Dirichlet eigenfunction there, possibly zero. In particular the entire one-atom Herglotz field vanishes on the complete wall of $A$.

This contradicts the one-atom lemma proved in R485. Its diffuse decay used in that proof also holds for $L^2$ densities since they are $L^1$ on the finite sphere: use smooth approximation for decay at real infinity uniformly on bounded imaginary strips and dominated convergence along the negative imaginary incident direction after dividing by the plane. The argument with the reflected holomorphic wave then applies unchanged. This completes (10).

The contradiction in the proof of (10) assumes an $O(\sqrt{\log n})$ subsequence for the averaged **free** comparison. Actual matching supplies (6) for the relative increment $C$ and a bounded error for $Z_n$, not that subsequence. An implication based solely on the fixed state and an atom with an unspecified smooth correction would already fail on R998 by (10).

## NHD-5. The discrepancy escaping to infinity, and a stronger lower bound on the two slow tails

Let $u$ be a true common state as in NHD-2, $w$ its shell part, and $f$ any Dirichlet shell mode at $k^2$ extended by zero. The following statements also hold for the R998 mixed state, whose additional smooth illumination has ball norm $O(\sqrt R)$. For $n\to\infty$, put $b_n=(\log n)^3/(\log\log n)^2$. Then
\[
 \begin{split}
 \liminf b_n\|C^{*n} f\|^2
 &\ge \frac{m k^2}{2\pi}
       (|\langle w,f\rangle|^2+|\langle\bar w,f\rangle|^2),\\
 \liminf b_n\langle f,C^n f\rangle
 &\ge \frac{m k^2}{2\pi}
       (|\langle w,f\rangle|^2+|\langle\bar w,f\rangle|^2).          \tag{13}
 \end{split}
\]
These bounds improve the logarithmic scale in 76-HK2 by a factor $(\log\log n)^2$. In particular, for the actual exterior total $v$ in (6) the first lower bound with $f=w$ applies to $\|w\|^2-E_n$.

There is also the exact anomaly
\[
     \langle v,C^{*n}w\rangle
                  =\|w\|^2-\langle w,C^{*n}w\rangle
                              \longrightarrow\|w\|^2>0              \tag{14}
\]
despite strong convergence $C^{*n}w\to0$. Here in the mixed case $v$ denotes the corresponding exterior mixed total. Indeed the fixed-$n$ pairing is well defined by cutoff, since testing against $C^{*n}w$ amounts to testing $C^n$ of the cutoff against $w$. The common-state estimate 76-HK2 gives $\langle u,C^{*n}w\rangle=\|w\|^2$. Subtract $u-v=w$ and use purity of the isometry on $G_A$. Thus a limiting argument treating $v$ like an $L^2$ test misses a nonzero finite term on every matched state.

**Proof of (13).** We use a cutoff through radius $R$, but first remove the expensive part of the plane on that large ball. Fix $\delta>0$ and define
\[
 R=(1+\delta)(\log n)/m,\qquad
 l=\left\lceil(1+\delta)\frac{\log n}{\log\log n}\right\rceil,
       \qquad p_l=\mathcal H(\Pi_l\delta_d)
\]
with spherical harmonic projection through degree $l$. Choose a fixed smooth spatial cutoff $\chi$ zero on a large ball containing $\bar B$ and one outside a slightly larger ball. With a radial cutoff $\xi_R$ equal to one up to $R$ and zero past $R+1$ with uniformly bounded derivatives, use
\[
                  u_n=\xi_R\big[u-\chi(p-p_l)\big].
\]
It agrees with $u$ on the entire bounded shell and vanishes on the same two walls. Both $(H_A-k^2)u_n$ and $(H_{AB}-k^2)u_n$ on $G_A$ are the same source. Its fixed annulus part is bounded in $L^2$ by $e^{-l\log l+O(l)}$ by the incident spherical Bessel expansion and bounded derivatives there, as in R2176 (444.4). Its annulus at $R$ costs at most a fixed polynomial in $R,l$ by the elementary incident representation and exterior expansion. Thus
\[
        \|(I-C)u_n\|+\|(I-C^*)u_n\|
               \le C\big(e^{-l\log l+O(l)}
                          +(1+R+l)^N e^{-mR}\big).                \tag{15}
\]
For clarity the common-source identity gives $(I-C)u_n$ by the integral in 76-HK2 involving $K_A^{-1}[(H_A+a^2)^{-1}-(H_{AB}+a^2)^{-1}]$ on that source divided by $a^2+k^2$, $a=\sqrt{m^2+s^2}$. On the fixed annulus the mass-$m$ norm of each resolvent is bounded by $1/a$ by the spectral calculus. On the outer annulus use the exponential estimate (5) of R2506, and the adjoint bound follows from the isometry. Consequently even after multiplication by $n(\log n)^5$ the error in (15) tends to zero. Complex conjugation yields the same estimate for $\bar u_n$.

The Gram matrix of $u_n,\bar u_n$ equals
\[
                 \frac{2\pi}{k^2} R l^2\,(I_2+o(1)).               \tag{16}
\]
Indeed their differences from the corresponding truncated plane fields $\xi_R p_l,\xi_R\bar p_l$ have norms $O(\sqrt R+1)$ by the scattered expansion and the possible fixed regular illumination. The same estimates hold on the bounded interior, with a bounded correction there. For degree $j\le l=o(R)$ one has uniformly
\[
 \int_0^R r^2 j_j(kr)^2\,dr=\frac{R}{2k^2}(1+o(1)).
\]
Here $j_j$ denotes the spherical Bessel function. To see uniformity set $Z=xh_j^{(1)}(x)$, $x=kR$, and $Y=|Z|^2$. By the recurrence in NRL-6 the successive positive terms of the finite polynomial for $Y$ have ratio at most $j(j+1)/x^2$. Thus $Y=1+o(1)$ and $Y'=o(1)$ uniformly, also on the cutoff collar. The Wronskian gives $\Im(\bar Z Z')=1$, hence for $V=\Re Z$ we have $V^2+(V')^2=1+o(1)$. The derivative of
\[
      \frac{x}{2}\left((V')^2+(1-j(j+1)/x^2)V^2\right)-VV'/2
\]
is $V^2$ by the radial equation, and this expression vanishes at zero. This proves the uniform integral and the collar adds only $O(1)$ per normalized block. The plane expansion has factor $4\pi i^j$ and $\|\Pi_l\delta_d\|^2=(l+1)^2/(4\pi)$. The opposite-pole cross sum has alternating sign by degree and is $o(l^2)$ after omitting the common leading radial factor, by summation of $(-1)^j(2j+1)$ and the uniform error estimate. This proves (16).

By (15) the pairings of $C^{*n}f$ with $u_n,\bar u_n$ tend to the pairings of $f$ with $w,\bar w$. Orthogonal projection using (16) and then $\delta\downarrow0$ proves the first inequality of (13). For the second, $c_j=\langle f,C^j f\rangle=\alpha^{-1}\langle f,JC^j f\rangle$ is real nonnegative and decreasing by the moment calculation of 76-HK1. Put $N=\lceil n(\log n)^5\rceil$ and $f_N=N^{-1}\sum_{0\le j<N} C^j f$. Its pairing with the same two tests has the same limits by the adjoint estimate in (15). But $\|f_N\|^2=N^{-2}\sum_{i,j<N}c_{|i-j|}\le c_n+2n\|f\|^2/N$. Applying (16) once more proves the second bound.

No angular truncation is being substituted into the measured incident field or used as a matching hypothesis. It occurs only in the two test vectors in (15), which coincide with the original fields at both actual walls. The argument therefore illustrates both the strength and limitation of this tail bound: it sees the atom and the two shell quadratures, and survives a fixed smooth incident correction.
