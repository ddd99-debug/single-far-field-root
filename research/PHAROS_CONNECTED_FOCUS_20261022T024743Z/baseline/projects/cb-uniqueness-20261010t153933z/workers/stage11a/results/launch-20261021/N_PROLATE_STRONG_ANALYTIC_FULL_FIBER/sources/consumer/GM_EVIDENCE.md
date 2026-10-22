# Complete author proof attempt: conditional prolate compact-core consumer

Worker stage11r2b, continuation round24; execution_backend: PHAROS.
Status AUTHOR_UNVERIFIED. Native fact_submit calls: zero. The independent actual-field forward extension remains a premise.

<!-- BEGIN STATEMENT.md -->
# A finite-domain prolate consumer with a prechosen small-capacity core

Worker stage11r2b, continuation round24. Execution backend: PHAROS.
Status: AUTHOR_UNVERIFIED. This is one complete conditional proof attempt.
No fact_submit is authorized or made. The actual forward extension below
is an independent premise, not a conclusion of this packet.

## Physical definitions

Fix arbitrary \(k>0\), \(d\in S^2\), and the coefficient-one incident wave
\(p(x)=\exp(ikd\cdot x)\). A legal CB obstacle is a nonempty bounded open
material \(A\subset\mathbb R^3\), path connected, with complete compact
embedded one-sided \(C^\infty\) connected boundary and connected own exterior
\(G_A=\mathbb R^3\setminus\overline A\). There is no genus restriction.
Its actual total field \(U_A=p+s_A\) solves
\[
 (\Delta+k^2)U_A=0\text{ in }G_A,\qquad U_A|_{\partial A}=0,
\]
and \(s_A\) is outgoing. The full complex far field uses FF4:
\[
 s_A(r\theta)=\frac{e^{ikr}}{4\pi r}F_A(\theta;d,k)+O(r^{-2}).
\]
Set
\[
 \mathcal F_{k,d}(A)=\{B:\ B\text{ is legal CB and }F_B=F_A
                         \text{ on the whole }S^2\}.
\]
For a compact real set \(C\), use the energy normalization
\[
 \operatorname{cap}_N(C)=
 \inf_{\substack{\varphi\in C_c^\infty(\mathbb R^3;\mathbb R)\\
                  \varphi\geq1\ {\rm near}\ C}}
                  \int_{\mathbb R^3}|\nabla\varphi|^2 .
 \tag{1}
\]
Let \(\varepsilon_{043}(k,R)>0\) denote any threshold from the exact
reviewed C043 phase031(B): every smooth admissible reference with
connected own exterior, closure in \(B_R(c)\), and capacity below this
threshold is uniquely determined among all admissible competitors by
the same coefficient-one plane and full complex far field. That
competitor has no size, location, topology, or response-norm bound.
The threshold is uniform in \(c,d\). Only this historical clause is used.

## Fixed prolate geometry and supplied domains

Fix any \(c\in\mathbb R^3\), focal length \(f>0\), and level \(\xi_0>1\).
For \(\omega\in S^2\) put \(\eta=d\cdot\omega\),
\(\omega_\perp=\omega-\eta d\), and
\[
 X(\xi,\omega)=c+f\bigl(\sqrt{\xi^2-1}\,\omega_\perp+\xi\eta d\bigr),
 \qquad \xi>1.
 \tag{2}
\]
Define
\[
 \Sigma=\{c+sd:|s|\leq f\},\quad
 \xi(x)=\frac{|x-c-fd|+|x-c+fd|}{2f},\quad
 N_b=\{x:\xi(x)<b\},\quad K_b=\overline{N_b},\quad E=N_{\xi_0}.
 \tag{3}
\]
The inverse angular coordinate off \(\Sigma\) is denoted \(\omega(x)\).
Thus \(E\) has semiaxes \(f\xi_0,f\sqrt{\xi_0^2-1},
f\sqrt{\xi_0^2-1}\), with its long axis parallel to the original \(d\).

Choose a fixed \(R_c>f\). Choose \(b_c\), before any perturbation or
competitor, with
\[
 1<b_c<\min(\xi_0,R_c/f),\qquad
 \frac{8\pi f}{\log((b_c+1)/(b_c-1))}
                         <\varepsilon_{043}(k,R_c).
 \tag{4}
\]
Such a choice always exists, with \(f\) held fixed. The proof establishes
the exact formula
\[
 \operatorname{cap}_N(K_b)=
                  \frac{8\pi f}{\log((b+1)/(b-1))}.
 \tag{5}
\]
In particular \(K_{b_c}\Subset E\cap B_{R_c}(c)\).

Fix any \(1<\xi_*<b_c<\xi_0<L<\infty\), and the whole real shell
\[
 K=X([\xi_*,L]\times S^2).
\]
For \(\tau>0\) let
\[
 T_\tau(K)=\{z\in\mathbb C^3:\operatorname{dist}_{\mathbb C^3}(z,K)<\tau\}.
 \tag{6}
\]
The norm and distance here are Hermitian Euclidean ones. The dot product
in complex algebraic formulas is bilinear. For any finite \(S>0\), write
\[
 Q=\{\omega\in\mathbb C^3:\omega\cdot\omega=1\},\qquad
 Q_S=\{\omega\in Q:|\operatorname{Im}\omega|<S\},\qquad
 \|g\|_S=\sup_{Q_S}|g|.
 \tag{7}
\]
Holomorphy near \(\overline{Q_S}\) means holomorphy on a neighborhood
of that compact set in the complex manifold \(Q\).

Let \(\widetilde U_E\) be the exact original-plane C140 continuation
on \(\mathbb R^3\setminus\Sigma\). Its full, jointly holomorphic
representation is
\[
 \widetilde U_E(X(\xi,\omega))
      =e^{ikd\cdot c}W_0(\xi,d\cdot\omega),
 \qquad (\xi,\eta)\in(\mathbb C\setminus[-1,1])\times\mathbb C.
 \tag{8}
\]
This is the actual all-mode field of C140, not a formal separated
solution or a freely chosen illumination. There is a fixed
\(\tau_{\rm geom}>0\), depending only on the reference and \(K\),
such that it has a single-valued holomorphic Helmholtz realization
\(H_0\) on \(T_{2\tau_{\rm geom}}(K)\), described by focal-distance
branches in the proof.

## Conditional full-fiber theorem

For every fixed finite \(S>0\), and every fixed
\(0<\tau_+\leq\tau_{\rm geom}\), there are
\[
 \epsilon>0,\qquad \delta>0
 \tag{9}
\]
depending only on the data already fixed, such that the following holds.
Let \(g\) be holomorphic near \(\overline{Q_S}\), real on the real
sphere, with \(\|g\|_S<\epsilon\). Define
\[
 D_g=\Sigma\ \cup\
 \{x\notin\Sigma:\ 1<\xi(x)<\xi_0+g(\omega(x))\}.
 \tag{10}
\]
It is a legal CB obstacle with its entire boundary
\(\{X(\xi_0+g(\omega),\omega):\omega\in S^2\}\).

Suppose, independently of every hypothetical matching competitor, a
single-valued function \(H_g\) is supplied such that
\[
 \begin{split}
 &H_g\text{ is holomorphic on the entire }T_{\tau_+}(K),\\
 &(\partial_{z_1}^2+\partial_{z_2}^2+\partial_{z_3}^2+k^2)H_g=0,\\
 &H_g(x)=U_{D_g}(x)\quad
       \text{for every real }x\in G_{D_g}\cap T_{\tau_+}(K),\\
 &\sup_{T_{\tau_+}(K)}|H_g-H_0|<\delta.
 \end{split}
 \tag{11}
\]
Then
\[
                         \mathcal F_{k,d}(D_g)=\{D_g\}.
 \tag{12}
\]
The proof first excludes every strict-inner matching legal \(B\),
\(\overline B\Subset D_g\), by the finite-domain/core argument.
It then certifies the exact C142 C0–C4 conditions for this reference,
uses accepted fact \(f0504a2b98a31670\), part 4, to obtain the reference
condition (W), and constructs a global ambient \(C^1\)-small smooth
diffeomorphism to apply that fact's part 2. Thus strict containment
is derived for every distinct member of the full fiber; it is not
an extra hypothesis of (12).

No assumption on \(B\)'s proximity, analyticity, size, position, genus,
focal-segment containment, source norm, spectral gap, or resonance is
made. All its material, its complete wall, and the full hidden-fluid
scope of the native reduction remain included. No uniformity over
\(k,f,\xi_0\) or as \(\xi_*\downarrow1\) is asserted.

The tube width has no lower bound depending on \(B\), the core depth,
or a working chart. Smaller fixed real shells and smaller complex
products are chosen inside the supplied tube after \(S,\tau_+\) are
fixed. A forward theorem supplying a larger tube can simply restrict
to \(\min(\tau_+,\tau_{\rm geom})\). If an independent forward theorem
proves (11) with error at most \(C\|g\|_S\), the two error thresholds
are met by further reducing \(\epsilon\) below \(\delta/(1+C)\).
This implication does not supply that forward theorem.

The direct native predecessor is \(f0504a2b98a31670\) at the displayed
scopes. Exact historical C043, C140, and C142 inputs, actual reviews,
and source identities are retained in SOURCE_SCOPE.md and sources/.
The completed spherical consumer and its acceptance inside
\(c9b870abbc056ca4\) are method history, not newly proved claims here.
The result is conditional on (11); it is not an unconditional
perturbed-prolate theorem or the general CB/SC uniqueness theorem.

<!-- END STATEMENT.md -->

<!-- BEGIN PROOF.md -->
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

<!-- END PROOF.md -->

<!-- BEGIN RESULT.md -->
# Conditional prolate consumer: completed author packet

Execution backend: PHAROS. Status: AUTHOR_UNVERIFIED.
No fact_submit was authorized or made.

For every fixed original k,d,c and every axial prolate reference with
focal length f>0 and xi0>1, the statement gives a complete conditional
singleton full-CB-fiber theorem. It accepts any fixed finite angular
width S>0 and any sufficiently small positive supplied tube width
around the forward task's WHOLE compact shell. It leaves the actual
same-p field extension and its sup convergence as an honest
independent premise.

The complete proof contains the exact energy-capacity formula for
closed confocal cores with fixed focal length; the reference quotient
argument using C140's carrier constancy and full Cauchy uniqueness;
all complex conic fibers, including both lines at each real axis;
actual-wall integral division and fixed finite-projection stability;
one genuinely accessible nonzero-Cauchy patch for every noncore
strict-inner competitor; and C043 applied to the entire core-contained
competitor.

It also pays the full-fiber bridge in this packet: exact C142 C0–C4
are certified for the original C140 field, then accepted
f0504a2b98a31670 part 4 supplies W. An explicit global smooth cutoff
confocal map, with a strong-norm-to-global-C1 bound and distinct
origin-centered radii, invokes that fact's part 2 before the
strict-inner argument. Hidden fluid and all original CB competitors
are retained.

All constants precede g, H_g and B. Smaller geometric domains fit
inside the already supplied tube; there is no lower tube-width
requirement set by the core depth or an unknown B patch. The exact
source copies and original review bindings are preserved, and the
new proof has no identified internal gap in the author's audit.
This is not an independent correctness verdict.

Route worth continuing: **yes**. The remaining external arrow is the
independent forward task's actual-field extension on the stated whole
shell, with its quantitative convergence. This packet does not
establish that arrow, claim unconditional perturbed-prolate uniqueness,
or solve general CB/SC. A later full integration must inspect the
actual forward theorem and match its domains and constants.

The natural next step is a complete independent read of this consumer,
followed by the main agent's chosen integration with the independent
forward result if that result is obtained. No automatic gate or new
task is initiated here.

<!-- END RESULT.md -->

<!-- BEGIN SOURCE_SCOPE.md -->
# Source identities and exact scope of reuse

Execution backend: PHAROS. New theorem: AUTHOR_UNVERIFIED.
Direct native predecessor: f0504a2b98a31670, parts 2 and 4.
No fact_submit or mathematical computation occurred.

## 1. Native reference/full-fiber reduction

The full live fact_get result, with proof, is archived as
sources/native/f0504_READBACK.json. The original fact-graph Markdown
was copied unchanged to sources/native/f0504a2b98a31670.md.
Its measured SHA-256 is
0dfcd8c58f4904440cad09e30d38d41000f429a4bda74733370e5212b0344ce4.

Personal reading in this round: the whole statement, including all
C0–C4, the exact optional analytic input, part 0, parts 1–2 and part 4;
and proof Part A in full. The full 94,919-character proof was retrieved
and preserved, but no new full-proof reading is claimed. An accepted
fact is used at its exact statement scope.

Part 4 supplies (W) only after PROOF §7 independently certifies the
exact prolate reference's C0–C4. Part 2 then applies to the actual
global smooth map constructed in §8, at three distinct fixed
origin-centered radii. It retains the complete known-side filled
region, including hidden common fluid. There is no unknown-competitor
norm or geometry premise, and no inference of small closed-defect
capacity from ordinary C1 shape smallness.

The copied native theorem retains its original pre-gate author wording
inside its body. The actual fact_id and graph retrieval identify its
accepted status; no header in a frozen historical text is rewritten.
No new native status is assigned to the present consumer.

## 2. Exact C140 original and actual original review

Read-only source repository, relative to this worker:

    ../../materials/rethlas-history-20261021/repository.git

Candidate commit: c7189317c2cfe897a3077d80c41489dd2d02114f.
Candidate prefix:

    research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_140/activations/20261015T110126Z/publication/archives/candidate_001/files/math/

Actual correct review: run 20261015T114133Z_bedc304362fe;
final commit fd8d23eb97c6070b1a60b23fe233238d9f388389,
same activation's publication/archives/final_001/files/math/.
The supplied original response is correct, critical_errors=[],
gaps=[], for the exact T_pro packet and its carrying inputs.
This is the original review, not a verdict on the new consumer.

All sixteen objects listed in the provided
control/launch-20261021/c140_original_sources/SOURCE_MANIFEST.tsv
were copied unchanged into sources/C140/. Their measured hashes all
match that exact manifest; C140_MANIFEST_SHA256SUMS records them.
The original candidate/final separation, request, actual response,
native metadata and source-provision record are preserved.

| Object | SHA-256 |
| --- | --- |
| Candidate STATEMENT.md | bedc304362fe5eae80b194d921397efd3981768cdad0f00376c5c4ddfbb03df7 |
| Candidate PROOF.md | 9b4775f1e4686342413c0a66ff64f125f1975741fb7b32bdca86d1969252b5c0 |
| Candidate DOMAIN_AND_ENDS.md | c5c2adcdd1676620f90304c559fb62f41b5cfd2dda8645554d75fff78c3dc26f |
| Actual REQUEST.json | 37014792389d9efb06ff237f5e9ee3ed588249e4ecb3a189dc98e941be57e9cd |
| ACTUAL_RESPONSE.json | 99322709707508302b5bc0b92d224028d0ddb11a25d5daacce50433c0f633d06 |

The original request's statement equals the candidate statement
exactly. Its proof begins with the entire candidate proof exactly
and then retains its original source/access/review material.
It is not asserted to equal only the candidate proof. These two
string bindings were checked directly with jq.

Personal reading this round: complete candidate statement and
DOMAIN_AND_ENDS; original PROOF lines 359–718, including full
Lemmas 4.1–4.2, 5.1–5.3 and the physical/Cauchy comparison;
complete ACTUAL_RESPONSE and request/response/final packet bindings.
The carrying upstream estimates in PROOF §§1–3 are inherited from
the exact originally reviewed result; they were preserved but not
newly read in this round. The original review states its own broader
reading, which is not attributed to this worker.

Exact use:

* Lemma 4.1 supplies the full holomorphic reference sum, all derivative
  convergence, actual original-p identification and real Helmholtz
  equation off the focal segment.
* Lemma 4.2 supplies the complete correlated outgoing/reflected
  phase bound at every complex angular value. PROOF §7 checks its
  passage to the entire Q and the exact original phase.
* The carrying proof of Lemma 5.3 first forces its entire carrier's
  radial coordinate constant. That precise stronger conclusion,
  not merely b=xi0 at the initial point, pays the quotient argument.
  No ramification, slit end, axis or multiple zero is discarded.
* C048(A) is used exactly as C140 lines 607–617 use it: only after
  two ENTIRE confocal zero layers have been obtained, with the
  smaller layer's ACTUAL original-p field and empty common outside
  obstacle. This historical whole-layer conclusion is not a new
  output here. The unchanged original dependency-provision record
  is included; no new full-library C048 certificate replay or
  personal full C048 proof reading is claimed.

The exact reference uniqueness T_pro itself is not used to deduce
(W), perturbative openness, or a budget for an unknown inner body.

The exact C139 PROOF.md is also provided unchanged as
sources/C139/PROOF.md, SHA-256
638f8279486437a2c7a1700050591003079710d432254bb38424e93f65b8405a.
It is copied from this worker's round23 source provision at commit
7cc51ec9ce79bf19e49b0514fa8bfce5756096df, continuation_139,
activation 20261015T091130Z, receipt_final_001/files/math/PROOF.md.
The same proof hash is the C139 §2.2 analytic-set input identified
in C142 under commit 6a5d2a2dc566e78aaf92dfedae0cbd329ba58848.
Personal reading of its lines 1–170 and 168–249 was completed in
round23; it is retained as prior personal reading, not claimed as
a new complete rereading. No spherical theorem is being replayed.

## 3. Original C142 C0–C4 interface

The original TRANSFERABLE_CRITERION.md was obtained read-only by git
show at fixed commit f4788f132341cad3e94de5e98ab789add29b72bb:

    research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_142/activations/20261015T170717Z/publication/archives/extension_candidate_001/files/math/extension/TRANSFERABLE_CRITERION.md

It is preserved as sources/C142/TRANSFERABLE_CRITERION.md, SHA-256
80638eec15f1434fb76aa5cd9aabb54b2b604cdd35e8451cc582916da14000b7.
Its whole 151-line text was read, including the final lines in a
separate read to avoid any combined-output truncation.
The native f0504 packet preserves this exact source in its appendix
and identifies its original review run 20261015T183053Z_461eca6eceb8.
That original run was not newly retrieved or inspected here.

This packet certifies the exact C0–C4 premises for every fixed axial
prolate reference: full real coordinates, full actual continuation,
all-Q two-phase growth, BOTH legal rulings with original v=d, and
the separate C048 whole-layer exit. The passage to (W) is the
accepted native part 4, rather than a new assertion taken from
the bare C142 identifiability conclusion.

The general criterion also permits some positive-capacity planar
cores. Those are outside this capacity-core argument. Zero volume
or planarity is not substituted for small Newtonian capacity.

## 4. C043 phase031(B), unchanged from the completed personal source read

Fixed commit 5afeef3da02a27edf671e3b35f90083fd504ec03.
Exact prefix:

    research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_043/phase031/

The unchanged files from native_phase_031 are S.md, P.md, BIND.json,
req1.json and resp1.json. The actual review originals are

    verification/req1/results/20260917T140050Z_e71f20396b47/RESULT.md
    verification/req1/results/20260917T140050Z_e71f20396b47/verification.json

They are saved in sources/C043/, with the first as REVIEW_RESULT.md.
These are copied from this worker's exact prior source provision,
not another worker's private memory.

| Object | SHA-256 |
| --- | --- |
| S.md | e71f20396b473af76e3746a56731432ee69bf923d782a3261ce3db7f6a795893 |
| P.md | cc1ea1d57db4e4084991b2a22a4d719a35e466b7d20b68ad7fed699bec4bb9f5 |
| req1.json | d106247a027413a81ed9f209f9f43ee8ead71b87bf7e31de0b89c36b64339491 |
| resp1.json | 2c10700eb6f15ac28016554226a7c7477caeb8d340fae13dff8df557b1964712 |

The request's two fields again compare exactly with the S/P bytes.
Personal reading already completed in round23: full S, P1–180,
full actual independent review and report. This round rereads S(B)
in full and preserves the prior proof/review reading; it does not
claim a second new full reading of P/review.

Only clause (B) is the small-absolute-capacity theorem consumed.
Its arbitrary competitor is unrestricted. Here its reference is
the WHOLE unknown B AFTER the derived containment in K_bc; its
fixed containing ball has radius R_c and center c. The independent
capacity threshold is selected before g and B. The new elementary
proof of formula (5) pays the exact 4pi sphere normalization.
The Kraniotis–Leontaris formula mentioned in TASK was not needed
as an external premise, and no personal reading of that paper
is claimed.

## 5. Primary complex analysis and exact method reuse

Jean-Pierre Demailly, Complex Analytic and Differential Geometry,
version Thursday June 21, 2012, Chapter II.
[Author PDF](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/agbook.pdf).
The exact shared primary files are

    ../../literature/papers/Demailly_Complex_Analytic_Differential_Geometry_2012.pdf
    ../../literature/papers/Demailly_Complex_Analytic_Differential_Geometry_2012.txt

Measured SHA-256, PDF then text:
d7c7654a7417e8322e5dcf8fe8ec818b4c1a18cf280b41f2df5a871b776d89a1;
b0b069f3a9c4ad24146d2c0fa3f2978e8ac99a43209a9e0893165fce9cee5c35.
Personal current reading: II-5.7–5.9 and proofs, printed p.104,
and II-8.1–8.2 and full proofs, pp.116–117, from the saved primary
text (extraction lines 5555–5618 and 6222–6292).
No new download or full-book reading is claimed.

PROOF §4 states the exact compact-analytic-set and finite-map results,
then gives its own linear slice, proper projection, side-boundary
joint margin and finite-cover argument for the perturbed pair.
It does not turn semicontinuity for one fixed map into an
arbitrary-parameter black box.

Maciej P. Denkowski, A c-holomorphic effective Nullstellensatz with
parameter, [arXiv:1406.5310v1](https://arxiv.org/abs/1406.5310v1),
Lemma 2.1, p.5. Exact shared PDF/text:

    ../../literature/papers/1406.5310v1.pdf
    ../../literature/papers/1406.5310v1.txt

Measured SHA-256, PDF then text:
9c6ec0e8611d72b60979aac5523c4e02a94e387b01fe574d9f75eb43799e0287;
dcafcdf27eb4a940276164e1ee7925ecc02cfba898b68632187b07d638e95786.
The lemma and its entire proof were reread in this round,
extraction lines 228–279. The earlier round personally read its
local definitions and checked the version page, then Matlas
returned arxiv_id 1406.5310, theorem_id Lemma 2.1. This round
reuses that exact primary text, with no claim of a fresh Matlas
or version search. The current proof derives the division integral
and its bounds directly, and does not invoke the source's
parameter-space or effective Nullstellensatz conclusions.

The previous personal sphere consumer was reread at the actual
quotient/stability/accessibility method passages. It is method
history, not a newly cited unverified mathematical building block.
Its historical ingredients are not advertised as new results;
the complete sphere theorem is already accepted inside c9b870abbc056ca4
according to the current TASK.

## 6. Awareness, sibling boundary, and operations

Read fixed PROBLEM, current GUIDANCE, both launch START_HERE files,
the current TASK, the complete designated compact-core source screen,
the forward task specification, and own notes/events. Indexed native
fact/GM recall is saved in SEARCH_RECORD.json. It identified the
accepted f0504 and sphere integration; no duplicate prolate consumer
was found in the focused results. Such a search is not a world
novelty claim. The screen remains ADVICE_ONLY; every new consumer
step appears in the proof rather than being adopted from its card.

No active forward proof or another worker's private memory was read.
The sibling's weighted inverse and actual-field supply are not
assumed proved. The statement is callable at its whole shell K,
arbitrary supplied finite angular width S and any sufficiently
small positive supplied tube width. The physical identity is required
on ALL real exterior points of that tube.

C137 supplies no budget for the unknown B here. C093–C095/R019
remains the whole-source scope check: no central effective
illumination is substituted for the same original p, and no
common remote material is removed from a competitor.

All operations were native PHAROS retrieval/publication, allowed
local author files, exact source copies, text comparisons and hashes.
The installed CLI was invoked once with --version; it exposes no
such command and returned its usage error, so no version number is
invented. No mathematical computation, helper, new actor/Goal,
fact_submit, root-control/source edit, model/account change,
physical construction or outward publication occurred.

<!-- END SOURCE_SCOPE.md -->

<!-- BEGIN SELF_AUDIT.md -->
# Author self-audit

Status: AUTHOR_UNVERIFIED. This is a self-audit, not a verifier verdict.
No current fact was submitted.

| Obligation | Exact payment and scope |
| --- | --- |
| Original coefficient-one p and FF4 | STATEMENT physical definitions; C140 normalization phase is restored, not renormalized. Both actual total fields and complete complex data are retained. |
| Whole prolate parameter family | k>0, f>0, xi0>1, c and d are arbitrary fixed data. Every threshold may depend on them. The reference's long axis is d. |
| Independent core | PROOF §1 derives the exact energy formula using the complete metric, a radial Cauchy lower bound, compact truncated logarithmic tests and mollification. f stays fixed. |
| Smallness applied to whole B | Only after max over the entire closure(B) is at most bc. Monotonicity then controls closure(B), not a wall patch, central component or truncation. |
| No focal-containment assumption | The maximum-xi branch requires only b_B>bc. The ray and full outer confocal shell avoid every part of B. B may omit any or all of Sigma. |
| Supplied S/tau interface | Any fixed S>0 and sufficiently small fixed tau>0. Products are chosen afterward and compactly contained in the same larger tube. No unknown-B or radial-depth lower bound on tau. |
| Physical complex charts | Focal roots and the exact inverse prove biholomorphy only on the selected bounded products. Re(xi±eta)>0 excludes complex degeneracy there while retaining all real axes. |
| Reference radial constancy | Uses the carrying proof of original C140 L5.3, not just its final b=xi0 conclusion. |
| Known-divisor multiplicity | An identically zero reference quotient along the wall would give zero entire Cauchy data and contradict the actual unit-plane field. This is generic multiplicity one, not pointwise conormal nonvanishing. |
| Three-dimensional zero geometry | Meridional common-zero germs are isolated; their Q fibers are complex conics, two complex lines at eta=±1. The conclusion is dimension at most one, not no common curves. |
| Actual moving divisor | s_g=xi-xi0-g(omega). Its real zero trace is complexified by two-variable identity on a connected bounded Q domain. |
| Quotient bound | Integral division on convex radial stadiums and fixed Cauchy margins give d_H/s+M2||g||/2. No infimum of the moving divisor or unknown conormal occurs. |
| Perturbation stability | Fixed local projection, full compact side-boundary joint margin, properness, compact analytic fibers, and finite cover are proved. Critical and multiple zeros are allowed. |
| Actual accessible wall | Equal fields first on the true known exterior and the entire shell above b_B, then on one connected actual wall half-box reached by the ray. No equality in arbitrary hidden fluid is asserted. |
| Actual nonzero Cauchy point | Zero extension across a zero-Cauchy patch, harmonic lift and continuation in connected G_B. The maximal point itself need not have nonzero q_B. |
| Complex hypersurface | A phase-selected actual real analytic implicit wall is complexified in two real parameters. Both fields vanish there; the known-wall divisor is a local unit because closure(B) is strictly inside D_g. |
| Reference W | C142 C0–C4 certified individually from exact original C140 data, full all-Q phases, both rulings, and the independent C048 whole-layer result. Native f0504 part 4 then supplies W. Exact-reference uniqueness alone is not used. |
| Global map | Cutoff in xi away from Sigma; monotone radial coordinate; identity near Sigma and outside a fixed shell; exact material image; global C1 bound by finite Cauchy/chart constants. |
| Full fiber | Native f0504 part 2 with distinct fixed origin-centered R<S<L and the actual map. Its full hidden-fluid conclusion is retained before strict-inner exclusion. |
| Forward supply | An independent premise, required on the entire physical tube and all its real known exterior portion. No sibling proof or unknown inner response is used. |

The author checked the principal failure modes against the actual proof:

1. A tiny tube is handled by shrinking s,t; it need not extend inward
   from the wall by its own width because its center set already is
   the whole fixed shell.
2. The physical coordinate map is never promoted to a global
   Omega-times-Q chart. Complex Jacobian zeros away from the real
   compact set remain outside the argument.
3. The axis fibers are not deleted or replaced by real points.
4. A B-dependent local box is used only after fixed common-zero
   dimension bounds are established. Its size cannot alter a
   threshold.
5. The capacity argument does not infer capacity zero from
   zero volume or from a planar exceptional set. Positive-capacity
   focal disks are outside the proven application.
6. The global C1 map invokes the native forward-response theorem;
   ordinary C1 continuity is not used to invent a deep homogeneous
   spatial continuation.
7. C043 is applied with B as reference and D_g as arbitrary
   competitor, so no capacity or containing-radius assumption
   is imposed on D_g in that final step.
8. The two source phases come from the same original actual field.
   C093–C095 effective local illumination and missing remote
   sources have no substitute role.

Administrative checks: all sixteen C140 manifest objects match;
the C140 request statement is exact and its proof has the exact
candidate proof as prefix; the C043 request S/P fields are byte-exact;
the C142 criterion hash matches; primary text hashes match the
previous personally read sources; displayed-math delimiters are
balanced in S/P. These checks establish document identity and
format only, not mathematical correctness.

No gap is identified in the completed conditional chain by this
author. Independent review remains necessary before treating the new
consumer as a verified fact. The precise unproved external arrow is
the independent actual-field forward extension, not C043, the exact
C140 uniqueness theorem, or the already accepted native W reduction.

<!-- END SELF_AUDIT.md -->
