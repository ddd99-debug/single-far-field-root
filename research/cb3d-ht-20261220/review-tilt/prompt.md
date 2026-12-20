Run_id: 20261220T061929Z_c431fc620369. Statement: Consider the problem of distinguishing two legal three-dimensional sound-soft materials using the full complex far field for a single prescribed plane wave. A legal material is a nonempty bounded path-connected open set with compact connected embedded one-sided smooth entire boundary and connected own exterior. The physical total solves the Helmholtz equation in that whole exterior, with zero Dirichlet data on the entire boundary and with three-dimensional Sommerfeld scattered wave. The wavenumber k>0 and real unit direction d are fixed, with the sole incident wave exp(ik d·x) of coefficient one. The far field multiplies exp(ikr)/(4πr).

The exact target theorem for this verification is the localized necessary condition of §10 in the manuscript, including its full proof. Suppose two distinct such materials have positive smooth radial functions about one common center and their entire complex far fields coincide. Write W for k times the maximum absolute radial difference and V for k cubed times the smaller physical volume. Then W>π. For all sufficiently large R=(1-π²/W²)^(-1), use the lengths scaled by k, the chosen center translated to the origin and d rotated to e₃. Fix any transverse unit axis e₁. For a sufficiently small absolute positive constant c₀ consider pairs (s,θ), with s≥c₀R and θ on the unit sphere, for which the set of directions with larger normalized radius at least s and s|ω-θ|≤R^.49 supports a nonzero H¹ function on the sphere vanishing a.e. off that set with physical Rayleigh quotient at radius s at most R^(−.94). There are such pairs. At every maximizer x_*=sθ of −x₃+x₁/2 among them, some normalized physical total in its own exterior at some x has log modulus greater than c R^.01 log R+(|x−x_*|/R²)^.15 with an absolute c>0. This x is within C R²(log(2+V))^(20/3) of x_*. Both log V and the log of the maximal integral of squared total modulus over a unit ball intersected with its own exterior, taking the maximum over the two normalized fields, are at least c' R^.01 log R. Constants are uniform without slope, size or spectral bounds.

Check the complete argument for these assertions, including both scaling passes, exact physical pressure, conjugations, degeneracies, repeated comparisons, and all nonlocal and high-frequency errors. No unconditional determination for unrestricted obstacles or claim of constructing a matching pair is part of this theorem.. Proof:
# Does the complete complex far field for one prescribed unit plane determine every legal three-dimensional Dirichlet obstacle?

## Necessary local field growth at the critical radial separation for a single incident plane

### 1. Problem and scope

Fix $k>0$ and a real unit vector $d$. The only incident wave is $p(x)=\exp(ikd\cdot x)$ with coefficient exactly one. A legal material $D\subset\mathbb R^3$ is a nonempty bounded path-connected open set. Its entire boundary is compact, connected, embedded, one-sided and $C^\infty$. Its own exterior $G_D=\mathbb R^3\setminus\overline D$ is connected. On all of $G_D$ the physical total $U_D=p+v_D$ satisfies $(\Delta+k^2)U_D=0$ with zero trace on the entire wall. The scattered part satisfies the three-dimensional outgoing Sommerfeld condition, with
\[
 v_D(r\omega)=\frac{e^{ikr}}{4\pi r}F_D(\omega;d,k)+O(r^{-2}).
\]
The original question asks whether $F_A=F_B$ on the whole sphere implies $A=B$ for arbitrary legal materials.

Here we estimate how close two **distinct** materials with equal data can be when they have smooth positive radial functions about a common point. The estimate covers strict nesting and crossing with any number of seams. No symmetry, angle restriction, convexity, uniform graph bounds, spectral simplicity or nonresonance is assumed. The choice of incident axis relative to the graphs is arbitrary.

Translate the common point to the origin, rotate $d$ to $e_3$, multiply lengths by $k$ and remove the common constant incident phase. In fact the original point is $x_o+k^{-1}P x$ where $Pe_3=d$ and $P\in SO(3)$. After division by $e^{ikd\cdot x_o}$ the incident field becomes $e^{iz}$, $z=x_3$. The far fields undergo the same rotation and multiplication by the common nonzero factor $k e^{ik(P\omega-d)\cdot x_o}$. In these normalized units let
\[
 a,b\text{ be the radii},\qquad
 a_*=\min(a,b),\quad b_*=\max(a,b),\quad W=\max_{S^2}(b_*-a_*),
 \qquad O=A\cup B .
\]
All volumes below are normalized unless marked physical. We prove that equality implies $W>\pi$ and, as $W\downarrow\pi$, forces the logarithm of the smaller volume to be at least a fixed positive power of $(W-\pi)^{-1}$. The theorem at the end gives explicit powers.

We also prove a stronger localized conclusion. For any tilted supporting point defined in §6 at scale $X=R=(1-\pi^2/W^2)^{-1}$, at least one true total must attain logarithmic amplitude at least $c R^{.01}\log R$ plus a positive power of scaled distance to that point, at some point in its own exterior. In particular the largest unit-ball norm has a comparable exponential lower bound. We do not prescribe any housing radius, angular regularity bounds or uniform separation.

The argument uses both real projections to obtain a scale for an outgoing multiplier. A pressure estimate then places mass near the backward direction. A tilted supporting plane selects a patch of low angular energy. A frequency cutoff and comparison with the actual plane force small upper pressure there if the fields do not have the stated growth. An independent test deeper in the material contradicts this. Each estimate uses only the original physical fields. In particular no extension of a scattered field across its own wall and no second incident wave enter the argument.

Throughout, $c,C$ denote positive numerical constants which may change between occurrences. Constants in local estimates may depend on fixed cutoff profiles or explicitly fixed enlargement factors. No such constants depend on a graph chart or on the number of components. Smoothness arguments at a single fixed geometry will be separated from uniform estimates.

### 2. Rooms and the actual conormal measure

The common fluid is connected by radial paths. Equality of the far fields gives equality of the totals there. Indeed outside an enclosing ball the difference is outgoing with zero leading coefficient. Each spherical harmonic projection solves the radial equation with the outgoing spherical Hankel solution, whose leading coefficient is nonzero. All projections therefore vanish. Interior analyticity then propagates equality. The regularity facts used below are the usual local ones for the Dirichlet equation. Interior analyticity also follows from the harmonic lift $e^t U(x)$ in four variables. On a smooth zero Dirichlet wall the solution is smooth up to the wall from its own side. In flattened coordinates this follows by local tangential difference quotient energy estimates preserving zero trace, followed by solving the equation for the second normal derivative and iterating.

#### 2.1. Excluding degenerate contacts

We include the local finite-order argument to cover graphs with no regular-value hypothesis. A nontrivial real component of a Dirichlet Helmholtz field on a smooth wall has finite order at each boundary point. To see this, lift it to a harmonic function as above. In smooth boundary normal coordinates flattening the lifted wall, with orthonormal coordinates at the point, odd reflection gives a real weak solution $v$ of
$\operatorname{div}(A\nabla v)=0$ in a ball of dimension $n=4$. The metric density matrix $A$ is symmetric uniformly positive with $A(0)=I$. It is Lipschitz after even reflection since the mixed normal-tangential entries vanish in these coordinates. The conormal flux is continuous through the plane by the reflection, and $v$ is $C^1$ and piecewise smooth there.

Here are the needed frequency inequalities. Use radius $t$, outward unit normal $\nu$, and set
\[
 \mu=\nu\cdot A\nu,\qquad
 H(t)=\int_{\partial B_t}\mu v^2,\qquad
 D(t)=\int_{B_t}\nabla v\cdot A\nabla v
     =\int_{\partial B_t} v q,\qquad q=\nu\cdot A\nabla v .
\]
Both $D,H$ are positive on small spheres by the energy identity, the odd reflection and nontriviality in every open fluid patch. The derivative of $H$ is
\[
 H'=\tfrac{n-1}t H+2D+O(H).
\]
Indeed $\partial_t\mu=O(1)$ and replacing $\mu\,\partial_t v$ by $q$ costs a tangential integral with vector $A\nu-\mu\nu=O(t)$ of bounded surface divergence, integrated by parts on the sphere. With $Y=Ax/\mu$ one has $Y=x+O(t^2)$, $\nabla Y=I+O(t)$, $Y\cdot\nu=t$. Integrate the divergence of
$Y(\nabla v\cdot A\nabla v)-2(Y\cdot\nabla v)A\nabla v$.
The second derivatives cancel by the equation, giving $(n-2)\nabla v\cdot A\nabla v+O(t)|\nabla v|^2$. The interface terms cancel by continuity. Thus
\[
 D'=\tfrac{n-2}tD+2\int_{\partial B_t}q^2/\mu+O(D).
\]
These identities suffice almost everywhere. Cauchy–Schwarz gives $(\log(tD/H))'\ge-C$. Hence $tD/H$ is bounded above toward zero. The upper bound $H'/H\le C/t$ gives a polynomial lower bound for $H(t)$, excluding infinite order. This argument needs no uniform control of the wall as the pair varies.

At any boundary point of $\{a<b\}$ put $h=b-a$, and use local angular coordinates $y$ and $t=r-a(y)$. On the open $h>0$ set the actual $U_A$, written $U(y,t)$, vanishes at both $t=0$ and $t=h(y)$ by common exterior equality. Thus at the boundary point one has equality of every Taylor coefficient in
\[
 \partial_t U(y,0)=-h(y)\int_0^1(1-s)\partial_t^2 U(y,sh(y))\,ds .
\]
This follows by smooth extension of the own-side function in the chart, differentiation on the open set and passage to the limit. If $h$ vanishes to at least second order and $U$ starts at order $m<\infty$, the right side vanishes through order $m-1$, including when $m=1$. The first nonzero homogeneous polynomial of $U$ in physical coordinates is harmonic. It vanishes on the tangent plane and its derivative in the transverse radial direction vanishes there as well. The harmonic equation recursively forces all its coefficients to vanish, a contradiction. The same argument uses $U_B$ for the other sign. In taking the Taylor coefficients, the difference of the smooth expressions and every derivative of that difference are zero on the open positive set. Their values at its boundary are therefore zero even for a very narrow positive set. An open region of equality would have a boundary point approached from the mismatch and with $\nabla_\omega h=0$, unless the graphs agreed everywhere. We conclude that any zeros of $a-b$ are regular. Thus either there is strict nesting or the seams are compact smooth transverse curves.

#### 2.2. Signed source and positive bounds

Write $Q_1=B\setminus\overline A$, $Q_2=A\setminus\overline B$. On the first take the actual field $U_A$, on the second $U_B$, and extend both by zero. Denote their sum by $w$. There is at most one occupied interval $(a_*,b_*)$ on each ray. The two traces of $w$ from that interval are zero. The rooms have Lipschitz boundary at the transverse seams. The field has square integrable weak derivatives after zero extension. Those derivatives vanish almost everywhere off the occupied intervals. The field and its first derivatives from within a room are bounded up to the seams at each fixed geometry by own-side smoothness. Thus integration by parts at fixed geometry allows tubes around the seams to shrink away.

Let $Z$ be the common exterior total extended by zero in $O$, $F^s=Z-p$, and let $\beta=q\,dS$ be the derivative of $Z$ from the fluid side in the direction $\nu$ out of $O$. The derivative of the room field out of the upper face is exactly $q$. For example $U_A$ is an interior solution across $r=b$ on $a<b$, with derivative there agreeing with $\partial_{\nu_B}U_B$. With $\mu_{\rm low}$ the lower room conormal measure, the distribution identities are
\[
 (\Delta+1)Z=\beta,\qquad -(\Delta+1)w=\beta+\mu_{\rm low},
 \qquad F^s=-G*\beta,\qquad G(x)=\frac{e^{i|x|}}{4\pi |x|}.          \tag{1}
\]
The last formula follows, using interior elliptic regularity for the difference, from $(\Delta+1)G=-\delta_0$ and uniqueness of a global regular outgoing homogeneous solution, for instance by the regular and outgoing radial equations in spherical harmonics. All conormal measures on the open graphs project absolutely continuously in angle at fixed geometry. There is no seam density.

For compactly supported smooth $\varphi\ge0$ we have
\[
 \int\varphi\,d|\beta|\le C\int |w|[(\Delta+1)\varphi]_+\,dx,\qquad
 \int\varphi\,d|\beta|\le C\int (|w|\varphi+|\nabla w||\nabla\varphi|)\,dx .
                                                                         \tag{2}
\]
For a real component $w_i$, $(\Delta+1)|w_i|$ is a nonnegative measure. In fact $T_\delta(s)=\sqrt{s^2+\delta^2}-\delta$ has $T'_\delta(0)=0$, $T''_\delta\ge0$, and $T_\delta-sT'_\delta\ge-\delta$. Apply the equation in the rooms and let $\delta\downarrow0$. On open faces wherever the real component of the conormal is nonzero the sign inside is locally constant and the measure includes the absolute conormal. This suffices by zero density elsewhere on the face. Add the two real estimates. Transferring both or just one derivative to the test gives (2). Its second bound holds for compactly supported nonnegative $H^1$ tests by positive approximation and the graph trace theorem at fixed geometry. The constants in (2) are independent of the norm of that trace map.

A useful local consequence, uniform in $x$, is
\[
      \int_{|x-x'|\le1}\frac{d|\beta|(x')}{|x-x'|}
                           \le C\|w\|_{L^2(B_2(x))}.                 \tag{3}
\]
In the first inequality of (2) use a nonnegative cutoff equal to one through distance one and zero beyond two, multiplied by $(|x-x'|^2+\delta^2)^{-1/2}$. The Laplacian of this last factor is nonpositive. Use local square integrability of the Newton kernel and let $\delta\downarrow0$.

### 3. Energy, two phases and a scale for the exterior multiplier

Use $u=rw$. Unless $dx$ is specified, the following room integrals use $dr\,d\omega$. Put
\[
 M=\int |u|^2,\quad N=\int r|u|^2,\quad
 D_2=\int r^{-2}|\nabla_\omega u|^2,\quad
 D=\int r^{-1}|\nabla_\omega u|^2 .
\]
In each room $u_{rr}+r^{-2}\Delta_\omega u+u=0$. No nonempty room can have zero actual field by continuation in its connected own exterior. Testing by $\bar u$ and $r\bar u$, taking real parts and using the endpoints to remove $\Re\int u_r\bar u$ gives
\[
     M=\int |u_r|^2+D_2,\qquad N=\int r|u_r|^2+D .                    \tag{4}
\]
Each occupied interval has length at most $W$. With $\lambda_0=\pi^2/W^2$, $\epsilon=1-\lambda_0$, the radial Dirichlet inequality gives $D_2\le\epsilon M$.

On either nonempty room sign the real and imaginary parts of its field are real linearly independent. Otherwise a nonzero real projection would vanish on an open set, hence in the entire own exterior. No such projection of $e^{iz}$ can be canceled there by a decaying field. Every real combination on that sign, multiplied by $r$ and extended by zero, satisfies (4) and the same radial inequality. If $\epsilon=0$, all these modes are independent of angle by $D_2=0$, and on any occupied ray equality allows only the first sine. This contradicts dimension at least two. Hence $W>\pi$. We may assume $\epsilon$ small and positive, so that $W\le4$, and set $R=\epsilon^{-1}$.

**Large slice lemma.** There is a radius $s\ge c\sqrt R$ with
\[
             |\{\omega:b_*(\omega)\ge s\}|\ge cR/s^2 .              \tag{5}
\]
Here the measure is spherical area. To prove it take two real orthonormal modes $u_1,u_2$ as just found on one nonempty sign, in $L^2(dr\,d\omega)$, using probability angular measure for this paragraph. For small numerical $c_0,\delta>0$ and all sufficiently large $R$, some mode has squared mass at least $\delta$ at $r>c_0\sqrt R$. Otherwise both tails have mass below $\delta$. On $I=(0,c_0\sqrt R)$ the sum of angular variances integrated in $r$ is at most $C c_0^2$ by $D_2\le1/R$ and spherical Poincaré with the mean removed. Write $\bar u_i(r)$ for the angular means. The two nonnegative radial deficits
\[
 e_i^2(\omega)=\int\big(|(u_i)_r|^2-\lambda_0|u_i|^2\big)\,dr
\]
have sum with average at most $2/R$. Thus on one ray
\[
 \sum_{i=1}^2\left(\|u_i(\cdot,\omega)-\bar u_i\|_{L^2(I)}^2+e_i^2(\omega)\right)
                                                   \le C(c_0^2+1/R).
\]
On this ray both modes lie within $Ce_i$ in $L^2(dr)$ of the same first-sine space by the second radial eigenvalue. For an empty interval use the zero space. A unit combination killing the first projection on that ray has mean on $I$ of norm at most $C(c_0+R^{-1/2})$. Its integrated angular variance there is at most $C c_0^2$ and its tail mass at most $2\delta$. This contradicts norm one for small fixed $c_0,\delta$ and large $R$.

For the mode with that much tail mass, averaging $D_2$ supplies a nonzero slice at some $s\ge c_0\sqrt R$ with
$\|\nabla_\omega u_i(s)\|_2^2\le C s^2 R^{-1}\|u_i(s)\|_2^2$. On the sphere we use
\[
              \|v\|_4^2\le C\|v\|_2(\|v\|_2+\|\nabla_\omega v\|_2).
                                                                         \tag{6}
\]
Indeed apply $W^{1,1}\subset L^2$ to $|v|^2$. The latter estimate follows in a finite atlas by bounding a compactly supported planar function by the integral of its absolute derivative on each of the two coordinate lines through the point, multiplying and integrating. Hence the nonzero set of $v$ has area at least $c\|v\|_2^2/(\|v\|_2+\|\nabla_\omega v\|_2)^2$ by Cauchy–Schwarz. Applying this to the selected slice proves (5).

Define two weighted volumes
\[
 \mathcal V=\int_O(1-\omega_3+(1+r)^{-2})\,dx,\qquad
 \mathcal V_*=\mathcal V+s^{-1}|O\cap\{s/4<r<s/2\}|.
\]
The indicated segment belongs to $O$ on the directions in (5). In particular $\mathcal V_*\ge c R$, also when the large-radius spread is near the forward pole.

### 4. An upper pressure bound and the outgoing identity

We first prove
\[
             N\le C\mathcal B,\qquad
             \mathcal B=\int_{\partial O}(x\cdot\nu)|q|^2\,dS .     \tag{7}
\]
For the radial and spherical flux
\[
 E=|u_r|^2+|u|^2-r^{-2}|\nabla_\omega u|^2,\qquad
 \mathbf J=2r^{-2}\Re(\bar u_r\nabla_\omega u)
\]
the equation gives $\partial_r E+\operatorname{div}_\omega\mathbf J=2r^{-3}|\nabla_\omega u|^2$. On the upper graph,
\[
 (E-\mathbf J\cdot\nabla_\omega b_*)\,d\omega
   =|u_r|^2(1+b_*^{-2}|\nabla_\omega b_*|^2)\,d\omega
   =(\omega\cdot\nu)|q|^2\,dS ,
\]
since $\nabla_\omega u=-u_r\nabla_\omega b_*$ and $u_r=b_*(\omega\cdot\nu)q$. On the lower graph the corresponding squared pressure has negative sign. Both body normals have positive radial component. Therefore for any smooth $0\le g\le r$,
\[
            \int_{\rm rooms}(g_r E+\nabla_\omega g\cdot\mathbf J)
                            \,dr\,d\omega\le\mathcal B.              \tag{8}
\]
With $g=r$ the left side is $2(M-D_2)$, so $M\le C\mathcal B$. Also
\[
 \int |u|^2/r\le \sqrt M\left(\int |u|^2/r^2\right)^{1/2}
                       \le 2\sqrt M\left(\int |u_r|^2\right)^{1/2}\le2M
\]
by integration of $(1/r)'$ with zero endpoints. Thus $M\le\sqrt{2NM}$. Applying the interval inequality to $\sqrt r\,u$ in (4) gives
\[
                    D\le R^{-1}N+\tfrac14\int |u|^2/r
                       \le R^{-1}N+C M .                           \tag{9}
\]

For a second choice of $g$ use dyadic bands $S\ge32$ with smooth cutoffs $\chi_S$ supported on $[S/2,2S]$, $0\le\sum\chi_S\le1$, equality above 64 and $|\chi'_S|\le C/S$. Put $V_S(t,\omega)=\mathbf1_{S/4<t<4S}|u(t,\omega)|^2$, $m_S=\int V_S\,dt$. Denote by a bar the angular average with kernel proportional to $\exp(-\sqrt{1+S^2|\omega-\theta|^2})$, normalized to integral one. Its logarithmic angular gradient is bounded by $S$ and its first spherical distance moment is at most $C/S$ by polar integration. Choose a smooth increasing $0\le G_0\le1$ with bounded derivative and $G'_0\ge c$ on $[-4,4]$. Set
\[
 f_S(r,\omega)=
     \frac{\int G_0(r-t)\overline V_S(t,\omega)\,dt}{\overline m_S(\omega)},
                 \qquad g=r\sum_S\chi_S f_S ,
\]
omitting empty bands. Otherwise the denominator is everywhere positive. Then $|\nabla_\omega g|\le Cr^2$ and $g_r=r\sum\chi_S(f_S)_r+O(1)$ with $0\le(f_S)_r\le C$. In (8) the cross term costs $C\sqrt{ND}$ by (4), the negative angular contribution costs $CD$ and the $O(1)$ remainder costs $CM$. It remains to bound the mass term with $(f_S)_r$ from below.

On an occupied ray for $r$ in the band, all contributing $t$ in the unaveraged density satisfy $|t-r|\le4$. For $m_S>0$ the $L^1(dt)$ difference of the two normalized densities $V_S/m_S,\overline V_S/\overline m_S$ is at most $2\int |V_S-\overline V_S|dt/m_S$. Thus replacing the averaged density by the unaveraged one in the mass term costs at most
\[
 C\sum_S S\int |V_S-\overline V_S|\,dt\,d\omega
       \le C\int |u||\nabla_\omega u|\,dr\,d\omega\le C\sqrt{ND}.
\]
For the first inequality on the right, integrate the angular gradient along the short arc between the two arguments. With uniform initial point and azimuth at fixed distance each intermediate point is uniform by rotation invariance. Average the distances and use bounded band overlap. Approximation gives the same bound for weak derivatives. The unaveraged term is at least $cN-CM$ since only small radii are missed. Hence $cN\le\mathcal B+C(M+D+\sqrt{ND})$. Substitute (9) and $M\le C\mathcal B$, use Young's inequality and take $R$ large. This proves (7).

For the exterior choose
\[
 b_0(r)=r+(1+r)^{-1}+\chi_0(r/s),\qquad
 \Psi=1+i(b_0(r)-z)
\]
where $s$ is from (5), $\chi_0$ is smooth nonnegative nonincreasing, constant below $1/8$, zero beyond one and $-\chi_0'\ge c$ on $[1/4,1/2]$. Thus $0\le b_0'\le1$ for large $R$. Put $\mathcal M=x\cdot\nabla+1-i b_0$. The flux
\[
   2\Re(\overline{\mathcal M F^s}\nabla F^s)
                      +x(|F^s|^2-|\nabla F^s|^2)
\]
has divergence $|\nabla F^s|^2+|F^s|^2-2b_0'\Im(\bar F^s F_r^s)\ge0$ on each side, by differentiation. Inside $O$ this becomes $2(1-b_0'\omega_3)$ and dominates $c(1-\omega_3+(1+r)^{-2}+s^{-1}\mathbf1_{s/4<r<s/2})$. The outside-minus-inside jump dotted with $\nu$ is
$(x\cdot\nu)|q|^2-2\Re(\Psi\bar p q)$ by $F^s=-p$ on the inside and the gradient jump $\nu q$. At infinity the flux integral tends to zero. For $b_0=r$ the radial component is
$r(|F_r^s-iF^s|^2-|\nabla_{\tan}F^s|^2)+2\Re(\bar F^s F_r^s)$, with physical tangential gradient. The outgoing expansion with derivatives follows directly from (1) at fixed geometry, and $b_0-r=o(1)$ makes a vanishing difference. Small spheres around zero contribute nothing. Integrating and using (7) gives
\[
         N+\mathcal V_*\le C|I|,\qquad I=\int e^{-iz}\Psi\,d\beta .   \tag{10}
\]
All upper faces have entered the same complex pairing.

### 5. Backward concentration from the pure plane

Work along any sequence of matches with $R\to\infty$. In the next sections $X$ is a parameter satisfying
\[
 X\to\infty,\qquad X\le R,\qquad H=\sqrt X,\qquad
                         H^{3/2}=o(\sqrt{N+\mathcal V_*}).           \tag{11}
\]
This holds initially for $X=R^{1/2}$ since $\mathcal V_*\ge cR$. We prove
\[
 N\asymp\mathcal V_*\asymp\mathcal V,\qquad
 \int_{\{r\ge cX,\ |\omega+e_3|\le C/\sqrt X\}}r|u|^2\,dr\,d\omega
                            \ge c N .                               \tag{12}
\]

#### 5.1. Annular estimates

The term of (10) supported through $2H$ with a bounded cutoff costs at most $C H^{3/2}\sqrt N$. Indeed $|\Psi|\le C(1+r)$. Use (2) with a majorant $C\sqrt{1+r^2}$ cut to zero between $2H$ and $4H$, with cutoff derivatives of order $j\le2$ bounded by $C H^{-j}$. Its positive Helmholtz derivative is bounded by $C(1+r)$ there and at smaller radii. Cauchy–Schwarz against $r|w|^2dx$ leaves $\int_{\rm occupied,\ r<4H}(1+r)^2r\,dr\,d\omega\le C H^3$ by the single interval of length at most four.

Use a bounded-overlap smooth nonnegative partition of one, with this small radial term and bands $[S/2,2S]$ on scales $S=H,2H,\ldots$, first two cutoff derivatives $O(S^{-1}),O(S^{-2})$. On each band partition the sphere into two polar caps of angular radius $O(1/S)$ and dyadic annuli up to a broad equatorial band. Use angular parameters $1/S\le\sigma\le1$, with $\sigma=1/S$ on the caps and $t=\sqrt{1-\omega_3^2}\asymp\sigma$ off the caps. The nonnegative angular cutoffs have gradient $\le C/\sigma$ and bounded overlaps, by scaling fixed profiles in polar angle. Each product cutoff is a box. Write $\mathcal D$ for the directions in its angular support whose occupied interval meets the radial band and $J_0=|\mathcal D|$. Those full intervals lie in $[S/4,4S]$ for large $R$. Define on rays
\[
 v=\sqrt r\,u,\quad D_S=S^{-1}\nabla_\omega,\quad
 a_0=\|v\|_2,\quad d_0=\|D_Sv\|_2,\quad
 e_0^2=\|v_r\|_2^2-\lambda_0 a_0^2\ge0 ,
\]
with norms in $dr$, and on boxes
\[
 H_b^2=\int_{\mathcal D}a_0^2\,d\omega,\quad
 E_b^2=\int_{\mathcal D}(d_0^2+e_0^2)\,d\omega,\qquad
 \widetilde E_b^2=E_b^2+H_b^2/(S\sigma)^2 .
\]
For any real smooth cutoff $\xi$ testing by $\xi^2\bar u$ gives
\[
 \int\big(|\partial_r(\xi u)|^2-\lambda_0|\xi u|^2+
                     r^{-2}|\nabla_\omega(\xi u)|^2\big)
     =\int (R^{-1}\xi^2+|\nabla_x\xi|^2)|u|^2 .                     \tag{13}
\]
The radial difference integrates to a nonnegative number separately on each interval. Choose $\xi=\sqrt r$ above $H/4$, cut to zero below $H/8$ with scaled derivatives. By (13) and bounded overlap, including over the full length of each contributing interval,
\[
 \int_{r\ge H/4}r^{-1}|\nabla_\omega u|^2\le C N/X,\qquad
                \sum H_b^2\le C N,\qquad \sum E_b^2\le C N/X.        \tag{14}
\]
Here $r\asymp S$ controls $d_0^2$ on an active interval. No sum of the last term of $\widetilde E_b^2$ is used at the innermost scales.

Let $I_b$ be the corresponding box contribution to $I$ and put
$P=\sqrt S(1+S\sup_{\rm box}(1-\omega_3))$. We need
\[
 |I_b|\le C P\sqrt{J_0}(H_b+E_b),\qquad
 |I_b|\le C P\sqrt{J_0}\,\widetilde E_b/\sigma
                                      \quad\text{on noncaps}.       \tag{15}
\]
For the direct first bound, take out $CP/\sqrt S$ and apply the second estimate of (2) with the product cutoff. In the $dr\,d\omega$ measure the densities are
\[
 r^2 w=\sqrt r\,v,\quad r^2 w_r=\sqrt r(v_r-3v/(2r)),\quad
 r^2\nabla_{\tan}w=\sqrt r(S/r)D_S v .
\]
Using $\|v_r\|_2\le a_0+e_0$ and the interval length, the cost after division by $CP$ is at most
$C\int_{\mathcal D}(a_0+S^{-1}(a_0+e_0)+(S\sigma)^{-1}d_0)\,d\omega$.
This gives the first assertion.

#### 5.2. Oscillation on noncap boxes

We record a radial estimate that will be used a second time. On an interval of length $0<h\le W$, let $V$ have complex zero Dirichlet trace, let $e^2=\|V'\|_2^2-\lambda_0\|V\|_2^2$ and let $V_1$ be its first-sine projection. The second radial eigenvalue is at least $4\pi^2/W^2$, so
\[
 \|V-V_1\|_{H^1}\le Ce,\qquad
 (W-h)\|V\|_2^2\le Ce^2,\qquad
 \left|\|V\|_2-c_W\int |V|\right|\le Ce,\quad
                  c_W=\frac{\pi}{2\sqrt{2W}}.                      \tag{16}
\]
The middle bound follows from the first eigenvalue. For the last, the $L^1$ norm of a unit first sine is $2\sqrt{2h}/\pi$. Use $(W-h)\|V\|_2\le Ce$ and the error of the projection. For $h<\pi/2$ the whole $H^1$ norm is at most $Ce$.

On the noncap box set $\delta=\widetilde E_b/\sqrt{J_0}$ for $J_0,\widetilde E_b>0$, the zero cases following from the direct bound. Use
\[
 f=\frac{c_W\int_0^r|v|\,dr'}{\delta+a_0},\qquad l=1-f(\infty).
\]
By (16) and differentiation of the norms,
\[
 \begin{split}
 |f|+|l|+\|f_r\|_2&\le C,\qquad a_0|l|\le C(\delta+e_0),\\
 |D_S f|+|D_S l|+\|D_S f_r\|_2&\le C d_0/(\delta+a_0),\qquad
 \|f_{rr}\|_2\le C(a_0+e_0)/(\delta+a_0).
 \end{split}                                                        \tag{17}
\]
Indeed $|D_S a_0|\le d_0$ and $\int |D_S v|dr\le2d_0$ since the weak derivatives vanish off the occupied interval almost everywhere. For the part of $I_b$ with the extra factor $l$, use (2) with the cutoff times $|l|$. In the direct estimate the undifferentiated $a_0|l|$ costs $C(\delta+e_0)$ and the derivative on $l$ costs $C d_0^2/(\delta+a_0)$. The bound is $CP(\delta J_0+\sqrt{J_0} E_b+E_b^2/\delta)$.

For the other part write $\psi$ for $\Psi$ times the product cutoff. Direct differentiation gives
\[
 |\psi|+S|\psi_r|+S^2|\psi_{rr}|
      +\sigma|\nabla_\omega\psi|+S\sigma|\nabla_\omega\psi_r|
                                                      \le CP/\sqrt S .
\]
Here $\sigma t\le C\sup_{\rm box}(1-\omega_3)$ and the nonzero derivatives of $\chi_0(r/s)$ are confined to $S\asymp s$ with the appropriate scaled bounds. Pair $-(\Delta+1)w$ bilinearly with $e^{-iz}\psi f$. Its lower trace contribution is zero and the upper one has the factor $1-l$. In the weak integral
$\int(\nabla w\cdot\nabla(e^{-iz}\psi f)-w e^{-iz}\psi f)\,dx$
the physical angular derivatives cost $CP\int_{\mathcal D}(d_0+d_0^2/(\delta+a_0))\,d\omega$. The other terms are integrals in $dr\,d\omega$ of $e^{-ir\omega_3}B$ times one of
$v f,v_r f,v f_r,v_r f_r$. The coefficients are formed from $\sqrt r$ times $\psi$ or $\psi_r-i\omega_3\psi$, with possible $1/r$ factors. Thus $|B|+|B_r|\le CP$, $|D_SB|\le CP/(S\sigma)$. Use
\[
 e^{-ir\omega_3}=iY\cdot D_S e^{-ir\omega_3},\qquad
 Y=\frac Sr\frac{\nabla_\omega\omega_3}{t^2},\qquad
 |Y|+S|Y_r|\le C/\sigma,\quad |D_S Y|\le C/(S\sigma^2).
\]
Integrating by parts in angle costs $CP\sqrt{J_0}(H_b+E_b)/(S\sigma^2)$ when the derivative hits $BY$. When it hits a product factor the cost on the ray is at most $(CP/\sigma)d_0(1+e_0/\delta)$ by (17). For a derivative on $v_r$ use $D_S v_r=\partial_r D_S v$ in distributions and return the radial derivative to the phase, $BY$ and $f$ or $f_r$. The coefficient bounds and the radial bounds in (17) on the occupied interval give exactly the same cost. At fixed geometry the zero extension of $v$ is Lipschitz and the test factors paired with distributional derivatives of $v_r$ have $H^1$ regularity and compact support. Thus these calculations include the endpoint terms with no second wall derivative required. Since $H_b\le S\sigma\widetilde E_b$, Cauchy–Schwarz on $\mathcal D$ proves the second bound of (15).

#### 5.3. Summation

On each active ray $[S/4,S/2]$ lies in $O$ up to endpoints. Hence
\[
 P^2\le C\int_{S/4}^{S/2}\big(1-\omega_3+(1+r)^{-2}\big)r^2\,dr,
                 \qquad \sum P^2 J_0\le C\mathcal V .              \tag{18}
\]
The first bound uses comparability of $1-\omega_3$ on the noncap annuli, and $1-\omega_3\le C/S^2$ on a forward cap. The sum uses bounded overlap.

Fix a small numerical $\delta_0>0$. First discard all boxes $S\sigma\le\delta_0\sqrt X$, including the innermost caps for large $X$. Their total $H_b^2$ is at most $C\delta_0 N$. In fact at each scale put $H_S(\omega)=\|v\|_{L^2(S/4,4S)}$. The angular union lies in two caps of total area $\le C\delta_0^2 X/S^2$. Cauchy–Schwarz and (6) give at that scale
\[
 \sum_{\rm small\ boxes}H_b^2\le C\frac{\delta_0\sqrt X}S
                 \|H_S\|_2(\|H_S\|_2+\|\nabla_\omega H_S\|_2).
\]
Sum using $S\ge\sqrt X$, $\sum\|H_S\|_2^2\le CN$ and
$\sum S^{-2}\|\nabla_\omega H_S\|_2^2\le CN/X$ by (14). The direct estimate (15) and (18) now discard these boxes at cost $C(\sqrt{\delta_0}+X^{-1/2})\sqrt{N\mathcal V}$.

On the remaining boxes $\sum\widetilde E_b^2\le C\delta_0^{-2}N/X$. The noncap bound discards $\sigma^{-1}\le\eta\sqrt X$ at cost $C\eta\delta_0^{-1}\sqrt{N\mathcal V}$. Choose $\delta_0$ small, then $\eta$ small compared with $\delta_0$. The boxes still retained have
\[
 S\ge\delta_0\eta X,\qquad
 \sigma\le 1/(\eta\sqrt X),\qquad S\sigma\ge\delta_0\sqrt X.
\]
On the forward ones the first bound of (18) improves by the factor $C(\sigma^2+(S\sigma)^{-2})=O_{\delta_0,\eta}(1/X)$ since $1-\omega_3\asymp\sigma^2$. Discard these by the direct bound. The low radial term is $o(N+\mathcal V_*)$ by (11). Apply (10), absorb the discarded contributions, and use the direct bound once more on the backward boxes. Their whole active intervals lie at $r\ge c X$ and $|\omega+e_3|\le C/\sqrt X$. Thus
\[
 N+\mathcal V_*\le C\sqrt{\mathcal V}
            \left(\int_{\{r\ge c X,\ |\omega+e_3|\le C/\sqrt X\}}
                                    r|u|^2\,dr\,d\omega\right)^{1/2}.
\]
This proves (12).

### 6. Tilted supporting point and the growth to be proved

Continue along a sequence satisfying (11), keeping the same $R$ and $\lambda_0$ in all spectral inequalities. From here on $H$ is reassigned to the disk radius $X^{.49}$. Use $J=\lfloor X^{.01}\rfloor$. The symbol $\mathcal E$ denotes any error bounded by $C\exp(-cJ\log X)$, with possibly different numerical constants at different occurrences. This class absorbs factors $\exp(o(J\log X))$, polynomial losses in $X$, and taking any fixed positive power, a fixed number of times. All decimal exponents are exact rational numbers.

Choose any fixed transverse unit vector, written $e_1$, in the normalized frame. From this point on $P$ denotes the linear function
\[
                  P(x)=-z+x_1/2 .
\]
At $s\ge c_0 X$ call $(s,\theta)$ eligible if the superlevel disk
\[
                     \{b_*\ge s,\quad s|\omega-\theta|\le H\},
                      \qquad H=X^{.49}
\]
supports a nonzero $H^1(S^2)$ function zero almost everywhere off the set, with Rayleigh quotient at most $X^{-.94}$ in the sphere metric at $s$. The constant $c_0>0$ is sufficiently small. There is an eligible pair with $s\ge10c_0 X$ and $|\theta+e_3|\le C/\sqrt X$. Indeed localize the backwards mass from (12) with a smooth angular taper to a slightly larger cap, dyadic radial scales $s\le r\le4s$ and bounded-overlap physical disks of radius $H$ at each $s$. Use the angular norms $\|\zeta\sqrt r\,u\|_{L^2(dr)}$ for product cutoffs $\zeta$. Their squared norms in $d\omega$ sum to at least $cN$ with suitable coverings. The sum of their squared gradient norms with each gradient divided by its own $s$ is at most $C N(X^{-1}+X^{-.98})$. Here the derivative of a Hilbert norm costs at most the norm of the derivative, and the angular taper costs $C\sqrt X/s$. This uses (14) since $s\ge cX$ and the taper derivative and the disk derivatives $O(1/H)$ are in the physical metric. The norm vanishes for $b_*<s$. Selecting by the ratio of these two sums gives the desired quotient for large $X$. The factor $s^2$ from the metric area cancels in the quotient.

Choose any eligible pair $(S,\omega_0)$ maximizing $P(s\theta)$, and put $x_*=S\omega_0$, $P_*=P(x_*)$ and $p_0=P(\omega_0)$. The eligible set is compact at fixed geometry by taking $L^2$ normalized witnesses, weak $H^1$ and strong $L^2$ limits, with the closed superlevels and disks passing to the limit. Indeed the witness norms in $H^1$ are bounded at fixed geometry, since $s$ is bounded by the largest radius. Any compact set in the complement of the limiting closed support misses all sufficiently late supports. Thus
\[
         P_*\ge 5c_0 X,\qquad S\ge c X,\qquad p_0>0 .                \tag{19}
\]
The first inequality is useful even if $p_0$ is small. The tilt gives both an open incident cone of increase, $P(v)\ge c$ whenever $|v+e_3|\le c'$ and $|v|=1$, and a strictly increasing transverse direction on a neighborhood of the backward pole.

We will prove that for every such choice of $x_*$ and some numerical $\kappa_*>0$, one of the two totals at some $x$ in its own fluid satisfies
\[
        \log |U_{D'}(x)|>\kappa_* J\log X+(|x-x_*|/X^2)^{.15},
                        \qquad D'\in\{A,B\}.                       \tag{20}
\]
Otherwise we can take a sequence of failures with coefficients tending to zero. More precisely we disprove along any sequence satisfying (11) the simultaneous bounds
\[
      |U_{D'}(x)|\le\exp\{\gamma_X J\log X+(|x-x_*|/X^2)^{.15}\},
      \qquad \gamma_X\ge0,\quad\gamma_X\longrightarrow0 .
\]
For both fields this holds by hypothesis of contradiction throughout the respective own fluid. The label $D'$ can vary in the estimates. By (1)–(3), with fixed unit cutoffs and the bounded incident modulus,
\[
 \begin{split}
  &|w(y)|+|F^s(y)|+|\beta|(B_1(y))+
           \int_{|y-y'|<1}|y-y'|^{-1}d|\beta|(y')\\
  &\hspace{18mm}\le C\exp\{\gamma_X J\log X+C(|y-x_*|/X^2)^{.15}\}.
                                                                    \tag{21}
 \end{split}
\]
Here fixed additive changes in distance are absorbed in $C$. No estimate on total pressure variation over the whole obstacle is assumed.

#### 6.1. Bounds above the supporting plane

If $P(y)-P_*\ge a D$ with any fixed $a>0$ and $D\ge H$, the following estimate holds for any positive integer $l$:
\[
 \begin{split}
  \|w\|_{H^1(B_3(y))}+|\beta|(B_1(y))
   &\le C(1+D)^2 \exp\{\gamma_X J\log X+
                     C((|y-x_*|+D)/X^2)^{.15}\}\\
   &\qquad\qquad \times(C l X^{.47}/D)^l.                         \tag{22}
 \end{split}
\]
In a ball of sufficiently small fixed relative radius $a'D$ about $y$, every $r\omega$ has $r\ge c_0 X$ and is ineligible as a center at that radius. Indeed the linear score there exceeds $P_*$, and (19) and $|P|_{\rm op}<2$ give the radius condition. For each radius, cover the angular support of a cutoff room field in this ball by disks of physical radius $H$ centered on the support, with smooth cutoffs having bounded overlap, squares summing to at least one there, and physical gradients at most $C/H$. This follows by maximal separated nets since $H\ll r$. By ineligibility each such product has angular Rayleigh quotient at least $X^{-.94}$ if nonzero, as its support is contained in $\{b_*\ge r\}$. Summing, the cutoff cost $CH^{-2}$ is absorbed by that lower bound. Thus the angular term in (13) bounds $c X^{-.94}\|\xi u\|_2^2$ from below for spatial cutoffs supported in this ball. The radial difference is nonnegative and $1/R\le1/X$. Apply (13) with $l$ nested cutoffs between two radii comparable to $a'D$, with gradients $O(l/D)$. The norm contracts by $C l X^{.47}/D$ per step. Use (21) for the initial mass and a fixed unit cutoff in (13), or the ordinary energy test, for the final gradient, then (2) for variation. This proves (22). The fixed ball sizes on the left may be increased by any fixed factor.

Here is a summation convention for later uses. Suppose a length $d$ is comparable to a distance from a test center within $O(X)$ of $x_*$, and the gain in score is at least $a D$, with $D=d$ or $D=d X^{-.10}$ and $D\ge H$. For $d\le C X^2$ use $l=J$, giving ratio at most $C X^{-.01}$ in (22). The bound is $\mathcal E$ after any fixed polynomial cost. For $d>X^2$ use $l=\lfloor d^{.20}\rfloor$, giving ratio at most $C d^{-.515}$ since $X^{.57}\le d^{.285}$. The resulting decay is summable with any fixed polynomial losses in $d$ even after the exponential factor in (22). These assertions apply to unit-ball covers of dyadic shells, costing only $O((1+d)^3)$ balls per shell, and to shells with fixed enlargement margins, after decreasing $a$. For a shell one may split into the two alternatives using the actual distance; no regularity of the threshold set is required.

#### 6.2. A nearly occupied disk

Put $D_0=X^{.40}$. There is an angular disk of physical radius $cD_0$ at $S$ with center $\xi$ satisfying $S|\xi-\omega_0|\le C H$, missing $\{b_*\ge S\}$ on at most a fraction $\mathcal E$. Indeed cover the winning disk by planar squares of side $D_0$ with bounded overlap in uniformly comparable conformal coordinates. Choose one with positive mass and Rayleigh quotient $\le C X^{-.94}$. Rescale it to unit size and normalize the witness. Its gradient norm is at most $CX^{-.07}$ and the mean has modulus at least $1/2$ by the unit-square Poincaré inequality, using Euclidean area on that square for the normalization. For the deviation from the mean on a square $\|f\|_p\le C\sqrt p\,\|\nabla f\|_2$ for $p\ge2$ by the following argument. Average differences along all segments from a point in the square. At fractional parameter $t$ the change of variables costs $t^{-2}$, segment length is at most two and $t\ge|x-y|/2$. Thus $|f|$ is bounded by the convolution of $|\nabla f|$ with $C/|x|$ cut off at distance two. Young's inequality at kernel exponent $2p/(p+2)$ gives the result by approximation. Take $p=J$. The missing fraction in this square, hence also in an inscribed disk up to a constant, is bounded by $(C X^{-.07}\sqrt J)^J=\mathcal E$. Every small ball of radius $c'D_0$ about $s\xi$ with $s/S=1-o(1)$ and $s\le S-D_0$ then lies in $O$ except for a volume fraction $\mathcal E$ if $c'$ is sufficiently small. Indeed project onto this same disk and use the radial length at most $2c'D_0$ in polar integration.

### 7. Testing the true outgoing layer at unrestricted distances

#### 7.1. Profiles and oscillatory integrals

Use fixed smooth bumps of integral one, supported in a prescribed small ball or interval, with derivatives of order $l$ bounded by $C^{l+1}(l!)^2$. Such profiles are obtained from products of $\exp(-1/(1-t^2))$ on $|t|<1$, extended by zero. Cauchy's estimate on disks of radius a small constant times endpoint distance $h$ gives $C^{l+1}l! h^{-l}e^{-c/h}$, and maximizing over $h$ gives the stated bound. Fixed cutoffs equal to one on smaller balls and zero outside larger ones are obtained by convolving characteristic functions with such bumps. All directional derivative bounds follow by the multinomial formula.

We give the integration count for all uses below. In a coordinate scaled to an interval of bounded length, suppose the reciprocal $q_0$ of a real phase derivative has bounds $|q_0^{(l)}|\le D^{-1}C^{l+1}l!$ and a compactly supported amplitude has $|f^{(l)}|\le A C^{l+1}(l!)^2$. For $\mathcal T f=(q_0 f)'$ one has
\[
 |(\mathcal T^n f)^{(l)}|
         \le A C_0 D^{-n} C_1^n C_2^l ((n+l)!)^2 .                 \tag{23}
\]
Take $C_2\ge2C$, $C_0\ge C$, $C_1\ge2CC_2$. In Leibniz' rule for derivative $l+1$ the factor
$\binom{l+1}{j}j!((n+l+1-j)!/(n+l+1)!)^2$ is at most one. Sum the geometric series in $C/C_2$ to prove the induction. Thus $J$ integrations by parts cost at most $C A(C_1 J^2/D)^J$. Whenever $D\ge c X^{.05}$ this gives $\mathcal E$ for any allowed prefactor $\exp(C'X^{.01})$. Analytic derivative bounds on a phase derivative relative to its own nonzero size imply the reciprocal bounds by inversion on a smaller disk, using the Taylor series. The pointwise argument also works on the support of each smooth cutoff in a partition.

The profile bounds persist under composition with an analytic scaled distance with uniform Taylor radii and bounds. Indeed the coefficients of the inner increment are at most $C^n$ in order $n\ge1$. The outer Taylor coefficients of order $j$ are bounded by $C^{j+1}j!$. Summing over the $\binom{n-1}{j-1}$ ordered splittings in the degree-$n$ jet and multiplying by $n!$ gives $C'^{\,n+1}(n!)^2$. Finite products obey the same bounds by Leibniz' rule.

#### 7.2. Remote sources

We will use two kinds of tests. Write $\mathcal P:\mathbb R^m\to\mathbb R^3$ for a linear isometry, $\lambda\in\mathbb R^m$, and
\[
     f(t)=T^{-m}\chi((t-t_0)/T),\qquad
     K(y)=\int f(t)e^{i\lambda\cdot t} G(y-x_c-\mathcal P t)\,dt .
\]
Here $\chi$ is a fixed smooth compact profile, of derivative bounds $C^{n+1}(n!)^2$ in order $n$ as in §7.1, with $|t_0|\le C J T$, $X^{.40}\le T\le X^{.86}$, $|x_c-x_*|\le C X$. All integrals are bilinear. In our cases $m=3,\mathcal P=I,\lambda=-e_3$ or $m=1,\mathcal P t=t\omega,\lambda=1$. We give a rule for the part $d=|y-x_c|>X^2$. Let $v=(y-x_c)/d$. Suppose that in this range either
* $P(y)-P_*\ge c d X^{-.10}$, or
* $|\mathcal P^t v-\lambda|\ge c X^{-.20}$.

Then, uniformly for these tests,
\[
 \int f(t)e^{i\lambda\cdot t} F^s(x_c+\mathcal P t)\,dt
            =-\int_{d\le X^2} K(y)\,d\beta(y)+\mathcal E .      \tag{24}
\]
The substitution of the full physical field is exact before estimation. A uniform bound on $K$ times the total pressure outside $X^2$ would not prove this assertion.

For the proof take $\delta=c'X^{-.20}$, with $c'$ sufficiently small compared with the constant in the second alternative, and multiply the Fourier transform of $f$ by an order-two Gevrey cutoff equal to one on $|\xi|\le\delta/2$ and zero on $|\xi|\ge\delta$. Write $\tilde f$ for the resulting function in the spatial variable. Our Fourier convention uses $e^{-it\cdot\xi}$. We have
\[
 \|\tilde f-f\|_{1}=\mathcal E,\qquad
 \int |t|^n|\tilde f(t)|\,dt\le [C(JT+n^2 X^{.20})]^n
                    \quad(n\ge1).
\]
Indeed after removing the translation the transform of the original profile is $\widehat\chi(T\xi)$. Off the inner ball, $J$ integrations by parts in the direction of the fixed frequency of evaluation, integrating in the profile variable, give the bound $C^{J+1}(J!)^2(T|\xi|)^{-J}$, also for fixed transform derivatives up to polynomial costs by using fixed monomials times the profile. Since $T\delta\ge c X^{.20}$ this proves the $L^1$ bound by Fourier inversion with sufficiently many fixed derivatives of the transform difference and integration of the frequency bound. For the moments use convolution. The inverse transform of the unscaled cutoff is bounded by $C\exp(-c\sqrt{|t|})$, by $n$ integrations by parts with $n$ a small constant times $\sqrt{|t|}$. Its rescaling has absolute moment at most $(Cn^2/\delta)^n$ and the original profile has absolute moment at most $(CJT)^n$. This proves the claims. For $|t|\ge X^2$ one has also $|\tilde f(t)|\le C\exp(-c(\delta |t|)^{1/2})$, since the original support is in $|t|\le C X^{.87}$.

Replace $f$ by $\tilde f$ in the field pairing. The cost is $\mathcal E$ by (21) and the last tail bound, since $\delta |t|\gtrsim |t|^{.9}$ beyond $X^2$. Use the layer representation in (1) and Fubini, valid at each fixed geometry by compactness of the charge and (3). For sources $d\le X^2$ restore $f$ at cost $\mathcal E$: their absolute potential is bounded uniformly by $\exp(o(J\log X))$ by (21) and a unit-ball cover, even at points on the charge.

Consider the remaining dyadic shells $d\asymp D$, $D\ge X^2$. Their absolute potentials, uniformly in the sampling point, are bounded by a fixed polynomial in $D$ times
$\exp(\gamma_X J\log X+C(D/X^2)^{.15})$
by (21) and unit covers. For $n=\lfloor D^{.17}\rfloor$ the moment ratio
\[
           C(JT+n^2 X^{.20})/\sqrt D
                       \le C'(D^{.435}+D^{.44})/\sqrt D
                       \le C''D^{-.06}
\]
therefore discards $|t|\ge c_2\sqrt D$ at summable $\mathcal E$ cost, for any small fixed $c_2>0$. On the remaining part, the kernel is bounded by $C/D$ and the first alternative is handled by (22). In the second expand
\[
 \frac d{|y-x_c-\mathcal P t|}
       \exp i\big(|y-x_c-\mathcal P t|-d+v\cdot\mathcal P t\big)
\]
to order $n-1$ in $t$. This extends holomorphically with a uniform bound to a polydisk of radius $c_3\sqrt D$, by the bilinear distance formula and the $O(|t|^2/D)$ remainder in the distance after the linear term. For sufficiently small $c_2$ the error is bounded by $(C|t|/\sqrt D)^n$ and the degree $l$ coefficients by $C^{l+1}D^{-l/2}$. Each polynomial term integrates to zero against $\tilde f(t)e^{i(\lambda-\mathcal P^t v)\cdot t}$ on full space by the exact frequency support. The restoration of their tails past $c_2\sqrt D$ costs at most the same $n$-th moment bound with a changed constant, since there $(|t|/\sqrt D)^l\le C^n (|t|/\sqrt D)^n$ for $l<n$. Thus the remainder and tails cost at most
$\exp(-c D^{.17}\log D)$ after the shell variation factor. This proves (24) without a global bound on diameter or source strength.

#### 7.3. A test in the material and separation of radial slices

Consider centers $x_c=s\xi$ on the ray in §6.2 with $|S-s|\le X^{.8}$, $s\le S-D_0$ and $P(x_c)\ge P_*-C_0 H$. Here $C_0$ is any fixed constant. Use the three-dimensional test with $T=D_0,t_0=0$ and a nonnegative profile of integral one supported in the small ball from §6.2. By (21) and the missing fraction, the field pairing in (24) is $-e^{i(x_c)_3}+\mathcal E$. The far-shell alternatives hold since in a fixed small cone about $-e_3$ we have $P(v)\ge c$, and off the cone $|v+e_3|\ge c'$. In the remaining range $C_3 H<d\le X^2$, take $C_3$ sufficiently large depending on $C_0$. Inside that cone $P(y)-P_*\ge c''d$ so (22) applies. Outside it the phase gradient in $t$ is separated from zero on the bump by the fixed angular gap and $D_0/d=o(1)$. On the scaled bump a directional first derivative is bounded below by $c D_0$, with the relative analytic bounds of §7.1, by differentiating the distance formula. The $J$ integrations (23) give $\mathcal E$, since even the crude cost $C^{J+1}((2J)!)^2$ is at most $\exp(.04J\log X+O(J))$. Variation in this finite region costs only $\exp(o(J\log X))$. We have proved
\[
                   \int_{|y-x_c|\le C_3 H}
                                      |K(y)|\,d|\beta|(y)\ge1/2 ,
                   \qquad \sup|K|\le C/D_0 .                     \tag{25}
\]
The kernel bound is direct integration of $|x|^{-1}$ against the scaled three-dimensional bump.

We claim
\[
                              p_0>X^{-.10}.                        \tag{26}
\]
Otherwise use $\lfloor X^{.08}\rfloor$ successive centers $x_j=s_j\xi$, $s_j=S-j A H$, with a fixed $A\ge10$ to be chosen. Their scores are at least $P_*-C_0 H$ since $P(\xi)\le X^{-.10}+C H/S$, $S|\xi-\omega_0|\le CH$ and $A X^{.08-.10}=o(1)$. Thus $C_0$ and then $C_3$ can be fixed before taking $A$ large, with only the threshold in $X$ changing. Every center gives (25).

For each $j$ there must be a radius $r_j$ with $|r_j-s_j|\le(C_3+4)H$ such that the sphere at radius $r_j$ has area at least $X^{.94}$ in the set
\[
       \{\omega:a_*<r_j<b_*,\quad|r_j\omega-x_j|<(C_3+4)H\}.       \tag{26a}
\]
Indeed if almost all these slices had smaller area, a zero-extended $H^1$ test $g$ supported on each such slice would have
$\int |g|^2\le C X^{.94}\int |\nabla_{\rm sphere}g|^2$ in the physical sphere metric. Use a uniformly comparable planar chart on this disk of diameter $O(H)=o(r_j)$, or at each tested slice radius in place of $r_j$. For a compactly supported planar function, integration along horizontal and vertical lines gives $\int|g|^2\le\|\partial_1 g\|_1\|\partial_2 g\|_1$; the derivatives vanish almost everywhere off its support in the measure sense, so Cauchy–Schwarz gives the claim. The cutoffs used here are inside the chart. Consequently (13) with $J$ nested cutoffs between radii $(C_3+3)H$ and $(C_3+1)H$ about $x_j$ contracts the squared mass by $C X^{.94} J^2/H^2\le C X^{-.02}$ per step, after absorption. By (21) the initial mass costs only $\exp(o(J\log X))$. This gives $\mathcal E$ pressure variation in the ball of (25) by (2), contrary to (25).

Fix $A>4(C_3+4)+10$. The radii in (26a) are pairwise separated by more than four. The corresponding angular sets are disjoint by the single radial interval. They all lie in the same disk of physical radius $C H$ at $S$ by $r_j|\omega-\xi|\le2(C_3+4)H$ and $r_j/S=1-o(1)$. Measuring all areas there would require
\[
                     \lfloor X^{.08}\rfloor X^{.94}
                                  \le C H^2=C X^{.98},
\]
which is impossible. This proves (26). We keep (25) at the single center $(S-10D_0)\xi$ for the final contradiction.

### 8. Comparing the outgoing kernel to the actual radial modes

Put $u_-(\omega)=|\omega+e_3|$. In the angular patch $S|\omega-\omega_0|\le 10X^{.59}$ use the scaled metric
\[
             dQ=S^2d\omega/X,\qquad
             \nabla_Q=(\sqrt X/S)\nabla_\omega .
\]
Thus unit disks have physical radius $\sqrt X$ at $S$. Take the following scales.
\[
\begin{array}{c|cccc}
 &T&\zeta_0&H_0=T X^{\zeta_0}&\rho\\ \hline
 u_-(\omega_0)\ge X^{-.40}\quad({\rm oblique})
    &X^{.86}&.015&X^{.875}&X^{-.01}\\
 u_-(\omega_0)< X^{-.40}\quad({\rm axial})
    &X^{.57}&.030&X^{.600}&X^{-.11}
\end{array}
\]
In both cases $JT=o(H_0)$ and $H_0=o(S)$.
In the oblique case $|\omega+e_3|\ge X^{-.40}/2$ on the patch, and in the axial case $|\omega+e_3|\le2X^{-.40}$, since $X^{.59}/S=O(X^{-.41})$. In the oblique case $P(\omega)\ge X^{-.10}/2$ by (26). In the axial case $P(\omega)\ge1/2$. For $r'\ge S$ and angles in the patch,
\[
        P(r'\omega')-P_*\ge (r'-S)P(\omega')-C X^{.59}.
\]
Consequently
\[
 \begin{array}{c|cc}
             &r'-S\text{ at least}
                      &\text{score gain at least}\\ \hline
       \text{oblique}&X^{.75}& c(r'-S)X^{-.10}\\
       \text{axial}&X^{.595}& c(r'-S)
 \end{array}                                                        \tag{27}
\]
uniformly, also after any fixed physical enlargement with adjusted constants at the thresholds. Both thresholds are $o(H_0)$.

In all scaled disks of fixed radius in this patch the regions (27) contribute only $\mathcal E$ to the room mass, gradient and pressure, also with fixed powers of $r'/S$ in volume integrals. Apply (22) and cover by unit balls: at a radial distance $d'=r'-S$ the number for a unit slab is at most a fixed polynomial in $X$ and $1+d'$, since the physical width is $C\sqrt X\,r'/S$, with $r'/S\le1+C d'/X$. The distance to $x_*$ has the same kind of bound. Summation is as after (22). This does not use any global upper bound on the room energy. The angular norm $\int|\nabla_Q w|^2dr\,dQ$ is bounded by the unscaled physical gradient integral there. Here $dQ=S^2d\omega/X$ and $\nabla_Q=(\sqrt X/S)\nabla_\omega$.

Take a fixed nonnegative normalized smooth bump $\eta$ compactly supported in $(0,1)$ with the derivative bounds of §7.1. For $1\le j\le C_0J$ with any fixed $C_0$ use
\[
 \eta_j(r)=T^{-1}\eta((S-r)/T-j-3),\qquad
            A_j(\omega)=\int\eta_j(r)e^{ir}F^s(r\omega)\,dr .
\]
Take $0\le\theta_j\le1$ increasing from zero at $S-(j+1)T$ to one at $S-jT$, derivative $\le C/T$. Set
\[
 m_j=\|\theta_j w\|_{L^2(dr)},\quad
 P_j=\pi^{-1}\int e^{ir}\theta_j w\,dr,\qquad
 M_{m,j}^2=\int_{\mathbb D_m}\int_{r\ge S-jT}|w|^2\,dr\,dQ .
\]
Here $\mathbb D_m$ is any disk of fixed scaled radius $m$ with the requisite fixed enlargements inside the patch. We write $M_+$ to allow an increase of $m,j$ by fixed numerical constants. We will always use fixed disk sizes in local estimates, even when iterating.

**Local comparison.** On these disks
\[
\begin{split}
 &\|m_j\|_{H^1_Q}+\|P_j\|_{H^1_Q}+\|m_j\|_\infty\le C M_++\mathcal E,\\
 &\|\,|P_j|-m_j/\sqrt{2\pi}\,\|_2+
     \|P_j-\theta_j(b_*)P_{j+2}\|_2\le C X^{-1/2} M_++\mathcal E.
\end{split}                                                         \tag{28}
\]
Moreover
\[
 \left|\int g(A_j+P_{j+2})\,dQ\right|
      \le(C\rho M_++\mathcal E)\|g\|_{H^1_Q}.                       \tag{29}
\]
In (29) $g$ belongs to $H^1$ on the sphere, is supported in the disk and vanishes a.e. on $b_*<S-(j+1)T$. The angular norms use the metric of $dQ$. All errors and constants are uniform in the stated ranges.

#### 8.1. Energy and radial norms

Call an interval active if it meets $r\ge S-jT$ on the disk. We first prove
\[
\begin{split}
 &\int_{\mathbb D_m}\int_{r\ge S-jT}(|w|^2+|w_r|^2+|\nabla_Q w|^2)
                                   \,dr\,dQ\le C M_+^2+\mathcal E,\\
 &e(\omega)^2=\int_{\rm interval}(|w_r|^2-\lambda_0 |w|^2)\,dr
    \ge0,\qquad
       \int_{\rm active}e^2\,dQ\le C X^{-1}M_+^2+\mathcal E.
\end{split}                       \tag{30}
\]
Use (13) with a product cutoff supported on a fixed larger disk and a slab starting at $S-(j+C)T$. Take the cutoff equal to one on all active intervals, allowing a margin of four below $S-jT$. Angular cutoff gradients in physical length cost $C/\sqrt X$ and radial ones $C/T$. On $r\asymp S$ use $|u|^2dr\,d\omega=X(r/S)^2|w|^2dr\,dQ$. The higher part $r>2S$ contributes $\mathcal E$ by (22), (27). In particular $\int|\nabla_Qw|^2dr\,dQ=\int|\nabla_\omega w|^2dr\,d\omega\le\int|\nabla w|^2dx$ on such a set. Thus the right side of (13) is $\le C M_+^2+\mathcal E$. Its left angular term is the squared scaled angular gradient integral of the cutoff field $w$. The radial deficit is nonnegative interval by interval. Adding back the radial $\lambda_0$ term gives the first bound of (30). On a retained active interval
\[
 \int|(rw)_r|^2\,dr=\int r^2|w_r|^2\,dr,\qquad
                      |r^2/b_*^2-1|\le C/S .
\]
Divide its radial deficit with measure factor $X/S^2$ by $X b_*^2/S^2$. The comparison error is at most $C/S$ times the interval mass and radial energy. Integrate and use $S\ge cX$ and the first bound of (30). Intervals above the threshold (27) with a fixed margin have negligible unweighted mass and energy by the same tail estimate. This proves (30).

The $H^1$ estimates of (28) follow by differentiating the radial integral and norm using the interval length. On an active interval of length $h\ge\pi/2$ apply (16) with $V=w$. The ratio of the modulus of the first-sine integral against $e^{ir}/\pi$ to its norm is $1/\sqrt{2\pi}$ at $h=\pi$ and is Lipschitz in $h$ on this range by rescaling. Here $(W-h)\|w\|_2\le Ce$ along a ray and $W-\pi=O(X^{-1})$. For shorter intervals the whole radial norm is at most $Ce$. Freezing $\theta_j$ at $b_*$ costs $C/T$ times the norm, and $\theta_{j+2}=1$ on any interval contributing to $\theta_jw$. This proves the second line of (28) by (30).

For the supremum, test the radial equation for $u$ with $\theta_j^2\bar u$ times a smooth angular function. Taking real parts gives in angular distributions
\[
 -\tfrac12\Delta_Q m_j^2\le
        \frac X{S^2}\int(X^{-1}\theta_j^2+|\theta'_j|^2)r^2|w|^2\,dr .
\]
Indeed the angular Laplacian is obtained from $r^{-2}\Re(\bar u\Delta_\omega u)$, leaving a nonnegative angular energy on the left. The radial inequality is that in (13). Through $2S$ the right side is at most $C m_{j+2}^2$, bounded in $L^2_Q$ by $C M_+^2+\mathcal E$ by (6) in uniformly comparable conformal charts on fixed enlarged disks. For $r>2S$, the $L^2(dr)$ norm of $(r/S)w$ has $H^1_Q$ norm $\mathcal E$ on a slightly enlarged disk by (22), (27), the derivative inequality for a Hilbert norm, and the same summation with powers of $r/S$. Hence its square has $L^2_Q$ norm $\mathcal E$ by the same local estimate. In conformal coordinates subtract the logarithmic potential for $-\Delta$ of the right side with cutoff and metric factor on a larger disk, including the factor two in the inequality. Its supremum is bounded by a constant times the $L^2$ norm of that right side. The submean inequality for the remaining subharmonic function now gives the supremum in (28). The radial norms have continuous representatives at fixed geometry.

#### 8.2. Nonstationary sources and the retained kernel

Normalize $\|g\|_{H^1_Q}=1$. With $x'=r'\omega'$ define
\[
 d_1=|x'-r\omega|,\quad n=(x'-r\omega)/d_1,\quad
 D_1=\partial_r(r+d_1)=1-n\cdot\omega,\quad
 K_j(\omega,x')=\int\frac{\eta_j(r)e^{i(r+d_1)}}{4\pi d_1}\,dr .
\]
On a piece where $d_1\asymp D$ the distance extends analytically to disks of radius $cD$ about real points, with modulus comparable to $D$. Indeed a displacement $\xi$ changes its square by at most $2d_1|\xi|+|\xi|^2$. Moreover
\[
                      D_1'=D_1(1+n\cdot\omega)/d_1 .
\]
The coefficient is analytic with bound $C/D$ there. Integration of this equality and Cauchy's estimate give analytic derivative bounds for $D_1$ and its reciprocal **relative to their own size** on this scale wherever $D_1>0$. Thus the inverse phase derivative in (23) costs just one inverse factor per integration.

For each $\omega$ in the testing disk apply (24) at $x_c=S\omega$ with $\mathcal P t=t\omega$, $\lambda=1$ and $f(t)=\eta_j(S+t)$, accounting for the constant factor $e^{iS}$. For $v$ within $cX^{-.10}$ of $\omega$ in the oblique case, or within a small fixed $c$ of it in the axial case, $P(v)\ge c'X^{-.10}$ or $c'$ respectively. Since $P(S\omega)-P_*\ge-C X^{.59}$, the first alternative in (24) holds for $d>X^2$. The other directions have $1-v\cdot\omega=|v-\omega|^2/2$ at least $c''X^{-.20}$. Hence (24) applies uniformly.

For $H_0\le d=|y-S\omega|\le X^2$ use the same cones. The gain in the first cone is at least $c d X^{-.10}$ for the oblique case since $.875-.10>.59$. In the axial cone the gain is at least $c d$ since $.600>.59$. Thus (22) discards these terms. In the other directions, $|t|/d\le C JT/H_0=o(1)$ on the averaging support. The new direction $n=(d v-t\omega)/|d v-t\omega|$ satisfies
\[
                 1-n\cdot\omega\ge c'(1-v\cdot\omega).
\]
For $v\cdot\omega\le1/2$ this is direct; otherwise use the transverse component $d\sqrt{1-(v\cdot\omega)^2}/|dv-t\omega|$. Writing $d_1=|y-r\omega|$, the derivative $D_1=1-n\cdot\omega$ of the phase $r+d_1$ obeys $D_1'=D_1(1+n\cdot\omega)/d_1$. The analytic distance formula above gives derivative estimates on scale $d$ relative to $D_1$ itself. Thus the nonstationarity on scale $T$ is at least $c T X^{-.20}$, and the $J$ integrations in (23) give $\mathcal E$. This is before pairing with the pressure, whose variation in the finite range costs at most $\exp(o(J\log X))$ by (21). We may discard the entire range $d>H_0$ with this error, also if bounded source cutoffs are inserted **in the range $d\le X^2$**. The part $d>X^2$ used (24) itself, with no alteration to the compact test after filtering except the justified restoration there.

Use a cutoff $\chi(r')$ equal to one for $|r'-S|\le H_0$, zero outside $2H_0$, multiplied by a lower cutoff one for $r'\ge S-(j+6)T$ and zero below $S-(j+7)T$. The product derivative costs $C/T$. In the lower discarded band $r'<S-(j+6)T$, $d_1\ge2T$ and $D_1\ge1$, so (23) again gives $\mathcal E$. We take **also**
\[
                       v_0=S|\omega-\omega'|\le10H_0              \tag{31a}
\]
in the retained kernel, where $y=r'\omega'$. In fact when $d\le H_0$, $r'\sim S$ and $v_0\le 2H_0$ by the distance identity. Conversely the cutoff band with (31a) has $d\le C H_0<X^2$. All retained and transition regions of this representation thus have only polynomial physical diameter and lie within a polynomial distance of $x_*$. This applies for each $\omega$ before integrating against $g$ with $\|g\|_{H^1_Q}=1$, which has bounded $L^1_Q$ norm on the fixed disk.

On $|r'-S|\le2H_0$ put $v_0=S|\omega-\omega'|$, $v_c=\sqrt T X^{\zeta_0}$. Within (31a) there is a nonnegative radial majorant with
\[
 \begin{split}
 |K_j|&\le k_0(v_0)+\mathcal E,\qquad
      \operatorname{supp} k_0\subset[0,v_c X^{.025}],\\
 \int_0^\infty v_0^{1+i}k_0(v_0)\,dv_0
        &\le C T^{i/2} X^{(2+i)\zeta_0}(\log X)^2,\qquad i=0,1 .
\end{split}                       \tag{31}
\]
For $0<v_0\le v_c$ integrate the distance bound directly using
$d_1^2=(r-r')^2+(rr'/S^2)v_0^2$. It gives $C T^{-1}(1+\log_+(T/v_0))$. At $v_0=0$ the integral can diverge on a single ray. The angular assertions are almost everywhere and the logarithm is locally square integrable in angular area. In particular (1) permits Fubini against an $L^2_Q$ test and finite pressure at each fixed geometry even before oscillatory cancellation.

For $v_c<v_0\le10H_0$ the transverse component gives $D_1\ge c v_0^2/d_1^2$ since the angular separation is $o(1)$ and $r'\sim S$. Use a dyadic partition $d_1\asymp D$ from $c v_0$ to $CH_0$ formed by differences of dilations of a cumulative bump from §7.1. The scale is $B=\min(D,T)$, and the pieces have length at most $CB$ since $|r-r'|\le d_1$ and the averaging interval has length $T$. There are at most two connected distance pieces per scale. The scaled prefactor is $CB/(TD)\le C/T$, and the nonstationarity parameter in (23) is at least
\[
                 c B v_0^2/D^2\ \ge\ c' v_0^2/(T X^{2\zeta_0}).
\]
Use the derivative and composition bounds of §7.1. Integrate against each smooth cutoff before estimating its support, so no endpoint terms occur at the artificial distance divisions. Four integrations and summation in $D$ give $C T^{-1}(1+\log X)(v_c/v_0)^8$. Past $v_c X^{.025}$ use $J$ integrations since the parameter is at least $c X^{.05}$. Integration of the retained bounds proves (31). The support exponents are $.470$ and $.340$, both below $1/2$.

#### 8.3. Spherical pairing

The remaining term of $\int g A_j\,dQ$ by (1) is
\[
 -\frac1X\int\chi(r')\frac{S^2}{r'^2}\mathcal K g(\omega',r')\,d\beta(x'),
 \qquad
 \mathcal K g=r'^2\int_{v_0\le10H_0}K_j(\omega,r'\omega')g(\omega)\,d\omega .
\]
For a constant, changing variables from polar angle to distance has area differential $2\pi d_1\,dd_1/(rr')$, giving
\[
 r'^2\int_{\{v_0\le10H_0\}} K_j\,d\omega
       =\int\eta_j(r)e^{ir}\frac{r'}{2ir}
                   \left(e^{iD_c(r)}-e^{i|r-r'|}\right)dr,\quad
       D_c(r)^2=(r-r')^2+100H_0^2 rr'/S^2 .
\]
Here $|r-r'|\le(2+o(1))H_0$ and $r,r'\sim S$ throughout the radial integration. More precisely the ratios to $S$ tend to one uniformly. Thus $D_c\ge (10-o(1))H_0$, $1+D_c'\ge1/2$ and $|D_c''|\le C/H_0$. One integration by parts makes the upper endpoint term $O(T^{-1})$. The lower endpoint for $r>r^\prime$ has phase derivative two. For $r<r^\prime$ it has constant phase, and replacing $r^\prime/r$ by one costs $O(H_0/S)$. The result is
\[
                       \frac i2 e^{ir'}\int_{r<r'}\eta_j(r)\,dr
                                   +O(H_0/S+T^{-1}).
\]
On the upper graph where $g\ne0$ the cumulative integral equals one since $b_*\ge S-(j+1)T$.

For the difference $\mathcal K g-g(\omega')\mathcal K1$ the majorant from (31) is
\[
 B_g(\omega')=C S^2\int k_0(S|\omega-\omega'|)\,
                       |g(\omega)-g(\omega')|\,d\omega
\]
up to $\mathcal E(1+|g(\omega')|)$ using $r'\sim S$ and the truncation (31a). Indeed the area $r'^2\int_{v_0\le10H_0}d\omega$ is at most $CH_0^2$, and $r'^2\int|g|\,d\omega\le C X$. Thus the additive error has only polynomial losses and can be taken zero outside the physical enlargement by $10H_0$ of the disk at radius $S$. The main majorant $B_g$ is supported within one additional scaled unit of the test disk and satisfies
\[
 \|B_g\|_2\le C(\log X)^2X^{3\zeta_0}\sqrt{T/X},\qquad
 \|\nabla_Q B_g\|_2\le C(\log X)^2X^{2\zeta_0}.                     \tag{32}
\]
Indeed at fixed $v_0$ the short arc has scaled length at most $C v_0/\sqrt X$. Uniform initial point and azimuth give uniform intermediate points along the arc. Integrate the derivative of $g$ and use Minkowski, then the area factor $2\pi v_0\,dv_0/S^2$ and the first moment in (31). For the gradient rotate both arguments simultaneously. The difference of the two absolute values is bounded by the sum of the two differences of $g$ under this same rotation. The kernel is unchanged. Use the zeroth moment and difference quotients for the three rotation generators multiplied by $\sqrt X/S$, whose squared derivatives sum to $|\nabla_Qg|^2$. Approximation proves both statements for $H^1$ tests.

For any nonnegative angular $H^1$ function $D$ supported on the enlarged disk, (2) gives
\[
 \frac1X\int\chi D\,d|\beta|
 \le C(M_++\mathcal E)
           \big((1+T^{-1})\|D\|_2+X^{-1/2}\|\nabla_QD\|_2\big).
                                                                        \tag{33}
\]
Use $dx/X=(r'/S)^2dr'\,dQ$ and the physical angular derivative factor $O(X^{-1/2})$. Both $w$ and its gradient vanish almost everywhere outside the occupied intervals. Apply Cauchy–Schwarz first in their length at most four, then in angle with (30). The lower cutoff ensures a fixed enlargement of indices. This argument incurs no factor growing with the radial thickness of the cutoff. Apply (33) to $D=B_g$ and $D=|g|$. For the uniform error without $|g|$ use (21) and a unit-ball cover inside this physical enlargement of diameter $O(H_0)$, at distance $O(X)$ from $x_*$. Its cost is $\exp(o(J\log X))$ times the raw error. The term with $|g|$ uses (33). Replacing $S^2/r'^2$ by one in the constant term costs $O(H_0/S)$ times the bound for $|g|$. All pressure factors involving $g(\omega')$ are confined to the cutoff band.

For clarity the powers in the largest errors, up to $(\log X)^2$, are
\[
\begin{array}{c|rrrr}
  &B_g&X^{-1/2}\nabla_Q B_g&H_0/S&\rho\\ \hline
 {\rm oblique}&-.025&-.470&-.125&-.010\\
 {\rm axial}&-.125&-.440&-.400&-.110
\end{array}
\]
so all errors fit in $O(\rho M_+)+\mathcal E$. This gives
\[
          \int g A_j\,dQ
              =-\frac i{2X}\int\chi e^{ir'}g\,d\beta
                              +O(\rho M_+)+\mathcal E .             \tag{34}
\]

#### 8.4. Isolating the upper conormal

To avoid division by a tiny mass, take
$\widehat M=M_++\exp(-\delta J\log X)$ with fixed $\delta>0$ small enough to dominate the finite list of raw errors through (30) after taking roots and multiplying by $X^{1/2}$. On the enlarged disk and retained band, (30) now holds for norms with right side $C\widehat M$ and for $\|e\|_2$ with $C X^{-1/2}\widehat M$. The difference $\widehat M-M_+$ belongs to the same error class. Take
\[
 H_1=\chi w/\widehat M,\quad a_1=\|H_1\|_{L^2(dr)},\quad
 \tau=X^{-1/4},\quad B_1=1+|g|,\quad
 f(r,\omega)=\frac{c_W\int_0^r |H_1|\,dt}{\tau B_1+a_1},
                    \qquad \ell=1-f(\infty,\omega)
\]
with $c_W$ from (16). Then
\[
 \begin{split}
  |f|+|\ell|+\|f_r\|_{L^2(dr)}&\le C,\\
  |g|(|\nabla_Q f|+|\nabla_Q\ell|)
    &\le C\left(\tau^{-1}\|\nabla_QH_1\|_{L^2(dr)}+|\nabla_Q g|\right).
 \end{split}                                                         \tag{35}
\]
The numerator is bounded by $C a_1$ by the interval length, and its angular gradient as well as that of $a_1$ by $C\|\nabla_QH_1\|_{L^2(dr)}$. Use $|g|/(\tau B_1+a_1)\le1/\tau$. Thus $\chi g f$ and $\chi|g||\ell|$ are admissible $H^1$ tests. For instance truncate the exterior $g$ factor in the product with $f$ unchanged and pass to the limit in the weak derivatives by (35). Membership here is at fixed geometry on the finite radial support. Norm estimates for the pairings always restrict to occupied intervals. On the graphs the traces agree almost everywhere with the absolutely continuous radial representatives by changing to graph coordinates. The lower endpoint has $f=0$ and the upper has $f=1-\ell$.

On rays with $g\ne0$ and $b_*\le S+H_0/2$, $\chi=\theta_{j+2}=1$ on the entire occupied interval since $b_*\ge S-(j+1)T$, $h\le4$ and $(j+7)T=o(H_0)$. By (16) on these rays
\[
                    a_1|\ell|\le C(\tau B_1+e/\widehat M).
\]
For $b_*>S+H_0/2$ the whole interval is in (27) for large $X$. There the crude unnormalized bound $|\ell|\|w\|_{L^2(dr)}\le C\|w\|_{L^2(dr)}$ costs $\mathcal E$ after integration against $|g|$. Applying (2) to $\chi |g||\ell|$ gives
\[
 \frac1X\int\chi |g||\ell|\,d|\beta|
    \le C\widehat M\big(\tau+X^{-1/2}+T^{-1}+X^{-1/2}\tau^{-1}\big)
                                                 +\mathcal E.        \tag{36}
\]
For the undifferentiated term use the bound on $a_1|\ell|$ and $\int|g|B_1\,dQ\le C$ on the fixed disk. The radial cutoff derivative costs $C/T$. For the angular terms use (35), $\|\nabla_Q H_1\|_{L^2(dr\,dQ)}\le C$ on the enlarged disk and (30) with physical derivative conversion $O(X^{-1/2})$. The $H^1$ test $g$ and its derivative vanish almost everywhere off the permitted angular support.

Pair $-(\Delta+1)w$ bilinearly with $X^{-1}\chi g e^{ir} f$. By (1) the result is the upper conormal integral divided by $X$ from (34), up to (36). The angular terms in the weak volume integral cost $C X^{-1}(1+\tau^{-1})\widehat M$ by (30), (35) because each angular gradient supplies $X^{-1/2}$. High intervals $b_*>S+H_0/2$ cost $\mathcal E$ in the radial terms by (27) and the uniform radial bounds for $f,f_r$, also for the cutoff derivative. For the remaining intervals on the support of $g$ the radial terms are
\[
             \int g\int(r/S)^2
                  \big[w_r(e^{ir}f)_r-w e^{ir}f\big]\,dr\,dQ .
\]
Replacing $(r/S)^2$ by one costs $C(H_0/S)\widehat M$. Keep $f$ fixed. For $h\ge\pi/2$ replace only $w$ by its first projection $w_1=A_1\sin(\pi(r-a_*)/h)$ at radial $H^1$ cost $Ce$ by (16). Integrating by parts,
\[
 \int\big[(w_1)_r(e^{ir}f)_r-w_1e^{ir}f\big]\,dr
    =-\tfrac{\pi}{h}A_1 e^{ib_*}(1-\ell)
                    +(\pi^2/h^2-1)\int w_1 e^{ir}f\,dr .
\]
The last error costs $C(e+X^{-1}\|w\|_{L^2(dr)})$, since $(W-h)\|w\|_2\le Ce$ on the ray. Also $|A_1\ell|\le C(e+\tau B_1\widehat M)$. At $h=\pi$,
\[
             -A_1 e^{i(a_*+\pi)}
               =-\frac{2i}{\pi}\int_0^\pi A_1 e^{i(a_*+t)}\sin t\,dt .
\]
By Lipschitz dependence in $h$ after rescaling, the formula comparing $-(\pi/h)A_1 e^{ib_*}$ to the corresponding integral of $w_1$ holds with error $C(e+X^{-1}\|w\|_2)$ throughout $[\pi/2,W]$. The radial error of $w-w_1$ in $P_{j+2}$ costs $Ce$ too. On short rays use the whole-norm bound of (16). Integrate against $g$, using (30), and recall $\theta_{j+2}=1$ on the contributing intervals. This yields
\[
          X^{-1}\int\chi e^{ir}g\,d\beta
                 =-2i\int gP_{j+2}\,dQ+O(\rho M_+)+\mathcal E.
\]
The product of the two multipliers in (34) is $(-i/2)(-2i)=-1$. This proves (29), including the sign and the claimed homogeneity.

### 9. Repeated comparison and the transverse direction

Where $m_j>0$ the averaging interval is inside $O$. There the exact plane gives
\[
 A_j=-\int\eta_j(r)e^{ir(1+\omega_3)}\,dr
   =\begin{cases}
     \mathcal E&{\rm oblique},\\
     -e^{i\Phi}+O(X^{-.22})&{\rm axial},\qquad \Phi=S(1+\omega_3).
    \end{cases}                                                     \tag{37}
\]
In the first row $T(1+\omega_3)=T u_-^2/2\ge cX^{.06}$ and (23) applies. In the second, $(j+4)T u_-^2\le C X^{.01+.57-.80}$ and $|\nabla_Q\Phi|\le C X^{.10}$.

Take $g=\zeta^2\bar P_j$ in (29), with a smooth taper $\zeta$ equal to one on the test disk. This satisfies the support condition. By (28), $0\le\theta_j\le1$,
\[
 \Re\int\zeta^2\bar P_j P_{j+2}\,dQ
                    \ge\|\zeta P_j\|_2^2-C X^{-1/2}M_+^2-\mathcal E .
\]
Indeed insert $P_j=\theta_j(b_*)P_{j+2}$ up to the $L^2$ error of (28) in the difference of the two forms. The leading weight $\theta_j(1-\theta_j)$ is nonnegative. The square controls $M_{m,j}^2$ up to fixed factors and the same errors by the modulus estimate and $\theta_j=1$ on the slab. In the axial case absorb the plane term by half the leading square and a constant on a fixed disk. By (29), (37) this gives
\[
    M_{m,j}^2\le
    \begin{cases}
         C X^{-.01} M_+^2+\mathcal E&{\rm oblique},\\
         C_m+C X^{-.11} M_+^2+\mathcal E&{\rm axial}.
    \end{cases}                                                     \tag{38}
\]

In these estimates the taper norm in the $H^1_Q$ pairing is $O(M_++\mathcal E)$ by (28). Products of a raw $\mathcal E$ with one factor $M_+$ can be estimated by Young’s inequality with a fixed power of $X$ in front of the resulting squared error. Here are the iteration details. A fixed enlargement of a unit disk is covered by a fixed number of unit disks with centers at uniformly bounded scaled distance. Use the supremum of their squared norms, increasing the radial index by a fixed constant using monotonicity of the slab mass. After $J$ iterations the total increase in physical angular distance is $O(J\sqrt X)=O(X^{.51})$ at scale $S$, and the index increase is at most $CJ$. The initial estimate (29) is available up to any fixed multiple of $J$, so the iteration may start at any required fixed multiple by allowing a larger one in the comparison. The terminal squared norm is bounded by $\exp(o(J\log X))$ by (21), (22), (27). Indeed up to the threshold in (27) the slab has polynomial length and physical diameter $O(X)$ with $r/S\sim1$. The remaining tail is $\mathcal E$. The multiplier of the terminal squared norm is at most $(CX^{-.01})^J$. The additive errors sum geometrically. No successive roots of errors are taken. Thus on disks with centers within $8X^{.59}$ of the maximizing direction in physical angular distance, $M_{m,j}=\mathcal E$ in the oblique case and $M_{m,j}\le C_m$ in the axial case. By (28) this also holds for $m_j,|P_j|$ in supremum norm.

#### 9.1. Propagation in the axial case

Use conformal planar coordinates for the scaled angular metric centered at $-e_3$, obtained by stereographic projection rescaled to unit metric factor at the center. That factor tends uniformly to one on the patch and up to the center by the axial case assumption. Use ordinary planar area on fixed squares. For a side-four square $E$ and $0<\sigma\le1$ take
\[
          g=\zeta\min(1,m_j/\sigma)\,\overline{(P_{j+2}-e^{i\Phi})}
\]
with a nonnegative taper one on $E$. Its $H^1_Q$ norm is bounded by $C X^{.10}/\sigma$ by the preceding estimates. It is supported on the permitted set. From (29), (37),
\[
         \int_{E\cap\{m_j>\sigma\}} |P_{j+2}-e^{i\Phi}|^2\,dQ
                               \le C X^{-.01}/\sigma .
\]
Here the error in the axial row of (37) is smaller. With $c_*=\sqrt{2\pi}$ the modulus estimate in (28) implies
\[
               |\{m_j>\sigma,\ m_{j+2}\le c_*/2\}\cap E|=o(1)       \tag{39}
\]
uniformly for each fixed $\sigma>0$. On that set either the modulus approximation or the complex comparison fails by at least $1/4$.

We claim $M_{m,j}=o(1)$ uniformly on fixed disks whose centers lie within $2X^{.53}$ of the maximizing direction at scale $S$. Otherwise on a subsequence the local supremum bound and a finite covering by squares give $m_j$ bounded below by a positive constant on a set of fixed positive area in some side-four square, allowing a fixed enlargement of the region. For this argument use
\[
 n=m_j,\qquad m=m_{j+2},\qquad s_1=n^2/\max(m,c_*/8)^2 .
\]
By (39) and the uniform upper bound on $m$, for some fixed $v_0>0$, $0<b_0\le1$ this square satisfies
\[
                  |\{m\ge c_*/2,\ s_1\ge v_0\}\cap E|\ge b_0.      \tag{40}
\]
On $n>0$ the cutoff $\theta_{j+2}$ equals one on the entire interval. On $m>c_*/4$ the differentiated ratio there is
\[
 \nabla_Q s_1=\frac2{m^2}\Re\int(\theta_j^2-s_1)\bar w\nabla_Q w\,dr .
\]
The weight in parentheses is at most $C/T$ in modulus on that interval, since $s_1$ is its $\theta_j^2$ average with weight $|w|^2$ and the interval has length at most four. On $n=0$ the weak derivative vanishes almost everywhere. Thus on $m>c_*/4$,
\[
 |\nabla_Qs_1|\le\frac C{Tm}
            \|\nabla_Q w\|_{L^2(r\ge S-(j+3)T)} .
\]
In particular its local $L^2$ norm on this set is at most $C/T$ by (30). The wall locations have not been differentiated.

Suppose (40) holds with threshold $v\in[v_0/2,v_0]$ in place of $v_0$. We show that, outside area at most one in the square,
\[
                        m\ge c_*/2,\qquad s_1\ge v-C'/T             \tag{41}
\]
with uniform $C'$. Fix $\sigma>0$ so small that $m\ge c_*/4$, $s_1\ge v_0/4$ imply $n>\sigma$. Using (28), (30), (39) and the ratio estimate, in each orientation of coordinate lines discard parameters of total length at most a fixed $\eta$ with $0<\eta<\min(1/10,b_0/4)$ so that each retained segment satisfies
\[
 \int|\partial_l m|^2\le C_\eta,\qquad
 \int_{\{m>c_*/4\}}|\partial_l s_1|\le C_\eta/T,\qquad
             |\{n>\sigma,\ m\le c_*/2\}\cap l|=o_\eta(1).
\]
This follows by Fubini and Markov, discarding in the last condition sections exceeding the square root of the uniform exceptional-area bound. Discard also null sets of lines so the restrictions are absolutely continuous. They agree at intersections by the continuous representatives of the radial norms at fixed geometry.

At least one retained horizontal segment has a starting point satisfying the threshold by the area bound. A first descent to $c_*/4$ in either direction would cost length at least $(c_*/4)^2/C_\eta$ between the last $c_*/2$ and this first $c_*/4$, by the first derivative bound. Up to that point the ratio is still at least $v-C_\eta/T\ge v_0/4$, making this length exceptional, a contradiction. Except for length $o_\eta(1)$ this horizontal therefore has $m\ge c_*/2$ and provides starting points for retained verticals. Repeat the argument on those verticals. The area missed is at most $4\eta+o_\eta(1)$, and the ratio loses at most $2C_\eta/T$. This proves (41).

An adjacent square with center at distance at most one has overlap at least nine. It therefore satisfies (40) at the decreased threshold. Move the center in the positive first coordinate in this chart a total scaled distance $X^{.585}/\sqrt X$. This takes $O(X^{.085})=o(T)$ steps. The threshold stays at least $v_0/2$, the index $j$ stays fixed and all squares remain inside the patch of radius $8X^{.59}$. In the chart at unit sphere scale with first tangent axis $e_1$ the derivative of $P(\omega)$ in that coordinate is $1/2+o(1)$ uniformly on the chain, including if it passes through the pole. The initial offset in physical units at $S$ costs $O(X^{.53})$ and the fixed square diameter $O(\sqrt X)$. Thus on the whole final square
\[
                       S(P(\omega)-p_0)\ge c X^{.585} .
\]
At any $r\ge S-(j+3)T$ the gain $P(r\omega)-P_*$ is at least $c' X^{.585}+c'(r-S)_+$ since $(j+3)T=O(X^{.58})$ and $P(\omega)\ge1/2$. Apply (22) and sum as in (27). The scaled slab norm is $\mathcal E$, contradicting (40) on the final square. This proves the uniform $o(1)$ assertion also for varying indices up to any fixed multiple of $J$.

#### 9.2. Final contraction

By (28) the result gives $m_{j+2},|P_{j+2}|=o(1)$ uniformly on slightly smaller disks. In (29) take $g=\zeta m_j e^{-i\Phi}$ with nonnegative cutoff one on the unit test disk. The negative real part of the pairing is at least $\tfrac12\int\zeta m_j$ by (37). Since $m_j$ is bounded, this controls $M_{1,j}^2$ up to a fixed factor. The $H^1_Q$ norm of this test is at most $C X^{.10}(M_++\mathcal E)$. Hence
\[
                         M_{1,j}^2\le C X^{-.01} M_+^2+\mathcal E.
\]
The same $J$-step iteration as in (38) gives $\mathcal E$ for $M_{1,1}$ on the patch of physical radius $X^{.525}$ since all enlargements cost $O(X^{.51})$. This now holds in both regimes.

The ball in (25) centered at $(S-10D_0)\xi$ has radius $C_3 H$, so with fixed margins fits inside this last patch and the first slab $r\ge S-T$. Conversion to physical volume costs only a fixed power of $X$ since $dx=X(r/S)^2dr\,dQ$ and $r/S=1+o(1)$ on the ball. Hence (2) with a smooth cutoff supported on a fixed enlargement gives $\mathcal E$ pressure variation there, contradicting (25). This finishes the contradiction to a failure of (20).

### 10. The localized necessary condition

Let $A_{\rm phys},B_{\rm phys}$ be distinct legal materials as in §1, with smooth positive radial graphs about a common center. Let $W_{\rm phys}$ be the maximum absolute radial difference, $V=k^3\min(|A_{\rm phys}|,|B_{\rm phys}|)$, and $W=kW_{\rm phys}$. If the complete complex far fields coincide for the one prescribed incident plane, then $W>\pi$. For all sufficiently large $R=(1-\pi^2/W^2)^{-1}$ there is an eligible pair in §6 with $X=R$. At **every** maximizing point $x_*$ of that definition and for a numerical $c>0$, there are a label $D'\in\{A,B\}$ and a point $x\in G_{D'}$ (normalized coordinates) with
\[
              \log |U_{D'}(x)|>
                        c R^{.01}\log R+(|x-x_*|/R^2)^{.15}.
                                                                    \tag{42}
\]
In particular, writing $D$ for physical labels in the next display,
\[
 \log V\ \ge\ c' R^{.01}\log R,\qquad
 \log\!\left(\max_D\sup_y
             k^3\int_{B_{1/k}(y)\cap G_D}|U_D|^2\,dx\right)
                        \ge c'R^{.01}\log R .                       \tag{43}
\]
The point in (42) is within $C R^2(\log(2+V))^{20/3}$ of the selected point in the scaled lengths.

**Proof.** The strict inequality follows from §3. Along any sequence of matched pairs with $R\to\infty$, (11) first holds at $X=\sqrt R$ since $\mathcal V_*\ge cR$. By (12), $\mathcal V\le C N$. We have $M\le2N$ by §4. The submean inequality gives $\sup |w|\le C\sqrt{N}$, since $e^t w(x)$ is harmonic in the lifted rooms and its squared modulus is subharmonic after zero extension, by the zero traces and bounded derivatives at fixed geometry. Also by Hölder and the interval length,
\[
 \int_{\rm occupied}r^{-1}dx
 \le 4\int b_*\,d\omega
 \le C\mathcal V^{1/3}\left(\int(1-\omega_3)^{-1/2}d\omega\right)^{2/3}
 \le C\mathcal V^{1/3}.
\]
Equation (2) with a cutoff one on all the support, followed by Cauchy–Schwarz against $r|w|^2dx$, gives $\|\beta\|_{\rm TV}\le C N^{2/3}$. Equations (1) and (3) give $\sup|F^s|\le C(\sqrt N+N^{2/3})$. Thus both total fields are bounded by $C(1+N)$ everywhere in their own exteriors.

At $X=\sqrt R$, (20) now forces $N\ge\exp(c R^{.005}\log R)$ eventually, so (11) holds also with $X=R$. Use (12) and (20) again at that scale on the very same pair and experiment. This proves (42) with uniform constants by contradiction along sequences. Indeed a failure with coefficient tending to zero at some maximizing point would give exactly the simultaneous bounds contradicted in §§6–9. The selection in §6 works for a fixed sufficiently small numerical $c_0$, which can be chosen for both passes. The bounds $N\le C\mathcal V\le C|O|\le C(1+V)$ follow from (12) and $b_*\le a+4,b+4$ with the cubic volume formula. These give the volume and distance conclusions. Finally the submean bound on $e^tU_{D'}$ using the squared modulus extended by zero at its own wall bounds the pointwise modulus squared by $C$ times the unit-ball integral. Scaling back proves (43). $\square$

This is a necessary condition for pairs with radial graphs. It includes half-turn pairs, any number of crossing seams and strict nesting. The argument does not rule out arbitrarily large local responses or settle the full uniqueness question.


Use AGENTS.md to verify the above proof for the statement.