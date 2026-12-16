# NNT42. A low-tie or finite-growth alternative for the one-sheet disk

Take the axis-meeting one-sheet alternative of NRS-7, NRS-8, N260 and N277. Fix the actual coefficient-one incident wave throughout. Write $D=\mathbb C\setminus L$, with $L$ a nondegenerate full continuum. Use $a=\rho+iz$, $q=-\rho+iz$, and the conformal chart
\[
 x=\phi(a),\qquad \psi=\phi^{-1},\qquad
 \phi(\infty)=0,\qquad g(a)=-\log|\phi(a)|.
\]
Use the same chart in the $q$ variable. The physical cosine column $W$ continues on $D^2$ up to sign, including across the axis, by NRS-8. On the actual simultaneous curves its two entries satisfy, for a common determination,
\[
 W_h(q,a)=\pm\big(e^{h(q+a)}+S_h(q,a)\big),\qquad h=\pm k/2 .       \tag{1}
\]
$S_h$ is the physical entire sine part. The signs in (1) are locally fixed, not variable coefficients. Set $Z_h(q,a)=\sqrt{q-a}\,W_h(q,a)$. Then
\[
          (Z_h)_{qa}=\left(h^2+\frac1{4(q-a)^2}\right)Z_h .          \tag{2}
\]
In the outer $q$ annulus for bounded $a$, the $q$ monodromy of $Z_h$ is trivial, since the physical cosine changes sign once at infinity. All other estimates using $Z_h$ and its $q$ derivative are in absolute value and respect the weight determinations. The exchange of $a,q$ preserves $W$ up to sign, by physical signed-meridian symmetry and continuation.

Let $\mathcal C$ be the normalization of the reduced one-dimensional part of the simultaneous analytic set of NRS-8, retaining just the irreducible components carrying regular real physical charged arcs of either wall, and their interchanges. It is closed before normalization in $D^2$, since analytic components are locally finite. The real physical germ loci used here are those of NRS-7 with transverse flux. There is no repeated copy of a curve, even if it is reached by several paths. Local sign ambiguity at intersections with the half-sum zero set causes no extra copies, since NAG-04 excludes an entire half-sum common curve. Equivalently on each irreducible component an identity for one local determination continues, and the opposite determination cannot also be identically zero. Both projections are nonconstant on all retained components. Write
\[
                         m=\min(g(a),g(q)).
\]

**Alternative.** Either there are ties $g(a)=g(q)$ on $\mathcal C$ at arbitrarily small positive $m$, or all the following hold.

* Over an entire annulus $0<g(a)<\delta_0$ the portion $g(q)>g(a)$ is a finite holomorphic correspondence of a constant degree $d\ge2$. It satisfies $g(q)\ge\lambda g(a)$ for some fixed $\lambda>1$. No extension of the relation through a point of $L$ is assumed.
* For fixed sufficiently large $R_0$ and positive constants depending on the actual pair, all roots of that correspondence and all fixed exterior cosine tests obey polynomial bounds
\[
 \max_j |q_j(a)| \le C g(a)^{-P},\qquad
 \sup_{T\in K_0}\log(2+|W(T,a)|)\le C_{K_0}g(a)^{-P}              \tag{3}
\]
for compact exterior $K_0$, at small $g(a)$. The finite power in this estimate can depend on the actual pair. In particular the positive harmonic function $\sum_j g(q_j(a))$ in the annulus is $O(1+\log(1/g(a)))$, and has no atom on its outer circle.

This result addresses any genuine collar with no additional low ties, including the proposed saturation pattern of exactly two active roots and only real charged ties on a fully analytic entrance. It does not assume the ungrouped terminal rank estimate of NGR-3, which would already be too strong on one sheet. The proof also applies from the second section onward to a proper finite analytic active collar of degree at least two on the actual reduced set, whether or not additional components have ties. It does not assert that every Green endpoint is in such a collar.

## 1. Compact-fiber control and counting

First, $q$ is bounded over compact $a$ sets on the one-dimensional joint set. Here are details of the specialization of the N151 moving-circle argument, which in this case does not require toroidal period asymptotics.

Suppose $a\to a_0\in D$ while $|q|\to\infty$. Over a fixed compact $a$ tube the nonplane terms have modulus at most $\exp(C\sqrt{|q|})$. Indeed for large exterior anchors $a_*$ and larger $q$, the compact rotational source has squared range $-q a_*+O(|q|+|a_*|+1)$ with uniformly bounded source coefficients. Choose $a_*$ large enough that this expression does not vanish. A common square root can be taken on sectors and each of the two scattered continuations is a compact source integral with the same root sign for its two opposite exponents. The sine part separately has this bound by its series. Extend the weighted cosine estimate to a bounded $a$ path in $D$ by (2), starting the $q$ leg beyond the bounded path. The kernel is then bounded, and the double ordered integrals sum to at most $\exp(C\sqrt{|q|})$ since the leg lengths are $O(1)$ and $O(|q|)$. Finitely many paths and tubes suffice. Thus (1) places $q$ in an arbitrarily narrow cone about one of the imaginary semiaxes along a subsequence.

Use a sector of half-angle $\pi/4$ about this direction for $q$. In $a$ join a compact simply connected tube about $a_0$ to a far sector of half-angle $\pi/12$, also using buffered larger neighborhoods and smaller cores. The tube and sector together may be taken simply connected. Use the part up to $|a|=2\eta |q|$ with $\eta<1/8$ fixed. For large arguments the exact squared range is $-qa+O(|q|+|a|+1)$. On this product the physical scattered terms have the two opposite spherical exponents with a common range determination, up to the signs of the denominators. This follows first on the large exterior product by continuing the physical source where the relative error in $-qa$ is small, for either common sign, and then by the physical identification of NRS-8. In particular the log upper bound is $C\sqrt{|q|(1+|a|)}+C\log |q|$ on the large-coordinate part. At $|a|=\eta |q|$ the range differs from a chosen square root of $-qa$ by $O_\eta(1)$, so for the two exact scattered terms
\[
                 |s_+(q,a)s_-(q,a)|=O_\eta(|q|^{-2}).
\]
This applies to either cosine determination, with the physical entire sine part included. The planes multiply to one. Hence there are no joint zeros at this cut. At a test point on the cut one of the full fields has modulus $\ge \exp(-C_\eta |q|)$, by subtracting the two products and using the individual upper bounds.

For clarity the rest of N151 uses only these estimates. Each choice of determination over the tube has a full entry with this lower bound at the test point and log upper bound $C_\eta |q|$ on the enlarged region. Its number of zeros in the smaller corridor through the cut, counting multiplicities, is $\le C_\eta |q|^D$ for an exponent independent of small fixed $\eta$. In the log sector take disks with fixed radii and fourfold buffers and overlapping chains from the test disk of length $\le C(1+\log |q|)$. The enlarged radial endpoint is twice the cutoff, so the constant in the chain length can be fixed independently of $\eta$. A fixed compact tube costs only finitely many additional disks. Three circles on radii $1,2,4$ in disk units transports log lower bounds on disk maxima, losing at most a factor two and $C_\eta |q|$ on each step. Jensen from each such maximizing point on a disk enlarged by three radii bounds the count on the unit disk. This proves the polynomial bound, absorbing the logarithmic number of disks. The one-dimensional joint multiplicity in the projection to $q$ is bounded by this count by local divisibility.

Use the nonnegative subharmonic weight of N151 on the smaller $a$ corridor, zero off it, positive at $a_0$ and bounded by $C(1+|a|)^6$. Explicitly use $(r^6-R^{12}r^{-6})\cos(6\theta)$ for $r>R,|\theta|<\pi/12$, extended by zero, and harmonically replace in a bounded regular subdomain containing $a_0$ and overlapping the positive sector. This majorizes the old weight and is subharmonic. Sum over the normalized joint fibers through the cut, with projection multiplicities and counting each reduced branch only once. The resulting nonnegative function of $q$ is continuous subharmonic, by finite local projections over compact pieces and absence of roots on the cut. It is $\le C_\eta |q|^{D+6}$. Its support lies in $|\Re q|\le C\sqrt\eta |q|+C\sqrt{|q|}+C\log |q|$ by (1). Choose $p>D+6$, then $\eta$ small so the support is strictly within $|\theta_q|<\pi/(3p)$ for large $|q|$. Comparison there with a fixed multiple of $|q|^{-p}\cos(p\theta_q)$ plus an arbitrarily small multiple of $|q|^p\cos(p\theta_q)$, first on truncations and then sending the outer radius to infinity, gives decay to zero. This contradicts the positive test weight near $a_0$. Thus the compact-fiber assertion holds.

Now suppose ties do not occur for $0<m<\delta_0$, decreasing $\delta_0$ if needed. Over compact subsets of $0<g(a)<\delta_0$ the active portion $g(q)>g(a)$ is proper. Escape to $L$ is excluded by the Green inequality, escape to infinity by the compact-fiber assertion and escape through equality by the absence of ties. It thus has a constant finite degree $d$, with the same degree on exchange by symmetry. The lower bound $d\ge2$ follows without a terminal pricing hypothesis. Take the finite compact physical measure $\nu\le -\Delta m$ of NRS-7 with mass $>4\pi$, restricted to regular subarcs. Its minimal potential $v$ is $\le m$ by comparison on exhaustion. A Brownian path on $\mathcal C$ tends to $m=0$ almost surely at death. Indeed each projection in the disk chart is Brownian under its conformal clock and either exits the disk or stops with an interior limit, almost surely different from the pole by point polarity. Both cannot stop with interior nonpole limits, by proper local normalization in $D^2$ and escape of transient paths from compact subsets. Transience here follows also from the bounded nonconstant holomorphic projection, or by projecting occupation to the disk on a chart off its discrete branching set.

For small $t>0$ below the source and below $\delta_0$, take a regular level of $m$. The measure of $-\Delta\min(1,m/t)$ is exactly $|\nabla m|\,ds/t$ on this compact level, as $m$ is harmonic below it. The bounded superharmonic function is its minimal potential, by the preceding Brownian limit and bounded convergence on exhaustion. Symmetry of Green potentials and conformal change give
\[
  4\pi< \nu(\mathcal C)
   =\frac1t\int_{m=t} v|\nabla m|\,ds
   \le \int_{m=t}|\nabla m|\,ds=4\pi d .                             \tag{4}
\]
This avoids a claim that the entire high-$m$ region is compact. On a slightly smaller annulus the positive difference
$\min_j (g(q_j)-g(a))$ is superharmonic. It is the minimum of finitely many harmonic branches off isolated branch values and extends there continuously by properness, hence superharmonically. Comparison with a small multiple of $g(a)$ from a fixed inner circle, using nonnegativity at the outer boundary, gives $g(q_j)\ge\lambda g(a)$ for some $\lambda>1$.

## 2. A common profile price is controlled by the root envelope

Put $t=-\log \delta$, $\delta=g(a)$. For $t\ge t_0$ and $t_0$ large define
\[
 s(t)=\max\{R_*,\,\max_{\delta\le g(a)\le e^{-t_0}}\max_j|q_j(a)|\},
 \qquad
 F(t)=\max_{T\in\mathcal T}\ \sup_{\delta\le g(a)\le e^{-t_0}}
             \log(2+|W(T,a)|).
\]
The set $\mathcal T$ consists of finitely many fixed exterior anchors as specified below. Compact portions of paths omitted in this definition cost fixed constants. The floor $R_*$ will be a large fixed constant. Let $d_0>0$ be small with $e^{d_0}<\lambda_0<\lambda$. We prove
\[
 F(t)\le \max\{F(t-d_0),C s(t)\}
       + C\{\delta^{-P_0}(1+\sqrt{s(t)})+s(t)\}                       \tag{5}
\]
for a fixed absolute exponent $P_0$, for example $30$. This deliberately crude power does not control the small-growth alternative.

Here and below all exterior-circle bounds hold for both entries. For $g(a')= e^{d_0}\delta$ near the boundary, and $|q|$ in an enlarged fixed remote circle, the starting estimates are
\[
 \log(2+|\partial_q Z_h(q,a')|+|Z_h(q,a')|)
          \le F(t-d_0)+ C\delta^{-P_0}
                 \qquad(g(q)\ge\lambda_0\delta),                    \tag{6}
\]
where in (6) we take $g(a')=e^{d_0}\delta$ so that there is a strict radial gap. We give details on the paths and the extension to large $q$ to make explicit the uniform dependence on the outer radius.

The inverse $\psi$ is meromorphic univalent in the disk with pole at zero. It is bounded on each fixed outer collar. On the region from a fixed small positive radius to $1-c\delta$, Cauchy's inequality gives $|\psi'|\le C\delta^{-1}$ and the lower bound $|\psi'|\ge c'\delta^5$ suffices. For the latter apply the ordinary univalent distortion and growth bounds to $1/(\psi-p)$, $p\in L$. Its derivative has modulus at least $c'\delta$ there and $|\psi-p|\ge c'\delta^2$. By the disk covering estimate for univalent maps on disks of radius comparable to $\delta$ in this region, separation by $c\delta$ in the chart implies separation by at least $c'\delta^6$ in physical coordinates. The constants can depend on the fixed inner radius and on the gap factors.

Choose a fixed small chart radius $r_*$ so the circle of radius $r_*$ maps far into the exterior. Use as anchors $\mathcal T$ the images of an even uniform finite angular net on that circle, of mesh at most $\pi/12$. For $|\phi(q)|\ge 2r_*$ in (6), use a $q$ path from the anchor nearest to its direction, turning on $r_*$ then going straight radially to $\phi(q)$. For $a'$ use the antipodal anchor, a radial path to $|\phi(a')|$, then a circular turn there. In the chart the two paths stay separated by at least $c\delta$ by the radial gap. The same estimates hold throughout small $q$ disks of radius $c'\delta^6$ in physical coordinates, shrinking the gap slightly, since on a smaller chart disk the Koebe covering estimate applies once more. On both paths $g\ge e^{d_0}\delta$. The two initial traces of the weighted product are bounded by $C\exp F(t-d_0)$, using exchange symmetry and fixed compact parts of the paths. The physical lengths are $\le C\delta^{-1}$ and $|V|\le C\delta^{-12}$ for the multiplier $V$ in (2). Successive integration of (2) on the two paths has the two ordered factorials as in §1. This bounds the additional log cost by $C\delta^{-7}+C$. Cauchy on the smaller disks bounds the first derivative. All the calculations take place on determinations of the disjoint coordinate paths and absolute values are invariant under their signs.

For the remaining bounded $q$ range in (6) the same argument works with an exterior compact $q$ path. To specify the uniformity, include all $q$ with $|\phi(q)|\le 3r_*$ down to a fixed positive chart radius as small as required for any fixed launch circle. Choose the $q$ anchor near its angle, turn on $r_*$ and move radially to the endpoint, even if the radial interval goes inwards. Use the antipodal radial leg for $a'$ and its final turn as before. Separation is now by a fixed constant and the compact initial trace portions have fixed cost. This proves (6) on any fixed bounded $q$ range, with the same original anchor set.

Choose a launch circle $|q|=R_1$ so large that $|q|>2|a|+2$ for every $a$ on the paths from the original anchors to any of the above $a'$ endpoints. Such paths remain in $|\phi(a)|\ge r_*$ and their whole union is bounded. For all these intermediate $a$ the preceding exterior compact $q$ estimate applies at the launch circle. Indeed, when the intermediate $a$ stays in a fixed compact away from the boundary the estimate follows just by compactness, and otherwise its radial separation from the launch paths is fixed and the same antipodal construction applies. Extend from this circle to $Q\ge R_1$ by a radial $q$ path and the original $a$ path. The first trace has the launch estimate, and the other, at the fixed anchor, costs $\exp(C\sqrt{Q+1})$ as in §1. The kernel $V$ is bounded on this rectangle. Including a fixed buffer for Cauchy, the resulting bound for $|q|\le Q$, $g(q)\ge\lambda_0\delta$, is
\[
 \log(2+|\partial_q Z_h|+|Z_h|)(q,a')
       \le F(t-d_0)+ C\delta^{-P_0}(1+\sqrt Q).                     \tag{7}
\]
In particular the coefficient of $F$ is one. By the same exterior launch argument with $g(a)\ge\delta$ and price $F(t)$, at a final endpoint instead of $a'$ one has the estimate
\[
 \log(2+|\partial_q Z_h|+|Z_h|)(q,a)
       \le F(t)+ C\delta^{-P_0}(1+\sqrt Q)
                 \quad (R_1\le |q|\le Q).                            \tag{8}
\]
This also bounds any fixed compact exterior test set by the construction of (6) with fixed separation from the collar.

For the passage from $a'$ to $a$ in (5), vary $a$ on one radial path with $\delta\le g(a)\le e^{d_0}\delta$. Its physical length is $\le C$ by Cauchy. Use the fixed $q$ region $g(q)\ge\lambda_0\delta$, $|q|\le Q$, taking $Q\ge R_*$ large enough for the bounded parts of all the connecting paths. The physical separation from every moving $a$ is $\ge c\delta^6$ there by the same disk argument. In this region put
\[
 \mathcal M=\sup_q w(q)^{-1}|\partial_q Z_h(q,a)|,\qquad
 w(q)=\begin{cases}\delta^{-12},& |q|\le R_2,\\1,& |q|>R_2,\end{cases}
\]
where $R_2$ is a fixed sufficiently large radius and $R_*$ is still larger. Thus $|V|\le C w(q)$. Any two $q$ points in the region can be joined there at $w|dq|$ cost $\le C(\delta^{-13}+Q)$. Indeed a point near $L$ can move radially in the chart to a fixed compact circle and then along it. Choose $R_2$ to contain these paths starting at chart radii $\ge r_*$, and use the compact remaining band and the full exterior for the rest. More precisely one can use radial physical legs outside a large circle, and radial chart legs on a fixed compact subannulus for intermediate points, with these latter paths included in the choice of $R_*$. This argument also works at boundary points by limits from the region.

At each moving $a$ choose any one root $q_j(a)$ present in that region. For $Q=s(t)$ this is possible by the Green gap and the definition of $s$. Formula (1) and the entire sine bound from the compact source give a primitive value of modulus $\le\exp(C s(t))$. Integration in $q$ thus gives on the whole region
\[
 \sup |Z_h|\le \exp(C s(t))+ C(\delta^{-13}+Q)\mathcal M .
\]
The absolute value is legitimate even when the primitive determination changes sign along a closed path. By (2), the variation at fixed $q$ of $\partial_q Z_h/w(q)$ along the radial $a$ path is bounded by $C\sup|Z_h|\,|da|$. Integrate and apply Gronwall with (7) as initial value. Evaluating at all the fixed anchors and taking all radii in the terminal window yields (5). No derivative of a chosen root and no integral representation valid only on one side of a pole has entered this passage.

## 3. A hypothetical super-polynomial envelope gives a normal window

Put $P=100>2P_0+5$. Suppose $s(t)$ has no polynomial bound in $1/\delta$: equivalently for this step $\log s(t)/t$ is unbounded. In fact the argument only needs unbounded excess over the line of slope $P$ with unbounded slope on its increasing records. Put
\[
 y=\log |x|=-e^{-t},\qquad B(y)=\log s(t),\qquad A(t)=B(-e^{-t}).
\]
$B$ is convex and increasing in the nonstrict sense, by the maximum principle on the inverse annulus for the subharmonic maximum of the finitely many log moduli. More explicitly the circular maximum is convex by comparison with affine functions of $\log|x|$; its increasing running maximum with a constant floor is still convex. At any large increasing record of $A(t)-Pt$ we have
\[
 s(t-\ell d_0)\le s(t)e^{-P\ell d_0}.
\]
Iteration of (5) and summation of these geometric bounds give
\[
              F(t)\le C s(t)
\]
there, since $e^{P_0t}(1+\sqrt{s(t)})=o(s(t))$. Thus, by (8), at this very $a$, uniformly for each fixed $C_1>1$,
\[
 \sup_{R_1\le |q|\le C_1s(t)}\log(2+|\partial_q Z_h|+|Z_h|)
                 \le C_0s(t)+o_{C_1}(s(t)),                         \tag{9}
\]
with $C_0$ independent of $C_1$. The freedom to choose the outer multiple after obtaining $C_0$ is important.

We can take such records at centers $y_n=-\delta_n$ with $b_n=B'_+(y_n)$, $\delta_n b_n\to\infty$ and
\[
 B(y_n+v/b_n)=B(y_n)+v+o(1)                                         \tag{10}
\]
uniformly for bounded real $v$. To see this, the running maximum of $A(t)-Pt$ is locally absolutely continuous and its derivative vanishes away from the contact set, agreeing with the derivative of $A(t)-Pt$ at almost all points of contact. Its growth divided by $t$ is unbounded, so there are records where $e^{-t}B'_+(-e^{-t})$ is arbitrarily large. Start at such a record with derivative $b$ in $y$. Try the forward interval of length $2D/b$ for $D$ large. If the right derivative at the end exceeds $(1+\epsilon)b$, restart there. All failed trials have total length at most $2D(1+\epsilon)/(\epsilon b_{\rm initial})$, arbitrarily small compared with the initial distance to $0$. Since the derivative is locally bounded, a trial succeeds. Throughout, the derivative in $t$ remains $>P$ by convexity, so all these are still records. Taking the center of the successful trial and then $D\to\infty$, $\epsilon D\to0$ gives (10).

Set $s=s(t_n)$ and choose $|x_n|=e^{y_n}$ where the height modulus $s$ is attained. This is possible since the running maximum is strictly increasing at these points. Use
\[
 x=x_n e^{u/b_n},\qquad a(u)=\psi(x).
\]
These charts exist on disks tending to the entire $u$ plane. On every fixed disk $g(a(u))=\delta_n(1+o(1))$ and $\sup|a'|=O(1/(\delta_n b_n))=o(1)$. By (10) the unordered $d$ roots satisfy
\[
  |q_j(u)|\le s e^{\Re u+o(1)}.
\]
Pass to a subsequence of all the elementary symmetric coefficients of $q_j(u)/(s e^u)$. They are normal on every compact and every limit is entire bounded, hence constant. By continuity of polynomial roots as unordered multisets, uniformly on compact sets,
\[
                \{q_j(u)/s\}_{j=1}^d \longrightarrow
                \{\alpha_j e^u\}_{j=1}^d,\qquad
                  |\alpha_j|\le1,\quad |\alpha_1|=1.                 \tag{11}
\]
No unramified assumption has been made.

## 4. The pure planes force all $d$ heights into the same growing window

Suppose some $\gamma=\alpha_j\ne\alpha_1=\alpha$. Take $h=k/2$, choose $\theta\in[-\pi,\pi]$ with $\alpha e^{i\theta}=1$, and use the path from $0$ to $i\theta$, then horizontally to $X+i\theta$ with $X$ large fixed. The physical $a$ length is $o_X(1)$. On this path the starting bound for the **full** $q$ region $g(q)\ge\lambda_0\delta_n, |q|\le C_Xs$ is $C_0s+o_X(s)$ on the log scale. For the compact part take the initial radial step estimate (5) and its proof at the record, which bounds $\mathcal M$ there over the whole compact region with the same kind of constant independent of $X$. For the outer part use (9). Increase $C_0$ once if needed. Choose $C_X$ large enough for all the roots. The Green gap keeps every one in the $q$ region.

At each point take a root in the cluster $\gamma e^u$ to give the primitive. Its log upper bound by (1) is
\[
                 hs\,\max\{1,e^X\max(0,\Re(\gamma/\alpha))\}+o_X(s).
\]
This also holds for $\gamma=0$. In the Gronwall argument of §2, the extra log cost is now at most $C(\delta_n^{-13}+C_Xs)o_X(1)=o_X(s)$. Consequently the greatest log modulus of $Z_h$ at the end is bounded by the maximum of $C_0s$ and the last display, up to $o_X(s)$. But (1) on the $\alpha$ cluster at the end has log modulus $hse^X+o_X(s)$, since the entire sine error is $\exp(o_X(s))$. Choosing $X$ large gives a contradiction. It follows that all $\alpha_j=\alpha$.

## 5. The radial correction for the two actual exponents

For completeness here is the N171 comparison in this setting, with real $h=\pm k/2$ and a finite degree $d$. Write $M=d^{-1}\sum q_j$, so $M/s\to\alpha e^u$ and $M'/s\to\alpha e^u$ on compact sets by (11) and Cauchy. Fix either sign $h$, take $\theta_h\in[-\pi,\pi]$ with $h\alpha e^{i\theta_h}=k/2$, and set
\[
      X\le\Re u\le X+2,\qquad |\Im u-\theta_h|\le\eta,\qquad
      m_h=\Re(h M).
\]
Use a fixed enlarged outer $q$ annulus $c_Xs\le |q|\le C_Xs$ containing the roots with margin there. On the initial vertical side, integrating as in §4 first along the imaginary axis and then horizontally gives
\[
 \sup \log(2+|\partial_q Z_h|)
        \le s\max\{C_0,(k/2)e^X\}+o_X(s)
\]
on this annulus. Take $X$ large and $\eta$ small. Then $\partial_{\Re u}m_h\ge c_Xs$ inside, and $m_h$ on the vertical line at $X+1$ exceeds this starting log bound by at least $c'_Xs$.

Let $N=\sup|\partial_q Z_h|$ over this annulus and $\epsilon_s=\sup |a'|=o(1)$ in the rectangle. A root with $\Re(hq_j)\le m_h$ and the integration paths of length $O_X(s)$ give
\[
                    \sup|Z_h|\le C_X\sqrt s\,e^{m_h}+C_X sN .
\]
Use (2) on each horizontal segment. The initial contribution to $N$ is multiplied by at most $e^{O_X(\epsilon_s s)}$. The forcing term is bounded by $C_X\epsilon_s\sqrt s$ times the convolution of $e^{m_h}$ with $e^{C_X\epsilon_s s x}$ in horizontal distance $x$. Since $m_h$ is increasing at rate at least $c_Xs$, on $X+1\le\Re u\le X+2$ this proves
\[
 N\le C_X(\epsilon_s+e^{-c''_Xs})\,s^{-1}\sqrt s\, e^{m_h},\qquad
             |Z_h|\asymp_X \sqrt s\,e^{m_h}                           \tag{12}
\]
throughout the annulus. For the lower bound use a root with $\Re(hq_j)\ge m_h$ and the oscillation bound again.

Inside this last rectangle take a small fixed $u$ disk and a common $q$ disk of radius $c s$ containing all the roots above it, with ample margin in the annulus. This is possible by (11). Use a fixed determination of $\sqrt{q-a}$ there. The logarithmic derivative $L=(Z_h)_q/Z_h$ is $O(1/s)$. In (1) the derivative in $q$ of the weighted plane dominates the other terms at every root by (12) and the entire sine estimate. The full scalar zero on each sign is therefore simple. Opposite determinations cannot coincide since the half-sum does not vanish there. The normalized reduced roots are thus disjoint graphs on the disk, since one fixed scalar simple zero has only one local analytic germ. Signs remain fixed on each graph.

Write $\Delta=q_i-q_j$. Taking the ratio of (1) gives
\[
 h\Delta+\tfrac12\log\frac{q_i-a}{q_j-a}-\int_{q_j}^{q_i}L(t,u)\,dt
                       =i\pi n_{ij}+O(e^{-c s}).                     \tag{13}
\]
The logarithms and the integral use the common disk and the straight segment. Shrink the disk if necessary. The quotient of the sine error by the plane and its derivatives are exponentially small on the convex hull of the roots with a buffer, since the real plane exponent is positive of order $s$ there. Its log difference for a pair is thus also $O(e^{-c s}|\Delta|)$ after decreasing $c$. Therefore $n_{ij}$, a constant integer on the disk, cannot be zero for distinct graphs. We obtain
\[
 \Delta=i\pi n_{ij}/h+O(|n_{ij}|/s),\quad
 |\Delta|\asymp |n_{ij}|,\quad
 \Delta'=O(|n_{ij}|/s)
\]
on a smaller disk by Cauchy. In particular $q_j'=M'+O(1)$. Set $D_h=(\partial_u Z_h)/Z_h$ at fixed $q$. Differentiating the actual identity at a root gives
\[
 D_h(q_j,u)=h(q_j'+a')+\frac{q_j'-a'}{2(q_j-a)}
                       -L(q_j,u)q_j'+O(e^{-c s})=hM'+O(1).
\]
By $(D_h)_q=L_u=O(1/s)$ the same estimate holds throughout the common disk, after a further fixed shrink. The exact mixed equation implies
\[
 L_u+L D_h=a'\left(h^2+\frac1{4(q-a)^2}\right),\qquad
                      L=\frac{ha'}{M'}+O(s^{-2}).                  \tag{14}
\]

On any fixed $u$ disk, even outside the growing rectangles, the quantities
\[
 T_h(q_j)=\left(1-\frac{a'}{M'}\right)q_j
               +\frac1{2h}\log\frac{q_j-a}{M-a},
 \qquad J_h=d^{-2}\sum_{i,j}(T_h(q_i)-T_h(q_j))^2
\]
are defined for large scales by (11), using the log near one. $J_h$ is single valued holomorphic through all branch points and is $O_D(s^2)$ on each fixed disk. On its own smaller growing disk (13) and (14) give
\[
 J_h=C_h(1+O(s^{-2})),\qquad C_h=d^{-2}\sum_{i,j}(i\pi n_{ij}/h)^2 .
\]
For the real exponents the nonzero leading squares are all **negative real**. Thus $c\le |C_h|\le Cs^2$ since $d\ge2$. Three circles on $J_h/C_h-1$, centered in the small disk, propagates this to $J_h/C_h=1+O_D(s^{-3/2})$ on any fixed disk: take the fixed outer radius so large that its interpolation weight is below $1/8$. Do this for both signs, with the very same $M$ and correspondence.

In the positive-sign growing disk, with $B_*=1-a'/M'=1+o(1)$, uniformly for both signs,
\[
 T_{\pm h}(q_i)-T_{\pm h}(q_j)=
 \Delta\left(B_*\pm\frac1{2h(M-a)}+o(s^{-1})\right).
\]
The sum of squares there has modulus comparable to the sum of squared moduli by (13). Consequently
\[
       s(J_h/J_{-h}-1)=\frac{2s}{h B_*(M-a)}+o(1)
                       \longrightarrow \frac{2}{h\alpha e^u}.
\]
The left side differs from a constant in $u$ by $o(1)$ from the propagated bounds. This is impossible. The coefficient $1/(2h)$ here comes from the three-dimensional radial weight, and the common moving term in (14) could not have been dropped before comparison.

## 6. Scope

Thus $\log s(t)=O(t)$. This gives (3) with some finite exponent by (5) and (8). The contradiction as stated uses unbounded logarithmic slope on records, so it does **not** furnish an absolute exponent for $s$. The harmonicity of $\sum_j g(q_j)$ follows by summing harmonic branches and removing isolated finite branch values. The logarithmic bound follows from (3) and $g(q)=\log|q|+O(1)$ at infinity. A positive boundary atom on the outer circle would give growth at least of order $1/(1-|x|)$ along its radius by Poisson comparison on the annulus. This excludes atoms, including on a rough physical continuum, as no boundary identification through $\psi$ enters the estimate.

Additional low ties, including any real ones accumulating at an unentered rim point, are not controlled here. Nor does logarithmic growth exclude a diffuse singular measure. The pure-plane obstruction in §§4–5 would change in the presence of an extra entire incident wave. In particular the mixed double-wall examples cannot be inserted in (1) with the same $S_h$ bounds. No conclusion on uniqueness of all nested pairs follows without further arguments.
