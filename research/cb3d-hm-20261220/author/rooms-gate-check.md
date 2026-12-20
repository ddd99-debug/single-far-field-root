# HM rooms author cross-check of the finite gate obstructions

Author-side record, 2026-12-20. No independent verification verdict. I checked the local obstruction (TD1) and its physical application, the first displacement argument (TF1)–(TF4), and the critical continuation (GT1)–(GT5), including the dependence on (T7). I found no blocking error under the stated hypotheses. The estimates below specify where constants depend on the chosen body and where angle variables must remain free.

The first obstruction concerns one nontrivial real projection of a zero-wall field. The second needs the two real components of the original traveling-wave experiment, the symmetry $J$, the stated free generator and a genuine interior return of the comparison field. The former excludes the actual first pressure equation for every admissible finite gate with the specified collar. The latter rules out exact affine cancellation on the fixed sufficiently small gates of gate-turn. Neither argument answers the full mirror problem for an arbitrary exposed graph.

## Versions checked

Paths are relative to the sibling hm-20261220 directory, except for mirror-turn-union in hm-mirror-20261220. SHA-256 is of each source file as read.

|File|SHA-256|
|---|---|
|tangent-disk.md|d3444b3a72f848dd80207c4adbcc448922184d19c027b885a9e4b19b98865fe9|
|turn-first.md|c1706001a02b985af7b41df8a61dd68ae64eb90c2028e5cfce79483f65115a03|
|gate-turn.md|db584b8d5b4e5262ab4684ce9c42eeaad6d5571161efcba2405a1bb2721b2299|
|turn.md|94e721cbb4365960d438a8534b742468ee7bf533982d4e20665bce8932f1844f|
|turn-transfer.md|4688235e610648eadf33f5554b0d2929d70040e67c10bcfbeb391dc2c25616c4|
|mirror-turn-union.md|4053f87386bb53b92df8c4d810ea1fbcae8da38c2110081b96d5e61deb962988|
|gate.md|e0dc299db065b875da9b2df53a246d000cb73d1ecbf02fe5bac92af8b062d5e7|
|throat-geometry.md|b89c2123e6c88673d56f8b96235952d6b7c683ededb1c7acfa49abfd793f831d|
|rim-moments.md|c9b6beda66172a0da7a2f59107d1f8bd5562e82601fa0fac7dc181468b3d9f2a|
|ports.md|d512f4c40da45c09d51aead6ebf603a4e445ae40355115db24530889b2c1b5ec|

## 1. Tangent disks

Use a real analytic germ $\gamma$ at zero. In the stated complex tube put $X+iY=\gamma(t)+uv$. The free kernel cut at real source $P$ is precisely the closed disk $P-X\perp Y$, $|P-X|\le |Y|$ when $Y\ne0$. Its projection on the inward normal has half-length $|Y-(Y\cdot e_1)e_1|$. This is $O_K(|t|^2)$ even when $\Im t$ dominates $\Re t$. First fix the transverse box size $L|t|$ to cover the disk, then take $C_K$ so large that $\tau\Re t>\tau C_K |t|^2$ pays for both the normal padding and the smooth graph's quadratic error on the box. The two square root factors for $|Q_s|$ are distances in the axial/radial half-plane to the points $(0,\pm s|Y|)$. The smaller distance is at least $|t|^2$ on the box boundary by the padding, hence $|Q_s|\ge |t|^4$. If $Y=0$ use the ordinary real bound. The same fixed box is admissible locally, so no differentiation of moving boundary data is required. Continuation on neighboring boxes agrees by Green's real formula and the straight complex segment. Equivalently one can use the cut-free principal square root throughout.

A long truncated Taylor series alone would have a volume error. The analytic Cauchy solution with polynomial value and normal derivative on a plane avoids this error, matches the prescribed real jet by the PDE and is defined in a full ball. Its difference from the actual solution on the real box, through first derivatives, costs $O_j(|t|^j)$ by smooth Taylor expansion. The Green kernel and any prescribed finite number of derivatives have a fixed inverse-power cost independent of $j$. This gives the claimed uniform asymptotics, including the observation derivative in $u$.

For the finite-order input one lifts by a factor $e^{ks}$ and uses odd extension in wall-normal coordinates. The elliptic divergence matrix in these coordinates has vanishing normal/tangential cross entries at the wall, hence the reflected matrix is Lipschitz. The frequency inequality in rim-moments §5 bounds the frequency above towards zero and gives a power lower bound on surface mass. It excludes infinite order for a nontrivial component. The minimum transverse order on an arc is finite since otherwise all derivatives vanish there. On shrinking the arc the lower transverse coefficients vanish identically. Their tangential derivatives remove all terms containing the edge variable in the leading polynomial. A real two-dimensional harmonic homogeneous polynomial vanishing on both perpendicular rays has even degree $m$ and a simple angular zero on the inward ray. Thus $F_u=c_0t^{m-1}+O_K(|t|^m)$, $c_0\ne0$.

With $P_j$ the degree $j$ jet of the actual offset, the real mean-value estimate and the complex jet estimate give $F(t,P_j(t))=O_j(|t|^{m+j})$ for $j\ge2$. On $|u|=K|t|^2$ the first linear term around $P_2$ is bounded below by a positive constant times $|t|^{m+1}$ with error $O_K(|t|^{m+2})$. Rouché and the derivative estimate give the simple holomorphic root and then all orders by integration on the segment between the root and $P_j$. There is no need to extend a solution through the material.

For the application of the first pressure equation, the negative chamber solution and $Z$ have equal zero traces on $\Sigma$ and equal normal derivatives with a *common* orientation. Thus their outward fluxes there cancel. The glued function is weakly Helmholtz in the local open fluid and smooth to the own smooth wall by homogeneous Dirichlet regularity. The edge is on the boundary. Reflection then produces the second interior zero sheet on the exposed side in $G_B$. A nontrivial projection is guaranteed by continuation to the actual incident wave plus a decaying field. No return from the positive room is used.

Using $B$ for sphere radius, the substitution $s_b=-v_e+a^2t/(B^2v_e)$ gives $r^2=a^2(1+2S)$ and $\gamma'(0)=a(1,\theta)$, with $v=e_x$ transverse. The flat expression (TD2) is analytic on the punctured tangent disk for large $C$. Along $1/t=C+1+in$ the factor $L$ has modulus tending to $e^{-C-1/2}$, the first term tends to zero and the multiplier of $L$ tends to $(B(1-v_e)+a)(1+a^2\theta_z/(100B))>0$. This contradicts the uniform quadratic bound. Flatness on the real axis alone gives no such contradiction, as seen from $e^{-1/\sqrt t}$ on this disk.

## 2. Physical origin and estimates of (T7)

Set $y=-x$, $t=r-a$, $z=y-it$, $b=y+it$. Work with the real pair of the original total field, taking $w=\sqrt r\,U$ componentwise. Then
\[
4w_{zb}=-P((b-z)/(2i))w,\qquad
P(t)=K^2+(a+t)^{-2}(\partial_\phi^2+1/4).
\]
In particular the radial correction is positive, and both columns use the same operator. At a real wall point the trace of $w_z$ is a common complex scalar times the real pair $q_A$, with scalar $\sqrt r(\nu_y+i\nu_r)/2$ up to orientation. Its nonvanishing follows from $\nu_y\ne0$. It is only divided out on the original real graph.

### Analytic bounds

Two scales of translations should be kept separate. Translate angle by a small parameter on an entire fixed neighborhood of the circle, using a cutoff on the **macroscopic** scale. Preserve $n=y-f_*(t,\phi)$ at the wall by the corresponding difference of wall graph values. On a positive box at $t_0$ translate $t$ by $t_0\tau$ times a smooth cutoff on scale $t_0$, also preserving $n$. A derivative of this latter cutoff is paid for by the factor $t_0$. A bare unscaled angular shift cut off on the $t_0$ scale would lose this estimate. The maps so constructed have small analytic $W^{1,\infty}$ perturbations, uniformly for small common parameter disks. The fixed negative collar needs only its actual smooth angular-analytic formula with bounded derivatives on a common strip. On the positive side the exponent has exponentially small modulus for $|\Delta t|<c t_0$ since $\Re(1/t)\gtrsim 1/t_0$ there.

The truncated own-exterior operator with the exact radiation map is invertible by the usual Fredholm and uniqueness argument. Local pullbacks leave the infinity condition unchanged. The Neumann series gives the angular strip in $H^1$, and Fourier interpolation against smooth physical bounds gives all fixed orders on a smaller strip. For the scaled shifts near a positive wall box, the conormal is obtained by testing the pulled-back weak equation on trace extensions. Restriction/rescaling of this estimate in $H^{-1/2}$ costs powers of $1/t_0$. Tangential parameter differentiation by Cauchy on smaller disks and local Sobolev embedding suffice for pointwise analytic Cauchy data with a fixed power loss. For the first-order system in $n/t_0$ the analytic tangential coefficients are uniformly bounded, since the normal leading coefficient is nonzero and $r\ge a/2$ in the real box. The $N$-fold iteration bound is $(C N)^N |n/t_0|^N/N!$. These constants may depend on $a$. The solution agrees on the true side by Cauchy uniqueness.

For each fixed jet order subtract sufficiently many terms of the physical transverse Taylor expansion with angular-analytic coefficients. The real sample in the box has arbitrarily high power smallness, the holomorphic bound has fixed polynomial loss. Applying the two-constants inequality in each variable on a smaller fixed scaled box raises the smallness bound to a positive power independent of $t_0$. This pays for derivatives on further smaller boxes. In particular a slightly reduced sector about the positive wall and its interior side has the actual smooth jets to each fixed order. On the other rays one can cut the normal correction for angle translation off at half the radial clearance, because angular variation of the graph is flat. This gives the required angular strip at fixed transverse coordinates. One may take $0<\delta<\pi/8$ so that the sector $D$ of turn-transfer is convex and work within a slightly smaller sector throughout. No angular analyticity is assumed for the controlled field $W$.

### From real data to the Volterra formula

For each angular order $m$ the scalar Riemann function $\Psi(s,v;z)$ equals one on $s=z$ and $v=0$. It obeys the same equation in $(s,v)$ as $w_m$. Successive double integrations on a disk of radius $O(l)$ have factorials $(N!)^{-2}$ and cost $[C l(1+|m|)]^{2N}$ before the factorials. Hence the exponential growth in $m$ is paid by a fixed strip shrink for small $l$. The one-form
\[
 \Psi\, w_{m,s}\,ds+w_m\,\Psi_v\,dv
\]
is closed on $v=\bar s$, since the cross derivatives of $\Psi$ and $w_m$ have the same scalar coefficient. Its integral from the tip to $(z,\bar z)$ is holomorphic in $z$ since the parameter is holomorphic and $\Psi_v(z,\bar z;z)=0$. Obtain the second datum by the exchanged construction. The small-sector Goursat solution with these axis data reproduces these integrals by deformation to the two axes, using $w(0,0)=0$. For their difference with the physical solution the integrals are both zero. Differentiating each in its endpoint coordinate bounds each first derivative of the difference by $C_m r$ times the supremum of its value and first derivatives to radius $r$. The difference vanishes at zero, so this gives equality initially for each mode, then equality in the sector by continuation. This argument needs no uniform lower bound on the uniqueness radius in $m$. Uniformity of summation comes from the factorial bounds. In particular the actual $G(z)=w_z(z,0)$ has the formal restriction jets used in (TF3).

On the starting wall the analytic zero identity holds for $z=m(b,\phi)=b-2i\widehat t(b,\phi)$. Therefore
\[
 H(z,b)=G(z)-\frac14\int_0^b P((v-z)/(2i))
       \left(\int_{m(v,\phi)}^z H(s,v)\,ds\right)\,dv
\]
holds there for the true $H=w_z$, and continuation by this equation starts on the genuine branch. In particular the angular derivatives act on the **whole** inner primitive, including its variable lower limit, at fixed free $z,v$. An endpoint chosen for one real angle must be held fixed during all the Cauchy derivative estimates.

For $N$ applications use $N$ equal angular strip losses. Opening the angular derivatives by Cauchy first costs at most $(CN^2)^N$. The path parameters $v_j$ are ordered, giving volume $(Cl')^N/N!$. At fixed angular increments the moving endpoints $M_j=m(v_j,\phi_j)$ satisfy $\sum |M_{j+1}-M_j|\le Cl'$ by bounded total variation of $m$ along the contour uniformly on a larger strip, Cauchy's estimate for $\partial_\phi m$, and bounded total variation of $\phi_j$. Along the straight segments from $s_{j-1}$ toward $M_j$, each travel length equals $|s_{j-1}-M_j|-|s_j-M_j|$. Their sum is at most $|s_0-M_1|+\sum |M_{j+1}-M_j|$. The sequential length coordinates thus fit in a simplex of volume $(Cl')^N/N!$. This second factorial is essential. For small $l'$ the resulting series is geometric, valid also with parameterized self-crossings. It gives a bounded inverse with fixed strip shrink, with no finite-mode reduction.

## 3. The critical path with angular amplitude

Use $\epsilon=a/(2\pi N)$, with $a>0$ **fixed** before taking $N$ large. In (GT2), $h=-B_*e^{\Phi(t)}$, $B_*=B(1-v_e)+a$ and $\sigma'(0)=1/a$. The first term of (G5) differs from its parabola by a multiple of $h$ divisible also by $t$. The coefficient of $h$ at $t=0$ in $f_*$ is
\[
 d(\phi)=1+\frac{a^2\cos\phi}{100B}.
\]
In the reference graph $d=1$, and the derivative with respect to $h$ of $hD_*$ there is $1+O_a(t)$ uniformly for small $h$.

### Reference path and inverse

Choose the argument of $-h/B_*$ continuously from $-\pi/2$ to $-\pi$ on (GT4). Solving $-a/t+\kappa+O_a(t)=2\pi iN+\log(-h/B_*)$ gives
\[
 t=i\epsilon-\frac{\epsilon^2}{a}\{\log(-h/B_*)-\kappa\}
              +O_a(\epsilon^3\log^2\epsilon),\qquad
 h t_h=-\frac{\epsilon^2}{a}(1+O_a(\epsilon|\log\epsilon|)).
\]
The signs matter. On the initial arc ending at $t(i\epsilon^4)$ the real part of $-a/t$ is largest at the endpoint, hence $|h|\le C_a\epsilon^4$. Up to $|h|\le4\epsilon$ on (GT4), $\rho=\Re t\gtrsim_a\epsilon^2\log(1/\epsilon)$ while $\Im t=\epsilon+O_a(\epsilon^2)$.

For the reference $b,z$ the leading derivative on $h=iu$ is respectively $1-(1+i)R,\ 1+(1-i)R$ with $R=\epsilon^2/(a u)>0$. Each has modulus bounded below by an absolute positive multiple of $1+R$. On the remaining sides $R$ replaced by $\epsilon^2/(a|h|)$ tends to zero. The expansion errors are relatively $o(1)$ uniformly for fixed $a$ and sufficiently small fixed $l'$. This rules out inverse critical points along the selected branch. Its length bound follows by integrating $1+\epsilon^2/(a|h|)$.

Put $d_0=\min(|h|,\epsilon^2/a)$, so $|b_t|d_0\asymp |h|$. On $|\Delta t|\le c d_0$ one has $|h(t+\Delta t)|\le C|h|$ and the first two derivatives cost $C a/\epsilon^2$ per derivative. The relative oscillation of $b_t$ is at most $C c+o(1)$, since all regular derivatives are bounded at fixed $a$ and the coefficient of $h'$ is $1+O_a(t)$ on the reference graph. On the same disk the angular perturbation has size at most $C(a^2/B)|h|$ on a fixed strip. Choose an absolute $c$ first, then $a$ sufficiently small, then $l'$ sufficiently small depending on the fixed geometry, finally $N$ large. Rouché on this disk and the linear lower bound within it give a unique close inverse
\[
 |\widehat t-t|\le C(a^2/B)d_0 .
\]
Shrinking disks and using Cauchy preserves the derivative lower bound. The roots follow one another by local uniqueness, with bounded $d\widehat t/db$. On the initial ray and arc, use radii $ct^2/a$ and $c\epsilon^2/a$ respectively. There $|h'|=o(1)$ uniformly as the arc shrinks, and the perturbation of the inverse is $O_a(|h|)$. The inverse on the first real graph therefore continues into these initial boxes. For each positive $t$ on that real ray its point in $b$ differs from the reference value by $O_a(|h|)$, far below the available analytic radius.

Crucially, on (GT4)
\[
 m=b-2i\widehat t=h+\epsilon-i\epsilon+
             O_a(\epsilon^2|\log\epsilon|+\epsilon |h|).
\]
Here $h$ denotes the **reference** parameter. This estimate uses $b$ fixed and the displacement bound for $\widehat t$. On the arc the leading term $(-1-i)t$ rotates inside the sector. On the ascent and crossing the real part of $m$ is at least $\epsilon/2$ and its argument lies between $-\pi/4-o(1)$ and $o(1)$. On descent and beyond, its real part is comparable to $\epsilon+|h|$. Thus $m$ stays inside a reduced $D$ and has size and strip variation $O(l')$ by the derivative and length bounds. On the returning real $b=v\ge\epsilon^{3/4}$, the actual exponential parameter is generally $v/d(\phi)+O_a(\epsilon)$, whereas the reference parameter is $v+O_a(\epsilon)$. Interchanging them at that precision would be incorrect. The needed fact is only $\widehat t=i\epsilon+O_a(\epsilon^2|\log\epsilon|)$ uniformly on the smaller strip. This does follow from the inverse estimates.

### Which comparison field returns

Near the rim the own field and its reflection agree on the overlap of the two real graph fluids, since that overlap has $t>0$ and connects through the exterior mirror plane to infinity. Thus they define a single real solution on the local union, without agreement across the hidden fluid. In the projected real singularity disk the displacement in $(y,r)$ is $s(\Im\widehat t,-\Im y)$, $|s|\le1$, up to the quadratic error in the radial coordinate from the orthogonal direction. Each wall has tangent graph $-t$ with quadratic errors uniformly in angle. This gives exactly the two entries of (GT5), with allowance for $C_a(|y|+|\widehat t|)^2$. Containment of the **whole** disk in the union avoids the square root cut for all sources on a local enclosing boundary. At the start the reflected representation applies, and at the end the direct one applies. Intermediate formulas need only the union. The angle of the comparison field is real throughout.

For $h=H_0+iJ_0$ up to the end of descent, $y+\widehat t=h+O_a(\epsilon^2)$, including the angular change because $b$ is fixed. The two entries in (GT5), up to $O_a(\epsilon^2)$, become
\[
 H_0+(2\epsilon-J_0)s,\qquad 2\rho-H_0-J_0s .
\]
On ascent the second wins for $s\le0$. For $s>0$ the first is at least $\rho$ if $\epsilon s\ge \rho$, and otherwise the second is at least $\rho$. On the horizontal crossing their sum is $2\rho$. On descent the first is at least $\epsilon$. The ratio $\rho/\epsilon^2\to\infty$ covers all fixed curvature costs on these pieces. On the initial ray and arc use the second entry since $\Re t/|t|^2\to\infty$ uniformly. From $3\epsilon$ onward the first is at least $h-2\epsilon-O_a(\epsilon^2+\epsilon h)$, which pays the quadratic error on reducing $l'$. The join at height $\eta_*=\epsilon^{3/4}$, the returning real segment and the short terminal path retain strict clearance by the first entry. This handles the critical approach without replacing it by two separate half-space tests.

### Extracting the first displacement

The contour up to $b=\eta_*$ has length $O_a(\eta_*)$, with $|m|\le C_a\eta_*$. For bounded free $z$ of order $l'$ one application of (T7) to bounded data costs $O_a(\eta_*)$ with fixed strip loss. Replace $H^{(N)}$ by $G$ inside and its inner lower endpoint by zero. Either replacement costs $O_a(\eta_*^2)$ after integration. The remaining integral depends holomorphically on $v$ through the origin and is path independent. The limiting $H_0$ makes the same replacements with the same errors. In particular the cost at the join is $O_a(\eta_*^2)=o(\epsilon)$, even for fixed free nonzero $z$.

On the real remainder of the path use (T7) and its bounded inverse to get $H^{(N)}-H_0=O_a(\epsilon)$. The changed-endpoint inhomogeneity has sign **plus**,
\[
 \frac14\int_{\eta_*}^b P((v-z)/(2i))
    \left(\int_v^{m(v,\phi)} H^{(N)}(s,v)\,ds\right)dv.
\]
Replace $H^{(N)}(s,v)$ in the short integral by $A(v)=H_0(v,v)$ with $O_a(\epsilon^2)$ cost after integration, using bounded $\partial_z H_0$. Before applying angular derivatives use the uniform strip estimates. Since $m-v=-2ic_N+o(\epsilon)$, $c_N=i\epsilon$, the first-order source is $-ic_N/2$ times the integral of $P A$. Extending this source and the omitted piece of the operator acting on $c_N H_1$ down to zero costs $O_a(\epsilon\eta_*)$. Another inversion gives $H_0+c_N H_1+o(\epsilon)$ at $b=y$.

For fixed small $y>0$ the reference inverse in $h$ near $y$ has derivative near one, and the actual graph in the exponential parameter has derivative near $d(\phi)\ne0$. The terminal inverse at actual coordinate $y$ therefore gives $t_N=c_N+o(\epsilon)$. Take $b_N=y+i t_N$ and $z=y-i t_N$ fixed at the chosen real angle. While extending in $b$ from $y$ to $b_N$ both the path and the inner interval have size $O_a(\epsilon)$, also at nearby strip angles with these free endpoints fixed. This costs $O_a(\epsilon^2)$. Finally $\partial_bH_0(y,y)=0$ by the zero inner length, so the shift in $z$ contributes $-ic_N A'(y)$. The continued determinant is exactly (TF1) with the actual comparison value $Y(y,t_N)$, because the real comparison field has returned to its own fluid.

## 4. The two denominators and (TF4)

Set $m=j+1$, $\gamma=m e^{3m\pi i/4}/(2i)$ and $z_*=-1-i$. The least nonzero transverse degree of the real pair produces
\[
 G(z)=\gamma z^j(q+z q_1+z^2 q_2+O(z^3)),
\]
where $q$ is real and analytic in angle. From (T3) the first correction to $A$ involves $\int_0^y\int_v^y s^j ds\,dv=y^{j+2}/(j+2)$, whereas that to $H_1$ uses $\int_0^y v^j dv=y^{j+1}/(j+1)$. Consequently
\[
 \frac{A}{\gamma y^j}
  =q+yq_1+y^2\left(q_2-\frac{P_0 q}{4(j+2)}\right)+O(y^3),
 \qquad
 \frac{H_1(y,y)}{\gamma y^j}
  =-\frac{iyP_0q}{2(j+1)}+O(y^2).
\]
Here $P_0$ acts on the original vector, and the higher iterations add at least two powers. Differentiating with a fixed angular strip shrink gives the corresponding derivative expansions.

If $Y_0=Y(y,0,\phi)$ is not identically zero its nonzero set is dense by interior analyticity. Taking the constant and linear terms of (TF1) is legitimate even for imaginary $c_N$, since the real components were continued separately and the determinant is bilinear. It gives $[Y_0,A]=0$ and $[Y_t,A]+[Y_0,-iA'+H_1]=0$. Reality of $Y_0$ implies $[A,\bar A]=0$. In particular $[q,\Im q_1]=0$.

I recomputed the two wall tests. In the real transverse Taylor series the leading term is $D z^m+\bar D b^m$ with $D=\gamma q/m$. All terms of degree $m+1$ are harmonic. The curved evaluation of degree $m$ contributes zero after taking determinant with $q$. Since
\[
 \gamma z_*^{m+1}=\frac{m\,2^{m/2}}2(i-1),\qquad
 \gamma z_*^{m+2}=m\,2^{m/2},
\]
the degree $m+1$ test forces $[q,\Re q_1]=0$. At degree $m+2$ the mixed term is exactly
\[
 -\frac{zb}{4(m+1)}P_0(D z^m+\bar D b^m).
\]
It vanishes on the tangent line **as a function of angle** since $D z_*^m+\bar D\bar z_*^m=0$ identically. The lower-degree evaluations on the curved graph have zero determinant with $q$. Thus the next wall test gives $[q,\Re q_2]=0$. In $[A,\bar A]$ the real $P_0q$ cancels, and $[q_1,\bar q_1]=0$ first on the dense set $q\ne0$ and then everywhere by continuity. This gives $[q,\Im q_2]=0$. In particular (TF4) holds including isolated simultaneous zeros. The density argument avoids assuming $q_1$ itself vanishes there.

On a chart $q^{(1)}\ne0$ let $r_*=A^{(2)}/A^{(1)}$, real by the determinant identity. Computing $r_*'$ directly and then taking the imaginary part of the second determinant identity divided by $A^{(1)}$ gives respectively
\[
 r_*'=-\frac{y[q,P_0q]}{2(j+2)(q^{(1)})^2}+O(y^2),\qquad
 r_*'=\Im\frac{H_1^{(2)}-r_*H_1^{(1)}}{A^{(1)}}
     =-\frac{y[q,P_0q]}{2(j+1)(q^{(1)})^2}+O(y^2).
\]
In the second computation $Y_t$ is a real pair at the returned real line and one divides by $Y_0^{(1)}$ on its dense nonzero set in this chart. The two denominators differ, forcing $[q,P_0q]=0$ on both charts and everywhere. Thus $[q,\partial_\phi q]$ is constant, zero by $J$-evenness of the experiment. Real analyticity extends the resulting fixed real direction across zeros. In using this step with reservoir modifications one must retain $JA_a=A_a$ as stipulated after (G5). No $J$ condition on the control is needed.

Rotate the pair to put that direction first. The second component has a higher order $n>j$ for $G$ but finite by the traveling incident wave and finite wall order. At any open angular interval where both leading coefficients in the rotated basis are nonzero, $r_*$ has exact order $n-j$ while the imaginary identity gives $r_*'=O(y^{n-j+1})$. This is impossible. A mixed incident experiment admitting an identically zero real projection would fail this finite-order step.

Finally if $Y_0$ vanishes identically, continuation along the free half-generators gives $\lambda=0$ by the incident modulus and outgoing decay. The first nonzero coefficient in the convergent outgoing expansion on the transverse disk would be harmonic there and zero on its boundary circle, which is impossible. Thus $W=0$ by continuation. For the projected derivative measurement, the reflected difference has zero real projected Cauchy data on the observation plane and is outgoing in the unbounded common exterior. Taking two radial phases separates its far field and Rellich yields evenness. At the exposed wall the shape derivative trace is $-Hq_A$ with $H$ real, which gives (GT1). Once the derivative vanishes, nonzero pressure on a dense set gives $H=0$.

The exact affine conclusion concerns a kernel at a fixed gate. It does not supply a uniform lower bound over unbounded controls, nor an obstruction for arbitrary geometries with no justified return. No shape path, resonance simplicity or truncated angular representation enters this check.
