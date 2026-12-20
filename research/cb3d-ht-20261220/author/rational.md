# Does the full complex far field of one prescribed unit plane determine every legal three-dimensional Dirichlet obstacle?

## From rational angular amplitudes to an exact finite family of physical panels

### 1. Result

Continue to use the original single real plane of coefficient one, prescribed $k>0$ and unit $d$, full complex FF4 and the smooth connected materials of [faces.md](faces.md). On the complex frequency quadric
\[
           Q_k=\{\zeta\in\mathbb C^3:\ \zeta\cdot\zeta=k^2\}
\]
try the following half-turn construction. Put any finite list of distinct real centers $a$ in a common open ball strictly inside the material, in whatever configuration is desired. Use
\[
           F(\omega)=\sum_{a} e^{-i a\cdot\zeta}R_a(\zeta),
          \qquad \zeta=k\omega,\qquad R_a\in\mathbb C(Q_k).         \tag{272}
\]
The $R_a$ here are rational amplitudes, unrelated to the distances in the companion proofs. Individual terms may have genuine poles. Even if the **whole sum** is entire, the separate amplitudes can be far from polynomial. In particular (272) permits infinite angular expansions even at a single fixed array of centers. It is legitimate to impose the half-turn by adding partners before doing any cancellations, taking the ball centered on the axis in that case.

**Theorem.** Suppose no irreducible pole divisor of an individual $R_a$ in the affine quadric is a straight complex line. Then (272) cannot be the physical column of a nonrotational material with the indicated interior ball, nor produce (T). A sufficient geometric hypothesis in place of an open ball is that all the centers and their convex hull are strictly inside the material. There is no uniform bound on the number of different irreducible pole curves or on their orders. In fact the first part of the proof shows that every such full holomorphic sum on $Q_k$ is the column of a finite system of the tested layers, with support in an arbitrarily small neighborhood of the convex hull. The layers individually need not be legal materials.

The remaining class with line divisors is separated explicitly below. The proof uses algebraic principal parts and the real positions of the centers. It does not impose integrability or positivity on the individual far summands.

### 2. Locating the poles

A true physical column is entire on $Q_k$ by the single layer of its compact smooth conormal. Equality on a real sphere open set free of the poles gives equality on $Q_k$ as meromorphic functions, by holomorphic uniqueness on a maximally totally real chart and connectedness. Thus the sum in (272) has no actual poles. Work along a smooth part of any irreducible pole divisor $D$. In an algebraic local equation $h=0$ with $dh\ne0$, the coefficient of the highest pole in the sum gives a relation between the restrictions of the exponentials with rational function coefficients on $D$.

On an irreducible algebraic curve, exponentials of rational functions distinct modulo constants are linearly independent over the curve field. To see this normalize a shortest relation to have a term one. Differentiate along the curve. Minimality forces every other term $A e^f$ in this normalized relation to have zero derivative, giving $dA/A=-df$. This is impossible for nonconstant $f$, since on the smooth projective normalization a pole of $f$ gives a pole of order at least two in $df$, whereas $dA/A$ has only simple poles. Thus some pair $a\ne b$ satisfies $(a-b)\cdot\zeta=\mathrm{const}$ on $D$. By the no-line condition $D$ must be the full smooth conic
\[
               h_D=e\cdot\zeta-\lambda=0,\qquad
                   e\in S^2\ \text{real},\quad\lambda^2\ne k^2.     \tag{273}
\]
Indeed choose $e$ along $a-b$; a tangent plane of this form cuts the quadric in two lines, while the other sections are irreducible. All pairs whose phases differ by a constant on $D$ are on the same line parallel to $e$ in physical space, since the conic spans its plane.

For each such parallel class $\mathcal C$ of centers, including singleton classes, we have
\[
             \sum_{a\in\mathcal C}e^{-ia\cdot\zeta}R_a(\zeta)
                             \ \text{regular along }D               \tag{274}
\]
in the sense of absence of a polar part in that divisor. Indeed factor a representative exponential in each class; the other exponentials relative to it are constants times $e^{-it h_D}$ with $t$ real. All normal Laurent coefficients of these quotients through any fixed order are algebraic along $D$. Use local coordinates $h_D$ and a generic linear coordinate along the conic, differentiating rational functions by the algebraic implicit equations. If any class retained a pole, the highest remaining order among the classes would contradict the same independence argument. Identity (274) holds as meromorphic principal parts including at intersections with the other pole curves.

### 3. Second residues as a finite flow problem

On $Q_k$ use the nowhere zero algebraic two-form $\Omega$ defined by
\[
               \Omega_\zeta(h_1,h_2)=
                             \det(\zeta,h_1,h_2)/k^2 .
\]
For each intersection point $\xi$ of the pole curves and each $D$ through $\xi$, let $C_{a,D,\xi}$ act on a holomorphic test germ $g$ at $\xi$. Multiply $e^{-ia\cdot\zeta}R_a\Omega$ by $g$, take first the residue across $D$ at a generic point near $\xi$, and then the residue around $\xi$ on $D$. More precisely use the double integral with factor $(2\pi i)^{-2}$, on a product torus in local coordinates $(h_D,t)$ centered at $\xi$, normal circle first and very small relative to the radius of the tangential circle. A sufficiently small tube around this tangential circle encloses no other divisor. The integral is independent of the radii in this range and the coordinate choices: the product represents the boundary circle bundle over a once positively oriented tangential loop in $D$ away from the other curves, with oriented normal circles. The two-form is closed there and the tubes can be deformed into one another. Equivalently take the coefficient of $h_D^{-1}t^{-1}$ by the specified order of Laurent expansion.

Each such functional depends on only a finite Taylor jet of $g$. The normal residue uses finitely many normal derivatives and the resulting meromorphic coefficients have finite tangential poles. We need the following three properties:
\[
  \sum_{D\ni\xi} C_{a,D,\xi}=0,\qquad
              \sum_{a\in\mathcal C} C_{a,D,\xi}=0.                \tag{275}
\]
In addition, **if all these functionals vanish for a fixed $a$, all of its polar parts can be separated into individual conic denominators with polynomial numerators.**

For the first equality choose one tangential coordinate $t$ whose restriction to each of the finitely many curves at $\xi$ has nonzero derivative. Write them as graphs in the second coordinate $s$. At each sufficiently small $|t|=\delta$ they are disjoint. Integrate first over the $s$ circles combined into a single fixed small outer circle, enclosing all the graphs. The result on this outer circle is holomorphic through $t=0$, so its $t$ residue is zero. This proof works for high tangencies and arbitrary pole orders. The second equality is (274).

For the last property, test with $g=e^{ia\cdot\zeta}h_D^{j-1}t^m$ divided by the nonvanishing local form coefficient in $dh_D\wedge dt$. Let $j$ run from one through the pole order and $m\ge0$. This extracts every negative tangential coefficient of every normal polar coefficient of $R_a$. Thus all these coefficients have no tangential poles at the intersection. In particular for a pole of order $j_0$ the restriction of $h_D^{j_0}R_a$ to the conic is a rational function regular everywhere on the affine conic. It is the restriction of a polynomial: in horizontal null coordinates the conic has equation $z_+z_-=k^2-\lambda^2\ne0$, so the regular functions are Laurent polynomials in $z_+$. Subtract a polynomial lift divided by $h_D^{j_0}$. This affects no other polar curve and has zero second residues itself. Iterating removes every pole, leaving a polynomial on $Q_k$. Here we used the elementary regularity property of a smooth affine variety that a rational function with no divisorial poles belongs to its coordinate ring (or apply local unique factorization in regular local rings and global affine regularity).

### 4. Paying the two equalities simultaneously

Fix one $\xi$. Introduce a finite bipartite graph with the centers as one vertex set. The other vertex set consists of the pairs $(D,\mathcal C)$ for the conics through $\xi$ and their parallel classes. Connect each center to its class for each conic. The $C_{a,D,\xi}$ are a balanced assignment by (275), with all edges directed from the centers to the classes, and values in the finite-dimensional dual of a sufficiently high jet space at $\xi$. Such an assignment is a sum of signed cycles with constant vectors of this space as coefficients. Indeed choose a spanning forest, eliminate every nontree edge along its fundamental cycle, then remove the leaves of the forest. Consecutive centers along a cycle differ by a real vector parallel to the intervening conic normal. In physical space these give an oriented closed polygonal path. There is no requirement that it be a simple polygon.

Fill this path by directed triangles to one common auxiliary real point $z$ within the prescribed open neighborhood of the convex hull. The point may be chosen so each triangle is nondegenerate, its real normal has nonzero dot product with $\xi$, and every added edge direction $e$ satisfies $(\xi\cdot e)^2\ne k^2$. For an original edge $p$, $\xi$ cannot be parallel to $p$ by (273), so the determinant condition with the new vector is a nontrivial real polynomial exclusion (using squared modulus). Each new-edge exclusion is also proper since the rank-one quadratic form $(\xi\cdot v)^2$ is not $k^2 v\cdot v$. Avoid the finite union, and take $z$ sufficiently close to the hull that all triangles stay in the neighborhood. Use the oriented Kirchhoff layers (266) with frequency $\xi$, not an additional incident field in the scattering experiment.

For a triangle let $p,q$ be the two vectors based at its vertex $a$, in the order of the outgoing edge and the reverse of the incoming edge in the oriented boundary. Thus $p\times q$ has the triangle normal direction. Its vertex coefficient in the far field of (266) is
\[
   -4\pi i\, e^{-i(\zeta-\xi)\cdot a}
       \frac{\det(\zeta+\xi,p,q)}
           {((\zeta-\xi)\cdot p)((\zeta-\xi)\cdot q)} .             \tag{276}
\]
Indeed use the exact far factor $4\pi i\,n\cdot(\zeta+\xi)$ in the two layers and integrate the exponential over the parameter simplex $s,t\ge0,\ s+t\le1$ with area factor $|p\times q|$. The constant-end term in that integral is $-1/(((\zeta-\xi)\cdot p)((\zeta-\xi)\cdot q))$. The other two terms are precisely the two cyclic changes of vertex.

At $\xi$ the two denominators meet transversely since $\det(\xi,p,q)\ne0$. The wedge of their differentials equals $\det(\zeta,p,q)\Omega$. Thus at the outgoing-edge conic the second residue of (276) on $g$ is $-8\pi i g(\xi)$ and at the other conic it is the opposite. At the second intersection point, reflection of $\xi$ in the linear plane spanned by $p,q$, the determinant in the numerator vanishes and the two conics are still transverse. Both second residues there vanish. At any additional marked point there is at most one of these two poles and hence zero second residue for (276).

Allowing derivatives in the surface frequency $\xi$ **along $Q_k$** pays for every linear functional of a finite jet instead of just evaluation. Indeed for a single triangle its two divisors in (276) move holomorphically and remain transverse near the chosen intersection. The two contour radii for that intersection can be held fixed in the original coordinates for all sufficiently small changes of $\xi$, since exactly the same normal pole is enclosed above the tangential circle and the moving intersection stays inside. The integral then evaluates $-8\pi i g$ at the moving point with the other sign for the incoming edge. Differentiating under the integral supplies the required partial derivatives of $g$ in local coordinates of the moving point. The integral around the reflected intersection remains identically zero. Derivatives create no other second residues, since outside those intersections every individual differentiated term has a pole on at most one smooth divisor. These are exactly polynomial–exponential panel strengths or combinations of undifferentiated panels and edge derivatives by §2 of [faces.md](faces.md). In particular the moving exponentials in (276) do not require moving centers.

Summing with the same jet functional over the fan cancels the additional radial-edge incidences at all vertices by opposite orientations. After dividing by the common factor and choosing the sign, the remaining assignment is the desired signed cycle. Subtract the corresponding full columns from (272). Each subtraction is an entire function on the quadric, represented termwise by rational coefficients and real centers, and alters no second residue other than the prescribed cycle at the specified point. New conics can meet old or other new conics but the computation was per term and no other mixed residue is introduced. This realizes all of (275) exactly in finitely many operations.

### 5. Paying the remaining polar parts

We now have individual, separated conic denominators by §3, with the whole sum still holomorphic. Handle one $D$ and one class in (274) at a time. Choose one point $b$ of the class as reference and write a different member as $a$, $b=a+T e$ with $T\ne0$. For any positive integer $j$, the outgoing segment on this line with oriented integral
\[
     e^{-ia\cdot\zeta}\int_0^T
                        s^{j-1}e^{-i h_D s}\,ds
\]
has at $a$ the rational term $(j-1)!/(i h_D)^j$ times $e^{-ia\cdot\zeta}$. All its other terms occur at $b$, with the appropriate constant phase. This follows by integration by parts; a negative $T$ only changes the interpretation as an oriented integral. Polynomial multipliers in $\zeta$ are arbitrary spatial derivatives of the outgoing kernels with constant coefficients. Hence all polar terms at each $a\ne b$ can be removed. The lone remaining polar part at $b$ must vanish by (274). No other conic develops poles from this step. The remaining polynomial factors at the finitely many centers are realized by point multipoles.

We have reconstructed the **entire** measured function, with all pieces strictly inside the material and all edge modulations noncharacteristic. The theorem of [faces.md](faces.md) applies. The proof uses removability of the full angular sum together with incidence and two-sided derivative conditions on the actual wall through that theorem. It does not estimate how close a merely approximate rational fit can be. A characteristic plane section splits into two complex lines. At the common point of such lines or when a line is incident to another pole divisor, the noncharacteristic frame calculation and the choice of fan in this proof cannot simply be assumed.
