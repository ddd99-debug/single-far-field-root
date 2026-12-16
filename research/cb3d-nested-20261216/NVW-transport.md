# N-VW. Transport of the shrinking-target vertical winding by two coercive currents

Research note. This transports an entire class of nonlinear N58 tests to complete finite-radius columns and keeps the fluxes when a genuine wall cuts a column. It does not establish a contradiction between those fluxes. The comparisons below are for the prescribed coefficient-one pure plane.

## The column observable

Use the signed axial coordinate $z$ with $p=e^{ikz}$ and the radius $\rho\ge0$. Fix a single actual field $u$ and let $S=u-p$ in its own exterior. Put $R=(\rho^2+z^2)^{1/2}$, $\sigma=\rho/R=\sin\theta$, $\gamma=z/R=\cos\theta$. Work in the meridian with Euclidean area $d\rho\,dz$, retaining the radial term in
\[
 S_{\rho\rho}+\rho^{-1} S_\rho+S_{zz}+k^2 S=0.
\]
Use a smooth nonnegative radial target density $a(\xi)=a_0(|\xi|)$ on the complex plane of oscillator values, compactly supported and vanishing to at least second order at zero. Define for real $h,v$
\[
 L_a(h,v)= k\int_0^v(v-s)a_0(\sqrt{s^2+k^2h^2})\,ds
        - k^3\int_0^h t\,a_0(k|t|)\,dt,\qquad
 \mathcal L_a(Z,V)=\left\langle L_a(\Re(e^{-i\alpha}Z),\Re(e^{-i\alpha}V))\right\rangle_\alpha ,
\]
where the average uses normalized measure on the circle. Set $Z=\rho S$ and $V=\rho S_z$. In particular $\mathcal L_a$ is invariant under a simultaneous phase and has gradient $O((|Z|+|V|)^3)$ on each bounded set.

For $\rho>\max_{\bar D}\rho$ let the angularly averaged normalized winding of the **complete column** be
\[
 W_a(\rho)=\frac1\rho\left\langle
        \int_{\mathbb C}\operatorname{wind}\big(\rho(b-c_0),\xi\big)
                                       a(\xi)\,d^2\xi\right\rangle_\alpha ,
\]
with $f=\Re(e^{-i\alpha}u)$, $b=e^{-ikz}(f_z+ik f)$ and $c_0=ik e^{-i\alpha}$ as in N55. The column is traversed in increasing $z$, with both endpoints tending to zero after the subtraction. Equivalently truncate at finite heights, close by segments to zero and take the limit. Then exactly
\[
                         W_a(\rho)=\int_\mathbb R \mathcal L_a(Z,V)\,\frac{dz}{\rho}.      \tag{1}
\]
To prove this put $h=\rho\Re(e^{-i\alpha}S)$ so $\rho(b-c_0)=e^{-ikz}(h_z+ik h)$. The density $L_a$ has $(L_a)_{vv}=k a_0(\sqrt{v^2+k^2 h^2})$ and
\[
 (L_a)_h-v(L_a)_{hv}+k^2h(L_a)_{vv}=0.
\]
For the latter identity differentiate the left side in $v$, use radial symmetry of $a$, and check at $v=0$. The variation of the integral of $L_a(h,h_z)$ in a compactly supported variation $\delta h$ is therefore $-\int k a(e^{-ikz}(h_z+ikh))(h_{zz}+k^2 h)\delta h\,dz$. This is precisely the area variation of the winding observable: the varying curve $l=e^{-ikz}(h_z+ikh)$ has $l_z=e^{-ikz}(h_{zz}+k^2 h)$ and the variation integrand is $a(l)\Im(\overline{\delta l}l_z)$. This calculation can use the smooth area primitive with line integral $\int P(l)\Im(\bar l\,dl)$ of N58, where $P(l)=\int_0^1 v a(vl)\,dv$. Integrate the variations along the scaling from zero to $h$. The argument is first valid for compactly supported $h$. At fixed $\rho$ the actual function and its first two $z$ derivatives are $O(1/|z|)$ at the ends, so truncation with smooth cutoffs tends to both integrals by absolute tail estimates. This proves (1).

## A nonlinear radial current and its pure-power bound

Define a real meridian vector field
\[
             J_a=\frac{(\rho,z)}{\rho^2}\mathcal L_a(Z,V).
\]
Its first component is the column density in (1). The divergence is
\[
             \operatorname{div} J_a=\frac R{\rho^2}\partial_R\mathcal L_a(Z,V).   \tag{2}
\]
In the next estimates constants may depend on the actual field, the target and $k$. At the pure end the compact-layer expansion has
\[
 S=e^{ikR}R^{-1}b(\theta,1/R),
 \qquad b(\theta,0)=a_+(\theta),
\]
with smooth profile and the corresponding angular and radial symbol estimates. Here $b(\theta,1/R)$ denotes the far profile only, not the oscillator curve above. This follows by expanding the distance kernel on the compact physical surface. Thus $|Z|+|V|\le C\sigma$ and along rays
\[
 |(\partial_R-ik)(Z,V)|\le C\sigma/R^2 \qquad(R\ge1\text{ sufficiently large}).
\]
For $V$ use $\partial_z=\gamma\partial_R-\sigma R^{-1}\partial_\theta$. Simultaneous phase invariance removes $ik(Z,V)$ in (2). Leaving two factors of $|Z|+|V|$ unestimated in the cubic gradient bound gives
\[
 |\operatorname{div}J_a|
 \le C\frac{\sigma^2}{R}(|S|^2+|S_z|^2).                     \tag{3}
\]
This gain concerns a genuinely outgoing end, not merely the plane asymptotic of the total field. On any bounded part of the closed fluid smoothness gives instead
$|\operatorname{div}J_a|\le C\rho^2(|S|^2+|S_z|^2)$,
by direct differentiation of $\rho(S,S_z)$ in (2). The stated bounded-region estimate includes the axis and the origin by limits. In particular $J_a$ has zero axial flux there.

## Two explicit controls including the axis terms

Put
\[
 A=1+\tfrac12\sqrt{1+\rho^2}+\tfrac12\rho^2\operatorname{arsinh}(1/\rho),
 \qquad B=A'/2,\qquad C=-\frac1{4\sqrt{1+\rho^2}} .
\]
Define the vector $J_{\rm cyl}$ in $(\rho,z)$ coordinates by
\[
 \begin{split}
 J_{{\rm cyl},\rho}
     &=\tfrac A2(|S_z|^2-|S_\rho|^2-k^2|S|^2)-B\Re(\bar S S_\rho)+C|S|^2,\\
 J_{{\rm cyl},z}
     &=-A\Re(\overline{S_z}S_\rho)-B\Re(\bar S S_z).
 \end{split}
\]
Then
\[
 \operatorname{div}J_{\rm cyl}
   =(A/\rho-A')|S_\rho|^2+C'|S|^2
   \ \ge\ |S_\rho|^2/\rho+
      \frac{\rho |S|^2}{4(1+\rho^2)^{3/2}}.                 \tag{4}
\]
Indeed $A'=\rho\operatorname{arsinh}(1/\rho)$ and $C=(A''-A'/\rho)/4$. The weighted equation cancels all other terms on differentiation. The lower bound uses $\rho^2\operatorname{arsinh}(1/\rho)\le\rho<\sqrt{1+\rho^2}$. At a free axis segment the actual value of $J_{{\rm cyl},\rho}$ is
$\tfrac34(|S_z|^2-k^2|S|^2)-|S|^2/4$, since $S_\rho=O(\rho)$. In general it cannot be dropped.

A second control uses the outgoing derivative. Let $Y=RS$, $H=Y_R-ikY$, $q(R)=R/(1+R)$ and
\[
 P=\tfrac12(|H|^2-|Y_\theta|^2/R^2),\qquad
 J_M=\frac{\sigma q(R)}R P\,e_R
       +\frac{\sigma q(R)}{R^2}\Re(\bar H Y_\theta)\,e_\theta ,
\]
where $e_R=(\sigma,\gamma)$ and $e_\theta=(\gamma,-\sigma)$. Directly from
$Y_{RR}+k^2Y+R^{-2}\sigma^{-1}\partial_\theta(\sigma Y_\theta)=0$ one obtains
\[
 \operatorname{div}J_M=
 \frac{\sigma}{R}
   \left[\frac{q'}{2}|H|^2+
     \left(\frac qR-\frac{q'}2\right)\frac{|Y_\theta|^2}{R^2}\right]\ge0 .       \tag{5}
\]
For example the derivative of $P$ is
$-R^{-2}\sigma^{-1}\partial_\theta(\sigma\Re(\bar H Y_\theta))+R^{-3}|Y_\theta|^2$.
This current vanishes on the free axis away from the origin and remains bounded at the origin, so an excision there has no limiting flux.

Use a second copy $J_M^{[1]}$ of (5) with the polar focus shifted to the point $z=1/k$ on the same axis, and with the very same scattered field $S$. Write
\[
 J_*=J_{\rm cyl}+J_M+J_M^{[1]},\qquad D_*=\operatorname{div}J_* .
\]
Then there is a finite constant $C_a$ such that
\[
                         |\operatorname{div}J_a|\le C_a D_*               \tag{6}
\]
on the whole actual fluid. For $R\ge1$, (5) controls
\[
 c\,\frac{\sigma}{R}\left(
   |H/R|^2+R |S_\theta/R|^2
 \right).
\]
When $\rho\ge1$, (4) controls $|S_\rho|^2/\rho$. Also
$\sigma S_R=S_\rho-\gamma S_\theta/R$. If $\rho\ge1$ this gives
\[
 \frac{\sigma^2}R |S_R|^2
 \le\frac{2}{R}\big(|S_\rho|^2+|S_\theta/R|^2\big)
 \le C D_* .
\]
Here the angular coefficient $\sigma$ dominates $1/R$ since $\rho\ge1$. Since $H/R=S_R+(1/R-ik)S$, both $\sigma^2|S|^2/R$ and $\sigma^2 |S_z|^2/R$ are controlled. When $\rho<1$, the mass term of (4) controls $\sigma^2 |S|^2/R$ and (5) then controls the two derivative terms at the required weight by the same formula for $H/R$. This proves (6) for large $R$ by (3). For bounded $R$, at least one of the two foci has distance bounded below by $1/(2k)$. Its version of (5) controls a positive multiple of $\rho(|H|^2+|S_\theta|^2)$ in the associated coordinates, and (4) controls $\rho |S|^2$. They therefore control $\rho(|S|^2+|S_\rho|^2+|S_z|^2)$ as required. This proves (6).

## Monotonicity and the real wall terms

Take any $0<\epsilon<1/(2+2C_a)$ and define $J_\pm=J_*\pm\epsilon J_a$. Their divergences are at least $D_*/2$. Their integrals on each nonempty meridian open set of fluid are strictly positive by (4) and unique continuation, since $S=-p$ on the sound-soft wall. Write
\[
 C_*(\rho)=\int_{\mathbb R}(J_*)_\rho(\rho,z)\,dz
\]
on complete columns. Integrating over a band of such columns, (1) gives that
$C_*(\rho)\pm\epsilon W_a(\rho)$ are both strictly increasing. At either vertical cap all fluxes tend uniformly to zero on bounded radial intervals by the compact-layer expansion. For the limits at infinite radius set $t=z/\rho$, $\sigma=(1+t^2)^{-1/2}$, $\gamma=t\sigma$. Then
\[
 \begin{split}
 C_*(\infty)&=-k^2\int_{\mathbb R}\sigma^4|a_+(\theta)|^2\,dt<0,\\
 W_a(\infty)&=\int_{\mathbb R}\mathcal L_a(\sigma a_+,ik\gamma\sigma a_+)\,dt .
 \end{split}                                                   \tag{7}
\]
Indeed on each ray $S_\rho=ik\sigma S+O(R^{-2})$ and $S_z=ik\gamma S+O(R^{-2})$. Since $A=\rho+O(1)$, $B,C$ are bounded for large radii, the first limit follows from the leading cylindrical flux. Each centered Morawetz flux is $O(R^{-3})$ by $H=O(R^{-2})$, $Y_\theta=O(1)$ in its own coordinates. For the second limit use simultaneous phase invariance. The transformed integrands for both limits are bounded respectively by constants times $\sigma^2,\sigma^4$ and the radiating far field cannot vanish identically by Rellich and $S=-p$.

For the concrete choice $a_0(r)=r^2$ with a smooth cutoff outside all arguments in the definition of $L_a$ on the actual field, one has
\[
 L_a(h,v)=kv^4/12+k^3h^2v^2/2-k^5h^4/4,\qquad
 W_a(\infty)=\frac{k^5}{32}\int_{\mathbb R}\sigma^4(\gamma^4+2\gamma^2-3)|a_+|^4\,dt<0 .
\]
Boundedness of $\rho(|S|+|S_z|)$ allows such a cutoff. For all the stated targets,
\[
 \epsilon |W_a(\infty)-W_a(\rho)|\le C_*(\infty)-C_*(\rho).
\]
More generally the total variation of $W_a$ on $[\rho,\infty)$ obeys the same bound after multiplication by $\epsilon$, by summing the two-sided estimates over finite partitions.

Now suppose there is a genuine nested matching pair with the original hypotheses. The inner field is axial by invariance and scattering uniqueness. In the entire exterior of $B$ the true fields agree by Rellich, strict nesting and connectedness. Thus the rotation generator annihilates $u_B$. On its wall the generator is tangent wherever $q_B\ne0$, a dense set since vanishing on a patch would give zero Cauchy data and violate unique continuation. Tangency extends everywhere, so its flow preserves the complete wall and the bounded material. Work in the full exterior of $A$ using $S=u_A-p$. On the exterior of $B$ it equals $u_B-p$. For either obstacle $D$ write $\Gamma_D$ for its physical wall in the open meridian and $\nu_D$ for the normal pointing out of the material in $(\rho,z)$ coordinates. Define
\[
 \mathfrak F_D(J)=\int_{\Gamma_D} J\cdot\nu_D\,d\ell+
             \int_{\{z:(0,z)\notin\bar D\}} J_\rho(0,z)\,dz .
\]
Every quantity is evaluated on the actual fluid trace. For $J_\pm$, its wall values follow from
\[
 S=-p,\qquad S_\rho=\nu_{D,\rho}q_D,\qquad S_z=\nu_{D,z}q_D-ikp ,
\]
where $q_D=\partial_{\nu_D}u_D$ is the full complex pressure. Its free-axis radial flux is exactly the one displayed after (4), up to the irrelevant foci of measure zero. Apply the divergence theorem to the meridian exterior of each obstacle and to the meridian shell. The axis normal in either fluid is $(-1,0)$. Thus
\[
 \boxed{\quad\mathfrak F_A(J_\pm)<\mathfrak F_B(J_\pm)<
                    C_*(\infty)\pm\epsilon W_a(\infty)\quad}     \tag{8}
\]
for both choices of sign, with the same $\epsilon$. The first difference is precisely the integral of $\operatorname{div}J_\pm$ over the meridian shell. Axis segments lying in $B$ and outside $A$ enter that difference with negative sign. These calculations can first excise small circles at the foci and a strip at the free axis. The smooth wall traces, bounded currents and the axial limits above justify the excision limits. To exhaust the exterior, send the cap heights to infinity first and then the radius. No graph condition or wall incidence condition is used.

## Why this transport distinguishes the actual mixed test

For the stated quartic choice the explicit average is
\[
 \mathcal L_a(Z,V)=\frac{k}{32}|V|^4
  +\frac{k^3}{16}(|Z|^2|V|^2+2(\Re\bar ZV)^2)-\frac{3k^5}{32}|Z|^4 .
\]
Subtract the original unit plane in the axial R998 mixed experiment. At each fixed angle the remainder has profile $S=(P_++P_-)/R+O(R^{-2})$, $P_\pm=e^{\pm ikR}a_\pm(\theta)$ with differentiated remainders from the compact layer and smooth Herglotz density. There is a nonpolar open set with both amplitudes nonzero. Indeed the nonzero smooth added density is supported in a forward belt disjoint from its negative, so on its opposite belt the incoming amplitude is nonzero somewhere while the outbound one is the analytic scattered far field alone. The latter is nonzero in R998. For the argument here what is needed is just an overlapping angle. Choose the cutoff also to include these amplitudes and the actual mixed field.

Set $M=|P_+|^2+|P_-|^2$, $C_0=2\Re(P_+\bar P_-)$ and $D_0=2\Im(P_+\bar P_-)$. The leading value of $32\mathcal L_a/(k^5\sigma^4)$ is
\[
 \gamma^4(M-C_0)^2+
 2\gamma^2((M+C_0)(M-C_0)+2D_0^2)-3(M+C_0)^2 .
\]
The first harmonic has nonzero coefficient $-(2\gamma^4+6)M$ multiplying $C_0$. Thus (2) has an oscillating leading term of order $R^{-1}$ with both signs along this ray, since that term is proportional to the derivative of a nonconstant periodic function. At the same time (4),(5) give $D_*=O(R^{-3})$ there, using $A/\rho-A'=O(\rho^{-1})$, $H=O(1)$ and $Y_\theta=O(1)$ for either focus. Neither sign with any fixed nonzero $\epsilon$ can give the global pointwise monotonicity in this mixed experiment.

The two pure comparisons (8) constrain nonlinear winding, but the positive background differences in (8) are nonzero shell and exterior integrals. The control obtained in (6) is solution dependent. It leaves the nonlinear differences free within a strictly positive budget and does not imply an incompatibility with shell Cauchy data. In particular the negative sign of (7) supplies no reverse sign on the inner flux.

## Extension NVW-2. All smooth radial targets, including the central area test

One can remove $a(0)=0$ by enlarging the positive comparison using only a finite number of actual derivatives of $S$. No incident field is varied. The comparator need not be chosen uniformly over obstacles.

First improve (4) near the axis. Choose a smooth nonnegative cutoff $\chi$ on $[0,\infty)$ equal to 1 near zero and zero for $\rho\ge 1$. Replace $C,A$ by
\[
 C_\delta=C+\delta\rho\chi(\rho),\qquad
 A_\delta=A+\int_0^\rho t\left(-4\delta\int_t^\infty \chi(s)\,ds\right)dt,
 \qquad B_\delta=A_\delta'/2 .
\]
The perturbations ensure $(A_\delta''-A_\delta'/\rho)/4=C_\delta$. For small fixed $\delta>0$,
\[
 A_\delta/\rho-A_\delta'\ge 1/(2\rho),\qquad C_\delta'\ge c/(1+\rho)^2 .
\]
Indeed the difference in $A-\rho A'$ is uniformly $O(\delta)$, and $C'$ is strictly positive away from zero, while the perturbation of its derivative is $\delta$ near zero. The original axis flux and the leading end calculation of the cylindrical comparison remain unchanged.

Use the rotation operator $T=\Delta_{\mathbb S^2}$ at fixed radius about the origin. It is the sum of the squares of the three infinitesimal rotations in the physical space and hence commutes with the Helmholtz operator. Form a finite collection $\mathcal V$ of actual fields of the form
\[
             T^j\partial_z^\ell S .
\]
Include $S,S_z,S_{zz}$. All remain axial, smooth to the complete wall, and outgoing with smooth far expansions. The leading far amplitudes are $T^j((ik\gamma)^\ell a_+)$. Choose enough fields that the sum of squared moduli of these far amplitudes has a positive minimum on the sphere. Here is the proof. The axisymmetric far amplitude is real analytic as a function of $\gamma\in[-1,1]$, including at each pole by the invariant convergent power series in the two tangent coordinates. It is nonzero as a function. At an interior zero $\gamma_0$ of order $m$, apply $T^{m/2}$ if $m$ is even. If $m$ is odd, first multiply by $\gamma-\gamma_0$ and then apply $T^{(m+1)/2}$. The results are nonzero there by $T=\partial_\gamma((1-\gamma^2)\partial_\gamma)$. The multiplier is a linear combination of $\ell=0,1$ far multipliers. At an endpoint zero of order $m$, $T$ reduces positive order $n$ by one with leading factor $\mp 2n^2$ in powers of $\gamma-\gamma_0$, so $T^m$ suffices. Compactness finishes the choice. This step uses no continuation across a wall.

Let $\widetilde J_*$ be the sum of $J_*$, with the cylindrical change just made, for the fields in $\mathcal V$. Write $\widetilde D_*=\operatorname{div}\widetilde J_*$. The estimates proving (6) and the strengthened mass coefficient give at the pure far end
\[
 \widetilde D_*\ \ge\ c\left(\frac{\sigma^2}{R}+\frac{1}{(1+\rho)^2}\right)
               \sum_{v\in\mathcal V}|v|^2
       \ \ge\ c'\frac{\sigma^2+1/R}{R^3} .                   \tag{9}
\]
On bounded regions the modified cylindrical terms for $S,S_z,S_{zz}$ alone bound a positive multiple of
\[
 |S|^2+|S_z|^2+|S_{zz}|^2+|S_\rho|^2+|S_{z\rho}|^2 .
\]

For a general smooth compactly supported radial $a$, subtract its central value times a smooth radial cutoff equal to 1 on all relevant arguments, possible by the boundedness used above. The remainder need not be nonnegative, which is immaterial in the linear estimates (1)–(6). For the subtracted unit density the exact current is
\[
 J_0=\frac{k}{4}(\rho,z)(|S_z|^2-k^2|S|^2).
\]
The original winding formula (1) also holds with this density, by the identical variation and the integrable quadratic tails. On bounded regions $|\operatorname{div} J_0|\le C\widetilde D_*$ by the preceding derivative controls. At the pure end use $S=e^{ikR}b/R$ and
\[
 S_z=\frac{e^{ikR}}R\left(ik\gamma b-\frac{\gamma b+\sigma b_\theta}{R}+\gamma b_R\right).
\]
In $R^2(|S_z|^2-k^2|S|^2)$ the leading term is $-k^2\sigma^2|b|^2$. The cross term between $ik\gamma b$ and $-\gamma b/R$ vanishes. Because $b_\theta=O(\sigma)$, the rest is $O(\sigma^2/R+R^{-2})$ with its radial derivative $O(\sigma^2/R^2+R^{-3})$ by the differentiated compact-layer expansion. Therefore
\[
 |\operatorname{div}J_0|=\frac{k}{4R}\left|\partial_R\big(R^2(|S_z|^2-k^2|S|^2)\big)\right|
       \le C(\sigma^2+1/R)/R^3 .
\]
This proves the required domination by (9), including the polar directions by limits.

Consequently the two signs, total variation estimate and genuine shell comparison (8) hold for **every** smooth compactly supported radial target using this single enlarged comparator and a target-dependent $\epsilon$. Its limit at infinity is the sum of the corresponding cylindrical limits (7), and its free-axis value is the corresponding sum of axial fluxes. On a wall the required finite-order derivatives of $S$ are determined by $S=-p$, its full first derivative displayed above, and repeated normal differentiation of the Helmholtz equation in boundary normal coordinates. The coefficient of the second normal derivative is one, giving the recursion with all lower normal orders and their tangential derivatives retained. In particular these are true physical traces. The quartic R998 obstruction persists for this finite sum since any such derivative still has bounded two-way far profiles.

One may also multiply $J_a$ by any smooth bounded function of $\theta$ without differentiating that factor in the divergence, because $J_a$ is radial. This transports localized column **densities** with the same estimate after adjusting the constant. In contrast to (1) they need not equal the winding of a truncated curve without endpoint or weight corrections. The comparison currents continue to control the absolute changes, and no sign for the pure winding difference alone follows.

### Integrability of the limiting winding

For clarity, (1) can also use winding defined pointwise for the truly compactified column off its image. For a finite tail piece of a smooth curve $l$ closed by radial segments to zero, the parametrization $(t,z)\mapsto t l(z)$, $0\le t\le1$, fills it with multiplicities. The degree bound by the unsigned number of preimages and the area formula yield
\[
 \int_{\mathbb C}|\operatorname{wind}_{\rm piece}(\xi)|\,d^2\xi
 \le\tfrac12\int |l(z)| |l_z(z)|\,dz .
\]
Equivalently this follows first for a polygon by summing the unsigned areas of its triangles with vertex zero, then by fine polygon approximation and Fatou. At fixed $\rho$, both factors are $O(1/|z|)$ at infinity. Thus the truncated windings form an $L^1$ Cauchy family, uniformly in the projected phase. Off the image and zero they converge pointwise since the omitted tails shrink to zero. The image is null as a countable union of compact smooth arcs and a point. This establishes the integral convention also for the central area test.
