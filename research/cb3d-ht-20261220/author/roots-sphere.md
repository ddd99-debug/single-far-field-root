# Does one prescribed plane determine every legal three-dimensional Dirichlet obstacle?

## Spherical arrays with arbitrary pitches and unrestricted order crossings

This author argument treats two sorted radial profiles repeated on an illuminated sphere in stereographic coordinates with pole parallel to the incident direction. It uses neither a small-period assumption nor a thickness threshold. The physical experiment has only the one prescribed incoming plane of coefficient one. At a fixed latitude the **same motif** sees a range of tangential directions of that plane. This yields an analytic identity in the cell problem. Continuation around individual high-order thresholds and the finite dimension of the full chamber then force a genuinely finite plane-wave representation for a cell solution. A determinant test rules out that conclusion for the fixed profiles.

Only the bounded physical walls are asserted to be original materials. The cell computations are consequences of a putative sequence of exact matches.

## 1. Result

Use the original legal materials, each nonempty, bounded, open, path-connected with compact connected embedded one-sided smooth entire boundary and connected own exterior. The prescribed incident plane is $e^{ikd\cdot X}$, $k>0$ and $|d|=1$, with coefficient one. The two actual Dirichlet total fields solve Helmholtz on their complete own exteriors and have Sommerfeld outgoing corrections. Normalize by a rotation and a change of units to $k=1$, $d=e_3$. A translated origin changes the prescribed plane by a single common phase, which we remove from the two fields.

On a fixed open angular chart use
\[
    \Gamma(y)=\frac{(2y_1,2y_2,|y|^2-1)}{1+|y|^2},\qquad
    n=\Gamma,\qquad
    X_R(y,t)=(R+t)\Gamma(y),\qquad R\to\infty .
\]
Take the chart with compact margins inside $0<|y|<1$. Its reciprocal length scale and incident quantities are
\[
   \lambda=\frac{2}{1+|y|^2},\qquad
   g_0=\lambda^2 I,\qquad
   \phi=d\cdot\Gamma=1-\lambda,\qquad
   \xi=D_y\phi=\lambda^2 y,\qquad
   \beta=-d\cdot n=\lambda-1>0 .                                 \tag{S1}
\]
Here $g_0$ is the unit-sphere metric in the given coordinates. Suppose both obstacles lie inside the ball of radius $R+o(R)$, and their true own squared energies through $3R$ are $O(R^3)$. This holds for radial stars by (152)–(153) of [radial-gap.md](radial-gap.md). In the chart suppose the parts of the two solids for $t>-H-2$ are exactly $t<a_R(y)$ and $t<b_R(y)$ there, with $-H\le a_R,b_R\le0$, $H$ fixed, and smooth transversely crossing graphs wherever equal. No global derivative bounds or restrictions on the remaining prescribed topology are made.

Let $\Lambda\subset\mathbb R^2$ be any full-rank lattice and $\mathbb T=\mathbb R^2/\Lambda$ the fast torus. Fix Lipschitz $\Lambda$-periodic profiles $c\le o$ with $c\not\equiv o$, bounded in $[-H,0]$. Suppose on a fixed open subchart
\[
 \sup_y\left(
     |\min(a_R,b_R)(y)-c(Ry)|+
     |\max(a_R,b_R)(y)-o(Ry)|\right)\ \longrightarrow\ 0 .           \tag{S2}
\]
The assignment of physical wall labels is unrestricted subject to the actual graph conditions. The two profiles may have arbitrarily many contacts or common portions. In particular there is no capacity assumption on their coincidence set. As at the end of [roots-cylinder.md](roots-cylinder.md), a common fixed smooth offset may be added to both comparison profiles, preserving the physical bounds.

**Claim.** Such a sequence cannot have equality of the full complex columns at every stage. For a half-turn pair the hypothesis applies to the sorted radii, not to an artificial periodic prescription on one labeled wall. In these coordinates the physical half-turn acts by $y\mapsto-y$. The result therefore permits the opposite assignment of the two heights on the other side of the axis. The depth $H$ and either period of the motif can be large. The claim does not cover arbitrary motifs depending on slow position.

## 2. What the one physical plane supplies

Assume equality. We give the changes to the cell construction in §§2–3 of [roots-cylinder.md](roots-cylinder.md). The local shell energy and the cut outgoing condition needed there hold by (X6)–(X7) of [roots-window.md](roots-window.md). Equivalently, one can use (K8)–(K9) of [roots-convex.md](roots-convex.md) restricted to this supporting sphere with the corresponding local volume bound. We explain the direct use of the spherical estimates so the energy through $3R$ suffices.

Above the higher local sheet the fields agree on the unbounded common exterior. There are two local totals $Y_R,Z_R$ on the lower and upper sorted graph exteriors, with zero extensions and $Y_R=U_A+U_B-Z_R$ as in that cylinder proof. Work with $(R+t)U/R$ in the angular measure of the sphere. The extra slow factor $\lambda^2$ in $d\omega=\lambda^2 dy$ is smooth and bounded above and below in the chart. The two-scale test (C4) for the demodulation by $e^{-iR\phi(y)}$ gives cell limits $Y,W$ for $Y_R,Z_R$ in the cell gauge, with horizontal gradient $D_\theta+i\xi$. Here $\theta\in\mathbb T$ with probability area, and the vertical coordinate is $t$. The true angular coefficients in the energy form for this fixed layer tend to the inverse metric $\lambda^{-2}I$ after factoring out $\lambda^2 dy$. The zero extensions, compact-distance tests and traces give for almost every slow $y$
\[
 \begin{split}
  &Y=0\ (t<c),\quad W=0\ (t<o),\quad Y=W\ (t>o),\\
  &\big(\partial_t^2+\lambda^{-2}(D_\theta+i\xi)^2+1\big)Y=0
       \quad(c(\theta)<t<T),\qquad T=2,                           \tag{S3}
 \end{split}
\]
and the same equation for $W$ over the upper graph. Both have zero trace on their own limiting graph.

For the Fourier index $G$ in the reciprocal lattice $\Lambda^*$ put
\[
              \gamma_G=\sqrt{1-\lambda^{-2}|\xi+G|^2}
\]
with positive real or positive imaginary sign as applicable, allowing zero. The top equation is
\[
            Y_G'(T)-i\gamma_G Y_G(T)
                     =-2i\beta e^{-i\beta T}\mathbf1_{G=0},         \tag{S4}
\]
and likewise for $W$. For detail, the true cut scattered derivative is (X6). In the bilinear or sesquilinear pairing move its spherical multiplier onto the corresponding test supported in the smaller patch. On $f(y)e^{iR(\phi(y)+G\cdot y)}$, for fixed smooth $f$ and fixed $G$, the operator $-R^{-2}\Delta_\omega$ acts to order $o(1)$ in mass by the scalar $\lambda^{-2}|\xi+G|^2$. This follows by the smooth angular product rule. Use the same statement with the amplitude divided by one plus that scalar to invert $1-R^{-2}\Delta_\omega$ and then take polynomials in the inverse. Approximate the outgoing derivative from scaled order two to mass, by (G18)–(G20) of [roots-loaded.md](roots-loaded.md) and the argument of §2 of the grazing proof. The approximation here uses the tail weight $(1+\ell(\ell+1)/R^2)^{-1}$ and the uniformly bounded order-two norms of those tests. Thus the adjoint acts by $\overline{i\gamma_G}$ up to $o(1)$ in mass. This holds also at scalar transition points by uniform approximation of the continuous limiting multiplier. The scaled plane has trace $e^{-i\beta T}$ and outward derivative $-i\beta e^{-i\beta T}$ at leading order in the demodulated coordinates. The test of the equation up to $T$ identifies the derivative trace as in (C7). Countability gives all orders simultaneously for almost every $y$. None of the higher orders was prescribed to be absent.

The two limiting problems have unique solutions for their physical branches by §3.1 of the cylinder proof. In its vertical stress use $\lambda^{-2}|(D_\theta+i\xi)v|^2$ instead of $|(D_\theta+i\xi)v|^2$. The same nondecreasing stress follows from the translated zero-trace test, and the upper homogeneous stress is zero after the outgoing flux identity. This verifies uniqueness also at real thresholds. All these assertions hold for a common slow offset after translating and renormalizing both cell fields and extending the upper outgoing expansions to a common free height as in §5 of the cylinder proof.

## 3. Turning the tangential direction around a single latitude

Choose a polar coordinate rectangle of positive radii $r=|y|$ and angular parameter $\vartheta$ inside the tested chart. By Fubini, for almost every such $r$, (S3)–(S4) hold for almost every $\vartheta$ there. Fix one such $r$ for now. The scalars $\lambda,\beta$ are constant and $\xi=\lambda^2r(\cos\vartheta,\sin\vartheta)$. Write $z=e^{i\vartheta}$ and continue the two components of $\xi$ as Laurent polynomials in $z$. Their dot square, without complex conjugation in the continuation, is constant. The root for $G=0$ is the constant $\beta>0$. The other squared roots are
\[
      \gamma_G(z)^2=\beta^2-\lambda^{-2}|G|^2
          -r\big((G_1-iG_2)z+(G_1+iG_2)/z\big),\quad G\ne0.       \tag{S5}
\]
The union of their zeros in $\mathbb C\setminus\{0\}$ is locally finite by quadratic growth of the constant term in $|G|$. On a real-parameter subarc avoiding all such zeros, (S3) forces the identity of the upper and lower fields in the upper region as an analytic identity. Indeed (S4) defines meromorphic solutions in the complex parameter, first analytic at the real physical values by uniqueness, and the actual equality set has accumulation points there. The analytic Fredholm proof in §3.2 of the cylinder calculation applies: the volume coefficients vary only in first and zeroth order terms at fixed $\lambda$, and the changes in the large-order multipliers are bounded in $G$ on each compact continuation path. The changes are compact from trace order one-half to minus one-half by truncating their tails. The finite-matrix argument there proves meromorphic continuation along every path avoiding the root zeros and $z=0$. Consequently the upper-region identity persists meromorphically.

### 3.1. Independent sign changes of all sufficiently high rows

For $G\ne0$ with argument $\theta_G$ set
\[
          u_G=\frac{\lambda^{-2}|G|^2-\beta^2}{2r|G|}.
\]
For all sufficiently large $|G|$ one has $u_G>1$. The two zeros in (S5) are the distinct points
\[
                      e^{i\theta_G}(-u_G\pm\sqrt{u_G^2-1}).
\]
They are simple. They have argument $\theta_G+\pi$, one modulus bigger than one and one less than one. Since $u_G$ is strictly increasing in $|G|$, each of their moduli determines $|G|$. The finitely many other rows cannot share either point for all sufficiently large $|G|$, since those moduli tend to infinity and zero. Hence there is a fixed finite set $\mathcal F_0$ of low rows containing zero such that each of the two zeros of every $G\notin\mathcal F_0$ belongs to no other row.

Starting at the chosen arc, a loop to a small circle about one such zero, traversing the circle once and returning along the inverse path, changes precisely that square root sign. The paths exist by local finiteness. Finite compositions of these loops change any prescribed finite list of high signs and no others. The lower and upper solutions along each of the resulting branches are meromorphic near points of the original arc, with equality above $o$. More precisely choose a simply connected neighborhood of a smaller arc with no root zero or $z=0$. The resulting multipliers after each finite list of flips are analytic there, and regular points of the continued solutions exist by the finite-matrix argument along the path. Their possible poles on the arc are discrete. There are countably many finite lists. We therefore still have uncountably many physical points on the arc at which **all** those continued values exist and the identities hold.

### 3.2. Finite dimension before imposing any upper sign conditions

Fix one such angular parameter. Every continued lower field is periodic in the gauge at this same real $\xi$, solves the same volume equation (S3), has zero lower trace and vanishes on the upper graph because of the continued upper-region identity. Their vector span $\mathcal V$ is finite dimensional. Indeed restrict each to $\mathcal D=\{c(\theta)<t<o(\theta)\}$ and extend that restriction by zero. This is exactly the difference of the lower and upper zero extensions. The differences belong to a finite-dimensional space by (C10) and compact embedding, with the metric coefficient $\lambda^{-2}$ inserted. To recall the argument, test the lower equation by every $H^1$ function in the enclosing periodic box supported in the closed sense of vanishing almost everywhere outside $\mathcal D$. It has zero bottom trace and vanishes in the top collar. The resulting restricted form is the chamber Helmholtz form at one. A mass-orthonormal sequence solving its homogeneous equations would be bounded in the ambient $H^1$ norm, impossible by compactness. Restriction to $\mathcal D$ is injective on $\mathcal V$ because $\mathcal D$ contains an open set and the whole lower exterior in the periodic cell is connected. This proof does not require analytic continuation of arbitrary chamber Cauchy data across an upper graph.

For each high $G\notin\mathcal F_0$ there are two linear functionals on $\mathcal V$,
\[
                    L_G^\pm(V)=V'_G(T)\mp i\gamma_G V_G(T),
\]
with $\gamma_G$ the original physical branch. Select a maximal independent list of such functionals with **distinct indices**. It is finite. Denote its indices by $\mathcal F_1$. Both functionals of every index outside $\mathcal F_0\cup\mathcal F_1$ lie in the span of that list: otherwise they could enlarge it by a new index. Now take the continued solution whose finite flips make exactly the selected functionals vanish in its top equation. This is possible by §3.1, including simultaneous choices for all selected indices, and all the selected rows are unforced. It follows that both functionals at every index outside the two finite sets vanish on this same solution. Thus both its upper value and derivative vanish there, since those roots are nonzero.

Every high unselected Fourier coefficient is zero throughout the top collar by its scalar ordinary differential equation. The remaining finite sum of solutions of the constant-coefficient height equations defines an entire wave in the covering coordinates, and equals the solution on the whole lower domain by unique continuation. We have proved the existence of a nonzero **finite** representation vanishing on the two graphs. It is nonzero because the prescribed zeroth row in (S4) never changed. This is a consequence of the simultaneous analytic identities, not a truncation of the physical fields.

## 4. A fixed nonflat graph cannot have this finite identity for a continuum of azimuths

Across the uncountable set of angular parameters above, the finite support may vary. There are countably many finite subsets of the lattice, so on an uncountable subset one common finite list of rows suffices. Enlarge it to include zero. In particular, writing the parameter again as $z=e^{i\vartheta}$, a nontrivial linear combination of
\[
                 e^{iG\cdot\theta+i\varepsilon\gamma_G(z)t},
                     \qquad \varepsilon=\pm1                         \tag{S6}
\]
for that finite list vanishes at every point of the lower graph $t=c(\theta)$. We have removed the horizontal gauge, which never vanishes. We show that this is impossible if $c$ is nonconstant.

### 4.1. Exponential independence used in the determinant

Work on the simply connected branch neighborhood of the arc and in the finite algebraic function field $K$ generated over $\mathbb C(z)$ by the listed roots. If $f_1,\dots,f_s\in K$ have no constant pairwise differences, the functions $e^{f_j}$ are linearly independent over $K$ as analytic germs away from singularities. Here is a short proof. Take a relation with the fewest nonzero terms, divide by its first term and differentiate. Minimality forces every remaining coefficient $a$ to satisfy
\[
                  da/a=d(f_1-f_j)
\]
after normalization by the original first coefficient. Put $t=f_1-f_j$. This is nonconstant. The field $K$ is a finite separable extension of $\mathbb C(t)$, since $t$ is algebraic over $\mathbb C(z)$ and a nontrivial polynomial relation gives $z$ algebraic over $\mathbb C(t)$. In characteristic zero the derivative with respect to $t$ extends uniquely through a finite algebraic extension by implicit differentiation. Thus the derivative commutes with each embedding over $\mathbb C(t)$. Taking logarithmic derivatives of the product of the conjugates of $a$ gives
\[
               \frac{(N a)'(t)}{N a(t)}=[K:\mathbb C(t)],
\]
where $N a$ is a nonzero rational function of $t$. The left tends to zero at infinity, impossible. This proves independence.

For the constants and frequencies in (S6), two distinct signed roots have nonconstant difference except for the two signs of row zero. Indeed if they coincide identically their squares agree in (S5), which forces equality of the indices by the coefficient of $z$, and then equality of signs since neither root vanishes identically. If their difference is a nonzero constant and either index is nonzero, subtraction of their squares makes that nonconstant root rational in $z$. Its square has a **simple pole at zero** by (S5), impossible for a rational square.

### 4.2. The evaluation matrix

Let $N$ be the number of columns in (S6), including both signs of every listed row. Denote their distinct signed roots by $f_1,\ldots,f_N$ for this paragraph, with the two constant ones $+\beta,-\beta$. If $c$ is nonconstant, its continuous range contains a real open interval. Choose heights $t_1,\ldots,t_N$ in it so that
\[
 \begin{split}
      &\sin(\beta(t_i-t_j))\ne0\quad(i\ne j),\\
      &\sum_j t_j(f_{\pi(j)}-f_{\sigma(j)})\notin\mathbb C
 \end{split}
\]
for every two permutations $\pi,\sigma$ which differ at a position occupied by at least one nonconstant root. Such heights exist: by the preceding paragraph the second requirement excludes finitely many proper real linear subspaces after passing to the quotient $K/\mathbb C$. The first excludes finitely many hyperplanes on a bounded interval. Choose any $\theta_j$ on the torus with $c(\theta_j)=t_j$.

Evaluate the columns (S6) at these points. The determinant is analytic on the branch neighborhood and must vanish identically there, since it vanishes for the uncountable subset of the arc, which has an interior accumulation point in that neighborhood. Expand by permutations, and group the permutations differing only by an exchange of the two constant columns. Each group has the same exponential from the nonconstant signed roots, times a nonzero scalar. Indeed the two zero-index columns have horizontal factor one, and subtracting their two products at the remaining positions $i,j$ gives $\pm 2i\sin(\beta(t_i-t_j))$. The other horizontal exponentials and the permutation sign are nonzero. By the choice of heights the exponential arguments of different groups have nonconstant pairwise differences in $K$. Their independence just proved contradicts the zero determinant. When only row zero was listed there is just one nonzero group and the contradiction is immediate.

Thus $c$ must be constant. The same calculation applies to $o$, since the finite solution from §3.2 also has zero trace there. Continuity of the finite waves and of the limiting graphs promotes the trace equalities to all the evaluation points. Hence both profiles are constant.

### 4.3. The constant profiles

For a constant lower profile, the original physical zero and outgoing conditions force every nonzero row to vanish identically: it has only its upper outgoing exponential, or a constant at threshold, and that one solution cannot vanish at the lower plane unless it is zero. The zeroth row is a nonzero multiple of $\sin(\beta(t-c))$. Thus the second plane requires $\beta(o-c)$ to be an integer multiple of $\pi$. But $o-c>0$ is fixed and $\beta=2/(1+r^2)-1$ is strictly decreasing on the positive-radius interval. This condition cannot hold at the almost every radius supplied in §3. This last use of different radii is needed since the zeroth row has constant normal frequency at each individual latitude.

The contradiction proves the claim. The result uses the actual radiation condition only in the original bounded problems and their justified limit, and does not interpret the flipped signs as realizable physical illuminations. Its margin in geometry is a vanishing uniform height error on a fixed open chart with a fixed lattice and motif. A varying texture without these limits, a different support not satisfying the indicated estimates, or general three-dimensional CB remains untreated.
