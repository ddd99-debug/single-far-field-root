# Does the full complex far field of one prescribed unit plane determine every legal three-dimensional Dirichlet obstacle?

## Two-dimensional source panels for the half-turn search

### 1. Which closure is tested

Use the original legal materials, prescribed real $k>0$, real unit direction $d$, only $p=e^{ikd\cdot x}$ of coefficient one and FF4 normalization. We now let the carrier occupy genuine planar **areas**, using independent vertices and planes. No smallness, separation of different sources or angular cutoff is required. All carriers must be contained strictly inside the proposed material. In particular this is a test for the common inner ball construction.

On each oriented planar triangle take any finite list of complex vectors $\xi$ with $\xi\cdot\xi=k^2$ (bilinear dot product). The basic field of a panel $F$ is the Kirchhoff integral
\[
  K_{\xi,F}(x)=\int_F e^{i\xi\cdot y}
       n_F\cdot(\nabla_x\Phi(x-y)+i\xi\Phi(x-y))\,dS_y,\qquad
              \Phi(x)=e^{ik|x|}/|x|.                              \tag{266}
\]
We absorb the normalization $4\pi$ into complex strengths. Allow arbitrary finite linear combinations and all constant-coefficient spatial derivatives. Require
\[
             (\xi\cdot e)^2\ne k^2
              \quad\text{for each unit edge tangent }e.           \tag{267}
\]
This includes the **actual** incident vector $\xi=kd$ on panels whose edges are not parallel to $d$. Also allow all finite additional real endpoint multipoles and segment fields in [segments-all.md](segments-all.md) with $\lambda^2\ne k^2$. Neither panels nor additional segments have to be parallel to one another.

**Theorem.** A nonrotational legal material cannot have this as its actual scattered column. Here nonrotational means not invariant under the full rotations about any straight line. In particular no nonsymmetric solution of (T) can be produced in this class. Indeed if a material has a rotation axis oblique or perpendicular to $d$, [R193](../baseline/R193.md) excludes any indistinguishable different material with no constraint on the latter. If its axis is parallel to $d$ but distinct from the one in (T), invariance of the column under the two half-turn actions would imply invariance under translation by a nonzero horizontal vector. The translation factor $e^{ik(d-\omega)\cdot v}$ cannot be one on an open set for $v\ne0$, and the actual column cannot vanish identically. The rotation axis in (T) itself is excluded by $A\ne RA$.

Consequently one may even use independent polynomial–exponential single and double layers on each triangle, provided the tangential frequency $\tau$ obeys $\tau\cdot\tau\ne k^2$ and $(\tau\cdot e)^2\ne k^2$ on the edges. All claims are about finite piecewise descriptions; no conclusion about general surface densities will follow by taking a sequence of refinements.

### 2. Reduction to (266) plus edge terms

For a given $\tau$ as above use $\xi_\pm=\tau\pm n_F\sqrt{k^2-\tau\cdot\tau}$. Except for constant phase factors on the plane, (266) gives two combinations of the single layer and its source normal derivative whose two coefficient rows are independent by the nonzero square root. Differentiating the resulting formulas in the two tangential frequencies supplies every polynomial factor in the surface coordinates. To justify reduction of the differentiated integrals consider
\[
  J_\xi(r)=e^{-i\xi\cdot r}(\nabla\Phi(r)+i\xi\Phi(r)),\qquad
    W_{\xi,F}=e^{-i\xi\cdot x}K_{\xi,F}
              =\int_F n_F\cdot J_\xi(x-y)\,dS_y .
\]
Off the singularity $\operatorname{div}J_\xi=0$ by Helmholtz and the value of $\xi^2$. For a tangent vector $\delta\xi=B\xi$ to the complex sphere with $B^t=-B$, differentiation of rotation covariance gives
\[
             \delta J_\xi=B J_\xi-(Br\cdot\nabla)J_\xi
                           =\operatorname{curl}_r(Br\times J_\xi).
\]
Every tangent vector is of this form since $\xi^2=k^2\ne0$. By Stokes, $\delta W_{\xi,F}$ is an edge integral. After restoring the plane factor this gives only polynomial factors of $x,y$, kernels and their derivatives and frequency of the form (267) on each edge. Further parameter differentiations have the same property. For a spatial derivative in direction $h$ the identity
\[
   h\cdot\nabla_x J_\xi(x-y)
       =\operatorname{curl}_y\big(h\times J_\xi(x-y)\big)
\]
gives the same reduction. Thus we need only undifferentiated $K_{\xi,F}$ with polynomial amplitudes in $x$, plus the edge and point terms with polynomial amplitudes. Keep track of actual decay of the **original** layers when using this algebraic reduction.

### 3. The edge connection and vertex splitting

Use both signs $\sigma=\pm1$ in $\Phi_\sigma=e^{i\sigma k |x|}/|x|$ for the original and the conjugated equation, taking the other frequency to be $-\bar\xi$ in the latter. Refer to (260)–(261) of [segments-all.md](segments-all.md). Orient each full edge line by one fixed unit $e$. At an endpoint $a$ set
\[
  t=e\cdot(x-a),\quad X=(x-a)-t e,\quad \rho=|X|,\quad
  \lambda=\xi\cdot e,\quad v=\xi-\lambda e,\quad c=k^2-\lambda^2\ne0 .
\]
Thus $v\cdot v=c$. As there, $y=(Y,\rho Y_\rho)^t$, $f=i(\sigma k R_a-\lambda t)$, $E=e^f$, and $\partial y=A y+\eta E$. All transposes used as column notation are distinct from the scalar $t$ above. Define
\[
  l=-i v\cdot X,\quad \Lambda=e^l,\quad
  \pi_{e,v}=\left( (i v\times e)\cdot dX,\ 
                           ((X/\rho)\times e)\cdot dX/\rho\right).
\]
All one-forms in the matrices are algebraic. First consider ordinary analytic differentials.

Using the constant-direction curl identity on an oriented edge, its contribution to $\partial W_{\xi,F}$ is
\[
  e^{-i\xi\cdot x}
    \left[(\nabla_x+i\xi)\int_{\rm edge}e^{i\xi\cdot y}\Phi_\sigma(x-y)ds
    \right]\times e\cdot dx
\]
with a sign for agreement with $e$. The line integral equals $e^{i\xi\cdot x}\Lambda(Y_a-Y_b)$ when traversed from $a$ to $b$ along $e$, by (260). The transverse gradient thus gives the endpoint contributions $\Lambda\pi_{e,v}y$ at $a$ and its negative at $b$, with the respective endpoint systems. At each vertex of a face the sum of the signs over incident lines is zero.

For any fixed $a,\xi,\sigma$ and a constant vector $b=(b_e)$ of incident line coefficients with $\sum b_e=0$ we can consequently form a local primitive
\[
                    \partial Z_b=\sum_e b_e\Lambda_e\pi_{e,v}y_e .  \tag{268}
\]
To check closedness directly, take right-handed coordinates with $e$ third, and $g=e^{-iv\cdot X}(\nabla_X+i v)Y$. The form $\Lambda\pi_{e,v}y$ is $g_2 dX_1-g_1dX_2$. Its differential has coefficient $-\operatorname{div}_X g=\Lambda(Y_{tt}+2i\lambda Y_t)$ in $dX_1\wedge dX_2$. Its other two coefficients come from $\partial_t g$. Using $Y_t=E/R_a$ shows that this two-form is precisely contraction of the volume form by $J_\xi(x-a)$ with the indicated choice of $\sigma$. It is independent of the edge line at $a$, so cancels. For a homogeneous column $H$ of the two-by-two radial fundamental matrix at $(\text{line},c)$, the form $\Lambda\pi_{e,v}H$ is closed separately by the same calculation. Denote by $P_{e,v}$ a row of the two local primitives:
\[
                     \partial P_{e,v}=\Lambda\pi_{e,v}H .          \tag{269}
\]
Use just one row for each (line, $v$), independent of $\lambda$ and endpoint, with the same initial constant. In (268) take primitives for a basis of the space of sum-zero $b$'s at each $(a,\xi,\sigma)$ and use linear extension. It suffices to use the span of the actual incident coefficient vectors. Each normalized panel is the sum of its vertex primitives plus a local constant. We will account for this constant at the end.

### 4. Which algebraic differentials are available on a physical wall?

If the column is realized, the actual field agrees with the panel sum in the own exterior by Rellich uniqueness since the supports are strictly interior. It extends analytically through the entire wall. The wall itself is real analytic. One proof is to write it locally as a smooth graph over its tangent plane. Some real projection of the total has finite nonzero vanishing order at the point. Take a transverse graph direction avoiding the zero cone of its leading polynomial. Analytic preparation gives a monic polynomial in the graph height with analytic coefficients. The smooth root is analytic: one may use the smooth-root argument in §1 of [one-patch.md](one-patch.md). In particular a polynomial relation holding on a nonempty wall patch holds on its entire connected wall.

Work with a regular complexified zero surface $V$ as in §4 of [segments.md](segments.md). If the three coordinates are algebraically independent, the full spatial algebraic differential arguments of §5 of [segments-all.md](segments-all.md) apply. If they have transcendence degree two, all the arguments below are in the algebraic differentials of this restricted field instead. In this second case the following facts hold.

* No linear function with nonzero complex linear part is constant there. Otherwise a real linear form would be constant on the compact whole wall. No $R_a$ is affine there either. Such an identity would be real on real points, so the affine form has real coefficients. After squaring, the wall lies in a quadric invariant under all rotations about a line through $a$ (any such line when the affine form is constant). Its infinitesimal rotation is tangent on the regular locus, hence everywhere by continuity, contradicting nonrotation. The singular locus cannot contain a surface because the quadratic part has rank at least two.
* For each supporting line, the coordinates $(\rho,t)$ are algebraically independent on $V$. Otherwise a polynomial relation between its radius and axial height would force rotational tangency on an open patch. Indeed the map has rank at least one on the surface off the line and a rank drop to one makes its rotational kernel tangent. Analytic continuation of the tangency and completeness of the rotation flow on the compact wall give a contradiction. The two transverse coordinates $X$ are also independent: if their rank dropped identically, $e$ would be tangent everywhere, impossible at a height extremum. Here independence follows from analytic rank two. This also proves the corresponding assertions for the unrestricted independent spatial coordinates.
* Radial blocks $A_1,A_2$ for distinct (line, $c$) remain inequivalent in the sense of §3(ii) there. For the same line use the proof at infinity with the nonconstant radius. For two different lines, choose a wall point on the first line and off the second. This exists because each active real line contains an interior point and its two terminal exits from the bounded material are distinct, whereas the other line intersects it in at most one point. The first distance goes to zero and the second stays positive there.

For detail on the last point, if the two radii are independent the specialization proof of [segments-all.md](segments-all.md) applies unchanged. Otherwise both lie on one irreducible algebraic curve (choose the real positive branch of the radii). This same curve contains the limiting pair $(0,\rho_2^*)$, $\rho_2^*>0$. Indeed the relation continues across the connected real wall off the lines. The lines meet that wall at only finitely many points: a compact real analytic surface cannot contain an open straight interval, since continuation in the line parameter would make it contain the whole line. Accumulation of intersections would imply such an interval locally. Removing finitely many points does not disconnect the surface. Any invertible intertwiner satisfying $dB=A_1B-B A_2$ would be algebraic over the field of this curve by relative differentials. Use a local parameter on a finite covering curve over the limiting point so that $B$ is meromorphic and the radii are single-valued. A horizontal fundamental matrix of the second system is holomorphic invertible there since $\rho_2^*\ne0$. Multiplication by $B$ would give a single-valued fundamental matrix for the first on the punctured disk. But a regular radial solution at zero has $h(0)=1$, $h=1+O(\rho_1^2)$ by the usual power recursion, and an independent solution is
$h\int d\rho_1/(\rho_1 h^2)$. Its logarithmic monodromy never vanishes under a finite covering. This proves inequivalence.

### 5. Independent vertex translations

We spell out the rank count using [segments-all.md](segments-all.md) §§3 and 5. The spatial base $K$ is generated by the restricted coordinates and algebraic radicals. Take the torus phases $f_i$ to span all arguments modulo constants over the rationals, divided as necessary for integer weights. They include the exponents of the plane factors, $\Lambda$, $E$ and each endpoint and point exponential, using a basis modulo the actual relations on $V$. Enlarge the germ field $L$ from that proof by all rows $P_{e,v}$ and the primitive entries $Z_b$ of (268), using all vertex basis vectors and both signs. We justify that
\[
 \operatorname{trdeg}_{\mathbb C} L
     \ \ge\ 2+N+3h+2n_y+2n_P+n_Z .                                  \tag{270}
\]
Here $N$ counts the torus coordinates, $h$ counts the distinct two-dimensional homogeneous blocks, and $n_y,n_P,n_Z$ count the distinct endpoint columns, rows (269) and vertex primitives (268) respectively. We have allowed only noncharacteristic edge modulations in this proof.

First the matrix representation. Write the following triangular blocks, one system per vertex basis vector and keeping all line columns separately. Their middle spaces are direct sums of two-dimensional blocks over incident lines:
\[
 G=\begin{pmatrix}
      1 &(b_e P_{e,v})_e& Z_b\\
      0 & \operatorname{diag}(\Lambda_e H_e)&(\Lambda_e y_e)_e\\
      0&0&E_*
   \end{pmatrix},\qquad
 \mathcal A=
   \begin{pmatrix}
      0 &(b_e\pi_{e,v})_e&0\\
      0 &\operatorname{diag}(A_e+d l_e I)&(\eta_e)_e\\
      0&0& d f_*
   \end{pmatrix},
 \quad f_*=i(\sigma k R_a-\xi\cdot(x-a)),\quad E_*=e^{f_*}.
\]
We have $E_*=\Lambda_e E_e$ for every incident line, and $\partial G=\mathcal A G$ in analytic differentials. In particular $d\mathcal A=\mathcal A\wedge\mathcal A$ in algebraic differentials, by the identities of §3 first in independent spatial variables, then by restriction. Use also the separate lower blocks of (263) for all segment columns, all scalar torus factors and the homogeneous blocks. The form $G^{-1}(dG-\mathcal A G)$ and all the other blocks obey the Maurer–Cartan equation. As in §5.1 of [segments-all.md](segments-all.md), the rank of the independent scalar forms is the dimension of a constant Lie subalgebra $\mathfrak h$ of the following triangular algebra.

The diagonal is the torus Lie algebra and all the $\mathfrak{sl}_2$'s, embedded by their weights and repetitions. The first off-diagonal spaces are the columns of (263) and a row for each $(\text{line},v)$, with the indicated repetitions and multipliers $b_e$. Indeed the $23$ entry of the form is precisely the original endpoint column form and the $12$ entry is $b_e$ times
\[
           dP-\Lambda\pi H-P(\Gamma+\alpha_l I),
\]
where $\Gamma$ is the traceless form of the homogeneous block and $\alpha_l$ is the linear combination of the logarithmic forms belonging to $l$. The second off-diagonal entries are one scalar per vertex basis vector. These are the only free positions of the form, as can be seen by triangular multiplication. They constitute a Lie algebra: the bracket of a row and a column contributes to these scalar positions by their product with the incidence coefficients. The diagonal acts by the indicated weights; the second off-diagonal positions commute with all strictly upper triangular positions.

#### 5.1. The first off-diagonal entries

Projection to the whole diagonal is surjective by §5.2 of [segments-all.md](segments-all.md): independence of the logarithmic forms, absence of algebraic Riccati solutions and inequivalence of distinct homogeneous systems are exactly what it uses. The last two facts hold on either spatial base by §4 above.

Quotient out the second off-diagonal positions. The first off-diagonal modules have no repetitions. To verify this, only modules for the same (line, $c$) need to be compared. The column torus character is minus the weight of $i(\sigma k R_a-\lambda t)$; the row character is minus the weight of $l=-iv\cdot X$. On a given line, distinct endpoint systems have distinct arguments modulo constants because $\rho,t$ are independent and the distinct radicals $\sqrt{\rho^2+(t-t_a)^2}$ are independent modulo linear forms in $\rho,t$. This last fact follows from the disjoint pairs of linear factors over the complex numbers, by independent square classes in the two-variable field. The axial coordinates here are referred to a common origin on the line. Row characters are distinct for distinct $v$ by independence of the transverse coordinates. A row character cannot coincide with a column character since that would make $R_a$ affine. All these characters are nonzero. Modules for different homogeneous blocks are distinguished by the action of the corresponding simple factor.

The kernel over the diagonal in this quotient therefore splits into whole modules as in §5.3 there, using the separate simple factors and torus projections. A missing column would imply (264), contradicted by (265). Even on the algebraic wall base, the column in (264) is algebraic over $\mathbb C(\rho,t)$ by relative differentials, since the displayed data use just those two variables. They are independent by §4, as required for the trace argument.

For a missing row the central torus element argument in the same proof yields a constant row $C$ for which
\[
                  dP-\Lambda\pi H-P(\Gamma+\alpha_l I)
                                      =-C(\Gamma+\alpha_l I).
\]
Putting $B=(P-C)(\Lambda H)^{-1}$ gives
\[
                        dB+B(A+d l\,I)=\pi .                        \tag{271}
\]
The data on the right and in the coefficient matrix use only the two transverse components $X$ and their algebraic radius. Thus $B$ would be algebraic over that two-coordinate field. But then $d(B\Lambda H)=\Lambda\pi H$ has zero period along a small transverse circle after a finite number of turns.

Choose a homogeneous column $(h,\rho h')^t$ with $h=\log\rho+O(1)+O(\rho^2|\log\rho|)$, $\rho h'\to1$, at zero, constructed in §4. Identity (271) over the transverse plane allows this choice independently of any initial conditions of $H$ on the wall. On a positive small circle about $X=0$, $X=\rho n(\theta)$, $n=(\cos\theta,\sin\theta)$ in a right-handed frame with $e$ third, the period is
\[
    -\int_0^{2\pi} e^{-i v\cdot X}
             \big(i\rho (v\cdot n)h+\rho h'\big)\,d\theta
                                      \ \longrightarrow\ -2\pi.
\]
For rigor an algebraic branch of $B$ might have singularities on that circle. Choose arbitrarily small positive radii at which the complex circle $X_1^2+X_2^2=\rho^2$ is not contained in the pole or branch divisor, possible since only finitely many such curves can be components. Perturb the loop within this complex curve to miss the finitely many bad points while retaining its winding. On the curve the right-hand form is holomorphic with the same period, since $h,\rho h'$ are constant. After finitely many turns the algebraic branch returns and $\Lambda$ is single-valued. Thus a positive integer multiple of the nonzero period would be zero. This proves that every row is present.

#### 5.2. The second off-diagonal entries

In the projected algebra we have every pure first off-diagonal element. Lift one pure row and one pure column, with any second off-diagonal components. Their bracket has just the second off-diagonal entries. Choose the row for $(\text{line},v)$ and the endpoint column for $(a,\sigma,\text{line},\lambda)$. They meet only at the specified $(a,\sigma,\xi)$ since $\xi=v+\lambda e$. Their product can be chosen to equal one. The bracket then has the coefficients $b_e$ across the chosen basis at that vertex. As $e$ varies, these coordinate functionals span the full dual of the space of incident vectors, because it is a subspace of the coordinate space on the lines. Thus every central position can be separated. This proves fullness of $\mathfrak h$. The ordinary differential rank of the restricted spatial coordinates is two, so the same kernel dimension argument as for (262) proves (270).

### 6. Returning the rank bound to the actual zero

If the spatial coordinates have transcendence degree two, (270) is the full possible transcendence degree over $K$ after accounting for the determinants of the $H$'s. The $Z_b$'s are independent over all previous generators. If the spatial coordinates have transcendence degree three, at most one transcendence degree may be lost. In this case either zero equation with a nonzero collected coefficient of a $Z_b$ eliminates an entry, and its conjugate eliminates another distinct entry, since their endpoint signs $\sigma$ differ. Indeed the coefficient is a polynomial spatial combination for one fixed $\xi$ times the nonvanishing exponential $e^{i\xi\cdot x}$. Thus on either base every collected vertex coefficient must vanish.

We explain why local constants in splitting the panel primitives cannot now cancel the incident plane. Fix a real wall point on the patch and **freeze only the polynomial multipliers** of the remaining $K_{\xi,F}$ at this point. For each fixed $\xi$ their oriented edge boundary has zero net endpoint coefficients on every supporting line by the vanishing just proved. This means zero oriented chain on every line: the distributional derivative of the finite compact piecewise constant edge multiplicity consists of those endpoint coefficients, and zero derivative makes that multiplicity constant, hence zero. The curl identity of §2 then gives zero gradient for the frozen sum of normalized panels of that frequency on the entire own exterior. It is a constant there by connectedness. This constant vanishes since the corresponding sum before normalization decays at infinity and $e^{i\xi\cdot x}$ has unit modulus on some real ray to infinity, including for complex $\xi$. Taking the limit at the frozen point proves exact cancellation of the undifferentiated panel terms evaluated there. This works point by point on the real patch. When the coordinates are algebraically independent, the vanishing polynomial coefficients in fact vanish identically in space and the same argument removes these panel terms throughout the own exterior.

It remains to include the point and line remainder with the polynomial spatial multipliers of §2. In the coordinate-degree-two case the independence in (270) first removes the noncharacteristic endpoint columns with nonzero coefficients. The incident exponential would then have to share its weight with an endpoint exponential. This would make some $R_a$ affine, already excluded. In the coordinate-degree-three case the two disjoint zero equations would again eliminate two independent entries if an endpoint column remained with nonzero coefficient. With no such term, the argument for the two Laurent equations in §4.1 of [segments.md](segments.md) applies. In the exception of a single remaining radical amplitude of modulus one identically, decay is available for the **whole original scattered sum** because the cancellation of the other terms in this case holds throughout the own exterior, off the lines. The amplitude would contradict that decay. This completes the proof.

The result specifically tests the exact zero at the physical boundary after an infinite angular reconstruction. It does not exclude arbitrary smooth planar sources, the characteristic-edge limit of this proof, infinitely many panels accumulating on a set, or a panel meeting the unknown wall. The passage from a finite tested array to its closure can lose the differential rank argument. Such a passage cannot establish (T) from this test.
