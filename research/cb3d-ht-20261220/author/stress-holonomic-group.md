# Does one prescribed unit plane and its complete complex far field determine every legal three-dimensional sound-soft material?

## Author-side checks of the group argument in [holonomic.md](holonomic.md), §§1–3 through (289)

This check takes the finite spatial differential rank assumption and, for the contradiction argument, the existence of a Zariski dense analytic wall germ. I find a correct route through (289) under those assumptions. There is one literal issue about the word “largest” below. The correction uses connectedness already specified in the next sentences of the draft. In fact the scaling degree in (287) can be taken to be $+1$. This note leaves the later formal projection, the eventual contradiction and the global wall conclusion outside its scope. It is an internal countercheck.

### A. Physical germs and the choice of algebraic base

* Start with the positive determination of $r$ and choose each derivative basis over $\mathbb C(x,r)$, including its zeroth entry. Conjugate Taylor coefficients define the second holomorphic germ at a real point. Both columns are nonzero since the pure plane never vanishes and the physical scattered field equals its negative on the wall. The scalar Helmholtz row identity and flatness follow from independence over this initial field. Those matrix identities persist under all later finite extensions, even if there is then a dependence. A fundamental matrix can contain the chosen column since a nonzero solution vector cannot vanish at an ordinary point of a first order system.
* The spherical representation gives a convergent expansion of each demodulated field in $t=1/r$ near $0$. Spatial derivatives preserve this meromorphic class by $\partial_{x_j}=-u_j t^2\partial_t+t\,(\nabla_{S^2})_j$. An algebraic dependence of $T$ over any algebraic extension of the physical derivative field descends by transitivity of algebraicity. Clear denominators. At least one coefficient remains nonzero along some generic real ray off $d$, since otherwise that coefficient vanishes on a real open set. On this ray a nonzero polynomial over meromorphic germs cannot annihilate $\exp(iH/t)$. For example, divide by its highest occurring exponential and let $t\to0$ along a direction of positive real exponential growth. Its top coefficient has finite order while every other term becomes exponentially small. This proves the required independence for the stipulated outgoing field. It would be unwarranted to assume the same independence over arbitrary auxiliary fundamental columns.
* At an ordinary wall point the system continues the actual germs from their own fluid. The real-analytic root argument in [one-patch.md](one-patch.md) §1 applies to a nontrivial real component of the continued total. In that argument the leading homogeneous harmonic $H_0$ vanishes on the tangent plane and cannot have $\partial_n H_0$ identically zero there by the harmonic recursion. Convergence on an arc and the interpolation estimate give an analytic Taylor graph. If a smooth graph with the same Taylor series departs on open sets accumulating at the base point, the analytic quotient by the Taylor graph has zero Taylor series on that graph, contrary to the nonzero leading normal derivative. This also treats critical points.
* All algebraic choices can be made finitely. Use the prime relations after adjoining an algebraic closure of the spatial function field to the full germ field inside an algebraic overfield. Descend finitely many generators of this prime ideal to a finite cover. Choose compatible local branches at ordinary points of the dense wall. Repeat for the wall closure if needed, choosing a geometric component followed by the wall germ. Geometric irreducibility of the full generic fiber persists. The transcendence degree of the full matrix over the spatial field is unchanged by any finite extension. A branch choice on this cover cannot force a further dimension loss. Base exceptional loci can be avoided because the wall germ projects densely.

### B. Torsor and differential rank

There is a direct check of the constant right action. Write $P$ for the full algebraic closure of the graph in the invertible block matrices over the finite cover. Restrict the base to the regular open where the relations and their differentiated ideal presentations are regular and generic fiber properties hold. Parallel transport from $x_0$ to $x$ carries the whole relation fiber to the next fiber by left multiplication by $Y(x)Y(x_0)^{-1}$. Indeed the generators evaluated along any transported point satisfy a homogeneous linear system, and reverse transport gives the converse. Given a point in $P_{x_0}$, write it as $Y(x_0)g$ for a constant invertible block matrix $g$. Then $Y(x)g\in P_x$ on a full open germ. Density gives $Pg\subset P$ and irreducibility and dimension give equality. Conversely any constant stabilizer takes $Y(x_0)$ into $P_{x_0}$. The stabilizer is algebraic, as preservation of all relations under $g$ and $g^{-1}$ is an intersection of closed conditions. Thus it acts simply transitively on each of these fibers. Fiber irreducibility gives connectedness. This also proves constancy without requiring a choice of specialized generators for the stabilizer.

Over the geometric spatial field a point of $P$ gives a homogeneous space description of its prescribed column orbit. The positive difference of one between the two transcendence degrees with and without $T$ is the dimension of $J_v/J$, by the orbit dimension formula. The scalar character maps this quotient onto $\mathbb G_m$ with trivial kernel, so the orbit is a product. Decay makes $VV^*-1$ a nonzero function on the derivative orbit. Its vanishing and the consequent unique value of $T$ cost at least two dimensions, also after pullback to $P$ since the orbit fibers have constant dimension.

For the wall closure $W$ set $F=\mathbb C(W)$ and embed it in the meromorphic field $\mathcal M$ of the two complex wall parameters. Compute $\Omega$ with **algebraic Kähler differentials over $\mathbb C$**. Ordinary analytic pullback of every entry to the wall would give zero. Let $\eta_j$ be a basis sublist of the entries as algebraic forms and write an entry as $\sum f_j\eta_j$. Differentiate in the algebraic exterior algebra first. Flatness gives $d\Omega=-\Omega\wedge\Omega$. Each wall derivation $D_i:F\to\mathcal M$ kills every entry by contraction, so contraction of the differentiated relation yields
\[
 \sum_j D_i(f_j)\eta_j=0
 \quad\text{in }\Omega^1_{F/\mathbb C}\otimes_F\mathcal M.
\]
Independence persists under this field extension. Both derivatives kill each $f_j$, hence $f_j\in\mathbb C$. Writing $\Omega=\sum Z_j\eta_j$ therefore gives constant matrices. Modulo their span the structure equation and independence of the wedges give $[Z_i,Z_j]\in\operatorname{span}_{\mathbb C}\{Z_\ell\}$. The two ordinary derivatives are independent on the spatial coordinates and annihilate the sublist. This proves (285).

### C. A dense proper Lie subalgebra

The sparseness hypothesis of the group-theoretic theorem in [Blázquez-Sanz, Casale, Freitag and Nagloo, §3](https://arxiv.org/pdf/2102.03384#page=12) cannot simply be presumed here. The following checks handle the dense case directly.

1. Take an algebraic section $S$ through the smooth open of $W$ after finite extension. A point of that open in the geometric generic fiber suffices. If the algebraic envelope is $L$, then on the full spatial germ
\[
 (Y^{-1}S)^{-1}d(Y^{-1}S)=S^{-1}(dS-AS)\in\operatorname{Lie}L.
\]
Thus $Y^{-1}S\in g_0L$ locally, whence $Y\in SLg_0^{-1}$. Proper $L$ is impossible by geometric generic density. The adjoint stabilizer of $\mathfrak h$ contains the dense connected analytic subgroup, so $\mathfrak h$ is an ideal. Its analytic subgroup acts trivially on $\mathfrak g/\mathfrak h$ by the vanishing derivative of this representation there. Algebraic density extends triviality to $G$, giving $[\mathfrak g,\mathfrak g]\subset\mathfrak h$.
2. Work over the algebraically closed spatial field $K$. Translate the geometric generic fiber of $W$ to contain the identity and project to $G/D$, where $D$ is the connected derived group. The invariant forms annihilating the image $H_{\rm ab}$ of $\mathfrak h$ vanish on the image in the sense of relative differentials over $K$. They vanish on products of that image with its inverse by additivity. The closures of the successive products are increasing irreducible varieties. Once the dimensions stabilize, equality at a step implies stabilization at every later step by continuity of translation. The stable closure is a connected algebraic subgroup. Pullback by the dominant product map is injective on rational differentials in characteristic zero. Thus the Lie algebra of this subgroup lies in $H_{\rm ab}\otimes K$.
3. The relevant object is the largest **connected** algebraic subgroup with this Lie constraint. Write $G/D=\mathbb G_a^u\times\mathbb G_m^v$. Jordan components of elements of an algebraic subgroup lie in the subgroup, so it splits into its pure additive and torus parts. The largest connected possibility is the product of the vector group $H_{\rm ab}\cap\mathbb C^u$ and the subtorus with cocharacter lattice
\[
 \{n\in\mathbb Z^v:(0,n)\in H_{\rm ab}\}.
\]
This lattice is saturated. Both factors are constant and the construction still bounds every connected candidate after extension to $K$. A smaller vector subspace over $K$ could initially vary with the spatial variables.
4. For a concrete stress test take $G=\mathbb G_a^3\times\mathbb G_m$ and the Lie subspace $(x,y,z;z)$. Its analytic subgroup $(x,y,z;e^z)$ is Zariski dense by exponential-polynomial independence. The largest connected possibility is $(x,y,0;1)$, inside which lines $x=\lambda y$ with nonconstant $\lambda\in K$ are allowed by the Lie condition alone. Adjoining any $\mu_N$ in the torus does not change the tangent space. No largest unrestricted algebraic subgroup exists, since inclusion of all $\mu_N$ would force the whole torus. The draft already specifies connectedness at the end of the paragraph. It would be precise to insert “connected” at the first occurrence of “largest” too.
5. The preimage $L_0$ is connected since both the kernel $D$ and the image are connected. Equality of $\operatorname{Lie}L_0$ with $\mathfrak h$ would contradict its full algebraic envelope and (285). Hence
\[
 n-q-1\le n-c=\dim W_x\le\dim L_0\le n-q-1 .
\]
The geometric generic fiber is closed in the coset of this connected group and has full dimension there. This proves the equality of fibers in (286). All these finite algebraic data spread to an open subset of the cover. In particular the original wall germ meets the locus on which the equality is valid.

### D. The scaling character is primitive

The product $L_0J$ is closed normal because it is the inverse image of a subgroup in the commutative quotient. The codimension of the projected coset in $G/J$ equals
\[
 \dim G-\dim J-\dim L_0+\dim(L_0\cap J)=\dim C .
\]
It is at least two by the two actual wall equations. There is a stronger stabilizer identity
\[
                  J_v\cap (L_0 J)=J.
\]
Indeed if $j_v=\ell j$ with $\ell\in L_0$, $j\in J$, then $S j_v$ and $S\ell$ have the same prescribed columns, so $S j_v$ satisfies (284). It has the two derivative columns of $S$. The first equation fixes $T$ uniquely since $V\ne0$ there. Thus $j_v$ fixes $T$ as well. The reverse inclusion is immediate. Consequently $J_v/J\cong\mathbb G_m$ maps **injectively** into $C$. Denote the image by $K_T$.

For $Y=Sg$ the projection of $g^{-1}dg$ to $\operatorname{Lie}C$ lies on a constant line by (286), with an algebraic differential as scalar coefficient. Generic density prevents any nonzero additive homomorphism or nontrivial character from having constant evaluation. Thus the additive dimension is at most one. For a character $\chi$ of $C$ of weight $m$ on $K_T$, the function $\chi(z)/T^m$ on the geometric fiber is invariant under $J_v$. It is rational in the derivative columns by descent to their orbit. For instance the graph over the orbit projects generically one-to-one and is birational in characteristic zero. The same applies to every additive coordinate because $\mathbb G_m$ has no nonzero homomorphism to $\mathbb G_a$. Use these expressions meromorphically on the full germ. Evaluations on the wall use the regular group coordinates, avoiding a possible vanishing denominator of a rational expression.

Take a path in the connected own exterior avoiding $0$ and reaching infinity. Local complex detours past algebraic branch loci can be taken inside a chain of physical analytic neighborhoods of the path, retaining the physical determinations and positive $r$ on the real path. At a generic angular chart off $d$ a sector at $t=0$ suffices to follow the finitely many algebraic functions. The nonzero rational factors then have finite leading order in a common Puiseux parameter by (282). The radial log derivative with respect to $t$ for a nonzero weight is
\[
              -i m H t^{-2}+O(t^{-1}).
\]
Such a character exists since $K_T$ is a torus. A character of weight zero has radial log derivative $O(t^{-1})$. Constant proportionality of the full differential forms would force its differential to vanish, so this character must be trivial. Restriction on characters is injective into $\mathbb Z$. Hence the torus rank is one, and $\dim C\ge2$ forces additive dimension one. By the injectivity of $J_v/J\to C$, a generating character has weight $\pm1$, since the power map of any larger absolute degree has a nontrivial kernel. Invert the generator if necessary to obtain $m=1$.

### E. The polynomial displacement acts at fixed parameter

With $m=1$ normalize the additive coordinate by $da=d\log\chi(z)$. At a point of the wall $g\in L_0$ and both coordinates have their identity values. Thus $\chi(z)=e^a$ on the full germ. In particular $b=e^{a-irH}$.

For the asserted unipotent lift one can verify the Jordan argument directly. Lift unit additive speed with zero torus speed to $X\in\mathfrak g$ and write $X=X_s+X_n$ with commuting semisimple and nilpotent parts. Both exponentials belong to $G$. Indeed in a basis diagonalizing $X_s$, a regular relation evaluated on $\exp(tX_s)\exp(tX_n)$ is a finite sum $\sum_\lambda P_\lambda(t)e^{\lambda t}$ with distinct $\lambda$. Vanishing forces every $P_\lambda=0$ by repeated constant-coefficient differentiation eliminating the other terms. Varying the semisimple time independently therefore preserves the relation. The Zariski closure of the semisimple exponential is a torus and maps trivially to additive coordinates. The nilpotent exponential $l(s)$ is polynomial and maps trivially to every multiplicative character, including the $T$ block. It has the required additive speed.

At fixed $s$ the columns of $Yl(s)$ satisfy the original differential system. At each spatial point specialize $s=-a(x)$ and then multiply on the right by an element of $J_v$ of scalar weight $e^{-a(x)}$. The resulting matrix lies in $SL_0J$. Its derivative columns are those after the polynomial displacement and its scalar block is $Te^{-a}$. The wall equations therefore give
\[
             V_{+,-a}=-e^{a-irH}=-b,\qquad
             V_{-,-a}=-e^{-a+irH}=-b^{-1}.
\]
Only the fixed-parameter polynomial coefficients have been shown to solve the scalar equations. This verifies (289) without applying a Helmholtz operator to the pointwise choice of parameter or assigning an outgoing condition to auxiliary columns.
