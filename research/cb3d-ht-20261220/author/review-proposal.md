# Does the complete complex far field for one prescribed unit plane determine every legal three-dimensional Dirichlet obstacle?

## A logarithmic lower bound for the radial width of two distinct obstacles with identical data

### 1. Problem and scope

Fix $k>0$ and a real unit vector $d$. The only incident wave is $p(x)=\exp(ikd\cdot x)$ with coefficient exactly one. A legal material $D\subset\mathbb R^3$ is a nonempty bounded path-connected open set. Its entire boundary is compact, connected, embedded, one-sided and $C^\infty$. Its own exterior $G_D=\mathbb R^3\setminus\overline D$ is connected. On all of $G_D$ the physical total $U_D=p+v_D$ satisfies $(\Delta+k^2)U_D=0$ with zero trace on the entire wall. The scattered part satisfies the three-dimensional outgoing Sommerfeld condition, with
\[
 v_D(r\omega)=\frac{e^{ikr}}{4\pi r}F_D(\omega;d,k)+O(r^{-2}).
\]
The original question asks whether $F_A=F_B$ on the whole sphere implies $A=B$ for arbitrary legal materials.

Here we estimate how close two **distinct** materials with equal data can be when they have smooth positive radial functions about a common point. The estimate covers strict nesting and crossing with any number of seams. No symmetry, angle restriction, convexity, uniform graph bounds, spectral simplicity or nonresonance is assumed. The choice of incident axis relative to the graphs is arbitrary.

Translate the common point to the origin, rotate $d$ to $e_3$, multiply lengths by $k$ and remove the common constant incident phase. In fact the original point is $x_*+k^{-1}P x$ where $Pe_3=d$ and $P\in SO(3)$. After division by $e^{ikd\cdot x_*}$ the incident field becomes $e^{iz}$, $z=x_3$. The far fields undergo the same rotation and multiplication by the common nonzero factor $k e^{ik(P\omega-d)\cdot x_*}$. In these normalized units let
\[
 a,b\text{ be the radii},\qquad
 a_*=\min(a,b),\quad b_*=\max(a,b),\quad W=\max_{S^2}(b_*-a_*),
 \qquad O=A\cup B .
\]
All volumes below are normalized unless marked physical. We prove that equality implies $W>\pi$ and, as $W\downarrow\pi$, forces the logarithm of the smaller volume to be at least a fixed positive power of $(W-\pi)^{-1}$. The theorem at the end gives explicit powers.

The argument uses both real projections of the true field to find a large angular slice. An outgoing multiplier at that scale supplies a lower bound for weighted volume. A radial pressure estimate then places mass near the backward direction. We maximize a weighted radius over angular sets of low Dirichlet energy, with the weight centered at a slightly displaced direction. On the resulting patch a local integral comparison with the actual incoming wave forces the upper pressure to be small. The displacement is important for this step even for graphs with no crossing. A second test of the actual plane contradicts the small pressure.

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
This follows by smooth extension of the own-side function in the chart, differentiation on the open set and passage to the limit. If $h$ vanishes to at least second order and $U$ starts at order $m<\infty$, the right side vanishes through order $m-1$, including when $m=1$. The first nonzero homogeneous polynomial of $U$ in physical coordinates is harmonic. It vanishes on the tangent plane and its derivative in the transverse radial direction vanishes there as well. The harmonic equation recursively forces all its coefficients to vanish, a contradiction. The same argument uses $U_B$ for the other sign. An open region of equality would have a boundary point approached from the mismatch and with $\nabla_\omega h=0$, unless the graphs agreed everywhere. We conclude that any zeros of $a-b$ are regular. Thus either there is strict nesting or the seams are compact smooth transverse curves.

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

### 6. Choosing a direction by angular energy

Assume for contradiction that along a sequence satisfying (11),
\[
                              N\le \exp(X^{.01}).                   \tag{19}
\]
All decimal powers are exact rationals. Put $J=\lfloor X^{.01}\rfloor$. Write $\mathcal E$ for an error bounded by $C\exp(-cJ\log X)$ with fixed positive constants, uniform in the indicated regions. The symbol may denote different errors at different occurrences. This convention absorbs any fixed powers of $X,N$ and a fixed number of positive powers of such errors. No factor depending on the maximum radius will be needed. The iterations below sum errors geometrically.

First (2)–(4), (12) give
\[
        \|w\|_{H^1(dx)}+\|\beta\|_{\rm TV}+\sup|F^s|
                                    \le\exp(C X^{.01}).             \tag{20}
\]
Indeed $M\le2N$ by §4, and $\int|\nabla w|^2dx=M$ by the zero traces. By the interval length and Hölder,
\[
 \int_{\rm occupied}r^{-1}dx
 \le 4\int b_*\,d\omega
 \le C\left(\int(1-\omega_3)b_*^3\,d\omega\right)^{1/3}
       \left(\int(1-\omega_3)^{-1/2}\,d\omega\right)^{2/3}
 \le C\mathcal V^{1/3}.
\]
Testing (2) with one on the compact support gives variation at most $C\sqrt N\mathcal V^{1/6}$. Use (3) for the singular part of (1) and variation for the rest.

Let $u_-(\omega)=|\omega+e_3|$. Choose a direction $\omega_\dagger$ and define
\[
 |\omega_\dagger+e_3|=3X^{-.40},\qquad v_\dagger(\omega)=|\omega-\omega_\dagger|.
\]
At radius $s'\ge c_1X$ restrict centers to $v_\dagger(\theta)\le1$, where $c_1>0$ will be a small numerical constant. Call the pair eligible if the set
\[
         \{\omega:b_*(\omega)\ge s',\ s'|\omega-\theta|\le X^{.44}\}
\]
supports a nonzero $H^1(S^2)$ function zero almost everywhere off the set, with Rayleigh quotient at most $X^{-.74}$ in the metric at $s'$. For a test $f$ this quotient is $\|\nabla_\omega f\|_2^2/((s')^2\|f\|_2^2)$. An eligible pair satisfies
\[
                           s'\le C\mathcal V/X^{.74}\le C N .       \tag{21}
\]
In fact (6) gives a support area at least $cX^{.74}/(s')^2$. The cap restriction gives $1-\omega_3\ge c$ there, and $O$ contains the radial segments up through $s'$ up to endpoints.

There is an eligible pair with $s'\ge10c_1X$ and $u_-(\theta)\le C/\sqrt X$. Localize to the region in (12) with a smooth angular cutoff equal to one there and supported on a slightly larger cap, of angular gradient $O(\sqrt X)$. Use dyadic radial cutoffs on $s'\le r\le4s'$ with $s'\ge cX/4$ and a cover by angular disks of physical radius $X^{.44}$ at scale $s'$, with cutoff derivatives $O(X^{-.44})$ in the scaled metric. Bounded overlap and sums of squares bounded below on the target region follow by using a maximal separated net and fixed rescaled profiles. For each product cutoff take the $L^2(dr)$ norm of the cutoff field $\sqrt r\,u$ as a function of angle. The sum of their squared norms in $d\omega$ is at least $cN$. The sum of squared gradient norms with each gradient divided by its own $s'$ is at most $CN(X^{-.88}+X^{-1})$ by (14) and the derivative inequality for a norm. Each test vanishes off its indicated superlevel since on contributing rays $b_*\ge r$. Selection proves the assertion for small $c_1$.

Choose an eligible pair $(S,\omega_0)$ maximizing
\[
                         s'\exp(-X^{.05} v_\dagger(\theta)).
\]
The set is compact at fixed geometry by weak $H^1$ and strong $L^2$ compactness of normalized tests, since the equality levels were included. The shift costs only $o(1)$ in the initial exponent. Comparing with the previous pair and using (19), (21) gives
\[
        S\ge5c_1 X,\quad S\le CN,\qquad
        v_\dagger(\omega_0)+u_-(\omega_0)\le C X^{-.04}.             \tag{22}
\]
Set
\[
 \mathcal L(x)=\log(r/S)-X^{.05}\big(v_\dagger(\omega)-v_\dagger(\omega_0)\big).
\]

**Negligible region.** On the set
\[
      r\ge S/2,\qquad v_\dagger(\omega)\le3/4,\qquad
                      r\mathcal L(x)\ge X^{.46}                    \tag{23}
\]
the integral of $r(|w|^2+|\nabla w|^2)\,dx$ and the variation of $\beta$ are $\mathcal E$, including any fixed physical enlargement.

At each such point use nested balls of radii from $X^{.415}$ down to any prescribed fixed radius in $J$ steps. At each radial slice of radius $s'$ the support of a cutoff room field is in the eligibility disk with center $\omega$, since $s'|\omega'-\omega|\le2X^{.415}$. Also $\log(s'/r)\ge-C X^{.415}/r$. Thus the pair at $s'$ would beat the maximizer if eligible. On every nonempty slice the angular term in (13) is at least $X^{-.74}$ times the squared slice norm. Use a smooth cutoff supported in one ball, one on the next smaller and with derivative bounded by $C J X^{-.415}$. The radial term is nonnegative on each interval, so the squared physical $L^2$ mass contracts in each step by at most
\[
                  C X^{.74}(X^{-1}+J^2 X^{-.83})\le C X^{-.07}.
\]
Use a unit-separated net of centers in (23). Initial enlarged balls have overlap at most $C X^{3\cdot .415}$ and $r$ is comparable to the center radius on each. After $J$ contractions multiply by that radius and sum. The initial weighted integral is $N$ and (19) absorbs the overlap. To include the gradient, test the Dirichlet equation with a squared unit cutoff times $\bar w$ in a slightly larger final ball, obtaining the usual bound of gradient mass by room mass there. This proves the asserted weighted estimate. For the variation use a sum of smooth fixed-radius comparison cutoffs in (2) and the bound on $\int_{\rm occupied} r^{-1}dx$ from (20). Sums can be restricted to the compact support at fixed geometry. This proves the estimate without counting all balls out to the largest radius.

### 7. A test of the full plane

#### 7.1. A small ball inside the material up to negligible volume

Cover the maximizing disk by squares of physical side $X^{.28}$ in a uniformly comparable conformal chart at scale $S$, with bounded overlap and allowing a fixed enlargement. The eligible function has positive mass on some square and quotient there at most $C X^{-.74}$. On rescaling this square to unit size and normalizing its $L^2$ norm to one the gradient norm is at most $C X^{.28-.37}=C X^{-.09}$. The mean has modulus at least $1/2$ by Poincaré. A mean-zero $f$ on the unit square satisfies $\|f\|_p\le C\sqrt p\,\|\nabla f\|_2$ for $p\ge2$. Indeed average differences along all segments from a point in the square. At fractional parameter $t$ the change of variables costs $t^{-2}$, segment length is at most two and $t\ge|x-y|/2$. Thus $|f|$ is bounded by the convolution of $|\nabla f|$ with $C/|x|$ cut off at distance two. Young's inequality at kernel exponent $2p/(p+2)$ gives the result by approximation. Apply it to the mean deviation with $p=X^{.04}$. The zero fraction is at most $(C X^{-.07})^{X^{.04}}$, hence $\mathcal E$. This bounds in particular the fraction where $b_*<S$.

The square is within $2X^{.44}$ of the maximizing direction at scale $S$. Take $x_0$ on its central ray at radius $S-X^{.33}$. Use a normalized nonnegative product bump $\psi$ supported in a cube of sufficiently small side $cX^{.28}$ centered at $x_0$. Its rescaled profile has derivatives bounded by $C^{l+1}(l!)^2$ in each unit direction. Such profiles are obtained from products of $\exp(-1/(1-t^2))$ on $|t|<1$, extended by zero. Cauchy's estimate on disks of radius a small constant times endpoint distance $h$ gives $C^{l+1}l! h^{-l}e^{-c/h}$, and maximizing over $h$ gives the stated bound. By angular projection the cube lies in $O$ up to a fraction $\mathcal E$, since its radii lie below $S$ and its angular shadow stays within the selected square. Thus (20) and $F^s=-p$ there give
\[
                       \int\psi(x)e^{-iz}F^s(x)\,dx=-1+\mathcal E.   \tag{24}
\]

#### 7.2. Oscillatory estimates

We give the integration count for all uses below. In a coordinate scaled to an interval of bounded length, suppose the reciprocal $q_0$ of a real phase derivative has bounds $|q_0^{(l)}|\le D^{-1}C^{l+1}l!$ and a compactly supported amplitude has $|f^{(l)}|\le A C^{l+1}(l!)^2$. For $\mathcal T f=(q_0 f)'$ one has
\[
 |(\mathcal T^n f)^{(l)}|
         \le A C_0 D^{-n} C_1^n C_2^l ((n+l)!)^2 .                 \tag{25}
\]
Take $C_2\ge2C$, $C_0\ge C$, $C_1\ge2CC_2$. In Leibniz' rule for derivative $l+1$ the factor
$\binom{l+1}{j}j!((n+l+1-j)!/(n+l+1)!)^2$ is at most one. Sum the geometric series in $C/C_2$ to prove the induction. Thus $J$ integrations by parts cost at most $C A(C_1 J^2/D)^J$. Whenever $D\ge c X^{.05}$ this gives $\mathcal E$ for any allowed prefactor $\exp(C'X^{.01})$. Analytic derivative bounds on a phase derivative relative to its own nonzero size imply the reciprocal bounds by inversion on a smaller disk, using the Taylor series. The pointwise argument also works on the support of each smooth cutoff in a partition.

The profile bounds persist under composition with an analytic scaled distance with uniform Taylor radii and bounds. Indeed the coefficients of the inner increment are at most $C^n$ in order $n\ge1$. The outer Taylor coefficients of order $j$ are bounded by $C^{j+1}j!$. Summing over the $\binom{n-1}{j-1}$ ordered splittings in the degree-$n$ jet and multiplying by $n!$ gives $C'^{\,n+1}(n!)^2$. Finite products obey the same bounds by Leibniz' rule.

#### 7.3. Which pressures can enter (24)?

Insert the physical layer potential (1). Up to an error $\mathcal E$ in (24), only sources $x'=r'\omega'$ with
\[
                |r'-S|\le 3 X^{.52},\qquad
                S|\omega'-\omega_0|\le X^{.50}                     \tag{26}
\]
can contribute. Indeed let $d_0=|x'-x_0|$, $n=(x'-x_0)/d_0$. For $d_0\le X^{.44}$ the claim is immediate. Otherwise if
\[
                 |n+e_3|\ge X^{-.16}+C X^{.28}/d_0
\]
with sufficiently large fixed $C$, differentiate $|x-x'|-z$ along its gradient direction at the center. On the rescaled cube the derivative has magnitude at least $c X^{.28}|n+e_3|\ge cX^{.12}$ and analytic bounds relative to this scale by the distance formula and the displayed inequality. In detail the gradient changes by at most $C'X^{.28}/d_0$ on a fixed complex enlargement of the rescaled cube, using the branch of the square root positive on real distances. The distance amplitude has the same analytic bounds times $C/d_0$. Use (25) on slices, then (20).

If the condition fails and $d_0\le X^{.52}$, the angular displacement at scale $S$ is bounded by $C(X^{.44}+X^{.28}+d_0(u_-(\omega_0)+X^{-.16}))\le C X^{.48}$ by (22). The radial displacement also satisfies (26). If instead $d_0>X^{.52}$, then $r'\ge S+c d_0$ and $v_\dagger(\omega')\le3/4$ for large $X$. Replace $n$ by the shifted unit direction $\omega_\dagger$. The direction of $x_0+d_0\omega_\dagger$ can only be closer to $\omega_\dagger$ than that of $x_0$, as follows by differentiating its normalized scalar product. Restoring $n$ moves the direction by at most $C|n-\omega_\dagger|d_0/r'$. Thus
\[
 v_\dagger(\omega')-v_\dagger(\omega_0)
 \le C X^{.44}/S+
       C(X^{-.16}+X^{.28}/d_0+3X^{-.40})d_0/r' .
\]
After multiplication by $X^{.05}$ the right side is $o(d_0/r')$ since $X^{.49}(S^{-1}+d_0^{-1})=o(1)$. Also $\log(r'/S)\ge c'd_0/r'$. Hence (23) removes these sources. This proves (26), including the effect of displacing the maximizing direction.

### 8. Comparing the outgoing kernel to the actual radial modes

In the angular patch $S|\omega-\omega_0|\le 10X^{.54}$ use the scaled metric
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
Throughout this patch $u_-(\omega)$ is at least $X^{-.40}/2$ in the first case and at most $2X^{-.40}$ in the second, since $S\ge cX$. In both cases $H_0=o(S)$ and $JT=o(H_0)$. We have
\[
             r'-S\ge X^{.595}\quad\Longrightarrow\quad
              x'=r'\omega'\text{ satisfies (23)}
              \quad\text{for }\omega'\text{ in the patch}.         \tag{27}
\]
Indeed the log penalty is at most $10X^{.59}/S$ and $\log(r'/S)\ge(r'-S)/r'$, with $X^{.59}(S^{-1}+(r'-S)^{-1})=o(1)$. The threshold is $o(H_0)$.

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
Use (13) with a product cutoff supported on a fixed larger disk and a slab starting at $S-(j+C)T$. Take the cutoff equal to one on all active intervals, allowing a margin of four below $S-jT$. Angular cutoff gradients in physical length cost $C/\sqrt X$ and radial ones $C/T$. On $r\asymp S$ use $|u|^2dr\,d\omega=X(r/S)^2|w|^2dr\,dQ$. The higher part $r>2S$ contributes $\mathcal E$ by (23), (27). In particular $\int|\nabla_Qw|^2dr\,dQ=\int|\nabla_\omega w|^2dr\,d\omega\le\int|\nabla w|^2dx$ on such a set. Thus the right side of (13) is $\le C M_+^2+\mathcal E$. Its left angular term is the squared scaled angular gradient integral of the cutoff field $w$. The radial deficit is nonnegative interval by interval. Adding back the radial $\lambda_0$ term gives the first bound of (30). On a retained active interval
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
Indeed the angular Laplacian is obtained from $r^{-2}\Re(\bar u\Delta_\omega u)$, leaving a nonnegative angular energy on the left. The radial inequality is that in (13). Through $2S$ the right side is at most $C m_{j+2}^2$, bounded in $L^2_Q$ by $C M_+^2+\mathcal E$ by (6) in uniformly comparable conformal charts on fixed enlarged disks. For $r>2S$ put $B(\omega)=\int_{2S}^\infty (r/S)^2 |w|^2dr$ and let $N_h$ be the integral of $r^3|w|^2dr\,d\omega$ over these radii on the enlarged disk. By (23), (27), $N_h=\mathcal E$. Thus
\[
 \|B\|_{L^1_Q}\le (2SX)^{-1}N_h,\qquad
 \|\nabla_Q B\|_{L^1_Q}\le
 \frac{2}{S\sqrt X}N_h^{1/2}
     \left(\int_{r>2S}r|\nabla_\omega w|^2\,dr\,d\omega\right)^{1/2}.
\]
The angular energy is bounded by (14), since $u=rw$. The $W^{1,1}$ estimate used in (6) gives $\|B\|_{L^2_Q}=\mathcal E$ on a slightly smaller disk. In conformal coordinates subtract the logarithmic potential for $-\Delta$ of the right side with cutoff and metric factor on a larger disk. Its supremum is bounded by a constant times the $L^2$ norm of that right side. The submean inequality for the remaining subharmonic function now gives the supremum in (28). The radial norms have continuous representatives at fixed geometry.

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
The coefficient is analytic with bound $C/D$ there. Integration of this equality and Cauchy's estimate give analytic derivative bounds for $D_1$ and its reciprocal **relative to their own size** on this scale wherever $D_1>0$. Thus the inverse phase derivative in (25) costs just one inverse factor per integration.

For $\omega$ in the test disk discard first $|r'-S|>H_0$. Then $d_1\ge H_0/2$ throughout the averaging interval. If $|n-\omega|\le c X^{-.05}$ anywhere on it, then $r'\ge S+c'd_1$ and $|\omega'-\omega|\le Cc X^{-.05}d_1/r'$. By (22), $v_\dagger(\omega')\le3/4$. Also $X^{.05}|\omega-\omega_0|\le C X^{.59}/S$ and $X^{.59}(S^{-1}+d_1^{-1})=o(1)$. Hence for sufficiently small $c$ we get $r'\mathcal L(x')\ge c''d_1$ and (23) applies. Otherwise $T D_1\ge c T X^{-.10}\ge c X^{.47}$ throughout and (25) gives a negligible error on scale $T$. The discarded terms are $\mathcal E$ after pairing by (20), (23). These estimates are uniform in the angle of evaluation and $\int|g|\,dQ\le C$.

Also discard $r'<S-(j+6)T$ by $D_1\ge1$, $d_1\ge2T$. From now on use a source cutoff $\chi$ equal to the product of a cutoff one for $|r'-S|\le H_0$, zero outside $2H_0$, and a lower cutoff increasing from zero at $S-(j+7)T$ to one at $S-(j+6)T$. Its derivative costs $C/T$. This second cutoff keeps all increases in the radial index bounded independently of $J$.

On $|r'-S|\le2H_0$ put $v_0=S|\omega-\omega'|$, $v_c=\sqrt T X^{\zeta_0}$. There is a nonnegative radial majorant with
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

For $v_c<v_0\le10H_0$ the transverse component gives $D_1\ge c v_0^2/d_1^2$ since the angular separation is $o(1)$ and $r'\sim S$. Use a dyadic partition $d_1\asymp D$ from $c v_0$ to $CH_0$ formed by differences of dilations of a cumulative bump as in §7.1. The scale is $B=\min(D,T)$, and the pieces have length at most $CB$ since $|r-r'|\le d_1$ and the averaging interval has length $T$. There are at most two connected distance pieces per scale. The scaled prefactor is $CB/(TD)\le C/T$, and the nonstationarity parameter in (25) is at least
\[
                 c B v_0^2/D^2\ \ge\ c' v_0^2/(T X^{2\zeta_0}).
\]
Use the derivative and composition bounds of §7.2. Integrate against each smooth cutoff before estimating its support, so no endpoint terms occur at the artificial distance divisions. Four integrations and summation in $D$ give $C T^{-1}(1+\log X)(v_c/v_0)^8$. Past $v_c X^{.025}$ use $J$ integrations since the parameter is at least $c X^{.05}$. Finally for $v_0>10H_0$, $D_1\ge1+(r-r')/d_1$ is bounded below by a positive constant because $d_1\ge(1-o(1))v_0$. Apply (25) on scale $T$. Integration of the retained bounds proves (31). The two support exponents are $.470$ and $.340$, below $1/2$.

#### 8.3. Spherical pairing

The remaining term of $\int g A_j\,dQ$ by (1) is
\[
 -\frac1X\int\chi(r')\frac{S^2}{r'^2}\mathcal K g(\omega',r')\,d\beta(x'),
 \qquad
 \mathcal K g=r'^2\int_{S^2}K_j(\omega,r'\omega')g(\omega)\,d\omega .
\]
For a constant the change of variables from polar angle to distance has area differential $2\pi d_1\,dd_1/(rr')$. Thus
\[
 \begin{split}
 \mathcal K1
 &=\int\eta_j(r)e^{ir}\frac{r'}{2ir}
                  (e^{i(r+r')}-e^{i|r-r'|})\,dr\\
 &=\frac i2 e^{ir'}\int_{r<r'}\eta_j(r)\,dr+O(H_0/S+T^{-1}).
 \end{split}
\]
The other pieces have phase derivative two and the bound includes the endpoint at $r=r'$. On the upper graph where $g\ne0$ the cumulative integral equals one since $b_*\ge S-(j+1)T$.

For the difference $\mathcal K g-g(\omega')\mathcal K1$ the majorant from (31) is
\[
 B_g(\omega')=C S^2\int k_0(S|\omega-\omega'|)\,
                       |g(\omega)-g(\omega')|\,d\omega
\]
up to $\mathcal E(1+|g(\omega')|)$ using $r'\sim S$ and (19)–(22). This function is supported within one additional scaled unit of the test disk and satisfies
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
Use $dx/X=(r'/S)^2dr'\,dQ$ and the physical angular derivative factor $O(X^{-1/2})$. Both $w$ and its gradient vanish almost everywhere outside the occupied intervals. Apply Cauchy–Schwarz first in their length at most four, then in angle with (30). The lower cutoff ensures a fixed enlargement of indices. This argument incurs no factor growing with the radial thickness of the cutoff. Apply (33) to $D=B_g$ and $D=|g|$. The uniform error uses (20). Replacing $S^2/r'^2$ by one in the constant term costs $O(H_0/S)$ times the bound for $|g|$. All pressure factors involving $g(\omega')$ are confined to the cutoff band.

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

### 9. Repeated comparison and the displaced direction

Where $m_j>0$ the averaging interval is inside $O$. There the exact plane gives
\[
 A_j=-\int\eta_j(r)e^{ir(1+\omega_3)}\,dr
   =\begin{cases}
     \mathcal E&{\rm oblique},\\
     -e^{i\Phi}+O(X^{-.22})&{\rm axial},\qquad \Phi=S(1+\omega_3).
    \end{cases}                                                     \tag{37}
\]
In the first row $T(1+\omega_3)=T u_-^2/2\ge cX^{.06}$ and (25) applies. In the second, $(j+4)T u_-^2\le C X^{.01+.57-.80}$ and $|\nabla_Q\Phi|\le C X^{.10}$.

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

Here are the iteration details. A fixed enlargement of a unit disk is covered by a fixed number of unit disks with centers at uniformly bounded scaled distance. Use the supremum of their squared norms, increasing the radial index by a fixed constant using monotonicity of the slab mass. After $J$ iterations the total increase in physical angular distance is $O(J\sqrt X)=O(X^{.51})$ at scale $S$, and the index increase is at most $CJ$. The initial estimate (29) is available up to any fixed multiple of $J$, so the iteration may start at any required fixed multiple by allowing a larger one in the comparison. The terminal squared norm is bounded by $\exp(CX^{.01})$ by (20) since the lowest radius is above $S/2$. Its multiplier is at most $(CX^{-.01})^J$. The additive errors sum geometrically. No successive roots of errors are taken. Thus on disks with centers within $8X^{.54}$ of the maximizing direction in physical angular distance, $M_{m,j}=\mathcal E$ in the oblique case and $M_{m,j}\le C_m$ in the axial case. By (28) this also holds for $m_j,|P_j|$ in supremum norm.

#### 9.1. Propagation in the axial case

Use conformal planar coordinates for the scaled angular metric centered at $\omega_\dagger$, obtained by stereographic projection rescaled to unit metric factor at the center. That factor tends uniformly to one on the patch and up to the center by (22). Use ordinary planar area on fixed squares. For a side-four square $E$ and $0<\sigma\le1$ take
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

An adjacent square with center at distance at most one has overlap at least nine. It therefore satisfies (40) at the decreased threshold. Move the center along the line toward $\omega_\dagger$ a total scaled distance $X^{.535}/\sqrt X$. This takes $O(X^{.035})=o(T)$ steps. The threshold remains at least $v_0/2$, the index $j$ stays fixed and all squares remain inside the earlier patch. The chosen shift ensures that the center of projection is farther away than this motion. Indeed $v_\dagger(\omega_0)\ge 2X^{-.40}$ by the axial assumption, so the distance at scale $S$ is at least $c X^{.60}$. Along the radial line the derivative of chord distance to the center, in units of the metric at the pole, tends to one by the stereographic formula. The initial offset $O(X^{.53}/S)$ and square size $O(\sqrt X/S)$ are smaller than the motion. Thus on the whole final square
\[
                v_\dagger(\omega_0)-v_\dagger(\omega)
                                             \ge c X^{.535}/S .
\]
At any $r\ge S-(j+3)T$ the gain in $r\mathcal L$ is at least $c X^{.585}$, whereas $r\log(r/S)\ge-C X^{.58}$ there. Consequently (23) holds throughout that slab and its scaled room norm is $\mathcal E$. This contradicts (40) at the final square. It proves the uniform $o(1)$ assertion, also for varying indices up to any fixed multiple of $J$.

#### 9.2. Final contraction

By (28) the result gives $m_{j+2},|P_{j+2}|=o(1)$ uniformly on slightly smaller disks. In (29) take $g=\zeta m_j e^{-i\Phi}$ with nonnegative cutoff one on the unit test disk. The negative real part of the pairing is at least $\tfrac12\int\zeta m_j$ by (37). Since $m_j$ is bounded, this controls $M_{1,j}^2$ up to a fixed factor. The $H^1_Q$ norm of this test is at most $C X^{.10}(M_++\mathcal E)$. Hence
\[
                         M_{1,j}^2\le C X^{-.01} M_+^2+\mathcal E.
\]
The same $J$-step iteration as in (38) gives $\mathcal E$ for $M_{1,1}$ on the patch of physical radius $X^{.525}$ since all enlargements cost $O(X^{.51})$. This now holds in both regimes.

The sources in (26) fit in this last patch and inside the first radial slab with fixed physical margins. The region is covered by polynomially many scaled disks, and $dx=X(r/S)^2dr\,dQ$ there. Thus the room $L^2(dx)$ norm there with margins is $\mathcal E$. By (2) and (3) with fixed ball cutoffs the variation and short-distance Newton potential of the retained pressure are $\mathcal E$. This last cover also needs only polynomially many fixed balls because the physical diameters in (26) grow at most polynomially in $X$. For singular integrals at a test point within distance one of a retained source, enlarge the margin by four and use (3) there. Consequently the retained contribution to (24) is $\mathcal E$. The other sources have been removed in §7.3. This contradicts (24). We have proved that (19) is impossible along any sequence satisfying (11).

### 10. Theorem

Let $A_{\rm phys},B_{\rm phys}$ be distinct legal three-dimensional Dirichlet materials as in §1, with smooth positive radial graphs about a common point. Let $W_{\rm phys}$ be the maximum absolute difference of their two radial functions. Assume their complete complex far fields at the same prescribed frequency and unit incident wave agree. Set
\[
      W=kW_{\rm phys},\qquad V=k^3\min(|A_{\rm phys}|,|B_{\rm phys}|).
\]
Then $W>\pi$. For all sufficiently small $\epsilon=1-\pi^2/W^2>0$,
\[
                         \log V\ \ge\ c\,\epsilon^{-1/100}.
\]
In particular for an absolute constant $c'>0$ one has
\[
             kW_{\rm phys}\ \ge\
                      \pi+\frac{c'}{(1+\log(1+V))^{100}} .
\]

**Proof.** The strict inequality was proved in §3. Along any sequence of equal pairs with $R=\epsilon^{-1}\to\infty$, (11) first holds with $X=R^{1/2}$ because $H^{3/2}=R^{3/8}$ and $\mathcal V_*\ge cR$. By the contradiction above necessarily $N>\exp(R^{.005})$ eventually. Now (11) holds with $X=R$, since $H^{3/2}=R^{3/4}$. The same argument gives $N>\exp(R^{.01})$ eventually and (12) gives $\mathcal V\ge cN$. These are two estimates for the very same incident wave and pair. Since $\mathcal V\le3|O|$, and $b_*\le a+4$ and $b_*\le b+4$ for small $\epsilon$, the cubic volume formula yields $|O|\le C(1+V)$. This proves the first volume bound by the sequential criterion. Use $W-\pi\ge(\pi/2)\epsilon$ and decrease the constant to cover the complementary fixed gap. $\square$

The result applies in particular to a half-turn pair of positive radial graphs, and also to strictly nested graphs with no symmetry. The comparison used the actual upper conormal in (1) and the exact single plane in (10), (24) and (37). It gives no general determination for unrestricted radial widths or volumes, or for bodies without a common radial center.
