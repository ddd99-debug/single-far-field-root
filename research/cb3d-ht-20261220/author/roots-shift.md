# Does one prescribed plane determine every legal three-dimensional Dirichlet obstacle?

## Repeated physical displacements on rough angular windows

The contact hypothesis in [roots-grazing.md](roots-grazing.md) leaves open an outer envelope with persistent corrugation. Here is a different condition. The top and bottom radial heights, **sorted independently of their labels**, almost repeat after a fixed physical displacement on an incoming angular window. They can have arbitrary oscillation between repeats, and neither has to be near a constant. We derive the needed phase relation on the actual bounded obstacles. We do not impose a periodic radiation problem on a limiting unbounded sheet.

## 1. A restriction on genuine matching walls

Use the original single-plane Dirichlet problem and the units, smooth radial pairs $A,B$, transversality and bounded shell (J1) of [roots-grazing.md](roots-grazing.md). In particular $R$ is a large outer radius, $d=e_3$, and the only incident wave is $e^{id\cdot X}$ of coefficient one. The physical total solves Helmholtz on the whole own exterior with outgoing correction. The two compact smooth walls, materials and own exteriors are connected and the common exterior is connected by radial paths. The half-turn test takes $B=T_0 A$ but this is not needed for the exclusion itself.

Write $c=\min(a,b)$ and $o=\max(a,b)$ for the two sorted radii. Let $P$ be a fixed nonempty open angular window in $d\cdot\omega<0$. Fix a unit vector $e$ and a number $\tau>0$. Let $S_R$ denote rotation about $e$ by $\tau/R$ radians. Assume on $P$
\[
 \sup_{\omega\in P}
 \big(|o(S_R\omega)-o(\omega)|+
                 |c(S_R\omega)-c(\omega)|\big)=o(1),\qquad
                         o-c\le D+o(1),                            \tag{U1}
\]
where $D>0$ is fixed. Define $\alpha(\omega)=d\cdot(e\times\omega)$. Suppose that at some $\omega_0\in P$ with $e\times\omega_0\ne0$,
\[
       \frac{\pi^2}{D^2}
       +\left(\frac{\operatorname{dist}(\tau\alpha(\omega_0),2\pi\mathbb Z)}
                               {\tau\,|e\times\omega_0|}\right)^2>1 .
                                                                    \tag{U2}
\]
**Claim.** Such a sequence cannot have equal full complex far fields at every stage. In particular in a given sequence satisfying the hypotheses, equality eventually fails. One can have a different order of the two labels at the displaced points. No placement of the seams inside a repeat cell is assumed. The $o(1)$ errors are in actual height only, with no derivative bound.

For instance choose $e$ perpendicular to $\omega_0$ so that $e\times\omega_0$ is the unit tangential direction of the incident plane there, and take $0<\tau\le\pi$. Then (U2) is exactly
\[
                           D\,|d\cdot\omega_0|<\pi .
\]
It can test an arbitrary fixed depth at sufficiently oblique incidence. At larger periods the distance in (U2) matters. An incoming oscillation which folds to zero frequency in the sampled shift cannot pay any additional angular energy in the proof below.

The argument has three parts. We prove a local stability estimate using only the radial order of the own zero-extensions. Next we deduce an actual one-step translation law on the chambers under (U1). Finally we use its complete angular spectrum, with the physical lower bound on the mass which has to reach $P$.

## 2. A local stability argument at fixed physical thickness

Here and below the angular gradient and Laplacian act on the unit sphere. Work in the radial interval $r-R\in(-H-4,5)$ or on a slightly larger fixed interval as needed. Define
\[
          D_r v=(v_r,r^{-1}\nabla v),\qquad
          \mathcal L v=v_{rr}+(1+r^{-2}\Delta)v .
\]
The pair of functions to be compared is denoted by $v_1,v_2$, with all zeros extended into the corresponding solids. The following properties suffice.

* For $i=1,2$, $v_i$ has zero trace on a Lipschitz positive radial graph $r=a_i(\omega)$ in (J1), vanishes below it, and satisfies $\mathcal L v_i=f_i$ above it in the weak sense, with $\|f_i\|_{L^2(dr\,d\omega)}=o(1)$. The norms of $v_i$ and $D_r v_i$ in that same space are bounded. They have a common angular support inside the region where $|a_1-a_2|\le\delta_R\to0$. We may take $\delta_R>0$.
* Write $v=v_1-v_2$. At $r=S=R+2$ assume
\[
          \|v_r(S)-\mathcal T_S v(S)\|_2=o(1),\qquad
               \|v(S)\|_{2,R}+\|v_r(S)\|_{1,R}\le C,              \tag{U3}
\]
where $\mathcal T_S$ and the scaled angular norms are (J7) and §2 there. In a fixed neighborhood of this sphere assume also bounded $L^2(dr\,d\omega)$ norms of
\[
                       v_{rr},\quad R^{-1}\nabla v_r,\quad
                                      R^{-2}\Delta v .
\]
These regularity conditions will only be used inside a completely free annulus.

Then
\[
            \int_{R-H-1}^S(\|D_r v\|_2^2+\|v\|_2^2)\,dr=o(1).
                                                                    \tag{U4}
\]
We prove it in some detail since using an ordinary smooth shape derivative here would impose a uniform chart requirement on the graphs.

### 2.1. A one-sided difference estimate

Put $\mathcal S_h v(r,\omega)=v(r-h,\omega)$ for $0<h<1/4$. On each individual domain $\mathcal S_h v_i$ has zero trace on its own wall. For a fixed smooth cutoff $\eta(r-R)$ compactly supported in the stated interval, equal to one on $[-H-2,3]$, test the $i$-th equation by $\eta^2(v_i-\mathcal S_h v_i)$. The mass norm of the difference on the support is $O(h)$ by the radial derivative bound. Taking real parts therefore gives
\[
                \Re\int\eta^2 D_r v_i\cdot
                     \overline{D_r(v_i-\mathcal S_h v_i)}=O(h).
\]
All integrals here are in $dr\,d\omega$ unless otherwise indicated. The term with the derivative of the cutoff uses only the undifferentiated difference. By polarization the real integrand is half the sum of the squared difference and the difference of the two squared norms. Changing the integration variable in the translated norm costs $O(h)$ by differentiating the fixed cutoff and the radial factor $r^{-2}$, using the existing energy bound. Thus
\[
     \|D_r(v_i-\mathcal S_h v_i)\|_{L^2(-H-2<r-R<3)}
                                         \le C\sqrt h .              \tag{U5}
\]
The same holds for $v$. In particular on a slightly smaller interval,
\[
           \|(v-\mathcal S_h v)/h-v_r\|_{L^2}
                         \le C\sqrt h,                              \tag{U6}
\]
by integrating the derivative translations. No estimate of an angular derivative of $a_i$ enters.

For $h\ge\delta_R$ the test $\mathcal S_h v$ vanishes on **both** graphs. For example at any point $r=a_1(\omega)$ in the support one has $r-h\le a_2(\omega)$. The same argument applies to zero extensions across the whole solid. This is the sole use of closeness of the graphs in the stability proof.

### 2.2. Two consequences of testing on both domains

Put $K=\|v_r\|_2^2$, $T=r^{-2}\|\nabla v\|_2^2$, $M=\|v\|_2^2$ as functions of $r$, and $E=K+M-T$. For a fixed smooth compactly supported real $\eta(r-R)$ in $(-H-1,5/2)$ test the difference equation by $\eta\mathcal S_{\delta_R}v$. By (U5) we may replace the shifted field by $v$ in the resulting form at cost $o(1)$. In particular
\[
       \int\eta(K+T-M)\,dr+
                  \Re\int \eta' v_r\bar v=o(1).                    \tag{U7}
\]
We may also test up to $S$ without a cutoff there, obtaining the **complex** identity
\[
        \int_{R-H-1}^S(K+T-M)\,dr
                    =\langle v_r(S),v(S)\rangle+o(1),              \tag{U8}
\]
where the second entry is conjugated. The boundary shift can be dropped since the trace difference in mass at $S$ is $O(\sqrt{\delta_R})$ by radial integration, and (U3) bounds $v_r(S)$. All contributions below the two walls vanish for their own tests. There is no common fluid assumption between them in (U7)–(U8).

For the second consequence take $\eta\ge0$ as in (U7) and keep $h>0$ fixed, small. Eventually $h\ge\delta_R$. Subtract the identity given by the admissible test $\eta\mathcal S_h v$ from (U7). Its real part is
\[
 \Re\int \eta\big(D_r v\cdot\overline{D_r(v-\mathcal S_h v)}
                        -v\overline{(v-\mathcal S_h v)}\big)
      +\Re\int\eta' v_r\overline{(v-\mathcal S_h v)}=o_R(1).
\]
Polarize the first term and drop only the **nonnegative** squared gradient difference. The negative squared mass difference costs $O(h^2)$. Changing the translated variable in the remaining two squared norms gives
\[
 -\tfrac h2\int\eta'(K+T-M)\,dr+h\int\eta' K\,dr
                 \le C_\eta(h^{3/2}+h^2+h/R)+o_R(1).
\]
Indeed $\eta(r-R)-\eta(r+h-R)=-h\eta'(r-R)+O(h^2)$, the translated metric costs $O(h/R)$, and the last term with $\eta'$ uses (U6). This supplies one-sided monotonicity even though $v$ itself has no prescribed trace on a single common boundary.

Take subsequential weak limits of the bounded radial measures for $K,T,M$ in the coordinate $r-R$ on compact intervals. For the corresponding signed measure $E_\infty$, first send $R\to\infty$ with $h$ fixed, then $h$ to zero after division by $h$. We obtain
\[
                \int\eta'\,d E_\infty\le0\qquad(\eta\ge0).
\]
Thus $E_\infty$ is a nondecreasing function in the distributional sense, with no singular measure part. For example its distribution derivative is a positive measure, whose primitive differs from $E_\infty$ by a constant. It starts at zero in the inner solid region, so it is nonnegative.

### 2.3. The outgoing end forces zero limiting stress

By (U8) and (U3)
\[
    \Im\langle\mathcal T_S v(S),v(S)\rangle=o(1),\qquad
                  \int_{R-H-1}^S(K+T-M)\,dr\le o(1).              \tag{U9}
\]
The inequality uses $\Re\mathcal T_{S,\ell}\le0$. At the free end
\[
    E(S)=\sum_{\ell,m}\big(|\mathcal T_{S,\ell}|^2+
                       1-\ell(\ell+1)/S^2\big)|v_{\ell m}(S)|^2+o(1).
\]
The expression in parentheses on bounded scaled frequencies converges uniformly to $|\tau_*(\lambda)|^2+1-\lambda$, where $\lambda=\ell(\ell+1)/S^2$ and $\tau_*(\lambda)$ is the function $\tau$ of §2.1 in the grazing calculation. This limit is $2(1-\lambda)$ for $\lambda\le1$ and zero for $\lambda\ge1$. It lies between zero and $2\Im\tau_*(\lambda)$. The tails of both quadratic expressions are uniformly small at large scaled cutoff by the order-two bound in (U3) and $|\mathcal T_{S,\ell}|\le C(1+\ell/S)$. The imaginary multipliers are nonnegative. Thus (U9) gives $E(S)\to0$.

The same limit holds uniformly in a smaller free neighborhood of $S$. Indeed differentiating the stress there gives $2r^{-3}\|\nabla v\|_2^2+2\Re\langle v_r,f_1-f_2\rangle$ with integral of absolute value $o(1)$. Consequently $E_\infty=0$ up through $r-R=2$. We may pass to integrals of $E$ including both endpoints in (U9) since the inner endpoint has a solid margin and the upper endpoint has this uniform neighborhood estimate. Adding the two relations gives $\int_{R-H-1}^S K\,dr\to0$. Radial integration gives the same for $M$, then (U9) for $T$. This proves (U4) along every subsequence. We have used no lower bound for an inverse on generic nearby rough domains.

## 3. Applying stability to the two sorted surfaces

Assume now $F_A=F_B$. The actual fields agree in the common exterior by Rellich uniqueness, connectedness and continuation. Let $O=A\cup B$, $C=A\cap B$, with radii $o,c$. These are auxiliary Lipschitz radial bodies. Write $Z$ for the common field extended by zero into $O$ and $Y$ for the field on the union of the two own exteriors obtained by using the own solutions where defined. It is single-valued on the overlap. It solves Helmholtz locally at every point of $G_C$, since at least one of the two solutions is defined on a neighborhood there. The trace is zero on the smaller face from that own solution, almost everywhere on $\partial C$. For its zero extension one has
\[
                       Y=U_A+U_B-Z .
\]
The fields $Y,Z$ are thus the actual totals with the one prescribed plane for the two auxiliary bodies. The Lipschitz traces and zero extensions follow directly from the piecewise values and the vanishing on both faces. There is no additional source on the seam, as in §6.2 of the grazing calculation. The chamber field
\[
                        w=Y-Z
\]
vanishes outside the closed difference chambers and has zero trace on their full boundary. It is Helmholtz in each of them. In (J6) the same shell bounds hold for $Y,Z$ normalized by $r/R$: $Z$ is the restriction of an own solution to the exterior of $O$, with zero extension, and the displayed formula gives the bounds for $Y$. Using the sorted walls is what permits the order of the two labels to change between successive cells.

Take a smooth cutoff $\chi$ compactly supported in $P$ and put $g(\omega)=e^{i\tau\alpha(\omega)}$. For either $U=Y$ or $Z$, set $u=(r/R)U(r\omega)$ and use
\[
            v_1=\chi(\omega)u(r,S_R\omega),\qquad
            v_2=\chi(\omega)g(\omega)u(r,\omega).
\]
The two radial heights differ by $o(1)$ on the support by (U1). These functions have the required energy and source bounds. Indeed rotations are isometries and the product sources are $O(1/R)$ in mass by the product rule and (J6). All the regularity bounds near $S$ in (U3) and the following lines hold by interior estimates on a fixed-width free annulus. To see uniformity in these scaled norms, cover the annulus by physical balls of fixed small radius with bounded overlap. Standard interior estimates on the balls bound derivatives to any fixed order on a smaller annulus by the original mass on the slightly larger one. Its physical squared mass is $O(R^2)$ by (J6). Conversion to $dr\,d\omega$ removes that factor, and $R^{-1}$ times an angular derivative has bounded coefficients in physical derivatives. The interval trace estimate in $r$ now gives the bounds at $S$. Products by the fixed smooth factors preserve the estimates.

For the outgoing part the impedance error at $S$ is a commutator of $\mathcal T_S$ with $\chi$ or $\chi g$ applied to the outgoing trace. It tends to zero in order minus one by the polynomial approximation proof of (J9) and the rotational invariance of $\mathcal T_S$. It is bounded in order one by the free annulus estimates and the order-one multiplier bound. Interpolation gives convergence in mass. For the incident part
\[
        S\, d\cdot(S_R\omega-\omega)
                            =\tau\alpha(\omega)+O(R^{-1})
\]
with the same estimate for any fixed number of unit-sphere derivatives of the error. The two localized incident traces therefore differ by $O(R^{-1})$ in order one in the scaled norm. The inward or outward radial derivative difference is of the same order in mass by $d\cdot S_R\omega-d\cdot\omega=O(R^{-1})$. These observations give all of (U3). No periodic continuation or auxiliary incident plane has been added.

Apply (U4) and subtract the results for $Y,Z$. Define
\[
                W(r,\omega)=(r/R)\chi(\omega)w(r\omega).
\]
Since $\chi(S_R\omega)-\chi(\omega)=O(R^{-1})$, we obtain the actual one-step comparison
\[
        \|W(r,S_R\omega)-e^{i\tau\alpha(\omega)}W(r,\omega)\|
                                          _{L^2(dr\,d\omega)}=o(1). \tag{U10}
\]
Here the chamber support already lies in the fixed shell. The normalizations are in the physical frequency-one units. The error in (U10) comes from the cutoffs and the moving graphs, without a prescribed rate of smooth convergence.

## 4. The chamber mass cannot disappear

For clarity we give the needed incoming lower bound directly on the chosen window. It is also a consequence of (166), (168)–(169) of [coverage.md](coverage.md). On any fixed smaller nonempty open patch $P_0$ compactly contained in $P$, choose a nonnegative smooth nonzero $\zeta$ supported in $P_0$ and let $\mu_z=(\Delta+1)Z$ in physical space. With $S=R+2$,
\[
       S^{-2}\int e^{-id\cdot X}\zeta(\widehat X)\,d\mu_z(X)
                          =2i\int\omega_3\zeta(\omega)\,d\omega+o(1).
                                                                    \tag{U11}
\]
Indeed apply the bilinear Green identity through the sphere of radius $S$, with the test cut off near the origin inside the solid. In the intervening shell $(\Delta+1)$ applied to the test is $O(1/R)$, the mass norm of $Z$ is $O(R)$ there and the volume is $O(R^2)$, giving $o(1)$ after the stated scaling. The boundary pairing is
\[
                \int\zeta e^{-i S\omega_3}
                              (\partial_r Z+i\omega_3 Z)(S\omega)\,d\omega .
\]
The plane contributes the specified term. On the outgoing part $\partial_r=\mathcal T_S-1/S$ at this sphere. The operator is symmetric for the bilinear integral by its spherical multipliers. Applied to the test $\zeta e^{-i S\omega_3}$, $\mathcal T_S$ gives $i|\omega_3|$ times that test up to an error tending to zero in order minus one, by the same product argument as in §2.2 of the grazing calculation, with the opposite sign of the phase. The outgoing trace has bounded order-one norm there. Since $|\omega_3|+\omega_3=0$ on the support, the outgoing term tends to zero, proving (U11).

On the outer faces the variation of the source of $w$ equals that of $\mu_z$ by the gluing relation. Use (J23) with a smooth angular cutoff supported in $P_0$, equal to one on the support of $\zeta$, and a physical radial cutoff equal to one on $[R-H,R]$ with fixed margins. Its image under $\Delta+1$ is uniformly bounded there. We get $\int_{\widehat X\in P_0}|w|\,dX\ge c R^2$ by the strict sign in (U11) and hence, by Cauchy–Schwarz on the chamber shell,
\[
              \int_{\omega\in P_0}|(r/R)w(r\omega)|^2\,dr\,d\omega
                                                 \ge c_{P_0}>0.      \tag{U12}
\]
No single eigenfunction or particular chamber is selected in that estimate.

## 5. The complete angular spectrum

Take $\chi$ to be one on a nonempty patch inside a sufficiently small neighborhood of $\omega_0$ with compact closure in $P$. Then $\|W\|_{L^2(dr\,d\omega)}$ is bounded away from zero by (U12). Testing the chamber equation by $\chi^2\bar w$ on each chamber and using the physical radial factor $r/R$ gives
\[
      \int\big(|W_r|^2+r^{-2}|\nabla W|^2\big)\,dr\,d\omega
                           =\|W\|_2^2+O(R^{-2}).                    \tag{U13}
\]
The error is the squared angular cutoff gradient times $r^{-2}|r w/R|^2$, integrated, using (J6). Along each ray the support is in one interval of length at most $D+o(1)$, with both endpoint traces zero. Therefore
\[
                 \int|W_r|^2\ge(\pi^2/D^2-o(1))\|W\|_2^2 .          \tag{U14}
\]

Set
\[
     b_0=|e\times\omega_0|,\qquad
     p_0=\operatorname{dist}(\tau\alpha(\omega_0),2\pi\mathbb Z)/\tau .
\]
If $\pi^2/D^2>1$ the contradiction is immediate. Otherwise $p_0>0$. Choose $0<q<p_0$ such that $\pi^2/D^2+q^2/b_0^2>1$. In the Fourier expansion around axis $e$, an angular index $m\in\mathbb Z$ acquires the exact multiplier $\exp(i m\tau/R)$ under $S_R$. For all $|m|\le qR$ this has distance at least some $\kappa>0$ from $e^{i\tau\alpha(\omega_0)}$. By (U10),
\[
       \kappa\,\|\Pi_{|m|\le qR} W\|_2
                \le \delta\|W\|_2+o(1)
\]
if the support is chosen small enough that $|e^{i\tau\alpha}-e^{i\tau\alpha(\omega_0)}|\le\delta$ there. We may simultaneously ensure $|e\times\omega|\le b_0+\delta$ there. The entire angular derivative $(e\times\omega)\cdot\nabla$ has multiplier $im$, so
\[
        \int r^{-2}|\nabla W|^2
            \ge \left(\frac{q^2(1-\delta^2/\kappa^2)}
                                      {(b_0+\delta)^2}-o(1)\right)\|W\|_2^2 .
\]
The step uses every frequency outside the small projected band, not a finite approximation of the measured column. Choose $\delta$ sufficiently small and fix the patch before taking limits. Adding (U14) contradicts (U13) by the choice of $q$. This proves the claim.

## 6. Scope

In original units a period parameter $\tau$ corresponds to the rotation angle $\tau/(kR_{\rm phys})$ with physical arc step asymptotic to $(\tau/k)|e\times\omega|$. Replace $D$ in the formula by $kD_{\rm phys}$. All incident and outgoing comparisons use the same preassigned plane and the complete true fields. The real-label exchange in the angular displacement can vary from ray to ray without changing (U1). Conversely the argument gives no contradiction when the sampled phase can fold into a band with enough radial energy left for the chamber, or when no repeated displacement as in (U1) is available. In particular it does not force smoothness of arbitrary rough walls or answer unrestricted CB.
