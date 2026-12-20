# Does the complete complex far field for one prescribed unit plane determine every legal three-dimensional sound-soft material?

## A holonomic radiation obstruction to the half-turn construction

We use the original legal class and a single incident plane with coefficient one. The claim in this note only concerns a **finite differential rank** hypothesis. No bound on that rank is imposed. This is an author argument. It does not assert that an arbitrary physical field has finite differential rank.

**Theorem under test.** Suppose that near infinity the actual scattered field $v$ is D-finite, in the sense that its spatial derivatives span a finite-dimensional vector space over $\mathbb C(x_1,x_2,x_3)$. Then the connected smooth physical wall is real analytic and contained in the zero set of one nonzero real polynomial.

This tests a synthesis by an outgoing solution of a finite algebraic linear differential system, even with no explicit integral representation or source housing. The condition involves the full set of derivatives. A Helmholtz equation alone does not give it. In particular this argument leaves algebraic walls and arbitrary infinite-rank radiation open. There is no assertion of uniqueness in the remaining class.

### 1. The two actual functions

Rescale to $k=1$, so $p=e^{id\cdot x}$. Set $r=|x|$, $u=x/r$, $H=1-d\cdot u$. Write
\[
 V=e^{-ir}v,\qquad V^*=\overline V\text{ on real space},\qquad
 T=e^{i(r-d\cdot x)}.
\]
Complexify the germs. Each of $V,V^*$ is D-finite, since the radial factor satisfies first-order equations over the quadratic spatial extension and the derivatives of $v$ have finite rank. Write $\sigma=+1,-1$ for $V,V^*$ respectively and use $V_\sigma$. Near positive real infinity we have **convergent** expansions
\[
 V_\sigma=\sum_{n\ge1}v_{\sigma,n}(u)r^{-n},                       \tag{282}
\]
analytic in $u$ near every real direction, including $d$. Indeed use the outgoing Green representation on a fixed enclosing sphere. After removal of $e^{ir}$ the kernel there is $r^{-1}$ times a holomorphic function of $(1/r,u)$ by the convergent square root expansion, also after the bounded-source derivatives. Use conjugation for the second sign. In particular $T$ is transcendental over the field of the spatial coordinates, $V_\sigma$, all their derivatives and any algebraic extension thereof. Otherwise on a generic real ray off $d$ it would be algebraic over meromorphic functions at inverse radius zero, impossible by its essential singularity. Any identity used here can be continued in the own exterior after clearing denominators or taking a norm over algebraic coefficients.

Choose a rational flat linear system for each $V_\sigma$ by taking a basis from the derivatives including the function and differentiating. The functions are nonzero since the plane has no zero on the wall. The matrix identities of flatness follow from independence over the base and commuting derivatives. Use a system over the algebraic spatial base, including $r$, and include also $T$. All columns of each fundamental matrix give scalar first components $Y$ satisfying
\[
           (\Delta+1)(e^{\sigma ir}Y)=0 .                            \tag{283}
\]
Indeed this follows from the same row identity for the chosen derivative basis, first over the base including $r$ (one may choose a basis over this base at the outset). Denominators of the systems, the origin, and the exceptional sets of the finitely many initial algebraic choices can all be avoided off a fixed algebraic hypersurface. The flat system continues the physical germs analytically to a neighborhood of every wall point off that hypersurface, by continuation along a short normal segment from inside the own fluid. Differential identities holding at infinity propagate through the fluid by analyticity after clearing denominators. Thus the wall is analytic off the hypersurface by the leading harmonic argument of [one-patch.md](one-patch.md) §1. We may use a generic analytic wall germ on which
\[
                    1+T V=1+T^{-1} V^*=0 .                          \tag{284}
\]
Both identities hold on its complexification.

Suppose such a complexified wall germ projects densely in the Zariski topology to spatial three-space. In particular every finite algebraic change of spatial base below can be made at a generic point of it, and the chosen branch is dominant. We will contradict (282)–(284).

### 2. A dimension count for the restricted fundamental matrix

We explain the algebraic group setup. The argument uses the flat-connection formulation of the Ax–Schanuel method (compare [Blázquez-Sanz, Casale, Freitag and Nagloo](https://arxiv.org/abs/2102.03384), §3). We do **not** assume that the group is sparse. The case of a proper Lie subalgebra with full algebraic envelope needs the extra steps below.

Use a local analytic fundamental matrix $Y$ in blocks with the prescribed columns, and consider its Zariski closure over the algebraic spatial base on a full open germ, before restriction to the wall. Generically this is a torsor $P$ under a connected constant algebraic matrix group $G$, acting on the right. Here and below one can pass to a finite algebraic cover, working over the algebraic closure of the spatial function field for geometric statements. For clarity the reason for this description is as follows.

* Over the algebraic base the prime relations of $Y$ are stable under the three differentiations given by the system $dY=A Y$, by differentiating identities on the full germ. Choose a finite set of generators using the determinant inverse. After shrinking the base their derivatives are in the same ideal with regular coefficients. Thus local parallel transport by left matrix multiplication identifies the fibers of relations, by the homogeneous linear equations for these generators and inverse transport.
* The right stabilizer of the generic fiber is constant. Indeed it is algebraic, defined by preservation of the ideal and its inverse (equivalently of its generating relation spaces through a sufficiently large degree, treating the determinant inverse as another coordinate). Right multiplication preserves the degree filtration. These finite relation spaces specialize on a suitable open set by ordinary elimination. The stabilizer is unchanged by the above left translations. For each constant $g$ taking $Y(x_0)$ into the fiber at a regular base point $x_0$, the section $Y(x)g$ lies in the fibers nearby. Density of the original graph in the total variety gives preservation under right multiplication by $g$, with equality by generic geometric irreducibility and equal dimensions. Thus the stabilizer acts simply transitively. Geometric irreducibility here is obtained by taking the prime relations over the algebraic closure and descending a finite set of equations to a finite extension. At regular base points one uses the corresponding open family of geometrically irreducible fibers. This proves also connectedness.

On the wall let $W$ denote the Zariski closure in this torsor, again taking the chosen dominant geometric component if needed. Set $n=\dim G$, $c=\operatorname{codim}_P W$. We have $c\ge2$. In the full function field $T$ is an independent multiplicative coordinate over the space of prescribed columns of the two other blocks by (282). The map on a generic fiber to the prescribed column orbit is homogeneous: write a point as $Y_0g$ over an algebraic base section $Y_0$, and let $g$ act on the fixed column vectors. In particular its fibers all have the same dimension. The orbit of the pair of derivative columns and $T$ is the product of the orbit of the derivative columns and the full multiplicative group. To see this, the stabilizer of the two columns must vary $T$ in a positive-dimensional subgroup by independence and the orbit dimension formula; hence it varies $T$ arbitrarily. The equation $V V^*=1$ is proper on the first orbit by decay at infinity. The remaining equation fixes $T$. This gives the claimed codimension.

On the field of restricted germs take the algebraic forms
\[
                  \Omega=Y^{-1}(dY-A Y).
\]
They have values in $\mathfrak g=\operatorname{Lie}G$ by the torsor and the horizontal transport just described. Their rank is $\dim\mathfrak h$ for a constant Lie subalgebra $\mathfrak h\subset\mathfrak g$. Indeed $d\Omega=-\Omega\wedge\Omega$. Express the forms in a maximal independent sublist and differentiate. Contraction with either ordinary analytic germ derivative kills every entry of $\Omega$ and every wedge of entries. Independence over the field then forces all relation coefficients to be constants, since both ordinary derivatives kill them. Applying annihilating linear functionals to the structure equation proves Lie closure. This uses ordinary derivatives as derivations to the larger field of meromorphic germs, extending scalars for the independent algebraic forms. The two ordinary derivatives have independent restrictions to the spatial coordinates. Thus
\[
               3+n-c\ \ge\ 2+\dim\mathfrak h,\qquad
               q=n-\dim\mathfrak h\ \ge\ c-1\ \ge\ 1.              \tag{285}
\]

The algebraic envelope of $\mathfrak h$ is all of $G$. Otherwise take the proper connected algebraic subgroup $L$ which is the closure of the connected analytic subgroup with this Lie algebra. Through a generic point of $W$ choose a local algebraic section of $W$ over a finite cover of the spatial base (cut the generic fiber down to a point, or use algebraic closure). The form on that section lies in $\operatorname{Lie}L$, since the assertion for the tangent space of $W$ holds on its regular open locus. With the section denoted by $S$, the matrix $Y^{-1}S$ on a full spatial open set has left logarithmic derivative in $\operatorname{Lie}L$. Thus it stays in a single constant left coset of $L$. This puts $Y$ in a proper algebraic subvariety over the algebraic base, impossible.

Consequently $\mathfrak h$ is an ideal containing $[\mathfrak g,\mathfrak g]$. In fact the stabilizer of the subspace is algebraic and contains the dense analytic subgroup. Moreover the subgroup acts trivially on $\mathfrak g/\mathfrak h$ by the ideal property, hence so does $G$.

Let $D=[G,G]$ be the connected derived group. We use the elementary structure facts for connected complex linear algebraic groups that the derived group is closed with Lie algebra the derived algebra, that the commutative quotient is a product of additive groups and tori, and that a vector of an additive quotient lifts to a one-parameter unipotent group when its torus coordinates are fixed at the identity. For the last assertion lift the tangent vector and take the nilpotent part in its Jordan decomposition, which maps to the same additive direction; exponentiation is polynomial. For the derived group description one can use products of commutators: the closures of the images of products stabilize by dimension and irreducibility, and the stable image contains an open subset of its closure, hence generates the entire closure. Differentiated commutators lie in the derived Lie algebra after translation since the connected group acts trivially modulo that algebra. Generic rank and the ordinary commutator bracket give equality of Lie algebras.

Over the algebraically closed spatial function field take a point of the geometric generic fiber of $W$ as origin in $P$. In vertical directions the form is now $g^{-1}dg$. Under projection to $G/D$ the image of this fiber lies in the kernel of the $q$ invariant differentials annihilating $\mathfrak h$. More precisely its image generates a connected algebraic subgroup on which these forms vanish: take products of the irreducible image and its inverse, stabilizing in closure by dimension, and use additivity of the forms and generic smoothness of dominant maps. The generated subgroup need not initially be taken over the constants. Its torus part is given by integral monomial relations and its additive part is a linear subspace possibly over the algebraic base field. To handle the latter precisely, the **largest connected** algebraic subgroup whose Lie algebra is in the indicated constant subspace of $\operatorname{Lie}(G/D)$ is constant: take the maximal rational subspace in the torus directions and the entire allowed additive subspace. There are no mixed algebraic subgroups between additive groups and tori in characteristic zero, by Jordan decomposition. Use this largest connected subgroup throughout, whether or not the smaller generated subgroup is already constant.

Let $L_0$ be its preimage in $G$. Its Lie algebra lies in $\mathfrak h$, so $\dim L_0\le n-q-1$, since equality with $\mathfrak h$ would contradict the full algebraic envelope. The geometric fiber of $W$ lies in the coset just found and has dimension $n-c\ge n-q-1$ by (285). Hence
\[
    c=q+1,\qquad W_x=S(x)L_0,\qquad \dim (\mathfrak h/\operatorname{Lie}L_0)=1 .
                                                                    \tag{286}
\]
Here $S$ is a local algebraic section as before. The connectedness of $L_0$ follows from that of the inverse-image kernel $D$ and of the chosen subgroup in the quotient. This is an equality of geometric generic fibers, valid on an open set, and all choices below can be made at a generic point of the original analytic wall germ.

### 3. Exactly one additive displacement

Let $J$ be the stabilizer in $G$ of the prescribed columns (including the scalar $T$), and $J_v$ the stabilizer of the two derivative columns only. Work in
\[
                       C=G/(L_0 J).
\]
This is a connected commutative algebraic group since $L_0$ contains the derived group and images of algebraic group homomorphisms are closed. Its dimension is at least two: in the prescribed column orbit the projection of the coset (286) has codimension $\dim C$, and both equations (284) hold on this projection, whose required codimension is at least two.

On the full germ write $Y=S g$. Let $z$ be the image of $g$ in $C$. The logarithmic derivatives of its multiplicative coordinates and the ordinary derivatives of its additive coordinates are constant multiples of a single algebraic one-form on the spatial base. In fact
\[
          g^{-1}dg=-\operatorname{Ad}_{g^{-1}}
                          \left[S^{-1}(dS-A S)\right].
\]
Modulo the derived algebra the adjoint action is trivial. The bracketed form takes values in $\mathfrak h$ since $S$ is in $W$. Apply (286). No nontrivial character or nonzero additive homomorphism of $C$ gives a constant coordinate, by the generic density of $Y$. On the wall $z$ is the identity.

The coordinates of $z$ are rational functions of the prescribed columns over the algebraic spatial base. Indeed on a geometric fiber $G\to G/J$ these functions are invariant on the fibers and descend rationally to the orbit. One can see this by taking the image of the graph together with the orbit coordinates; the projection is generically one-to-one and hence birational in characteristic zero. The image in $C$ of $J_v$ is a nontrivial torus of dimension one. Indeed $J_v/J$ acts by arbitrary scaling of $T$ as proved after (284); if its image were trivial, the projected coset could vary $T$ while fixing $V$, impossible. Thus there is a multiplicative character of $C$ whose coordinate on the full germ has the form
\[
                            T^m b,\qquad m\ne0,                    \tag{287}
\]
where $m$ is integral and $b$ is rational in the two derivative columns over the algebraic spatial base. This follows by dividing by $T^m$ and using right $J_v$ invariance. Any character trivial on this scaling torus, and every additive coordinate, likewise uses only the derivative columns.

Continue these identities near infinity. They involve only the physical derivative columns, $T$ and algebraic functions, so this can be done without using a continuation of any auxiliary fundamental matrix across its singularities. Start on the open fluid side, continue along an own-exterior path to infinity and detour locally in complex neighborhoods of that path to avoid the finitely many algebraic branch loci. The physical germs are analytic in a neighborhood of the path and followed with their original determinations. Rational identities may be continued as meromorphic identities. At a generic angle near inverse radius zero, quantities rational in the two derivative columns over algebraic coefficients have convergent Laurent–Puiseux series of finite lower order by (282). Thus the logarithmic derivative in $1/r$ of (287) has a double pole from $ i m r H$. The logarithmic derivative of any character trivial on the scaling torus has at most a simple pole. By the one-dimensional proportionality such a character would be constant. Hence the character rank is one. The additive dimension is at most one, also by proportionality. It follows that $C$ has one multiplicative and one additive dimension.

Choose a generating character as in (287) and scale the additive coordinate $a$ so that
\[
                d\log (T^m b)=m\,da,\qquad
                     T^m b=e^{m a} .                               \tag{288}
\]
The second identity holds on full analytic germs using the values $1,0$ on the original wall. The additive coordinate is independent of the scaling of $T$. Lift its unit speed to a one-parameter unipotent subgroup $l(s)$ of $G$ acting trivially on the generating character. In the two derivative columns of $Y l(s)$ let the field entries be $V_{\sigma,s}$. They are polynomials in $s$, and satisfy (283) at every fixed $s$. The same action fixes $T$ since that block is multiplicative.

For each $x$ near the original wall put $s=-a(x)$. This kills the additive coordinate. Right multiplication further by an element of $J_v$ scaling $T$ by $e^{-a(x)}$ kills the remaining character by (288), leaving both derivative columns unchanged. The resulting prescribed columns are in the projected coset of (286). Therefore
\[
               V_{\sigma,-a}=-\exp\{\sigma(a-irH)\}.                 \tag{289}
\]
This is an identity on the **full** spatial germ, with $a$ evaluated after taking the polynomial in $s$. In particular these two right sides are reciprocal. We have not imposed radiation on the other coefficients of those polynomials.

### 4. Projecting to a formal radial solution without an outgoing assumption

We give details of the formal projection used to analyze (289). Work at a generic angle with local complex angular coordinates. Continue the full flat system along a path as above avoiding the singular hypersurfaces and into a small angular neighborhood and sector at infinity, using a common branch. All identities persist. Put $\tau=r^{-1/N}$ with $N$ sufficiently divisible for all algebraic coefficients, $a$ and $b$. Over a field of convergent Laurent germs in $\tau$ with meromorphic angular coefficients, take the finite-dimensional differential space spanned by 1 and all fundamental matrix entries. More explicitly one can use the field of fractions of germs holomorphic in the angular variables and $\tau$ near $\tau=0$, localized at a generic angular chart. It embeds by Laurent expansion in $K=K_0((\tau))$, where $K_0$ is the field of angular meromorphic germs. The entries themselves are initially functions on a sector, with the usual interpretation of identities on smaller sectors. Flatness gives stability under $\delta=\tau\partial_\tau$ and both angular derivatives. Extend scalars to $K$ abstractly. This gives a finite-dimensional differential space $M$ with a specified nonzero horizontal vector 1. In particular each side of (289) represents an element of this space: the right side is a convergent Laurent–Puiseux germ since by (288) it is up to sign an $m$-th root of $b^\sigma$. The same is true of $a$ and the two original functions near infinity.

There exists locally a $K$-linear map
\[
                 M\longrightarrow K[\log\tau]
\]
commuting with all three derivations and taking 1 to 1. Here the angular coefficients may be restricted to smaller open charts. We justify this relative formal fact.

First require only commutation with $\delta$. Start with the prescribed map on the line of 1. Extend over successive cyclic quotients for $\delta$ by lifting a cyclic generator $y$ and imposing the equation $P(\delta)y=$ an already treated vector, with the minimal scalar relation in the quotient. A linear map on the cyclic span is then determined by the image of $y$ and its successive derivatives below that order. The inhomogeneous equation in $K[\log\tau]$ is solvable. After multiplication by a power of $\tau$ the leading operator is a nonzero polynomial $P_0(\delta)$ over $K_0$ and the other coefficient orders are positive. At each successive integral order $j$ solve on polynomials in $L=\log\tau$ with operator $P_0(j+\partial_L)$. It is surjective by polynomial integration and triangular inversion. Only the finitely many integral roots of $P_0$ can require an increase of degree. This also shows that the space of maps commuting with $\delta$ is finite-dimensional over $K_0$: for each cyclic step the homogeneous choices have only finitely many scalar parameters, since the lowest possible nonzero order is an integral root. We have a surjective evaluation at 1 onto $K_0$.

The commuting angular derivations act by the induced flat connection on this space of maps, by differentiating values and subtracting the map applied to the angular derivative of the argument. Evaluation at 1 commutes with it. Solve the ordinary flat analytic system locally with an initial value evaluating to 1, away from poles of its finitely many matrix coefficients. When changing angular base points only a finite presentation is needed. Take the connection matrices in a fixed basis, the fixed finite cyclic generators and relations, the polynomial identities to be projected, and the generator 1. Represent the Laurent coefficients of these data on a single initial chart and rebuild the formal solution there after shrinking. No map of arbitrary meromorphic germs to another base point is required. For detail when shrinking angular charts, the basis of formal maps can be formed by the finite cyclic steps just described with meromorphic coefficients on a common smaller chart. The leading nonzero coefficients of the finitely many indicial polynomials can be kept away from zero, so on a relatively compact chart their roots are bounded. Avoid zeros of the finitely many nonidentically zero evaluations at the remaining possible integer resonances. In the recursion the other coefficients are formed by field operations and differentiation from Laurent expansions of finitely many meromorphic germs, which can likewise be taken with leading denominators nonzero on a smaller chart. Thus the horizontal combinations define formal series on a common open set. This proves the projection.

Apply this map to every coefficient of the polynomials $V_{\sigma,s}$. The result continues to satisfy (283) in its **demodulated** form
\[
       \big(\partial_r^2+2r^{-1}\partial_r+r^{-2}\Delta_{S^2}
                    +2\sigma i(\partial_r+r^{-1})\big)Y=0 .        \tag{290}
\]
The original coefficients at $s=0$ and the right side of (289) are unchanged. Every nonzero projected solution starts at $r^{-1}$ and has only descending integral powers, with no logs. Indeed a leading $r^\beta P(\log r)$ must have $(\beta+1)P+P'=0$. Hence $\beta=-1$ and $P$ is constant in the logarithm. Further coefficients follow uniquely by the same leading operator and induction. The resulting series has the form
\[
    r^{-1}\big(C+D/r+E/r^2+\cdots\big),\qquad
       D=\Delta_{S^2} C/(2\sigma i),\quad
       E=(\Delta_{S^2}+2)D/(4\sigma i).                             \tag{291}
\]

By (288), $a$ has leading term $irH$ and $a-irH$ has no negative powers of $\tau$. In fact its derivative in $\tau$ is a constant multiple of the log derivative of a Laurent germ with at worst a simple pole, so the assertion follows by Laurent comparison. Also $b$ has order zero since this derivative has zero residue. The right side of (289) thus has order zero with nonzero leading coefficient. In the projected polynomial evaluated at $-a$, a highest nonzero degree $j$ contributes a noncancelable term of order $r^{j-1}$ at generic angles by (291). Therefore $j=1$. For the two signs we can write (absorbing the sign in the new solution)
\[
              V_\sigma=-e^{\sigma(a-irH)}
                           +\sigma a\,Y_\sigma,\qquad
                   Y_\sigma\text{ of the form (291)}.             \tag{292}
\]
All assertions from here through the coefficient comparison require only formal series on a generic angular patch.

### 5. The forward singularity in the two signs

The series $a-irH$ can have no fractional inverse powers. At the first such power the exponential in (292) would contribute a nonzero coefficient. The $Y_\sigma$ starts one order below the constant, and by (282), (291) all other contributions at that power vanish. Write therefore
\[
   a=i\big(rH+f+g/r+h/r^2+\cdots\big),\qquad B_\sigma=-e^{\sigma i f}.
\]
Here $g$ is a scalar coefficient unrelated to the matrix in §3. These coefficients need not be real. In (291) put subscripts $\sigma$ on $C,D,E$. Use $\Delta_S$ for the spherical Laplacian. The constant and the first two inverse powers of (292) give
\[
\begin{split}
 C_\sigma&=\sigma i B_\sigma/H,\qquad
 D_\sigma=\tfrac12\Delta_S(B_\sigma/H),\\
 v_{\sigma,1}/B_\sigma
     &=\sigma i g-f/H+\sigma i H D_\sigma/B_\sigma,\\
 v_{\sigma,2}/B_\sigma
     &=\sigma i h-g^2/2-g/H
          +\sigma i f D_\sigma/B_\sigma+\sigma i H E_\sigma/B_\sigma .
                                                                    \tag{293}
\end{split}
\]

We detail the approach to the forward angle to account for possible branches. The coefficients $f,g,h$ and $B_\sigma$ are algebraic over the field of functions meromorphic on a connected complex neighborhood of the real sphere. Indeed $a$ and $b$ are rational in the prescribed derivative columns with algebraic spatial coefficients. Laurent expansion of the columns uses functions holomorphic on such a neighborhood by (282). A coefficient of a Puiseux expansion of an algebraic spatial function is algebraic over the field of rational angular functions, by applying the polynomial equation successively to the leading and subtracted terms. Rational operations on series of finite lower order and taking a finite root as in (288) preserve algebraicity of each coefficient over this meromorphic field. Only finitely many coefficients are needed. We may continue the simultaneous germs to a generic sector approaching $d$, avoiding the polar and branch sets of finitely many meromorphic polynomials. The complement of these complex proper hypersurfaces is path connected in the connected neighborhood, by small complex detours. The identities (293) and $B_\sigma=-e^{\sigma i f}$ continue along the same path. No continuation of a chosen formal projection is needed; (291) determines all the displayed $Y_\sigma$ coefficients from $C_\sigma$.

Use analytic local tangent coordinates $(s,st)$ at $d$, for example the first two direction cosines in a frame with third vector $d$, with $t$ in a small disk about a generic real value. Then $H\sim s^2(1+t^2)/2$. In these coordinates $f,B_\sigma$ have convergent Puiseux expansions in $s$ with analytic coefficients in $t$, uniformly on a smaller disk. To see this, clear denominators, use square-free equations and avoid the finitely many exceptional leading directions of the leading coefficients and discriminants. These then have only powers of $s$ times units on the product neighborhood. The branches become single valued after a finite power substitution in $s$, since the punctured product has cyclic fundamental group, and the elementary polynomial root bound gives at most a pole. The same conclusions apply to the chosen simultaneous determination. The function $f$ cannot have a pole because its exponential also has at most a pole. Thus $f$ has a finite limit $f_0(t)$ and $B_\sigma$ has nonzero limit.

One subtlety is that bounded Puiseux expansions alone might leave an angle-dependent limit. We remove this possibility by using the **algebraic differential of $a$**. In §3 the one-form $da$ is algebraic over the spatial function field. Its angular coefficients at order zero show that $df$ is algebraic over the rational angular field. This alone does not guarantee a constant limit. We use also that $f$ and $e^{if}$ are both algebraic over meromorphic functions **before** the substitution $(s,st)$. Taking the lowest nonvanishing common order in a meromorphic polynomial for each shows that the limiting $f_0(t)$ and $e^{if_0(t)}$ are algebraic over $\mathbb C(t)$: the leading coefficients are polynomial in the slope after clearing analytic denominators. Hence $f_0$ is constant. Otherwise on a common completed algebraic curve the differential $i\,df_0$ has a pole of order greater than one while the logarithmic derivative of the second function has only simple poles. In fact this last argument alone suffices without the algebraicity of $da$.

It follows that each positive order angular derivative of order $j\le4$ of $B_\sigma$ is $o(s^{-j})$. Here derivatives are in the nonsingular tangent chart, since differentiating the convergent Puiseux series in $(s,t)$ costs at most one power of $s$ per ordinary derivative and the leading coefficient is constant. In particular
\[
 \frac{D_\sigma}{B_\sigma}=H^{-2}+o(H^{-2}),\qquad
 \frac{E_\sigma}{B_\sigma}=\frac{2}{\sigma i}H^{-3}+o(H^{-3}).       \tag{294}
\]
Indeed $\Delta_S H=2(1-H)$, $|\nabla_S H|^2=H(2-H)$, so
$\Delta_S H^{-1}=2H^{-2}$ and $\Delta_S H^{-2}=8H^{-3}-2H^{-2}$. Terms differentiating $B_\sigma$ have the indicated lower orders by the product rule.

Both left sides in the last two lines of (293) are bounded by (282). Multiply the first of those lines by $H$ and use (294) for both signs. Adding and subtracting gives $f=o(1)$ and $Hg=-1+o(1)$. Now multiply the second line by $H^2$ and **add the two signs**. The unknown $h$ cancels exactly. For each sign the other terms tend to
\[
                         -\tfrac12+1+0+2=\tfrac52 .
\]
The left side tends to zero. This contradiction excludes every Zariski-dense analytic wall patch as claimed. In particular the unit plane, the opposite signs of the actual fields, the absence of a constant term in (282), and the regular angular expansion through $d$ have all been used.

### 6. Returning to the entire smooth wall

For completeness we explain why no assumption on the singular locus of the spatial differential system is necessary. In a smooth graph chart over a disk write the height as $b_0(y)$ and the exceptional algebraic hypersurface as $P(y,b_0(y))=0$ in graph coordinates. Take a real polynomial. If this holds throughout, the chart is already algebraic. Otherwise take an interior point where $P\ne0$. On a neighborhood of that point there is a nonzero polynomial relation $Q(y,b_0(y))=0$ by §§1–5. Restrict to each straight line through that point except directions for which $Q$ becomes the zero polynomial in the line variable and the free height. These directions have empty interior. On the whole line interval in the disk we claim the relation continues.

Indeed the maximal interval containing the initial point on which the height is real analytic and satisfies $Q$ cannot have an endpoint interior to the disk. At such an endpoint the one-sided algebraic branch is smooth, so extends analytically across by the Puiseux argument in [no-enclosure.md](no-enclosure.md) §3. Along this analytic continuation $P$ has finite vanishing order, since it was nonzero at the initial point. The smooth actual height has the same jet, so on a short punctured interval beyond the endpoint $P$ is nonzero. There the wall is analytic and locally algebraic. Choose a polynomial relation on a subpatch there and restrict to the line. Even if that polynomial vanishes identically as a polynomial on the line times the free height, divide out the maximal common power of the transverse linear equation before restricting. The resulting identity holds by continuity. It gives an algebraic branch along the line, continuing along the short punctured interval by analyticity. Its smooth limit again makes it analytic through the endpoint. The two analytic extensions have matching jets, so coincide, contradicting maximality. This proves the claim.

Continuity in the line direction gives $Q=0$ on the whole disk. Compactness yields one nonzero polynomial on the full wall by multiplication. Smooth graphs satisfying polynomial equations are analytic by the line-series argument of [no-enclosure.md](no-enclosure.md) §3. This completes the author proof.

**Limit.** This eliminates nonalgebraic walls for this differential class of radiation. It does not prove that the physical radiation of a general obstacle has finite differential rank, and does not exclude two algebraic walls. The preceding finite-center theorem has a different conclusion for a more special representation. Both restrictions must be observed separately.

### 7. Direct test on the full angular column

The rank condition has an equivalent formulation on measured data. In any rational angular chart, the far column has finite differential rank if and only if the scattered wave does near infinity. In particular, the exclusion proved above applies to **all D-finite far columns**, not just columns for which a finite spatial realization has already been supplied. Here a D-finite germ means its derivatives over all multiindices span a finite-dimensional space over the rational functions of the chart coordinates. A rational regular chart of the frequency sphere is used on a nonempty open patch. Analyticity propagates its polynomial identities.

We provide details for this step. The following elementary rules for analytic functions will suffice.

* Algebraic substitution preserves finite rank on regular substitution germs with full target rank. Indeed differentiate a finite derivative basis by the chain rule over a finite algebraic extension and restrict scalars. Products are handled by products of basis elements. A function is D-finite exactly when it satisfies a nonzero scalar linear ordinary differential equation in each one of its separate variables, with polynomial coefficients in all variables. For sufficiency, differentiate these equations and reduce any index reaching the highest pure order in some variable to derivatives of strictly smaller total order over the rational field. Thus analytic restriction of a D-finite function to a coordinate hyperplane preserves D-finiteness: in each remaining equation divide out the maximal common power of the defining coordinate before evaluating. The same applies to each fixed derivative.
* Consider integration in one variable $w$, with all other variables denoted by $x$ of length $n$. For D-finite $f$ in these $n+1$ variables there is, for each $x_i$, a nonzero operator
\[
                       \sum_{j=0}^J \partial_w^j L_j(x,\partial_{x_i})
\]
annihilating $f$, with polynomial coefficients and no occurrence of the coordinate $w$ in them. Indeed all monomials in $x,\partial_{x_i},\partial_w$ of total degree at most $M$ acting on $f$ are linear combinations of a fixed finite derivative basis with numerators of degree $O(M)$ after multiplying by the $M$-th power of a fixed common polynomial denominator. This follows by induction differentiating the basis and the denominator. The bound on the dimension over constants is $O(M^{n+1})$ whereas the operator count is of order $M^{n+2}$. Use the operators in normal order.
* Remove a common power of $\partial_w$ on the left. The reduced operator, with $L_0\ne0$, then gives on $f$ a polynomial in $w$. For an integrand decaying exponentially at positive infinity with all the derivatives in use, this polynomial is zero. For a closed contour no vanishing of this polynomial is required. If the removed power was positive, call the polynomial $P$. Integrating the reduced identity around the circle gives zero on the right since $\oint P\,dw=0$. Every positive derivative on the left also integrates to zero by single-valuedness. Hence the circular integral satisfies the nonzero equation $L_0$. For integration over a half-line with lower endpoint zero the positive derivatives give finite sums of lower-endpoint derivatives if the integrand is analytic there. They are D-finite by the first rule. An annihilating scalar operator in $x_i$ for that sum composed on the left gives the desired nonzero homogeneous equation. These rules require absolute convergence and differentiation under the integral, checked next.

Use the normalized $k=1$. The FF4 column $F$ extends to $\omega\cdot\omega=1$ as an entire function there bounded by $C e^{C|\omega|}$ by compact Green representation. The passage from $v$ to $F$ follows by multiplying by $4\pi r e^{-ir}$, substituting inverse radius and angular coordinates, and setting inverse radius to zero using (282) and the first rule.

For the reverse passage put
\[
 M(u,s)=\frac1{2\pi}\int_0^{2\pi}
 F\left(su+\sqrt{1-s^2}\,(e_1(u)\cos\theta+e_2(u)\sin\theta)\right)
             \,d\theta ,
\]
with a local analytic algebraic orthonormal frame in the tangent plane. For the circular integral take $w=e^{i\theta}$ and the density $dw/(2\pi i w)$. The integrand with its factor $1/w$ is single valued in $w\ne0$ on each chosen square-root branch. Its substitution into the frequency quadric has generic rank two, already at fixed real $u$ by varying $s,w$. Thus it is D-finite on regular open charts by the first rule. The differential equations then hold by continuation for the full contour. The contour estimates are local on compact parameter sets, and odd powers of the square root disappear under averaging. Hence $M$ is entire in $s$ and D-finite in $(u,s)$. On bounded complex angular charts near real $u$ it has the bound $Ce^{C|s|}$, including each fixed derivative on smaller charts by Cauchy estimates.

For real $r$ sufficiently large we have exactly
\[
             V(ru)=\frac{1}{4\pi}\int_0^\infty
                               e^{-rt} M(u,1+it)\,dt .              \tag{295}
\]
To prove it, the right side has a convergent Laurent expansion with coefficients $i^j\partial_s^j M(u,1)/(4\pi)$ at $r^{-1-j}$. Termwise integration follows from the entire exponential bound and Cauchy estimates with radii proportional to $j$, bounding derivatives by a geometric progression uniformly on smaller angular patches. The spherical Laplacian in $u$ on $M$ equals $\partial_s((1-s^2)\partial_s M)$. Indeed on real $-1<s<1$ the averaging operation is equivariant under rotations, hence commutes with the sum of squares of the three rotation generators. In polar coordinates with axis $u$ the azimuthal derivative integrates to zero and the remaining spherical Laplacian is the displayed operator. Continue in $s$. At $s=1$ its $j$-th derivative gives
\[
      (\Delta_S+j(j+1))\,\partial_s^j M(u,1)
                      =-2(j+1)\partial_s^{j+1}M(u,1).
\]
Thus the two convergent expansions satisfy exactly the same recurrence (290) and have the same first term by FF4. This proves (295). The integrand on the right and its fixed derivatives have exponential decay for $r$ in a small complex neighborhood of any sufficiently large positive value, and are analytic through $t=0$. The integration rules now prove D-finiteness in $r$ and the two angular coordinates. Multiplication by $e^{ir}$ and local algebraic change of coordinates give the spatial assertion.

This test concerns the entire column as an analytic germ, with no finite degree cutoff. For example an angular function built from algebraic substitutions, exponentials of algebraic functions and products of one-variable linear special-function solutions can be tested this way whenever the stated regularity and finite-rank rules apply. The theorem still permits an arbitrary algebraic physical wall. No passage from approximating D-finite columns to the rank condition on a limit is valid here.
