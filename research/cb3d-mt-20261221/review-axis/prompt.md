Run_id: 20261221T041045Z_59e7a66f9955. Statement: In the original three-dimensional exterior Dirichlet problem let $k>0$ and let $d$ be a given unit vector. The **only** incident field is $p(X)=\exp(ikd\cdot X)$ with coefficient exactly one. A legal material is a nonempty bounded path-connected open subset $A$ with connected compact smooth embedded one-sided complete boundary and connected own exterior $G_A=\mathbb R^3\setminus\bar A$. Write $u=p+v$ for its total field in the whole exterior, $(\Delta+k^2)u=0$, $u|_{\partial A}=0$, $v$ outgoing with far field $F_A$ in the convention $e^{ik|X|}F_A(\widehat X)/(4\pi|X|)+O(|X|^{-2})$.

Fix a plane through zero containing $d$, write $M$ for its reflection, $x$ for an oriented unit normal coordinate, and prescribe any oriented unit line direction $e$ in that plane. There exists **one** legal material $A$, with $|A\triangle MA|>0$, such that
1. The line $\mathbb R e$ pierces a spherical part of its wall at two points $P_\pm=\pm b e$ with $b>0$. At each point $\partial A$ and $\partial(MA)$ meet transversely with a visible mirror cone. Both complete outward rays belong to the unbounded common exterior. The full complex normal pressures at **both** points are zero.
2. The true total satisfies
$$
      \partial_x u(t e)=0\qquad(t>b\ \text{or}\ t<-b).
$$
Thus for $\eta=1$ any disjoint sampling intervals placed on the outward ray from $P_+$ in direction $e$ have both endpoint readings exactly zero, with no summability restriction whatsoever.
3. For $L=\Re\partial_x u$ the fluid-side mirror differential at $P_+$ has rank one as a real scalar differential and its kernel in the mirror plane is exactly $\mathbb R e$. Consequently the readings have a fixed nonzero sign sufficiently close to $P_+$ on each other fixed strict visible ray. At exposed points of the reflected wall arbitrarily close to $P_+$ the original total is nonzero, and $F_A\ne F_{MA}$.

This is a whole-line-direction realization at true transverse crossings. The tangent, aperture and sample origin belong to this construction. They need not be those of a right-angle reference design. It is not a result for infinitely many directions at the same crossing, nor an example of equal far fields.
. Proof:
# theorem thm:mt-axis

## statement
In the original three-dimensional exterior Dirichlet problem let $k>0$ and let $d$ be a given unit vector. The **only** incident field is $p(X)=\exp(ikd\cdot X)$ with coefficient exactly one. A legal material is a nonempty bounded path-connected open subset $A$ with connected compact smooth embedded one-sided complete boundary and connected own exterior $G_A=\mathbb R^3\setminus\bar A$. Write $u=p+v$ for its total field in the whole exterior, $(\Delta+k^2)u=0$, $u|_{\partial A}=0$, $v$ outgoing with far field $F_A$ in the convention $e^{ik|X|}F_A(\widehat X)/(4\pi|X|)+O(|X|^{-2})$.

Fix a plane through zero containing $d$, write $M$ for its reflection, $x$ for an oriented unit normal coordinate, and prescribe any oriented unit line direction $e$ in that plane. There exists **one** legal material $A$, with $|A\triangle MA|>0$, such that
1. The line $\mathbb R e$ pierces a spherical part of its wall at two points $P_\pm=\pm b e$ with $b>0$. At each point $\partial A$ and $\partial(MA)$ meet transversely with a visible mirror cone. Both complete outward rays belong to the unbounded common exterior. The full complex normal pressures at **both** points are zero.
2. The true total satisfies
$$
      \partial_x u(t e)=0\qquad(t>b\ \text{or}\ t<-b).
$$
Thus for $\eta=1$ any disjoint sampling intervals placed on the outward ray from $P_+$ in direction $e$ have both endpoint readings exactly zero, with no summability restriction whatsoever.
3. For $L=\Re\partial_x u$ the fluid-side mirror differential at $P_+$ has rank one as a real scalar differential and its kernel in the mirror plane is exactly $\mathbb R e$. Consequently the readings have a fixed nonzero sign sufficiently close to $P_+$ on each other fixed strict visible ray. At exposed points of the reflected wall arbitrarily close to $P_+$ the original total is nonzero, and $F_A\ne F_{MA}$.

This is a whole-line-direction realization at true transverse crossings. The tangent, aperture and sample origin belong to this construction. They need not be those of a right-angle reference design. It is not a result for infinitely many directions at the same crossing, nor an example of equal far fields.

## proof
The claim is exactly the real physical theorem in the statement. Local chapter references and labels are internal. The controlling geometry is the long disk and short contacts of edge-ray-base. Other geometric parameter examples and optional observations inside the component lemmas are not assumptions, and the earlier short disks are not used. The external vertex construction is not used. For the fixed forward estimate cited as sector or sp-screen see lines-base section 3 included below. The pressure tests are those in edge-ray-base, not the illustrative receiver list in illumination. We excerpt the required potential, thin limit, wall nonflatness, transposition and finite-complement arguments. We only use cost3-ball for the symmetric position, (R10)–(R11) and the pressure identity (R13); the comparison operator and the frequency transfer are in axis-frequency.


# Chapter lines-base

We give details of the thin-set limit used twice. A finite union of smooth compact arcs in a bounded ball has $H^1$ capacity zero. For an arc of bounded length use a Lipschitz cutoff equal to one up to distance $a^2$, tapering linearly in log distance to zero at $a$. Its $L^2$ norm goes to zero and its squared gradient integral is $O(1/|\log a|)$ by the $O(t^2)$ tube volume estimate on dyadic shells. Taking a finite maximum works for unions. One may smooth these cutoffs with slightly adjusted inner and outer widths.

Consider exterior Dirichlet solutions on a fixed enclosing ball, zero extended through all solids and equipped with the exact outgoing boundary operator for the scattered field. Suppose the solids contain a fixed smooth solid (possibly a finite disjoint collection, or empty), the extra material lying in shrinking neighborhoods of fixed arcs. Assume the limiting exterior is connected. The closed subspaces of $H^1$ of functions zero in the solids have weak limits contained in the subspace for the fixed solid. Conversely every element of that limiting subspace can be approximated strongly by functions in the varying subspaces. First approximate by smooth functions vanishing near the fixed solid, by the smooth-boundary zero-trace property, then multiply by one minus a cutoff as above, using a diagonal sequence. These statements apply even if the extra material has little smooth junctions exterior to the fixed solid.

For completeness the boundary form on this ball is
$$
 a(f,g)=\int (\nabla f\cdot\nabla\bar g-f\bar g)
                 -\int_{\partial B}(\mathcal T f)\bar g,\qquad
 a(U,g)=\int_{\partial B}(\partial_n p-\mathcal T p)\bar g,
$$
where $\mathcal T$ is the outgoing Dirichlet-to-Neumann map. It is bounded from $H^{1/2}$ to $H^{-1/2}$ with nonpositive real part in the trace pairing. For example each spherical degree has eigenvalue $({h_l^{(1)}})'(R)/h_l^{(1)}(R)$ at radius $R$. The squared modulus of $h_l^{(1)}(R)$ is $R^{-2}$ times a polynomial in $R^{-2}$ with positive coefficients. To see this, $R h_l^{(1)}(R)$ is a unit-modulus constant times $e^{iR}$ times a polynomial of degree $l$ in $i/R$ with real coefficients and constant one, by the elementary spherical recurrence. For $f=|R h_l^{(1)}(R)|^2$ the radial ODE gives
$$
 f'''+4(1-l(l+1)R^{-2}) f'+4l(l+1)R^{-3} f=0.
$$
With $f=\sum c_m R^{-2m}$ this gives
$c_{m+1}/c_m=(2m+1)(l(l+1)-m(m+1))/(2(m+1))$ up to the terminating index. Hence the real part of the logarithmic derivative for $h_l^{(1)}$ is between $-(l+1)/R$ and $-1/R$, and the Wronskian gives imaginary part $1/f\le1$. This proves the stated bound.

The form gains coercivity by adding twice the mass. The limiting homogeneous outgoing problem has only the zero solution by the positive imaginary Wronskians and interior continuation in the connected exterior. This proves uniform boundedness of the total solutions: divide an unbounded sequence by its $H^1$ norms, take a weak limit and use the strong testing approximation just proved. The limit solves the homogeneous limiting problem and vanishes. Compactness in $L^2$ and the coercive estimate then contradict normalization. For the bounded solutions the same argument identifies the limit and gives strong convergence by testing with the difference from a strongly approximating sequence for it. The equation yields smooth local convergence away from the changing sets, including on fixed smooth boundary pieces where the geometry remains unchanged. This uses the ordinary interior and homogeneous Dirichlet local estimates with nested smaller patches.


# Chapter illumination

# Finite simultaneous control by reflecting plates and a single plane

This auxiliary construction is for a *finite start* of the induction. The only incident field on any actual material is $p=e^{iz}$. The plane superpositions below describe a limit on a fixed compact set. They are never used as incident data on a final body. The limiting ideal plates will be thickened and joined at fixed positive dimensions before any infinite iteration. The starting idea of focusing with a single tilted disk came from the spectrum subproblem. Here we use weak demodulation to treat a finite array, including all multiple scattering. We work with $K=1$, $d=e_z$, $M(x,y,z)=(-x,y,z)$ and fix a point $P$ on the mirror.

## Finite controls needed

Take a fixed smooth compact receiver solid $C$ with connected exterior and closed boundary. Allow $C$ to depend smoothly on parameters in a sufficiently small closed box by smooth diffeomorphisms supported in a fixed ball. The field to be observed is the total field of this receiver inside a second fixed ball, with both balls initially far from the plates. We want to set, jointly,

* any finite jet of its complex physical pressure at $P\in\partial C$ in surface coordinates (the receiver chart there is fixed),
* finitely many values of $\partial_x U$ at distinct fixed fluid points, and optionally finitely many pressure jets at other distinct fixed wall points.

The plane responses of the central receiver alone for illuminations $e^{i\ell\cdot (X-P)}$ span this complex coordinate space even when $\ell$ ranges only over an open cap. Here jet coordinates are derivatives of the scalar normal trace in two wall coordinates, with no repetitions. We give details to avoid a spectral assumption on $C$. A complex annihilator gives a wall distribution $T$ and first derivatives of point masses $D$ at the exterior observation points (signed so that pairing with a field gives the claimed functional). Let $Z$ be outgoing with $(\Delta+1) Z=-D$ and exterior Dirichlet trace $T$. This is the free convolution $\Phi*D$, $\Phi=e^{i|X|}/(4\pi |X|)$, plus the solution for the residual Dirichlet trace. For smooth data, Green's formula and the scattered plane give
$$
 F_Z(-\ell)=\langle T,\partial_\nu U_\ell\rangle+\langle D,U_\ell\rangle
$$
for incidence $e^{i\ell\cdot X}$, where $\nu$ points from the solid into the fluid and the products are bilinear. Indeed the far field due to a homogeneous exterior solution with boundary data $T$ is $\int(T\partial_\nu p_\ell-p_\ell\partial_\nu Z)$, and the outgoing correction to $p_\ell$ removes the second term. For a dipole source, applying the exterior Green formula to that correction gives the additional evaluation of the scattered part, with the same sign as the free dipole term. Translation of the incident phase only multiplies each column by a nonzero factor.

For clarity about distributional data, one may construct the homogeneous solution by transposition. For a test function $f$ smooth with bounded support up to the wall, solve $-(\Delta+1)Y_f=f$, zero wall and outgoing. The cut-ball variational construction in sector.md and local elliptic estimates bound every fixed wall derivative of $\partial_\nu Y_f$ by finitely many norms of $f$. Define the solution paired with $f$ by $\langle T,\partial_\nu Y_f\rangle$. For smooth $T$ this is exactly Green's formula. Smooth approximations converging to $T$ in a sufficiently negative Sobolev space therefore give distributional convergence up to the boundary, smooth interior convergence by elliptic estimates, and convergence of outgoing fields off an enclosing sphere by the exterior representation. If the resulting homogeneous solution is zero in the open fluid, then $T=0$. In fact for any smooth wall test $g$ construct a smooth compactly supported $Y$ in the closed fluid with zero trace, normal derivative $g$, and $(\Delta+1)Y$ flat on the wall. The normal Taylor coefficients follow successively from the equation, and Borel extension with a collar cutoff realizes them. Its forcing is approximable in every finite smooth norm by tests supported in the open fluid, simply cutting it off in a shrinking collar. Hence $\langle T,g\rangle=0$. This argument suffices also with the smooth trace of $\Phi*D$ subtracted.

A zero pairing on a cap gives zero far field by real analyticity, then zero field off the observation points by Rellich and continuation. The distinct dipole singularities cannot be removable unless every coefficient vanishes. Now $T=0$ as just proved. This proves the span assertion, with complex coefficients. The same proof permits value observations with independent monopole coefficients. All the smooth receiver responses vary smoothly in the parameters near the reference solid.

## A planar estimate with its proof

Use a planar ellipse of the form $c+l\mathcal E$, with $l=\sqrt{L}$ large, and $\mathcal E$ a fixed bounded open ellipse in a two-plane. Translation identifies the plane with $\mathbb R^2$. The single-layer trace is convolution with the restriction of $\Phi$ and has Fourier multiplier
$$
 \sigma(\xi)=\frac{i}{2\sqrt{1-|\xi|^2}},\qquad
 \sqrt{1-|\xi|^2}=i\sqrt{|\xi|^2-1}\quad(|\xi|>1).
$$
Indeed damping by replacing 1 by $1+i\epsilon$ in the wave number, the Fourier transform in the plane reduces the equation for the fundamental solution to a one-dimensional ODE with derivative jump $-1$ and decaying branches. The limit follows by local integrability of the square-root singularity and rapid decay of the test transforms. Use the unitary Fourier transform for Plancherel, with phase $-i \xi\cdot X$.

Use the closure of test densities compactly supported in the open ellipse, with energy norm squared
$$
 \|b\|_{\mathcal S}^2=\int |\sigma|\,|\widehat b|^2.
$$
It controls the ambient $H^{-1/2}$ norm with an absolute constant. For any fixed finite ellipse it is equivalent to that norm on the closure: at bounded frequencies the Fourier transform is controlled by testing against a smooth cutoff times an exponential over the support, and at high frequencies the weights are comparable. The form with multiplier $\sigma$ has real part after rotation by $e^{-i\pi/4}$ equal to the squared norm divided by $\sqrt2$. Thus the single-layer trace equation $S b=-f$ is invertible in this space by Lax–Milgram. Its field is the outgoing potential with density $b$ and trace $-f$ on the ellipse. To see the field interpretation, the sheet distribution is locally $H^{-1}$ by the trace inequality. Convolution gives a locally $H^1$ field by elliptic regularity (equivalently subtract the Yukawa kernel to bound the local singular part), and smooth density approximation gives the trace form above. There is no boundary condition beyond the rim. For a fixed smooth density or distribution in this space the field is outgoing by the free-space formula outside a large ball. For the variational interpretation at a rim, see the thickening argument below.

Let the prescribed incoming trace on the plate be
$$
 f(c+lZ)=e^{il\beta\cdot Z}a_l(Z),\qquad |\beta|\le1,
$$
where $\beta$ is tangential, and $a_l$ belongs to a precompact smooth family on a fixed neighborhood of $\overline{\mathcal E}$. A smoothly extended and cut-off test has ambient $H^1$ norm at most $C l$, so $\|b\|_{\mathcal S}\le C l$. For each fixed $|\gamma|<1$ in the plane and smooth test $B$ on a neighborhood of that ellipse, as $l\to\infty$,
$$
 l^{-2}\left\langle b(c+Y), e^{-i\gamma\cdot Y}B(Y/l)\right\rangle
 =-\mathbf1_{\gamma=\beta}\,\sigma(\gamma)^{-1}
   \int_{\mathcal E} a_l(Z)B(Z)\,dZ+o(1).                      \tag{I1}
$$
The error is uniform for precompact smooth families of amplitudes and tests. We use a bilinear pairing with the displayed negative exponential.

Here are the details. For a fixed ambient smooth compactly supported $B$, the left-hand side is bounded in absolute value in the limit by $C\|B\|_2$, since $l^{-1}$ times the $H^1$ norm of its modulated rescaling approaches $(1+|\gamma|^2)^{1/2}\|B\|_2$. It is also bounded uniformly by $C\|B\|_{H^1}$. Every distributional limit is thus $L^2$ supported on the closed ellipse, with no rim mass. For $B$ supported strictly inside, test the equation with this modulated function and replace the multiplier of the density by $\sigma(\gamma)$. The error is at most $\|b\|_{\mathcal S}/l$ times
$$
 \left(\int_{\mathbb R^2}
 \frac{|\sigma(\gamma+\xi/l)-\sigma(\gamma)|^2}{|\sigma(\gamma+\xi/l)|}
 |\widehat{\overline B}(\xi)|^2\,d\xi\right)^{1/2}.
$$
This tends to zero. Near $\gamma$ use smoothness and dominated convergence. Outside a fixed smaller neighborhood, bound the quotient by $2|\sigma|+2|\sigma(\gamma)|^2/|\sigma|$, rescale, and use rapid decay against the locally integrable singularity and at most linear growth at infinity. The incoming term tends to zero for $\beta\ne\gamma$ by integration by parts, and otherwise gives the displayed integral. Density and the lack of rim mass prove (I1). Precompactness proves the uniform version by subsequences. The argument also applies to finite sums of the indicated carriers. It requires nongrazing for the tested outgoing direction only.

## Arrangement and two transfers

Choose finitely many distinct $\omega_j$ in an open cap inside $\{\omega_x>0\}$, and write $\ell_j=-\omega_j$, $n_j=(d+\omega_j)/|d+\omega_j|$, $\mu_j=n_j\cdot d=n_j\cdot\omega_j>0$. With scalar controls $\delta_j$ in fixed bounded intervals, take
$$
 c_j=P+(L+\delta_j)\omega_j,\qquad
 \mathcal E_j=\{Z\perp n_j:|\Pi_{\omega_j^\perp}Z|^2<2\alpha_j\},\qquad
 0<\alpha_j\le\pi .
$$
All plates have the same scale $l=\sqrt L$. Use the generic conditions below. At plate $j$ allow outgoing unit directions
$$
 b_{j0}=-\omega_j,\qquad b_{jk}=(\omega_k-\omega_j)/|\omega_k-\omega_j|,\quad k\ne j,\ k\ne0 .
$$
All are nongrazing. The tangent projection of any $b_{jk}$, $k\ne0$, differs from the tangent projection of $d$. The tangent projection of any $b_{jk}$ (including $k=0$) differs from that of any incoming $-b_{ji}$, $i\ne0,j$. These conditions hold on an open dense set of the finite tuples. For fixed $\omega_j$, varying a different direction varies the chord direction over an open part of the sphere, and equality of projections to a fixed plane has at most two preimages on the sphere. For the return $k=i$ the excluded equality requires the chord normal to the plane. These are proper closed exceptional sets away from collisions. The conditions are compatible with arbitrarily small perturbations of any prescribed finite list, including repetitions. We can also require that the direction from plate $i$ to the mirror of the center of plate $j$ in scaled coordinates,
$$
 \frac{M\omega_j-\omega_i}{|M\omega_j-\omega_i|},
$$
be nongrazing and have different tangential projection from $d$ at $i$. For $i=j$ this direction is $-e_x$ and is nongrazing. The possible equal projection would require $\omega_j=e_x$ or $d=-e_x$, both avoided. For different indices the same varying-direction argument applies.

Use the maximum of $l^{-1}\|b_j\|_{\mathcal S}$ as the array norm. A density bounded in this norm sends to another plate an incident wave of the form used in (I1), with carrier the tangential projection of the chord direction **at the receiving plate**. Its envelope is uniformly bounded with all derivatives on a fixed larger ellipse. Indeed, with $\Delta=\omega_k-\omega_j$, $b=\Delta/|\Delta|$ and $Z,W$ in fixed bounded sets, expand the distance as
$$
 |c_k+lZ-c_j-lW|
  =L|\Delta|+l b\cdot(Z-W)+ b\cdot(\delta_k\omega_k-\delta_j\omega_j)
  +\frac{|\Pi_{b^\perp}(Z-W)|^2}{2|\Delta|}+O(l^{-1}).
$$
All fixed-order derivatives in $Z,W,\delta$ obey that remainder on bounded sets. Thus after factoring the receiving carrier, the pairing defining the envelope has exactly the test form in (I1), including the normalization $L^{-1}=l^{-2}$, with smooth bounded test factors; the ambient $H^1$ test estimate is enough for boundedness. The same holds for a compact receiver with carrier $e^{-i\omega_j\cdot (X-P)}$ and no spatial rescaling of $X$. Here the quadratic term uses just $W$. All finite derivatives in the observation variables are controlled.

Let $T$ be the operator sending the array of densities to the array of responses to the other plates, using the inverse isolated equations with the negative incident sign. It is bounded independently of $L$. Moreover $\|T^2\|\to0$. Indeed the intermediate density is driven by a finite sum of chord carriers with precompact envelopes. By (I1) its contribution to the next incident trace has envelope tending to zero in any fixed smooth norm, since every incoming-outgoing pairing at the intermediate plate has different tangential projections. The conclusion is uniform under a bounded sequence of starting densities, by the derivative bounds just proved and compactness. Applying the inverse once more proves the claim. Hence $I-T$ has uniformly bounded inverse for large $L$ by $(I+T)(I-T^2)^{-1}$.

Let $a$ denote the isolated responses to $p$. Then $Ta=o(1)$ in array norm by the unequal projections of $d$ and the interplate directions. The exact array response to $p$ differs from $a$ by $o(1)$. All these estimates, including the $o(1)$ assertions about $T^2$ and $Ta$, hold with one parameter derivative in $\delta$. Indeed differentiated interplate kernels have the same carriers and bounded smooth amplitudes because only the $O(1)$ shifts are differentiated; the isolated inverse on the translated reference plane is independent of the shifts. Apply (I1) separately to each differentiated term. These arguments prove array inversion, without neglecting the return to an earlier plate.

## Exact feedback with the receiver

On fixed observation balls, the contribution of isolated plate $j$ is, with all fixed smooth norms and one shift derivative,
$$
 e^{id\cdot P+i(L+\delta_j)(1+d\cdot\omega_j)}
       (e^{i\alpha_j}-1)e^{-i\omega_j\cdot(X-P)}+o(1).             \tag{I2}
$$
Indeed the test direction at the plate is now $-\omega_j$, with the same tangent projection as $d$. The factor in (I1) is $-\sigma^{-1}=2i\mu_j$. Projection of the ellipse to the perpendicular disk has area Jacobian $\mu_j$. The remaining integral including the outgoing normalization is
$$
 \frac{2i\mu_j}{4\pi\mu_j}\int_{|Y|^2<2\alpha_j}
        e^{i|Y|^2/2}\,dY=e^{i\alpha_j}-1.
$$
In particular the shift derivative of its coefficient is that coefficient times $i(1+d\cdot\omega_j)$. The sign corresponds to sound-soft reflection.

An array of bounded norm sends a bounded smooth incident field into the central ball. The central receiver sends its response back with array norm $O(L^{-1})$. In fact its outgoing scattered field and first derivatives on the distant plates have pointwise size $O(L^{-1})$ times the norm of the incoming field on a fixed larger ball by the bounded-domain inverse and Green representation on a surrounding sphere. Testing the smoothly cut-off incoming trace on each plate costs only $O(l/L)$ in $H^1$. These estimates include first shape or shift derivatives, by the smooth inverse for the central solid and the uniform kernel bounds. Consequently the array equation with this feedback is a norm-small perturbation of $I-T$ and remains uniformly invertible. The feedback from the direct receiver response to $p$ has the same order. Its total density array still differs from $a$ by $o(1)$, including one parameter derivative. By construction the superposed field is a genuine outgoing correction with zero trace on the receiver and the plates. These calculations also show the central incident field is $p$ plus the sum in (I2) up to $o(1)$, with the same convergence of all the finite central observations, after the response of the central solid is taken. At the mirror of a plate center the true total has modulus $1+o(1)$: the receiver contribution is $O(L^{-1})$, the isolated array contributions are $o(1)$ by the additional generic direction conditions in (I1), and the error in array norm is $o(1)$. This is a separate test of the field, far from the illuminated receiver.

## Choosing the finite controls

Select a complex basis of the target columns in the open illumination cap by the span argument. First allow repeated directions in the **algebraic** superposition. Express the desired target minus the direct response to $p$ in this basis. Split each coefficient into a finite sum of complex numbers of modulus at most two and nonzero, and add cancelling pairs in both real and imaginary directions. Each number is the coefficient in (I2) for some $0<\alpha_j\le\pi$ and some shift modulo $2\pi/(1+d\cdot\omega_j)$. The phase derivatives of two such cancelling groups per direction give full real rank. This algebraic control does not require bounding the number of plates uniformly for all possible targets. Now perturb directions to meet all the generic conditions. Keep the phase at the center of each control interval equal to its previous value by a bounded choice of the central shift depending on $L$, using the new period. In relative shift variables the limiting finite-dimensional system is a small $C^1$ perturbation of the full-rank system. For any sufficiently large fixed $L$ the true receiver and plate system has the same property by (I2) and feedback. One may append independent real equations on the central geometry whose Jacobian in central shape parameters is invertible in the limit, provided their values and first derivatives converge there and they have zero limiting derivative in the shifts. The block derivative is triangular, with no restriction on the feedback of the central shape into the field observations.

In this and subsequent uses, finite-dimensional persistence at an invertible zero follows as follows. Fix an invertible square minor $J$, fixing other parameters at their reference values. On a sufficiently small closed ball around the zero the derivative multiplied by $J^{-1}$ differs from the identity by at most $1/4$. Under sufficiently small $C^1$ perturbations the difference is at most $1/2$ and the new center defect multiplied by $J^{-1}$ is less than half the radius. Subtracting the preconditioned map from the identity gives a self-map contraction with a regular zero. Thus all the nonzero small tolerances above can be chosen *before* choosing a final positive thickness. This argument is for a fixed finite system only.


# Chapter receiver

We detail the positive-width perturbation, as convergence of isolated incident fields would not imply persistence of a zero. For the true exterior, extend totals by zero in the solid inside a large fixed enclosing sphere. The energy spaces are closed subspaces of $H^1$ of that ball with zero value in the solid, using the outgoing boundary form and incoming forcing on the enclosing sphere. At zero width use zero value in the receiver and zero trace on each open plate. The spaces converge in the following sense. A weak limit of admissible functions has those properties by continuity of the trace on fixed interior pieces of the plates and by the receiver constraint. Conversely any member of the limiting space admits strong approximations vanishing in neighborhoods of the plates, solid and arcs. First truncate real and imaginary parts at large levels. Each finite smooth arc and rim has zero $H^1$ capacity, as one sees by a radial logarithmic cutoff between distances $\epsilon^2$ and $\epsilon$ with squared gradient integral $O(1/|\log\epsilon|)$ along the arc and vanishing cost at the ends. Products of finitely many such cutoffs applied to bounded $H^1$ functions therefore suffice at the rims and connecting tree. Off these sets one can cut off near the flat faces on each side and near the receiver using the zero traces. In a normal interval of length $\delta$, the cost $\delta^{-2}\int_0^\delta |v|^2$ is bounded by the integral of $|\partial_n v|^2$ there by the fundamental theorem of calculus. This tends to zero in the integrated charts. Diagonal approximation proves the claim.

The limiting exterior problem has trivial homogeneous kernel: the outgoing sphere form forces zero exterior as in sector.md, and the complement of the receiver and the disjoint finite disks is connected. The solution from the plate potentials solves this limiting variational equation since it has the zero traces and satisfies the equation off the plates, and the preceding strong approximation suffices for testing. The truncated forms are bounded and coercive modulo compact volume and sphere trace terms uniformly. A failure of uniform invertibility would yield unit vectors with form residual tending to zero on their respective spaces. Test their weak limit against the strong approximations to get a homogeneous limiting solution. Compactness makes the lower-order terms tend to zero, contradicting coercivity. Existence at each scale follows from the same Fredholm argument. Solutions converge strongly: test the equations with the difference of the solutions and a strong recovery sequence for their weak limit, then use the coercive bound and compactness. In particular the compact receiver observations converge with every fixed derivative in the unchanged chart by local boundary regularity.

Both convergence assertions hold in $C^1$ in the finite controls. Pull the equations back using the width-independent diffeomorphisms just described, reflected when acting on the room, to keep the varying space independent of the controls at each width. The forms and mass weights have bounded continuous derivatives converging with the parameters. For the exterior, along any sequence of parameters tending to a limit, strong convergence of the undifferentiated solutions gives convergence of the differentiated right sides as bounded functionals on the fixed ambient space (differentiate the pulled-back forms and forcing). The same uniform inverse and recovery proof gives strong convergence of the derivatives. The argument on an unchanged chart gives convergence of all needed observation derivatives.


# Chapter cost2-normal

## 3. 边界非平坦性的局部证明

这里记录下面传播时用的事实，避免把解析性误用到光滑边界外。任一连通流体中的非零实 Helmholtz 解，在一张光滑零壁上光滑到界，就不能在该壁一点全部单侧导数为零。

把场乘 \(e^{k\tau}\) 加一个变量，得四维调和函数。取壁上的局部坐标和有符号法距坐标，保留额外坐标 \(\tau\)，并使微分在原点正交。变换后方程为 \(\operatorname{div}(A\nabla f)=0\)，系数为体积 Jacobian 乘逆度量，法向及切向混合块恒零。关于法距奇延拓 \(f\)，偶延拓各系数，得跨平面的弱解。由于零迹，延拓解 \(C^1\)、分侧光滑，通量相合。实对称矩阵场 \(A\) 一致正定、Lipschitz，\(A(0)=I\)。本节 \(A\) 只记矩阵。

在坐标球内记维数 \(\ell=4,\ \nu=X/|X|,\ \mu=\nu\cdot A\nu,\ Z=AX/\mu\)，则 \(Z=X+O(|X|^2),\ DZ=I+O(|X|)\) 几乎处处。令
\[
 D(r)=\int_{B_r}\nabla f\cdot A\nabla f,\qquad
 F(r)=\int_{\partial B_r}\mu f^2 .
\]
两者在小半径严格正。若能量为零则解局部常零，若面项为零亦由能量分部积分得到同一结论，均与原流体内解析性矛盾。分部积分有 \(D=\int_{\partial B_r} f\,\nu\cdot A\nabla f\)，且几乎处处
\[
 F'=\left(\frac{\ell-1}{r}+O(1)\right) F+2D,\qquad
 D'=\left(\frac{\ell-2}{r}+O(1)\right)D+
  2\int_{\partial B_r}\frac{(\nu\cdot A\nabla f)^2}{\mu}.
\]
第一式对切向场 \(\mu\nu-A\nu\) 与 \(\nabla(f^2)\) 的球面积分分部，该场是 \(O(r)\) 且切散度有界。第二式对
\(Z(\nabla f\cdot A\nabla f)-2(Z\cdot\nabla f)A\nabla f\)
取散度，内部得到 \((\ell-2)\nabla f\cdot A\nabla f+O(r)|\nabla f|^2\)，球面上 \(Z\cdot\nu=r\)。分两侧计算时界面项相消。于是 Cauchy 不等式给 \((rD/F)'\ge-CrD/F\)。局部绝对连续性使 \(rD/F\) 在趋零时有上界，积分 \(F'/F\) 得 \(F(r)\ge c r^M\)，\(M\) 有限。若原解在该点平坦，则提升、换坐标和奇延拓后函数值仍超任意幂衰减，矛盾。


# Chapter cost3-annuli

# 小凹坑外平环上的单个实双线性压力律

本稿给出可预先固定的光滑壁片。两支可能完全未知的零迹场只要在这些平环上满足同一个实压力关系，就必须在流体中互为常数倍的复共轭。所用的是两个法导，区别于 HM 的 mirror-phase-rigidity 中一个横过真实壁的比较场值与一个法导。这里只构造一类壁片，不对任意无解析子片的壁作此断言。

## 1. 壁面和结论

取正交局部坐标 \((Y,t)\in\mathbb R^2\times\mathbb R\)，正 \(t\) 指向流体。原点在原平壁内部。令
\[
 r_n=2^{-n},\quad Y_n=r_n e_n,\quad
 \epsilon_n=e^{-1/r_n^2},\quad a_n=e^{-1/r_n^4}.
\]
\(e_n\) 为预定单位平面向量，每个尾列稠密。例如依次串接 \(m=1,2,\ldots\) 的等分圆周点列。取 \(0\le\chi\in C^\infty_c(B(0,1))\)，积分正。在平壁一小盘改成
\[
 t=-h(Y),\qquad
 h(Y)=\sum_{n\ge n_0}h_n(Y),\qquad
 h_n(Y)=a_n\chi((Y-Y_n)/\epsilon_n),                         \tag{A1}
\]
流体在上方。起始 \(n_0\) 充分大，各 \(B(Y_n,r_n/8)\) 互离且在给定盘内。每个固定阶 \(j\) 的导数代价 \(O_j(a_n\epsilon_n^{-j})\) 比 \(r_n\) 的任意幂小，故总图在 0 平坦且光滑。加大 \(n_0\) 可令任意预定有限数目的光滑范数任意小。记可改平环
\[
 \Gamma_n=\{t=0,\ 5\epsilon_n<|Y-Y_n|<r_n/16\}.              \tag{A2}
\]

**引理**　令 \(U,Z\) 在该壁同侧的局部流体中解 \((\Delta+k^2)U=(\Delta+k^2)Z=0\)，光滑到界、零 Dirichlet 迹。设 \(U\) 的任一固定非零实投影均不在此局部流体恒零。若每个 \(\Gamma_n\) 上有
\[
                   \Re\{(\partial_t U)(\partial_t Z)\}=0,     \tag{A3}
\]
则存在实常数 \(c\) 使得 \(Z=i c\,\overline U\) 在局部流体中成立。因而在两者都齐次的同一连通分支内处处成立。无需假设原点压力非零。

对真实单向平面波总场，投影前件自动满足。在整个连通自身外域内作解析延拓，再在无穷远处沿入射相位保持且相应实投影非零的直线取极限即可。

## 2. 平面上的实际迹及逐坑分解

设
\[
  q(Y)=U_t(Y,0),\qquad z(Y)=Z_t(Y,0).
\]
二者光滑，坑口内是流体内导数，平环上才直接使用 (A3)。令 \(f_n(Y)=U(Y,0)\) 在第 \(n\) 个坑口盘上取实际值，盘外延成零。它是光滑紧支函数，因为截断处有平壁零迹。其伴随版本记 \(b_n\)。以下 \(O(r_n^\infty)\) 指对每个 \(N\) 有 \(O_N(r_n^N)\)。由完整零壁条件
\[
 \begin{split}
 f_n(Y)&=\int_{-h_n(Y)}^0 U_t(Y,t)\,dt
       = h_n(Y)\big(q(Y_n)+O(\epsilon_n+a_n)\big),\\
 b_n(Y)&= h_n(Y)\big(z(Y_n)+O(\epsilon_n+a_n)\big).              \tag{A4}
 \end{split}
\]
此处仅在该坑口盘内积分，盘外两边均为零。每阶固定的 \(C^j\) 范数都是 \(O(r_n^\infty)\)，可将积分写成 \(h_n\) 乘固定区间内的积分后微分，逐阶使用壁侧真解的有界导数。体积
\(m_n=\int h_n=a_n\epsilon_n^2\int\chi>0\) 虽极小，下面的全部误差在除以 \(m_n\) 后仍超任意幂小。

置 \(G_k(X)=\cos(k|X|)/(4\pi |X|)\)，并在 \(t>0\) 取
\[
     P_n(Y,t)=-2\partial_t\int G_k(Y-Y',t)\, f_n(Y')\,dY'.        \tag{A5}
\]
它在上半空间齐次，平面迹为 \(f_n\)。\(k=0\) 是标准 Poisson 核 \(t/(2\pi |X|^3)\)，修正项在固定小球内为 \(O(t/|X|)\)。故在该球上 \(|P_n|\le C\|f_n\|_\infty\)。对固定 \(j\)，有
\[
   \|\partial_t P_n(\cdot,0)\|_{C^j}
           \le C_j \|f_n\|_{C^{j+2}}                             \tag{A6}
\]
在固定小盘内成立。对调和部分，先将横导数移到密度上，再在 \((P_n(Y,t)-f_n(Y))/t\) 的近区 \(|Y'-Y|<1\) 减掉一阶奇项。被积余项受 \(C|Y'-Y|^{-1}\|f_n\|_{C^2}\) 控制，远区可积。含 \(k\) 的修正除以 \(t\) 后也是局部可积的同阶核。这还证明了一阶法导连续到界，其余阶可由齐次方程递推或使用平面椭圆边界正则性。

在 \(B((Y_n,0),r_n/8)\) 上半球，\(U-P_n\) 的平面迹全零。奇反射得到整个球内一致有界的真实 Helmholtz 解。记其平面法导为 \(Q_n\)，对 \(Z,b_n\) 同样得到 \(Z_n\)。由 (A6)
\[
 Q_n-q,\quad Z_n-z = O(r_n^\infty)\quad\text{在第 }n\text{ 盘上每个固定阶范数内}.       \tag{A7}
\]
任取实单位平面方向 \(\theta\)，把这两个背景法导限制至 \(Y_n+w\theta\)，仍记 \(Q_n(w),Z_n(w)\)。它们在 \(|w|<\delta r_n\) 全纯且一致为 \(O(r_n^{-1})\)，其中 \(0<\delta<1/32\) 与 \(n,\theta\) 无关。这可由乘 \(e^{k\tau}\) 作四维调和提升并在半径 \(r_n/16\) 的四维球应用 Poisson 公式直接看到。场点沿一个方向复移小于固定倍数的球半径时，核分母平方距仍离零有固定比例余量，求一次法导至多损失一个逆半径。

## 3. 负一次 Laurent 系数

在 \(w>5\epsilon_n\) 的平环上，(A5) 的平面法导等于
\[
 T_n(w)=\int K(\ell) f_n(Y')\,dY',\qquad
 K(\ell)=\frac{\cos(k\ell)+k\ell\sin(k\ell)}{2\pi\ell^3},
 \qquad \ell=|Y_n+w\theta-Y'| .
\]
在复环 \(5\epsilon_n<|w|<\delta r_n\) 上选
\[
 \ell=w\left(1-\frac{2\theta\cdot (Y'-Y_n)}w
                  +\frac{|Y'-Y_n|^2}{w^2}\right)^{1/2}.
\]
括号的值位于 1 的半径 \(11/25\) 内，取近 1 分支。这是从正实 \(w\) 继续，无须与负实方向的物理核相等。由 (A4)，在 \(|w|=\delta r_n/2\) 有
\[
 \frac{T_n(w)}{m_n}=q(Y_n)K(w)+O(\epsilon_n r_n^{-4}+a_n r_n^{-3}). \tag{A8}
\]
确实 \(\ell-w=O(\epsilon_n)\)，而这一小邻域内 \(K'=O(r_n^{-4})\)。对 \(Z\) 的同类项记 \(S_n(w)\)，把 (A8) 中的 \(q\) 换成 \(z\) 即可。

实压力律 (A3) 说明正实区间上
\[
       \Re\{(Q_n+T_n)(Z_n+S_n)\}=0.
\]
令该全纯乘积为 \(F\)，则 \(F(w)+\overline{F(\bar w)}\) 在整个复环恒零。故 \(F\) 的各个 Laurent 系数均为纯虚。背景乘积 \(Q_nZ_n\) 没有负次项。在 (A8) 的积分圆上除以 \(m_n\) 后，两奇项乘积是 \(O(m_n r_n^{-6})\)，两个混合项的余量是 \(O(\epsilon_n r_n^{-5}+a_n r_n^{-4})\)。它们对负一次系数的贡献仍是 \(O(r_n^\infty)\)。因此由
\[
 K(w)=(2\pi)^{-1}\big(w^{-3}+\tfrac{k^2}2 w^{-1}+O(w)\big)
\]
提取负一次系数、取实部，乘 \(4\pi\) 并代入 (A7) 可得
\[
 \Re\{q\,\partial_{\theta}^2 z+z\,\partial_{\theta}^2 q
                                      +2k^2 qz\}(Y_n)=O(r_n^\infty).
\]
另一方面，\(\Re(qz)\) 在距离 \(Y_n\) 为 \(6\epsilon_n\) 的平环上及其邻域恒零，逐阶微分后使用平面上统一有界的下一阶导数即可知其在 \(Y_n\) 的各阶导数都是 \(O(r_n^\infty)\)。两式相减给出
\[
              \Re\big((\partial_\theta q)(\partial_\theta z)\big)(Y_n)
                         =O(r_n^\infty).                       \tag{A9}
\]
此处负一次系数隔离的是核的单极与背景二阶项。不能直接将超小凹坑的压力效应和一个含未知解析背景的有限 Taylor 截断作数量比较。先消去整个正幂背景才可除以 \(m_n\)。

## 4. 形式分式给出实常数

一个光滑函数若在 \(Y_n=r_ne_n\) 上为 \(O(r_n^\infty)\)，则其在 0 的所有 Taylor 系数为零。否则最低非零齐次项在某个弧上远离零，与每个尾列的方向稠密性矛盾。对 (A9) 只取 \(\theta=(1,0),(0,1),(1,1)/\sqrt2\) 即可极化为任意方向。于是以下是关于 \(Y\) 的形式级数恒等式
\[
           \Re(q z)=0,\qquad
           \Re\big((\partial_\theta q)(\partial_\theta z)\big)=0
                       \quad\text{对全部实 }\theta.             \tag{A10}
\]

\(q\) 的实部虚部作为形式级数实线性无关。否则某非零实投影的 \(U\) 在 0 具有零法导射流，壁面 (A1) 在 0 平坦，故同一投影的值射流沿平面也为零。由 Helmholtz 方程递推得全射流零，违背光滑 Dirichlet 壁的有限消失阶，见 [cost2-normal.md](cost2-normal.md) 第 3 节的局部频率证明。

令 \(K_0=\operatorname{Frac}\mathbb R[[Y_1,Y_2]]\)。第一式在 \(K_0[i]\) 中给 \(z=i b\,\bar q\)，其中 \(b=-i z/\bar q\in K_0\)。因
\(\Re(i b\,\partial_\theta q\,\partial_\theta\bar q)=0\)，第二式给
\[
 (\partial_\theta b)\,\Im(\bar q\,\partial_\theta q)=0
                      \quad\text{在 }K_0[\theta_1,\theta_2]\text{ 中}.
\]
第二个一次多项式不恒零。否则 \(\Im q/\Re q\) 的两导数皆为零，即该比值为实常数，违背刚证明的独立性。这里常数域确为实数，例如将 \(K_0\) 嵌入迭代 Laurent 域 \(\mathbb R((Y_1))((Y_2))\)，先按 \(Y_2\) 求导再按 \(Y_1\) 求导。由无零因子性 \(\partial_\theta b\) 恒为零，故 \(b=c\in\mathbb R\)。

此时 \(Z-i c\overline U\) 的平面法导射流为零，平面值射流也由壁的平坦性为零。再次由方程递推和光滑零壁的有限消失阶，得到该差在流体中真实为零。引理证毕。

**限制**　本引理使用特制的局部无源几何、完整真零迹及每一小平环上的实关系。若壁片换成未改动的解析平面，仅给一条类似 (A3) 的关系不够。解析 Cauchy 问题允许 \(q\) 为任意非零解析复数据、\(z=i b\bar q\) 中 \(b\) 为任意非常数实解析数据，在局部“造出”这种自由度。这些局部场未必来自指定的全局辐射问题。


# Chapter cost3-cokernel

## 2. 真实伴随与小凹坑引理

假定某实连续线性泛函消去 (B2)。将它写作复线性泛函的实部，令
\[
 \Lambda(v)=\sum_j\langle g_j,(\mathcal F v)_j\rangle
             +\ell_{\rm ext}(v)+\ell_{\rm wall}(v),             \tag{B3}
\]
其中 \(g_j\) 为任意复分布，\(\ell_{\rm ext},\ell_{\rm wall}\) 是第 1 节两组读数的复组合。实部测试为 \(\Re\Lambda(V_h)=0\)。任一实线性泛函 \(\lambda\) 的复化可取 \(\lambda(v)-i\lambda(iv)\)，不需要把实速度复化。分布配对为双线性。

记 \(\mathcal L=\Delta+k^2\)。\(R_A f\) 为紧支光滑右端 \(f\) 在 \(G\) 的零 Dirichlet 出射解，约定 \(\mathcal L R_A f=f\)。允许 \(f\) 光滑到壁，支撑可碰壁。定义转置
\[
                     \langle Z,f\rangle=\Lambda(R_A f).         \tag{B4}
\]
这里在光滑到界的测试函数上也保留这个定义。其连续性来自标准光滑外域 Dirichlet 正则性。例如可在一大球截断并加精确外部出射 DtN 条件。固定紧集右端的解由唯一性和 Fredholm 估计在局部 \(H^1\) 连续，再由远离截断球的光滑 Dirichlet 椭圆估计逐阶提高，到界取迹、与有限阶分布配对均连续。亦可用球外自由势和光滑壁的可逆组合层势表示。这里只调用通常的正向出射问题，不使用某个有界内域在 \(k^2\) 非共振。

在开集 \(G\) 内作为分布，
\[
 \mathcal L Z=S+\ell_{\rm ext},\qquad
 \langle S,v\rangle=\sum_j\langle g_j,(\mathcal F v)_j\rangle .    \tag{B5}
\]
此处 \(S\) 也按同一公式定义在整个空间，\(\ell_{\rm ext}\) 选任意点导数代表。测试 \(f=\mathcal L v,\ v\in C^\infty_c(G)\) 时 \(R_A f=v\)，得 (B5)。即使点射流只取 Helmholtz 子空间，也可任意线性延到全射流，用于定义 (B4)。不同延拓在相应点以外不影响论证。

在远离 \(\Sigma\) 和有限测点的每个控片附近，\(Z\) 是光滑到界、零 Dirichlet 迹的真解。它在远方出射。为核对这些断言和边界配对，取 \(\mathcal L_x G_A(x,y)=\delta_y\) 的出射 Dirichlet Green 核。Green 第二公式给双线性互易 \(G_A(x,y)=G_A(y,x)\)，两个出射项在大球的反对称通量趋零。离开对角线，核在各自两变量光滑到壁、各变量壁迹为零。在分离紧集上，这也可从局部椭圆估计和互易逐阶得到。具体地，固定彼此严格分离的两块，右端支撑在一块，则解在另一块齐次且零边值，由任意阶局部估计得到该解算子从 \(L^2\) 到任意固定阶的一侧平滑。用互易得另一侧平滑，配合中间截断可同时取得两侧平滑。中间截断取在两块间，交换子是一阶并支撑于第三个分离区域，在该区域的核对右端、在测试块的核对该区域分别作上述估计后复合。远场出射则由大球表示，源参数和其有限阶导数均可在固定球迹上先取再作出射延拓。

于是 \(Z(x)=\Lambda_y G_A(x,y)\) 在这些位置成立。对光滑 Dirichlet 数据 \(-h q\) 的出射解，Green 公式给
\[
        V_h(y)=\int_{\partial A}h(X)q(X)
                  \,\partial_{\nu_A(X)}G_A(X,y)\,dS_X .
\]
核的符号来自 \(\nu_G=-\nu_A\)。由于法速支撑与 (B3) 的支撑分离，可把 (B3) 移入积分。任意实测试得
\[
            \Re\{q\,\partial_{\nu_A}Z\}=0
                  \quad\text{在所有可改平环上}.                  \tag{B6}
\]
没有在壳面接触处对 \(Z\) 作点值或能量假设。小凹坑引理对每个 \(C_\ell\) 给出实常数 \(c_\ell\)，满足
\[
                Z=i c_\ell\,\overline U\quad\text{在 }C_\ell.     \tag{B7}
\]

## 3. 角导传播和有限测点

写 \(\mathcal J=\partial_\phi\) 为绕 \(L\) 的无穷小刚体旋转，在轴上按 Cartesian 向量场定义。令 \(\mathcal B=\mathcal J^2+1\)，与 \(\mathcal L\) 交换，且在整个空间的分布意义下
\[
                         \mathcal B S=0.                         \tag{B8}
\]
确实 \(\mathcal J\) 无散度，沿每个角轨道分部两次即得 (B8)，没有对不规则 \(s\) 系数求导。

固定 \(C_\ell\)，在它的一个自由开口附近取小球，避开所有测点和材料。由 (B5)、(B8)，
\(\mathcal B(Z-i c_\ell\overline U)\)
在该球内分布齐次，而由 (B7) 在球的内侧为零。解析性和唯一延拓使它在整个小球为零，并在去掉有限测点的连通 \(E_0\) 中为零。沿远处轴线，\(\mathcal J\) 的向量场值为零，故 \(\mathcal J^2 f=\mathcal J(\mathcal J f)\) 也为零，对任何轴上光滑函数都成立。此时 \(\mathcal B f=f\)，没有轴上额外项。因此
\[
         Z=i c_\ell\overline U\quad\text{在远处轴线上}.
\]
左边出射衰减，右边模趋于 \(|c_\ell|\)，故 \(c_\ell=0\)。逐分支应用后
\[
       Z=0\quad\text{在 }T\cap G,\qquad
       \mathcal B Z=0\quad\text{在 }E_0\text{ 去掉有限测点处}.    \tag{B9}
\]

先消除 \(\ell_{\rm ext}\)。每个非轴测点可置于小的柱坐标乘积盒内，盒内不含其他源。对去掉测点所在经线基点 \((\rho_*,t_*)\) 的横向基盘，每条角线均满足常微分方程 \((\partial_\phi^2+1)Z=0\)。取两个不穿过测点且正弦余弦矩阵可逆的固定角度，由这两片上的解析值解出两个解析系数，表示该盒中的 \(Z\) 为
\[
                    A(\rho,t)\cos\phi+B(\rho,t)\sin\phi .
\]
系数在基点也解析，故表示式给去心解的解析延拓，并由连续性在同一角轨道的其余点相符。这一延拓齐次。原分布和延拓至多相差支撑在该点的分布。由 (B5)，在该测点的源等于 \(\mathcal L\) 施于这样的点分布，必消去任意局部齐次解。于是 \(\ell_{\rm ext}\) 在约定的射流空间上为零。可从 (B3) 删去它，按新泛函重做 (B4)，在有限点以外所得函数不变。此时 (B9) 在整个 \(E_0\) 成立。

再消除 \(\ell_{\rm wall}\)。在每一内壁压力测点附近取与壳和其余测点分离的小图盒。给任意光滑紧支法导数据 \(a\) 在此壁片，可构造光滑到界的局部紧支函数 \(v\)，满足零迹、\(\partial_{\nu_A}v=a\)，且 \(\mathcal L v\) 在壁上平坦。方法是用法距坐标逐次解出所有法阶射流，使每阶方程在壁上成立，法二阶系数为一。用带缩小截断的 Taylor 和实现该射流，亦即将第 \(j\) 项在法距方向截断至足够窄使其在所有 \(\le j-1\) 阶范数中小于 \(2^{-j}\)，低阶单独保留，最后在图盒内截断。支撑可保持在给定盒中。因 \(\mathcal L v\) 平坦，它在所有固定光滑范数下均可由盒内离壁紧支函数逼近，只须在法距 \(\epsilon\) 内截断后令 \(\epsilon\to0\)。这些函数均被 (B9) 的内侧零分布消去。由 (B4) 的到界连续性及 \(R_A(\mathcal L v)=v\) 得
\[
               0=\Lambda(v)=\ell_{\rm wall}(v).
\]
法导 \(a\) 任意，故壁压读数的系数也全为零。在 (B3) 中删去它们不影响开流体内 \(Z\)，因为支撑局限测点且所取压力射流坐标独立。


# Chapter cost3-controls

## 3. 触壁线性算子的有限余核

设另有真实触壁控制空间 \(X\)，给出线性响应 \(T_0:X\to Y\)，其中 \(X,Y\) 为实 Banach 空间，\(Y\) 是壳读数的有限阶 Sobolev 空间或任意包含光滑函数为连续稠密子空间的目标空间。假设 \(T_0(X)\) 闭且有限余维。另加有限观测的有界一阶响应 \(C:X\to\mathbb R^m\)。则
\[
             \mathcal R=\{(T_0 x,Cx):x\in X\}
\]
亦闭且有限余维。事实上将第二坐标模去 \(C(\ker T_0)\)，在商空间中 \(\mathcal R\) 是 \(T_0(X)\) 上的有界线性图，由 \(X/\ker T_0\to T_0(X)\) 的有界逆得到。取 \(Y\times\mathbb R^m\) 对 \(\mathcal R\) 的商空间，维数记作 \(q\)。商坐标拉回光滑读数和额外有限读数成为独立实连续泛函。由第 2 节，选择 \(q\) 个固定平环实法速，在此商上恰给标准基。这时合并触壁和非接触速度的线性响应满射。

若原 \(T_0\) 在值域上有有界线性右逆 \(R\)，合并后也有有界线性右逆。先用商坐标给出上述 \(q\) 个法速的系数，扣除其响应，余下 \((f,b)\in\mathcal R\)。再用 \(R f\)，最后在 \(\ker T_0\) 中用有限维提升实现 \(b-C Rf\in C(\ker T_0)\)。全部附加代价为固定有限个光滑法速和有限矩阵的代价。若使用光滑尺度，需另核查触壁右逆、参数依赖与有限提升在相应尺度上相容。


# Chapter edge-ray-geometry

# Real and reflected actuator contacts for an off-axis ball

These are author calculations for the single-ray test. They construct a legal receiver geometry and locate the real and reflected sources for the spherical continuation in edge-ray-reflection.md. They do not solve the coupled physical trace equations.

## 1. Inversion in adapted meridian coordinates

Use a line $L$ in the mirror and orthogonal Cartesian coordinates $(x,y,t)$ with $L$ the $t$ axis and $M$ changing the sign of $x$. Write $x=\rho\cos\phi$, $y=\rho\sin\phi$. Let the ball center be $O=(0,h,0)$ with $0<h<R$, so the marked intersections with $L$ have $t=\pm\sqrt{R^2-h^2}$. Put
$$
 \delta=R^2-h^2,\qquad U=\delta+\rho^2+t^2,\qquad \tau=t/U .
$$
Here $U$ is a real coordinate, distinct from a total field. At $\rho>0$ these are coordinates on the half-plane with $t=\tau U$ and $\rho=\sqrt{U-\delta-\tau^2 U^2}$. Let $q=R^2/|X-O|^2$ and $X'=O+q(X-O)$. Direct expansion gives
$$
 U(X')=qU(X),\qquad \tau(X')=\tau(X). \tag{R1}
$$
Indeed $U=R^2+2O\cdot(X-O)+|X-O|^2$ in the chosen coordinates. The same formula holds with $h$ the transverse norm of a center rotated about $L$.

For a point $X$ outside the ball one has $q<1$. In particular on $t=0$ every physical source has reflected radius strictly **smaller** than the physical radius, regardless of azimuth. Thus a compact projected disk $D$ away from the axis that must contain all image points cannot have its lowest radius at $t=0$ attained by an exterior real contact there. Even an isotropic inward continuation to concentric radius $R^2/R_I$ based on a nearest external distance $R_I$ would fail at such a real contact. If $D$ contains a concentric projected inner disk of radius $b<h$, then a real contact at its leftmost $t=0$ radius costs $R_I\le2h-b$, whereas $R^2\le b R_I$ would require $R^2\le b(2h-b)\le h^2$.

More generally, suppose that all physical contacts and their images lie in $\bar D$, the physical ones at a fixed positive distance from the ball, and that every boundary point of $D$ is projected from one of the two kinds. On a connected interval section of $\bar D$ at fixed $\tau$ the lowest overall $U$ can be an image only and the highest a physical contact only. A section consisting of a single point is impossible by (R1). If $\bar D$ has connected sections in these coordinates, each extremum of $\tau$ has a nontrivial boundary interval. These two intervals will be called the platforms. In particular a strictly curved oval in the adapted coordinates would not work.


# Chapter edge-ray-reflection

# Exact spherical reflection, radial tails and the two plateau terms

The auxiliary field in this note is obtained by continuing a **true** exterior Dirichlet total on a material containing the entire central ball. It need not satisfy Helmholtz on the actual exterior of any other material. The geometric coordinates and the two contact types are those of edge-ray-geometry.md. We use $u$ for the total field to keep the coordinate $U$ unambiguous.

## 1. Logarithmic-radius continuation for Helmholtz

Use $r=|X-O|$, $t_{\log}=\log(r/R)$ and $\omega=(X-O)/r$. In this section write $s=t_{\log}$ on the exterior side. In $r\ge R$ set the genuine exterior field $u$ equal to zero in the material, and put
$$
 v(s,\omega)=(Re^s)^{1/2}u(O+Re^s\omega),\qquad s\ge0.
$$
The trace $v(0,\omega)$ is zero everywhere since the whole core ball is contained in the material closure. The field is locally Lipschitz, smooth off the physical wall, with distributional source on the latter. In $s>0$ its equation is
$$
 [\partial_s^2+\Lambda+p(s)]v=f,\qquad
 \Lambda=\Delta_{S^2}-\tfrac14,\quad p(s)=k^2 R^2 e^{2s},
$$
where $f$ is the wall source in these coordinates. This follows by direct substitution or from the three-dimensional radial Laplacian. In physical coordinates the source of the zero extension in the open region $r>R$ is the fluid-side normal derivative of the total times area measure, with the normal pointing into the fluid. This sign follows by integration by parts using the zero Dirichlet value.

For $\sigma>0$ on the inside use $\sigma=-t_{\log}$, $p_-(\sigma)=k^2R^2e^{-2\sigma}$. Define a real kernel on $0\le s\le\sigma$ by
$$
 K_{\sigma\sigma}-K_{ss}=(p(s)-p_-(\sigma))K,\qquad
 K(\sigma,0)=0,\qquad
 K(\sigma,\sigma)=\frac12\int_0^\sigma(p(v)-p_-(v))\,dv . \tag{R6}
$$
For existence extend $p(s)$ evenly to $s<0$, and prescribe the negative of the last boundary value at $s=-\sigma$. In variables $\xi=(\sigma+s)/2$, $\eta=(\sigma-s)/2$ the equation is $K_{\xi\eta}=a(\xi,\eta)K$ with continuous coefficient
$a=p(|\xi-\eta|)-p_-(\xi+\eta)$. Writing $d(\sigma)$ for the diagonal value, solve
$$
 K(\xi,\eta)=d(\xi)-d(\eta)+
       \int_0^\xi\int_0^\eta a(\alpha,\beta)K(\alpha,\beta)\,d\beta\,d\alpha .
$$
On each finite rectangle the iterates of the integral operator are bounded by $C^j(\xi\eta)^j/(j!)^2$. Thus the solution exists and is unique, antisymmetric under exchange and zero at $\xi=\eta$. It is smooth up to the sides of the original triangle on compact sets. For this last claim the integral gives bounded continuous first derivatives directly. On $\xi\ge\eta$ one can repeatedly differentiate the single integrals for $K_\xi,K_\eta$, splitting the latter at its interior diagonal when necessary. The coefficients and the solution on the other triangle are the reflected ones. At each order the integrands on the two closed triangles have the previous-order one-sided derivatives, the differentiated endpoint terms use at most that same order, and the resulting derivatives have continuous one-sided limits. This proves the stated regularity by induction.

For $Jv(\sigma)=\int_0^\sigma K(\sigma,s)v(s)\,ds$ take
$$
 w(\sigma,\omega)=-v(\sigma,\omega)-Jv(\sigma,\omega).
$$
It obeys
$$
  (\partial_\sigma^2+\Lambda+p_-)w=-f-J f . \tag{R7}
$$
In fact the commutator
$(\partial_\sigma^2+\Lambda+p_-)(I+J)-(I+J)(\partial_s^2+\Lambda+p)$
has diagonal coefficient $p_--p+2(K_\sigma+K_s)(\sigma,\sigma)$, integral kernel $K_{\sigma\sigma}-K_{ss}+(p_--p(s))K$ and endpoint terms $K(\sigma,0)v_s(0)-K_s(\sigma,0)v(0)$. Every term is zero by (R6) and the trace. This computation extends to distributions here by integrating against compactly supported smooth angular and radial tests. More explicitly, pairing first in the angles gives continuous functions of $s$ whose first derivatives have locally bounded variation from the equation and the wall measure. Their traces from the right exist at zero. Ordinary one-dimensional integration by parts for these functions gives the same formula, and angular differentiation commutes with the radial kernel. The finite surface measure in compact shells gives these variation bounds up to $s=0$ as well.

Define $\widetilde u=r^{-1/2}w$ inside $0<r<R$. Since $w(0)=0$ and $w_\sigma(0)=-v_s(0)$, the continuation and its first radial derivative match in the distributional trace at $r=R$. There is no spurious sphere source. In particular where the original surface coincides with a sphere patch and both sides of such a patch are clear of the remaining sources, this is an analytic continuation by the interior Helmholtz equation. For an interior point $Y$, $X=O+R^2(Y-O)/|Y-O|^2$ is its exterior inverse, and the first term is exactly
$$
              -\frac{R}{|Y-O|}\,u(X) . \tag{R8}
$$
The second term involves one integral over the intervening logarithmic radii. Equation (R7) shows the support rule: each exterior wall source $X$ contributes only its inverse point $X'$ and part of the radial segment from $X'$ to $O$. Indeed if its exterior logarithmic radius is $s$, the integral places it at $\sigma\ge s$ in the same direction. All statements here are on compact punctured regions away from $O$. No growth estimate or removability at $O$ is needed. In particular replacing (R8) alone by the full Helmholtz reflection is essential at nonzero frequency.


## 2. The genuine first-mode equation

For the geometry in edge-ray-geometry.md, after rotation too, every source from the extension above projects into $\bar D$ and so does $O$. The original exterior sources used here are only at radii $>R$. The spherical parts where $r=R$ no longer give a distributional source. Put
$$
 F(\rho,t)=\int_0^{2\pi}\cos\phi\,\widetilde u(\rho,\phi,t)\,d\phi .
$$
Outside the closed projected disk this solves
$$
 [\partial_\rho^2+\rho^{-1}\partial_\rho+\partial_t^2+k^2-\rho^{-2}]F=0.
$$
At infinity the incident wave is even in $x$, so its first cosine coefficient is zero, and the scattered term is outgoing. The function $F(\rho,t)\cos\phi$ is a regular three-dimensional outgoing solution outside the solid of revolution of $\bar D$, including through the axis. This follows also by writing the projection as a rotation average and even part in the corresponding azimuth. If $F$ vanishes on $\partial D$, the exterior Dirichlet uniqueness theorem yields $F=0$ on the entire unbounded complement. The trace exists from the Lipschitz regularity and (R7) on compact sets off $O$. The projected torus is smooth and has connected exterior by the shape of $D$.

Conversely an open exposed segment of $L$ with $\partial_x u=0$ forces this entire first mode to be zero. Near the segment the coefficient has the analytic expansion $F=\sum_{j\ge0} f_j(t)\rho^{2j+1}$ by Taylor expansion and angular integration, with $f_0=\pi\partial_x u$ there. The equation gives
$4(j+1)(j+2)f_{j+1}=-(\partial_t^2+k^2)f_j$.
Hence it vanishes near the segment and throughout the connected complement by continuation. Thus it reaches both sides of the core and its continued interior wherever the projected geometry is clear. This implication uses the complex reading. If only a fixed real projection vanishes on the segment, the same proof first gives vanishing of that projected real part, then the regular outgoing mode of fixed complex phase vanishes by the outgoing uniqueness argument. For example conjugation after the fixed phase makes the same solution both incoming and outgoing, forcing its far field to vanish.


## 3. The unavoidable pairing on a platform

For the center $O=(0,h,0)$ on the mirror, at fixed $U,\tau$ in a branch $\sigma=\operatorname{sgn}x$, the physical angular measure after changing variable to $q$ is
$$
 \cos\phi\,|d\phi|=\frac{\sigma R^2}{2h\rho(U)\,q^2}\,dq
$$
with $dq$ a positive measure. In fact $y=(U+2h^2-R^2-R^2/q)/(2h)$, and $|dy|=\rho|\cos\phi|\,|d\phi|$ there. At the inverse coordinate $V=qU$ the physical radius parameter at the target is $1/q$. Holding $V,\tau$ fixed while varying $q$ gives the measure $\sigma R^2dq/(2h\rho(V))$. Inversion preserves the sign of $x$ and (R8) multiplies the value at the image by $-q^{-1/2}$.

Fix one platform $\tau=\pm.15$ of (R2), with $I=[.2,3.8]$ in the coordinate $U$. Let $g(U,q,\sigma)$ be any angular contribution localized on an exterior source chart with both $U$ and $qU$ in $I$. In its principal reflected contribution use exactly the same $g$ at the inverse point and the multiplier in (R8). For the weighted reading
$$
                  \mathcal M(U)=\rho(U)\,U^{-3/2} F(U,\tau)
$$
the direct term before integrating in $q$ is
$$
               \frac{\sigma R^2}{2h} U^{-3/2}q^{-2}g(U,q,\sigma).
$$
At $V=qU$ the reflected term is exactly its negative, since $V^{-3/2}q^{-1/2}=U^{-3/2}q^{-2}$. Also $d\log V=d\log U$ at fixed $q$. Therefore
$$
    \int_I \big[\mathcal M_{\rm dir}(U)+\mathcal M_{\rm image}(U)\big]
                              \,d\log U=0. \tag{R9}
$$
The statement holds for integrable angular contributions with this paired support and for their distributional limits when the integral is continuous under that limit. It holds independently on each sign branch. Fixed disjoint $q$ charts still obey the same cancellation after summation. In the interior of both platform intervals, freezing a contact at constant $q_i$ produces opposite translations by $\log q_i$ in $\log U$ at this principal level. When a contact follows a varying $q_i(U)$, one must push the density forward with its Jacobian, and (R9) for the paired part remains valid.

This calculation does **not** annihilate the entire physical reading. It leaves unpaired angular regions, the Volterra term of (R7), and all effects of global propagation of the original solution. After motion of the central ball off the mirror the angular factor is no longer aligned with the transverse center direction and the equal-weight calculation changes. In particular (R9) identifies a compatibility condition for a direct-plus-leading-image model, without furnishing an exact adjoint vector for the full nonlinear controls.


# Chapter edge-ray-base

# A physical spherical receiver with two calibrated crossings and phase-separated contacts

This chapter constructs a regular **base** for the projected single-line equation. It uses the exact unit incident field, including during all calibration, and the geometric continuation of edge-ray-reflection.md. The base itself is symmetric under $M$. We allow a subsequent small rotation of the core out of that symmetry while retaining the two true pressure values and the rank at the folds. A separate inverse argument for the entire first cosine reading is required after such a rotation. No persistence of that reading is assumed here.

We use the finite plate calculation of illumination.md and the thin-body convergence argument of receiver.md, with the mirror constraint and the choice of the physical receiver specified below. Length units have core radius $1$. The first wavenumber is $K=1$, the incident field is $e^{id\cdot X}$ for the specified unit $d$ in the mirror, and the same construction locally permits the parameter $K$ with incident $e^{iK d\cdot X}$. Write $u$ for the genuine total and $q_{\rm wall}=\partial_\nu u$ for its pressure, $\nu$ directed into the fluid.

## 1. The geometry and the available positions

In the coordinates of edge-ray-geometry.md take the axial direction to be the specified oblique $e$ in the mirror, and write $O=(0,h,0)$ for the central sphere position, $.5\le h^2\le.54$. Thus
$$
 \delta=1-h^2,\qquad P_\pm=(0,0,\pm\sqrt\delta).
$$
The $x$ direction is normal to the mirror. Write
$$
 U=\delta+\rho^2+t^2,\quad \tau=t/U,\quad
 q=1/|X-O|^2,\quad V=qU,\quad \rho=\sqrt{U-\delta-\tau^2U^2}.
$$
The inversion is denoted by $\mathcal I$. The real projection of $X$ has coordinates $(U,\tau)$, the inverse projection $(V,\tau)$. The letter $q$ in this geometry is a reciprocal squared distance, not pressure.

Let $L\gg1$ be the eventual plate distance, fixed before any thin contacts are added. Put $\chi(z)=e^{1-1/z}$ for $z>0$ and zero otherwise. Take
$$
 C(U)=\chi((.58-U)/.02),\quad E(U)=\chi((U-3.8L^2)/(.2L^2)),\quad
 J(\tau)=\chi((|\tau|-.09/L)/(.01/L)).
$$
Define the projected disk and its solid of revolution by
$$
 D=\{C(U)+E(U)+J(\tau)<1\},\qquad T=\{X:(U(X),\tau(X))\in D\}.
$$
The closed sections are $[a(\tau),b(\tau)]$ with $.56\le a\le.58$, $3.8L^2\le b\le4L^2$, $|\tau|\le.1/L$. At the latter two extremes the section is precisely $[.58,3.8L^2]$ and is part of the boundary. The disk has smooth regular boundary by monotonicity of the active cutoff factors. In the whole closed parameter box $\rho^2\ge .96U-\delta>0$, so all projections avoid the axis. The center projects to $(1,0)$ in the interior.

Define the open region
$$
 \Omega=\{X:|X-O|>1,\ X\in T,\ [O,\mathcal I X]\subset T\}.
$$
All additional pieces away from the core are built in this region apart from the prescribed contacts. The image segment has the formulas
$$
 U_\lambda=1+(V-1-q)\lambda+q\lambda^2,\qquad
 \tau_\lambda=\lambda q t/U_\lambda,\qquad
 \partial_\lambda\tau_\lambda=q t(1-q\lambda^2)/U_\lambda^2,
 \qquad 0\le\lambda\le1. \tag{B1}
$$
At $q<1$ the absolute axial coordinate $|\tau_\lambda|$ therefore decreases toward the center. The bound on $U_\lambda$ from above is $\max(1,V)$. If $V\le1-q$ its minimum is $V$. Otherwise its minimum is at least $1-q$, by comparison with the polynomial at $V=1-q$. In particular the segment is contained in $T$ whenever both endpoint coordinates are interior and the latter lower bound exceeds $.58$ in the second case.

Here are the real and virtual primary contacts. Each comes with the entire specified open set of angular choices, in each sign of $x$.

* **High physical charts.** For boundary points $U>1.98$ take $\xi=y/\rho$ in $(-.62,-.57)$. Then
$$
 q=(U+2h^2-1-2h\rho\xi)^{-1},\qquad .58<V<1,\qquad q<.35 .
$$
Indeed $\rho^2=U-\delta-\tau^2 U^2$ and for large $L$ the denominator increases in $U$ on the whole box. At $U=1.98$ it is bounded below by $1.98+2\sqrt{.5}\sqrt{1.48-o(1)}\cdot .57>1/.35$. Also $V$ increases at fixed $\tau,\xi$, since the numerator of its derivative after clearing the denominator is
$2h^2-1-2h\xi(U-2\delta)/(2\rho)>0$.
At $1.98$ its lower bound is
$1.98/(1.98+.08+2\sqrt{.54}\sqrt{1.52}\cdot .62)>.61$.
The only possible second contact is on a platform. Throughout a neighborhood of each compact arc of this type, $\Omega$ is cut out just by $E(U)+J(\tau)<1$, on the physical side of the core. Its other projection lies in the strict horizontal interior. The segment is controlled by (B1).

* **Low inverse charts.** For boundary coordinates $(V,\tau)$ with $V<2.04$ choose $.395<q<.405$ and use the physical antecedent
$$
 U=V/q,\qquad y=(U+2h^2-1-1/q)/(2h),\qquad
 x=\pm\sqrt{\rho^2-y^2}.
$$
Then $1.38<U<5.17$ and $|y|<.95\rho$ for $L$ large. For the last inequality use
$2(.95)^2(U-.5-.01U^2/L^2)>(U+c)^2$
at $U=1.38,5.17$ and $c=-1/.395,\ .08-1/.405$, then concavity and convexity. In particular the physical projection is strictly within the horizontal range. Near each such compact arc the only local condition for $\Omega$ is $C(V)+J(\tau)<1$. On the lower boundary $V\le.58$ the derivative of $U_\lambda$ at $\lambda=1$ is $V-1+q<-.015$, and at a platform $\partial_\lambda\tau_\lambda$ is nonzero. Thus the segment goes strictly inward transversely from any inverse contact, including the rounded portions where the two strict inward directions have the same sign against the defining function. At all points with $V>1-q$ one has $1-q>.595$. The only possible physical contact is on a platform.

The angular parameter is free in each chart. For the low inverse chart $q$ is an angular coordinate of the image as $y'=(V+2h^2-1-q)/(2h)$, $x'=qx\ne0$. For the high chart $\xi$ is an angular coordinate of the physical point. In both charts the other horizontal coordinate has nonzero derivative in the angular variable at fixed primary parameters, since $\partial_\xi q=2h\rho q^2$ in the high chart and $\partial_q U=-V/q^2$ in the low one. These transversality constants need only be positive for the fixed finite $L$. In contrast to a full sheet filling a cross section, the bodies below touch the boundary in finitely many disjoint short arcs.

Every boundary point belongs to one of these open types because $1.98<2.04$. Near the two platforms the secondary boundary on the other projection is simply $|\tau|=.1/L$. In a collar of either primary arc it is on or outside the primary allowed region. In the transition the primary boundary can be written as $\tau=\tau_*(U)$ or $\tau=\tau_*(V)$ with the appropriate sign, by the nonzero derivative of $J$ near its upper value. Thus the secondary collar gap is a smooth nonnegative function of the primary meridian coordinate. In particular one may use exactly the primary contacts even at the handoff between the two kinds.

The relevant positions in $x>0$ are accessible from a common interior hub. Along the high charts decrease $|\tau|$ to zero, moving $U$ slightly inward first at a contact. Then move $U$ to $2.2$ at fixed $\xi$. For a low chart first decrease $|\tau|$ at fixed $U,q$, then vary $U$ to $2.2$ at fixed $q$. The proved bounds hold along these paths. At $U=2.2,\tau=0$ one can vary $q$ from the high-band value through the low-band values to $q=1$ while remaining in $x>0$ and reaching the core at the last endpoint. Indeed $y$ increases up to $(2.2+2h^2-2)/(2h)$, strictly within the allowed transverse range. For segment containment use $V=2.2q$. When $q<.4$ the earlier bounds suffice. When $q\ge.4$, the minimum of $1+(1.2q-1)\lambda+q\lambda^2$ on the segment is at least $1-(1-1.2\cdot.4)^2/(4\cdot.4)>.83$. The core attachment can be a small disk here away from the mirror. The reflected hub and paths work in $x<0$. The topological use of these paths requires just the open component containing their interiors.

## 2. Two pressure values and a tangential derivative from symmetric plate pairs

Let $S=(0,\sqrt{\delta},h)$ in the $(x,y,t)$ coordinates. This is the unit tangent at $P_+$ to the intersection of the sphere and the mirror, since $n_+=(0,-h,\sqrt\delta)$. Use the pressure derivative as a derivative of the scalar trace along that circle, including the variation of the normal. At the sphere prescribe
$$
             q_{\rm wall}(P_+)=q_{\rm wall}(P_-)=0,\qquad \partial_S q_{\rm wall}(P_+)=1 . \tag{B2}
$$
This in particular normalizes the real part of the derivative. We use the stronger complex normalization to simplify the span argument at this base. We establish a regular six-real-coordinate calibration on a symmetric material. All plate variables used for (B2) retain their reflected partners, with equal relative shifts.

Choose an open cap of directions $\omega$ with $\omega_x>0$, $|\omega\cdot e|<.04$ and transverse $y$-direction cosine in a compact subinterval of $(-.62,-.57)$. Use mirror pairs $\omega,M\omega$ in the plate scheme of illumination.md, centered at distances $L+O(1)$ from a common mirror point, with disks of size $O(\sqrt L)$, and then thicken them. We may use the coordinate origin as the common point. The two effective limiting plane coefficients within a pair are identical, since $Md=d$. The two three-component response columns for (B2) are also identical on the unperturbed sphere by reflection, since $M$ fixes the whole calibration circle pointwise and preserves its normal field by covariance. Hence the complex span of the paired pressure columns is all of $\mathbb C^3$ by the open-cap result of illumination.md, the columns simply being doubled. In particular the finite coefficient splitting and insertion of cancelling phase groups of that file can realize all three desired values with six independent real shift derivatives in the limiting system.


The nonstationary chord conditions for the array in illumination.md must be checked with pairing. At a fixed plate direction $\omega_j$ its partner chord is $\pm e_x$. This chord is nongrazing since the normal is proportional to $d+\omega_j$, and its tangential projection differs from that of $d$ since the only other unit direction projecting like $d$ is $-\omega_j$. Its negative has different tangential projection from the chord and also from $-\omega_j$, since the normal is neither parallel to $e_x$ nor degenerate. Every condition with a free other direction follows by the open variation of the chord on the sphere as in that file. One case uses two other directions tied to each other by reflection. The excluded equality of outgoing and reversed incoming tangential projections would force the **sum** of the two unit chords from $j$ to those two directions to be parallel to $d+\omega_j$. This is a proper real analytic exception. Indeed let the member of that pair on the same side approach $\omega_j$ along arbitrary tangent directions, so one chord approaches an arbitrary unit tangent and the other the fixed partner chord. Their sum cannot always have the fixed direction. The same argument applies on the other side. The positive cap may be taken connected and small, so that removing coincidences for these finite tuples leaves an open connected configuration space. One can therefore perturb the positive directions alone to avoid all exceptions at once. The optional test at a reflected plate center in illumination.md is omitted here, since those centers are occupied.

All the transfer, feedback, $C^1$ convergence and finite-dimensional persistence arguments for these paired plates apply verbatim with these chord checks. For large fixed $L$ every plate is strictly inside $\Omega$. Its $U$ is $L^2+O(L^{3/2})$, $|\tau|<.05/L$ and $V=1+O(1/L)$; segment containment follows from (B1) with $q=O(L^{-2})$. The plates in $x>0$ lie in the high-chart component above, strictly away from all the prospective contact curves. Their thickness can now be chosen small and positive to retain an exact regular solution of (B2) by the legal thickening and finite-dimensional persistence arguments in receiver.md. At this step the receiver is still a disjoint union of the ball and the thick plates. This is a legitimate intermediate exterior problem with connected fluid. Its observation patches about $P_\pm$ remain those of the original sphere.

## 3. A rank lemma for the amplitudes along whole contact curves

Use one sign branch first. In each of the two primary types choose three distinct angular constants in a compact subinterval of its open range. For the inverse type these constants are values of $q$ and for the high type they are values of $\xi$. Restrict the high charts to $U\ge1.99$ and the low charts to $V\le2.03$, retaining the indicated open margins. The prospective curves in physical space are disjoint. Indeed the high and inverse physical bands have disjoint $q$ ranges, and within a type the primary projection and angular variable give coordinates. For each primary boundary parameter we have a triple of distinct fluid points $X_1,X_2,X_3$ in $x>0$. Include the reflected triples. The goal of this step is that on each of the compact parameter sets
$$
          \operatorname{rank}_{\mathbb R}
                  [\,u(X_1),u(X_2),u(X_3)\,]=2, \tag{B3}
$$
identifying $\mathbb C$ with $\mathbb R^2$. This condition refers to the physical points also when the primary projected position is an inverse image.


The following small-sphere argument avoids placing any restriction on the phases induced by the plate system at those points. Let $G(X,Z)$ be the exterior outgoing Dirichlet Green function of the current symmetric material with singularity $e^{i|X-Z|}/(4\pi|X-Z|)$. Choose an open ball of candidate centers $Z$ in the accessible positive component of $\Omega$, separated from every planned curve and existing solid. Adding tiny balls of common radius $\epsilon$ at $Z,MZ$ gives the derivative at radius zero
$$
              -4\pi u(Z)[G(X,Z)+G(X,MZ)] . \tag{B4}
$$
The same holds after the normal derivatives at the two unchanged sphere points and the tangential pressure derivative in (B2). Here is a direct verification for any finite set of distinct centers. Represent the perturbed field as the old total plus the sum over the centers $Z_j$ of
$$
       \epsilon_j\int_{S^2}G(X,Z_j+\epsilon_j\omega)b_j(\omega)\,dS_\omega .
$$
On each new sphere this is the Newton single layer on the unit sphere acting on its own density plus an operator tending to zero from $H^{-1/2}$ to $H^{1/2}$ in the product system. The Newton operator has eigenvalues $1/(2n+1)$ on spherical harmonics, so is invertible in these spaces. For the error, the self kernel after subtracting the Newton term is the sum of a smooth regular part times $\epsilon_j$ and
$(e^{i\epsilon_j|\eta-\omega|}-1)/(4\pi|\eta-\omega|)$. This last kernel and its first angular derivatives are bounded by $O(\epsilon_j)$ and have convergent power series in $\epsilon_j$ in these bounds. A bounded Lipschitz kernel acts from $L^2$ to $H^1$ and by adjoint from $H^{-1}$ to $L^2$, hence also in the indicated intermediate norms. The other blocks are smooth times $\epsilon_j$. This proves smooth dependence to the zero radii, with a smooth extension in the radii as parameters there. The limiting densities are $-u(Z_j)$. The result for observations including any fixed derivatives follows from smoothness away from the centers. The estimates and the limiting columns are continuous in the finite plate controls by the same compact-domain inverse and separated Green kernels as in illumination.md. Reflection pairs have equal amplitudes at the two centers, proving (B4).

For each fixed triple, varying $Z$ over the prescribed open ball makes (B4) span all twelve real coordinates consisting of (B2) and the three complex point values. To prove this assume that some real linear functional vanishes on all columns, written as the real part of a complex bilinear pairing. This gives
$$
                          \Re[u(Z)A(Z)]=0
$$
on the open ball. Here $A$ is the outgoing Green combination of the three paired points and three pressure functionals with the complex coefficients of the pairing. The identity continues by real analyticity to the entire exterior with these finitely many observation points removed, which is connected. On the ray $Z=r\omega$,
$$
 r u(r\omega)A(r\omega)
 =e^{ir(1+d\cdot\omega)} a_\infty(\omega)+O(1/r)
$$
in a normalization absorbing the far-field constant. For each $\omega\ne-d$ one can vary $r$ to give arbitrary limiting phases, so $a_\infty(\omega)=0$. By continuity, Rellich and continuation, $A$ vanishes off its poles. Their monopole singularities first eliminate the three coefficients. The remaining boundary distribution consists of the two point masses and the directional derivative functional at $P_+$ with twice the coefficients because $P_\pm$ and $S$ are fixed by $M$. These distributions are linearly independent by testing arbitrary first jets at the two points. The distributional Dirichlet injectivity proved in illumination.md gives all three coefficients zero. This proves the claimed real span. In this calculation the oscillatory incident term at infinity is the fixed actual plane wave, with no angular superposition in the true exterior.


Take finitely many such centers by compactness of the two parameter sets and the openness of a nonzero minor. Centers can all be distinct by arbitrarily small perturbation. Turn on their paired radii, initially small positive numbers, and restore (B2) by the six plate controls. The solution exists smoothly by the regularity of (B2) and the one-sided smooth extension just verified. In a small open box of radii around these positive values the joint rank of the three pressure readings and each triple persists. After the plate controls are eliminated, the triples still have surjective differential in the radii. Indeed any prescribed triple increment and zero pressure increments can already be attained in the full differential using the radii, and such an increment needs zero first-order plate reset.

The rank-deficient matrices in the space of $2\times3$ real matrices have a rank-one smooth stratum of codimension two and the zero stratum of codimension six. The map of radii and a boundary parameter to each matrix is a submersion. The inverse images of these strata are smooth manifolds of dimension strictly less than the dimension of the radius box, so their projections there have measure zero by Sard's theorem, using short open extensions at the endpoints or endpoint strata separately. Thus one may choose positive radii in the box avoiding every failure of (B3). This includes their reflected points by symmetry. We now freeze the radii and retain the six regular paired shifts. The compact rank condition is strict. This procedure does not assume a uniform lower bound on the strength of a shrinking auxiliary sphere.

## 4. From free-point phases to true wall phases

On each compact parameter set each triple now contains a pair of nonzero values with nonparallel complex phases. Use a finite cover by short intervals with a prescribed pair on each and with strict phase margins there. More explicitly there is a uniform lower bound $c_0>0$ on the maximum over the three determinants in absolute value. Take a fixed upper bound $M_0$ on all magnitudes. At each parameter the members of a successful pair have magnitude at least $c_0/M_0$. By uniform continuity, on sufficiently short intervals and small surrounding tubes the values of each member of such a pair remain within open angular sectors of width as small as desired compared with the angle separation modulo $\pi$. For the two-type handoff, use the interior overlap $1.99<U=V<2.03$ on the platforms, where the equality of symbols denotes a common **projected** coordinate. The physical source coordinates of the two types there differ.

One way to cut the tracks without losing coverage is to introduce two nearby copies of every chosen angular constant. The strict rank and angular margins hold for them by continuity. On the first copies use a fine finite partition into closed short pieces with small gaps, and on the second copies use a shifted fine partition with disjoint gap closures relative to the first. Both families can cover the endpoints by extending the chart slightly within its original open range. At each parameter at least one family covers it in the interior of a short piece. For each piece retain two copies belonging to a pair successful at its midpoint. With sufficiently small mesh and the common margins, that pair remains successful on a slightly larger interval. Use the compact pieces strictly inside the enlarged contact intervals, keeping consecutive intervals on a single physical track disjoint. This gives finitely many disjoint physical arcs. Rank is required on the active, compactly supported portions, with open double coverage of the entire projected contour. All choices stay valid on a sufficiently small closed box of the six plate parameters.


Near each physical arc use local coordinates $(s,z,y)$ where $s$ is arclength of the primary meridian curve, $y$ its signed normal distance positive outward, and $z$ the angular increment about the chosen curve. For the high arc these are coordinates about the physical solid of revolution, for the low arc use the same coordinates at the inverse position and pull them back to the physical point by inversion. They are smooth coordinates in the physical chart by §1. Use a disjoint thin open capsule at each arc and its reflected counterpart, for example
$$
                  (1+y/\epsilon)^2+(z/\epsilon)^2+\eta(s)<1 .
$$
Here the nonnegative smooth function $\eta$ is zero on the enlarged contact interval and rises to cross one regularly at each end. Each capsule is a smooth ball whose closure lies in $\Omega$ except for the prescribed closed arc of tangency. Its wall at active points is
$y=-z^2 A(s,z)$ with $A(s,0)>0$. The secondary angular derivative remains nonzero on a small chart by §1. All image segments stay inside the closed projected region with the strict properties in §1. The only possible extra contact of a secondary projection is on one of the two common platforms.

As $\epsilon\to0$ the compact limiting arcs have zero $H^1$ capacity in three dimensions. One can use a logarithmic transverse cutoff with Dirichlet energy $O(1/|\log\epsilon|)$ and vanishing $L^2$ cost on a shrinking tubular neighborhood, including the ends by short extensions. By the thin-body argument of receiver.md and lines-base.md the new total therefore converges smoothly on compact sets away from these arcs in the fluid, and with its wall derivatives near $P_\pm$, including one parameter derivative in the shifts. In detail, the truncated outgoing variational problems have the common Gårding bound and the zero extensions on the added material give compactness into $L^2$. The capacity cutoffs approximate a dense set of old admissible tests in $H^1$. Any failure of a uniform inverse bound gives by normalization and this test approximation a homogeneous limit on the old exterior, hence zero there by uniqueness, then zero in $H^1$ by the Gårding bound. This gives convergence by the same argument and local elliptic estimates. Pull the plate shifts back by smooth maps supported off the arcs. The differentiated equations have forcing supported in fixed smooth regions, so the argument applies to them too. All of this holds on a sufficiently small closed parameter box by taking convergent subsequences of the parameters.

Surround the individual contact arcs by disjoint smooth small neighborhoods within the earlier phase tubes. Choose their diameters small enough that a translate of $\cos(d\cdot X)$ is strictly positive there. The total on each outer neighborhood boundary lies strictly within its prescribed narrow phase sector after the thin limit, uniformly in the parameter box. The two real linear inequalities describing that sector are Helmholtz solutions, zero on the capsule. Divide each by the positive cosine. The resulting equation has no zero-order term, so the maximum principle and Hopf's boundary lemma give the strict corresponding inequalities for each true pressure on the capsule. The neighborhoods can be chosen as short tubes with connected exterior of the one enclosed capsule inside them. Thus at sufficiently small fixed **positive** thickness the paired pressures span the complex plane over the reals on all required active portions. The compact supports then give a positive margin for this fixed material. This argument does not assert convergence of the pressure on the shrinking capsule itself.


## 5. One smooth receiver, perturbations and restoration of the two pressures

Choose paths in the positive component described in §1 connecting the plates, satellite balls and short capsules by a tree with a single root attachment disk on the core, then reflect the tree. No cross-mirror tube is needed. The arcs can be routed through interior points of $\Omega$ with the exception of the core endpoint. For a capsule use a short path from its back side into the primary interior, away from the active curve. For a plate or ball start on a smooth free surface portion. The large $L$ construction leaves disjoint small ambient neighborhoods of the plates contained in this component; any initial path through a plate can be detoured in its neighborhood. For the satellites use the same detours. For the capsules the part of a surface in $\Omega$ is a sphere minus its closed contact arc, hence connected. A transverse path hitting a capsule can be diverted along the exterior side of a compact subarc of that part of its surface. These arguments provide paths after all the separate bodies have been fixed. General position for finitely many paths in an open three-dimensional region gives disjoint interiors, with distinct attachment disks at the vertices on the fixed smooth surfaces. Use a final short transverse path through the sphere at the hub to enter the core. The margin for the entire image segments there was proved in §1.

Thicken these paths to tubes much thinner than the already fixed capsules, smoothing the junctions locally away from the active patches and retaining the entire original ball. A smooth rounded union by local regularization of the minimum of the two transverse defining functions, as in edge-ray-geometry.md §4, achieves this while changing only a small neighborhood of each junction. Near the core use the same open segment margins for exterior points close to the attachment. Elsewhere compactness gives the requisite interior margin. The attachment graph is a tree. Gluing along disks and inserting annuli therefore keeps the boundary a connected smooth embedded sphere. The result has a connected interior and connected exterior by separation, is bounded and one-sided, and has the two spherical patches unchanged. On each sign side the additional boundary away from the core is topologically a disk based on the one attachment circle. Its intersection with the projected restrictions of $\partial\Omega$ away from the core consists of the disjoint closed contact arcs. This gives the geometric input for the corresponding free-region argument.

As the tubes shrink, the same capacity and fixed-form argument as for the capsules gives convergence of all fixed required observations on the protected patches, including pressures on the now fixed active contacts. For the shifts extend the translations of the plates to fixed smooth ambient isotopies supported off the pressure patches, carrying the adjacent tube ends with them. In the pulled-back forms the coefficients and their first parameter derivatives are bounded independently of tube thickness. The solutions converge strongly in the variational norm by the energy identity and test approximation. Hence the differentiated right sides converge as bounded linear functionals on the varying spaces by restriction of the fixed-space forms, and the same argument applies to the first derivatives. At a tube limit the comparison solves the thick-body equations on the disconnected solids with connected exterior. The convergence does not suppose decoupling of their fields.


One may now take a free small wall disk on a tube strictly within $\Omega$ in $x>0$ and a reflected disk in $x<0$, flatten a smaller patch and insert the smooth pits and flat annuli of the auxiliary annulus test used in lines-base.md. Use patches and offsets small enough to stay strictly in $\Omega$, with reflected choices and with support outside the shift collars and protected endpoints. Flattening a smooth patch costs arbitrarily little in $C^1$ by using the quadratic graph remainder, and the pit modifications are chosen with arbitrarily small $C^1$ size. Their role here is only to make those auxiliary patches available. The smooth pullback of the truncated scattering problem shows continuity in the small $C^1$ change in operator norm on $H^1$ to its dual. Elliptic estimates on the unchanged patches give continuity of the required pressure observations. Differentiating the shift equations in unchanged collars gives the same continuity for the shift derivatives. These modifications leave the node and segment geometry and the rank margins intact.

After the regular finite adjustment and choice of radii in §3, each subsequent operation is chosen small enough to preserve the regular six-shift zero of (B2). In the capsule limit choose a fixed small parameter box at the calibrated pre-capsule point on which the phase sectors hold. The $C^1$ limit in (B2) allows one to choose a positive capsule thickness and restore (B2) by a change within that box. The rank holds uniformly there by §4. For this fixed system take narrow enough tubes for $C^1$ persistence in (B2) and the rank margins on the fixed capsule tips. Finally insert the auxiliary patches, taking sizes small enough and restoring the pressures once again. At each step one may take the contraction on the six-dimensional box using the inverse derivative at the old zero, as in illumination.md. Thus (B2) and a nonsingular six-by-six real matrix of pressure derivatives hold on one smooth connected **symmetric** receiver with the true two-phase rank on the selected charts. The paired shifts used for restoration do not move the charts. Both the incident plane and the Dirichlet scattering problem are $M$-invariant there, so the complex first cosine reading is identically zero by symmetry at this base.

Finally rotate the entire body and its calibrated plate family by a small angle about the fixed line $L$, keeping the actual illumination fixed in the original coordinates. The two points $P_\pm$ stay fixed. Projection, inversion about the rotated sphere and all segment containment statements commute with the rotation. The same contact charts rotate with the body, with angular variables shifted by a constant. All required contact values of $x/\rho$ in the physical and inverse positions stay bounded away from zero for small rotation, and the nonzero transverse derivatives persist. The pressure rank and the nonsingular finite matrix persist by continuity. The first four real rows of the nonsingular matrix have an invertible four-column minor. Use these four shifts to restore the two zero pressure values by the implicit function theorem, keeping the remaining shifts fixed. By continuity $\Re\partial_{S_\epsilon}q_{\rm wall}(P_+)>1/2$ for small rotations, where $S_\epsilon$ is the tangent vector obtained by the same rotation of $S$. At the symmetric base the exact value was $1$. The real exterior operator also varies smoothly with $K$ near $1$ by the standard truncated outgoing inverse in this construction. Keeping the incident wave $e^{iK d\cdot X}$ one can do the same restoration for all $K$ in a sufficiently small open interval about $1$. The regularity likewise allows other sufficiently small smooth perturbations supported away from the two patches and preserving the stated strict contact margins.


At any sufficiently small nonzero rotation the two centered sphere patches of the new body and its reflection meet transversely at $P_\pm$. Both axis rays just outside these points are exposed: the components and their segment projections are confined to $\bar T$ away from the axis. There is a genuine material difference near either crossing. This verifies a geometric crossing and the two pressure values. The exposed tangential-contact prerequisite in the historic R8 report concerns a different local geometry under full far-field equality. Here the patches are coincident at the symmetric base and transverse after rotation. The sphere's exact local continuation is given directly in edge-ray-reflection.md. Neither that continuation nor the pressure restoration supplies the missing assertion that the full first cosine reading is zero after leaving the symmetric base. In particular, even the further local pressure equations in edge-ray-pressure.md have not been imposed by (B2).


# Chapter sp3-fold

# A real folded observation of the actual outgoing solution

MT author theorem. This note proves the nonlinear bound; **sp3-symbol.md** computes the principal term and **sp3-inverse.md** gives the local inverse including its finite-dimensional defect. We use a fixed positive frequency, the prescribed unit plane \(p(X)=\exp(ikd\cdot X)\), one true sound-soft obstacle, and the whole outgoing Dirichlet solution at every shape. No freely assigned field on a meridian is used.

## 1. Observation surface and choice of controls

Let \(D_0\) be an original legal smooth body, \(G_0=\mathbb R^3\setminus\overline D_0\), and write \(U_0\) for its true exterior total. Let \(s\in\mathbb T_l=\mathbb R/l\mathbb Z\) parametrize a smooth closed generating curve. In the standard case, use cylindrical coordinates \((\rho,\phi,t)\) around a line in the mirror plane with \(x=\rho\cos\phi\), and put
\[
 X(s,\phi)=(\rho(s),\phi,t(s)),\qquad
 \rho(s)\ge c>0,\quad |\rho'(s)|^2+|t'(s)|^2=1 .
\]
Assume a smooth embedded observation torus in \(\overline G_0\), with finitely many full disjoint contact circles in the sense of parameter curves \(\phi=\phi_i\), and a positive clearance off any small neighborhoods of those curves. We only need the following local assumptions, which allow smooth changes of the observation torus in real space such as composing the coordinates with a smooth inversion away from its pole.

Near branch \(i\) write \(z=\phi-\phi_i\), \(X_i(s,z)=X(s,\phi_i+z)\), and choose a smooth unit normal \(n_i(s,z)\) pointing to the fluid at contact. Use disjoint tubular coordinate patches
\[
                \mathcal X_i(s,z,y)=X_i(s,z)+y n_i(s,z)
\]
throughout which the **actual** wall is the graph \(y=-z^2 A_i(s,z)\), \(A_i\) smooth, \(A_i\ge c>0\), fluid above. Tubes may be taken smaller as needed. The only part of the observation surface meeting such a tube is its own chart at \(y=0\). More generally separate observation patches integrated in the same \(s\) variable suffice if their physical contact neighborhoods are disjoint and all other observations have positive clearance. The metric \(g_i\) of \(X_i(s,z)\) is positive definite, and the normal coordinate \(y\) measures physical length.

Consider
\[
       F(a)(s)=\int w(s,\phi) U_a(X(s,\phi))\,d\phi,                \tag{F1}
\]
with fixed smooth weight, in particular \(w=\cos\phi\). In each contact patch put \(D_s=-i\partial_s\) and prescribe the wall
\[
      y=-z^2\{A_i(s,z)+\chi_i(z)(e^{-z^4D_s^2}a_i)(s)\}.           \tag{F2}
\]
Here \(\chi_i=1\) near zero and is smooth with compact support in a smaller \(z\) interval. Each \(a_i\) is **real**. This is a specific smooth extension of the varied quadratic coefficient at the tip, using smoothing length \(z^2\). Large changes or a variation constant along the entire angular section are not asserted to obey the estimates below. The rest of the wall is unchanged. At \(z=0\) the same observation point and tangent plane remain fixed. If \(\|a\|_\infty\) is small the gap remains positive for \(z\ne0\), by contraction of the heat kernel in sup norm. With smaller controls in the norm below the entire shape varies by a compactly supported diffeomorphism. Hence all original topological conditions persist. For smooth controls the walls are smooth.

For an integer \(m\ge2\), \(0<\alpha<1/2\), set
\[
 r=m+\alpha,\qquad b=r+3/2=m+1+(\alpha+1/2),\qquad
 \mathcal X=(h^r(\mathbb T_l;\mathbb R))^J,\qquad
 \mathcal Y=h^b(\mathbb T_l;\mathbb R^2).
\]
Here \(J\) is the number of branches and \(h^{n+\beta}\) is the closure of smooth functions in \(C^{n,\beta}\) for \(0<\beta<1\). Identify the complex output with its real and imaginary parts. The conclusion is that (F1) is real analytic in a ball about zero as a map
\[
                              F:\mathcal X\longrightarrow\mathcal Y . \tag{F3}
\]
In particular there are \(C,R>0\) such that for \(\|a\|,\|a'\|\le R/2\)
\[
 \|F(a')-F(a)-DF(a)[a'-a]\|_{\mathcal Y}\le C\|a'-a\|_{\mathcal X}^2,
 \quad
 \|DF(a')-DF(a)\|_{\mathcal X\to\mathcal Y}\le C\|a'-a\|_{\mathcal X}.       \tag{F4}
\]
There is no loss in either endpoint exponent in these two bounds. The nonsmooth Banach-space shapes are only an intermediate extension for inversion. The smoothness recovery in **sp3-inverse.md** is required for applications to the original class.

R1768, Proposition 273 concerns an angular average of *complex continuations* from a two-dimensional wall at ordinary contact. R1904, Proposition 331 varies the wall in a differentiated quotient integrated on those complex contours. The real observation (F1), its one-dimensional control and the smoothing in (F2) use neither of those analytic continuation inputs.

## 2. Fixing the observation exactly while gaining one derivative

Write \(A=A_i\) and \(a=a_i\) temporarily. Use a smooth cutoff \(\zeta_i(z,y)\) supported inside the tube, equal to \(\chi_i(z)\) on the affected part of the original wall; for instance multiply \(\chi_i(z)\) by a \(y\) cutoff equal to one around all those wall points. Define
\[
 \begin{split}
 \Psi_a:\quad (s,z,y)&\longmapsto(s,z,y+H(s,z,y)),\\
 H(s,z,y)&=\frac{y\zeta_i(z,y)}{A(s,z)}
       \left[e^{-\lambda(s,z,y)D_s^2}a\right](s),
 \qquad
 \lambda(s,z,y)=\frac{y^2+z^4}{1+A(s,z)^2}.                         \tag{F5}
 \end{split}
\]
Variable-time Fourier multipliers here mean evaluation at the indicated time *after* applying the constant-time multiplier. In particular on \(y=-z^2 A\) the time is exactly \(z^4\), giving (F2). Every \(y=0\) point is fixed. Elsewhere use the identity. The definition is understood for real data as a physical diffeomorphism via \(\mathcal X_i\). For complex data we use the transformed equation in the fixed real coordinate patches with its coefficients as explained in §3.

The estimate used below is
\[
 \|H\|_{C^{m+1,\alpha}}\le C\|a\|_{C^{m,\alpha}} .                  \tag{F6}
\]
There is also a local higher derivative bound. On any patch with \(|y|+z^2\asymp d_0\), \(0<d_0\le1\), one has
\[
          \|D^{m+1+j} H\|_\infty
                   \le C_j d_0^{\alpha-j}\|a\|_{C^{m,\alpha}},
                   \qquad j\ge1.                                   \tag{F7}
\]
Here \(D^k\) comprises all derivatives in the three real coordinates. All constants are uniform on the fixed neighborhood.

For a proof take a smooth even dyadic Fourier partition on the circle. On the band of physical frequencies \(|\xi|\asymp L=2^n\ge1\), the piece \(a_L\) has norm \(\|a_L\|_\infty\le C L^{-r}\|a\|_{C^r}\). This follows by writing the band cutoff on the \(m\)-th derivative of \(a\) with a factor \((i\xi)^{-m}\), subtracting its value at the evaluation point in the mean-zero kernel, and using its \(\alpha\)-moment. For these cutoffs the estimates follow by scaling a smooth compactly supported symbol on the line and periodizing its rapidly decreasing inverse transform.

Insert a slightly enlarged smooth frequency cutoff equal to one on that band. For each derivative of total order \(j\) on the multiplier in (F5), including differentiations of \(e^{is\xi}\), its operator from the band sup norm to the output sup norm at \((s,z,y)\) is bounded by
\[
                C_j L^{j-1}\exp[-c L^2(y^2+z^4)] .
\]
Indeed rescale frequency by \(L\), \(y\) by \(L^{-1}\) and \(z\) by \(L^{-1/2}\). The leading factor \(y\) provides \(L^{-1}\); each differentiation costs at most \(L\), and the rescaled polynomial factors are absorbed in the exponential. The same bound holds for up to two derivatives of the scaled frequency symbol, after removing \(e^{is\xi}\). This gives the kernel \(L^1\) estimate by two integrations by parts on the line and periodization, with output parameters frozen. The finitely many low frequencies obey ordinary smooth bounds. Consequently the \(m+1\) derivatives of the bands have sup norms \(O(L^{-\alpha})\), and their next derivatives \(O(L^{1-\alpha})\). Splitting differences at the reciprocal separation proves (F6); retaining the exponential in the higher bounds gives (F7). The proof also gives (F6)–(F7) for all derivatives in auxiliary smooth parameters of the cutoff and of the positive factors multiplying \(y^2,z^4\) in the heat time. For real data small in \(\mathcal X\), (F6) ensures a uniformly invertible near-identity diffeomorphism.

## 3. The pulled-back full exterior inverse

In Cartesian variables (F5) is \(X\mapsto X+H n_i(s,z)\) in each support. The dependence on \(a\) is linear there even if the underlying wall is merely smooth. Put
\[
     J_a=\det D\Psi_a,\qquad B_a=J_a(D\Psi_a)^{-1}(D\Psi_a)^{-t},
 \qquad L_a u=\operatorname{div}(B_a\nabla u)+k^2J_a u .
\]
These are rational functions of the first derivatives of the displacement near the identity. For complex values use ordinary transpose, without conjugation of the variable coefficients. Thus \(B_a-I,J_a-1\) are analytic into \(C^{m,\alpha}\) for sufficiently small complex parameters, and supported in a fixed bounded set. On real shapes \(V_a=U_a\circ\Psi_a\) has zero trace on the fixed wall and solves \(L_a V_a=0\). Its incident plane at infinity is exactly \(p\), because the map is the identity outside the support.

Let \(\mathcal R\) denote the outgoing inverse of \(\Delta+k^2\) with zero Dirichlet trace on the fixed exterior, on sources supported in this fixed bounded neighborhood. It maps \(C^{m-1,\alpha}\) sources boundedly into \(C^{m+1,\alpha}\) on a larger bounded neighborhood up to the physical wall. One justification is to use the exact spherical outgoing Dirichlet-to-Neumann boundary form on an enclosing ball. The coercivity after a mass shift, compactness and outgoing uniqueness argument is given in **sp-screen.md** §6, with the general \(k\) case by scaling. This gives the \(H^1\) bound on the larger ball. Boundary and interior Schauder estimates on smaller balls with smooth physical wall give the claimed bound, first using local \(H^2\) regularity and the embedding into continuous functions for the sup norm. No inverse at an interior eigenvalue or auxiliary incident field is involved.

Restrict to a bounded region large enough to contain the supports and observations with a collar. Extending the perturbation source by zero near the outer truncation, the equation is
\[
                           V_a=U_0-\mathcal R (L_a-L_0)V_a .
\]
By (F6), \(\mathcal R(L_a-L_0)\) has norm \(O(\|a\|_{\mathcal X})\) on \(C^{m+1,\alpha}\) of that fixed region. Inverting by a convergent series gives analyticity and a uniform bound for \(V_a\) there on a fixed small complex ball. On the real ball the pulled-back solutions are the actual full exterior solutions by exterior uniqueness.

## 4. Half a derivative from the angular integral

We need a bound uniform over the *complex* ball, including the two sides of every angular tip. At \(X_i(s,z)\) for \(0<|z|\ll1\) the distance to the fixed wall is comparable to \(d_0=z^2\), by the graph and smooth coordinates. On a ball of radius \(c d_0\) there one has \(|y|+z^2\asymp d_0\). We claim
\[
                |D^{m+2} V_a(X_i(s,z))|\le C d_0^{\alpha-1}.     \tag{F8}
\]
This estimate concerns the pulled-back field on the fixed domain. It is stronger than a bound obtained by differentiating the global sup estimate alone.

Use a multi-index \(|\beta|=m+1\) and put \(W=\partial^\beta V_a\) on this interior ball. All fields and coefficients are smooth there by (F7) and interior regularity. The differentiated equation has the form
\[
     \operatorname{div}(B_a\nabla W)=-\operatorname{div}G-H_0,\qquad
 G=\sum_{0<\gamma\le\beta}\binom{\beta}{\gamma}
       (\partial^\gamma B_a)\nabla\partial^{\beta-\gamma}V_a,\qquad
 H_0=k^2\partial^\beta(J_a V_a).
\]
Write \(\|\,\cdot\,\|_{\alpha,d_0}\) for the sup norm plus \(d_0^\alpha\) times the \(\alpha\)-Hölder seminorm on that ball. For each \(B_a,J_a\) the derivatives through order \(m\) are bounded in this norm, and the order \(m+1\) derivatives have norm \(O(d_0^{\alpha-1})\). The latter follows by (F7) for \(j=1,2\), the product rule and the scaled mean value estimate. As \(\|V_a\|_{C^{m+1,\alpha}}\) is bounded,
\[
                   \|G\|_{\alpha,d_0}+\|H_0\|_{\alpha,d_0}
                        \le C d_0^{\alpha-1}.
\]
Rescale the ball to fixed radius. The oscillation of \(W\) is \(O(d_0^\alpha)\) by the global bound. Subtract its center value and use the interior \(C^{1,\alpha}\) estimate for divergence form with right side \(-\operatorname{div}(d_0 G)-d_0^2H_0\) in the rescaled variables. The rescaled first derivatives of \(W\) are \(O(d_0^\alpha)\) on a smaller ball. This proves (F8). The estimate applies to the two real components with complex coefficients because the matrices are small \(C^\alpha\) perturbations of the identity. Equivalently apply interior estimates to the real system with uniformly strongly elliptic principal part, whose symmetric quadratic form is a small perturbation of two copies of the identity. The bounded lower order term has already been included in \(H_0\).

Since \(\Psi_a\) fixes the observation, use \(V_a\) in (F1). For \(|\Delta s|=t\ll1\), differentiate \(m+1\) times in \(s\) and split the difference of the integrals near each tip. In \(|z|\le\sqrt t\) the integrand difference is bounded by \(C t^\alpha\) from the fixed-domain estimate and the smooth charts. Outside this strip near the same contact it is at most \(Ct |z|^{2\alpha-2}\) by (F8). Away from all contacts the cost is \(O(t)\). Thus the difference is bounded by
\[
          C t^{\alpha+1/2}+C t\int_{\sqrt t}^{c_1}z^{2\alpha-2}\,dz
                        +O(t)\le C' t^{\alpha+1/2}.                 \tag{F9}
\]
Both the strict upper bound \(\alpha<1/2\) and the \(z^2\) smoothing length matter. In particular no borderline Lipschitz estimate at \(\alpha=1/2\) is being used.

## 5. Analyticity at the endpoint norm

For the analytic extension take one complex scalar output (F1) without splitting into real parts, and restrict later to real \(a\). The Neumann expansion of §3 gives complex analyticity into the weaker \(C^{m+1,\alpha}\) norm. Section 4 gives local boundedness in \(C^b\) on the same complex ball. Here is a direct way to pass to the stronger norm. At a base point inside a smaller ball apply the one-variable Cauchy formula along each complex line of unit direction. Estimate every derivative evaluation through order \(m+1\) and every normalized Hölder difference of those derivatives under the Cauchy integral using (F9). The homogeneous Taylor coefficients of order \(j\) therefore have \(C^b\) norm bounded by \(C R_0^{-j}\) in every unit direction, with \(R_0\) any fixed smaller line radius. Polarization makes them continuous multilinear maps with values in the stronger space. Their Taylor series converges there on a smaller ball and agrees with the weak-space map. This proves the stronger analyticity. At smooth controls the output is smooth by fixed-wall regularity. Taking limits of smooth controls now proves (F3) on the little Hölder spaces and the same argument gives the claimed bounds (F4). More explicitly, a uniform bound \(M\) on the strong output norm on a ball of radius \(R\) gives a second differential bound \(C M/R^2\) on the concentric half ball by Cauchy estimates and polarization, with an absolute constant \(C\). This supplies the quadratic remainder even when arbitrarily high frequencies of a small shape variation are present.


# Chapter sp3-symbol

# The complete principal coefficient at a folded observation

Continue with **sp3-fold.md**, (F1)–(F5). In this note \(q_i(s)\) denotes the complex physical pressure \(\partial_{\nu_0}U_0\) at \(X_i(s,0)\), with \(\nu_0\) pointing into the true exterior. Set \(p_i(s)=\sqrt{g_i^{ss}(s,0)}\), where the superscript refers to the inverse surface metric, and put
\[
 c_i(s)=\int_{\mathbb R} Z^2\exp[-Z^4-p_i(s)A_i(s,0)Z^2]\,dZ,\qquad
 Q_i(s)=w(s,\phi_i)q_i(s)c_i(s).                                    \tag{S1}
\]
In a patch formulation use the weight at \(z=0\), including any integration Jacobian. Each \(c_i\) is smooth and strictly positive. For the ordinary arclength surface of revolution \(p_i=1\), with \(w=\cos\phi\) the coefficient is \(c_i q_i\cos\phi_i\). Identify each \(Q_i\) with its two real components. For \(\Lambda=(1+D_s^2)^{1/2}\),
\[
             DF(0)b=\sum_i Q_i(s)\Lambda^{-3/2}b_i+K b .          \tag{S2}
\]
Here \(K:h^r\to h^{r+3/2}\) is compact. More precisely the remainder gains two derivatives wherever these Hölder indices are nonintegral. The proof below computes the output on every high Fourier mode with arbitrary differentiable remainders. It treats the true curved exterior problem.

## 1. The boundary data

For a smooth variation \(b_i\) supported in one control, let \(u\) be the Eulerian derivative of the total field at zero. It is outgoing and solves the homogeneous Helmholtz equation on the full fixed exterior, with only the following Dirichlet data on the changed wall:
\[
   u(\mathcal X_i(s,z,-z^2 A_i))=
     z^2\chi_i(z)\,(e^{-z^4D_s^2} b_i)(s)\,B(s,z),\quad
     B(s,z)=\big(\nu_0\cdot n_i(s,z)\big)\,
                       \partial_{\nu_0} U_0(\mathcal X_i(s,z,-z^2 A_i)).
                                                                    \tag{S3}
\]
Indeed the Eulerian derivative is the material derivative of **sp3-fold.md** minus the displacement dotted with \(\nabla U_0\). The material derivative has zero boundary trace and the displacement equals \(-z^2\chi_i(e^{-z^4D_s^2} b_i)n_i\) there. On every compact fluid set the physical equation may be differentiated, and outside the deformation region the differentiated incident wave is zero. This proves (S3) with its sign. Evaluation on the observation surface is unchanged by the coordinate perturbation, so the derivative of (F1) is the integral of \(u\). In particular \(B(s,0)=q_i(s)\). Extend this calculation linearly in a Fourier test \(b_i=e^{i\kappa s}\) by combining the two real variations, with \(\kappa=2\pi n/l\). We first calculate the scalar complex output operator on real controls and take its two real parts after Fourier synthesis.

## 2. A curved boundary construction for high frequency

Omit \(i\) temporarily. Straighten the *actual* wall by
\[
      t=y+z^2 A(s,z),\qquad t\ge0\quad\text{on the fluid side}.
\]
Thus the observed torus has \(t=z^2 A(s,z)\). In this chart write the full Helmholtz operator as
\(L=\sum a_{jk}\partial_j\partial_k+\sum b_j\partial_j+k^2\).
All coefficients are smooth. The metric at \(z=t=0\) has the normal direction orthogonal to both tangents and normal length one, because the first derivatives of \(z^2A\) in \(s,z\) vanish there. Hence at that locus
\[
              a_{tt}=1,\quad a_{ts}=a_{tz}=0,\quad a_{ss}=p(s)^2 .
\]
The \(s,z\) cross term need not vanish.

For \(\lambda=|\kappa|>0\), \(\sigma=\operatorname{sign}\kappa\), introduce
\[
        \varepsilon=\lambda^{-1/2},\qquad Z=z/\varepsilon,\qquad
        T=t/\varepsilon^2.
\]
The carrier is \(e^{i\kappa s}\). After conjugation by that carrier and division by \(\lambda^2\), the operator is obtained by replacing each derivative by
\[
       \partial_s\mapsto i\sigma+\varepsilon^2\partial_s,\qquad
       \partial_z\mapsto\varepsilon\partial_Z,\qquad
       \partial_t\mapsto\partial_T
\]
in the second-order terms. First-order terms have an additional \(\varepsilon^2\) and the zero-order term a factor \(\varepsilon^4\). Evaluate coefficients at \((s,\varepsilon Z,\varepsilon^2 T)\). Expansion in \(\varepsilon\) to any fixed order gives
\[
                L_0+\varepsilon L_1+\cdots,\qquad
                L_0=\partial_T^2-p(s)^2 .                          \tag{S4}
\]
Each \(L_j\) is a differential operator with smooth periodic \(s\)-coefficients polynomial in \(Z,T\). In particular the angular derivatives, lower-order metric terms and Helmholtz term occur in this recursion.

Seek the trial solution
\[
 u_{\rm app}=e^{i\kappa s}\varepsilon^2\,
        \chi_0(z,t)\sum_{j=0}^{N}\varepsilon^j V_j(s,Z,T) .          \tag{S5}
\]
Here \(\chi_0\) is supported inside the collar and equals one near the whole contact curve. In (S3) expand \(B(s,\varepsilon Z)\) in \(\varepsilon\), writing its coefficients as \(B_j(s,Z)\), so \(B_0=q\). For order \(j\) require
\[
 \begin{split}
 L_0 V_j&=-\sum_{a=1}^j L_a V_{j-a},\\
 V_j(s,Z,0)&=Z^2 e^{-Z^4} B_j(s,Z),\qquad V_j\to0\quad(T\to\infty).
 \end{split}
\]
In particular
\[
                       V_0=q(s) Z^2 e^{-Z^4-p(s)T}.
\]
Every \(V_j\) is \(e^{-Z^4-p(s)T}\) times a polynomial in \(Z,T\) with smooth \(s\) coefficients, possibly depending on \(\sigma\). Indeed all the differentiated sources have this form. After the exponential is removed, the equation in \(T\) is \(P''-2p P'=Q\). Solving for the polynomial \(P'\) by descending coefficients is possible because \(p\) has a positive lower bound, and its integration constant in \(P\) is fixed by the boundary value.

We justify this expansion for the true global solution. For every fixed integer \(j_0\ge0\), on any such trial the residual after division by the carrier and the scale \(\varepsilon^2\lambda^2\) is bounded by
\[
           C_{j_0,N}\varepsilon^{N+1}
                   (1+|Z|+T)^{M_{j_0,N}}e^{-c(|Z|^4+T)}
\]
through \(j_0\) derivatives in \(s,Z,T\), after slightly reducing \(c>0\). Taylor's formula for \(a(s,\varepsilon Z,\varepsilon^2 T)\) gives this bound after multiplication by the exponential-polynomial factors; the same reasoning applies to differentiated coefficients. Derivatives of \(\chi_0\) act only where \(|z|\) or \(t\) is bounded below and produce faster-than-power errors. The boundary residual after removal of \(e^{i\kappa s}\varepsilon^2\) has the same bound at \(T=0\), since \(\chi_i\) and \(\chi_0(\,\cdot\,,0)\) equal one near zero. Outside the support of the construction any leftover boundary data are exponentially small. In physical coordinates one derivative costs at most \(\varepsilon^{-2}\), including the carrier. Therefore for every prescribed \(a_0,M_0\), choosing \(N\) sufficiently large makes the physical volume and trace residuals both \(O(\lambda^{-M_0})\) in \(C^{a_0}\).

Extend (S5) by zero off the collar. Subtracting it from the true solution gives an outgoing problem on the fixed full body. The smooth boundary residual may be lifted into a fixed collar by a smooth cutoff constant along normals at the wall. The lift costs a fixed finite number of derivatives in the volume source. Apply the same fixed-domain inverse as in **sp3-fold.md** §3 to this compactly supported source. By choosing the initial \(a_0,M_0\) large enough, the correction is \(O(\lambda^{-M})\) in any specified \(C^a\) norm on the whole compact observation torus. In particular no other branches or distant scattered return have been dropped without a bound.

## 3. Integration and compact remainder

At observation \(T=Z^2 A(s,\varepsilon Z)\), \(dz=\varepsilon dZ\). Insert (S5) and expand \(A\), the weight, and all coefficients at \(\varepsilon=0\). Every fixed number of \(s\) derivatives costs only a polynomial in \(Z\) after the carrier is removed. The estimates follow by Taylor's formula under an integrable bound \(C(1+|Z|)^M e^{-c|Z|^4}\), since \(A>0\) on the chosen chart. Thus for every fixed \(L,a\) the output on a nonzero high mode is
\[
 e^{i\kappa s}\left[
  \lambda^{-3/2}Q_i(s)+\sum_{j=1}^{L}\lambda^{-(3+j)/2} C_{j,\sigma}(s)
                  +E_\kappa(s)\right],\qquad
 \|E_\kappa\|_{C^a}\le C_{a,L}\lambda^{-(4+L)/2}.                   \tag{S6}
\]
All \(C_{j,\sigma}\) are smooth. The global residual estimate in §2 is taken with enough extra powers to absorb differentiation of the removed carrier. The leading term is exactly (S1). The angular integration is with \(d\phi\); no surface density factor is inserted in this observation. In cylindrical coordinates the full radial dependence has already entered the coefficients of (S4).

For a smooth factor multiplying a one-sided multiplier \(\mathbf 1_{\{\pm\kappa>0\}}|\kappa|^{-d}\) on the circle, the map \(h^s\to h^{s+d}\) is bounded when both exponents are positive and nonintegral. A direct proof uses the dyadic kernel estimate in **sp3-fold.md** §2 on each enlarged band, with sup norm cost \(O(L^{-d})\) and its \(j\)-th derivative cost \(O(L^{j-d})\). Summing derivatives and taking first differences at the reciprocal scale gives the Hölder estimate; use smooth density for the little spaces. The same proof applies to a multiplier with symbol derivatives of order \(j\) bounded by \(C_j|\kappa|^{-d-j}\) away from zero, also with negative \(d\). Low modes have finite rank. The difference between \(|\kappa|^{-3/2}\) and \(\langle\kappa\rangle^{-3/2}\) has order \(-7/2\). In (S6) the explicit terms after the first have order at most \(-2\). For the final error, take \(a>s+2\) an integer and \(L\) so large that the physical-mode \(C^a\) norms of \(e^{i\kappa s}E_\kappa\) are summable. This part then maps bounded functions to \(C^a\), since their Fourier coefficients are bounded. The remainder gains at least two derivatives for \(s=r\). Its inclusion in \(h^{r+3/2}\) is compact. Equation (S2) follows first for smooth controls, then for the full real Banach space by density and (F3).


# Chapter sp3-cross

# Short arcs and transverse observations in the true exterior

This extension of **sp3-fold.md**, **sp3-symbol.md** is useful for multiple axes. It treats compactly supported changes on disjoint arcs, allows further fixed contacts outside the changed arcs, and isolates exactly the regularity needed of *other* angular integrations through the same spatial patch. The extra regularity is nonlinear. A high-frequency formula at one smooth shape alone would not give it.

## 1. Spatial arrangement and spaces

Use finitely many observed smooth tori or smooth parametrized observation sheets \(X_j(s_j,\phi_j)\) with \(s_j\in\mathbb T_{l_j}\), fixed smooth integration weights, all in the closure of the true exterior. All the observation maps have rank two where used. Allow a finite decomposition by smooth cutoffs on the parameter domains. Use a single true incident plane and the same true outgoing solution for *all* observations. The following assumptions are local.

* There are finitely many pairwise disjoint physical wall neighborhoods (“arcs”) indexed by \(i\). Designate one observation \(j=j(i)\) for each. Its coordinates near the arc are \(s=s_j,\ z=\phi_j-\phi_i(s)\), with \(\phi_i\) smooth. Use exactly the normal-coordinate charts of **sp3-fold.md** on an open interval \(I_i\) in \(s\). The wall in this patch is \(y=-z^2 A_i(s,z)\), \(A_i\ge c>0\), with \(y\) increasing into fluid. This holds throughout an open neighborhood of the support of the change, including a margin. There is no condition on how the contact ends past that margin, except smoothness of the wall and admissibility of all observations.
* Use a real cutoff \(\gamma_i\in C^\infty_c(I_i)\) multiplying the entire change in (F2), **after** the heat operator, and similarly multiplying \(H\) in (F5). As before \(a_i\) is a real function on the whole \(s_j\) circle. All changed collars are disjoint. Denote by \(S_i\) the compact arc \(z=y=0,\ s\in\operatorname{supp}\gamma_i\). At every observation parameter mapping to any \(S_i\), either this is the designated chart, called a direct observation here, or the next hypothesis holds.
* For every other such observation its angle fiber is transverse in the following precise sense. Write \(v=s_j\) for this observation's parameter. The map \((v,\phi_j)\mapsto(v,s)\), with \(s\) the first coordinate in the physical \(i\)-chart, has nonzero Jacobian. In coordinates \((v,s)\) it has
\[
         (s,z(s,v),g(s,v)),\qquad g(s,v)\ge0,                    \tag{C1}
\]
where \(z,g\) are smooth on an open rectangle. We require this near the parameters in question, with ordinary smooth partitions allowed. When the surfaces coincide, it suffices that \(dv/dz\ne0\) at fixed \(s\) on that surface. This includes distinct projected axes on a common spherical radial plateau whenever the corresponding angle derivative of \(s\) is nonzero. The condition \(g\ge0\) also permits departure into the outward side of the designated surface, including flat departure at a platform end.

Choose disjoint small physical collars and cutoffs as above. By compactness the preimages of these small collars are covered by the declared open observation charts, shrinking collars about \(S_i\) if necessary. A smooth partition gives three types of terms. There are direct charts at \(y=0\), cross terms satisfying (C1), and terms away from all \(S_i\). In the last type we can arrange positive separation from the support of the full deformation by shrinking the latter further. Even contact with the fixed wall is allowed there. The pulled-back solution has all derivatives bounded near this last observation set by boundary or interior regularity for the fixed local homogeneous equation. No positive gap is needed at the fixed contacts. In particular a smooth flat lift of an arc beyond the active region causes no singularity in this argument.

Let \(m\ge6,\ 0<\alpha<1/2,\ r=m+\alpha,\ b=r+3/2\). Use the product real Banach spaces
\[
 \mathcal X=\prod_i h^r(\mathbb T_{l_{j(i)}}),\qquad
 \mathcal Y=\prod_j h^b(\mathbb T_{l_j};\mathbb R^2).
\]
For a small ball in \(\mathcal X\), write the actual observation vector as
\[
                  F(a)=D(a)+C(a).                               \tag{C2}
\]
Put all direct terms in \(D\), using cutoffs summing to one at the designated preimages of each \(S_i\). Put cross terms and the separated remainder in \(C\). Then

1. \(D:\mathcal X\to\mathcal Y\) is real analytic. Its derivative at zero has the direct symbol (S2) in each block, with
\[
 Q_i=\gamma_i(s) w_{j(i)}(s,\phi_i(s))\,q_i(s)
       \int_\mathbb R Z^2 e^{-Z^4-p_i(s) A_i(s,0)Z^2}\,dZ.       \tag{C3}
\]
Here the metric used in \(p_i=\sqrt{g_i^{ss}}\) is in the new \((s,z)\) coordinates. Terms outside these principal blocks are compact.
2. \(C\) is \(C^2\) as a map from \(\mathcal X\) into \(\prod_j C^{2m-2}(\mathbb T_{l_j};\mathbb R^2)\) with bounded first and second derivatives on a smaller ball. This space embeds compactly into \(\mathcal Y\). Moreover at every real \(a\) small in \(\mathcal X\) which belongs to the higher little Hölder space of exponent \(M+\alpha\), \(M\ge m\) an integer, one has
\[
                       C(a)\in\prod_j C^{2M-2}.                   \tag{C4}
\]
No high-norm smallness is required for (C4).

The first assertion follows from (F5)–(F9) with the additional smooth factors, and the compactly supported amplitudes of (S3)–(S6). Derivatives of \(\gamma_i\) enter later terms in the expansion. All amplitudes of (S5) constructed on this interval are supported in \(\operatorname{supp}\gamma_i\) in the \(s\) variable, so extension by zero creates no error at the ends. We prove the second assertion next.

## 2. Angular differentiation costs half the order

Use first smooth real controls. Write \(t=y+z^2A(s,z)\) so the old wall is \(t=0\). In this chart use \(Z=\partial_z|_{s,t}\), \(D\) for arbitrary coordinate derivatives and
\[
 n_h=m+1-\lceil h/2\rceil,\qquad 0\le h\le 2m-2,\qquad
 d=t+z^2\quad(t\ge0).
\]
Work near an active arc in slightly smaller coordinate charts as necessary. Constants may depend on the fixed chart. Estimates in this section hold also with up to three derivatives in real controls in unit directions, at smooth controls and in smooth directions. Put \(V=U_a\circ\Psi_a\) on the fixed exterior, expressed here in \((s,z,t)\).

We claim, uniformly on a small ball, that
\[
 \|Z^h V\|_{C^{n_h,\alpha}}\le C,\qquad
 |D^l Z^h V|\le C_l d^{n_h+\alpha-l}
              \quad (0<d<1,\ t\ge c_0d,\ l>n_h).                 \tag{C5}
\]
The second estimate is only needed in the indicated interior region, for an arbitrary fixed \(c_0>0\).

First, the dyadic bound of **sp3-fold.md** §2 for \(D^l Z^h H\) applied to the \(L\)-band of \(a_i\) is
\[
       C_{h,l} L^{l+h/2-1}e^{-cL^2(t^2+z^4)}\|(a_i)_L\|_\infty.  \tag{C6}
\]
Indeed in \(T=Lt,\ W=\sqrt L z\) the factor \(y\) becomes \(L^{-1}(T-W^2 A)\), and the rescaled positive heat time times \(L^2\) is comparable to \(T^2+W^4\). All its differentiated polynomial factors are absorbed by the exponential. A \(Z\) derivative costs at most \(\sqrt L\); the proof for the band kernels with their output parameters frozen is unchanged. In particular \(Z^h H\) is bounded in \(C^{n_h,\alpha}\). For a coefficient \(B\) of the pulled-back divergence form, including the chart and mass factors, one obtains
\[
 \|Z^h B\|_{C^{n_h-1,\alpha}}\le C,\qquad
 |D^l Z^h B|\le C_l d^{n_h-1+\alpha-l}\quad(l>n_h-1).
                                                                    \tag{C7}
\]
For the high derivative estimates the summation uses (C6) with \(d\asymp |t|+z^2\). In a differentiated product each factor has at least the retained regularity \(n_h-1+\alpha\); the sum of the positive losses \((l_j-(n_h-1+\alpha))_+\) is at most \((\sum l_j-(n_h-1+\alpha))_+\). The inverse of the Jacobian has the same bounds by differentiation, as it remains uniformly bounded. These arguments give (C7) on smaller balls of radius \(c d\) in the scaled Hölder norm \(\|\cdot\|_{\alpha,d}\) of (F8), by also using the next derivative.

For the global regularity part of (C5), extend \(Z\) to a smooth compactly supported vector field tangent to the old wall by a cutoff. Its flow preserves the entire exterior. Pull the equation back by this flow with parameter \(\theta\). The \(j\)-th derivatives in \(\theta\) at zero of the transformed coefficients are bounded in \(C^{n_j-1,\alpha}\) by (C7) and differentiation of the smooth flow. The differentiated fields still have zero boundary trace and are outgoing for \(j\ge1\). Use induction in \(h\). The \(h\)-th differentiated equation for the field has the original operator \(L_a\) and a compact source consisting of divergences of products of a \(j\)-th differentiated coefficient and the gradient of a field differentiated \(h-j\) times, \(1\le j\le h\), and the analogous mass terms. These products before divergence are bounded in \(C^{n_h-1,\alpha}\). Since \(n_h\ge2\), the inverse of **sp3-fold.md** §3 at exponent \(n_h\) gives the first estimate, starting at \(h=0\). The ball is chosen small at the finitely many needed exponents. Control derivatives follow by the same argument, inducting first on \(h\), then on their number. If \(j=0\) in a source containing a differentiated coefficient, that coefficient has at least one control derivative, so the field factor has fewer. The flow agrees with translation in \(z\) near the smaller chart, proving the assertion for \(Z^h V\).

For the interior part use induction in \(h\), and for each \(h\) successively gain arbitrary orders \(l>n_h\) on rescaled balls of radius comparable to \(d\). In the flattened chart, apply \(\partial^\beta Z^h\), \(|\beta|=l-1\), to the divergence equation, also differentiating in controls as desired. In the principal divergence keep the term with all derivatives on the field. The remaining divergence sources and the mass terms have scaled \(\alpha\)-norm \(O(d^{n_h+\alpha-l})\). To see this, a coefficient with \(a\) of the \(\beta\) derivatives has loss at most \((a-(n_h-1+\alpha))_+\) by (C7). In its product with a field gradient the field loss is at most \((l-a-(n_h+\alpha))_+\). Their sum is at most \(l-n_h-\alpha\), by taking the two endpoints in \(0\le a\le l-1\) of this convex expression. When \(a=0\) the field in this remaining term has fewer \(Z\) derivatives, or the same number and fewer control derivatives, so its needed derivative of order \(l\) is already available. For \(a\ge1\) only previous orders in \(l\) are used. Mass terms require one fewer derivative. The induction is in \(h\), then number of control derivatives, then \(l\), with all finite lower levels of the outer inductions available.

For \(l=n_h+1\) subtract the center value of the differentiated unknown, whose oscillation is \(O(d^\alpha)\). For larger \(l\) use the previous scaled sup bound \(O(d^{n_h+\alpha-l+1})\). The same rescaled interior \(C^{1,\alpha}\) estimate as for (F8) proves the derivative bound and its scaled \(\alpha\)-norm. At each finite order choose nested balls inside the interior region, invoking the lower order estimate for a smaller positive \(c_0\) if needed. This proves (C5).

For (C4), repeat the estimates with \(m\) replaced by \(M\). The \(L_a\) inverse at high orders in the real case follows from the low inverse and ordinary successive Schauder estimates on the fixed compact set, because \(B_a,J_a\) are bounded in \(C^{M,\alpha}\), with constants depending on that bound, and uniformly elliptic by low-norm smallness. No series expansion in a large high norm is needed. The argument applies on bounded high-norm sets within the small low ball.

## 3. Actual observation at a crossing and nonlinear compactness

Use (C1). At fixed \(s\), suppress \(s\) in the notation. For real controls define
\[
 \eta+H(s,z(v),\eta)=g(v),\qquad
 T(v)=\eta+z(v)^2 A(s,z(v)),\qquad \delta=g(v)+z(v)^2.
\]
Here \(H\) is in the original \(y\) coordinates. Since \(H(s,z,0)=0\) and \(1+H_y\) is uniformly positive and bounded, \(\eta\ge0,\ \eta\asymp g,\ T\asymp\delta\). Thus (C5) applies at \(t=T,\ d\asymp\delta>0\). The **physical** solution in the crossing integral is exactly
\[
                       V(s,z(v),T(v)).                            \tag{C8}
\]
Both the cutoff and the Jacobian in the new integration variable \(ds\) are smooth and independent of \(a\). There is no assumption that a point with \(g>0\) is fixed by the deformation.

Write \(\partial_a^p\) for any mixed directional derivative in the controls, \(0\le p\le3\). We have
\[
 |\partial_v^j\partial_a^p T|\le C\delta^{(1-j/2)_+}
                   \qquad(0\le j\le 2m-2).                      \tag{C9}
\]
In fact \(|g'|\le C\sqrt g\) on the smaller rectangle follows from nonnegativity and Taylor's formula with bounded second derivative. The same estimate holds with \(g\) replaced by \(z^2A\). This gives the required weights for the prescribed terms. For \(\eta\) use implicit differentiation. The equation at order zero gives \(\eta=O(\delta)\), and \(|H_z|\le C|\eta|\) at fixed \(y=\eta\) since \(H(s,z,0)=0\) and \(H_{zy}\) is bounded. Thus \(|\eta'|\le C\sqrt\delta\). The fixed-\(y\) version of (C6) gives
\[
   |\partial_z^h\partial_y^\ell\partial_a^q H(s,z,\eta)|
         \le C_{h,\ell}\left(1+\delta^{m+1+\alpha-h/2-\ell}\right).
\]
Indeed each \(z\) derivative still costs only \(\sqrt L\); the exponent cannot be zero for the allowed \(\alpha\). The same estimates and vanishing at \(y=0\) hold for one control derivative of \(H\); higher ones vanish.

Move the term \(H_y\partial_v^j\partial_a^p\eta\) to the left with the identity. In every other product a partial derivative with \(h\) derivatives in \(z\) and \(\ell\) in \(y\) multiplies \(\ell\) already bounded differentiated \(\eta\) factors, and smooth \(z\) factors consuming at least \(h\) of the \(v\)-derivatives. Inducting in total order gives a product weight at least \(\delta^{(\ell-(j-h)/2)_+}\) in the sense of a bound by a constant times this power. Combined with the displayed estimate this controls all potentially growing terms, because \(m+1+\alpha-j/2>0\). For \(j=0,1\) one needs the positive powers of (C9) as well: they follow from the product weight when \(\ell\ge1\), and from \(H,H_z=O(|\eta|)\) when \(\ell=0\), also for one control derivative. This proves (C9).

Now differentiate (C8) with \(j\le2m-2\) derivatives in \(v\) and \(p\le3\) in controls. Each term contains a field derivative \(\partial_t^\ell Z^h\partial_a^q V\), together with \(\ell\) differentiated \(T\)'s and smooth factors, consuming at least \(h\) of the \(v\)-derivatives in \(z\). By (C9) the weight for these \(T\)'s is again \(\delta^{(\ell-(j-h)/2)_+}\). If \(\ell>n_h\), combine (C5) with
\[
       n_h+\alpha-\ell+\ell-(j-h)/2
                \ge m+\tfrac12+\alpha-j/2>0 .
\]
For \(\ell\le n_h\) use the bounded part of (C5). These bounds hold also at \(\delta=0\) by smoothness for the current smooth controls. At such points \(T=0\); if the vanishing set has interior, the total field there is identically zero. Thus the differentiated integrands are uniformly bounded through all the indicated orders. Integration in \(s\) proves the \(C^{2m-2}\) bound, including the bounds for first, second and third control derivatives on unit smooth directions.

Finally the fundamental theorem of calculus on line segments between smooth controls gives Lipschitz bounds through the second control derivative in these strong operator norms. By density in the little Hölder spaces they extend to the full ball and Taylor's formula identifies them as the actual first and second Fréchet derivatives. The value agrees with the physical solution by the low-norm convergence of \(V,\Psi_a,\Psi_a^{-1}\). The same reasoning on bounded high-norm sets (using only values and first derivatives) proves (C4). In particular it is legitimate to treat \(C\) as a compactly smoothing summand of the derivative and to iterate (C4) at a rough solution. No joint \(C^\infty\) translation conjugacy of this cross term has been assumed.


# Chapter sp3-inverse

# A finite-defect nonlinear inverse using real smooth controls

This is the inverse statement for **sp3-fold.md**–**sp3-symbol.md**, including the multiple-axis short-arc case of **sp3-cross.md**. In the single case take \(D=F,\ C=0\); in the multiple case use \(F=D+C\) as in (C2). Take \(m\ge6,\ 0<\alpha<1/2,\ r=m+\alpha,\ b=r+3/2\) throughout. All linear spaces and ranks are over the reals, with two output components per complex value. Data and norms are for the full observation integral of the actual solution.

## 1. Hypothesis and conclusion

Assume that for **each** \(s_j\) the columns (C3) of its designated charts span \(\mathbb R^2\). In the single case the columns are (S1). This is a condition on the *actual incident pressures* with their specified weights and support cutoffs. It allows changing the active pair of columns with \(s_j\). Equivalently, for each block \(Q_j\) the matrix \(Q_jQ_j^\top\) has eigenvalues uniformly bounded below by a positive constant. Write \(L=DF(0)\).

Then \(\operatorname{im}L\) is closed and has finite codimension \(e\). There are \(e\) smooth real two-component output vectors \(v_1,\ldots,v_e\), collectively denoted \(v\), and a \(C^2\) local solution of
\[
        F(a(g,\kappa))=F(0)+g-v\,c(g,\kappa),\qquad
        g\in\mathcal Y,\quad \kappa\in\ker L,\quad c\in\mathbb R^e, \tag{I1}
\]
for small \((g,\kappa)\). The parameter \(a\) is obtained by adding \(\kappa\) to an element of a fixed closed complement of \(\ker L\) in \(\mathcal X\). All sufficiently small exact solutions arise by imposing \(c(g,\kappa)=0\). For smooth \(g,\kappa\) the constructed control and body are smooth, including when the finite defect has not vanished. The solution stays on the original physical class for smooth small real controls. Additional fixed finite smooth wall changes away from the observations may be included as independent variables in the derivative and inverse, provided they act by smooth compactly supported diffeomorphisms away from the changing collars and their observations. They have only smooth finite-column effects on this construction.

If \(e=0\), every sufficiently small increment \(g\) is achieved. Otherwise (I1) leaves a genuine finite-dimensional test. It does not assert that \(g=-F(0)\) is small enough or that its defect vanishes.

## 2. Linear complement and radius

Let \(B_j=Q_j^\top(Q_jQ_j^\top)^{-1}\), blockwise \(B=(B_j)_j\). For \(\Lambda_j=(1+D_{s_j}^2)^{1/2}\) define
\[
             P=B\Lambda^{3/2}:\mathcal Y\longrightarrow\mathcal X .
\]
The norm is bounded in terms of the fixed multiplier norms and \(C^r\) multiplication norms of \(B_j\), which involve the lower rank bound and the derivatives of \(Q_j\). Then
\[
                D'(0)P=I+K_D,\qquad LP=I+K_F,                   \tag{I2}
\]
with both remainders compact. Indeed (S2), (C3) give the identity upon commuting \(B\) past the smoothing power. For a single Fourier monomial the commutator of \(\Lambda^{-3/2}\) with multiplication, followed by \(\Lambda^{3/2}\), is multiplication by that monomial times a multiplier of order \(-1\) (the shifted difference of the two powers). The dyadic argument in **sp3-symbol.md** §3 gives compactness. Approximation of the smooth \(B\) by finite Fourier sums in all the required multiplication norms proves it in general. The additional term \(C'(0)P\) is compact by (C4) and its proof.

Thus \(LP\) is Fredholm of index zero. In this setting one can see this by approximating its compact part in norm by finite-rank maps, using bounded Fejér convolutions converging strongly to the identity on little Hölder space, hence uniformly on compact sets. A small-norm perturbation of identity is invertible and a finite-rank perturbation then has equal kernel dimension and cokernel dimension by finite-dimensional linear algebra.

Write \(Y_0=\operatorname{im}(LP)\), \(d=\dim\ker LP=\operatorname{codim}Y_0\). Choose \(d\) smooth test functionals \(\ell\) on \(\mathcal Y\) that give an isomorphism from \(\ker LP\) onto \(\mathbb R^d\); pairings with smooth Fourier modes separate every nonzero vector. Since \(\operatorname{im}L\) contains \(Y_0\), it is closed and \(\dim(\operatorname{im}L/Y_0)=t\le d\). Choose smooth controls \(u_1,\ldots,u_t\) whose \(L\) images give a basis of that quotient. Use density of smooth functions and finite dimensionality of the quotient. Likewise choose smooth output vectors \(v\) completing the basis modulo \(Y_0\), so \(e=d-t\). In a chart with extra finite control variables, extend \(P\) by zeros in those coordinates.

Define
\[
 \mathcal G_\kappa(f,\beta,c)=
  \big(F(\kappa+Pf+u\beta)-F(0)+vc,\ \ell f\big),
 \quad
 (f,\beta,c)\in\mathcal Y\times\mathbb R^t\times\mathbb R^e .
\]
The differential in the displayed variables at zero for \(\kappa=0\) is an isomorphism onto \(\mathcal Y\times\mathbb R^d\). Take the first component modulo \(Y_0\) to recover \(\beta,c\), then solve for \(f\) with the prescribed \(\ell f\). In particular the restriction \((f,\beta)\mapsto Pf+u\beta\) to \(\ell f=0\) is injective with closed image, mapped by \(L\) isomorphically onto \(\operatorname{im}L\). This proves the complement assertion. The Banach inverse function theorem applied to \(\mathcal G_\kappa=(g,0)\) proves (I1) at the stated Banach regularity.

For the slice \(\kappa=0\) a sufficient radius uses \(K=\|D\mathcal G_0(0)^{-1}\|\), \(M_2\) an upper bound on the second differential of \(\mathcal G_0\) on a ball of radius \(R\) in the displayed variables, taken inside the domain of the estimates and the low-norm ball used below. For example a bound for \(\|F''\|\) times \((\|P\|+\|u\|)^2\) suffices in sum norms. Take \(0<\rho\le R/2\) with \(K M_2\rho\le1/2\). The iteration with the fixed inverse of the derivative at zero is a contraction on the closed radius-\(\rho\) ball for \(\|g\|\le\rho/(2K)\), and gives
\[
 \|(f,\beta,c)\|\le2K\|g\|,\qquad
 \|a\|\le2K(\|P\|+\|u\|)\|g\| .
\]
This radius depends on the genuine global inverse, the arc geometry, all cutoffs, and the true rank and Fredholm bounds. It is not uniform along an unestimated family of moving bodies. For \(\kappa\ne0\) one can use the same argument after shrinking the ball to absorb the derivative change and replacing \(g\) by \(g-F(\kappa)+F(0)\).

## 3. Translation conjugacy for the direct block only

For the angular torus of each output let \(T_\tau f(s)=f(s+\tau)\), with the same real \(\tau\) on all circles, also acting on the associated controls and leaving finite variables fixed. These translations are strongly continuous on the little Hölder spaces. We will use that
\[
                 (\tau,a)\longmapsto T_\tau D(T_{-\tau}a)         \tag{I3}
\]
is \(C^\infty\) in the **same** low spaces on a small neighborhood. Translation of a rough function alone does not give this. We give the geometric argument because differentiating the individual translations in (I3) would lose derivatives.

Use the physical charts and direct cutoffs of **sp3-cross.md**. Choose a smooth compactly supported cutoff \(\theta(s,z,y)\) equal to one on a neighborhood of the whole changing support and of the direct observation cutoffs. In the short-chart case this is accomplished by first shrinking both inside the margin. In the full-circle case cut off only in the transverse variables. Define
\[
 \begin{split}
  s'&=s+\tau\theta(s,z,y),\qquad z'=z,\\
  y'&=y\,A(s',z)/A(s,z)
       +\frac{y\zeta_i(z,y)}{A(s,z)}\,
          \gamma_i(s+\tau)
          \left[e^{-(y^2+z^4)D_s^2/(1+A(s,z)^2)}a_i\right](s).
                                                                    \tag{I4}
 \end{split}
\]
Use \(\gamma_i\equiv1\) for a full-circle branch. The support of the shifted \(\gamma_i\) times \(\zeta_i\) remains in the region \(\theta=1\) for small \(\tau\). Extend by the identity. On the old wall \(y=-z^2A(s,z)\), the rescaled first term gives the old graph at \(s'\). The second is precisely the prescribed variation for \(T_{-\tau}a_i\) there, because the heat time on the wall is \(z^4\), and \(s'=s+\tau\) wherever this variation may be active. Conversely no shifted wall change can lie in the cutoff transition region, by the fixed margin. On the direct observation cutoffs \(y=0\) and the map sends \(s\) to \(s+\tau\) at fixed \(z\). If the designated angle varies with \(s\), keeping \(z\) fixed already moves with that angle; the shifted weights in the integral are smooth. The map is a small \(C^1\) perturbation of identity and a diffeomorphism for real small parameters.

In Cartesian coordinates (I4) is a smooth base map depending on \(\tau\) plus a scalar linear heat lift times \(n_i(s',z)\). In particular every \(\tau\)-derivative enjoys (F6)–(F7) for the lift, without any derivative of \(a\). The fixed-domain inverse of **sp3-fold.md** §3 is therefore \(C^\infty\) in \(\tau\) and analytic in \(a\) into \(C^{m+1,\alpha}\); real \(\tau\) suffices. Each mixed derivative enjoys (F8) as well. For clarity, differentiating the equation in parameters gives divergence sources made of differentiated coefficients times gradients of fields with fewer parameter derivatives, and similar mass terms. In the proof of (F8) the order \(m+1\) spatial differentiations of these additional products have scaled norm \(O(d_0^{\alpha-1})\): the case where no spatial derivative hits the coefficient uses (F8) for lower parameter order, in the scaled \(\alpha\)-norm supplied by its proof. This inducts over the number of parameter derivatives. Hence (F9) holds for all mixed derivatives, uniformly for unit control directions of any fixed order. One more uniform derivative bound gives the corresponding strong-norm Taylor remainders by integrating along line segments. Smooth density gives (I3) on the little spaces. The same argument covers fixed finite smooth changes away from all these charts.

Neither the inverse of a rough coordinate change evaluated on a crossing surface nor an off-diagonal shift of the cross term is used in this conjugacy.

## 4. Smoothness by recovering one derivative at a time

Suppose \(g,\kappa\) are smooth, and use the low-space solution \((f,\beta,c)\) of (I1). Put \(u_*=u\beta+\kappa\), smooth and fixed, and \(a=Pf+u_*\). For the actual solution write
\[
                 q=D(a)=F(0)+g-vc-C(a).                          \tag{I5}
\]
In the low space \(D'(a)P\) is Fredholm of index zero, since by (I2) it is \(I+K_D\) plus an operator small in norm for small enough \(\|a\|_{\mathcal X}\). This uses only the fixed low norm. Choose a smooth output complement \(v_*\) and smooth test functionals \(\ell_*\) for its kernel as in §2, now for \(D'(a)P\). The augmented derivative
\[
            (h,d_*)\longmapsto (D'(a)Ph+v_*d_*,\,\ell_* h)
\]
is an isomorphism on the resulting low spaces. This augmentation is only for regularity; it does not change the physical equation or replace the defect \(c\) in (I1).

Consider near \((\tau,\tilde f,d_*)=(0,f,0)\) the equation
\[
 \left(
 T_\tau D(P T_{-\tau}\tilde f+u_*)+v_*d_*,\,\ell_*\tilde f
 \right)
                  =\left(T_\tau q,\ \ell_*T_\tau f\right).        \tag{I6}
\]
Its left side is jointly smooth by (I3), since \(T_\tau PT_{-\tau}\) only shifts the smooth matrix \(B\) and \(T_\tau u_*\) is smooth in \(\tau\). The second datum is smooth by moving the shift to the smooth test functions. If \(q\in h^{b+j}\) for an integer \(j\ge1\), the first datum is \(C^j\) in \(\tau\) in the low space. The implicit function theorem therefore gives a \(C^j\) solution germ in \(\tau\). But \((T_\tau f,0)\) is a continuous solution by (I5), so it is that germ by uniqueness. Its derivatives at zero identify distributionally with the spatial derivatives of \(f\), all in \(h^b\), whence \(f\in h^{b+j}\) and \(a\in h^{r+j}\). The little Hölder assertion also follows by convolving all these derivatives with the same smooth approximate identity.

Start at \(M=m\). If \(a\) belongs to the little Hölder space of order \(M+\alpha\), then (C4) and (I5) give \(q\in h^{b+j}\) for \(j=M-m+1\) because
\[
               2M-2>b+M-m+1\qquad(M\ge m\ge6).
\]
Consequently \(a\) has regularity \(M+1+\alpha\) by (I6). Iteration gives \(C^\infty\) smoothness. In the single case \(C=0\) one may take every \(j\) immediately. This proof never requires the shape to be small in an infinite sequence of high norms. It also explains why transverse compactness at the linearized smooth seed alone would have been insufficient.

The conclusion is conditional on the actual rank, locality, radius and finite-defect tests. It supplies no choice of a body satisfying those tests at prescribed zero observations by itself.


# Chapter sp3-kelvin

# Kelvin pairing of the two contact projections

We apply **sp3-cross.md** and **sp3-inverse.md** to the reflection geometry of the companion author files **../mt-edge-20261221/edge-ray-geometry.md**, **../mt-edge-20261221/edge-ray-reflection.md**, denoting their formulas by (R1)–(R9). In particular the genuine reflection is (R7) including its radial integral. This note treats the spatial operators and all high-order regularity needed for the local inverse. It preserves the scalar integral cancellation (R9).

## 1. Separating the *controls* on the shared platforms

Use \(R=1\) in numerical examples. Denote the physical exterior solution by \(u_a\) and the meridian variables of an exterior point \(X\) by \(U,\tau\), those of its inverse \(Y\) by \(V,\tau\). Thus
\[
                  V=qU,\qquad q=R^2/|X-O|^2<1 .
\]
Take \(s\) to be arclength on the projected boundary \(\partial D\) in \((\rho,t)\), and integrate in the physical azimuth of the target point on that boundary. An active slot is a compactly cut off subarc of a genuine quadratic contact. There are two kinds:

* At a high slot use the exterior point \(X\) itself for the designated sheet, with \((U,\tau)\in\partial D\). Throughout its controlling collar require \(V\) strictly between the horizontal endpoints of the platform.
* At a low slot use the inverse of the target \(Y\), with \((V,\tau)\in\partial D\), as the designated physical sheet \(X\). Require \(U\) strictly between the horizontal endpoints of the platform throughout this collar.

Use disjoint active collars. This may require distinct \(q\) bands for the two kinds, even for slots contributing to different parts of \(\partial D\). There is no restriction on whether \(q_i(s)\) is constant, provided it is smooth and the angular chart is regular. Choose \(z=\phi-\phi_i(s)\) in the designated target's azimuth. The angular derivative of \(q\) at fixed target meridian coordinates must be nonzero in the slots. This holds in (R3), since at an exterior target \(q^{-1}\) is affine in the transverse coordinate along \(O\) with nonzero coefficient; at an interior target \(q=|Y-O|^2/R^2\) is so affine. The azimuthal derivative of that transverse coordinate is nonzero when the other transverse coordinate stays away from zero. The same argument applies after a rotation about \(L\) using the transverse coordinates relative to the rotated center.

In the first numerical example of the geometry note one can use high slots for \(U\ge1\) and low slots for \(V\le1.5\), with \(q_i\in(.49,.51)\). In the second one can use \(U\ge1.55\) and \(V\le1.65\), with \(q_i\in(.39,.41)\). Indeed the high images in the latter case are between \(.39\cdot1.55>.58\) and \(.41\cdot4.8<4.5\), while the low precursors are between \(.56/.41>.58\) and \(1.65/.39<4.5\). The strict margins allow slightly larger open intervals and small collars, so that smooth cutoffs can cover the whole meridian. Distinct bands can be chosen for the two coverings. Formulas (R3)–(R4) give genuine quadratic separation in the physical normal-coordinate charts. For example near a low contact the other cutoff \(E\) is zero and the wall equation is
\[
             C(V)+J(\tau)-1 + ((q-q_i)/\epsilon_i)^2=0 .
\]
The first three terms define the designated sheet with nonzero normal derivative, positive in the direction pointing out of the projected body. The derivative in the \(z\) direction of \(q-q_i\) is nonzero. The implicit function theorem in physical normal length therefore gives \(y=-z^2A_i\) with \(A_i>0\) as required. The high case uses \(E(U)\) in place of \(C(V)\). The same local hypotheses may be imposed on a separately built smooth slot. In particular the controlling arc need not be an entire component of the contact set.

Small real controls (F2) on these disjoint collars preserve the two projected containments. In the designated coordinates the graph stays on the inside of its own sheet by positivity of the perturbed quadratic coefficient. For the other projection the horizontal variable is in the strict interior of the platform range, and \(\tau\) is identical to the designated one. Thus that projection is also allowed. For (R2)–(R5) the strict interior containment of all open image segments persists: the bounds in (R5) use only the two closed projected containments and the strict numerical bounds for \(q\) on the changing collars. The unchanged connecting tubes have their own strict margins. More generally use only slots preserving those containments and the radial transversality in §3.

## 2. The overlapping endpoint term is transverse

Use (R8) for the leading inverse endpoint. On a shared platform of the two sheets the *spatial* surface is the same: it is the level set \(\tau=\pm\tau_0\) in the physical source variables. However the two angular fibers are different. At a high designated contact, on the other angular fiber \(V\) is fixed and
\[
                   \left.\frac{dU}{dq}\right|_V=-V/q^2\ne0.
\]
At a low designated contact, on the other angular fiber \(U\) is fixed and
\[
                   \left.\frac{dV}{dq}\right|_U=U\ne0 .
\]
At contact \(s\) has nonzero derivative with respect to the designated horizontal parameter on its platform, including the join to the rounded part. On the shared platform these are precisely derivatives of the physical collar coordinate \(s\), since there \(y=0\). Along the other angle \(dq/d\phi\ne0\). Consequently the change from that angle to the designated \(s\) variable in (C1) is a local diffeomorphism. This also holds in open neighborhoods of the contacts. The other sheet in the changing collar is the whole platform \(\tau=\pm\tau_0\) since its own horizontal coordinate is strictly interior. At a curved join that sheet is on the outward side of the designated sheet, so its signed normal height \(g\) is nonnegative, even if separation is flat at the join. This verifies all of (C1). The same argument works for a variable \(q_i(s)\); differentiating a locus \(V=q_i(U)U\) along a contact is a different operation.

The secondary endpoint therefore enters \(C\) of (C2) and is \(C^2\) into \(C^{2m-2}\), with (C4) at high levels. At a smooth seed the crossed endpoint derivative actually gains arbitrarily many derivatives. To see this insert (S5) in the secondary observation, after changing its angle to \(s\). Its carrier is \(e^{i\kappa s}\). The amplitudes involve \(Z=\sqrt{|\kappa|}z(s,v)\) and \(T=|\kappa|(g+z^2 A)\) with \(g+z^2 A\ge0\). Derivatives of order \(h\) in \(s,v\) of the exponential-polynomial amplitudes cost \(O(|\kappa|^{h/2})\) on a fixed compact patch after decreasing the decay constant: first derivatives of a smooth nonnegative function are bounded by a constant times its square root, and higher derivatives of that function are bounded. Integrate by parts arbitrarily often in \(s\) against the carrier. This gives faster than any inverse power in each specified output norm, using (S5)'s global remainder at sufficiently high order. This linear observation alone would not prove the nonlinear estimate of **sp3-cross.md**.

For the designated high slot the direct weight is \(\cos\phi\) and \(p_i=1\) in (C3). For the designated low slot use
\[
              w=-q^{-1/2}\cos\phi,\qquad p_i=q .
\]
Indeed the exterior sheet is obtained by inversion of the target, with length factor \(1/q\). A shift of azimuth by \(\phi_i(s)\) does not change the inverse-metric \(ss\) entry before inversion, since \(s\) is still the target arclength coordinate. These formulas use the actual normal derivative on the physical wall and the gap measured in physical length on the exterior sheet. If using \(q\) instead of angle as integration variable the corresponding Jacobian must be included.

In particular there is no need for a large derivative of \(q_i\), or any expansion of a map between one-dimensional contact curves. The scalar relation (R9) for the paired component remains true: an integral can be preserved by an arbitrarily smoothing operator. The claim about regularity allows finite obstructions and does not rule out that or any other scalar cancellation.

## 3. Which parts of the Volterra term can meet a changed collar?

For an interior target \(Y\) with \(\sigma=\log(R/|Y-O|)>0\), set
\[
 X=O+R e^\sigma\omega,\quad
 X_\lambda=O+e^{-\lambda}(X-O),\qquad 0\le\lambda\le\sigma .
\]
The Volterra part of (R7) evaluated at \(Y\) is exactly
\[
   -\int_0^\sigma e^{\sigma-\lambda/2}
           K(\sigma,\sigma-\lambda)\,u_a(X_\lambda)\,d\lambda .    \tag{K1}
\]
All weights here are smooth up to the endpoints on the compact target region, which avoids \(O\). If \(0<\lambda<\sigma\) and \(X_\lambda\) belonged to the closed material, \(Y\) would lie on the *open* inward radial segment from the inverse of \(X_\lambda\) to \(O\). By strict segment containment its projection would belong to \(D\), contradicting the target \(\partial D\). Thus the open path is entirely in the exterior. At its spherical end \(X_\sigma\) the same argument excludes a point in the closure of a nonspherical attachment when its image has the strict segment property up to the attachment. The central sphere itself is unchanged and has zero Dirichlet trace. For the tube geometries in the companion notes the entire attachment region near \(q=1\) has strict margins. At an endpoint \(X\) on an active arc, \(q\) stays below one with a fixed margin, so \(\sigma\) stays strictly positive.

Localize (K1) on the compact target by smooth cutoffs. The only parts that can meet the active sets \(S_i\) are at \(\lambda=0\), by the preceding argument. Away from these parts take the changing supports small, as in **sp3-cross.md** §1. The true solution along the remaining paths has all derivatives locally bounded in the fixed geometry, up to unchanged smooth wall patches, including fixed spherical patches. This follows from local boundary estimates for the pulled-back solution, which agrees with the physical one there, also after differentiation in controls. Where targets move across the central sphere in clear fixed patches the two formulas for the whole continued field fit smoothly by (R7) and local interior regularity across the sphere. One takes the whole field there, without claiming separate smoothness of a term abruptly cut off at \(r=R\). The fixed-patch bounds can also be obtained from this local Helmholtz equation and the uniform sup bound from (K1) and (R8). The contribution of these pieces is \(C^2\) into every fixed finite output norm. It remains to treat small \(\lambda\ge0\) near the active arcs.

The requisite transversality is that \(X_\lambda\) moves toward the outward side of the designated sheet at a positive normal speed. At a low slot consider its inverse \(Y_\lambda=O+e^\lambda(Y-O)\). Formula (R5) gives, at zero,
\[
           \dot V=V-1+q,\qquad
           \dot{|\tau|}= |t(Y)|(1-q)/V^2,                        \tag{K2}
\]
where \(R=1\). The second formula is also valid as a radial derivative when \(t(Y)=0\). On the low cap where \(C'(V)<0\), \(V-1+q<0\) in both numerical ranges. Wherever \(J'\) in the outward \(|\tau|\) variable is positive, \(\dot{|\tau|}>0\). At least one of the defining-function terms thus has strictly positive derivative and the other is nonnegative. Inversion is a smooth diffeomorphism here, giving the required positive physical normal speed. At a high slot seen by a secondary inverse endpoint, the crossing is on the shared platform with \(|\tau|>0\). The second formula of (K2) again gives strict outward speed for the high sheet, because \(\tau\) is unchanged by inversion. All these speed bounds persist in smaller neighborhoods of the compact active sets. For other numerical choices these sign and margin tests suffice; for instance the same low-cap test applies with \(V\le .58,\ q\in(.395,.405)\).

Near a high slot the cross change of variables from the target angle to \(s\) is still regular for small \(\lambda\). In the physical chart the height of \(X_\lambda\) is nonnegative by the preceding speed and the endpoint nonnegativity. The estimates (C5)–(C9) apply uniformly with \(\lambda\) as an extra compact parameter. One can first take the small interval in \(\lambda\) of fixed length below the lower bound for \(\sigma\), then integrate with cutoffs. This part of (K1) therefore obeys the same nonlinear cross bound as the secondary endpoint.

## 4. The designated inverse Volterra term gains a full derivative

Let \(r=m+\alpha,\ b=r+3/2\) as in **sp3-cross.md**. We claim that each localized term in (K1) near a designated low slot is \(C^2\) from the small control ball in \(\mathcal X\) into \(h^{b+1}\), and for real inputs of order \(M+\alpha\), \(M\ge m\), small only at the low level, the value belongs to \(h^{M+\alpha+5/2}\).

In the old physical chart write
\[
 X_\lambda=\mathcal X_i(s_1,z_1,g),\qquad
 s_1=s+O(\lambda),\quad z_1=z+O(\lambda),\quad
 g\asymp\lambda,\qquad d=z^2+\lambda .
\]
These are smooth functions of \(s,z,\lambda\) with fixed bounds, by (K2). Solve \(\eta+H(s_1,z_1,\eta)=g\), with \(H\) the lift in (F5), for the pulled-back normal coordinate. Then \(\eta\asymp g\ge0\) and \(z_1^2+\eta\asymp d\). Use \(V_a= u_a\circ\Psi_a\) here in the original unflattened chart. The physical integrand before its smooth weight is \(V_a(s_1,z_1,\eta)\).

For unit smooth control directions, \(0\le p\le3,\ 0\le j\le m+3\), we show
\[
       \left|\partial_s^j\partial_a^p V_a(s_1,z_1,\eta)\right|
                  \le C(1+d^{m+1+\alpha-j}) .                     \tag{K3}
\]
The notation includes differentiation of the evaluation point. Work first with smooth real controls and set \(a_0=m+1+\alpha\). The uncomposed spatial derivatives of \(H,V_a\) of order \(l\), with up to three control derivatives, are bounded by \(C(1+d^{a_0-l})\) by (F6), (F7), (C5) at \(h=0\) and the fixed chart. In particular the relevant points for (C5) are indeed interior with \(t=\eta+z_1^2 A\asymp d\). For \(H\) and its first control derivative there is the additional value bound \(O(\eta)\) from the factor \(y\) in (F5).

Implicit differentiation first gives \(\partial_a^p\eta=O(d)\) for \(0\le p\le3\), because \(1+H_y\) is uniformly positive and \(H_a=O(\eta)\). For \(j\ge1\) it gives the bound \(C(1+d^{a_0-j})\) for \(\partial_s^j\partial_a^p\eta\). Here is the product count justifying the latter claim and (K3). In the formula for \(\eta\) move its highest derivative times \(H_y\) to the left and induct in total order. A partial derivative of \(H\) with \(h\) differentiations in \(s_1,z_1\) and \(\ell\) in \(y\) costs exponent \((h+\ell-a_0)_+\) in inverse powers of \(d\). Its \(\ell\) differentiated \(\eta\)'s carry \(s\)-orders \(j_i\) with \(h+\sum j_i\le j\). Those with \(j_i=0\) contribute a factor \(d\) each. If \(N\) have \(j_i>0\), the total loss is at most
\[
        (h+N-a_0)_+ +\sum_{j_i>0}(j_i-a_0)_+
                     \le (j-a_0)_+ .
\]
Indeed begin with \(h+N\) and add \(j_i-1\) for each positive \(j_i\). Whenever \(j_i>a_0\), adding \(j_i-1\) increases the positive part by at least \(j_i-a_0\), since the current argument before subtracting \(a_0\) is at least one. This proves the implicit estimate; the same composition count with \(V_a\) in place of \(H\) proves (K3).

Differentiate \(m+2\) times in \(s\) under the integrals in \(z,\lambda\). This costs at most \(C d^{\alpha-1}\) near the endpoint. The measure of \(\{z^2+\lambda\le u,\ \lambda\ge0\}\) is \(4u^{3/2}/3\); its derivative is \(2\sqrt u\). For an \(s\)-difference of length \(t_0\ll1\), use (K3) at order \(m+2\) on \(d\le t_0\) and at order \(m+3\) elsewhere, also allowing smooth weights. The difference is at most
\[
   C\int_0^{t_0} u^{\alpha-1}\sqrt u\,du
     +Ct_0\int_{t_0}^{1} u^{\alpha-2}\sqrt u\,du+O(t_0)
                 \le C' t_0^{\alpha+1/2}.
\]
This is exactly the \(C^{b+1}\) bound. The argument applies to each of the indicated control derivatives. Segment integration and smooth density as in (C8)–(C9) give the claimed \(C^2\) map into little Hölder space. Replacing \(m\) by \(M\) and using the high estimates of **sp3-cross.md** gives the high-level assertion without high-norm smallness.

## 5. Inversion consequence and real controls

Collect only the designated high direct and designated low inverse endpoint integrals in \(D\), with smooth cutoffs covering their active support as in (C2). Use \(C\) for everything else, including (K1). We have proved the properties used in **sp3-inverse.md**, with (C4) for \(C\) replaced by
\[
           C(a)\in h^{M+\alpha+5/2}\quad
             \text{for }a\in h^{M+\alpha}\text{ small at the low level}.
\]
Indeed the stronger \(C^{2M-2}\) cross bound embeds into this space. The only use of (C4) in (I6) was the membership in precisely this space, since \(b+M-m+1=M+\alpha+5/2\). Compactness of the derivative at the low level follows from the extra derivative. All estimates therefore give (I1) for the whole continued first mode, with the rank test (C3) using the two weights of §2 and the finite defect computed for the **whole** derivative.

One may also take fixed smooth real linear combinations of controls belonging to the same designated output circle and use the resulting principal columns, when the corresponding rank test holds. More explicitly, replace \(a\) by \(E(s)a'\) for a fixed smooth matrix \(E\) before applying the heat operators. The conjugation (I3) shifts \(E\) smoothly, and its commutator with \(\Lambda^{-3/2}\) is compact at the required order by (I2). For a mirror-symmetric base with incident plane even in \(x\), the reflected angular partner of a slot has the same genuine pressure by exterior uniqueness, the same metric and gap factors, and the opposite cosine weight. With matching cutoffs an antisymmetric pair of real variations therefore doubles the corresponding single-slot principal column. Full real rank two still requires genuinely different pressure phases. Under a small rigid rotation of the entire configuration about \(L\), pulling back by that rotation gives a smoothly varying plane at infinity and a smoothly shifted cosine weight; geometry and transversality are unchanged. This introduces a smooth finite parameter in these arguments. There is no inference that a particular finite perturbation preserves a zero mode, unless the actual finite-dimensional equations in (I1) have also been solved.

These results assess a conditional local inverse. They do not establish the pressure rank on a proposed physical body, eliminate a full cokernel, or demonstrate an exact nonsymmetric physical solution.


# Chapter sp3-linear

# Full linear expansion and smoothness of every annihilator

This note treats the smooth seed and the whole linear operator for the real and reflected folds of **sp3-kelvin.md**. We use the complete reflected formula, including the radial term (K1). The short-arc hypotheses, paired supports, and transversality are those of that note and **sp3-cross.md**. The conclusions also hold for any finite list of such observation circles when all other interactions are separated or satisfy the same transverse hypotheses. All assertions are at a fixed frequency. The estimates are locally uniform in families with uniform smooth bounds, positive chart and speed margins, and bounded fixed-domain outgoing inverses in the required norms.

## 1. Two choices of boundary amplitudes

On the true fixed smooth body let \(u_b\) be the **outgoing** Helmholtz solution with the sum of the Dirichlet data
\[
      z^2\chi_i(z)\gamma_i(s)\,B_i(s,z)
                   (e^{-z^4 D_s^2}b_i)(s)                        \tag{L1}
\]
on the mutually disjoint active collars, zero elsewhere. The factors \(B_i\) are arbitrary smooth complex functions there. The following choices will be used:

* For real shape controls \(b_i\), use \(B_i=(\nu_0\cdot n_i)\partial_{\nu_0}u_0\) evaluated on the wall, with \(u_0\) the actual total plane-wave solution, as in (S3).
* For an auxiliary independent complex Dirichlet input use \(B_i=1\), \(b_i\) complex. This input need not be a shape derivative.

Let \(\mathcal L b\) be the angular observation of this field including (R8) and (K1) in the interior of the ball. In the first case this is the derivative of the true continued observation. Indeed exterior differentiation gives (L1) by (S3), the central sphere is fixed, and all evaluated paths are exterior up to their indicated boundary contacts. At those contacts the moving graph still fixes the point. The estimates (C8)–(C9) and (K3) justify differentiation under the angular and radial integrals, so no new endpoint density is needed. In the auxiliary case the formula means direct application of the same linear continuation and observation formulas. The auxiliary datum vanishes on the central sphere. The expansion uses only the smooth evaluation paths in the closure of the exterior; it does not require an unrestricted continuation through other walls. The same proof at zero frequency uses the decaying Laplace solution and the zero Volterra kernel. For the fixed-body estimates at zero one can use the exact spherical exterior boundary operator with eigenvalues \(-(\ell+1)/R_{\rm out}\) on harmonics of degree \(\ell\), at an outer radius \(R_{\rm out}\). Its negative boundary form plus the interior gradient energy is coercive for zero physical Dirichlet trace by the Poincaré inequality on the truncated domain. This gives the bounded fixed inverse, followed by the same local Schauder estimates.

Use, provisionally, complex-linear input and one complex-valued scalar output. For each designated input and output circle write \(\kappa=2\pi n/l\) for nonzero Fourier frequency, \(\lambda=|\kappa|,\ \epsilon=\lambda^{-1/2},\ \varsigma=\operatorname{sign}\kappa\). For every integer \(N\ge0\) the designated block of \(\mathcal L\) on a unit Fourier mode is
\[
 e^{i\kappa s}\left\{\sum_{j=0}^N \lambda^{-(3+j)/2}
           c_{j,\varsigma}(s) + E_{\kappa,N}(s)\right\},
 \qquad
 \|E_{\kappa,N}\|_{C^a}\le C_{a,N}\lambda^{-(4+N)/2}              \tag{L2}
\]
for every fixed integer \(a\ge0\). The coefficients are smooth and independent of \(N\) once included. Every separated or purely transverse block, including a block between different circles, has output \(O(\lambda^{-M})\) in every \(C^a\) norm for every fixed \(M\). If several terms feed one block they are added. The frequency-zero term is smooth and of finite rank.

## 2. Endpoint expansion and leading column

Use the WKB construction (S3)–(S5) with \(B\) there replaced by \(\gamma_i B_i\). In every desired finite number of derivatives, the true full solution differs from (S5) by \(O(\lambda^{-M})\) for any prescribed \(M\), by taking the construction to sufficiently high order. This is a compact-patch estimate up to the smooth physical wall. The scaled amplitudes have the form
\[
       V_j(s,Z,T)=e^{-Z^4-p(s)T}
                 P_{j,\varsigma}(s,Z,T),\qquad
       P_0=\gamma_i(s) B_i(s,0) Z^2 ,
\]
with \(P_j\) polynomial in \(Z,T\) and smooth in \(s\), and \(p=\sqrt{g^{ss}}\) for the designated physical sheet. For a designated endpoint, (S6) gives the expansion of that term of (L2) in the target coordinates. In particular
\[
       c_{0,+}=c_{0,-}=
       w(s,0)\gamma_i(s)B_i(s,0)
          \int_{\mathbb R} Z^2 e^{-Z^4-p(s) A_i(s,0)Z^2}\,dZ.    \tag{L3}
\]
Here \(w\) is the smooth angular weight including the endpoint multiplier, \(w=\cos\phi\) on the high physical branch and \(w=-e^\sigma\cos\phi\) on the low branch, with \(\sigma=\log(R/|Y-O|)\). In target arclength and target azimuth coordinates \(p=1\) or \(q\), respectively. Include any additional fixed smooth angular weight or Jacobian in \(w\). There is no \(K\) term of the same order, as shown below.

## 3. The low designated radial integral to all orders

Use \(\ell\ge0\) for the logarithmic radial integration variable called \(\lambda\) in (K1). Near a designated low contact the physical evaluation point \(X_\ell\) of (K1) has old chart coordinates \((s_1,z_1,g)\). Smoothness and the positive outward normal speed give smooth functions \(\beta_a\) such that
\[
   s_1=s+\ell\beta_1(s,z,\ell),\qquad z_1=z+\ell\beta_2(s,z,\ell),
   \qquad g=\ell\beta_3(s,z,\ell),\quad\beta_3\ge c>0 .
\]
The upper integration limit \(\sigma(s,z)\) is uniformly positive there. Localize with smooth cutoffs to small \(z,\ell\) and take \(z=\epsilon Z,\ \ell=\epsilon^2 v,\ v\ge0\). Suppress the arguments \((s,\epsilon Z,\epsilon^2 v)\) of the \(\beta_a\). The carrier divided by \(e^{i\kappa s}\) and the two scaled arguments for (S5) are exactly
\[
 e^{i\varsigma v\beta_1},\qquad
 Z_1=Z+\epsilon v\beta_2,\qquad
 T_1=Z_1^2 A_i(s_1,z_1)+v\beta_3.                               \tag{L4}
\]
In particular \(T_1\ge c'(Z^2+v)\), since \(\epsilon^2v\) is bounded and \(Z^2\le 2Z_1^2+C\epsilon^2v^2\). After removing the original carrier the total scale from the amplitude and the two integrations is
\[
                      \epsilon^2\epsilon\epsilon^2=\epsilon^5 .
\]
Writing \(W\) for all smooth integration factors, including \(-e^{\sigma-\ell/2}K(\sigma,\sigma-\ell)\), the angular weight and local cutoffs, the remaining integral for amplitude number \(j\) is
\[
 \epsilon^j\int_{\mathbb R}\int_0^\infty
 W(s,\epsilon Z,\epsilon^2 v)\,e^{i\varsigma v\beta_1}
                  V_j(s_1,Z_1,T_1)\,dv\,dZ .                    \tag{L5}
\]
The cutoff of (S5) may be included in \(W\). Extend the localized formula by zero off the smooth coordinate support. All prescribed finite numbers of derivatives in \(s,\epsilon\) of the integrand without \(\epsilon^j\) are bounded by \(C(1+|Z|+v)^M e^{-c'(Z^2+v)}\), with constants and a smaller \(c'>0\) depending on the orders. This follows by polynomial differentiation of (L4), the smooth bounded coefficients on the support and the positive lower bound for \(p\). Each cutoff has a margin to the edge of its chart; the derivatives of cutoffs satisfy the same bound. Taylor's formula at \(\epsilon=0\), integrated with that bound, gives a full expansion with \(C^a\) remainders and first overall power \(\epsilon^5\). For the common weight above the first radial contribution to \(c_{2,\varsigma}\), alone, is
\[
          c_0(s)\,
          \frac{K(\sigma(s,0),\sigma(s,0))}
               {p(s)\beta_3(s,0,0)-i\varsigma\beta_1(s,0,0)} .    \tag{L6}
\]
This follows by performing the \(v\)-integral in the leading term. Other endpoint terms of order \(\epsilon^5\) have to be added as well. The true-solution error from (S5) is arbitrarily small in each prescribed derivative norm before the integrations, with enough powers reserved for removing the carrier. This justifies (L2) for the designated radial term at all orders.

## 4. Transverse endpoint and radial terms

At each transverse observation, write \(v_0\) for the other output coordinate and use the designated \(s\) in place of the other integration angle, as in (C1). For a radial term at small \(\ell\) do this **at fixed \(\ell\)**, which is legitimate by the transverse margin in **sp3-kelvin.md** §3. The carrier in (S5) is then exactly \(e^{i\kappa s}\). The arguments of its amplitudes are
\[
   Z_1=\sqrt\lambda\, z(s,v_0,\ell),\qquad
   T_1=\lambda\, t(s,v_0,\ell),\qquad
   t=g+z^2 A_i(s,z)\ge0 .
\]
For an endpoint omit \(\ell\). At fixed \(\ell\), smooth nonnegativity of \(t\) gives \(|\partial_{s,v_0}t|\le C\sqrt t\) on the smaller coordinate rectangles, uniformly in \(\ell\). Hence a first derivative of \(T_1\) costs \(O(\sqrt\lambda\sqrt{T_1})\); a derivative of order \(j\ge2\) costs \(O(\lambda)\), bounded by \(O(\lambda^{j/2})\) for \(\lambda\ge1\). All positive derivatives of \(Z_1\) cost \(O(\sqrt\lambda)\). With the exponential decay in \(Z_1,T_1\), the full amplitude after removal of the carrier thus has derivatives of total order \(j\) in \(s,v_0\) bounded by \(C_j\lambda^{j/2}\). This estimate includes the smooth Jacobian and weights. Integrate by parts \(h\) times in \(s\) against the carrier with compact chart cutoffs. After \(a\) derivatives in \(v_0\) one gets \(O(\lambda^{(a-h)/2})\) uniformly also in the short \(\ell\) interval. Take \(h\) arbitrarily large. The expansion remainder before these manipulations may instead be estimated directly in the original variables by the fixed-domain bound for (S5).

Contributions separated from all active arcs, including the rest of the radial paths, have arbitrarily small amplitude by (S5), since at least one of the coordinate distances \(|z|,t\) is bounded below on its support there. At a fixed spherical transition use both one-sided formulas: they agree smoothly for their combined field by the source-free local continuation on the fixed spherical patch. At any fixed finite order the decay estimates follow from the bounded interval formulas and the high-order physical-field estimates. This completes (L2), with all secondary terms accounted for.

## 5. Operator estimates on the entire Sobolev scale

For a real observation split the scalar complex operator into two real outputs on real inputs and complexify *that* operator for Fourier estimates. Thus at frequency sign \(\varsigma\) the two coefficients coming from \(c_{j,\varsigma}\) are
\[
 \frac{c_{j,\varsigma}+\overline{c_{j,-\varsigma}}}{2},
 \qquad
 \frac{c_{j,\varsigma}-\overline{c_{j,-\varsigma}}}{2i}.
\]
This uses the negative-frequency test for the conjugate operator. By (L3) its principal column is simply the real and imaginary parts of \(c_0\). For complex Dirichlet inputs and a complex output one may use (L2) directly over \(\mathbb C\).

Let \(D_s=-i\partial_s\), \(\Pi_\pm\) the positive and negative Fourier projections, omitting zero. For each designated block, (L2) is the operator expansion
\[
 \mathcal L=\sum_{j=0}^N\sum_{\varsigma=\pm}
      c_{j,\varsigma}(s)\Pi_\varsigma |D_s|^{-(3+j)/2}
                        +R_N,\qquad
 R_N:H^u\longrightarrow H^{u+(4+N)/2}\quad(u\in\mathbb R).       \tag{L7}
\]
Here and below use either the complex or the corresponding real coefficients. To verify the remainder statement, the Fourier matrix entries of \(R_N\) have bounds
\[
       |(R_N)_{mn}|\le C_{a,N}\langle n\rangle^{-(4+N)/2}
                                        \langle m-n\rangle^{-a}
\]
for arbitrary \(a\), by taking Fourier coefficients of \(E_{\kappa,N}\). The zero mode is a smooth finite-rank column. Conjugate the matrix by the two Sobolev weights; the extra ratio \((\langle m\rangle/\langle n\rangle)^{u+(4+N)/2}\) grows at most polynomially in \(\langle m-n\rangle\). Summation of both row and column bounds for sufficiently large \(a\) proves (L7). A separated or purely transverse block has frequency matrix decaying arbitrarily fast in both indices by §4, including for unequal circles. By duality every remainder adjoint gains the same number of derivatives on the whole Sobolev scale. Formula (L7) is an operator expansion to arbitrary order without requiring a symbol-class theorem for nonsmooth domains.

Replacing a designated input \(b\) by a fixed smooth matrix times \(b\) on its circle preserves this expansion with the appropriate compositional coefficients. To see it for the explicit multiplier terms, expand the matrix in Fourier modes \(\ell\) and apply the multiplier at \(n+\ell\). For \(|\ell|\le |n|/2\) Taylor expand the one-sided power about \(n\), gaining \(j\) inverse powers for \(j\) derivatives and multiplying by \(\ell^j\). These sums reconstruct smooth derivatives of the matrix. For \(|\ell|>|n|/2\) its rapidly decreasing Fourier coefficients absorb every fixed number of powers, including after differentiating the residual amplitude in \(s\); the omitted zero mode of the power is harmless. Expanding further than any prescribed truncation gives the same remainder orders for those terms. For the true remainder one may take (L2) to arbitrarily high order first, or use (L7) and smooth multiplication at the required Sobolev levels. The principal matrix is multiplied pointwise by the input matrix. This covers antisymmetric mirror combinations and local smooth real right frames.

## 6. Smoothness of the annihilator in a little Hölder dual

Use \(\Lambda=(1+D_s^2)^{1/2}\) blockwise. Let \(Q\) be the full principal matrix from (L3), after the intended real or complex choices. Assume full row rank at every point of every output block. This is the real two-row condition for physical controls, or the complex one-row condition for independent complex amplitudes. In the auxiliary case any nonzero weighted active column at each point suffices. Set \(B=Q^*(QQ^*)^{-1}\) with the transpose for real matrices, and \(P=B\Lambda^{3/2}\). Smooth input combinations can be included in \(Q\) as above. We have
\[
 \mathcal L=Q\Lambda^{-3/2}+K_2,\qquad
 K_2:H^u\to H^{u+2},\qquad
 \mathcal L P=I+R,\quad R:H^u\to H^{u+1/2}\quad(u\in\mathbb R).
                                                                    \tag{L8}
\]
The first claim follows from \(N=0\) in (L7) and the order \(-7/2\) difference of the two leading multipliers. For the second, the commutator
\(\Lambda^{-3/2} B\Lambda^{3/2}-B\) gains one full derivative. Its \((m,n)\) entry is the corresponding Fourier coefficient of \(B\) at \(m-n\) times \((\langle\kappa_n\rangle/\langle\kappa_m\rangle)^{3/2}-1\). For \(|m-n|\le |n|/2\) this last factor is \(O(|m-n|/\langle n\rangle)\); otherwise it is bounded by a polynomial in \(\langle m-n\rangle\) and the arbitrarily rapid decay of \(B\)'s coefficients gives the extra power of \(\langle n\rangle^{-1}\). Apply the same weighted matrix estimate as in (L7). The contribution \(K_2P\) gains a half derivative. In particular \(R^*:H^u\to H^{u+1/2}\) for all real \(u\), using duality at \(-u-1/2\).

Let \(b>0\) be a nonintegral Hölder exponent and \(\eta\) a continuous linear functional on the output little Hölder space \(h^b\) annihilating \(\mathcal L\) on smooth controls. It suffices that the smooth controls appearing in \(P\) are among the allowed tests. By density its restriction to smooth functions determines it. By the circle Sobolev embedding \(H^t\hookrightarrow h^b\) for \(t>b+1/2\) (use a slightly higher nonintegral Hölder exponent and smooth approximation), this restriction belongs to \(H^{-t}\). Testing on \(Pf\) for smooth \(f\) gives distributionally
\[
                              \eta=-R^*\eta .
\]
Iteration of (L8) puts it in every Sobolev space, hence \(C^\infty\). It represents the original functional by integration with that smooth density, using smooth density in \(h^b\). The same conclusion holds for a continuous real-linear functional in the complex-control case by working over the underlying real spaces, or recovering the associated complex-linear functional by \(\eta_{\mathbb C}(f)=\eta(f)-i\eta(if)\).

There is also a useful augmented version. Suppose finitely many scalar rows \(Jb\) are appended whose restrictions to the designated smooth controls are smooth densities in \(s\). This holds for values and fixed finite jets of the differentiated field at fixed points separated from the changing arcs, including on unchanged smooth wall patches, by (S5) and the arbitrary-power bounds in §4. Finite smooth control columns may also be appended. For an annihilator \((\eta,\zeta)\) of the augmented operator, tests in the original smooth controls give \(\eta=-R^*\eta-(JP)^*\zeta\). The last term is smooth, so the same conclusion holds. No attainment of full row rank or vanishing of the actual finite-dimensional cokernel is inferred from regularity.


# Chapter cost3-ball

# 球反演观测的物理余核如何转给独立复数据

采用 edge-ray-base 第 1 节的长形几何和 edge-ray-reflection 第 1 节的真实 Helmholtz 球反射。不用反演首项代替真实反射。此处只需 \(g\in L^2\) 的接口。若线性算子最初取更弱的分布余核，需要另证正则性或另选目标空间。

## 1. 几何和严格安全区

核心球 \(B=B(O,1)\)，\(O=(0,h,0)\)，\(.5\le h^2\le .54\)，\(h>0\)。轴为 \(t\) 轴，\(M\) 反转 \(x=\rho\cos\phi\)。以下几何量均可绕轴和球心位置一起旋转，轴和实测的 \(x\) 方向保持固定。记
\[
 \delta=1-h^2,\quad U=\delta+\rho^2+t^2,\quad \tau=t/U,\quad
 q=1/|X-O|^2,\quad \mathcal I X=O+q(X-O).
\]
这里 \(q\) 是几何参数。真场记 \(u\)，壁压用完整符号 \(\partial_\nu u\)。长形盘 \(D\) 按 edge-ray-base 取
\[
 \chi((.58-U)/.02)+\chi((U-3.8 L^2)/(.2 L^2))
                 +\chi((|\tau|-.09/L)/(.01/L))<1,\qquad L\gg1 ,
\]
其中 \(\chi(s)=e^{1-1/s}\) 对 \(s>0\)，其余为零。记 \(T=\{X:(U,\tau)\in D\}\)，\(\Sigma=\partial T\)。于是 \(O\in T\)，\(\bar T\) 与轴分离。在球外定义
\[
 \Omega=\{X:|X-O|>1,\ X\in T,\ [O,\mathcal I X]\subset T\}.     \tag{R1}
\]
包含闭径段于开集是严格条件，故 \(\Omega\) 开。

**\(\Omega\) 路径连通。** 先固定 \(U,q\)，把 \(\tau\) 连续降至零。此时 \(y=(U+2h^2-1-1/q)/(2h)\) 固定，\(x^2=U-\delta-\tau^2 U^2-y^2\) 不减。保持原符号，原来在 \(x=0\) 时任选一侧。实点和反演径段均保持严格安全。确实在 \(O+\lambda(\mathcal I X-O)\) 上
\[
     U_\lambda=1+(qU-1-q)\lambda+q\lambda^2,\qquad
     \tau_\lambda=\frac{\lambda q\,t}{U_\lambda},\quad 0\le\lambda\le1 .
\]
所有 \(U_\lambda\) 固定而 \(|\tau_\lambda|\) 不增。

在 \(t=0\) 时，\(0<q<1\)，每一符号的物理坐标存在要求
\[
 l(q)=1+1/q-2h/\sqrt q\ \le U\le\
                 b(q)=1+1/q+2h/\sqrt q .
\]
两端取等号时 \(x=0\)。安全性还要求
\[
 m(q)<U<4L^2,\qquad
 m(q)=\begin{cases}
       .56/q,&q\le .44,\\
       1+1/q-2\sqrt{.44/q},&q>.44 .
       \end{cases}                                             \tag{R2}
\]
上界由 \(U_\lambda\le\max(1,qU)\) 得出。对下界，用 \(V=qU\)。若 \(V\le 1-q\)，二次式最小值为 \(V\)。若 \(1-q<V<1+q\)，为 \(1-(1+q-V)^2/(4q)\)。再往上最小值为 1。各情形合并即 (R2)，它已蕴含实点 \(U>.56\)。

函数 \(l,m\) 在 \(0<q<1\) 连续严格递减，且 \(b>\max(l,m)\)。严格内区的可用 \(q\) 因而成区间。每一符号的严格内区路径连通，可沿上下端点的平均值取连续截面。可用的等号端点也可局部移入。取 \(q=.64\) 时 \(b(q)=2.5625+2.5h<4.4<4L^2\)，且 \(b(q)>m(q)\)，故上端能连接两侧。这证明断言。

## 2. 实体和余下的内流体

取包含核心球的合法材料 \(A\)。每一树状附件的内部在 \(\Omega\)，从球面一个闭根盘接出，外露表面拓扑为一张带边圆盘，其边在球面。不同附件除经核心球相连外互离。假定每张附件表面除根缘及有限条互离的光滑嵌入闭区间外都在 \(\Omega\)。这些区间在盘内部，代表触壁折弧，不能是闭曲线。短胶囊、若干内部小体按树连接、且只在根盘接球的方案满足上述拓扑。若使用整张贯通饼片和闭合触圈，不能直接用本节。

则 \(\Omega\cap G_A\) 路径连通。开盘删去有限条互离、紧含的光滑闭弧后仍路径连通。例如在盘内用互离的窄闭管邻域包住各弧，两端用小半盘封口，可沿这些管邻域的外边绕行。对 \(\Omega\) 内连接两个自由点的路径，先作内部小扰动，使它横截实际光滑壁，交点有限。路径紧含开集，遇到的壁点不在根缘或折弧。每次穿过一件附件的路径段，出入两点可在该件删弧后的外露盘上连接。这段壁路径紧含 \(\Omega\)，沿指向流体的法向稍推即处处自由，再在两端用小半球内路径接回。这样逐段绕行，得到所需路径。

在其中任一远离折弧与根缘的真实壁片可安放 [cost3-annuli.md](cost3-annuli.md) 的控片，正负两侧按需镜像。须在最终校准之前固定该片，并在后续校准中保留。小盒中改图由支撑在 \(\Omega\) 内的环境微分同胚实现，不影响本节连通性。只要求支持控片的局部流体属于上述连通分支。

## 3. 真实读数给出有限能量源

\(s\) 为 \((\rho,t)\) 经线弧长，取球面零迹的真实出射形导 \(V\)，在球外实际流体光滑到壁。支撑在控片上的速度不改变核心球。把 \(V\) 按 edge-ray-reflection 的公式延入球内，记所得壳读数为
\[
 F(V)(s)=\int_0^{2\pi}\cos\phi\,\widetilde V(X(s,\phi))\,d\phi .
\]
这里需要的值直接由下式定义。对 \(X\in\Sigma,\ |X-O|\ge1\)，使用 \(V(X)\)。对 \(X\in\Sigma,\ r=|X-O|<1\)，令 \(\sigma=-\log r,\ \omega=(X-O)/r\)，使用
\[
 \widetilde V(X)=
     -r^{-1}V(\mathcal I X)
     -r^{-1/2}\int_0^\sigma K(\sigma,s') e^{s'/2}
                           V(O+e^{s'}\omega)\,ds'.              \tag{R3}
\]
\(K\) 为该文 (R6) 的光滑核，在这里的紧参数区有界。整个积分必须保留。所有取值点都在闭球外且不在 \(\Omega\)。对于积分内的点 \(Y=O+e^{s'}\omega\)，有 \(X\in[O,\mathcal IY]\)，但 \(X\notin T\)。故它不在严格安全区。这一性质也覆盖反演端点。接触时由流体侧取迹即可。

任给 \(g\in L^2(ds;\mathbb C)\)，把
\[
             \langle g,F(V)\rangle=\langle\mu_g,V\rangle         \tag{R4}
\]
写成球外测度。配对双线性。直接项和反演端点是两张光滑紧曲面部分上的 \(L^2\) 面密度，因 \(\rho\) 离零且 \(\Sigma\) 与 \(O\) 分离。对积分项换元 \(a=\sigma-s'\)。固定 \(a\) 时映射
\[
                    X\mapsto O+e^{-a}\mathcal I_0(X),\qquad
                    \mathcal I_0(X)=\frac{X-O}{|X-O|^2}
\]
是原壳到像壳的光滑微分同胚，仅把源限制到 \(\sigma\ge a\) 的子集。所有系数、面积变换及其逆在 \(0\le a\le\max_\Sigma|\log r|\) 一致有界。因而积分项是此有限参数区间上一族 \(L^2\) 面密度的积分。由光滑曲面的迹不等式及各光滑变换的一致界，
\[
 |\langle\mu_g,f\rangle|\le C\|g\|_{L^2}\|f\|_{H^1(\mathbb R^3)}. \tag{R5}
\]
它亦为有限测度，不给有限条光滑弧正质量。绝不能将径向积分按固定 \(s'\) 粗略当成非退化球面投影。

\(\mu_g\) 支撑紧且避开 \(\Omega\)，因每个参数所给的点集都满足前述非严格接触或越界条件。与球面相交部分也无质量。确实直接项及反演端点在 \(\Sigma\cap\partial B\) 上每个 \(s\) 只有有限个角度，因 \(h,\rho\ne0\)。积分项只有 \(s'=0\) 落在球面。支撑可以碰球面，不要求正距离。

令 \(Z_A,Z_B\) 分别在两自身外域以 \(\mu_g\) 为右端的真实出射零 Dirichlet 解。其局部 \(H^1\) 正则性和齐次壁迹由 (R5) 及有界截断球上的出射 Dirichlet 逆得到，测试函数在实体内补零。支撑碰壁不造成额外边界值。对远离壳与反演支撑的控片，转置公式与 [cost3-cokernel.md](cost3-cokernel.md) 第 2 节相同，可直接用分离支撑的 Green 核配对。具体地，\(u\) 为真实总场，\(p=e^{ikd\cdot X}\)，\(d\) 在原镜面中，\(V_\xi\) 为实法速 \(\xi\) 的出射形导，迹为 \(-\xi\partial_\nu u\)。则
\[
 \Re\langle g,F(V_\xi)\rangle
      =\Re\int_{\partial A}\xi(\partial_\nu u)(\partial_\nu Z_A)\,dS . \tag{R6}
\]
右边只在控片使用真实法导，不在接触折线上取点值。

## 4. 物理控片消去余核中的真实压力读数

先在对称基线 \(A=MA\)，\(O\in\{x=0\}\) 进行。令
\[
 P_\pm=(0,0,\pm\sqrt\delta),\qquad
 Q_\pm(V)=\partial_{\nu_A}V(P_\pm).
\]
这两处为未改动的球面开片，\(\nu_A=P_\pm-O\)。固定控片的真实形导同时给出实际两端压力的导数。

若 \(g\in L^2,\ \beta_\pm\in\mathbb C\) 满足
\[
 \Re\left[\langle g,F(V_\xi)\rangle+
                          \sum_\pm\beta_\pm Q_\pm(V_\xi)\right]=0   \tag{R7}
\]
对全部允许实速度成立，令 \(Z_\beta\) 是点压项的 Dirichlet 伴随，即在内部用
\(\sum_\pm\beta_\pm\partial_{\nu(P_\pm),Y}G_A(X,P_\pm)\) 表示。这里 \(G_A\) 是 \((\Delta+k^2)G_A=\delta\) 符号的出射零迹 Green 核。\(Z_\beta\) 在开流体齐次出射，在控片附近光滑到界、零迹。不需要它在压力点本身具有有限能量。由 (R6) 和小凹坑引理，在连通的 \(\Omega\cap G_A\) 得
\[
                  Z_A+Z_\beta=i c\,\bar u,\qquad c\in\mathbb R. \tag{R8}
\]
球反射与 \(M\) 交换，\(\mu_g\) 关于 \(M\) 奇，两个压力点及各自法向均由 \(M\) 保持。故 \(Z_A\) 奇，\(Z_\beta,u\) 偶。该分支关于 \(M\) 自返，分开 (R8) 的奇偶部可得
\[
              Z_A=0,\qquad Z_\beta=i c\,\bar u
                         \quad\text{在 }\Omega\cap G_A .         \tag{R9}
\]
第二式两边都在连通 \(G_A\) 内齐次，故传播到无穷远。出射衰减与单位入射给 \(c=0\)。再由 \(Z_\beta=0\) 得两 \(\beta\) 全零。为核对最后一步，取任一端点附近的零迹试函数 \(v\)，支撑在该小邻域内，指定其壁法导并使 \((\Delta+k^2)v\) 到壁平坦。按 cost3-cokernel 第 3 节的法距递推与缩小截断构造即可。将平坦右端由离壁支撑光滑右端在各阶范数逼近，它们被点压伴随消掉。到界正则性使极限给 \(\sum\beta_\pm Q_\pm(v)=0\)，而该点的法导任意。

**不使用对称性时的壳项。** 若只考虑 (R7) 的壳项，允许把球和附件绕轴转出原镜。仍可由 (R8) 在真实内流体迫 \(c=0\)。下面给出一个对长形盘有效的直接出口。取 \(t=0,\ U=H=4L^2\)，横向位置近于垂直 \(O\) 的方向。在精确垂直处
\[
             q=1/(H+2h^2-1),\qquad qH=H/(H+2h^2-1).
\]
反演整径段在 \(T\) 内有正余量。确实 \(U_\lambda\le1\)，且 \(U_\lambda\ge\min(qH,1-q)\)，当 \(L\) 充分大时下界大于 .8，\(\tau_\lambda=0\)。因而可选附近一处未被附件占据的自由出口 \(X_0\) 和小开片。长版实高折在 \(y/\rho\) 靠 \(-.6\) 处，低像折不在这个实高端，旋转后相对 \(O\) 的角间隔不变。也可直接把“有一处这样的自由开片”列作本段前件。

该片附近的 \(\mu_g\) 只有直接壳源，因为反演整径段严格在 \(T\) 内。令 \(\mathcal J=\partial_\phi\) 为绕轴的旋转向量场。直接源在局部被 \(\mathcal J^2+1\) 消去，此算子和 Helmholtz 交换。于是
\[
              (\mathcal J^2+1)(Z_A-i c\,\bar u)
\]
跨片分布齐次，且在内侧因 (R8) 为零。沿 \(X_s=O+s(X_0-O),\ s>1\)，\(t=0\)，\(U(X_s)>H\) 因离轴半径已大于 \(h\) 且向外严格增加。反演整径段嵌在原严格线段内，故沿途既无材料也无测度支撑。沿此路径延拓至所有足够远点，最后在远处轴线上取值。轴上 \(\mathcal J\) 的向量场值为零，\(\mathcal J^2 f=\mathcal J(\mathcal J f)\) 同样为零，故 \(Z_A=i c\,\bar u\) 在远处轴线上成立。前者出射衰减，后者模趋于 \(|c|\)，故 \(c=0\)。这个附加结论只涉及纯壳项，转出镜面后的联合读数另见第 6 节。

## 5. 转给虚拟球外源和独立复边界数据

由上节已经得到 \(Z_A=0\) 在 \(\Omega\cap G_A\)。在真实球外 \(G_B\) 令
\[
                        W=Z_B-Z_A^0,
\]
其中 \(Z_A^0\) 在 \(A\setminus\bar B\) 内补零。两者在 \(G_B\) 局部至球面 \(H^1\)，且球面零迹，故 \(W\) 也如此。在 \(G_A\)，它因右端相同而齐次。在 \(\Omega\)，因 \(Z_A^0=0\) 以及 \(\mu_g\) 支撑避开 \(\Omega\)，亦齐次。余下仅有球外有限条接触弧。它们的 \(H^1\) 容量为零。具体地，对每条弧在距离 \(\epsilon^2\) 以内取截断一，至距离 \(\epsilon\) 按对数减至零。半径 \(r\) 管的体积为 \(O(r^2)\)，故按二进环带估计，平方梯度积分 \(O(1/|\log\epsilon|)\)，平方范数趋零。取有限并可用最大值并光滑化。这使任一球外紧支光滑测试函数可由避开所有弧的测试函数在 \(H^1\) 中逼近。因 \(W\in H^1_{\rm loc}\)，它在整个 \(G_B\) 齐次。球外零壁出射唯一性给
\[
               W=0,\qquad Z_B=0\quad\text{在 }\Omega .          \tag{R10}
\]
该步骤不预设接触线两侧任意拼接后的解仍齐次，正是 (R5) 和容量保证了这一点。

于是对任意 \(f\in C^\infty_c(\Omega;\mathbb C)\)，若 \(R_B f\) 为真实球外零迹出射解，则
\[
             \langle g,F(R_B f)\rangle=\langle Z_B,f\rangle=0.   \tag{R11}
\]
对所有 \(Y\in\Omega\) 的球外 Green 核读数也成立，由支撑分离以及 (R10)。此时为**复数**零，已无需实法速或压力乘子。

更一般地，允许另一批虚拟触体以同一球为核心，附体内部及其非接触墙均在 \(\Omega\)，除球面外的接触集仍是有限光滑弧。也可使用与球分离的独立小体。它们须有光滑外壁、连通外域。在其外部取任意出射解，核心球可见面上为零，附件面上给独立复光滑 Dirichlet 数据。先令数据支撑紧含于 \(\Omega\) 内的附件面。对这些数据的外域解 \(V\)，取一个支撑于 \(\Omega\) 内的光滑延拓 \(v\) 实现同一边界数据。则
\[
             V=v+R_{\rm aux}(-(\Delta+k^2)v).
\]
\(Z_B\) 在此辅助外域的限制就是 \(R_{\rm aux}\mu_g\)。它满足同一方程，且在新壁上有零迹，因为 (R10) 使其在所有附件非接触壁附近为零，接触弧的面积为零，核心球本身零迹。出射唯一性给所述识别。因此 \(v\) 与 \(\mu_g\) 支撑分离，补偿项和 \(Z_B\) 在 \(\Omega\) 内配对为零，得到
\[
                         \langle g,F(V)\rangle=0.               \tag{R12}
\]

若数据触及接触弧，先在这些弧的缩小邻域及根缘截去，再令邻域缩至零。各 Dirichlet 数据在壁上统一有界，除零面积集合外逐点收敛。固定光滑外域的 Dirichlet 解在固定紧集上按数据的统一范数有界。例如用声软组合双层、单层表示，边界算子在连续函数空间中为非零恒等倍加紧算子，通常非零虚耦合的唯一性给有界逆。光滑壁的势在紧集上至界统一有界，由双层核在局部切图中的法向距离项和曲率二次余项分别积分得到。每个严格外点的解值可用该点 Dirichlet Green 核的光滑法导表示，故逐点收敛。测度 \(\mu_g\) 不给球面和接触弧质量，其他取值点都是严格外点，支配收敛即得完整 (R12)。对折上原已为零的控制，只要截断在统一范数内趋于原值，用有界性即可。

特别地，同一件 \(A\) 上的复 Dirichlet 数据直接取 \(R_{\rm aux}=R_A\)，只需 (R9) 无需 (R10)。若虚拟求逆另用自由球源或不同实体，则应保留上述容量论证。

## 6. 两端复压力的复位和转出原镜

下面说明恰好需要虚拟余核的哪一条结论。设 \(f\) 是光滑壳读数，在 \(T\) 外取边值 \(f(s)\cos\phi\) 的出射解 \(W_f\)。定义两个复泛函
\[
        D_\pm f=\pi^{-1}\partial_x W_f(P_\pm).
\]
球面交点 \(P_\pm\) 与 \(\bar T\) 分离，这两个泛函均由光滑密度表示。它们复线性独立。为此取 \(Y\in T\) 发出的自由出射基本解，对其取完整余弦第一角模的壳值。轴线处一阶导数由这一投影完全读取，因对任意轴上光滑 \(v\) 有
\[
          \int_0^{2\pi}\cos\phi\,v(\rho,\phi,t)\,d\phi
                    =\pi\rho\,\partial_x v(0,0,t)+O(\rho^2).
\]
于是 \(D_\pm\) 取值即为两点对该自由基本解的 \(x\) 导数。若线性相关，则作为 \(Y\) 的函数，两支不同位置的点偶极在开集 \(T\) 中相消，解析延拓至两点以外并检查各自孤立奇性即得矛盾。

对真实总场 \(u\)，edge-ray-reflection 第 1–2 节给出 \(W_{F(u)}\) 在 \(\bar T\) 外就是续场的余弦一阶角模乘 \(\cos\phi\)，采用未除以 \(\pi\) 的第 3 节积分。球面点附近是真正球面零迹的解析续场。入射方向保持在镜面内使其第一余弦项为零。设旋转后的球心仍写为 \(O\)，其 \(x\) 坐标为 \(O_x\)，绕轴旋转保持 \(h\) 不变。因真实梯度在球壁沿外法向，必有
\[
      D_\pm F(u)=\partial_x u(P_\pm)=-O_x Q_\pm(u).              \tag{R13}
\]
相同关系适用于球面固定、形导数据支撑在安全区内的形导。对称基线 \(O_x=0\) 时两项只约束 \(F\)，一旦转出原镜则方程同时读到两个真实复压力。

设另行证明，虚拟响应的全部连续复余核由 \(D_+,D_-\) 张成，并且实际线性响应的连续余核都具有本稿所需的 \(L^2\) 表示。则 (R7)–(R12) 说明对称基线的联合观测 \((F,Q_+,Q_-)\) 的实余核只有 \(D_+,D_-\) 的实虚部。此处要对比虚拟定理实际用的响应，即 (R11) 的球外源或 (R12) 的复边界数据。若还使用了哪些未能按此表示的外加观测，需分别核验。对触壁控制同样须保持真实续场条件，才能微分 (R13)。

选固定光滑 \(b_\pm\) 使 \(D_i b_j=\delta_{ij}\)，置
\[
                 \Pi f=f-b_+D_+ f-b_-D_- f .
\]
在任何上述保球的角度，联合方程
\[
                 \Pi F(u)=0,\qquad Q_+(u)=Q_-(u)=0             \tag{R14}
\]
由 (R13) 自动恢复 \(F(u)=0\)。当 \(O_x\ne0\) 时反向也成立。在对称基线预校准两个压力后，(R14) 对应目标为固定空间 \(\ker(D_+,D_-)\times\mathbb C^2\)。若触壁线性响应在该空间中有闭且有限余维的像，且余核满足上述正则性，则可用 [cost3-controls.md](cost3-controls.md) 第 3 节的有限商方法，加入有限个坑区自由实法速补齐。若原触壁算子在值域上有有界右逆，同节还给出联合有界右逆。此时联合算子若随角度在所用算子范数连续变化，足够小的转动仍有右逆，因为与原右逆的复合是恒等加小范数算子。

这些是余核与两个压力复位的接口。它们不自动给出虚拟余核的维数上界、实际分布余核的正则性、预校准或非线性求逆。


# Chapter axis-frequency

# From the static Kelvin calculation to a true positive frequency

This section provides the finite-dimensional part of the crossed-axis argument. All auxiliary fields and arbitrary data in it are **tests of a linear range**. Only real shape changes and the original fixed plane will be used for the actual nonlinear solution.

## 1. A range independent of the fine arms

Use the symmetric position of the unit sphere $S$ about $O=(0,h,0)$ in the orthonormal coordinates $(x,y,t)$ of the line $L$. Write $\rho^2=x^2+y^2$, $x=\rho\cos\phi$, $\delta=1-h^2>0$, $U=\delta+\rho^2+t^2$, $\tau=t/U$, with projected disk $D$ in $(U,\tau)$ and open solid torus $T$ as in the geometry construction. Use the *long* disk when the physical apparatus is present. Here $U$ denotes a coordinate. Write $P_\pm=(0,0,\pm\sqrt\delta)$, and denote spherical inversion by $X\mapsto X'$. A source position $Y$ lies in $\Omega$ if it is strictly outside the closed core ball, $Y\in T$ and the entire closed segment from $O$ to $Y'$ is in $T$. This open set contains the added material outside the core in its interior, and its closure contains the attached boundary there. We use that it has a nonempty open part where $x\ne0$.

For real $K\ge0$ let $G^S_K(X,Y)$ be the outgoing exterior Dirichlet Green function of the ball for $\Delta+K^2$, with negative unit point source, and decaying normalization at zero. At $Y\in\Omega$ continue in $X$ through $S$ by (R6)–(R8). Define $b_K(Y)$ to be the first cosine trace of this continuation on $\partial T$,
$$
           b_K(Y)(s)=\int_0^{2\pi} \cos\phi\,
                       \widetilde G^S_K(X(s,\phi),Y)\,d\phi ,
$$
where $s$ is arclength on the meridian in the ordinary $(\rho,t)$ coordinates. It is a smooth element of $\mathcal Y=h^{m+\alpha+3/2}(\partial D;\mathbb C)$, $m\ge6$ integral, $0<\alpha<1/2$. It depends real analytically on $K$, as justified below. The sources in the continuation are strictly inside $T$ by definition of $\Omega$. On a neighborhood of the observation surface the field solves the ordinary homogeneous equation even through the sphere.

For $f\in\mathcal Y$ take the outgoing solution outside $\bar T$ with boundary value $\cos\phi\, f(s)/\pi$, using decay at $K=0$. Let $\mathcal L_K f$ be the pair of $x$ derivatives of this solution at $P_+,P_-$. The linear map is bounded, onto $\mathbb C^2$. To see independence, test on first cosine traces of the outgoing **free** kernel with pole in $T$. The projected solution has at axis points the same $x$ derivative as the unprojected solution, by the Taylor formula for the first mode. A relation would give a linear combination of two distinct dipole kernels vanishing on an open set of pole positions. Continuation off the two poles and the nonzero leading singularity at each pole force zero coefficients. For all $Y\in\Omega$,
$$
                     \mathcal L_K b_K(Y)=0.                     \tag{A1}
$$
Indeed the projected continuation is the indicated exterior solution and the two $x$ directions are tangent to the sphere. Exactly the same constraint holds for a continued physical first cosine trace in the symmetric **sphere position**, whether or not the apparatus is symmetric, provided the sources are confined to $\bar T$ after continuation and the two sphere tips are kept. For the total field the incident wave has zero first cosine projection.

We prove, for all $K$ near one outside a discrete exceptional set, that every *smooth density* $g(s)$ such that
$$
               \langle g,b_K(Y)\rangle=0\quad(Y\in\Omega)        \tag{A2}
$$
annihilates **precisely as a consequence of (A1)**, namely it belongs to the span of the two continuous rows of $\mathcal L_K$. Pairings in this section are complex bilinear. A smooth density suffices by the linear regularity result on the true physical shape derivative. The assertion is uniform over all symmetric receivers with these fixed $S,D$, even if the fine geometry is adjusted when $K$ changes.

## 2. The zero-frequency calculation, including arbitrary distributions

At $K=0$ let $\Psi$ be the free Newtonian potential of the surface distribution
$$
   v\longmapsto \left\langle g,\int\cos\phi\,v(X(s,\phi))\,d\phi\right\rangle .
$$
We allow any $g$ in the complex dual of $\mathcal Y$, hence a distribution of finite order by restriction to smooth functions. Since $T$ is connected, off the axis, and by rotational projection, in $T$ we have $\Psi(X)=x\,H(U,\tau)$ with analytic $H$ on $D$. At zero frequency the continued sphere Green function is exactly
$$
              \Phi_0(X-Y)-\sqrt q\,\Phi_0(X-Y'),\qquad
          q=|Y-O|^{-2},\quad \Phi_0(Z)=(4\pi|Z|)^{-1}.
$$
It vanishes on the sphere by the distance formula there, has the prescribed exterior pole and decay, and is the continuation by ordinary harmonic uniqueness across the sphere or (R6). Thus (A2) on an open chart with $x\ne0$ means
$$
                  H(U,\tau)=q^{3/2} H(qU,\tau).                 \tag{A3}
$$
Here $x'=qx$ and $(U,\tau,q)$ are independent local coordinates: $t=\tau U$, $y=(U+2h^2-1-1/q)/(2h)$ and nonzero $x$ is recovered with a fixed sign. Differentiating in $q$ and continuing analytically in $D$ gives
$(U\partial_U+3/2)H=0$. Locally $H=U^{-3/2}c(\tau)$. Since $\Psi$ is harmonic,
$$
         (\partial_{\rho\rho}+3\rho^{-1}\partial_\rho+
                                      \partial_{tt})H=0
$$
in ordinary variables. On any small slice of constant $U$ this gives a linear second-order ODE for $c$, with highest coefficient $U^{-3/2}|\nabla_{(\rho,t)}\tau|^2>0$ because $(\rho,t)\mapsto(U,\tau)$ is nonsingular there. Values of $c,c'$ at one point determine $H$ on a rectangle, hence everywhere in $D$. This bounds the dimension by two provided the map $g\mapsto H$ is injective.

If $\Psi=0$ in $T$, take any smooth trace on $\partial T$ and its decaying harmonic exterior extension, extended smoothly into $T$ with all boundary jets matching. The extension exists by ordinary smooth extension in a normal collar. Its Laplacian is supported in $\bar T$ and flat at the boundary. Pairing with $\Psi$ gives zero by cutting that Laplacian off from the boundary and passing to the limit in smooth test norms. By the distributional equation this pairing also equals minus the surface source on the given trace, since the commutator with a cutoff at infinity tends to zero (both potentials are $O(r^{-1})$ with gradient $O(r^{-2})$). Traces $\cos\phi\,f(s)/\pi$ give arbitrary smooth $f$. This proves injectivity even for distributions. Smooth functions are dense in the little space. Thus (A1) gives the entire annihilator at $K=0$.

## 3. A fixed analytic family paying the high modes

Choose **one fixed** smooth legal comparison apparatus $A^*$ with the same sphere, long torus, and full finite contact cover. One may take the symmetric base built at frequency one. No change with $K$ is made to this apparatus. We do not impose its physical pressures when defining the following linear tests.

For each designated collar use the **complex** Dirichlet data
$$
             z_0^2\gamma(s)\chi(z_0)
                            (e^{-z_0^4D_s^2}a)(s)
$$
on the actual wall, where $z_0$ is the angular increment of that collar, and prescribe zero elsewhere. Solve the outgoing problem of $A^*$ with these data and no incident field. Continue past the sphere and take the projected trace. These operations are linear. For smooth controls this means continuing the exterior field wherever the observation evaluates it, using (R6)–(R8). One can smoothly extend into the added material before continuing. To verify this prescription, extend only away from the sphere for the nonzero data, which have a fixed positive distance from it. For the zero-trace parts of the solution one can simply use the $H^1$ extension by zero. Thus this produces a field $\widehat V\in H^1_{\rm loc}$ in the exterior of the sphere, with zero trace on the whole sphere, equal to the chosen field outside $A^*$. The first projection on $\partial T$ is independent of the extension: a direct or endpoint evaluation and every intermediate radial evaluation are outside the added open material. An interior intersection on such a segment would put the observed point of $\partial T$ strictly in $T$ by the segment condition. At a boundary contact the common trace is used. For any zero-extension choice above the same holds by continuity, with no jump of values. Formula (R7) is valid distributionally off the center, or one may first work locally off all the possible sources. The sources of the extension and all their spherical images and segments are contained after projection in the closed torus. This proves homogeneous propagation in the complementary open set, including the axis. In particular these projected traces obey (A1), since the original field vanishes on the two exposed sphere patches.

Use the linear expansion and estimates of the contact chapters, with complex amplitude one in place of the velocity-to-data coefficient. The principal row $Q(s)$ is independent of $K$ and nowhere zero. Indeed on at least one active chart the integral in (C3) is positive, the corresponding cosine and the direct or reflected multiplier are nonzero, and we have prescribed the unit amplitude instead of the pressure. The equations are complex linear at this step. Use the smooth fixed column $B=Q^*/|Q|^2$ and the fixed order $3/2$ multiplier of the inverse chapter to give controls $a=B\Lambda^{3/2}f$. Denote the resulting observation by $T_K f$. We have on $\mathcal Y$
$$
                         T_K=I+C_K                         \tag{A4}
$$
with $C_K$ compact. This follows from (S6), the extra order in the Volterra term, and the smooth crossed contributions. Initially the formula holds for smooth $f$, then by bounded extension. In particular the two rows (A1) hold for its full image. We use $T_K$ solely for a Fredholm argument. It has no meaning as a real nonlinear wall control.

Here are analytic dependence details, including at the zero endpoint.

* Truncate at a sphere of radius $R_b$ containing all sets under consideration and use the exact exterior map as in lines-base §3. On degree $l$ its eigenvalue at frequency $K$ is
$$
    d_l(K)=\frac{-(l+1)+i z+z\,P_l'(z)/P_l(z)}{R_b},
                 \qquad z=K R_b,
$$
where $P_l(0)=1$ and $h_l^{(1)}(z)$ is a nonzero constant times $e^{iz}z^{-l-1}P_l(z)$. To check the required uniform analyticity, the outgoing radial recurrence gives
$$
       P_l(z)=\sum_{j=0}^l \frac{(-iz)^j}{j!}
                        \prod_{\nu=0}^{j-1}\frac{2(l-\nu)}{2l-\nu}.
$$
This formula also follows by substitution in the radial equation and equating polynomial coefficients. Each product is at most one and tends to one at fixed $j$, so $P_l\to e^{-iz}$ uniformly with derivatives on compact sets. The finitely many low-degree polynomials are nonzero on the real nonnegative segment by the Wronskian and normalization. Thus a common complex neighborhood of $0\le K\le 2$ has no zeros, and the boundary multipliers divided by $1+l$ are uniformly bounded and holomorphic on smaller neighborhoods. Cauchy estimates give holomorphy in the trace operator norm.
* For any of the fixed exterior problems the truncated form is invertible there after shrinking the neighborhood. On the real segment use the spherical estimate of lines-base §3 with $z=K R_b$, and shift by a large positive mass to obtain coercivity, then compactness, outgoing uniqueness and the Fredholm alternative. At $K=0$ the decaying problem has the same assertion directly from the strictly negative eigenvalues of the exterior map and the Dirichlet energy. Inversion persists analytically by the Neumann series. With smooth boundary data, lift them in a fixed collar and use local regularity up to the wall. This gives locally bounded norms at every fixed order for smooth fixed data. Holomorphy follows first weakly in the energy space, and then in any fixed lower smooth norm by the Cauchy integral formula and these bounds (or local estimates on difference quotients). For an isolated pole subtract the free fundamental solution and treat its smooth boundary data. The radial kernel of (R6) is holomorphic by its locally normally converging series, with the same property for any fixed spatial derivatives on the one-sided triangle by its integral recurrence. This proves the assertions for $b_K(Y)$, also across the sphere by interior estimates in source-free neighborhoods.
* The bounds for (A4) are locally uniform in this complex neighborhood. In the high-frequency spatial construction the leading equation (S4) is unchanged, the recursion is polynomial in the lower-order Helmholtz coefficient, and the residual is estimated using precisely the fixed bounded inverse just proved. The Volterra and cross estimates use the same compact spatial patches and the locally uniform bounds of the kernel. The multiplier bounds therefore hold locally uniformly for (A4). On trigonometric polynomials the output depends holomorphically on $K$ by the preceding smooth-data argument. Density and uniform boundedness give strong holomorphy on the little space. Cauchy estimates on the smaller neighborhood, uniform over the unit ball of inputs, then give holomorphy in operator norm. One can take a connected neighborhood of the real segment throughout.

## 4. The finite augmentation and transfer

At $K=0$, $T_0$ has index zero. Let its nullity be $d_0$; its cokernel has the same dimension. Since both independent rows $\mathcal L_0$ vanish on its image, $d_0\ge2$. The entire family of columns $b_0(Y)$ spans the rest of $\ker\mathcal L_0$ modulo $\operatorname{im}T_0$. Otherwise a functional by finite-dimensional separation on that quotient, composed with projection, violates §2. Choose $d_0-2$ such columns at **fixed** source points and two further smooth columns $w_1,w_2$ completing the quotient. Together they form $V_0$. Choose $d_0$ smooth testing rows $J$ separating $\ker T_0$ (Fourier coordinates suffice). Let $V_K$ use the same points for $b_K$ and the same last two smooth columns. Then
$$
          \mathcal A_K(f,c)=(T_K f+V_K c,\ J f)
       \quad\text{on}\quad\mathcal Y\times\mathbb C^{d_0}
$$
is an analytic identity plus compact family, invertible at zero by the quotient and the kernel tests. It is therefore invertible on the real segment except at isolated points. To recall the short proof, near any parameter choose a fixed finite-rank approximation of the compact part there to within $1/3$ in norm by bounded finite Fourier summation, possible by compactness and strong convergence on the little space. Absorb the analytic small remainder into an invertible factor. The remaining invertibility condition is the nonvanishing of an ordinary analytic determinant on a fixed finite-dimensional space, by the identity for $I+AB$ and $I+BA$. It is either identically zero locally or its zeros are isolated. Overlapping disks from zero rule out the former case by analytic continuation. In particular there are admissible $K$ in every open interval about one.

At such a $K$, any $g$ satisfying (A2) and annihilating $T_K$ lies in a subspace of dimension at most two by the invertibility of $\mathcal A_K$. This subspace is exactly the span of the two independent rows (A1). We verify the only extra assertion required, that a **smooth** $g$ satisfying (A2) always annihilates $T_K$.

Denote by $\mu_g$ the exterior-of-sphere functional pairing $g$ with the continued projection. It is continuous on local $H^1$ of functions zero on $S$ on a sufficiently large fixed compact collar, with a bound by the $H^1$ norm on that bounded region. Indeed the direct and reflected endpoint terms are traces on smooth surface portions with bounded weights. The intermediate terms are integrals of such traces under smooth uniform radial diffeomorphisms. In detail, for $X$ inside the sphere on the observation torus, parameterize the radial integration by $\lambda=\sigma-s_{\log}$, $\sigma=\log(1/|X-O|)$. The evaluated point is $O+e^{-\lambda}(X'-O)$ with $0\le\lambda\le\sigma$. At fixed $\lambda$ the map is a uniform smooth diffeomorphism on this compact target away from the inversion center. The moving restriction only cuts down a surface integral with bounded weights. Use the zero extension across $S$ to apply the trace bound. All weights and the maximum $\sigma$ are bounded for this fixed torus.

Let $Z$ be the zero-Dirichlet outgoing solution in the sphere exterior with this dual source, with sign chosen so that $Z(Y)=\langle g,b_K(Y)\rangle$ in $\Omega$. This follows by the bilinear Green identity, using the negative point-source convention with $(\Delta+K^2)Z=-\mu_g$. The trace bound and the truncated inverse give local $H^1$. The functional vanishes on tests supported in $\Omega$ by the segment definition. The Green identity at interior points can equally be obtained by testing with smooth approximations to a point and using separated supports. Hence $Z=0$ on $\Omega$ by (A2).

For a smooth $f$ use the comparison solution and its extension $\widehat V$ in §3. With $a_K$ the complex **bilinear** truncated form (conjugations dropped from the test, $K^2$ for the mass coefficient), $\mu_g(\widehat V)=a_K(Z,\widehat V)=a_K(\widehat V,Z)$. Symmetry follows by the outgoing exterior Green identity or real spherical harmonics. In the added material strictly outside the sphere, $Z$ is zero, and its restriction to $G_{A^*}$ has zero trace on the full wall. Indeed the added open part lies in $\Omega$; trace agreement holds on the smooth added faces, and the original sphere has zero trace. Thus the last form is the exterior form for the comparison solution against a zero-wall test, and is zero. This argument does not require the data of the comparison solution to vanish at the *other* wall points. By density $g$ annihilates $T_K$. This proves the claimed transfer.

The frequency choice only avoids a discrete set for this linear proof on the one fixed geometry. It makes **no nonresonance assumption on the given physical problem**. In the construction one picks such a model $K$ inside the pressure calibration interval, then rescales the entire finished configuration.


# Chapter axis-close

# Solving the actual crossed-axis equation

## 1. Selection of a single physical base

Use orthonormal coordinates $(x,y,t)$ with positive $t$ direction $e$ and $d$ in the $(y,t)$ plane. The finite plate argument written with a different axial coordinate is invariant under the fixed orthogonal change of coordinates. Take $h^2=1/2$, radius one, $\delta=1-h^2$. Use the long torus and symmetric physical base and the calibration box of edge-ray-base. The numerical examples in edge-ray-geometry are for the geometrical reflection calculation; the contacts used **here** are the long-geometry short capsules of edge-ray-base. In physical normal coordinates on the low slots, the quadratic gap in inverse-target coordinates is still a positive quadratic gap: the inversion is a smooth conformal diffeomorphism, the normal derivative of a defining function is nonzero and the zero locus along the contact arc is unchanged. The implicit function theorem and Taylor division twice in the azimuth give the required $A_i>0$.

The symmetric base maintains both zero complex pressure values and $\Re\partial_S q_{\rm wall}(P_+)>1/2$, with $S=(0,\sqrt\delta,h)$. Indeed initially all of (B2) are calibrated. The rank for the two values allows resetting these four real rows while keeping the last strict inequality for all model frequencies in an open interval about one. All strict rank, coverage and geometry margins persist there; the adjustment moves only clear pieces and keeps the pit controls. Select one $K$ in this interval for which the operator $\mathcal A_K$ of axis-frequency is invertible. Its fixed test apparatus and the actual reset apparatus need not be the same. This is why the independence of the transfer on the fine arms was proved. The whole nonlinear step now has this **one** frequency and the prescribed unit plane $e^{iK d\cdot X}$.

For a small rotation angle $\epsilon$ about the fixed line use the sign sending $O$ to $O_\epsilon=(h\sin\epsilon,h\cos\epsilon,0)$. Rigidly rotate the apparatus with its near-wall real control charts, using the same spatial incident plane after rotation. On the sphere keep the two open patches fixed relative to that rotation. The points $P_\pm$ are fixed in space. Denote the full first cosine trace of the continuation by $F$ (with no division by $\pi$); it is distinct from the FF4 far field $F_A$. Denote the two complex pressure values by $Q=(Q_+,Q_-)$. Let $\Pi$ be the fixed projection onto $\ker\mathcal L_K$ along two smooth columns with $\mathcal L_K$ equal to the standard basis. On all the real shapes in this chart, for actual smooth controls,
$$
                \mathcal L_K F=-h\sin\epsilon\, Q.               \tag{X1}
$$
This is (R13) of cost3-ball. It uses projection in **physical** coordinates, including the change of angular weight after pulling back the rotation. In coordinates rotated back to the reference, the incident plane rotates too. There is no extra incident field. For the projected exterior equation at infinity it is the physical incident plane that has zero first cosine coefficient. In particular
$$
                  \Pi F=0,\qquad Q=0                             \tag{X2}
$$
suffices to give $F=0$ for every such angle.

## 2. Closed range and the absence of any further defect

Use the real Banach spaces of sp3-cross, for instance $m=6$, $\alpha=1/4$. Their exponents are $r=m+\alpha$ and $b_*=r+3/2$. At $\epsilon=0$ the symmetric base has $F=0$ by reflection and $Q=0$ by calibration. The derivative with respect to the folded arcs of the tuple $(F,Q)$ has closed image of finite codimension in $\mathcal Y\times\mathbb C^2$, viewed as a real space. Indeed the direct matrix (C3) has rank two everywhere by the phase separation on the real walls, including the prescribed cutoffs and the nonzero contact weights. The inverse multiplier $P$ in sp3-inverse gives identity plus compact on the first block. Adding the finite point rows and extending $P$ by zero on their input coordinates preserves that assertion in the square composition. The same closedness holds for the sum with any further subspace, since the quotient is finite dimensional.

Every continuous real annihilator for this derivative is represented by a smooth density $g$ on the meridian and complex coefficients $\beta_\pm$, paired by taking the real part, by sp3-linear including the extra rows. In particular it meets the $L^2$ hypothesis in cost3-ball. If it kills also all allowed real normal variations on the small flat annuli, that chapter at the symmetric position shows $\beta_\pm=0$ and (A2) of axis-frequency. The sign convention on the Green function merely changes the overall sign of its columns. By the frequency argument $g$ is a complex combination of the two rows of $\mathcal L_K$. Conversely (X1) differentiated in the controls at zero gives both of those complex annihilations. Hence the exact real image, after adjoining those variations, is
$$
                         \ker\mathcal L_K\times\mathbb C^2 .      \tag{X3}
$$
Here the complex rows stand for both real parts and imaginary parts. No angular harmonics or pressure quadratures have been discarded. Finite-dimensional linear algebra on the quotient selects finitely many actual smooth real annulus speeds giving this same image, with supports a positive distance from the observed sets and the core. The two point rows at fixed angle are ordinary pressure evaluations of the derivative solution since the corresponding patches do not move under these controls.

## 3. Nonlinear solvability and smoothness

Take the map $(\Pi F,Q)$ on the fixed Banach shape variables (including these finite speeds) and the finite angle. By the real pulled-back exterior calculation, sp3-cross and sp3-kelvin it is $C^2$ on a small ball. In applying those estimates the local high and low sheets have the strict secondary horizontal margins of the long construction. The derivative of the radial displacement has the positive normal speed (K2): on the low rounded end $V-1+q<0$ when the left cutoff acts, and wherever the platform cutoff acts the outward derivative in absolute $\tau$ is positive. On the high slot only a secondary inverse platform contact is possible in the continuation term. No other radial paths can touch the changing slots, since their inverse segments are strictly inside except possibly at the endpoint. Contacts with fixed walls off the active charts have fixed local geometry. Across the unchanged spherical regions the reflection is the smooth continuation by the local homogeneous equation and the matching of the first derivatives. Near any point of the rim of attachment both the physical projection and the reflected segments are strictly in the projected disk, by the strict margins at attachment. Thus such rims are away from the observations and their radial paths. Any finite speeds used in the inverse are supported on compact subsets of the strict allowed region, also clear. In pulled-back coordinates the dependence on the angle is through smooth coefficients in the observation and a smooth plane parameter in the forward inverse; this preserves the stated bounds and the translation estimates. Finite pressure evaluation and its angular derivatives take place on unchanged patches in these coordinates. Subtracting the finite smooth columns of the projection is a smooth finite-rank correction in the spatial outputs.

At zero the control derivative has precisely (X3) as its range also for this projected map. Apply the square augmentation in sp3-inverse on the full space $\mathcal Y\times\mathbb C^2$. The additional output complement consists of two complex columns on the first block representing the missing $\mathcal L_K$ directions. The true map $(\Pi F,Q)$ takes values in (X3) identically. Thus in the augmented inverse at zero target the coefficients of the complement vanish, also for $\epsilon\ne0$. In detail use the slice $\kappa=0$ of (I1), with variables $a=P f+u\beta$ (here $u\beta$ denotes the finite span of smooth control columns). In the square preconditioning $P$ acts on the function block and is zero on the two extra coordinates. The kernel rows and complement columns are as in the linear augmentation of (I2), using smooth kernel tests and finite coordinates. Let $K_0$ bound the inverse of the augmented derivative and let $C_0$ bound its differentiated change per unit change of variables and angle, and also the output change per unit angle at the origin. All are finite on some fixed small ball by the estimates. If the radius $r_1$ in these variables and the angle satisfy
$$
 K_0 C_0(r_1+|\epsilon|)\le1/2,\qquad
                  K_0 C_0|\epsilon|\le r_1/2,
$$
inside that ball, the frozen-inverse iteration contracts and stays in the ball. The resulting variables have norm at most $2K_0 C_0|\epsilon|$. This includes the cost of retaining the entire previous output space. In particular the angle can be fixed sufficiently small and **nonzero**.

The solution is smooth in space by (I5)–(I6). More explicitly, in the function equation the finite output projection, kernel corrections and fixed angle contribute only smooth spatial columns or smooth fixed coefficients. At the solution one freezes them. The crossed terms have the regularity (C4), and the designated Volterra term has the one extra order from sp3-kelvin. Thus if the shape has order $M+\alpha$ at $M\ge m$, the needed right side in (I6) belongs to $h^{b_*+M-m+1}$. Translating only the direct part gives order $M+1+\alpha$ as proved there. No inverse with a high-norm smallness condition is used. Smoothness justifies (X1) at the exact solution, so (X2) gives $F=0$. The outgoing projected exterior argument of edge-ray-reflection now yields both entire ray identities. In contrast to an imposed Neumann screen, every nonlinearity here was computed by the full exterior Dirichlet solve.

## 4. Independent physical test and restoration of units

The real controls give small smooth ambient diffeomorphisms of one fixed legal material followed by a rigid rotation. The added pieces of $A$ and of $MA$ outside their respective balls project into $\bar T$, a positive distance from the axis. The balls intersect the line at precisely the common two points and enclose the same segment. At $P_+$ the normal toward the fluid is
$$
          n=(-h\sin\epsilon,-h\cos\epsilon,\sqrt\delta).
$$
At $P_-$ only the last sign changes. Both normals are nonparallel to their own reflections for small nonzero $\epsilon$. This gives locally open wedges of material difference of positive volume, and strict visible exterior cones around the outward axis directions, which connect directly to infinity. The local common fluid is on the exterior side of both smooth spheres and connects to that cone in a small neighborhood (in outward axial coordinates it is above the maximum of two smooth graphs). No continuation through a hidden component is used.

Let $S_*$ be the unit vector in the mirror tangent to the crossing seam at $P_+$, with sign chosen close to $S$. By continuity the actual real pressure derivative $\partial_{S_*}\Re q_{\rm wall}(P_+)$ is strictly positive, say $>1/4$, since the tangent direction and the wall solution through order two vary continuously. The rotated vector in the preparatory calibration need not itself be tangent to the new mirror seam; both vectors converge to $S$. At $P_+$ the full gradient is zero by the two zero conditions and the wall trace. Differentiating $\partial_x u=n_x q_{\rm wall}$ along the true wall gives
$$
      \partial_{S_*} L(P_+)=n_x\,\partial_{S_*}\Re q_{\rm wall}(P_+)\ne0,
          \qquad \partial_e L(P_+)=0.
$$
The second formula follows from the entire outward ray. These directions span the mirror plane, so the reading on every other nonparallel strict visible direction has a nonzero linear coefficient. One-sided differentiation at the wall is legitimate by smooth boundary regularity. For any fixed such direction its sign is consequently constant and nonzero for all sufficiently small positive displacements.

There is a direct full-wall check too. Near $P_+$ the pressure is nonzero at neighboring points of the seam in either of its tangent orientations, by that derivative. At each such point the derivative of the true total along an inward-to-$G_A$ tangent of the reflected sphere is nonzero, since the gradients are $q_{\rm wall} n$ and the spheres are transverse. Here the tangent can be chosen with positive dot product with $n$. Hence on nearby exposed reflected wall points in $G_A$ the total is nonzero, including arbitrarily close to $P_+$. Equality of far fields would give equality in the unbounded common exterior by Rellich and continuation, and thus zero on those reflected wall points by boundary continuity. Equivalently it would require $L$ to vanish on the visible patch.

Finally dilate the entire fixed example by $\sigma=K/k$ in the chosen physical frame. The physical solution is the model solution evaluated at $X/\sigma$, with the coefficient-one plane $e^{ikd\cdot X}$, and pressure and its tangential derivative scale by $\sigma^{-1}$ and $\sigma^{-2}$. The outgoing FF4 coefficient is multiplied by $\sigma$ (with argument pulled back by the frame rotation if coordinates change). Now $b=\sigma\sqrt\delta$. This preserves all connectivity, smoothness, visibility, strictness and orientation statements. One can choose a fixed small sampling length after this dilation, freeze the direction $e$, and test arbitrarily far down any disjoint interval schedule on the exposed ray. No extra illumination is involved.


Use AGENTS.md to verify the above proof for the statement.