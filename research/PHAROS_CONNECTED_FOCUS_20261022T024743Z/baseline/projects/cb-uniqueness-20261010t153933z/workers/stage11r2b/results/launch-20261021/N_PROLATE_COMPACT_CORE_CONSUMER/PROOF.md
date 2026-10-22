# Complete author proof of the conditional prolate consumer

AUTHOR_UNVERIFIED. All new arguments below are internal steps of the one
theorem in STATEMENT.md. They are not separately accepted facts.
The exact reviewed historical inputs retain their original scope;
the native input is fact \(f0504a2b98a31670\), parts 2 and 4.
There is no invocation of an unproved perturbed-field forward theorem.

## 1. Exact energy capacity with focal length fixed

Use the notation of the statement. For \(\xi>1\) put
\[
 a(\xi)=\sqrt{\xi^2-1},\qquad
 \ell(\xi)=\log\frac{\xi+1}{\xi-1}.
 \tag{13}
\]
The coordinate map \(X\) is a real analytic diffeomorphism
\((1,\infty)\times S^2\to\mathbb R^3\setminus\Sigma\).
Here are explicit inverse formulas and the required metric facts.
With \(y=x-c\), \(r_\pm=|y\mp fd|\), one has
\[
 \xi=(r_++r_-)/(2f),\qquad
 \eta=\frac{y\cdot d}{f\xi}=\frac{r_--r_+}{2f},\qquad
 \omega=\frac{y-(y\cdot d)d}{f\sqrt{\xi^2-1}}+\eta d.
 \tag{14}
\]
For \(x\notin\Sigma\), strictness in the triangle inequality gives
\(\xi>1\). Squaring the focal distances gives
\(|y_\perp|^2=f^2(\xi^2-1)(1-\eta^2)\); hence \(|\omega|=1\).
Conversely, for real \(X(\xi,\omega)\),
\(r_\pm=f(\xi\mp\eta)>0\), which proves both inverse identities.
All denominators are nonzero off \(\Sigma\). These formulas prove
analyticity and nonsingular differential at every real point,
including both portions of the axis outside \(\Sigma\).

For a tangent angular variation \(d\omega\), differentiation of (2)
gives \(\partial_\xi X\cdot d_\omega X=0\), since
\(a'a=\xi\) and \(\omega\cdot d\omega=0\). Also
\[
 |\partial_\xi X|^2
       =f^2\frac{\xi^2-\eta^2}{\xi^2-1},\qquad
 dx=f^3(\xi^2-\eta^2)\,d\xi\,d\omega .
 \tag{15}
\]
For example the latter follows by using \((\eta,\phi)\) away from
the two poles and computing the three mutually orthogonal scale
factors; \(d\omega=d\eta\,d\phi\). The resulting smooth volume
identity extends through real pole charts, and the poles have
zero angular area. Thus for a smooth real test \(\varphi\), its
gradient energy on \(\xi>b\) is at least its radial contribution
\[
 f\int_{S^2}\int_b^\infty
        (\xi^2-1)|\partial_\xi(\varphi\circ X)|^2\,d\xi\,d\omega .
 \tag{16}
\]
Equality holds for functions depending only on \(\xi\), because
all angular derivatives vanish. The omitted angular quadratic
form is nonnegative; no sign estimate has been discarded.

If \(\varphi\in C_c^\infty\) is admissible for \(K_b\), then
\(\varphi(X(b,\omega))\geq1\) for every real \(\omega\), and its
restriction to every increasing \(\xi\)-ray vanishes for large
\(\xi\). Weighted Cauchy–Schwarz gives
\[
 1\leq
 \left|\int_b^\infty\partial_\xi(\varphi\circ X)\,d\xi\right|^2
 \leq
 \left(\int_b^\infty(\xi^2-1)|\partial_\xi(\varphi\circ X)|^2\,d\xi\right)
 \left(\int_b^\infty\frac{d\xi}{\xi^2-1}\right).
 \tag{17}
\]
The last integral is \(\ell(b)/2\). Integrating (17) over the sphere
and using (16) proves the lower bound \(8\pi f/\ell(b)\) in (5).

For the reverse inequality, fix \(b'>b\) and \(T>b'\), and define
a compactly supported real Lipschitz function on physical space by
\[
 v_{b',T}(x)=
 \begin{cases}
 1,&\xi(x)\leq b',\\
 [\ell(\xi(x))-\ell(T)]/[\ell(b')-\ell(T)],
                                      &b'<\xi(x)<T,\\
 0,&\xi(x)\geq T.
 \end{cases}
 \tag{18}
\]
It is constant near \(\Sigma\), so the nonsmoothness of \(\xi\) on
that segment causes no regularity problem. It is Lipschitz across
the two smooth level surfaces and belongs to \(H^1(\mathbb R^3)\).
Since \(\ell'(\xi)=-2/(\xi^2-1)\), (15) gives exactly
\[
 \int|\nabla v_{b',T}|^2
 =\frac{16\pi f}{[\ell(b')-\ell(T)]^2}
              \int_{b'}^T\frac{d\xi}{\xi^2-1}
 =\frac{8\pi f}{\ell(b')-\ell(T)}.
 \tag{19}
\]
Convolve \(v_{b',T}\) with a nonnegative smooth compactly supported
mollifier of integral one and support radius smaller than the
distance from \(K_b\) to \(\partial N_{b'}\). The result is smooth,
compactly supported, and exactly one near \(K_b\); it is admissible
in (1). Jensen's inequality followed by Fubini bounds its gradient
energy by (19). Let \(T\to\infty\) and then \(b'\downarrow b\).
This proves (5), with precisely the normalization (1).

In particular \(\operatorname{cap}_N(K_b)\to0\) as \(b\downarrow1\)
while \(f\) remains fixed. The diameter tends to \(2f\), not to zero.
Furthermore
\[
 |X(\xi,\omega)-c|^2=f^2(\xi^2-1+\eta^2)\leq f^2\xi^2.
 \tag{20}
\]
Consequently a choice (4) puts the entire closed \(K_{b_c}\) in
\(B_{R_c}(c)\) and strictly inside \(E\).
This is an elementary admissible-cutoff proof, so no capacity
formula from an external source is assumed.

## 2. Fixed bounded confocal products inside any supplied small tube

Choose once and for all
\[
 \xi_*<b_-<b_c<\xi_0<b_+<L,\qquad
 I=[b_-,b_+],\qquad K_{\rm w}=X(I\times S^2).
 \tag{21}
\]
These choices precede \(g,H_g,B\). The input shell \(K\) is larger
than \(K_{\rm w}\). All subsequent products lie in the same supplied
\(T_{\tau_+}(K)\); none asks the forward task for a different depth.

First construct the reference physical branches. The two foci have
positive distance from \(K\). For \(z=x+u+iv\) near a point \(x\in K\),
\[
 \operatorname{Re}((z-c\mp fd)\cdot(z-c\mp fd))
       =|x+u-c\mp fd|^2-|v|^2>0
 \tag{22}
\]
when the tube is sufficiently small, uniformly over compact \(K\).
Indeed if \(m\) is its minimum distance to either focus, a distance
less than \(m/4\) makes the right side at least \(m^2-2m(m/4)>0\).
The positive real square-root branch therefore defines holomorphic
\(r_\pm(z)\). Set \(\xi(z)=(r_+(z)+r_-(z))/(2f)\). By further
shrinking the fixed width, \(\operatorname{Re}\xi(z)>1\).
Then the branch of \(a(\xi(z))\) positive on real \(\xi>1\) and the
angular formula (14) are holomorphic. The same squared-distance
identities give \(\omega(z)\cdot\omega(z)=1\). All these branches
commute with conjugation.

Choose \(\tau_{\rm geom}>0\) with these properties on a neighborhood
of \(\overline{T_{2\tau_{\rm geom}}(K)}\). Composing the exact C140
\(W_0\) with \((\xi(z),d\cdot\omega(z))\) defines \(H_0\) there.
It solves the holomorphic Helmholtz equation: on the real open shell
it is the actual C140 continuation and solves that equation; a
holomorphic function vanishing on a real open subset of \(\mathbb R^3\)
vanishes on its complex neighborhood by successive one-variable
identity theorems, then on the connected tube by continuation.
The tube is connected because it is a union of balls along connected
\(K\). This establishes the asserted reference realization.

Now fix any finite \(S>0\) and \(0<\tau_+\leq\tau_{\rm geom}\).
For \(u>0\) put
\[
 \mathcal R_u=\{\xi\in\mathbb C:\operatorname{dist}(\xi,I)<u\}.
 \tag{23}
\]
These are convex radial stadiums. Choose an auxiliary \(s_0>0\)
with \(\overline{\mathcal R_{s_0}}\subset\{\operatorname{Re}\xi>1\}\),
and let \(M_a\) bound \(|a'|\) on that compact set.
There exist \(s,t>0\), as small as needed, such that
\[
 \begin{split}
 &4s<s_0,\qquad 4t<S,\qquad
 b_--4s>\sqrt{1+16t^2},\\
 &f\bigl[(M_a+1)4s\sqrt{1+32t^2}
                    +b_+(4t+8t^2)\bigr]<\tau_+/2.
 \end{split}
 \tag{24}
\]
All left-hand perturbation terms tend to zero with \(s,t\), and
\(b_->1\), so this is possible for every allowed \(\tau_+>0\).
Define, for \(j=2,3,4\),
\[
 \mathcal U_j=\mathcal R_{js}\times Q_{jt},\qquad
 \Omega_j=X(\mathcal U_j),
 \tag{25}
\]
where \(X\) now uses the holomorphic branch \(a(\xi)\).

To verify containment, write \(\omega=u+iv\in Q_{4t}\).
Then \(u\cdot v=0\), \(|u|^2=1+|v|^2\), and
\(|\omega|^2=1+2|v|^2\). For \(e=u/|u|\in S^2\),
\[
 |\omega|\leq\sqrt{1+32t^2},\qquad
 |\omega-e|\leq4t+8t^2.
 \tag{26}
\]
For \(\xi\in\mathcal R_{4s}\), take \(\xi_r\in I\) with
\(|\xi-\xi_r|<4s\). The derivative bound for \(a\) along the
segment gives
\[
 |X(\xi,\omega)-X(\xi_r,e)|
 \leq f\bigl[(M_a+1)4s\sqrt{1+32t^2}
                   +b_+(4t+8t^2)\bigr]<\tau_+/2.
 \tag{27}
\]
The non-strict version holds on the compact closures. Hence
\(\overline{\Omega_4}\Subset T_{\tau_+}(K)\).

These images really are physical coordinate domains. Put
\(\eta=d\cdot\omega\). On \(\mathcal U_4\),
\(\operatorname{Re}(\xi\pm\eta)>0\) by (24), because
\(|\operatorname{Re}\eta|\leq\sqrt{1+16t^2}\). Algebra gives
\[
 (X(\xi,\omega)-c\mp fd)^2=f^2(\xi\mp\eta)^2.
 \tag{28}
\]
Since the physical roots from (22) have the branch with positive
real part, they equal \(f(\xi\mp\eta)\). The inverse (14) therefore
recovers exactly \((\xi,\omega)\) on \(\mathcal U_4\).
It is a holomorphic inverse, and differentiating this identity
gives full rank. Thus \(X\) is biholomorphic on these products, their
images are open, and
\[
 K_{\rm w}\subset\Omega_2,\qquad
 \overline{\Omega_2}\Subset\Omega_3,\qquad
 \overline{\Omega_3}\Subset\Omega_4.
 \tag{29}
\]
The products are bounded and conjugation invariant. Each \(Q_t\)
is connected: the path
\(\lambda\mapsto\sqrt{1+\lambda^2|v|^2}\,e+i\lambda v\)
joins \(\omega=u+iv\) to \(e\) within \(Q_t\), and \(S^2\) is
connected. The complex Jacobian obstruction \(\xi^2-\eta^2=0\)
is excluded by (24), without deleting either real axis.
No global physical chart on \((\mathbb C\setminus[-1,1])\times Q\)
is claimed.

## 3. The exact reference quotient, multiplicities, and all axis fibers

We state exactly the historical C140 input being consumed. Its original
candidate is fixed at commit c7189317c2cfe897a3077d80c41489dd2d02114f,
PROOF.md SHA-256
9b4775f1e4686342413c0a66ff64f125f1975741fb7b32bdca86d1969252b5c0.
The actual correct review is run 20261015T114133Z_bedc304362fe,
archived at fd8d23eb97c6070b1a60b23fe233238d9f388389.
These originals and their bindings are included unchanged in sources/C140/.

Write \(q=kf\), \(\theta_0=kd\cdot c\), and
\(\Omega=\mathbb C\setminus[-1,1]\).
C140 Lemma 4.1, original lines 359–421, provides the full sum
\[
 S_{\rm out}(\xi,\eta)=\sum_{n\geq0}I_n(\xi_0)r_n(\xi)S_n(\eta),
 \qquad W_0(\xi,\eta)=e^{iq\xi\eta}-S_{\rm out}(\xi,\eta).
 \tag{30}
\]
Here \(S_n\) are that source's complete real normalized angular
spheroidal modes for the original axial plane, \(I_n\) its actual
plane coefficients, and \(r_n\) its outgoing radial modes normalized
at the reference wall. The inherited assertion includes normal
convergence with every fixed mixed derivative on every compact subset
of \(\Omega\times\mathbb C\), the real homogeneous Helmholtz equation
on all \(\mathbb R^3\setminus\Sigma\), whole-wall identity
\(W_0(\xi_0,\eta)=0\) for all complex \(\eta\), and actual exterior
identification (8), including full outgoing radiation. No truncated
series is used.

The carrying part of C140 Lemma 5.3, original lines 592–618, says more
than its last equality: every nonconstant common holomorphic curve
germ of \(W_0,W_0^\sharp\) through a point with real \(\xi=b>1\)
is carried by a closed connected pure analytic curve on which
\(\xi\equiv b\). Its nonconstant angular projection then forces the
whole layer to vanish, and the separate C048(A) whole-confocal-layer
exclusion yields \(b=\xi_0\). The proof uses Lemmas 5.1–5.2 with all
slit ends, ramification and local branches retained, not proper global
projection or simple zeros. Its hypothesis puts no reality condition
on the initial \(\eta\).

Define on \(\Omega\times\mathbb C\)
\[
 R_0(\xi,\eta)=\frac{W_0(\xi,\eta)}{\xi-\xi_0},\qquad
 R_0^\sharp(\xi,\eta)=
                   \frac{W_0^\sharp(\xi,\eta)}{\xi-\xi_0}.
 \tag{31}
\]
The whole-wall identity makes the apparent poles removable, jointly
holomorphically. A local radial integral gives the extension across
\(\xi=\xi_0\), agreeing with division away from it.

We will use the following elementary Cauchy argument twice. If the
actual sound-soft field on the connected smooth own exterior of a
bounded obstacle has zero normal trace on an open wall patch, extend
that field by zero across a smaller patch. Its zero Dirichlet trace
makes the extension \(H^1\). Green's formula against a compactly
supported smooth test shows that its distributional Helmholtz equation
has no interface term, since both Cauchy traces are zero. Multiplying
the extension by \(e^{kv}\), with an auxiliary real variable \(v\),
produces a distributionally harmonic function in four real variables.
Weyl's lemma and harmonic analyticity make the extension real analytic.
It vanishes on the open material side, hence in a whole neighborhood.
Unique continuation in the connected own exterior would give zero
everywhere, contradicting \(U=p+O(|x|^{-1})\), \(|p|=1\).
This is also the explicit actual-field argument in C140 lines 659–666.
It requires no wall analyticity or uniform competitor estimates.

The entire function \(R_0(\xi_0,\eta)=\partial_\xi W_0(\xi_0,\eta)\)
is not identically zero. Otherwise the complete reference wall would
have zero value, zero angular derivatives, and zero radial derivative.
The coordinate inverse (14) shows that the physical gradient would
vanish there: the radial vector is transverse to a level surface and
the angular derivatives span its tangent plane. The reference field
is the actual exterior field, so the preceding Cauchy argument gives
a contradiction. This proves generic multiplicity one along the
known divisor, while allowing higher multiplicity at individual points.

At each \((b,\eta_*)\) with real \(b>1\), the common-zero germ of
\(R_0,R_0^\sharp\) is empty or zero dimensional. Indeed, a nonisolated
common zero in a complex surface supplies a nonconstant parametrized
common curve germ. The exact local analytic-set assertion is C140
Lemma 5.1's stated input (C139 §2.2): a proper analytic subset of a
complex surface has finitely many local parametrized curve branches,
including ramified ones. On each branch of one nonzero defining
function the second either vanishes identically or has an isolated
zero; if all restrictions were isolated there could not be a
nonisolated common zero. The defining pair here is proper because
the reference field is not identically zero.

Such a common curve for (31) is also one for \(W_0,W_0^\sharp\).
The carrying C140 result forces its entire carrier to
\(\xi\equiv\xi_0\). A nonconstant parametrized curve with that radial
coordinate has nonconstant \(\eta\), with an open image. It would
force \(R_0(\xi_0,\eta)\equiv0\) by the one-variable identity
theorem, contradicting the preceding paragraph. This proves the
claimed zero dimensionality, at arbitrary critical or multiple zeros
as well as regular ones.

On \(\Omega_4\), using its actual inverse coordinates, let
\[
 s_0(z)=\xi(z)-\xi_0,\quad
 P_0=H_0/s_0=e^{i\theta_0}R_0(\xi,d\cdot\omega),\quad
 Q_0=H_0^\sharp/s_0=e^{-i\theta_0}R_0^\sharp(\xi,d\cdot\omega).
 \tag{32}
\]
These are holomorphic quotients. At a real \(x\in K_{\rm w}\), a
nonzero meridional pair gives an empty zero germ. At a common zero,
the meridional common zero is isolated by the preceding argument.
After shrinking a neighborhood, the physical common-zero set is
therefore contained in a single fiber of
\((\xi,\omega)\mapsto(\xi,d\cdot\omega)\).

In a real orthogonal frame with \(d=e_3\), that fiber is
\[
 \xi=b,\qquad \omega_3=\eta_*,\qquad
 \omega_1^2+\omega_2^2=1-\eta_*^2.
 \tag{33}
\]
It is complex one dimensional. At \(\eta_*=\pm1\), it is the union
of the two complex lines \(\omega_1+i\omega_2=0\) and
\(\omega_1-i\omega_2=0\), with their intersection retained.
It is not reduced to a single real pole, and the projection need
not be a submersion at that intersection. Biholomorphy of (25)
preserves dimension. We have proved
\[
 \dim_{\mathbb C}(\{P_0=Q_0=0\},x)\leq1
                         \quad(x\in K_{\rm w}).
 \tag{34}
\]
This is absence of a complex hypersurface in three variables near
the entire real compact shell; it does not assert absence of curves.

## 4. Fixed proper projections and side-boundary margins

Here is the full stability argument needed for (34).
The primary source of the method is Jean-Pierre Demailly,
Complex Analytic and Differential Geometry, version 2012-06-21,
Chapter II, Theorem 5.9, Lemma 8.1(a), and the proof of Proposition
8.2, printed pp.104 and 116–117. The exact statements used are:
(i) a compact analytic subset of a complex space whose global
holomorphic functions separate points is finite;
(ii) a finite holomorphic map, meaning proper with finite fibers,
has source dimension at most target dimension.
The slicing/side-boundary proof is supplied here for varying pairs
of functions; we do not apply the fixed-map Proposition 8.2 as an
unstated infinite-dimensional parameter theorem.

At a real \(x\in K_{\rm w}\) where \(P_0,Q_0\) are not jointly zero,
choose a small ball with closure in \(\Omega_2\) where
\((|P_0|^2+|Q_0|^2)^{1/2}\) has positive minimum.
Uniformly smaller perturbations have no common zero on that ball.

At a joint zero, (34) and local finiteness give only finitely many
positive-dimensional irreducible germ components, each a curve.
Choose a complex linear coordinate \(w\), centered at \(x\), whose
restriction is not identically zero on any of them. Such coordinates
exist because the forbidden forms for each nontrivial germ are a
proper linear subspace and there are finitely many. The intersection
of the reference zero set with \(w=0\) is isolated at \(x\).
Complete \(w\) to complex linear coordinates \((w,\zeta)\) with
\(\zeta\in\mathbb C^2\). Choose a sufficiently small closed fiber
ball \(\overline{B_\beta}\) on \(w=0\) whose reference zero set
consists just of the origin. Compactness of its boundary and
continuity allow \(\alpha>0\) such that
\[
 \overline{\Delta_\alpha}\times\overline{B_\beta}
                  \Subset\Omega_2,\qquad
 m_x=\min_{\overline{\Delta_\alpha}\times\partial B_\beta}
                (|P_0|^2+|Q_0|^2)^{1/2}>0.
 \tag{35}
\]
The same construction works for a zero dimensional germ. Coordinate
changes are understood in (35); they are fixed reference choices.
Neither a nonzero differential of the pair nor simple zeros are needed.

Let \(P,Q\) be holomorphic on \(\Omega_2\), and suppose
\(\sup_{\Omega_2}(|P-P_0|+|Q-Q_0|)<m_x/2\).
Their common-zero set \(Z\) misses the whole fixed side boundary
in (35). Its projection
\[
 Z\cap(\Delta_\alpha\times B_\beta)\longrightarrow\Delta_\alpha
 \tag{36}
\]
is proper: for every compact subset \(C\) of the base disk the
inverse image is closed in \(C\times\overline{B_\beta}\), hence
compact, and cannot meet the fiber boundary. Each fiber is a
compact analytic subset of \(B_\beta\); the two coordinate
functions separate its points. Source assertion (i) makes it finite.
Assertion (ii) gives dimension at most one for the common-zero set
throughout the product. One can also see the last step at a regular
point of a hypothetical component of dimension at least two:
the maximum rank of its map to a disk is at most one, so the
constant-rank theorem gives a positive-dimensional fiber, a
contradiction. This retains singular points and all multiplicities.

Take smaller open neighborhoods with closures in the respective
products or zero-free balls. Finitely many cover compact \(K_{\rm w}\).
Their union \(V\) satisfies \(K_{\rm w}\subset V\Subset\Omega_2\).
The minimum of the finitely many positive tolerances gives
\(\eta_*>0\) such that
\[
 \sup_{\Omega_2}(|P-P_0|+|Q-Q_0|)<\eta_*
 \ \Longrightarrow\
 \dim_{\mathbb C}(\{P=Q=0\},z)\leq1\quad(z\in V).
 \tag{37}
\]
In particular, a fixed \(\tau_->0\) can be chosen with
\(\overline{T_{\tau_-}(K_{\rm w})}\subset V\).
All charts, projections, side boundaries and tolerances have now
been selected from the reference, the already supplied tube width,
and the fixed shell. They precede the perturbation and the competitor.

## 5. Division by the actual moving wall and its quantitative control

Write \(e=\|g\|_S\) and
\(h_g(\xi,\omega)=H_g(X(\xi,\omega))\) on \(\mathcal U_4\);
write \(h_0=H_0\circ X\).
Initially require
\[
 e<\min\{s/2,(\xi_0-b_c)/2,(b_+-\xi_0)/2\}.
 \tag{38}
\]
The real graph \(\xi=\xi_0+g(\omega)\) is smooth, embedded and
one-sided because \(X\) is a diffeomorphism of the real product.
Its subgraph contains \(K_{b_c}\) and is contained in \(N_{b_+}\).
It is open also at \(\Sigma\), because it contains the open
confocal core \(N_{b_c}\). Points can be connected through that
core by decreasing \(\xi\) at fixed angle; the material is path
connected. Its complete boundary is the graph of \(S^2\), hence
connected. The exterior is connected by increasing-\(\xi\) paths
to one outer confocal layer. This proves legality of \(D_g\) and
\[
                 K_{b_c}\Subset D_g\Subset N_{b_+}.
 \tag{39}
\]
The compact containment on the right means
\(\overline{D_g}\subset N_{b_+}\).

We spell out the identity principle used for wall complexification.
Near a real point of \(S^2\), after a real orthogonal change,
use the angular holomorphic chart
\((u_1,u_2)\mapsto(u_1,u_2,\sqrt{1-u_1^2-u_2^2})\) with the
branch specified by that point. A holomorphic function zero for
real \((u_1,u_2)\) in a rectangle is zero on a complex polydisk:
apply the one-variable identity theorem first in one coordinate
and then in the other. Connectedness of \(Q_S\) then propagates
any such identity to all of \(Q_S\).
In particular real-on-\(S^2\) implies
\[
              g(\overline\omega)=\overline{g(\omega)}
                      \quad(\omega\in Q_S).
 \tag{40}
\]

For \(\omega\in Q_{4t}\), (38) puts \(\xi_0+g(\omega)\) in
\(\mathcal R_s\), so
\(\omega\mapsto h_g(\xi_0+g(\omega),\omega)\) is holomorphic.
For real \(\omega\), approach the actual known wall from its
increasing-\(\xi\) exterior. The supplied equality (11), its
complete Dirichlet trace, and continuity of \(H_g\) give zero.
The preceding identity principle and connectedness of \(Q_{4t}\)
give the full complex identity
\[
                  h_g(\xi_0+g(\omega),\omega)=0.
 \tag{41}
\]
The same holds for \(h_g^\sharp\). Here sharp means coefficient
reflection on the same conjugation-invariant domain, not a new
illumination or an antiholomorphic function.

On \(\Omega_4\) define the actual known-wall factor
\[
                     s_g(z)=\xi(z)-\xi_0-g(\omega(z)).
 \tag{42}
\]
It is fixed by sharp and has radial derivative one in product
coordinates. On \(\mathcal U_2\), define
\[
 \begin{split}
 P_g(X(\xi,\omega))
   &=\int_0^1
      \partial_\xi h_g\bigl(\xi_0+g(\omega)
                       +u(\xi-\xi_0-g(\omega)),\omega\bigr)\,du,\\
 Q_g(X(\xi,\omega))
   &=\int_0^1
      \partial_\xi h_g^\sharp\bigl(\xi_0+g(\omega)
                       +u(\xi-\xi_0-g(\omega)),\omega\bigr)\,du .
 \end{split}
 \tag{43}
\]
Every radial segment lies in the convex \(\mathcal R_{2s}\).
Differentiation under the integral on compact subdomains proves
holomorphy. The fundamental theorem of calculus and (41) give
\[
                    H_g=s_gP_g,\qquad H_g^\sharp=s_gQ_g
                                      \quad\hbox{on }\Omega_2 .
 \tag{44}
\]
This includes the moving wall itself. It is the elementary Hadamard
division argument; a method source is Maciej P. Denkowski,
A c-holomorphic effective Nullstellensatz with parameter,
arXiv:1406.5310v1, Lemma 2.1, p.5. That lemma assumes a locally
compact first-countable parameter space, a convex variable domain,
holomorphic sections and vanishing at the variable origin, and
obtains division by coordinate functions using this integral.
We use the displayed integral directly, not its parameter theorem
on a Banach ball of shapes.

Let \(d_H=\sup_{T_{\tau_+}(K)}|H_g-H_0|\). On \(\mathcal U_4\)
the corresponding difference of compositions is at most \(d_H\).
A radial disk of radius \(s\) about any point of
\(\mathcal R_{2s}\) lies in \(\mathcal R_{3s}\); Cauchy's estimate
gives \(|\partial_\xi(h_g-h_0)|\leq d_H/s\) on
\(\mathcal R_{2s}\times Q_{2t}\).
Set the finite reference constant
\[
 M_2=\sup_{\overline{\mathcal R_{3s}}\times\overline{Q_{2t}}}
                          |\partial_\xi^2h_0|.
 \tag{45}
\]
For the baseline formula (43), replace \(g\) by zero and \(h_g\)
by \(h_0\). The reference integration arguments differ by
\((1-u)g(\omega)\). Their joining segment remains in the same
convex radial stadium. Subtraction of the two integral formulas
therefore gives
\[
 \sup_{\Omega_2}|P_g-P_0|
        \leq d_H/s+(M_2/2)e,\qquad
 \sup_{\Omega_2}|Q_g-Q_0|
        \leq d_H/s+(M_2/2)e .
 \tag{46}
\]
The reflected estimate has the same constants by conjugation
invariance. No lower bound for \(|s_g|\) or for a conormal trace
is used anywhere in this estimate.

Choose fixed positive thresholds
\[
 \begin{split}
 \epsilon_N&=\min\{s/2,(\xi_0-b_c)/2,(b_+-\xi_0)/2,
                           \eta_*/[4(1+M_2)]\},\\
 \delta_N&=s\eta_*/8 .
 \end{split}
 \tag{47}
\]
If \(e<\epsilon_N\) and \(d_H<\delta_N\), the sum of the two
bounds in (46) is less than \(\eta_*\). By (37),
\[
               \dim_{\mathbb C}(\{P_g=Q_g=0\},z)\leq1
                                            \quad(z\in V).
 \tag{48}
\]
This is the complete finite-domain perturbed ideal estimate.

## 6. Strict-inner exclusion for every original legal competitor

Suppose a legal CB obstacle \(B\) has the same complete FF4 data
as \(D_g\) and \(\overline B\Subset D_g\).
On connected \(G_{D_g}\subset G_B\), the actual fields agree.
To recall the physical argument, outside a common enclosing ball
their outgoing difference has zero far field. In its complete
spherical-harmonic outgoing expansion every coefficient is a
nonzero fixed multiple of the corresponding far-field coefficient,
so the difference vanishes there. Analytic unique continuation
gives equality on connected \(G_{D_g}\).
This is the original Rellich/exterior foundation retained in C043
and C140. It does not assert equality on unexamined hidden fluid.

The supplied \(H_g\) agrees with \(U_{D_g}\) on the whole real
exterior portion of its tube. Thus these fields also define a
single real analytic Helmholtz continuation on the union of that
real tube and \(G_{D_g}\). This is not the physical material-zero
extension, which need not be homogeneous across a wall.

The function \(\xi(x)\) is continuous even on \(\Sigma\). Put
\[
                         b_B=\max_{\overline B}\xi(x).
 \tag{49}
\]
By (39), \(b_B< b_+\). If \(b_B>b_c\), a maximizing point \(x_*\)
lies off \(\Sigma\) and on the actual complete wall of \(B\).
Indeed \(\xi\) has no critical point off \(\Sigma\), as follows
from (14); increasing its coordinate slightly inside an open
material neighborhood would contradict maximality.

The entire shell
\[
                    \mathcal S_B=\{x:b_B<\xi(x)<b_+\}
 \tag{50}
\]
lies in \(G_B\), lies in the supplied real tube, and is connected,
by (14). On its nonempty outer sub-shell
\(\max(b_B,\xi_0+e)<\xi<b_+\), both actual equality and (11)
give \(U_B=H_g\). Unique continuation on (50) yields equality
throughout (50).

Write \(x_*=X(b_B,\omega_*)\). The whole increasing leaf ray
\(X(b_B+u,\omega_*)\), \(u>0\), avoids every part of \(\overline B\)
by (49). Its initial part lies in (50); farther out it meets the
actual known exterior, and beyond the supplied shell remains in
that exterior. Thus the path supplies actual exterior accessibility
without a focal-containment or complement-connectivity assumption
for \(B\) with the core removed.

Choose a sufficiently small smooth one-sided wall box \(C\) at
\(x_*\), with closure in
\[
                 D_g\cap\{b_-<\xi<b_+\}\cap V\cap\mathbb R^3 .
 \tag{51}
\]
It has a connected actual fluid half-box \(C_+\). The initial ray
meets \(C_+\cap\mathcal S_B\), an open nonempty intersection.
Unique continuation from (50) gives \(H_g=U_B\) on \(C_+\).
Taking the smooth exterior traces gives on the relatively open
actual wall patch \(M=\partial B\cap C\)
\[
 H_g=0,\qquad \nabla H_g=q_B\nu_B,\qquad
                     q_B=\partial_{\nu_B}U_B ,
 \tag{52}
\]
where \(\nu_B\) points out of material. These are the actual
unnormalized traces. Tangential derivatives vanish because the
entire Dirichlet trace on the patch vanishes.

By the Cauchy argument in §3, \(q_B\) cannot vanish on all of \(M\).
Choose \(y\in M\) with \(q_B(y)\ne0\) and a unit complex number
\(\alpha\) with \(\operatorname{Re}(\alpha q_B(y))\ne0\).
The real analytic function
\(h(x)=\operatorname{Re}(\alpha H_g(x))\) has nonzero gradient
\(\operatorname{Re}(\alpha q_B(y))\nu_B(y)\) at \(y\).
Its zero set is a real analytic graph near \(y\).
The actual smooth wall contained in that graph has the same
tangent plane; projection to that plane is a local diffeomorphism.
Uniqueness of the implicit graph makes the two graphs coincide
after shrinking. This derives a real analytic patch of the
actual wall; no global or initially local analyticity of \(B\)
has been assumed.

The holomorphic function
\[
                 A_h(z)=
                 [\alpha H_g(z)+\overline\alpha H_g^\sharp(z)]/2
 \tag{53}
\]
has nonzero differential at \(y\) and is real under sharp.
The holomorphic implicit function theorem gives a smooth complex
hypersurface \(\mathcal H=\{A_h=0\}\), as a graph of one coordinate
over two. Its graph is real on the real base, by conjugation and
uniqueness, and that real graph is the wall patch just obtained.
Restricting \(H_g,H_g^\sharp\) to the complex graph and applying
the identity theorem successively in its two base variables shows
that both vanish on all of \(\mathcal H\) near \(y\).

Since \(y\in D_g\setminus\Sigma\), the actual known-wall factor
satisfies
\[
                       s_g(y)=\xi(y)-\xi_0-g(\omega(y))<0.
 \tag{54}
\]
It is a holomorphic unit in a sufficiently small neighborhood of
this point. Equation (44) puts \(\mathcal H\) in
\(\{P_g=Q_g=0\}\), contradicting (48), because \(y\in V\).
This excludes every strict-inner \(B\) with \(b_B>b_c\).
The point \(y\), its phase and its boxes may depend on \(B\)
and may be arbitrarily small. They enter none of the fixed
constants, complex domains, or tolerances.

If instead \(b_B\leq b_c\), (49) gives the containment of the
WHOLE compact obstacle \(\overline B\subset K_{b_c}\), so
\[
 \overline B\subset B_{R_c}(c),\qquad
 \operatorname{cap}_N(\overline B)
       \leq\operatorname{cap}_N(K_{b_c})
       <\varepsilon_{043}(k,R_c).
 \tag{55}
\]
Apply exactly historical C043 phase031(B), with \(B\) as its
small-capacity reference and \(D_g\) as its arbitrary competitor.
They have the same original \(k,d,p\) and full complex data.
The theorem gives \(B=D_g\), contradicting strict containment.
No capacity estimate for a truncated portion of \(B\), and no
unknown response estimate, has replaced (55).

Both possibilities in (49) are excluded. This proves the complete
strict-inner consumer under the thresholds (47), without yet using
the full-fiber reduction. All hidden material of \(B\) was retained.

## 7. Exact C142 certification for every fixed axial prolate reference

We now pay the independent reference condition needed by native
fact \(f0504a2b98a31670\). Its part 4 consumes the exact C142
C0–C4 block and the declared reviewed compact-cut analytic input.
The original TRANSFERABLE_CRITERION.md is included unchanged in
sources/C142/: commit f4788f132341cad3e94de5e98ab789add29b72bb,
SHA-256 80638eec15f1434fb76aa5cd9aabb54b2b604cdd35e8451cc582916da14000b7.
We check each of its conditions, with its local radial variable
denoted here by \(\xi\).

**C0.** Take \(\sigma=1\), reference \(E=N_{\xi_0}\), and exactly
the segment \(\Sigma\) in (3). It lies in an affine plane and is
compactly contained in \(E\). The entire boundary has positive
distance from it. The real analytic diffeomorphism required in C0
is (2), on all \((1,\infty)\times S^2\); (14) proves its inverse
and nonsingular differential, including the real axes.
The reference is a smooth convex ellipsoid, with connected
material, complete boundary and own exterior, hence legal CB.

**C1.** On the WHOLE product \(\Omega\times Q\), define
\[
             \widehat W(\xi,\omega)=W_0(\xi,d\cdot\omega).
 \tag{56}
\]
This is single-valued and holomorphic by the exact C140 Lemma 4.1.
Equation (30) is its complete sum, with the normal convergence
and all mixed derivative tails of that lemma. The physical
function \(e^{i\theta_0}\widehat W(\xi(x),\omega(x))\)
is the real analytic homogeneous Helmholtz continuation on ALL
\(\mathbb R^3\setminus\Sigma\), with actual exterior identification
for the original \(p\). Its whole \(\xi_0\)-layer trace is zero.
Thus the equation and the physical identification, not merely
holomorphy of a formal series, are exactly those required in C1.
This reference product does not claim that \(X\) is one physical
complex chart on that whole product.

**C2.** Set
\[
 \Phi(\xi,\omega)=q\xi(d\cdot\omega),\qquad q=kf>0,\qquad v=d.
 \tag{57}
\]
For real coordinates,
\(kd\cdot X(\xi,\omega)-\theta_0=q\xi(d\cdot\omega)\);
the leading angular direction is the original incident direction.
The full phase is real under sharp and its C2b remainder is
identically zero, so \(C_\Phi=0\).

Define on the whole product
\[
 \widehat S=e^{i\Phi}-\widehat W
           =S_{\rm out}(\xi,d\cdot\omega),\quad
 \widehat A=e^{-iq\xi}\widehat S,\quad
 \widehat A^\sharp=e^{iq\xi}\widehat S^\sharp .
 \tag{58}
\]
The exact C140 Lemma 4.2, original lines 422–465, supplies fixed
certified constants \(C_A\geq1,b_A\geq0,r\geq4\), from its
all-mode estimates and physical reference data, for which
\[
 \max\{|e^{-iq\xi}S_{\rm out}(\xi,\eta)|,
        |e^{iq\xi}S_{\rm out}^\sharp(\xi,\eta)|\}
 \leq \frac{C_A e^{b_A(1+2|\eta|)}}{|\xi|}
       \quad (|\xi|\geq r,\ \eta\in\mathbb C).
 \tag{59}
\]
Its explicit definitions are \(C_A=\max(1,C_I C_R C_S)\) and
\(b_A=a+4BH\), with the independently bounded plane, radial and
angular constants of its preceding lemmas. The original summation
uses the factorial tails and \((n+1)^2\leq4^n\). We import that
reviewed complete estimate, not a definition by an unknown norm
of a desired continuation.

Since \(d\) is real unit and the complex norm is Hermitian,
\(|d\cdot\omega|\leq\|\omega\|\). Therefore (59) gives the exact
C2a bound
\[
       \max(|\widehat A|,|\widehat A^\sharp|)
       \leq \frac{C_A\exp(2b_A(1+\|\omega\|))}{|\xi|}
                \quad(|\xi|\geq r,\ \omega\in Q).
 \tag{60}
\]
Take \(C=C_A,B=2b_A,Z=r\) in C142. In particular \(Z\geq2\).
The sharp is formed before restriction to any line; the outgoing
and incoming phases in (59)–(60) are both retained. This is an
all-\(Q\) estimate, not a bounded-angular Green estimate.

**C3.** Fix a real \(\omega_0\ne\pm d\) and a real orthonormal
tangent pair \(u_1,u_2\). Set
\[
 e_\pm=u_1\pm i u_2,\qquad
 \omega_\pm(\mu)=\omega_0+
             e_\pm\frac{\mu-d\cdot\omega_0}{d\cdot e_\pm}.
 \tag{61}
\]
Here \(\omega_0\cdot e_\pm=e_\pm\cdot e_\pm=0\), so both complete
lines lie in the actual quadric \(Q\). If \(d\cdot e_\pm=0\),
reality gives \(d\cdot u_1=d\cdot u_2=0\), forcing
\(\omega_0=\pm d\), contrary to its choice. Both denominators
are therefore nonzero. Also \(d\cdot\omega_\pm(\mu)=\mu\), and
\[
 \|\omega_\pm(\mu)\|
 \leq1+\frac{\sqrt2}{|d\cdot e_\pm|}
                        (|\mu|+|d\cdot\omega_0|).
 \tag{62}
\]
These are exactly the two legal rulings of C142. The physical
Jacobian requirement near every real point was proved in (14);
there is no deletion of real axes where the displayed ruling
denominators are excluded by the criterion itself. The native
part 4 treats these coordinate curves and critical strata in its
conclusion. The full reflected function is restricted to the
same line as \(\widehat W\); it is not replaced by a conjugate
line. Thus C3 is satisfied in its exact scope.

**C4.** For each real \(b>1\), \(b\ne\xi_0\), we prove
\[
                   \int_{S^2}|\widehat W(b,\omega)|^2\,d\omega>0.
 \tag{63}
\]
If the integral were zero, continuity would give zero at every
real \(\omega\); all \(\eta\in[-1,1]\) occur, and the entire
angular identity theorem gives \(W_0(b,\eta)\equiv0\).
The same complete continuation then vanishes on the two entire
confocal layers \(b\) and \(\xi_0\).
Let \(a=\min(b,\xi_0)\), \(b'=\max(b,\xi_0)\).
On the whole exterior of \(N_a\), the inherited C140 field is
smooth, solves Helmholtz, has zero complete inner-wall trace,
and is exactly the coefficient-one incident plane plus a full
outgoing field. Exterior Dirichlet uniqueness identifies it as
the actual \(U_{N_a}[p]\). It also vanishes on all of
\(\partial N_{b'}\).

This is precisely the situation excluded by the original C048(A)
whole-layer result used in C140 lines 607–617: for real
\(1<a<b'\), the actual axial coefficient-one-plane field of
the inner prolate confocal spheroid cannot vanish on the entire
outer confocal spheroid. The common outside obstacle is empty.
The translation phase \(e^{ikd\cdot c}\) is restored in the
physical field and changes neither original incidence nor this
zero-trace conclusion. No finite-mode elimination or unknown
wall classification is invoked before the entire second layer
has been obtained. This proves (63) at every \(b\ne\xi_0\),
on either side of the reference. C048 retains ownership of
this whole-layer exclusion.

The remaining declared analytic input of native part 4 is also
the exact one available here: a closed connected pure analytic
curve in \(\mathbb C_\mu\times(\mathbb C_\xi\setminus[-1,1])\),
radially bounded over every bounded \(\mu\)-disk and satisfying
\[
 |\operatorname{Im}(q_*(\mu-1)\xi)|\leq L_*(1+|\mu|),
 \quad q_*>0,\quad r_*\geq4,\quad L_*\geq q_*r_*,
 \tag{64}
\]
has constant radial coordinate if it contains a point with real
\(\xi>1\). The accompanying local analytic-set statement includes
the closed pure curve part, finite local parametrized branches
and closed connected curve components. These are exactly the
reviewed C140 Lemmas 5.1–5.2 and their C139 §2.2 input, supplied
unchanged and personally read in the ranges stated in SOURCE_SCOPE.
There is no global finite sheet, removable endpoint, or physical
whole-\(Q\) chart assumption in this input.

All hypotheses of accepted \(f0504a2b98a31670\), part 4, now hold
for this fixed \(E\). That accepted conclusion gives a countable
cover of the actual exterior zero set
\[
 Z_E=\{x\in G_E:U_E(x)=0\}
\]
by \(C^1\) images of compact real intervals, and says that
\(G_E\setminus Z_E\) is polygonally path connected and contains
a complete far exterior. In particular every complete connected
component of \(G_E\setminus Z_E\) is unbounded. This is precisely
the independent condition (W) required by part 2 of that fact.
We have obtained it from C0–C4, not from the bare uniqueness of
the exact prolate reference.

## 8. A global smooth ambient realization with a fixed C1 bound

We construct the actual map needed by native part 2. Choose
fixed levels
\[
                 b_c<a_0<\xi_0<a_3<b_+
 \tag{65}
\]
and a smooth real cutoff \(\chi\in C_c^\infty((a_0,a_3))\),
\(0\leq\chi\leq1\), equal to one on a neighborhood of \(\xi_0\).
There is a fixed constant \(C_S\) such that every \(g\) in the
statement satisfies
\[
             \sup_{S^2}|g|+\sup_{S^2}|d_\omega g|
                              \leq C_S\|g\|_S .
 \tag{66}
\]
Indeed cover \(S^2\) by finitely many real orthogonal angular
charts with complex polydisks of fixed positive radii and
closures in \(Q_S\). This is possible for every \(S>0\).
Cauchy's estimates on these polydisks bound their first
derivatives by the supremum divided by their fixed radii.
The chart metric constants on smaller real patches are bounded;
taking a finite maximum gives (66). The same reasoning supplies
one bound \(C'_S\) for Euclidean coordinate derivatives in the
finite charts used below. These constants can grow as \(S\)
shrinks, but remain fixed before \(g\).

For real \(\xi>1,\omega\in S^2\) put
\[
 t_g(\xi,\omega)=\xi+\chi(\xi)g(\omega),\qquad
 \Psi_g(X(\xi,\omega))=X(t_g(\xi,\omega),\omega).
 \tag{67}
\]
Set \(\Psi_g(x)=x\) near \(\Sigma\). These definitions agree
because \(\chi=0\) for \(\xi\leq a_0\).
If \(e=\|g\|_S\) is sufficiently small, uniformly,
\[
       \partial_\xi t_g=1+\chi'(\xi)g(\omega)>1/2 .
 \tag{68}
\]
For example \(e<[2(1+\|\chi'\|_\infty)]^{-1}\) suffices.
For each fixed real \(\omega\), \(t_g\) is then an increasing
smooth diffeomorphism of \((1,\infty)\) onto itself, equal to the
identity near both ends. Its inverse depends smoothly on
\(\omega\) by (68). Thus (67), (14), and the identity near
\(\Sigma\) give a global smooth diffeomorphism of \(\mathbb R^3\).
It is the identity outside the fixed compact shell
\(\{a_0\leq\xi\leq a_3\}\), and in particular outside \(N_{a_3}\).
No coordinate singularity at the focal segment is differentiated.

For each angular ray, monotonicity and \(\chi(\xi_0)=1\) show
that \((1,\xi_0)\) maps exactly to
\((1,\xi_0+g(\omega))\). The segment is fixed. Therefore
\[
                           \Psi_g(E)=D_g.
 \tag{69}
\]
This proves the entire material image, not only boundary equality.

Here is a global \(C^1\) estimate. Restrict attention to the
fixed support shell, and enlarge its radial interval slightly
within \((1,\infty)\). Require \(e<e_0\) so all shifted radial
arguments stay in this fixed interval. Use a finite angular
atlas as in (66). In each chart let \(Y=X^{-1}\), with the
angular coordinate chart included, and let
\(F_g(\xi,u)=(\xi+\chi(\xi)g(u),u)\).
Uniform reference constants \(M_X,M_Y\geq1\) bound \(DX,D^2X\)
on the enlarged chart domains and \(DY\) on the support.
They exist by compactness and (14). The exact derivative identity is
\[
 D\Psi_g-I=
       [DX(F_g)-DX]\,DY
        +DX(F_g)(DF_g-I)\,DY .
 \tag{70}
\]
Here \(DX\,DY=I\), and
\[
 |F_g-\mathrm{id}|\leq e,\qquad
 \|DF_g-I\|\leq
            (\|\chi'\|_\infty+\|\chi\|_\infty C'_S)e .
 \tag{71}
\]
The first difference in (70) is bounded by \(M_Xe\) by
integration of \(D^2X\) along the radial segment; the displacement
is bounded by \(M_Xe\). Taking the finite maxima over charts,
and using identity outside the support, proves
\[
 \sup_{\mathbb R^3}|\Psi_g-\mathrm{id}|
       +\sup_{\mathbb R^3}\|D\Psi_g-I\|
       \leq C_{\rm map}\|g\|_S,
 \tag{72}
\]
where one may take
\[
 C_{\rm map}
 =M_X\bigl[1+M_Y(1+\|\chi'\|_\infty
                              +\|\chi\|_\infty C'_S)\bigr].
 \tag{73}
\]
All chart factors are included in the chosen finite maxima.
No uniform bound on higher derivatives of \(g\) is needed.

To avoid confusing radii with the angular width \(S\) or confocal
level \(L\), denote the origin-centered radii for the native
theorem by \(\mathsf R,\mathsf S,\mathsf L\). Choose, for example,
\[
 \mathsf R=|c|+fL+1,\qquad
 \mathsf S=\mathsf R+1,\qquad
 \mathsf L=\mathsf S+1.
 \tag{74}
\]
Then \(\mathsf R<\mathsf S<\mathsf L\), and by (20), (39) and (65),
\(\overline E,\overline{D_g}\subset B_{\mathsf R}(0)\).
The support of \(\Psi_g-\mathrm{id}\) is strictly inside that
ball, hence \(\Psi_g\) is the identity outside \(B_{\mathsf S}(0)\).
These are fixed physical balls, unrelated to a competitor's
location or to the size of its eventual accessible wall patch.

## 9. The full fiber and the final order of choices

The exact native input now used is fact \(f0504a2b98a31670\),
part 2: for a fixed legal CB reference satisfying (W), and fixed
origin-centered \(\mathsf R<\mathsf S<\mathsf L\) enclosing it,
there is \(\delta_{\rm amb}>0\) such that every smooth ambient
diffeomorphism \(\Psi=\mathrm{id}\) outside \(B_{\mathsf S}\)
with
\[
 \sup|\Psi-\mathrm{id}|+\sup\|D\Psi-I\|<\delta_{\rm amb}
 \tag{75}
\]
has a legal image \(D=\Psi(E)\), contained in \(B_{\mathsf R}\),
for which every matching legal CB \(B\) satisfies
\[
 O_D=\varnothing,\qquad
                 B\ne D\ \Longrightarrow\ \overline B\Subset D .
 \tag{76}
\]
Here \(E(D,B)\) is the unbounded component of \(G_D\cap G_B\),
and \(O_D=G_D\setminus\overline{E(D,B)}\) is the complete
known-side filled open region, including all hidden common fluid.
The accepted theorem assumes no initial competitor ball, norm,
topology, proximity, or containment condition.
Its part 0 supplies the actual material-zero \(H^1\) response and
volume continuity used by part 2. No capacity of a thin shape
difference is substituted for that \(C^1\) entry.

Section 7 certifies (W) for the exact present \(E\), and §8
constructs a map meeting all the geometric hypotheses of (75).
Choose
\[
 \epsilon=\min\{\epsilon_N,e_0,
        [2(1+\|\chi'\|_\infty)]^{-1},
        \delta_{\rm amb}/[2(1+C_{\rm map})]\},\qquad
 \delta=\delta_N .
 \tag{77}
\]
If needed, reduce \(e_0>0\) once to keep every enlarged support
interval inside \((1,\infty)\). All choices in (77) are fixed
before \(g,H_g,B\). Equations (69), (72), and (77) let us apply
(76) to \(D=D_g\).

Take any \(B\in\mathcal F_{k,d}(D_g)\). If \(B=D_g\), there
is nothing to exclude. Otherwise (76) gives precisely the
strict-inner hypothesis of §6, with no lost hidden-fluid branch.
The thresholds (77) imply (47), so §6 excludes this \(B\).
This proves (12) for every original legal competitor.

For clarity, the quantifier order is: fix \(k,d,c,f,\xi_0\);
choose \(R_c,b_c\) by the independent exact capacity bound;
fix \(\xi_*,L,S,\tau_+\) from the forward interface; choose
the smaller real shell, bounded complex products, finite reference
cover, quotient tolerances, and cutoff; certify the fixed
reference (W), choose the three ambient radii and its native
threshold; then choose (77). Only afterward choose \(g\),
its independent actual \(H_g\), and finally arbitrary matching \(B\).
The order in which the written proof demonstrates these fixed
properties does not make any choice depend on a later object.

A supplied tube can be arbitrarily thin: (24) shrinks \(s,t\)
to fit it, and (47) then sets correspondingly smaller positive
errors. The inner depth is the already fixed \(\xi_*>1\);
no inequality requires the supplied width to reach from the
known wall to the core. The input is already a tube around the
whole shell. The smaller \(K_{\rm w}\) and its products use
that same tube by (27). If a forward theorem gives
\(d_H\leq C\|g\|_S\), reducing the shape threshold below
\(\delta/(1+C)\) pays both errors, with no change to the domains.
This is only an interface implication; no such forward estimate
has been assumed proved in this packet.

The resulting theorem covers every fixed axial prolate parameter
choice \(k>0,f>0,\xi_0>1,c,d\), at its own thresholds. It makes
no uniform-parameter, nonaxial-reference, positive-capacity-disk,
arbitrary-known-topology, or general CB/SC claim. The C093–C095
full-source benchmark remains untouched: the known continuation
here is the entire actual original-plane field of the complete
known obstacle, and C043 is applied to the entire compact
competitor. An effective central illumination or a truncated
material piece satisfies neither substitution.
