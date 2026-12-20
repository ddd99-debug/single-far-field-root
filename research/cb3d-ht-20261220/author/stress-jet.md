# Stress test of the paired-jet controls

This is an informal, author-side mathematical stress test of [jet-controls.md](jet-controls.md), SHA-256 `fbf53d6df821a372089e3f051f5505aca34b836e2cfd73f8067e2b3680965649`. I wrote [spectrum.md](spectrum.md), SHA-256 `15bdd76bfba1dea662a327eadb241d8fcd26c618e8503fee130e6b777b87008e`, used for the room construction. I did not write or modify the control manuscript. This is not an independent verification submission.

**Outcome.** I found no contradiction to (44)–(47) or the stated linear cost with the given uniform smooth-profile hypotheses. There is a real counterexample to replacing those hypotheses in the strong estimate by small physical slopes alone, even on an actual exactly double level. The weighted missing mean has better stability than the pointwise conclusion. Below I derive a weak version with an $L^2$ budget on the scaled profiles and no angular derivative budget. This separates the limitation in the counterexample from the obstruction that persists.

## 1. Sign, normalization and constants

Use $F$, $A$, $B$, $u,v$, $s,t$, $\vartheta$, $\mathcal L$ and $t_i$ of the manuscript, with $s$ the unscaled distance in the parabolic quadrant. The harmonic quadratic is $2Auv$ and the pure fourth sine polynomial is $4Buv(u^2-v^2)$. The other degree-four term is $-(\mathcal L A)uv(u^2+v^2)/6$, since the Laplacian of $uv(u^2+v^2)$ is $12uv$. Therefore the two inward derivatives, in order at $v=0$ and $u=0$, are
\[
    2s A+s^3(4B-\mathcal L A/6),\qquad
    2s A+s^3(-4B-\mathcal L A/6)
\]
up to $O(s^4)$. The cubic field coefficient is zero by harmonicity and zero axial traces. In the Eulerian boundary derivative, displacement outward contributes the positive inward derivative. The metric factors cancel, and differentiating the weight $\sqrt r$ on a zero trace adds no term. The reflection $(u,v)\mapsto(-v,-u)$ sends $t$ to $3\pi/2-t$. On the full homogeneous polynomial circle the $\sin nt$ harmonic is odd for $n=4,8,\ldots$. It is important that this is a full polynomial coefficient. The value of a quarter-arc sine projection at finite radius could have lower-degree contributions.

An independent normalization check uses the planar map $z\mapsto z^2$ from the quadrant to the upper half-plane. For harmonic boundary data $g_0(\rho),g_1(\rho)$ compactly supported in $1<\rho<2$ on the two rays, the Poisson kernel gives the coefficient of $\rho^n\sin nt$ for even $n$ as
\[
      \frac{2}{\pi}\int_1^2 \rho^{-n-1}
                   \bigl(g_0-(-1)^{n/2}g_1\bigr)\,d\rho .            \tag{S1}
\]
Indeed the Taylor coefficients of the Cauchy kernel on the real axis are $x^{-j-1}$, $j=n/2$, and the two changes of variables are $x=\pm\rho^2$. Thus degree two takes the sum and degree four takes the difference.

To check the Helmholtz correction another way, freeze the potential at a fixed Fourier index $l$ in $\vartheta$, writing $\lambda$ for the scalar value of $\mathcal L$. The regular radial solution of the separated sine mode has expansion
\[
    R(\rho)=\rho^n\left(1-\frac{h^2\lambda\rho^2}{4(n+1)}
                                       +O(h^4\rho^4)\right).
\]
For small $c>0$ depending on $\lambda$, the second solution
\[
                 2n R(\rho)\int_\rho^{c/h}\frac{du}{u R(u)^2}
\]
has unit leading singular coefficient. On $1\le\rho\le2$ its order-$h^2$ relative term has coefficient of $\lambda\rho^2$ equal to
\[
         -\frac1{4(n+1)}+\frac{n}{2(n+1)(n-1)}=\frac1{4(n-1)}.
\]
For $n\ge4$ the integrated next-order contribution on that compact annulus is $O_\lambda(h^4)$, and the finite upper-limit regular correction is $O_\lambda(h^{2n})$. This agrees with the test in (45) and confirms its sign. This fixed-mode calculation does not itself justify a uniform estimate across the angular series. That control is addressed below.

Inserting the traces, applying the constant-potential correction to their leading term and moving $\mathcal L$ onto the whole product $A t_-$ yields the bracket
\[
          4B t_+-(\mathcal L A)t_-/6+\mathcal L(A t_-)/(2(n-1)).
\]
The scaling $G=h^{-1}F'(h\xi,h\eta)$ gives exactly $h^{n-1}\dot B_n$. Finally,
\[
  \det(A,\mathcal L A)=2W'/a,\qquad
  \det(A,\mathcal L(Af))=\tfrac2a(W'f+2Wf')
\]
for a real scalar $f$. These produce the coefficient $2/[a(n-1)]$ on $Wm_-'$ and $(4-n)/[3a(n-1)]$ on $W'm_-$. At $n=4$ the latter vanishes. The period condition in the first-order row for $W$ nowhere zero is precisely integration of $(|W|^{(4-n)/6}m_-)'$. If $W$ has zeros, the stated one-dimensional cokernel conclusion is inapplicable. If $J=\det(A,B)$ is nonzero somewhere, $m_+$ can supply the weighted mean at that order. This is no simultaneous-control proof.

## 2. Energy, singular test and the high-degree extraction

The check is on a fixed double chamber. For a profile family bounded in the scaled smooth topology, the local boundary size is $O(h)$, its transverse derivative is $O(1)$, and fixed azimuthal derivatives have the same respective bounds. A collar lift in an $O(h)\times O(h)$ quadrant box has $L^2$ norm $O(h^2)$ and $H^1$ norm $O(h)$. The two lifts can be disjoint since the supports are a distance at least $h$ from the vertex along each ray. The Hadamard integrals are $O(h^3)$ because of two conormal factors $O(h)$ and width $O(h)$; the fixed three compensation directions have an invertible derivative matrix, so their far lifts cost $O(h^3)$ in $H^1$. These estimates give the manuscript's global $H^1$ bound after the resolvent on the complement of the double space is used. The missing two coordinates are fixed by the zero-inner-product gauge: the Eulerian normalization matrix is skew at first order since the domain variation of the boundary mass has zero integrand. It can be canceled by an orthogonal rotation of the basis. No uniformity in a vanishing spectral gap is available or needed.

In the exact parabolic chart the only azimuthal dependence of the differential expression is through $\partial_\vartheta^2$. For the zero-trace solution after subtracting the lift, difference quotients commute with the equation. The local $H^1$ bound on each next quotient follows on a smaller chart by the energy inequality because its $L^2$ norm is controlled by the previous angular $H^1$ estimate and the differenced source is a bounded energy-dual functional. This reasoning applies at the corner with a cutoff in the transverse variables, without differentiating through either face. The scale change then gives $\|\nabla_{\xi,\eta}G\|_2=O(1)$, since the area contributes $h^{-2}$ and $\partial_\xi G=F'_u$. On a dyadic annulus of radius $T$ away from the support, transverse angular Poincaré gives $\|G\|_2=O(T)$. The annulus containing data admits the same bound by first removing the bounded scaled lift. The estimates hold for any fixed number of $\vartheta$ derivatives.

For the inner comparison with the frozen disk I checked the following issues.

* On a fixed small disk the bracket difference is $O(h)$ times a differential operator of order two in $\vartheta$. After the $h^2$ prefactor the error in the source is $O(h^3)$ in $L^2$, using the angular estimates. The frozen problem has transverse coercivity independently of the azimuthal frequency for small $h$, since the positive part of its reaction is uniformly bounded by $Ch^2$ and the high angular modes improve coercivity.
* The uniform all-order transverse bounds near zero follow from the separated-square proof. In the $l$-th azimuthal coefficient the potential is $h^2[(\sqrt a\pm h\xi)^2+(1/4-l^2)/(\sqrt a\pm h\xi)^2]$. The one-dimensional eigenvalues and the positive coefficient in the opposite initial-value comparison are comparable with $p^2+h^2l^2$ for $p\ge1$. The exponential gain in the separated side solution is thus in $p+h|l|$, **not uniformly in $|l|$**. The manuscript separately supplies angular data bounds from the difference-quotient argument. The complex initial-value bounds on a small bidisk cost only an exponential of a small multiple of $p+h|l|$, so any fixed transverse derivative is controlled after summing the $p$ series. A shrinking angular holomorphic radius as $h\to0$ causes no contradiction.
* A moment functional for a specified degree-$n$ coefficient exists on the unit quadrant disk by invertibility of the Gram matrix of all monomials through degree $M$. Scaling it to a radius $d$ gives $L^2$ cost $O(d^{-n-1})$ in two variables. A uniformly bounded $(M+1)$-st derivative gives remainder $O(d^{M+1-n})$. With $d=h^\gamma$ both terms have higher order than $h^2$ under the stated choices. This argument extracts the full polynomial coefficient even if the original curved solution has lower-degree contributions to a finite-radius sine projection.
* On the frozen disk odd reflection across both axes is legitimate. Its degree-$n$ sine projection starts at order $n$ by full-circle harmonic orthogonality, so multiplying the frozen test residual $O(h^4\rho^{2-n})$ by that projection is integrable at zero. The factor for the inner normal is $2n\int_0^{\pi/2}\sin^2(nt)\,dt=n\pi/2$. Transferring only at a fixed inner arc and separately transferring the degree-$n$ coefficient avoids divergent terms of the curved problem.
* Outside the inner arc the dyadic cost is bounded by a constant times $\sum_T(h^3 T^{3-n}+h^4 T^{4-n})$. This is $O(h^3)$ for every fixed $n\ge4$, including $h^4|\log h|$ for the second term when $n=4$. At the outer cutoff radius $T\asymp h^{-1}$ the differentiated test costs $O(h^{n+2})$ pointwise and has integrated error $O(h^n)$. Thus the ring and far compensation have not been confused with the singular response.

The estimates here concern a separate small-velocity derivative for each finite $h$. They furnish no common radius of nonlinear solvability for all $h$ and no uniform constants as $n\to\infty$.

## 3. A true counterexample to a slope-only strengthening

The following is a counterexample to a tempting **stronger** reading of the smallness premise. It does not refute the stated scaled $C^\infty$ result. We first ensure that the angular term used in the example is present on a genuine exactly double chamber.

### 3.1. A chamber with $W\ne0$ on an arc

Start with the $S,Z$-symmetric double chamber in §2 of spectrum.md at physical squared frequency one. Use the $Z$-odd and $Z$-even normalized eigenfunctions $o,e$. The odd mode is a ground state on the half $z>0$. Indeed that half is connected by the profile coordinates, its Dirichlet form corresponds to the odd sector by odd reflection, and the first eigenvalue of the entire room lies strictly below one and is simple and even. Choose the odd mode positive on this half. At the right seam its quadratic coefficient $A_o$ is not identically zero. Otherwise the least nonzero transverse homogeneous degree on the circle would be even and at least four by the equation, analyticity and zero traces. Its coefficient is analytic along the circle and thus nonzero somewhere on the positive-height half. The leading sine then changes sign inside the quadrant, contradicting positivity.

If $\det(A,A')$ is not identically zero already, take this chamber. Otherwise $A_e$ vanishes identically: on intervals where $A_o$ does not vanish the ratio $A_e/A_o$ is constant, analyticity extends the relation, and opposite $Z$ parities force the constant to be zero. The first transverse polynomial for $e$ thus has even degree $p\ge4$ and is $s^p D_p(\vartheta)\sin(pt)$ with $D_p$ analytic and nonzero somewhere. We show that a supported, exactly compensated deformation breaks the proportionality.

Use a nonnegative nonzero smooth radial bump $\chi$ compact in $(1,2)$. Choose a nonnegative angular bump $g_1$ on a short arc where $A_oD_p\ne0$ and a nonnegative bump $g_2$ on a disjoint arc where $A_o\ne0$, leaving another open interval on which both bumps vanish. Move the $v=0$ side with scaled profile $\chi(\rho)(g_1-c_h g_2)$ and use the $S$ copy. Choose $c_h$ as the ratio of the two positive Hadamard integrals for the $oo$ row from the unsigned bumps. This kills that row exactly at first order before the distant compensation. The ratio tends to a positive finite $c_*$, since after division by $h^3$ the integrals tend to positive integrals of $A_o^2$ times the bump and a positive metric factor. The $oe$ and $ee$ rows are $O(h^{p+1})$ and $O(h^{2p-1})$ respectively. Thus the three fixed far controls have first velocities $O(h^{p+1})$. The exact local double-level construction of spectrum.md applies at each such fixed $h$, with all velocities real.

In this tangent direction the derivative of the even basis vector has $H^1$ norm $O(h^{p-1})$ by the same lift and gauge argument, using its own boundary data. The scaled field $h^{1-p}\dot F_e(h\xi,h\eta,\vartheta)$ has uniformly bounded transverse energy and all fixed angular estimates. At degree two the following limit holds in every fixed angular smooth norm:
\[
 h^{3-p}\dot A_e
       \ \longrightarrow\
       \frac{2p}{\pi}\,D_p(g_1-c_*g_2)
                         \int_1^2\rho^{p-4}\chi(\rho)\,d\rho .          \tag{S2}
\]
For a direct proof the limiting quadrant data are $p\rho^{p-1}D_p\chi(g_1-c_*g_2)$ on the first side and zero on the second. Local weak compactness on fixed annuli, angular Poincaré after lifting, and the scaled equation give the harmonic limit with finite transverse energy. The zero-data finite-energy harmonic quadrant problem has unique zero solution: in the log-radius strip the energy is the ordinary Dirichlet energy, and angular Poincaré supplies $L^2$ so that testing by the function is valid by cutoff approximation. The solution for the given data is the Poisson solution after squaring the quadrant, which has finite energy by conformal invariance and smooth compact line data. The uniform corner estimates of §2 give convergence of each fixed jet there, by compactness on a smaller square, also with angular derivatives. Formula (S1) now gives (S2). Equivalently one can use the inner-arc method with $n=2$ at leading order only. No order-$h^2$ remainder for that lower index is assumed.

The limit in (S2) is nonzero and cannot be proportional to $A_o$: it vanishes on the unused open interval. Hence for some sufficiently small fixed $h$, $\dot A_e$ is not proportional to $A_o$. In the basis $(o,e)$ the variation of the Wronskian at the initial zero $A_e$ is $A_o\dot A_e'-A_o'\dot A_e$, which cannot be identically zero by analyticity on the unchanged collar. A sufficiently small genuine variation on the compensated level therefore gives $\det(A,A')\ne0$ on some arc. If desired a further arbitrarily small supported $Z$-breaking motion in a disjoint disk with its three exact compensations preserves this strict property by continuity of the finite-collar jets. The resulting chamber is held **fixed** in the following test.

### 3.2. High angular oscillations at a small physical slope

Choose an open subarc where $|W|$ is bounded below. Let $\chi\in C^\infty_c(1,2)$ be real with $I=\int_1^2\rho^{-2}\chi(\rho)\,d\rho\ne0$. For an integer $N$ and a small $h$ prescribe the two real velocities by
\[
      t_-= (h/N)\chi(\rho)\sin(N\vartheta),\qquad t_+=0 .
\]
Use the same exact spectral compensation and gauge at each fixed pair $N,h$. For **fixed** $N$, (47) applied to the fixed profiles $t_i/h$ gives
\[
             \det(A,\dot B_4)=
                     \frac{4I}{3\pi a}W\cos(N\vartheta)+o_N(1)
                                  \qquad(h\downarrow0).              \tag{S3}
\]
Also $\dot A=o_N(1)$, by the leading degree-two calculation (S1) with the two signs now adding and $t_+=0$. This latter application uses the same finite-energy limit as (S2) with boundary order one. Hence the result applies also to the derivative of the full determinant $\det(A,B)$.

For every $N$ choose a sufficiently small $h_N<1/N$ tending to zero so that the sum of the two sup-norm errors just used is at most $1/N$. The supported physical velocities have amplitude $O(h_N/N)=o(h_N)$. Their transverse first derivatives are $O(1/N)$ and angular first derivatives $O(h_N)$, including smooth metric changes. The fixed far compensations are $O(h_N^4/N)$ in every fixed norm by the Hadamard bound. Consequently the physical $C^1$ norms go to zero. But the sup norm in (S3) stays bounded below on the chosen arc since for all sufficiently large $N$ that arc contains a point with $|\cos(N\vartheta)|=1$. Thus a small physical slope together with $o(h)$ amplitude does **not** force a small strong perpendicular derivative.

There is no inconsistency with the claimed result: $t_-/h$ is not small in all scaled smooth norms. This example compares derivatives on exact spectral curves. It does not claim that a finite shape change solves the edge equation or that this oscillation cancels a prescribed fixed smooth error.

## 4. The lost mean is stable against rough angular profiles

Here is a complementary attempt to defeat the mean obstruction. It gives a stronger **weak** form of (45). Keep the real profiles smooth for each fixed $h$, but impose only
\[
         \|t_0\|_{L^2((1,2)\times S^1)}+
         \|t_1\|_{L^2((1,2)\times S^1)}\le1 .                         \tag{S4}
\]
Then (45) holds with its $o(h^2)$ uniform **after testing against each fixed smooth angular function**. Derivatives on the right may be taken distributionally. This is useful because $1/W$ is a fixed smooth weight on a chamber with $W$ nowhere zero.

### 4.1. Resolvent transposition

On the fixed chamber, the inverse of the shifted Dirichlet operator on the orthogonal complement of its double null space maps $L^2$ boundedly into $H^2$. In detail, the spectral gap gives $L^2$ and form bounds. Interior and open-face $H^2$ estimates apply off the seams. At a seam, in the coordinates and weight of the manuscript the forced equation has principal part
\[
              \partial_u^2+\partial_v^2+c(u,v)\partial_\vartheta^2
\]
with smooth positive $c$ on the closed collar and bounded potential. The forcing in the chart is $L^2$ since all metric factors are smooth and nonzero. Reflect the solution and right side oddly across each axis, and $c$ and the potential evenly in the two reflected coordinates. This gives a weak solution in a full box: test with the double odd part of a smooth test, using the two zero traces. The principal expression is in divergence form since $c$ is independent of $\vartheta$, with Lipschitz uniformly positive coefficients after reflection. The interior difference-quotient $H^2$ estimate on the full box gives the required estimate up to the corner. In that estimate the differenced leading coefficients cost a bounded multiple of the old gradient, and the differenced $L^2$ right side is bounded in the energy dual; a smaller-box energy estimate on each first difference quotient gives the bound. A finite cover suffices. The conormal of the resolvent output therefore has an $L^2$ trace bounded by the input $L^2$ norm, by taking the trace of the first derivatives on the Lipschitz chamber.

The moving Dirichlet values of $\dot\psi$ have physical boundary $L^2$ norm $O(h^{3/2})$ from (S4), the $O(h)$ conormal, and the width factor. The compensation coefficients remain $O(h^3)$ by Cauchy–Schwarz on the fixed profile annulus. Pair $\dot\psi$ with an arbitrary $L^2$ input projected off the double space and integrate against the shifted resolvent solution just estimated. The homogeneous interior equation gives only the boundary pairing of the prescribed trace against the resolvent conormal, in absolute value. There is no null-space term by the chosen gauge. Thus
\[
          \|\dot\psi\|_{L^2(Q)}\le C h^{3/2},\qquad
          \|G\|_{L^2(\rho<c/h,\vartheta)}\le C h^{-1/2},              \tag{S5}
\]
where the scaled volume measure is $\rho\,d\rho\,dt\,d\vartheta$. The second factor uses $h^{-1}$ in the definition of $G$ and $h^{-1}$ from the transverse change of measure in norm. This proof does not bound the smooth shape derivative's energy uniformly over the rough profile class.

### 4.2. Inner transfer and outer remainder under a fixed angular test

On the inner disk apply $K=(1-\partial_\vartheta^2)^{-N}$ to $G$, taking a fixed sufficiently large integer $N$. This commutes with both local operators. To recover any fixed smooth test, pair $KG$ with $K^{-1}$ applied to that test. The $L^2$ norms of the finitely many angular derivatives needed below are $O(h^{-1/2})$ by (S5). Local transverse energy estimates give the same bound on a smaller disk since the axes are homogeneous there. For the difference of the smoothed solution and its frozen replacement the source is therefore $O(h^{5/2})$ in $L^2$, and so is the transverse $H^1$ error. On a fixed annulus strictly below the artificial outer radius and above zero the transverse $H^2$ estimate gives the needed arc traces of this size, taking two more angular derivatives of the comparison as necessary. The square argument of §2 gives uniform transverse derivative bounds $O_M(h^{-1/2})$ up to each chosen order $M$, in angular $L^2$. For this last assertion one can take the square sum over $l$ after bounding the separated kernels by a polynomial in $p+h|l|$ times its decaying exponential and summing $p$; any additionally required finite angular derivatives can equally be paid by $K$.

The coefficient-error bound of §2 now becomes
\[
   C_M\left(h^{5/2-\gamma(n+1)}+
                         h^{-1/2+\gamma(M+1-n)}\right).
\]
Take $0<\gamma<1/[2(n+1)]$ and then $M$ with $\gamma(M+1-n)>5/2$. This gives $o(h^2)$. On the frozen disk the singular-test remainder after angular testing is $O(h^{7/2})$ instead of $O(h^4)$, still sufficient, since the regular sine projection vanishes through degree $n-1$. This proves the required inner transfer.

On the outer annulus, move angular operators onto the fixed smooth test. Both radial weights $\rho^{1-n}$ and $\rho^{2-n}$ are square integrable from the fixed inner arc to infinity with measure $\rho\,d\rho$ for $n\ge4$. Thus (S5) gives $O(h^{5/2}+h^{7/2})$ for the nonconstant-coefficient and constant-potential errors. The cutoff cost is $O(h^{n+1/2})$ by its pointwise bound, the square root of the scaled annular area and (S5). Taylor expansion of the original fixed conormal gives $O(h^3)$ paired face errors by (S4). This proves the asserted weak version of (45), uniformly over (S4).

The same proof at $n=2$ gives, to leading order only,
\[
                    h\dot A=\frac4\pi A\int_1^2\rho^{-2}t_+\,d\rho
                                    +o(1)                              \tag{S6}
\]
after any fixed smooth test. Use just $\rho^{-2}\sin2t$ in the outer region: the potential error is bounded by $C h^2\rho^{-2}$ acting on the smooth test and costs $O(h^{3/2})$ by (S5). In the inner comparison one may still use the frozen disk, where the uncorrected test residual is integrable against the regular second projection and costs $O(h^{3/2})$. The inward singular normalization is unchanged.

### 4.3. Consequences for the interpolation attempt

For velocities $h$ times (S4), $n=4$ and $B=0$ with nowhere vanishing $W$, (47) therefore still gives
\[
                \int_{S^1}\det(A,\dot B_4)/W\,d\vartheta=o(1).
\]
Indeed $m_-$ for the unit profiles enters only by its derivative, whose integral on the circle is zero. Also $\det(\dot A,B)=0$ here. For velocities $o(h)$ in scaled $L^2$, even without $B=0$, the variation of $\det(A,B)$ tends to zero against each fixed smooth test, by (45) and (S6). This explains why the high frequencies of (S3) defeat a strong small-slope estimate but cannot by themselves correct a fixed nonzero smooth residual in that small-budget class.

There is also a direct linear summability restriction. On a single fixed reference room, linear responses to finitely many signed annular velocities with scaled norms $h_j a_j$ have absolute value against each fixed smooth test bounded by $C\sum_j |a_j|$ for all sufficiently small $h_j$, by the preceding uniform estimates. The bound passes to an absolutely summable series of those linear responses. In particular the tail of a fixed smooth flat velocity decomposed by a smooth dyadic partition has vanishing tested response: its values on $s\asymp h_j$ are $O_M(h_j^M)$ for every $M$. This statement estimates the linearized tail. It does not identify a formal series of tangents with a nonlinear deformation preserving the spectrum, nor does it bound the responses on a sequence of new rooms. Contributions at fixed radii, unbounded budgets, or a genuinely nonlinear realization remain outside this obstruction. A Borel prescription of wall jets alone would not supply the missing analytic or physical equality.
