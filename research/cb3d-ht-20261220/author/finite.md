# Every finite spherical construction loses a real even phase

For the unit-plane half-turn problem we tested exact crossed nodal sheets for mixed spherical input as possible initial data. The explicit separated example in [the two-radius calculation](spectrum-two-radius.md) retains only one even real phase. Here we allow **every finite set of degrees simultaneously**, with no axial separation of the coefficients. The obstruction persists. This includes standing waves, independent radial rows within a degree, and changes in the graphs, their seam and pole jets. The conclusion is about finite *total* fields, not about real physical obstacles illuminated by a plane plus a finite regular wave with unrestricted outgoing tail.

## 1. Proportionality along rays from one nonconstant patch

A real finite spherical field is a real Helmholtz solution for $r>0$ of the form
\[
 r X(r,\omega)=e^{ir} A_X(t,\omega)+e^{-ir} A_X^\sharp(t,\omega),
 \qquad t=1/r,\quad
 A_X=\sum_{l=0}^N a_l(\omega)P_l(t),\quad
 P_l(t)=\sum_{j=0}^l\frac{(l+j)!}{j!(l-j)!}(it/2)^j.                 \tag{79}
\]
Here $a_l$ are complex spherical harmonics of degree $l$ and $\sharp$ means coefficient conjugation in real variables. These are arbitrary real sums of the two independent radial solutions at each degree by the Hankel formula. A common frequency can be scaled to one. The following observation uses no half-turn.

**Lemma.** Suppose two such real fields $X,Y$ vanish on the same open positive radial graph with nonzero angular differential of the radius on a patch. Then $X\partial_rY-Y\partial_r X=0$ everywhere. If neither field is zero, their ratio equals the ratio of two real spherical harmonics of the same degree, with the identity interpreted after cross multiplication.

**Coprimality.** Interchange the fields to arrange that $X$ has the highest degree $N$ in either field, with $a_N\ne0$. In the polynomial ring in $t$ over the field of rational functions on the complex sphere $\omega\cdot\omega=1$,
\[
                          (A_X,A_X^\sharp)=1.                       \tag{80}
\]
For $N=0$ this is immediate. Otherwise take the homogeneous harmonic polynomial $H_N$ extending $a_N$. It cannot vanish on the whole complex cone $x\cdot x=0$. In fact vanishing implies divisibility by $q=x\cdot x$, by division in $x_3$ and substitution of both roots for generic $x_1,x_2$. An harmonic multiple $q^m H$, $H$ homogeneous of degree $n$ and not divisible by $q$, is impossible for $m>0$ since
$\Delta(q^m H)=2m(2n+2m+1)q^{m-1}H+q^m\Delta H$.
The same holds for $H_N^\sharp$. There is a nonzero cone point $u$ where both are nonzero since the rank-three quadratic $q$ is irreducible (or apply divisibility to the product). Put
\[
       v=\bar u/(2u\cdot\bar u),\qquad \omega(s)=s^{-1}u+sv.
\]
Then $\omega(s)^2=1$ in bilinear notation. The two polynomials $s^N A_X(t,\omega(s))$ and $s^N A_X^\sharp(t,\omega(s))$ have limits
$H_N(u)P_N(t)$ and $H_N^\sharp(u)P_N(-t)$ as $s\to0$, without conjugating the argument in the second evaluation. Both have exact degree $N$ and are coprime. Indeed the functions $e^{\pm ir}P_N(\pm1/r)$ solve the same radial equation for $rX$; their Wronskian is the constant $-2i$ from infinity and continues to all complex $r\ne0$. There is also no zero at $t=0$. Thus the resultant is nonzero for some complex angular argument, so not identically zero in the angular field. This proves (80). In particular the resultant can vanish on no real angular open set, by rational stereographic coordinates. On any radial patch as in the lemma we can choose a smaller open patch on which $A_X$ at the graph is nonzero, since a zero would also be a root of $A_X^\sharp$.

**Elimination.** The polynomial in $t$ with angular coefficients
\[
                  D=A_X A_Y^\sharp-A_X^\sharp A_Y                  \tag{81}
\]
vanishes along the given graph. It must vanish identically. Indeed use real rational stereographic coordinates $(s,v)$ on a smaller patch with nonzero radius derivative in $s$ and $A_X$ nonzero at the graph. If $D$ were nonzero, one could freeze $v$ in this patch so that the remaining polynomial in $(t,s)$ after clearing denominators is nonzero. Use $t$ as coordinate along a small real interval of that slice. Then $s$ is algebraic over $\mathbb C(t)$ on some subinterval. To justify this without any analytic assumption on the graph, discard multiplicities in the polynomial and avoid the finitely many poles, leading coefficient zeros and discriminant zeros of the resulting square-free polynomial in $s$ over $\mathbb C(t)$. A continuous root is locally an analytic branch there. A nonzero polynomial in $t$ alone could not vanish along the interval. But (79) gives on the same interval
\[
                   e^{2i/t}=-A_X^\sharp(t,\omega)/A_X(t,\omega),
\]
which would be algebraic over $\mathbb C(t)$. This is impossible: any polynomial relation cleared of denominators would continue to the punctured plane, and on $t=i y$, $y\downarrow0$, its highest exponential power dominates every lower one. Thus (81) is the zero polynomial.

By (80) and (81), $A_X$ divides $A_Y$ over the angular function field. The degree bound forces $A_Y=f(\omega)A_X$, with $f^\sharp=f$ by (81). This gives the radial assertion. Comparing highest coefficients, $a_N^Y=f a_N^X$; taking either their two real or their two imaginary parts with nonzero denominator gives the claimed $Q/P$. It also gives the stronger identities $P a_l^Y=Q a_l^X$ in every degree by the distinct polynomial degrees in (79). This proves the lemma.

A tempting direct descent in the $t$ coefficients is invalid: the ratio of the next-to-highest coefficient to the highest of $P_l$ is $-i$ for every positive $l$, so adjacent rows need not separate the two cross terms. The coprimality proof avoids that cancellation. There is no highest-degree argument here for an infinite angular distribution.

## 2. The reversing symmetry

Let two smooth positive radial graphs $a,b$ be interchanged by the half-turn about the incident axis. Suppose $h=(b-a)/2$ has a regular zero curve through a fixed pole of $R$. All that is needed here is a germ of these graphs at the pole. The condition holds for the single regular seam in the question. If two real even fields of the form (79) have zero traces on the graphs then they are **real-linearly dependent**. In particular no choice of finitely many spherical partial waves in a mixed total can realize the two even real directions required of a genuine match in the radial experiment.

Assume independence. There is a patch with nonconstant radius by the regularity of $h$, so §1 gives $P Y=Q X$. Here $P,Q$ are even under $R$ because both fields are, by harmonic projection and uniqueness of the two radial coefficients; they are not proportional. On the unit sphere let
\[
               J=P\nabla_S Q-Q\nabla_S P .
\]
This tangent vector field has zero divergence because $P,Q$ have the same degree. It is invariant under pushforward by $R$. On $P\ne0$, subtracting the equation for $X$ multiplied by $Q/P$ from the equation for $Y$ gives
\[
                         J\cdot\nabla_S(X/P)=0                     \tag{82}
\]
at each $r$. In fact $\nabla_S(Q/P)=J/P^2$ and $\operatorname{div}_S J=0$. Thus the entire radial function $X(r,\omega)/P(\omega)$ is fixed along a short angular flow segment of $J$ there. It is not identically zero as a function of $r$ since $P$ is one component of the top outgoing coefficient; the two radial exponential polynomials cannot cancel identically unless both vanish, by the argument of §1. Its real zeros are isolated. The two continuous radii, being zeros, are separately fixed along the flow. This proves $J\cdot\nabla_S h=0$, including on $P=0$ by density and continuity. Neither simple radial zeros nor a globally single-valued angular quotient are required.

Use the rotation by $\pi/2$ of the oriented tangent plane, denoted by $*$. Near the fixed pole $J=\lambda(h)*\nabla_S h$: the scalar multiplier is smooth by regularity of $h$, and constant along each local level by zero divergence of both vector fields. Work in a single local product chart for $h$, shrinking again so the image under $R$ is still in the larger chart. The half-turn preserves orientation, fixes the pole and reverses $h$, hence $\lambda(-s)=-\lambda(s)$ locally. In particular $J$ vanishes on the seam.

If $P$ is nonzero on an arc of the seam, then $Q/P$ is constant on the arc with zero normal derivative. Thus $Q-cP$ has zero Cauchy data on that arc, and is zero everywhere. For real spherical harmonics this follows also by differentiating the zero data and solving for successive normal derivatives in the equation in smooth coordinates, then using analyticity at any arc point. The same applies with $P,Q$ exchanged. Otherwise both vanish throughout the local seam. In local coordinates $(s,h)$ they are $h p(s)+O(h^2)$ and $h q(s)+O(h^2)$, with $p$ nonzero on some arc by Cauchy uniqueness. The tangential pairing of $J$ with $\partial_s$ is then
$h^2(p q'-q p')+O(h^3)$.
Its representation by $\lambda(h)$ forces the linear coefficient of $\lambda$ to vanish, since $(*\nabla_S h)\cdot\partial_s\ne0$. Oddness forces the quadratic coefficient to vanish too. Thus $q/p$ is constant on the arc. Once again $Q-cP$ has zero Cauchy data, a contradiction.

## 3. Meaning for attempts to remove a mixed illumination

A genuine fixed incident $e^{iz}$ has independent real phases in every open portion of a true exterior. If one projection vanished there, continuation to infinity would contradict its nondecaying incident. A genuine even total in a common source-ball experiment would be even as real and imaginary parts separately. The theorem shows that one cannot find a two-even-phase base point by adding any finite number of spherical standing-wave rows, of arbitrarily high but finite degrees, while keeping both zero graphs and the regular pole exchange. This concerns a search for **exact auxiliary centres**. It is stronger for that search than detecting the absence of a plane in the far asymptotic of a finite expansion.

There is an independent way to see the basic incompatibility of the ray conclusion with an actual plane, even if the angular expansion is infinite. In a genuine connected own exterior the analytic quantity $\Im(\overline{U_A}\partial_r U_A)$ on $r>0$ cannot vanish on an open set. At infinity it is $\omega_3+O(1/r)$, by outgoing differentiation. This fact does not imply that two zero graphs force the radial current to vanish in the infinite case. The determinant and the nonzero resultant in §1 are proved only for finite partial waves. If higher and higher degrees are used to approximate an infinite field, the data in the local zero equations must be approximate as well or the finite-dimensional degeneracy persists. There is no rate of approach supplied by the exact resultant argument.

## 4. A pressure gap near these exact mixed centres, uniform in degree

There is also a uniform implication for the actual two-pressure test, even when the mixed centre itself changes. Use the bounded housing, a fixed accessible ball $B_0$ (or uniformly clear balls of the same radius), the fixed-clearance bounded-length path to a larger sphere and the mass fraction (48) of [the full pressure estimate](phase-cost.md), including the assumptions there on the rooms and faces. We allow the toroidal experiment as well. Use the same full-kernel $w$, $m=\|w\|_2$, $w_0=w/(1+m)$ and $e=\|\beta-r(w)\|_{\rm TV}/(1+m)$ as there. For any bounded choice of centres $o$,
\[
 e+\int_{B_0}\left|\Im\{\overline{w_0}(x-o)\cdot\nabla w_0\}\right|\,dx
                                  \ \ge c>0 .                       \tag{83}
\]
The constant depends only on the bounds, radius, clearance and mass fraction. A uniform upper bound on $m$ can replace (48). In particular one need not take a degree-dependent constant in (49) for the auxiliary class of §1.

Indeed, if the sum tended to zero, use the whole-space potentials $V_j=c_jp+S\mu_j$ in (51)–(53), so $c_j=1/(1+m_j)$ and $\mu_j$ are uniformly bounded measures supported on the bounded own walls. Extract weak-* limits of the measures and limits of $c_j,o_j$, ball centres and path images. For the paths parametrize proportionally to arclength on a fixed interval and use uniform convergence on a subsequence. The resulting ball, path and exterior are in one connected open set at positive distance from all sufficiently late measures locally, by the assumed uniform clearances. The potentials converge there with every fixed derivative locally uniformly to the entire incident multiple plus outgoing layer $V=cp+S\mu$. This follows by weak-* convergence on continuous kernels with cutoffs removing neighborhoods of the observation points, and the uniform derivative bounds. On the balls the pressure error in (52) also tends to zero with first derivatives by the room-wall separation. Thus the angularly unrestricted real analytic expression
\[
                        \Im\{\bar V(x-o)\cdot\nabla V\}
\]
vanishes on the limiting ball and by continuation all the way to infinity. In the notation here $(x-o)\cdot\nabla$ acts on $V$.

When $c>0$, division by $|x|$ along a fixed ray gives the limit $c^2\omega_3$, impossible. When $c=0$, the incident has disappeared but (48) gives nonvanishing on the ball, since $m_j\to\infty$ and the convergence holds with the clearance margins. Multiplication of the displayed quantity by $|x|$ now gives the squared modulus of the outgoing far amplitude divided by $16\pi^2$. It is identically zero, hence Rellich and continuation give $V=0$, another contradiction. This proves (83).

For example, take any sequence of finite pairs as in §1, with the degree allowed to go to infinity, not necessarily even under $R$, living as comparison functions on the chosen balls. They need only have a common nonconstant radial zero patch somewhere in their own construction at each stage. The patch and the paired shapes can change. Form any complex combination $Z_j$ of the two real fields at each stage. Its centred radial current vanishes identically away from its centre by the lemma. If $Z_j$ and $w_{0,j}$ tend to each other in $H^1$ on the balls, their currents tend to each other in $L^1$ by the bounded $H^1$ norm of $w_{0,j}$ and Cauchy–Schwarz. Thus the complete pressure error cannot go to zero, irrespective of the rate of convergence, angular degree, or size of the real coefficients separately. When the balls avoid the mixed centres with a margin, $L^2$ closeness suffices with a smaller ball for the current by the interior energy estimate, keeping (48) on the original ball in the nonvanishing argument. This comparison uses an **exact** zero patch of the finite mixed pairs. It does not apply to general truncated pure-wave computations, where the patch residual is merely small.

## 5. The two toroidal seams, with no parity assumption on the modes

In fact if two independent real finite spherical fields about **any common point** vanish on two smooth transversely meeting surfaces, every complete embedded closed curve of their transverse intersection must lie on a sphere centred at that point. It is enough to have the zero traces in neighborhoods of the intersection except possibly at the centre. This prohibits every such pair in the two-meridian template, even before the evenness and pressure tests, with no bound on the number of degrees.

Measure $r,\omega$ about the expansion point. Suppose a complete intersection curve does not have constant $r$. Then there is an open arc on which both $r$ and $\omega$ have nonzero derivative along the curve. Indeed away from the centre the squared unit speed is $|r'|^2+r^2|\omega'|^2$. If the two derivatives were never nonzero together, one of these two summands would be identically one by connectedness, also on the punctured circle if the centre lies on the curve. An embedded circle cannot be contained in a ray, nor approach its centre at positive constant radius. This proves the assertion. At some point of this arc one of the surfaces is a radial graph locally, since otherwise the radial direction would lie in both tangent planes and be tangent to the intersection. The graph has nonzero differential by $r'\ne0$. Apply §1 to obtain $P Y=Q X$ with nonproportional real degree-$N$ harmonics $P,Q$.

On a smaller open arc of directions we can use an analytic quotient $f=Q/P$, interchanging the two if necessary, even if both vanish throughout the arc. In the latter case $P$ has a nonzero normal derivative somewhere by Cauchy uniqueness. Use $P$ itself as one local analytic coordinate on the sphere. The arc is relatively open in $P=0$ there and $Q$ vanishes on it, so $Q$ is analytically divisible by $P$ there. In either case $Y=fX$ holds throughout the angular neighborhood by continuity. The gradient of $f$ cannot vanish on the whole projected subarc: that would give constant $f=c$ there and zero Cauchy data for $Q-cP$, even in the common-factor case.

In ordinary space with $f$ independent of $r$, the equation
\[
                  2\nabla f\cdot\nabla X+X\Delta f=0
\]
forces $\nabla f$ tangent to both surfaces. On each, points with nonzero normal derivative of $X$ are dense by boundary Cauchy uniqueness: an open patch of vanishing derivative along with zero trace would permit zero extension from one side and interior continuation. Hence tangency holds up to the seam by continuity. The angular gradient is somewhere nonzero there, tangent to the intersection, yet orthogonal to the radial direction. This contradicts $r'\ne0$.

In [the toroidal geometry](core.md), both complete meridians lie in the plane $y=0$, one in $x>0$, the other in $x<0$. Each intersection of that plane with a sphere about the common expansion centre, if it contains an embedded circle, is a circle about the projection of the centre. Each embedded circle contained in it must be the whole circle, for example by the local arc property. Two such concentric circles cannot lie in the opposite strict half-planes. This proves the claim for the entire template. There is no restriction on the physical illumination in this particular test of *finite total fields*. The true unbounded pure-plane field does not have a finite total spherical expansion about any point.
