# One real pressure law on a general smooth exposed wall

HM author manuscript. The local analytic estimates are proved in mirror-phase-estimates.md, with the same hypotheses as stated below. The earlier two-conormal criterion (71-HYS18, proof_steps 1830) assumes two independent analytic scalar constraints on the two conormal variables. Here there is only one such scalar law. The degeneracy where the phase gradient is tangent to the wall needs a second argument.

## 1. Statement for the actual scattering experiment

Call a relatively open smooth surface patch **nowhere analytic** if it contains no nonempty open real analytic surface patch. Analyticity of the surface here means existence locally of an analytic graph over an affine plane. An isolated nonanalytic point alone does not meet this open-patch condition.

Let $A$ be any legal sound-soft obstacle for the fixed unit plane $p=e^{ikd\cdot x}$. Let $U$ be its actual total, $q_A=\partial_\nu U$ its actual pressure. Take a connected exterior region $E\subset G_A$ containing the exterior of some large ball and having an open patch $\Gamma\subset\partial A$ on its boundary, with one-sided fluid neighborhoods of that patch in $E$. Suppose $Y$ solves the same Helmholtz equation in $E$, extends as a Helmholtz solution through $\Gamma$, and has
$$
          Y=\lambda p+\text{an outgoing field},\qquad \lambda\in\mathbb R .
$$
Write $[U_1,U_2]=\Im(\overline{U_1}U_2)$ for complex physical scalars. The law in question is
$$
                       [Y,q_A]=0 \quad\text{on }\Gamma.            \tag{P1}
$$

**Theorem.** If $\Gamma$ contains a nonempty nowhere analytic open patch, then (P1) implies $Y=0$ in $E$ and $\lambda=0$. Equivalently, a nontrivial comparison field satisfying this one real law requires the analytic points of the surface to be dense in $\Gamma$.

For the mirror problem let $M$ be the stipulated reflection and $\Gamma$ an exposed face, meaning $\Gamma\subset\partial A\cap G_{MA}\cap\partial E$ for the unbounded common component $E$. At any such point a sufficiently small own-fluid half-neighborhood belongs to $E$ since the other body is absent there. Reflection preserves $E$. With $H$ a smooth real normal velocity on the entire true wall, let $V_H$ be the Eulerian derivative, outgoing with trace $-Hq_A$. Set
$$
                  W=\lambda U+V_H,\qquad Y=W\circ M .
$$
The projected observation (8) on any nonempty visible open plane patch and at any fixed unit phase satisfies
$$
 \boxed{\quad \lambda\mathcal L(A)+\mathcal L'(A)H=0
            \quad\Longrightarrow\quad \lambda=0,\quad H=0 \quad}   \tag{P2}
$$
whenever the exposed face contains a nowhere analytic open patch. Indeed the projected difference $W-W\circ M$ has zero real Cauchy data on the indicated visible plane patch in the chosen phase. This real component vanishes throughout $E$ by analytic continuation. The full complex difference is outgoing by $p\circ M=p$. Two sequences of radii with $kr=2\pi j$ and $kr=2\pi j+\pi/2$ give both vanishing far-field components in FF4, then Rellich gives $W=W\circ M$ in $E$. Taking the trace gives $Y=-Hq_A$ on $\Gamma$, hence (P1). The comparison field extends through the face precisely because $MX$ lies in the own fluid of $A$. The theorem gives $\lambda=0$ and $V_H=0$ by continuation throughout that fluid. Then $H=0$ since the true pressure cannot vanish on any open wall patch.

The argument already rules out the perpendicular component of (10) for a nontrivial $W$ of the indicated form. It requires no symmetry besides invariance of the plane under $M$, no circle, no graph condition on a whole body, and no assertion about the other common-fluid components. It addresses all smooth real velocities, including velocities flat on the boundary of the exposed patch. It yields no positive uniform lower bound over unbounded controls.

## 2. Two local analytic facts used below

Here is the precise input from mirror-phase-estimates.md. All fields below are smooth up to the actual wall from one side. All differential coefficients are real analytic in the ambient coordinates in a neighborhood on both sides of the wall. Work in dimension three.

**Fact I.** Suppose $A_1,Z$ satisfy
$$
      L_1 A_1=0,\qquad L_2 Z+B\cdot\nabla A_1+b_0 A_1=0.
$$
The two scalar operators have the same positive definite second-order part, with arbitrary analytic lower terms. On the smooth wall assume $A_1=Z=\nabla Z=0$, $\partial_\nu A_1\ne0$. If the vector $B$ is transverse to the wall at a point, then the wall is analytic near that point.

**Fact II.** In coordinates $(s,y_1,y_2)$, suppose the smooth wall is the product graph $y_2=f(y_1)$, with fluid above it. Write
$$
 L=\partial_s^2+\rho(y)^{-1}\operatorname{div}_y(\rho(y)P(s,y)\nabla_y),
$$
where $P$ is symmetric positive definite, $\rho>0$, analytic, and $C=\partial_s A_1$. Suppose
$$
 L A_1=0,\qquad L Z+2C=0,\qquad
 A_1=Z=\nabla Z=0 \text{ on the wall},\qquad \partial_\nu A_1\ne0.
$$
Use an affine change of $y$ alone at the point to make $P=I$, $f'=0$ and the positive $y_2$ direction inward. At that point put
$$
      D=\partial_s P,\qquad q=\partial_{y_2}A_1,\qquad q_s=\partial_{y_2}C.
$$
If the wall fails to be analytic there, necessarily
$$
              D_{12}=0,\qquad q_s+\tfrac14(D_{22}-D_{11})q=0 .    \tag{P3}
$$
The condition in Fact II concerns an extra **physical derivative** along a direction already known to preserve the wall. It does not assume an additional pressure law.

We also use this elementary consequence of real analyticity. If an analytic scalar vanishes on a nowhere analytic open smooth patch, it vanishes in a neighborhood of that patch. Indeed if any jet were nonzero there, choose the least order among such nonzero derivatives at all points of the patch. A derivative of one lower order then vanishes everywhere on the patch and has nonzero gradient somewhere, giving an analytic open piece by the implicit function theorem. With every jet zero the assertion follows by analyticity. The same argument applies component by component.

## 3. Quotients of the two physical fields

Suppose $Y$ is nonzero and shrink $\Gamma$ to a nowhere analytic open patch. Its nonzero set there is open dense by the preceding observation, since $Y$ extends across the patch. The nonzero set of the true $q_A$ is also open dense by Dirichlet Cauchy uniqueness and nontriviality of $U$. Shrink to a smaller patch meeting both conditions. Rotate both physical fields by the same constant phase for the following local calculation and write
$$
              U=u+i v,\qquad Y=F+i G,\qquad F\ne0 .
$$
By (P1), $\partial_\nu u\ne0$. The unrotated fields will be used in the argument at infinity. Set
$$
 A_1=\frac{u}{F},\qquad A_2=\frac{v}{F},\qquad b=\frac{G}{F},
 \qquad Z=A_2-b A_1,\qquad
 L_0=\Delta+2\nabla\log|F|\cdot\nabla.
$$
The nonzero denominator $F$ and the ratio $b$ are analytic through the wall. The common Helmholtz equation gives
$$
       L_0 A_1=L_0 A_2=L_0 b=0,\qquad
       L_0 Z+2\nabla b\cdot\nabla A_1=0.                          \tag{P4}
$$
All three $A_1,A_2,Z$ have zero trace and $\nabla Z=0$ on the wall by (P1). The first has nonzero normal derivative. Thus Fact I forces $\partial_\nu b=0$ throughout this patch. If $\nabla b$ vanishes there identically, $b$ is constant along a connected subpatch. For that constant $b_*$, $v-b_*u$ has zero Dirichlet and Neumann data there and vanishes throughout the own fluid. This contradicts the nonzero real sinusoid at infinity of every nontrivial real combination of the two components of the unit plane. We can therefore shrink again to have $\nabla b\ne0$.

## 4. The analytic gradient flow when the normal derivative vanishes

Use $s=b$, and coordinates $y=(y_1,y_2)$ transported from the regular analytic level surface $b=s_0$ along the analytic vector field $\nabla b/|\nabla b|^2$. This gives an analytic coordinate chart by the local analytic flow and inverse function theorem. The flow is tangent to the true wall, which is therefore the product of an interval with its smooth section in $y$. Here $b$ restricted to the wall has nonzero tangential gradient, so that section is a regular curve. The inverse metric has $g^{ss}=|\nabla b|^2$, $g^{si}=0$ for $y$ indices. With $J$ the positive coordinate volume factor,
$$
 \rho=F^2 J|\nabla b|^2,\qquad
 P=(g^{ij})_{i,j\in y}/|\nabla b|^2.
$$
Since $L_0=F^{-2}\operatorname{div}(F^2\nabla)$ and $L_0 b=0$, we have $\partial_s\rho=0$. Dividing (P4) by $|\nabla b|^2$ gives exactly the system of Fact II. Thus (P3) holds at every point in the smaller patch.

Let $n$ be a nonzero $y$ covector normal to the sectional curve. The first condition in (P3) is invariantly
$$
                     (\partial_s P)n\parallel P n.                \tag{P5}
$$
Indeed after the constant linear normalization at the point $n$ is proportional to the second coordinate covector. If the symmetric pair $(\partial_s P,P)$ has distinct generalized eigenvalues at any wall point, take that fixed $s$. In a neighborhood in $y$, its two eigendirections of covectors are distinct analytic line fields. To see this, use the inverse positive square root of $P$ locally and the two spectral projections of the symmetric two-by-two matrix with simple eigenvalues. Formula (P5) and continuity select one line field. The sectional curve must be an integral curve of the corresponding analytic tangent direction, so it is analytic there by the ordinary analytic ODE theorem. The product wall would be analytic, contrary to the patch choice.

Consequently $\partial_s P=\kappa P$ at every wall point, with the analytic ambient function $\kappa=\tfrac12\operatorname{tr}(P^{-1}\partial_s P)$. The elementary analytic observation of §2 propagates the matrix identity to a neighborhood. In normalized coordinates the two diagonal entries in (P3) now agree. The second condition yields $\partial_{y_2}C=0$ there at the chosen point. Since $C=A_{1,s}$ vanishes on the product wall and this holds at every point, we get the full Cauchy conditions $C=\nabla C=0$ on the patch.

Differentiate $L A_1=0$ in $s$, retaining the derivative of the matrix. The identity just obtained gives
$$
    (L-\kappa\partial_s)C+(P\nabla_y\kappa)\cdot\nabla_y A_1=0.    \tag{P6}
$$
In fact the differentiated transverse divergence is the sum of $\kappa$ times the original transverse term, which equals $-\kappa A_{1,ss}$, and the last first-order term of (P6). Fact I applied to $(A_1,C)$ now forces the analytic field $P\nabla_y\kappa$ to be tangent to the sectional curve. If nonzero anywhere on the wall, at that fixed $s$ it would again generate an analytic integral curve and hence an analytic open wall piece. It vanishes on the patch and thus identically nearby by §2.

It follows that $C$ satisfies a homogeneous analytic elliptic equation with zero Cauchy data on the smooth wall. Extension by zero through that wall is a weak solution in a full neighborhood, since the trace and the conormal both vanish. Analytic interior regularity and continuation yield $C=0$. Then $LZ=0$ by (P4) in the new coordinates, and the same reasoning gives $Z=0$. In particular
$$
                  [U,Y]=0
$$
on an open fluid neighborhood. This is a conclusion about the **interior** phases obtained from the one wall law, including the tangential degeneracy. It need not contradict the equations for two arbitrary local waves.

## 5. The real phase identity at infinity

Return to the unrotated fields. Real analyticity in the connected region $E$ gives $[U,Y]=0$ throughout $E$. Put $D=Y-\lambda U$. Here $\lambda$ is real, so $[U,D]=0$, while $D$ is outgoing. Its FF4 expansion gives, for every fixed observation direction $\omega$,
$$
        \Im\!\left(e^{ikr(1-d\cdot\omega)}D_\infty(\omega)\right)
                  =O(r^{-1}) .
$$
For $\omega\ne d$ two sequences of increasing radii give $D_\infty(\omega)=0$. By continuity it is zero everywhere. Rellich and continuation give $Y=\lambda U$ in $E$. If $\lambda=0$ this contradicts the assumption that $Y$ is nonzero. Otherwise $U$ extends analytically across the patch by $Y/\lambda$. A real quadrature with nonzero pressure then defines the wall analytically by the implicit function theorem. This last contradiction proves the theorem.

The argument at infinity uses both the specified plane and outgoing solutions. A local obstruction based solely on the tangential gradient flow would be false. For example, take arbitrary smooth planar wall arcs in $(x_1,x_2)$ and an extruded local wall in the $x_3$ direction. On one side use any nontrivial real planar Helmholtz solution $h(x_1,x_2)$ with zero trace, obtained for instance by a small local Dirichlet problem on a smooth planar domain sharing the arc, with nonzero data away from it. Choose $F=\cos(k x_1)$ on a chart where $F\ne0$. The fields $(1+i x_3)h$ and $(1+i x_3)F$ solve the three-dimensional Helmholtz equation and obey (P1), even for a nowhere analytic arc. They already have collinear phases in the fluid. They lack the physical incident and outgoing comparison at infinity.

## 6. What this covers for smooth mirror geometries

Any distinct legal mirror pair $A,MA$ has an exposed open patch of $A$. Indeed the equal volumes and the regular open sets give a point of $A$ outside $\overline{MA}$. If not, $A\subset MA$ by regular openness, and any proper inclusion gives a positive volume difference by the same property. Join a far point to the chosen point by a path in $G_{MA}$. The first contact with $\overline A$ gives a boundary point exposed to $E$, and a small ball missing $MA$ gives the patch. A nonempty exterior mirror-plane patch always exists, for example far away.

Within any sufficiently small class of smooth perturbations of a strictly exposed graph disk, the nowhere analytic condition is residual in the following precise sense. Choose a smaller closed coordinate disk inside the exposed graph patch, with image a positive distance from the opposite body and with a fixed small fluid-side route to infinity. The latter exists by connectedness of $E$ and compactness of a path from a point of the local fluid to the far exterior. Choose the disk small enough that it and its reflection are disjoint. Use smooth graph additions supported on that disk, sufficiently small in $C^1$ to preserve the separation, a route on the local fluid side, and a smooth ambient diffeomorphism of the body. The route can be kept at fixed positive distance outside the local graph chart, and a smaller graph disk retains a common strip on the fluid side inside the chart. Small perturbations preserve any fixed positive hidden-fluid and difference witnesses away from the support. If $J$ is to be preserved, one can choose disjoint disks exchanged by $J$ off its fixed set and reflect the additions there.

Consider the Fréchet space of smooth additions supported on the closed disk. For each rational closed subdisk of a smaller open disk and each positive integer $N$, the bound
$$
             \sup |\partial^\alpha f|\le N^{|\alpha|+1}|\alpha|!
                    \quad\text{for all }\alpha
$$
on that subdisk for the final graph $f$ defines a closed set with empty interior. In any fixed finite collection of seminorms a perturbation supported in the subdisk can be arbitrarily small but violate a higher derivative bound, by a cutoff times a high-frequency sinusoid with amplitude decaying as a sufficiently high fixed power of the inverse frequency. Real analyticity on any open subset would give these bounds for some subdisk and some $N$. Baire's theorem therefore yields a dense residual set of changes giving a nowhere analytic open patch, and (P2) applies to every one of them. The claim is local in a fixed graph chart. The proof does not identify analyticity of a normal graph over a nonanalytic reference with analyticity of the physical wall.

The theorem leaves bodies whose exposed faces have dense analytic points, including surfaces analytic except along seams and fully analytic surfaces. For instance it cannot replace the annular test (F14) of mirror-full-real.md, whose nonanalytic central ring has analytic open faces on both sides. It addresses the exact real derivative and the center itself. It does not prohibit a finite shape change to a different candidate outside the stated hypotheses. In particular it is neither a general CB decision nor a construction of a matching pair.

## 7. A concrete chambered example independent of a nonanalytic rim test

Take the finite body (G) of geometry.md at any of its admissible strict margins, with $Y_0=y/b_0$, $Z_0=z/b_0$, where $b_0$ here is its physical scale. Keep the full lower graph and the equator fixed. On the **upper** graph $g$ put
$$
 \begin{split}
 n_j&=j!,\qquad
 N(Y_0)=\sum_{j=2}^\infty e^{-\sqrt{n_j}}\cos(n_j Y_0),\\
 B(Y_0,Z_0)&=\exp\!\left(-\frac{1}{1/16-Y_0^2-Z_0^2}\right)
              \quad(Y_0^2+Z_0^2<1/16),\\
 \widetilde g&=g+\varepsilon b_0 B N .
 \end{split}                                                       \tag{P7}
$$
Extend $B$ by zero outside its disk. The series is smooth by absolute convergence of each fixed derivative order. It is nowhere analytic on the line. Indeed at $Y_0=2\pi p/q$ every term with $j\ge q$ has cosine one. In the even derivative of order $2m$ all those terms have the same sign. Along $m=\lfloor\sqrt{n_j}\rfloor$ the single summand $e^{-\sqrt{n_j}}n_j^{2m}$ dominates the finite prefix of opposite possible sign and exceeds every fixed $C^{2m+1}(2m)!$ eventually. For instance its logarithm is at least $4m\log m-m-1$, versus $2m\log m+O_C(m)$ for the latter bound. Density of those points excludes every analytic interval.

The unperturbed upper graph is analytic on this disk, so the new graph has no analytic open patch there for any nonzero $\varepsilon$. The disk lies inside the hidden disk in projection but the **upper** graph there is exposed to infinity by increasing $x$, and its reflection has strictly positive clearance from the body. For small enough fixed nonzero $\varepsilon$ the strict inequalities $g>0,\ g>|f|$ on the support and all material conditions persist. An ambient diffeomorphism realizing the change follows by multiplying the displacement by a smooth cutoff in the upper normal chart, equal to one on the wall, with small $C^1$ norm of the resulting displacement. Equivalently, on this disk apply a vertical map with cutoff equal to one about $x=g$ and zero close to the lower graph. Thus the genuine fold, both intersections, the common hidden fluid and the exact disk remain unchanged. The material stays $J$ invariant. Theorem (P2) holds at this finite legal body for the true pressure of the **changed** wall, without tuning its scale to a spectral window.

There is no new infinitesimal rigid symmetry on any open part of the changed disk. Use physical coordinates and suppress the fixed scaling in the functions $B,N$. A rigid field has the form
$$
      (a+b_1 y+b_2 z,\ c-b_1x+\omega z,\ d-b_2x-\omega y).
$$
If the second component is nonzero somewhere on a tangency patch, its analytic integral curve in the graph can be parametrized by $y$. Then the graph formula solved for $N$ makes $N$ analytic on an interval, impossible. Hence the second component vanishes throughout that patch. Since $x$ is not analytic there, $b_1=0$ and $c=\omega=0$. The remaining tangency identity is
$$
               a+b_2 z-(d-b_2\widetilde g)\widetilde g_z=0 .
$$
Take a fixed nonzero $z$ within the open patch, so $B_z\ne0$. This is a polynomial relation in $N$ with analytic coefficients in $y$. Any such relation vanishing on its graph must have all coefficients zero by the analytic zero-set observation of §2 in dimension two. The quadratic coefficient first gives $b_2=0$, then the linear coefficient gives $d=0$ and the constant gives $a=0$. At unchanged open parts use geometry.md. This example isolates an exposed-face condition that does not rely on the lower mixed wedge or on a perturbation hidden from the field at infinity.
