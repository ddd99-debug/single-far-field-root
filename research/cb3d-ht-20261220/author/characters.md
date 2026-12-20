# Does the full complex far field of one prescribed unit plane determine every legal three-dimensional Dirichlet obstacle?

## Removing the line-divisor and edge-frequency exceptions

### 1. Result and scope

Use the original sound-soft problem with one fixed real frequency $k>0$, unit $d$, coefficient-one plane and full complex FF4. We prove the following exclusion for the common inner carrier approach to the half-turn. It is a continuation of [segments.md](segments.md), [segments-all.md](segments-all.md), [faces.md](faces.md) and [rational.md](rational.md). We use their notation and lemmas, and give the missing arguments for degeneracies.

**Theorem.** No nonrotational legal material $A$ can have a physical column
\[
               F(\omega)=\sum_{a}e^{-ia\cdot\zeta} R_a(\zeta),
                   \qquad \zeta=k\omega,\quad R_a\in\mathbb C(Q_k), \tag{277}
\]
where the centers are finitely many real points whose convex hull is contained in the open material. There is **no exception for poles of the individual terms**, including at real frequencies. The identity is required on the regular part of the real sphere. Hence a column of this form cannot give (T) by the rotation argument in §1 of [faces.md](faces.md). This in particular covers the construction with all these centers in a common interior ball. The convex hull condition cannot be applied to a general unknown representation of a measured column without checking the physical geometry.

A second formulation, directly about sources rather than rational amplitudes, excludes any compact interior family of finitely many planar triangles and segments with polynomial–exponential single and double layer strengths and all fixed spatial derivatives, plus point multipoles. For this statement the **sources themselves** need to be strictly inside the material. There is no need for their convex hull to lie inside. We prove this version first.

### 2. Characteristic longitudinal propagation

Allow $\lambda^2=k^2$ along an edge in [faces.md](faces.md), now also allowing these additional line components. Include both signs $\sigma$ in the two wall equations. Reorient a characteristic edge so $\xi\cdot e=\sigma k$. Reversal only reverses the incidence coefficient. Write
\[
    q=\xi/(\sigma k),\quad t=e\cdot(x-a),\quad X=x-a-te,\quad
    R=|x-a|,\quad v=\xi-\sigma k e,\qquad v\cdot v=0.
\]
Use $l=-i v\cdot X$, $\Lambda=e^l$, $f=i\sigma k(R-t)$, $E=e^f$. Take the scalar endpoint primitive
\[
      Y=-\operatorname{Ei}(f),\qquad
   \frac{d}{df}\operatorname{Ei}(f)=e^f/f,\qquad Y_t=E/R.
\]
The notation denotes a local primitive, consistently chosen on the positive or negative imaginary half-axis in (257). It satisfies (260) with $c=0$ by differentiation. Indeed $f$ is proportional to $R-t$ and
$\nabla(R-t)\cdot\nabla(R-t)=2(R-t)/R$, $\Delta(R-t)=2/R$, $\partial_t(R-t)=-(R-t)/R$. Substitution into the equation for $e^{i\sigma kt}Y$ gives zero. Thus the endpoint one-form whose sum recovers the normalized panel derivative is still
\[
       \mathcal W_e=\Lambda
                 [(\nabla_X Y+i vY)\times e]\cdot dX ,
\]
with exterior derivative the same vertex two-form as in §3 of [faces.md](faces.md).

If $v\ne0$ the null vector in the transverse plane satisfies $v\times e=\mu_e v$ with $\mu_e=\pm i$. Put $s=(q-e)\cdot(x-a)$. Directly,
\[
   \mathcal W_e=-\mu_e\,d(\Lambda Y)
           +\mu_e E_*\left\{\frac{dt}{R}
                      -\frac{R+t}{R}\frac{ds}{s}\right\},
     \qquad E_*=\exp\big(i\sigma k(R-q\cdot(x-a))\big).              \tag{278}
\]
Indeed $\nabla_XY=-EX/(R(R-t))$ and
$X\times e+\mu_e X=\mu_e |X|^2 v/(v\cdot X)$ in the complexified transverse plane, with the squared norm interpreted bilinearly. Use $|X|^2=(R-t)(R+t)$. For $v=0$, the entire $\mathcal W_e$ already equals an algebraic one-form times $E_*=E$. Thus subtracting the indicated exact term when needed leaves a direct vertex term, with **no** intermediate two-dimensional homogeneous block.

All primitives of (257) contributed by (278) in the undemodulated equation have exponential twists proportional to $e^{i\sigma k e\cdot x}$, the same type as the characteristic segment terms themselves. The polar line $s=0$ off the endpoint is just the real supporting line at real points, since the real and imaginary parts of the nonzero transverse null vector are independent.

### 3. When a vertex relation has only characteristic edges

At a fixed $\xi$ let $b$ in (268) be a vector of incidence coefficients summing to zero, on the lines through $a$. A vector supported only on characteristic lines can be nonzero only in the following case. If $q$ is real, $q\cdot e=1$ requires $e=q$, giving just one unoriented line. If $q$ is not real, write $q=q_1+i q_2$ with $q_1\perp q_2$, $|q_1|^2=1+|q_2|^2$. The real unit vectors solving $q\cdot e=1$ are the two intersections of the unit circle in $q_2^\perp$ with $q_1\cdot e=1$. Denote them by $e_1,e_2$. Thus the pure characteristic vector, when present, is a multiple of $(1,-1)$.

The two eigenvalues in (278) are opposite: dot the first equation $v_1\times e_1=\mu_1 v_1$ with $e_2$ and the second with $e_1$, using $v_1\cdot e_2=v_2\cdot e_1=\sigma k(1-e_1\cdot e_2)\ne0$. Put $Q=q\cdot(x-a)$, $s_i=Q-t_i$. In the plane bilinearly orthogonal to $q$ the two independent null vectors $q-e_i$ give
\[
       s_1 s_2=C(R^2-Q^2),\qquad C\ne0 .
\]
This follows by expanding the component of $x-a$ in that plane in the basis of the two null vectors. Consequently
\[
  \sum_{i=1}^2\left(\frac{dt_i}{R}
                   -\frac{R+t_i}{R}\frac{ds_i}{s_i}\right)
      =\frac{2dQ-(R+Q)d\log(R^2-Q^2)}{R}
      =-2d\log(R-Q).
\]
The primitive for $\mathcal W_{e_1}-\mathcal W_{e_2}$ is therefore
\[
  -\mu_1(\Lambda_1Y_1+\Lambda_2Y_2)
             -2\mu_1\,\operatorname{Ei}\big(i\sigma k(R-Q)\big)
                                                 +\mathrm{constant}. \tag{279}
\]
The coefficient of this last primitive is nonzero. All calculations are made on regular open germs. An argument $R-Q$ identically constant on the wall would make $R$ affine, excluded in §4 of [faces.md](faces.md).

### 4. Rank with both kinds of edges at once

We give the modifications to (270) explicitly. Use the same complex zero germ $V$, algebraic base $K$, exponential generators and conventions of [faces.md](faces.md). In the actual assembled expressions split each vertex space into its pure characteristic kernel from §3 and any constant complement. For that complement choose a basis whose restrictions to the noncharacteristic edges are linearly independent. Use (279) for the kernel, and for a complementary vector define its primitive after moving the exact terms of (278) to the scalar list. Its derivative is the sum of the noncharacteristic entries in (268) and an algebraic one-form $\eta_* E_*$ from the remaining characteristic entries. The sum is closed by §3 of [faces.md](faces.md) and (278). In the connection matrix of §5 there insert $\eta_*$ in the $13$ position of $\mathcal A$ and retain only the noncharacteristic middle blocks. Flatness still holds: in the independent spatial variables the primitive so obtained is an analytic solution with that derivative, and differentiation gives the algebraic corner identity after division by $E_*$. Restrict that identity to $V$. The entry in $13$ of $G$ is this corrected primitive. The other two off-diagonal positions of the Maurer–Cartan form have not changed.

Include separately the scalar primitives $\operatorname{Ei}(h)$ of (257), (278) and (279). Choose just one primitive per **distinct argument on the germ**, allowing a constant adjustment in each formula when an argument has been repeated. All arguments are nonconstant by the no-affine-radius property of §4 of [faces.md](faces.md). Let $n_{\rm sc}$ be the number of these distinct arguments. The right-hand side of (270) gains $n_{\rm sc}$ and $n_Z$ now counts only complementary primitives. To verify this, include the scalar connection blocks of §5 of [segments-all.md](segments-all.md). In the quotient by the $13$ positions, these are further first off-diagonal translation spaces with torus action of weight minus that of $h$, and trivial simple-factor action. No such space is isomorphic to a two-dimensional block with nontrivial simple action. Multiple scalar blocks of one weight can be separated as follows. If some scalar direction in that weight is missing in the kernel over the diagonal, take a nonzero linear functional annihilating the available directions. Applying the central element argument of §5.3 there to this quotient would produce
\[
       dZ=\left(\sum_j b_j e^{c_j}/(t+c_j)-Z\right)dt ,
\]
where $h_j=t+c_j$ at the chosen weight and the constant vector $(b_j)$ is nonzero. This follows either from triangular multiplication or directly by combining $dY_j-e^{h_j}dh_j/h_j-Y_j(m\cdot\alpha)$ at this weight $m$. As in (255), the distinct offsets produce a genuine simple pole and contradict the rational trace. Thus these translations are full too. The bracket of a pure row and a pure column continues to give the evaluations of the noncharacteristic entries of the complementary basis vectors. These evaluations span the dual by the choice of complement. This proves the asserted enlarged rank bound.

#### 4.1. Using the real wall equations

On an algebraically independent spatial germ the two equations give two eliminations as soon as a complementary vertex coefficient is nonzero. Thus all remaining net vertex incidence vectors must be purely characteristic. At a vertex of this last kind a nonzero coefficient from (279) gives the same two eliminations among the scalar primitives. Indeed its last argument includes a nonreal $q$ and a specified signed radical, so it cannot agree with a real-direction argument, with one at another center, with one of the opposite sign or with one at a different $q$ for the same sign and center. Constants of integration do not affect this step. Thus every vertex vector is zero as a polynomial identity. Return to the **original undifferentiated panels** after the reduction of §2 of [faces.md](faces.md) and use the freezing and decay argument of §6 there to remove them. This removes all their local constants as well. All polynomial-times-edge terms that remain are covered by the two eliminations in (262) and the final Laurent argument there. The decay used for a putative single amplitude is that of the original compact layers as in §6 of [faces.md](faces.md).

On a germ of coordinate degree two, the rank bound gives full independence beyond the algebraic base, up to the homogeneous determinants. Thus all net vertex vectors again have zero complementary part, now as identities on the wall. For real $\xi$ the pure characteristic subspace is zero, so the frozen-coefficient argument removes these original panels exactly on the patch. For nonreal $\xi$, (278)–(279) leave scalar primitive terms and possible constants multiplied by $e^{i\xi\cdot x}$ with algebraic coefficients. Indeed the only remaining incidence vectors have support on the pair in §3. The linear expansions of the normalized panels into the chosen local primitives have constant coefficient matrices and a constant remainder for each panel, so multiplication by a spatial polynomial does not differentiate a vanishing vertex coefficient. All scalar primitives having a real-direction argument use the same branch on the relevant imaginary half-axis. An argument with nonreal $q$ cannot coincide on the germ with a real-direction one as its real part includes a nonzero real linear form plus a constant. Thus any extra branch constants left by grouping nonreal-direction arguments in (279) still come with a nonreal exponential twist. Such a twist cannot coincide modulo constants with $ikd\cdot x$ on a compact analytic real wall. Independence now removes all primitive and two-entry endpoint terms and leaves no monomial to pay the plane. This proves the impossibility for the combined array.

#### 4.2. Grazing tangential data on a whole face

One remaining issue for independent single and double layer strengths is $\tau\cdot\tau=k^2$ in §2 of [faces.md](faces.md). Use a local analytic coordinate $\theta$ on the smooth complex tangential circle $\tau_0(\theta)^2=k^2$ with $\tau_0(0)=\tau$, and set
\[
               \xi(\theta,s)=\tau_0(\theta)\sqrt{1-s^2/k^2}+s n_F .
\]
Remove the constant phase from $s n_F\cdot y$ on the plane. The even part of the resulting (266) is exactly the normal-kernel integral with the tangential exponential; its odd part divided by $i s$ is the single layer with the same exponential. Both are analytic in $(\theta,s^2)$ and the map from these variables to the tangential frequency has invertible differential at zero: the two directions are the tangent to the circle and a nonzero radial vector. Therefore any polynomial multiplier of the tangential data is obtained by finitely many ordinary $\theta,s$ derivatives at zero of the original analytic formulas. The rotational curl identity in §2 of [faces.md](faces.md) works at every point of the complex frequency sphere including this one. Thus such derivatives still give just undifferentiated panels with polynomial spatial factors, plus the tested edge and point terms. This proves the source version without a grazing exception.

### 5. Restoring all polar divisors in the frequency quadric

Repeat §§2–4 of [rational.md](rational.md) up to the determination of a pole curve. A straight complex line in $Q_k$ is one of the two lines of the section $e\cdot\zeta=k$ for a unique real unit vector $e$. Indeed the complex line direction $v$ is null with real and imaginary parts spanning a real plane. Its bilinear orthogonal complement is spanned by $v$ and a real unit normal to this plane. The equation of the quadric fixes the normal component up to sign, absorbed in $e$. The real vectors defining constant linear forms on this line are exactly the multiples of $e$. Thus the parallel classes of centers are identical for the two lines of this section. The cancellation (274) holds separately on each line at its generic points. A defining function can there be chosen to be $e\cdot\zeta-k$ since the other component is absent. Equations (275) still hold, with the smooth irreducible components as divisors, even where several meet at a real point.

#### 5.1. Nonreal intersections first

Use the cycle construction (275) at nonreal intersections $\xi$. Each incident divisor comes from an edge direction $p$. For a split section the other line does not go through this nonreal $\xi$, and $(\zeta-\xi)\cdot p$ has a simple zero transversely to the first line there. A nonreal $\xi$ cannot be parallel to the real edge since its square is $k^2$. A generic hub therefore gives the same transverse determinants in (276), with all extra edges noncharacteristic. The reflected intersection still gives zero second residues by the same two-circle argument, also after differentiating along $\xi$. This pays every nonreal intersection exactly. There can now be further second residues at the real nodes of split sections, because a single denominator can itself have two components. This is why the order of the construction matters.

#### 5.2. Real intersections

Fix a real intersection $\xi$. There is at most one split section having this real point, namely $H=(\xi/k)\cdot\zeta-k=0$. Include both its lines $D_+,D_-$ in the list, assigning zero where absent. **Merge** their two functionals at each center by addition. This is again a balanced assignment in the graph of (275), now with the same parallel classes for the merged section. Pay all its cycles by directed fans as in (276). The hub is generic and each triangle has at most one characteristic edge. If an original edge direction $p$ is parallel to $\xi$, its triangles have grazing tangential frequency. The formula for the undifferentiated panel still holds and its two noncharacteristic hub edges have nonzero transverse projection.

Here is the residue check at a degenerate vertex of such a triangle. Write $q$ for the other edge at that vertex, not parallel to $\xi$. The divisor of $(\zeta-\xi)\cdot q$ is a smooth conic and its only intersection with the section of $p$ is $\xi$, with two nearby intersections counted together under perturbation. Indeed their intersection in the quadric is the intersection of the affine line in the direction $p\times q$ through $\xi$ with the quadric, and $\xi\cdot(p\times q)=0$. Compute the functional for the **$q$ divisor first**, enclosing both intersections in the outer circle. On that circle the $q$ divisor is smooth and isolated from the entire $p$ section. Both radii may be held fixed under small changes of the wavevector $\xi'$ on the quadric, following the $q$ divisor by the same ordinary residue contour as in §4 of [rational.md](rational.md). The iterated integral depends holomorphically on $\xi'$. At generic nearby $\xi'$ it is the sum of the residues at the two intersections, namely $\pm8\pi i\,g(\xi')+0$ with the appropriate orientation. The same holds at the original parameter and for all its Taylor coefficients. This proves the required functional on the smooth $q$ divisor. Its negative is the merged functional on the two lines by the first equality of (275) applied at this vertex. At the vertex opposite the characteristic edge the two denominators are smooth, also meeting in one double intersection. Apply this same argument with either one first, since on the outer circle it is again isolated. Thus the fan identity holds including all desired jet derivatives. There are no new nonreal residues: the coalesced intersection is at the real point, and the added edges are noncharacteristic.

#### 5.3. The remaining difference on a pair of lines

After this step at all real nodes, the remaining second functionals there have $C_{a,D_+,\xi}=-C_{a,D_-,\xi}$ with sum over centers zero in every parallel class. Pay them on oriented segments parallel to $e=\xi/k$, with frequency $k$ along the segment. In local transverse null coordinates $z_+,z_-$ on the quadric at $\xi$, $H$ equals $z_+z_-$ times an analytic unit by $(e\cdot\zeta-k)(e\cdot\zeta+k)=-z_+z_-$. At a chosen endpoint $a$ we can prescribe
\[
                      e^{-ia\cdot\zeta} P(\zeta)/H^j
\]
with polynomial $P$ by the line integration in §5 of [rational.md](rational.md), for any $j\ge1$, using a different center of the class as reference. The functional on the first component is the coefficient of $z_+^{j-1}z_-^{j-1}$ in $P g$ times a fixed analytic unit, with the unit inside the coefficient extraction. This pays an arbitrary prescribed finite jet functional by taking $j$ sufficiently large and matching the finite rectangular Taylor jet of the polynomial times that unit. This is possible since the null coordinates are restrictions of linear functions and multiplication by a unit is invertible on the truncated ring. The opposite order of residues gives its negative. The other endpoint supplies the negative functional in each class by (274). This creates no second residue elsewhere. Applying this to all but one center per class suffices by the sum condition.

#### 5.4. Global separation by individual plane sections

Now all second residues vanish. At every intersection each normal Laurent coefficient of each $R_a$ along each component, computed in local analytic coordinates, has no pole along that component, by the test-monomial argument of §3 of [rational.md](rational.md). Subtract these local polar terms separately for each component near the intersection. A term with denominator equal to a power of the component equation has no generic pole on any other component. After subtraction there is a holomorphic remainder, since there is no divisor of poles, or by removability of an isolated point in dimension two. For a split section each local term can be put over a power of the **whole** plane equation by multiplying its numerator by a power of the other component equation.

Here are details that ensure polynomial numerators globally, without supposing that a single complex line is principal on the affine quadric. Write the distinct whole plane equations as $h_j$, take exponents $n_j$ at least the maximum pole order on their components and set $D=\prod h_j^{n_j}$. The numerator $D R_a$ is regular on the smooth affine quadric, thus polynomial in the coordinate ring. By the local separation just proved it belongs locally analytically to the ideal generated by $D/h_j^{n_j}$. The common zero set of these generators is finite, contained in the intersections of different whole plane sections. This suffices for global ideal membership in the affine ring. Indeed by the Nullstellensatz the ideal contains a fixed power of the product of the maximal ideals of these finitely many points. Approximate the local analytic coefficients of the ideal expressions at all the points by polynomial jets through this order, simultaneously by the Chinese remainder theorem. Such jets are ordinary Taylor polynomials in two local graph coordinates chosen from the affine coordinates since the quadric is smooth. Equivalently in the local ring modulo any power of the maximal ideal one solves for the third coordinate recursively by its defining equation with nonzero partial derivative. The remaining difference belongs to the product of the required powers of the pairwise comaximal maximal ideals, hence to the ideal. If the zero set is empty the ideal is the unit ideal. Dividing by $D$ gives the desired sum of terms with denominators $h_j^{n_j}$.

Finally handle each whole plane section by the segment argument of §5 of [rational.md](rational.md). For a split section the parallel classes for its two components are identical, so eliminate all but the same one reference center in each class. The term at the reference then has **no pole of any order** on either component by (274). This leaves only regular terms, realized by point multipoles. All supports used are arbitrarily close to the convex hull of the original centers; the fan hubs can be chosen there since each selection excludes only a finite union of proper algebraic conditions, including the degenerate fan case where one only needs nonparallelism with the designated edge and the two hub edges noncharacteristic. For generic fans at real points with no characteristic edge keep the transverse determinant condition of [rational.md](rational.md). The hull has positive clearance in the proposed legal material. Thus the compact interior source theorem already proved applies to the whole reconstruction. This proves (277).

The conclusion covers a family of analytic full data with arbitrary pole cancellations and genuine continuous carriers. It gives no inference that the angular analytic function of a general physical obstacle belongs to such a finite family. The proof does not exclude solutions of (T) with a different column, or with centers for which the required hull is not available.
