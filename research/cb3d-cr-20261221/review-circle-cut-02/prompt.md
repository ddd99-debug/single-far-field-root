Run_id: 20261221T132321Z_69827c32a73e. Statement: In $\mathbb R^3$ let $A$ be a bounded connected material, a nonempty open set with compact connected embedded one-sided $C^\infty$ wall and connected own exterior $G_A$. Let $M(x,y,z)=(-x,y,z)$, $B=MA$ and assume that $G_A$ splits exactly into the open connected room $Q=B\setminus\bar A$ in $x<0$, the connected exterior $E$ of the envelope $\mathrm{int}\,\overline{A\cup B}$, and their open interface $\Sigma$. The other face of $Q$ is $I=\partial A\cap B$. The two faces on $E$ are $\Sigma,M\Sigma$, the two on $\partial A$ are $I,M\Sigma$. The indicated faces are smooth up to the one common circular right-angle rim. Use only $p=e^{iz}$, coefficient one, with $(\Delta+1)U=0$, full zero Dirichlet trace and Sommerfeld outgoing scattered part on each exterior, writing $Z$ for the actual exterior total on $E$. On $\Sigma$ let $q=\partial_\nu Z$ from $E$ in the direction out of $Q$, and $g=(\Re q,\Im q)$. In (1) below $v_j$ solves the Helmholtz equation in $Q$, zero on $I$, $\partial_\nu v_j+C\gamma v_j=g_j$ on $\Sigma$, where $\gamma$ is trace there and $C=R+iH$ for bounded real symmetric $L^2$ operators acting by complex linear extension with $H$ strictly positive coercive. Put $V_{ij}=\int_\Sigma g_i\gamma v_j$.


Prove the following extension and analyticity theorem M with its improved hypotheses in N and its local version. Include verification of Theorem X (the analytic algebra), the physical implications used from E,A,B,G2 and the missing-sector continuation and single-valuedness argument. Only the analytic estimates of B3,B4 and G2 are used, not any calibration or construction of separate examples. Only the first-order, second-order and other finite data explicitly assumed are available. There is no inference of the sector or simple critical point assumptions from physical smoothness alone.
## M1. What the real two-phase test forces

Use E, A and B. Let $W=\sqrt{\rho/b}\,Z$ be the physical even exterior field. Use (E7) through order five, with all the actual logarithms absent. Use the wide-sector hypothesis of G2 on the positive arm, including its power asymptotics on smaller sectors with a fixed angular strip. For the proof it also suffices to assume directly the **conclusion** of G2 for the physical field with its power asymptotics in the characteristic variables. Suppose there is a constant $\xi_0\ne0$ such that
$$
 c_1=\Re(\bar\xi_0 c)>0,\qquad c_2=\Im(\bar\xi_0 c),\qquad
 \omega=c_1 c_2'-c_2 c_1'
$$
on the real circle, and $\omega$ has at least one simple real zero. Here $c$ is the degree-two amplitude of E. The indices $1,2$ in this chapter label real phases. In particular $c_2$ **in this chapter** denotes the second real component. Primes are angular derivatives. The hypotheses hold in the wide-sector version of the calibrated construction in G and R.

**Theorem M.** The following conditions are equivalent.

1. The residual $\mathcal R$ in (B5) vanishes on a nonempty open subset of the small connected negative collar.
2. Both real phases have single-valued, bounded holomorphic characteristic data on a full punctured disk times a fixed angular strip at the vertex. These agree with the original data on their initial sector.
3. The physical $W$ is real analytic across the circular edge.
4. The positive graph $H_+$ is real analytic at the circular edge.

Condition 1 means an open set of the surface, with both its coordinates free. By real analyticity in the open negative collar it gives the entire collar. Neither the selected common sites of G nor the infinitely many complete rings of R entail this condition.

In particular **any** genuinely nonanalytic positive germ satisfying these hypotheses rules out a match for **every** choice of smooth buried completion. It is enough that the positive germ fail to be jointly analytic at one point of the edge. No lower bound on the size of a real residual at an individual site enters this criterion. Conversely, in the analytic case all the actual log conditions suffice for a common local negative wall, namely the unique continuation of that germ. They do not ensure that it closes into a global physical chamber.

Only the implication from 1 to 2 needs a substantial new argument. We prove it below. The difficulty is that the physical residual of B, even if flat to every order, can be nonzero. Also a single zero wall need not transmit both phases after a turn. We use **two** real zero walls together with a simple angular zero of $\omega$. The proof derives a transport equation for a primitive of the exact one-turn difference. Its higher angular derivatives obey a cancellation estimate in the radial integral kernel. We give that estimate and the uniqueness argument for flat solutions explicitly.

# Two common graphs continue the physical data through the missing sector

## N1. A smaller sector suffices

Use E, A, B and M. We prove the following strengthening of M using the analytic algebra in X.

**Theorem N.** The equivalence in M holds with the wide-sector hypothesis of G2 replaced by (B1) and its full power asymptotics on smaller products. Thus the positive arm need have angular half-width only **strictly larger than $\pi/2$** in $u$, with a fixed complex strip in the circular variable. The true field and its characteristic data then initially need only the corresponding half-width strictly larger than $3\pi/4$. All other assumptions of M remain. Condition 2 is the bounded single-valued extension on the entire punctured disk times a fixed angular strip. Single-valuedness without that boundedness is not asserted to suffice. In particular the first phase has positive degree-two coefficient and the angular Wronskian has a simple real zero. Under these assumptions a positive arm genuinely nonanalytic at the edge rules out every smooth matching completion.

The hypothesis on $u$ approaches the angles of the tangent disk in (NC1). We do not replace the strict inequality by that disk and do not deduce the fixed complex strip from smooth physical matching. The proof needs the two real negative arms to be common on an open collar, as would be necessary in a match. It then continues the characteristic data through a fixed number of additional sectors. This uses the two phases together. The characteristic data of an arbitrary log-free solution on a single given wall are not asserted to extend this far.

Here is a local version. Suppose $W_i,f_i$ in (M1) are initially holomorphic on independent characteristic sectors of half-width
$$
                         T_0>3\pi/4                            \tag{N1}
$$
and for the angle near $\theta_*$ where $c_1\ne0,\ \omega=0,\ \omega'\ne0$. Assume the power asymptotics of (M1)–(M2) and both common negative arms in addition to the exposed arms. Then the data admit an angular neighborhood, possibly smaller, and **full disks** in the two characteristic variables near zero. We prove this first. In the setting of the theorem, angular propagation to the whole edge then follows separately.



Suppose from now on that
$$
 h(u,\theta)=u^3/(4b^2)-\sqrt2\,u^4/(192b^3)
                 +u^5/(120b^2)+O(u^6).                      \tag{E7}
$$
The calculation in the companion sheet on the tenth order shows $T_2=T_6=0$ for *all* $c_2,c_6$. Thus $T_{10}$ is the first possible obstruction. It uses the physical $c_2,c_6$ in (E6), even if those functions vanish at some angles. If $s$ denotes geodesic distance on $\Sigma$ to the circle in a collar, and the angular variable is propagated on its normal geodesics, then the normal derivative $q$ into $E$ has expansion
$$
 q=2c_2 s+\sum_{j=2}^9 q_j(\theta)s^j+
             \frac{40}{\pi}T_{10}s^9\log s
               +O_{\rm ann}(s^{9+1/2}).                     \tag{E8}
$$
In particular $q$ belongs to $L^2$ on the compact face, smooth away from the seam. If $T_{10}\ne0$ as a function, *no* smooth buried wall forming a legal mirror pair in this geometry can give equal far fields. This test concerns every such completion of the fixed exterior. It provides no sufficiency claim at $T_{10}=0$.





Condition 2 in M and N now expressly includes bounded single-valuedness as stated in the revised M1. Prove also the following real critical angle and shrinking-width extensions Y and Z, under their separate assumptions.

# A critical angle of any finite order, including a zero of the leading field

## Y1. The stationary condition

We strengthen Theorem N for actual mirror matches. Keep the circular geometry of E with (E7). Assume (B1) and its full power asymptotics. Let $c$ be the actual complex degree-two coefficient, with no imposed phase rotation. Put
$$
                     \omega=\Im(\bar c\,c') .
$$
In all complex angular calculations the two real components and their real determinant are extended holomorphically from the real circle. No complex conjugation is applied pointwise thereafter.

**Theorem Y.** In a physical mirror match, $\omega$ cannot vanish identically. If it vanishes at **any** real angle, the positive wall is jointly real analytic at the whole edge and the two physical phases extend analytically there from the common exterior. The same holds if $c$ has any real zero. In particular a genuinely nonanalytic positive germ satisfying the sector assumptions can have a match only if $c$ is nowhere zero and its phase has strictly one-signed nonvanishing derivative, hence nonzero winding number.

This result requires no bound on the order of the angular zero, no global first-phase sign and no a priori nonvanishing of $c$ there. In the nowhere-zero case with winding zero, stationary phase is automatic by integrating the logarithmic derivative on the circle. The proof does not rule out the nonzero winding case with no stationary point. It does not deduce (B1) from the original physical problem.



# From a vanishing excess over the critical angle to a full analytic germ

## Z1. Statement

Keep the actual circular mirror geometry of E and the five coefficients (E7), writing
$$
             h_3=\frac1{4b^2},\qquad
             \beta=-h_4=\frac{\sqrt2}{192b^3}>0 .
$$
We strengthen the opening condition in N and Y. Work with a fixed angular strip $|\Im\theta|<d_0$ as in B. Assume that on the positive arm $H_+$ is holomorphic for
$$
 0<|u|<r_0,\qquad
                  |\arg u|<\pi/2+C_0 |u|^3,\qquad C_0>\beta ,
                                                                    \tag{Z1}
$$
with its complete power asymptotics there on decreasing $C_0$ and strip width by arbitrary fixed positive margins. The radius may also decrease. These bounds imply the corresponding differentiated estimates on slightly smaller sets by Cauchy estimates and subtraction to sufficiently high order. Indeed near the angular limits one can take disks of radius comparable to $|u|^4$. A fixed angular excess as in (B1) is unnecessary.

**Theorem Z.** Under (Z1) a physical match and a real zero of $\omega=\Im(\bar c c')$ imply that the positive graph is real analytic at the entire edge. The true common exterior field extends analytically through it. As in Y, if the positive germ fails to be analytic then a match requires a nowhere vanishing degree-two coefficient with strictly monotone lifted phase and nonzero winding.

This gives a test at the critical limiting half-width $\pi/2$ with an explicit cubic correction. The exponent and constant in (Z1) here suffice for continuation. We do not assert optimality. In particular (Z1) is still stronger than the tangent disk (NC1). The proof does not assume that an opening shrinking to the critical one can simply be treated as a fixed opening.

The inputs are E, T, A §§1–3, B3, M, X, N and Y. The new step is an amplification estimate for analytic domains near the two negative roots. Each step costs a fixed constant in an error norm. Starting with a polynomially small angular margin, a logarithmic number of steps suffices. This costs a power of the inverse radius, paid for by the all-order expansions of the **same** field.


Furthermore prove Theorem W and its single-circle variant (W4) under the hypotheses in W1 and W4, i.e. without assuming (Z1) or (B1) in those results. The letter W denotes the physical field in these chapters; Y is the earlier stationary-angle theorem and has no relation to a sampling construction elsewhere. Check all the dependencies used by W.
# A test using angular Fourier coefficients only on real fluid circles

## W1. Statement without a complex sector hypothesis on the wall

Consider the one-room circular mirror geometry of E with (E7). There is no hidden common fluid. Assume a physical match, so the two actual fields agree on their overlap and determine one physical field on the union of the two own exteriors. Use $W=\sqrt{\rho/b}$ times this field. In the notation $z=t+ix=r e^{i\phi}$ the local union of the fluids has
$$
         -\alpha(r,\theta)<\phi<\alpha(r,\theta),\qquad
         \mu(r)=\min_{\theta\in S^1}\alpha(r,\theta).
$$
Both arms of this union are buried walls. The sector containing $\phi=0$ is used. Smooth inversion at the two arms and (E7) give
$$
        \alpha(r,\theta)=3\pi/4+h_3 r^2-h_4 r^3+O(r^4).
$$

**Theorem W.** Suppose there is a first angularly nonconstant coefficient of the Taylor series of $\alpha(r,\theta)$ in $r$, at any finite order $p$. Suppose also that $\omega=\Im(\bar c\,c')$ has a real zero, with $c$ the physical degree-two coefficient. If for some $a,C>0$, $N\ge0$ the actual field has
$$
 \left|\frac{1}{2\pi}\int_0^{2\pi}
          W(r,\phi,\theta)e^{-in\theta}\,d\theta\right|
       \le C r^{-N} e^{-a |n|}
   \qquad(0<r<r_0,\ |\phi|<\mu(r),\ n\in\mathbb Z),              \tag{W1}
$$
then the wall is jointly real analytic at the entire seam, and the field admits analytic continuation there.

Only complete **real** circles in the glued fluid enter (W1). In particular neither a positive-arm sector wider than (NC1) nor an analytic continuation through either buried wall is a hypothesis. There is no derivative bound in (W1). The fixed exponential rate and at most power loss in the radius are assumptions, and are not established here for arbitrary smooth matches. The proof combines the physical interval where the true fluid extends deeper than the last complete circle with propagation of angular analytic estimates, then applies the growing-margin argument of Z.

Equivalently, in this class a genuine failure of analyticity at the seam requires failure of (W1) for **every** $a,N$ if a match exists. The conditions on the first varying coefficient can be checked in the original graph since the map from the wall graph to the polar argument uses inversion of $r=|u|(1+(H/u)^2)^{1/2}$ and $\arctan(H/u)$. A first varying coefficient of $H$ in degree $j$ gives such a coefficient in degree $j-1$ with a nonzero multiplier. In particular the present theorem leaves open the case of angular variation flat to every order.


# The last complete circle and the angular condition of W

Use the assumptions of Theorem W except for (W1). It suffices in that theorem to have numbers $a>0,C>0,N\ge0$ with
$$
  \left|[e^{in\theta}]\,W(r,\mu(r),\theta)\right|
                         \le C r^{-N} e^{-a|n|}                 \tag{W4}
$$
on the **single family at the upper angular limit**. Here the coefficient is the Fourier coefficient with integration against $e^{-in\theta}$ and factor $1/(2\pi)$. Values at contacts with the physical wall are obtained by the smooth trace from the fluid and equal zero. No radial differentiability of $\mu$ is requested. In fact (W4), (W1), and analyticity of the wall germ at the entire seam are equivalent under the other assumptions of W and the physical match.

. Proof:
# theorem thm:last_circles_weighted_divisor

## statement
In $\mathbb R^3$ let $A$ be a bounded connected material, a nonempty open set with compact connected embedded one-sided $C^\infty$ wall and connected own exterior $G_A$. Let $M(x,y,z)=(-x,y,z)$, $B=MA$ and assume that $G_A$ splits exactly into the open connected room $Q=B\setminus\bar A$ in $x<0$, the connected exterior $E$ of the envelope $\mathrm{int}\,\overline{A\cup B}$, and their open interface $\Sigma$. The other face of $Q$ is $I=\partial A\cap B$. The two faces on $E$ are $\Sigma,M\Sigma$, the two on $\partial A$ are $I,M\Sigma$. The indicated faces are smooth up to the one common circular right-angle rim. Use only $p=e^{iz}$, coefficient one, with $(\Delta+1)U=0$, full zero Dirichlet trace and Sommerfeld outgoing scattered part on each exterior, writing $Z$ for the actual exterior total on $E$. On $\Sigma$ let $q=\partial_\nu Z$ from $E$ in the direction out of $Q$, and $g=(\Re q,\Im q)$. In (1) below $v_j$ solves the Helmholtz equation in $Q$, zero on $I$, $\partial_\nu v_j+C\gamma v_j=g_j$ on $\Sigma$, where $\gamma$ is trace there and $C=R+iH$ for bounded real symmetric $L^2$ operators acting by complex linear extension with $H$ strictly positive coercive. Put $V_{ij}=\int_\Sigma g_i\gamma v_j$.


Prove the following extension and analyticity theorem M with its improved hypotheses in N and its local version. Include verification of Theorem X (the analytic algebra), the physical implications used from E,A,B,G2 and the missing-sector continuation and single-valuedness argument. Only the analytic estimates of B3,B4 and G2 are used, not any calibration or construction of separate examples. Only the first-order, second-order and other finite data explicitly assumed are available. There is no inference of the sector or simple critical point assumptions from physical smoothness alone.
## M1. What the real two-phase test forces

Use E, A and B. Let $W=\sqrt{\rho/b}\,Z$ be the physical even exterior field. Use (E7) through order five, with all the actual logarithms absent. Use the wide-sector hypothesis of G2 on the positive arm, including its power asymptotics on smaller sectors with a fixed angular strip. For the proof it also suffices to assume directly the **conclusion** of G2 for the physical field with its power asymptotics in the characteristic variables. Suppose there is a constant $\xi_0\ne0$ such that
$$
 c_1=\Re(\bar\xi_0 c)>0,\qquad c_2=\Im(\bar\xi_0 c),\qquad
 \omega=c_1 c_2'-c_2 c_1'
$$
on the real circle, and $\omega$ has at least one simple real zero. Here $c$ is the degree-two amplitude of E. The indices $1,2$ in this chapter label real phases. In particular $c_2$ **in this chapter** denotes the second real component. Primes are angular derivatives. The hypotheses hold in the wide-sector version of the calibrated construction in G and R.

**Theorem M.** The following conditions are equivalent.

1. The residual $\mathcal R$ in (B5) vanishes on a nonempty open subset of the small connected negative collar.
2. Both real phases have single-valued, bounded holomorphic characteristic data on a full punctured disk times a fixed angular strip at the vertex. These agree with the original data on their initial sector.
3. The physical $W$ is real analytic across the circular edge.
4. The positive graph $H_+$ is real analytic at the circular edge.

Condition 1 means an open set of the surface, with both its coordinates free. By real analyticity in the open negative collar it gives the entire collar. Neither the selected common sites of G nor the infinitely many complete rings of R entail this condition.

In particular **any** genuinely nonanalytic positive germ satisfying these hypotheses rules out a match for **every** choice of smooth buried completion. It is enough that the positive germ fail to be jointly analytic at one point of the edge. No lower bound on the size of a real residual at an individual site enters this criterion. Conversely, in the analytic case all the actual log conditions suffice for a common local negative wall, namely the unique continuation of that germ. They do not ensure that it closes into a global physical chamber.

Only the implication from 1 to 2 needs a substantial new argument. We prove it below. The difficulty is that the physical residual of B, even if flat to every order, can be nonzero. Also a single zero wall need not transmit both phases after a turn. We use **two** real zero walls together with a simple angular zero of $\omega$. The proof derives a transport equation for a primitive of the exact one-turn difference. Its higher angular derivatives obey a cancellation estimate in the radial integral kernel. We give that estimate and the uniqueness argument for flat solutions explicitly.

# Two common graphs continue the physical data through the missing sector

## N1. A smaller sector suffices

Use E, A, B and M. We prove the following strengthening of M using the analytic algebra in X.

**Theorem N.** The equivalence in M holds with the wide-sector hypothesis of G2 replaced by (B1) and its full power asymptotics on smaller products. Thus the positive arm need have angular half-width only **strictly larger than $\pi/2$** in $u$, with a fixed complex strip in the circular variable. The true field and its characteristic data then initially need only the corresponding half-width strictly larger than $3\pi/4$. All other assumptions of M remain. Condition 2 is the bounded single-valued extension on the entire punctured disk times a fixed angular strip. Single-valuedness without that boundedness is not asserted to suffice. In particular the first phase has positive degree-two coefficient and the angular Wronskian has a simple real zero. Under these assumptions a positive arm genuinely nonanalytic at the edge rules out every smooth matching completion.

The hypothesis on $u$ approaches the angles of the tangent disk in (NC1). We do not replace the strict inequality by that disk and do not deduce the fixed complex strip from smooth physical matching. The proof needs the two real negative arms to be common on an open collar, as would be necessary in a match. It then continues the characteristic data through a fixed number of additional sectors. This uses the two phases together. The characteristic data of an arbitrary log-free solution on a single given wall are not asserted to extend this far.

Here is a local version. Suppose $W_i,f_i$ in (M1) are initially holomorphic on independent characteristic sectors of half-width
$$
                         T_0>3\pi/4                            \tag{N1}
$$
and for the angle near $\theta_*$ where $c_1\ne0,\ \omega=0,\ \omega'\ne0$. Assume the power asymptotics of (M1)–(M2) and both common negative arms in addition to the exposed arms. Then the data admit an angular neighborhood, possibly smaller, and **full disks** in the two characteristic variables near zero. We prove this first. In the setting of the theorem, angular propagation to the whole edge then follows separately.



Suppose from now on that
$$
 h(u,\theta)=u^3/(4b^2)-\sqrt2\,u^4/(192b^3)
                 +u^5/(120b^2)+O(u^6).                      \tag{E7}
$$
The calculation in the companion sheet on the tenth order shows $T_2=T_6=0$ for *all* $c_2,c_6$. Thus $T_{10}$ is the first possible obstruction. It uses the physical $c_2,c_6$ in (E6), even if those functions vanish at some angles. If $s$ denotes geodesic distance on $\Sigma$ to the circle in a collar, and the angular variable is propagated on its normal geodesics, then the normal derivative $q$ into $E$ has expansion
$$
 q=2c_2 s+\sum_{j=2}^9 q_j(\theta)s^j+
             \frac{40}{\pi}T_{10}s^9\log s
               +O_{\rm ann}(s^{9+1/2}).                     \tag{E8}
$$
In particular $q$ belongs to $L^2$ on the compact face, smooth away from the seam. If $T_{10}\ne0$ as a function, *no* smooth buried wall forming a legal mirror pair in this geometry can give equal far fields. This test concerns every such completion of the fixed exterior. It provides no sufficiency claim at $T_{10}=0$.





Condition 2 in M and N now expressly includes bounded single-valuedness as stated in the revised M1. Prove also the following real critical angle and shrinking-width extensions Y and Z, under their separate assumptions.

# A critical angle of any finite order, including a zero of the leading field

## Y1. The stationary condition

We strengthen Theorem N for actual mirror matches. Keep the circular geometry of E with (E7). Assume (B1) and its full power asymptotics. Let $c$ be the actual complex degree-two coefficient, with no imposed phase rotation. Put
$$
                     \omega=\Im(\bar c\,c') .
$$
In all complex angular calculations the two real components and their real determinant are extended holomorphically from the real circle. No complex conjugation is applied pointwise thereafter.

**Theorem Y.** In a physical mirror match, $\omega$ cannot vanish identically. If it vanishes at **any** real angle, the positive wall is jointly real analytic at the whole edge and the two physical phases extend analytically there from the common exterior. The same holds if $c$ has any real zero. In particular a genuinely nonanalytic positive germ satisfying the sector assumptions can have a match only if $c$ is nowhere zero and its phase has strictly one-signed nonvanishing derivative, hence nonzero winding number.

This result requires no bound on the order of the angular zero, no global first-phase sign and no a priori nonvanishing of $c$ there. In the nowhere-zero case with winding zero, stationary phase is automatic by integrating the logarithmic derivative on the circle. The proof does not rule out the nonzero winding case with no stationary point. It does not deduce (B1) from the original physical problem.



# From a vanishing excess over the critical angle to a full analytic germ

## Z1. Statement

Keep the actual circular mirror geometry of E and the five coefficients (E7), writing
$$
             h_3=\frac1{4b^2},\qquad
             \beta=-h_4=\frac{\sqrt2}{192b^3}>0 .
$$
We strengthen the opening condition in N and Y. Work with a fixed angular strip $|\Im\theta|<d_0$ as in B. Assume that on the positive arm $H_+$ is holomorphic for
$$
 0<|u|<r_0,\qquad
                  |\arg u|<\pi/2+C_0 |u|^3,\qquad C_0>\beta ,
                                                                    \tag{Z1}
$$
with its complete power asymptotics there on decreasing $C_0$ and strip width by arbitrary fixed positive margins. The radius may also decrease. These bounds imply the corresponding differentiated estimates on slightly smaller sets by Cauchy estimates and subtraction to sufficiently high order. Indeed near the angular limits one can take disks of radius comparable to $|u|^4$. A fixed angular excess as in (B1) is unnecessary.

**Theorem Z.** Under (Z1) a physical match and a real zero of $\omega=\Im(\bar c c')$ imply that the positive graph is real analytic at the entire edge. The true common exterior field extends analytically through it. As in Y, if the positive germ fails to be analytic then a match requires a nowhere vanishing degree-two coefficient with strictly monotone lifted phase and nonzero winding.

This gives a test at the critical limiting half-width $\pi/2$ with an explicit cubic correction. The exponent and constant in (Z1) here suffice for continuation. We do not assert optimality. In particular (Z1) is still stronger than the tangent disk (NC1). The proof does not assume that an opening shrinking to the critical one can simply be treated as a fixed opening.

The inputs are E, T, A §§1–3, B3, M, X, N and Y. The new step is an amplification estimate for analytic domains near the two negative roots. Each step costs a fixed constant in an error norm. Starting with a polynomially small angular margin, a logarithmic number of steps suffices. This costs a power of the inverse radius, paid for by the all-order expansions of the **same** field.


Furthermore prove Theorem W and its single-circle variant (W4) under the hypotheses in W1 and W4, i.e. without assuming (Z1) or (B1) in those results. The letter W denotes the physical field in these chapters; Y is the earlier stationary-angle theorem and has no relation to a sampling construction elsewhere. Check all the dependencies used by W.
# A test using angular Fourier coefficients only on real fluid circles

## W1. Statement without a complex sector hypothesis on the wall

Consider the one-room circular mirror geometry of E with (E7). There is no hidden common fluid. Assume a physical match, so the two actual fields agree on their overlap and determine one physical field on the union of the two own exteriors. Use $W=\sqrt{\rho/b}$ times this field. In the notation $z=t+ix=r e^{i\phi}$ the local union of the fluids has
$$
         -\alpha(r,\theta)<\phi<\alpha(r,\theta),\qquad
         \mu(r)=\min_{\theta\in S^1}\alpha(r,\theta).
$$
Both arms of this union are buried walls. The sector containing $\phi=0$ is used. Smooth inversion at the two arms and (E7) give
$$
        \alpha(r,\theta)=3\pi/4+h_3 r^2-h_4 r^3+O(r^4).
$$

**Theorem W.** Suppose there is a first angularly nonconstant coefficient of the Taylor series of $\alpha(r,\theta)$ in $r$, at any finite order $p$. Suppose also that $\omega=\Im(\bar c\,c')$ has a real zero, with $c$ the physical degree-two coefficient. If for some $a,C>0$, $N\ge0$ the actual field has
$$
 \left|\frac{1}{2\pi}\int_0^{2\pi}
          W(r,\phi,\theta)e^{-in\theta}\,d\theta\right|
       \le C r^{-N} e^{-a |n|}
   \qquad(0<r<r_0,\ |\phi|<\mu(r),\ n\in\mathbb Z),              \tag{W1}
$$
then the wall is jointly real analytic at the entire seam, and the field admits analytic continuation there.

Only complete **real** circles in the glued fluid enter (W1). In particular neither a positive-arm sector wider than (NC1) nor an analytic continuation through either buried wall is a hypothesis. There is no derivative bound in (W1). The fixed exponential rate and at most power loss in the radius are assumptions, and are not established here for arbitrary smooth matches. The proof combines the physical interval where the true fluid extends deeper than the last complete circle with propagation of angular analytic estimates, then applies the growing-margin argument of Z.

Equivalently, in this class a genuine failure of analyticity at the seam requires failure of (W1) for **every** $a,N$ if a match exists. The conditions on the first varying coefficient can be checked in the original graph since the map from the wall graph to the polar argument uses inversion of $r=|u|(1+(H/u)^2)^{1/2}$ and $\arctan(H/u)$. A first varying coefficient of $H$ in degree $j$ gives such a coefficient in degree $j-1$ with a nonzero multiplier. In particular the present theorem leaves open the case of angular variation flat to every order.


# The last complete circle and the angular condition of W

Use the assumptions of Theorem W except for (W1). It suffices in that theorem to have numbers $a>0,C>0,N\ge0$ with
$$
  \left|[e^{in\theta}]\,W(r,\mu(r),\theta)\right|
                         \le C r^{-N} e^{-a|n|}                 \tag{W4}
$$
on the **single family at the upper angular limit**. Here the coefficient is the Fourier coefficient with integration against $e^{-in\theta}$ and factor $1/(2\pi)$. Values at contacts with the physical wall are obtained by the smooth trace from the fluid and equal zero. No radial differentiability of $\mu$ is requested. In fact (W4), (W1), and analyticity of the wall germ at the entire seam are equivalent under the other assumptions of W and the physical match.

## proof
Suppose from now on that
$$
 h(u,\theta)=u^3/(4b^2)-\sqrt2\,u^4/(192b^3)
                 +u^5/(120b^2)+O(u^6).                      \tag{E7}
$$
The calculation in the companion sheet on the tenth order shows $T_2=T_6=0$ for *all* $c_2,c_6$. Thus $T_{10}$ is the first possible obstruction. It uses the physical $c_2,c_6$ in (E6), even if those functions vanish at some angles. If $s$ denotes geodesic distance on $\Sigma$ to the circle in a collar, and the angular variable is propagated on its normal geodesics, then the normal derivative $q$ into $E$ has expansion
$$
 q=2c_2 s+\sum_{j=2}^9 q_j(\theta)s^j+
             \frac{40}{\pi}T_{10}s^9\log s
               +O_{\rm ann}(s^{9+1/2}).                     \tag{E8}
$$
In particular $q$ belongs to $L^2$ on the compact face, smooth away from the seam. If $T_{10}\ne0$ as a function, *no* smooth buried wall forming a legal mirror pair in this geometry can give equal far fields. This test concerns every such completion of the fixed exterior. It provides no sufficiency claim at $T_{10}=0$.



## The physical recurrence

From now on take the actual exterior $W=\sqrt{\rho/b}Z$ and write $c=c_2$, $d_6=c_6$. All lower obstructions can be tested without dividing by $c$. Under (E7), at resonant degree $m=2\bmod4$ suppose the lower resonances have been made compatible. Vary the free center coefficient $c_m$ by a smooth complex $C$ at fixed graph, keeping all preceding data fixed. For $n=m+4$ one has the exact variation
$$
 \Delta T_n=
 \sigma\,\frac{m(m-2)(m+6)}{120 b^2(m+1)(m+3)}\,C,
 \qquad \sigma=\sin(m\pi/4).                                  \tag{T3}
$$
These are changes of the local algebraic recurrence. The physical free coefficients themselves are determined by the radiation problem. Equation (T3) describes how that true choice enters the obstruction.

To verify (T3), abbreviate $Y=\partial_\theta^2+1/4$, $L_0=1+b^{-2}Y$, $L_1=-2b^{-3}Y$, $L_2=3b^{-4}Y$. The changes at degrees $m$ and $m+1$ are $C r^m\cos(m\varphi)$ and zero. At degree $m+2$ the change is
$$
 r^{m+2}\left[
       -\frac{L_0 C}{4(m+1)}\cos(m\varphi)
                 +m h_3 C\cos((m+2)\varphi)\right].
$$
Indeed the trace correction of the first harmonic at this degree is $\sigma m h_3 C$, while $\cos((m+2)\pi/4)=-\sigma$. The degree $m+3$ change will have no effect at $m+4$ because $h_2=0$. At degree $m+4$ invert the Laplacian against $-L_0$ times the displayed degree $m+2$ term and $-L_2 t^2$ times the degree $m$ term. For a source at angular frequency $j$ the inverse denominator is $(m+4)^2-j^2$. Only frequencies $m+2,m-2$ contribute to the trace. In $t^2 r^m\cos(m\varphi)$ they have coefficients $1/4,1/4$. The two denominators are $4(m+3)$ and $12(m+1)$, with cosine trace factors $-\sigma,\sigma$. The trace changes from degrees $m,m+2$ are $\sigma m h_5 C$ and $-\sigma m h_3 L_0 C/(4(m+1))$. The sum is
$$
 \sigma m \left[
 h_5 C-\frac{h_3 L_0 C}{2(m+1)(m+3)}
                 +\frac{L_2 C}{24(m+1)(m+3)}\right],
$$
giving (T3) by cancellation of $Y$. In particular $T_2=T_6=0$ for arbitrary $c$ since at $m=2$ the operator vanishes and the lower equations are linear homogeneous. For $m\ge6$ the operator is an invertible scalar. This agrees with PC2 and PC12 of MT, rooms-04. In that notation $\alpha=0$, $d=h_3=1/(4b^2)$, $E=0$, $\mu=h_5=d/30$ and $\lambda_m=(m+1)(m+3)$. The trace multiplier here equals the PC12 multiplier $2b^2d(\lambda_m/15-1)$ times $\sigma m/(4b^2\lambda_m)$. We have computed it directly in the physical harmonic and center convention of (E3)–(E6). Thus at every subsequent resonance it is the **preceding** physical free coefficient that has to take a specified value. Formal solvability from PC12 gives no such equality for the outgoing field.


For (M2), the coefficient of degree three is zero by taking the trace since $h_2=0$ and the even degree-three free harmonic has nonzero side trace. At degree four integrating (E1) against the leading quadratic in the two characteristic variables gives $-zw(z^2+w^2)L_0 c_i/24$ as in (M2). Its side trace is zero to this order. The leading quadratic contributes $2c_i h_3 u^4$ there, so the term $c_i h_3(z^4+w^4)$ cancels this trace. This proves (M2) in the E7 setting.


# True exterior edge coefficients in the reflected circular geometry

All assertions here concern a single local geometry in the model units $k=1$, $d=e_z$. The exterior of the auxiliary union is denoted by $E$. Its boundary is Dirichlet. Its physical total field $Z$ has incident $e^{iz}$ and outgoing scattered part. The reflection $M$ changes $x$ to $-x$ and preserves $E$ and the incidence. Uniqueness gives $Z\circ M=Z$. Only this symmetry, the field equation, $H^1$ locally up to the boundary and the two Dirichlet traces enter the local expansion. Its free coefficients must be read from the specified physical $Z$.

## Theorem E

Use $z+iy=\rho e^{i\theta}$, $b>0$, $t=\rho-b$, $u=(t+x)/\sqrt2$, $a=(t-x)/\sqrt2$. Near the entire circle $u=a=0$ suppose
$$
 E=\{a>h(u,\theta),\ u>h(a,\theta)\},
 \qquad h(0,\theta)=h_u(0,\theta)=0.
$$
The two faces are obtained by taking equality in one inequality at a time. Only nonnegative arguments of $h$ on the faces are needed. Use any smooth extension across argument zero when writing the inequalities. Let $h$ be smooth. Put
$$
 W=\sqrt{\rho/b}\,Z,\qquad \xi=t+ix=r e^{i\varphi},\qquad
 L(t)=1+(b+t)^{-2}(\partial_\theta^2+1/4).
$$
Use the branch about the positive real axis. The positive-$x$ face is $\xi=e^{i\pi/4}(u-ih(u,\theta))$. On the negative face $\Sigma$ use the reflected expression. In these coordinates
$$
 (\partial_t^2+\partial_x^2+L(t))W=0.                         \tag{E1}
$$
Indeed $\partial_\rho^2+\rho^{-1}\partial_\rho$ conjugates to $\partial_t^2+1/(4\rho^2)$. This retains both circular curvature and all azimuthal modes.

For each integer $N\ge 1$ the actual field admits a finite expansion
$$
 W=\sum_{m=2}^N r^m P_m(\varphi,\theta,\log r)
       +O_{\rm ann}(r^{N+1/2}).                              \tag{E2}
$$
Here $P_m$ is even in $\varphi$, smooth in both angles up to and a little beyond the two limiting sides, polynomial in its last variable and complex valued. The remainder estimate holds for every fixed finite number of applications of $r\partial_r,\partial_\varphi,\partial_\theta$, on the true closed sector at positive radii, uniformly around the circle. The only possible new free amplitudes are one complex smooth periodic function at each
$$
 m=2,6,10,\ldots.
$$
Given all lower orders, the freedom at $m$ adds $c_m(\theta) r^m\cos(m\varphi)$ locally. Fix the other terms at such $m$ by setting their coefficient at $\varphi=0$, log degree zero, equal to zero. This is a normalization of local particular solutions. The physical choice of $c_m$ is unique.

Until the first nonzero obstruction all terms can be taken as ordinary homogeneous polynomials in $(t,x)$. The following algorithm includes the order of the first obstruction. Write $D_l$ for the known polynomial at degree $l$, with $D_0=D_1=0$. Set $L_j=[t^j]L(t)$. Form the unique even polynomial $D_m^*$ of degree $m$, zero at $x=0$, satisfying
$$
 \Delta_{t,x}D_m^*=-\sum_{j+l=m-2}t^j L_j D_l .              \tag{E3}
$$
Use the accumulated trace
$$
 T_m=[u^m]\left(D_m^*+\sum_{l<m}D_l\right)
       \bigg|_{(t,x)=((u+h)/\sqrt2,(u-h)/\sqrt2)}.           \tag{E4}
$$
For $\cos(m\pi/4)\ne0$ set $D_m=D_m^*-(T_m/\cos(m\pi/4))\Re(\xi^m)$. Here $\Re$ acts on the indicated monomial alone. For $m=2\bmod 4$ set $D_m=D_m^*+c_m\Re(\xi^m)$ and include the additional term
$$
 \frac{4T_m}{\pi\sin(m\pi/4)}
 r^m\{\log r\cos(m\varphi)-\varphi\sin(m\varphi)\}.          \tag{E5}
$$
If $T_m=0$, continue the polynomial algorithm. Otherwise higher terms use the logarithmic recurrence below. In particular, through the first such $m$,
$$
 c_m(\theta)=\lim_{t\downarrow0}t^{-m}
 \left(W(0,t,\theta)-\sum_{l<m}D_l(t,0,\theta)
 -\frac{4T_m}{\pi\sin(m\pi/4)}t^m\log t\right).              \tag{E6}
$$
The arguments on $W$ here are $(x,t,\theta)$. Changing the length inside the logarithm affects only the convention for the regular coefficient at and after that order.


## Uniform estimates and dependence


All estimates for a given finite truncation use only finitely many derivatives of the graph, a fixed local tube with $b$ bounded above and away from zero, uniform coordinate bounds and the $H^1$ norm of the field on a slightly larger tube in $E$. Norms for the field and for its expansion coefficients are linear bounds in that $H^1$ norm. They hold uniformly on bounded sets with these controls. One useful low regularity version is as follows.

For integer $j\ge0$, assume the graph has bounded continuous derivatives $\partial_u^i\partial_\theta^l$ for $0\le i\le6$ and $0\le l\le j+18$ with smooth graph as here. The two functions $c_2,c_6$ have bounded $H^{j+1}(S^1)$ norms with the preceding linear bound. If after the flattening below the field is an analytic family into $H^1$ and the graphs are analytic into this mixed space, both extracted coefficients are analytic into $H^{j+1}(S^1)$, hence into $C^j$. Analytic dependence means locally real analytic with Banach space parameters. This also works in the scaled variables $T=t/b,X=x/b$ with fixed tube, where the operator has $L(T)=b^2+(1+T)^{-2}(\partial_\theta^2+1/4)$ and the two center coefficients with logarithms measured in $T$ are $b^2c_2,b^6(c_6+A_6\log b)$ for $b>0$, where $A_6$ is the coefficient of $t^6\log t$ at the center (zero in the compatible case). Indeed $\log t=\log T+\log b$. At $b=0$ use the scaled equation and extract its coefficients directly with $\log T$. In this form a parameter $b$ can tend to zero provided the scaled equation, graph bounds, (scaled) fixed first five coefficients with their continuous $b=0$ values, and field bounds persist. No physical scattering statement at zero frequency is required.

More generally, for $N\ge6$, graph bounds in $C_u^N C_\theta^{j+2N+6}$ (all the indicated mixed derivatives) give the same conclusions for every extracted coefficient through order $N$. This includes the log degree zero free coefficients even in the presence of lower logarithms. The graph jets beyond order one need not be fixed for this estimate. The analytic dependence requires the $H^1$ pullback in the actual collar chart used below. The remainder estimate at this regularity is in scaled transverse $H^2$ with $H^{j+1}$ angular regularity.

## Proof of the expansion

### Flattening and strip estimates

Set
$$
 u=U+h(A,\theta),\qquad a=A+h(U,\theta),\qquad U,A>0.
$$
This map is a diffeomorphism in a uniform collar. Its transverse Jacobian is the identity plus $O(R)$, $R=(U^2+A^2)^{1/2}$. For example the difference $a-h(u,\theta)$ is $A+O(A^2)$, and the other difference is $U+O(U^2)$. Reflection swaps $U,A$. Set
$$
 ((U+A)+i(U-A))/\sqrt2=R e^{i\psi},\qquad
 w=-\log R,\qquad |\psi|<\pi/4.
$$
Write $\widetilde W$ for the pullback. In these variables the PDE takes the form
$$
 (\partial_w^2+\partial_\psi^2)\widetilde W
       ={\cal E}\widetilde W .                              \tag{E9}
$$
The operator on the right has order at most two in $w,\psi,\theta$, with coefficients $O(e^{-w})$. To see this, multiply the flattened nondivergence equation by $R^2$. Transverse second derivative errors have coefficients $O(R)$ before scaling, mixed and pure $\theta$ coefficients are bounded, and first derivative coefficients are bounded. Each transverse derivative costs $R^{-1}$ in passing to $w,\psi$, while $R^2\Delta_{U,A}=\partial_w^2+\partial_\psi^2$. The coefficient bounds hold also after any fixed number of scaled derivatives in the smooth setting and for $\partial_\theta^l$, $l\le j+2N+4$, in the finite version. A pulled back inhomogeneity in (E1) is multiplied by $R^2$.

Here are details of the initial regularity estimates used in (E9).

1. In the Cartesian variables $U,A,\theta$, use the divergence form obtained by changing variables in (E1) in its weak form. Its principal matrix is uniformly positive, the Jacobian and its inverse are bounded, and all lower terms are bounded. Interior cutoffs can meet both faces because the Dirichlet data are zero. For nested smaller collars one obtains
$$
 \|\partial_\theta^l\widetilde W\|_{H^1}
       \le C_l\|\widetilde W\|_{H^1(\text{larger collar})}.   \tag{E10}
$$
Indeed apply one periodic difference quotient to the equation for the derivative of order $l-1$. The coefficient differences in commutators through order $l$ are bounded, multiplying gradients or values of lower derivatives. For terms already containing a coefficient derivative, a new quotient on the field uses at most order $l-1$ in $H^1$. Test by the new quotient times a squared radial cutoff, conjugating the quotient. Ellipticity and Cauchy's inequality absorb half the localized gradient energy. The remaining $L^2$ norm of that quotient is bounded by the previous $H^1$ norm. Taking weak limits gives (E10), including the zero traces. This uses at most $l+1$ angular derivatives of $h$ and proves (E10) through $l=j+2N+5$ in the finite version. The same estimate holds on small complex parameter balls by taking real parts, since accretivity persists there.

2. The transverse energy in (E10) becomes the integral of the squared $w,\psi$ derivatives in $dw\,d\psi\,d\theta$. Poincaré in $\psi$ supplies the unweighted $L^2$ norm of the field. We use $H^d_\perp H^l_\theta$ on strips of length one in $w$, with $d$ derivatives in $(w,\psi)$, $l$ in $\theta$, and mixed derivatives included. On each strip far enough down the collar,
$$
 \|\widetilde W\|_{H^2_\perp H^l_\theta}
       \le C_l\|\widetilde W\|_{H^1(\text{larger collar})}
       \qquad(0\le l\le j+2N+3) .                           \tag{E11}
$$
For clarity, isolate the divergence operator in the two transverse variables on a strip enlarged by a fixed amount. It is uniformly elliptic with bounded Lipschitz coefficients. Mixed terms, pure angular terms and first order terms are in $L^2$ by step 1 after expanding derivatives. One can obtain the divergence form directly on each strip by writing transverse second derivatives of (E9) in divergence form and transferring first derivatives to the right. For almost every $\theta$ the transverse Dirichlet equation then holds weakly. A local estimate on the strip follows by taking a $w$ difference quotient and testing with the negative backward quotient of the cutoff-squared times that quotient. The source pairs with an $L^2$ function bounded by a constant times the localized gradient of the quotient plus the old $H^1$ norm. The matrix commutator is bounded by its Lipschitz constant times this same expression times the old gradient norm. Absorption bounds $\partial_w\nabla_\perp\widetilde W$, and the equation with nonzero $\partial_\psi^2$ coefficient supplies the last second derivative. Integrate in $\theta$. For $l>0$ repeat on the differentiated equation by induction in $l$, using the just established transverse second derivatives at lower orders in all commutators. At most $l+2$ angular derivatives from step 1 are used. In the smooth case the argument gives all higher transverse derivatives as well. Specifically, differentiate tangentially in $w$, use the same estimate with differentiated source, and solve for derivatives with two or more $\psi$ factors successively from the equation. For the mixed terms it suffices to have lower transverse order with additional angular derivatives, known by induction for every angular order. Use nested strips of fixed enlarged width at each finite step.

These proofs also give the usual constant-coefficient strip estimate used below, with a bound in $H^2_\perp H^l_\theta$ by the $L^2_\perp H^l_\theta$ norms of the solution and source on a larger strip, for zero face traces. In this case a cutoff energy test first controls the transverse $H^1$ norm. All angular derivatives commute. The proof by differentiation works for higher transverse regularity with corresponding source bounds.

### Extraction on the straight strip

Let $v$ be even, zero on the two faces, with finite unweighted strip energy and $L^2$ norm on a half-strip $w>w_0$. Suppose
$$
 (\partial_w^2+\partial_\psi^2)v=F,\qquad
 \|F\|_{L^2_\perp H^l_\theta([w,w+1])}=O(e^{-\delta w})
$$
for $\delta>0$ different from all $\nu=2+4p$, $p=0,1,\ldots$. Then after moving $w_0$ in a fixed amount,
$$
 v=\sum_{\nu<\delta} e^{-\nu w}d_\nu(\theta)\cos(\nu\psi)
                       +O(e^{-\delta w})                     \tag{E12}
$$
in $H^2_\perp H^l_\theta$ on unit strips. We assume the angular regularity through $l$ in the energy bound as obtained above. The coefficient norms are controlled by the source bound and the energy near $w_0$.

Indeed the normalized cosines are the even Dirichlet basis. For frequency $\nu$ take the particular solution
$$
 -\frac1{2\nu}\int_{w_0}^\infty
      e^{-\nu|w-\lambda|} F_\nu(\lambda,\theta)\,d\lambda.
$$
The complementary growing solution is excluded by square integrability. For $\nu<\delta$, extract the multiple of $e^{-\nu w}$ obtained by integrating $e^{\nu\lambda}F_\nu$ all the way to infinity in the past part. Both remaining tails are $O(e^{-\delta w})$ by Cauchy on unit intervals and a convergent geometric sum. For the frequencies above $\delta$ use the operator norm bound $C e^{-\nu_*|w-\lambda|}$ on their joint convolution kernel with $\nu_*=\min\{\nu>\delta\}$. This gives the same remainder bound at once in $L^2_\psi H^l_\theta$. The decaying homogeneous terms have coefficients controlled at an initial section by the $H^1$ strip bound and the particular solution there. The high homogeneous terms therefore decay at least as fast as $e^{-\nu_* w}$ up to an initial shift. Apply the preceding constant-coefficient estimate to the remainder. Higher regularity follows with analogous source bounds. This argument is linear and continuous in the indicated norms.

### Physical rather than flattened coefficients

Write $q_0=\log r$ for the formal log variable in this paragraph. Assume degrees below $m$ have been found. Compute the uncancelled coefficient $F_{m-2}(\varphi,\theta,q_0)$ of degree $m-2$ in the left side of (E1), and the coefficient $G_m(\theta,\log u)$ of degree $m$ in the positive face trace, using all known terms. Reflection gives the same trace coefficient on the other face. We need a polynomial in $q_0$ satisfying
$$
 \{(\partial_{q_0}+m)^2+\partial_\varphi^2\}P_m=-F_{m-2},
 \qquad P_m(\pm\pi/4,\theta,q_0)=-G_m(\theta,q_0).
                                                               \tag{E13}
$$
Indeed on that graph $r/u=1+O(u^2)$ and $\varphi-\pi/4=O(u)$. Subtract the constant-in-$\varphi$ lift of the boundary values. On the orthogonal complement of the possible Dirichlet kernel, start with the highest log coefficient and invert $\partial_\varphi^2+m^2$ with zero boundary values and even symmetry, then proceed downwards. When a kernel is present, the projected equation is instead $(2m\partial_{q_0}+\partial_{q_0}^2)p=f$ on polynomials. For $m>0$ this is surjective with the constant free, as follows by integrating once and triangular inversion of $2m+\partial_{q_0}$. The solutions extend smoothly a little past both endpoints by the ordinary differential equation. In fact their angular factors are analytic in $\varphi$ on a common neighborhood for any fixed finite truncation by induction in (E13). They are finite sums of fixed analytic angular factors times functions of $\theta$ and powers of $q_0$. Choose the free constant initially by the zero center convention above.

If the lower terms are polynomials in $(t,x)$, (E3) is solved by determining successively the $x^2,x^4,\ldots$ coefficients, so the polynomial exists uniquely. The missing even harmonic is a multiple of $\Re(\xi^m)$, with trace coefficient $\cos(m\pi/4)$. The expression inside (E5) including $r^m$ is harmonic by differentiation of $r^\lambda\cos(\lambda\varphi)$ in $\lambda$ at $\lambda=m$. Its trace coefficient is $-(\pi/4)\sin(m\pi/4)$ at the resonant degree. This proves the stated formulas for the particular terms and their signs.

It remains to prove that this construction actually expands $\widetilde W$. For $m=0$ apply (E12) with $\delta=1/2$ to (E9) using (E11). There is no term to extract and the remainder is $O(R^{1/2})$. For $m=1$ the same argument gives $O(R^{3/2})$. Suppose after order $m-1$ the remainder is $O(R^{m-1/2})$ in the strip norms. Subtract the pulled back particular solution $r^mP_m$ in (E13) as well. Call the resulting remainder $v_*$. It still has this last bound. The scaled equation (E9) for $v_*$ has right side
$$
 {\cal E}v_*+O(R^{m+1}(1+|\log R|)^K)
             =O(R^{m+1/2})                                  \tag{E14}
$$
in the source norms, for a finite $K$. The first equality follows by cancellation of the physical equation through degree $m-2$ before pulling back and multiplying by $R^2$. The two traces of $v_*$ coincide and are $O(R^{m+1}(1+|\log R|)^K)$ with their scaled derivatives. Subtract this exact trace extended constantly in $\psi$. The lifted function and its two transverse derivatives have the latter bound, so the new zero-trace equation still has source $O(R^{m+1/2})$.

Apply (E12) at $\delta=m+1/2$. No terms with $\nu<m$ can occur, by the old remainder bound. For $\nu=m$ the extracted term is
$$
 d_m R^m\cos(m\psi)=d_m r^m\cos(m\varphi)+O(R^{m+1}).
$$
Thus we obtain exactly the allowed free term, including its true physical normalization. The lift and this replacement error enter the remainder. This proves the induction. In the smooth setting one can use arbitrary finite orders of strip estimates in this induction, since the indicated smooth source bounds follow from the preceding remainder estimates with two more derivatives. Sobolev embedding on fixed-width strips and the uniform changes of variables yield (E2) in the stated pointwise sense.

For the finite version keep $H^2_\perp H^{l_m}_\theta$ after step $m$, with $l_m=j+2N+1-2m$. The loss of two angular derivatives in (E14) is covered by the preceding bound, starting from (E11). In (E13) the source uses physical terms of degrees at most $m-2$, with two angular derivatives. The trace uses terms through $m-1$, without angular derivatives. Hence the particular solution still has at least $l_m+2$ angular derivatives before (E14). The trace remainders use at most the Taylor polynomial of $h$ through degree $N-1$. Indeed the first nonzero field degree is at least two. Replacing $h$ by that polynomial in the face trace creates an error $O(R^{N+1}(1+|\log R|)^K)$ since the wall derivative of each field term starts at degree at least one up to log factors. The same bound holds under up to two applications of $R\partial_R$, by Taylor's estimate for $h$ and its first two derivatives. This proves all claimed finite bounds. For the center limits, the $H^2_\perp$ bound gives transverse point evaluation on a strip into the indicated angular Sobolev space.

For analytic families, complexify locally in the parameter. The equation in the fixed chart, its zero traces and reflection continue as identities from the real family. The estimates above persist on a sufficiently small ball with uniform coefficient bounds and accretivity. For complex graphs the substitutions for $r/R$, $\log(r/R)$ and $\varphi-\psi$ are interpreted by the local analytic formulas near $1,0,0$ respectively, with the square root of the sum of squares in the complexified real coordinates. The harmonic polynomial convention uses $(\xi^m+(t-ix)^m)/2$. The analytic angular extensions just proved make all finite substitutions valid on a sufficiently small collar. The residual identities persist there, or follow directly by the same chain rules. Thus the extracted coefficients are locally bounded in the stated norms also for complex parameters.

Here is one explicit analytic extraction argument. After the lower degrees and the particular term have been subtracted, project the pullback onto $\cos(m\psi)$ at resonant $m$, multiply by $e^{mw}$ and average over a unit strip going to infinity, dividing by the squared angular basis norm. The averages converge to $d_m$ uniformly on the parameter ball with error $O(e^{-w/2})$ in $H^{l_m}_\theta$. For each fixed strip they are holomorphic into $L^2_\theta$ by the $H^1$ family hypothesis and induction. Their limit is holomorphic into $L^2_\theta$ and locally bounded into $H^{l_m}_\theta$. This gives holomorphy into the latter space too. Indeed apply the one-variable Cauchy estimates along every parameter line to finite Fourier projections, in the stronger norm, then pass to the supremum of the projections. The Taylor coefficients have the same bounds in the stronger norm and are continuous homogeneous polynomials by polarization. The series converges there on each smaller ball. This proves the assertion.




#### Boundary trace in E8

The polar direction on $\Sigma$ is $\varphi=-\pi/4+O(r)$, and the unit normal into $E$ is $e_\varphi+O(r)$ in the physical orthonormal frame, by the graph coordinates. Thus on the limiting ray the leading operator is $r^{-1}\partial_\varphi$. On $c_2r^2\cos(2\varphi)$ it gives $2c_2r$. On the log part of (E5) it gives
$$
  (4T_{10}/\pi)(-10\sin(-10\pi/4))r^9\log r
        =(40/\pi)T_{10} r^9\log r.
$$
All other terms differentiated through this order are ordinary smooth powers on the side, with $O_{\rm ann}(r^{10}(1+|\log r|))$ changes to the displayed log term from evaluating on the actual surface. Since the trace vanishes, conversion from $W$ to the pressure simply multiplies the derivative by $\sqrt{b/\rho}=1+O(r)$. Changing to geodesic variables gives $r=s+O(s^2)$ and the old angle equals the new one up to $O(s)$, all with smooth bounds. The remainder of (E2) for $N=10$ loses only one power under the normal derivative, giving exactly (E8). Finally at a physical match $Z$ coincides with the exterior field of a smooth individual body on $E$ by Rellich, continuity and exterior uniqueness. Smoothness to that body's wall rules out (E5) with nonzero log coefficient, already on the bisector.

### Plan

Work with two independent complex characteristic coordinates. The real analytic side of the wedge becomes a relation between these coordinates with linear part a quarter-turn. A double integral propagates one-variable holomorphic data through the turn. We control two angular derivatives at each iteration, including the term from angular dependence of the side. This gives bounded continuation for a number of turns growing at least quadratically in the logarithm of inverse radius. If the physical expansion has no logarithms, its one-turn difference is both flat and subject to a half-plane uniqueness principle. This yields single-valuedness and convergence.

## 1. Analytic strip estimates uniform at the edge

Put
$$
 z_1=t+ix,\qquad z_2=t-ix .
$$
Here $z_1,z_2$ are independent complex variables with the real transverse plane given by $z_2=\bar z_1$. Write
$$
 S(\gamma,L,r_*)=\{0<|z|<r_*,\ |\arg z-\gamma|<L\}
$$
on a chosen argument sheet with $L<\pi/2$, so the plane image is convex. Angular strips in the complex variable $\theta$ are periodic and denoted by $\Theta_d=\{|\Im\theta|<d\}$. Each narrowing of a strip or angular sector below uses a strictly positive margin.

On a slightly enlarged *real* sector $|\varphi|<\pi/4+\epsilon$ at small positive radii, $W$ continues as a solution and has a bounded holomorphic extension in $\theta\in\Theta_d$, with
$$
                    |W|+r|\nabla_{t,x}W|\le C .               \tag{A1}
$$
The enlargement and $d>0$ are uniform in radius. We prove these bounds since ordinary analytic regularity on compact subsets away from the corner does not by itself give (A1).

Flatten as in Theorem E by $u=U+h(A,\theta)$, $a=A+h(U,\theta)$. Write $V=\widetilde W$ for the pullback. Work first in the straight tube in $(U,A,\theta)$, $U,A>0$. The weak equation is in divergence form with uniformly elliptic analytic principal matrix and analytic potential. Their derivatives of order $l$ are bounded by $K^{l+1}l!$ on a smaller fixed tube. For a fixed integer $n\ge1$ take $n+1$ nested tubes of radii decreasing in equal steps from a small radius to half that radius. Put $B_j=\|\partial_\theta^j V\|_{H^1}$ on tube $j$, $0\le j\le n$.

The differentiated cutoff energy estimate gives, for $j\ge1$,
$$
 B_j\le C n B_{j-1}
       + C\sum_{l=1}^j {j\choose l} K^{l+1} l! B_{j-l}.       \tag{A2}
$$
Indeed the $L^2$ norm at level $j$ on tube $j-1$ is bounded by $B_{j-1}$. The cutoff derivative costs $Cn$. When a differentiated matrix term pairs with the gradient of the test function, the norm of that gradient is controlled by the localized new gradient norm plus $Cn B_{j-1}$. Absorb the former by Cauchy's inequality and ellipticity. Differentiated potential terms obey the same bound. The zero traces permit tests up to the faces. All finite differentiations are justified by the difference quotient proof of (E10). Since $\binom jl l!\le n^l$, induction with a large fixed $C_1$ gives $B_j\le B_0(C_1 n)^j$. On the fixed innermost tube this gives analytic size $C^{j+1}j!$ by taking $n=j$.

Next use the strip variables $(w,\psi,\theta)$ of Theorem E about any sufficiently large $w=w_0$. Write $r_*=e^{-w_0}$ in this paragraph. On $|w-w_0|<2$ the weak form has uniformly elliptic principal part in the weighted gradient
$$
                \nabla_*=(\partial_w,\partial_\psi,r_*\partial_\theta).
$$
The coefficients and potential in this form have uniform analytic-size bounds in the **unweighted** variables. Indeed the volume factor in the real transverse change is $e^{-2w}$, the transverse gradient contributes $e^w$ times an orthogonal matrix, and $e^{-w}/r_*$ is bounded above and below with uniform analytic bounds on the strips. The original analytic matrix is evaluated on the scaled transverse sector. For $\partial_\theta^j V$ the weighted gradient bound follows from the Cartesian energy bound. The $L^2$ estimate follows by Poincaré in $\psi$.

Repeat the cutoff argument on nested strips decreasing in half-width from 2 to 1 for $\partial_w^i\partial_\theta^j V$ with $i+j\le n$, in the norm of the value and weighted gradient. For $i>0$ the $L^2$ norm used at the preceding step is controlled by the $w$ component of the preceding weighted gradient. The commutators satisfy the same sum as (A2) with $i+j$ in place of $j$ by the binomial formula. For $i=0$ the uniform estimates have already been obtained. Thus the norms are at most $C(C_2 n)^{i+j}$. They include one unweighted $\psi$ derivative. Smoothness on each fixed strip has been established in Theorem E.

To recover all remaining derivatives write the equation as
$$
 \partial_\psi^2 V=\sum_{|\alpha|\le2,\ \alpha_\psi\le1}
                      a_\alpha\,\partial^\alpha V .
$$
The uniform analytic bounds on $a_\alpha$ follow from those of the coefficients, the lower bound on the pure $\psi$ coefficient and $r_*\le1$. The $L^2$ estimates on the inner strip for total order $k\le n$ and $\psi$ order $p$ are at most $C(C_3 n)^k D^p$. Indeed use induction in $p$ starting with $p\le1$. If $l$ derivatives hit a coefficient on the right, the field has order at most $k-l$ and $\psi$ order at most $p-1$. The binomial sum times the analytic derivative bound is at most $K_1(K_1 n)^l$. First choose $C_3$ large enough to sum the geometric series and then $D$ to absorb the resulting constant. Taking $n=k$ and allowing two additional orders for Sobolev embedding gives pointwise analytic-size bounds up to both sides, uniform in $w_0$.

The Taylor series in strip coordinates therefore give uniform neighborhoods across the straight faces. To return to physical variables, the inverse flattening divided by the physical radius differs from the identity in the transverse unit variables by $O(r)$ with uniform analytic bounds. This follows from the analytic implicit function theorem at $r=0$ after dividing by $r$, since $h=O(u^2)$. The changes in the logarithmic radius and angle are also analytic and $O(r)$. The extensions therefore agree on overlaps and give (A1). The equation persists by analyticity.

## 2. The characteristic function of the true field

There is a bounded holomorphic function $\mathcal W(z_1,z_2,\theta)$ on
$$
 S_0\times S_0\times\Theta_{d_0},\qquad
 S_0=S(0,L_0,r_0),\qquad \pi/4<L_0<\pi/2 ,                    \tag{A3}
$$
for sufficiently small $L_0-\pi/4,d_0,r_0>0$. It coincides on the real slice with the continuation in (A1), is symmetric in $z_1,z_2$ and has characteristic values
$$
 \mathcal W(z,0,\theta)=\mathcal W(0,z,\theta)=f(z,\theta),
                     \qquad f(0,\theta)=0 .
$$
At this stage the values at zero mean limits on smaller sectors and strips. We give the construction.

Expand (A1) in angular Fourier modes $\ell\in\mathbb Z$. In the enlarged real sector the coefficient $W_\ell$ obeys
$$
 \partial_{z_1}\partial_{z_2}W_\ell+q_\ell(z_1,z_2) W_\ell=0,
 \quad q_\ell(z_1,z_2)=\tfrac14
  \left(1+\frac{1/4-\ell^2}{(b+(z_1+z_2)/2)^2}\right).        \tag{A4}
$$
Here on the real slice the two derivatives are Wirtinger derivatives. The bound for $|W_\ell|+r|\nabla W_\ell|$ is $C e^{-c|\ell|}$ by the uniform strip. On the central real ray $z_1=z_2=r$ it is also $O(r^2)$ by Theorem E uniformly in $\ell$, so there it is at most $Cr e^{-c|\ell|/2}$.

For $\alpha,\beta\in S_0$ let $R(z_1,z_2;\alpha,\beta)$ solve (A4) with characteristic data $R(\alpha,z_2)=R(z_1,\beta)=1$. It is obtained by successive substitution in
$$
 R=1-\int_\alpha^{z_1}\int_\beta^{z_2} q_\ell R .
$$
The $j$th iterated term at radii at most $s$ is bounded by $(C(1+|\ell|)^2s^2)^j/(j!)^2$ by integration along segments. Hence $|R|\le e^{C(1+|\ell|)s}$, and $|\partial_{z_i} R|\le Cs(1+|\ell|)^2 e^{C(1+|\ell|)s}$ by the integral equation. The series is holomorphic in all four variables in a small polydisk.

Put $P=(\bar\beta,\beta)$, $Q=(\alpha,\bar\alpha)$. On the real slice define
$$
 \mathcal W_\ell(\alpha,\beta)=
 \tfrac12\{W_\ell(P)+W_\ell(Q)\}
 +\tfrac12\int_P^Q
 \{(R\,\partial_{z_1}W_\ell-W_\ell\,\partial_{z_1}R)\,dz_1
  -(R\,\partial_{z_2}W_\ell-W_\ell\,\partial_{z_2}R)\,dz_2\}.  \tag{A5}
$$
The integration path lies on the real slice in the sector. The one-form is closed by (A4), so the integral is path independent. Differentiation in $\bar\alpha$ gives zero since the endpoint contribution cancels the derivative of $W_\ell(Q)$ using $R=1$ and $\partial_{z_2}R=0$ at $Q$. The $\bar\beta$ cancellation uses the other characteristic at $P$. This proves holomorphy. Equality with $W_\ell$ when $\beta=\bar\alpha$ implies the complex PDE by uniqueness on the totally real slice, or directly by equating Taylor coefficients there. The same argument gives symmetry from $M$ evenness.

For estimates take angular arcs at the endpoint radii joining each to the positive axis and the central ray in between. The arcs have lengths $O(r)$ at their respective radii and the preceding improved estimate controls the radial integral. Equations (A4)–(A5) thus give $|\mathcal W_\ell|\le C e^{-c_1|\ell|}$ on taking $r_0$ smaller, with $c_1>0$. Along the central ray the endpoint value of (A5) at $\beta=0$ exists by the improved estimate and smooth dependence of $R$ on the endpoints. The corresponding data on both axes agree. Their common value tends to zero as $\alpha\downarrow0$ there. Summing the Fourier series gives the claimed holomorphic function and the limits along the positive real axis.

For nonradial limits, the functions $W_\ell$ and $r\nabla W_\ell$ at each fixed mode tend to zero on every closed angular subsector of the enlarged real sector. This follows by scaling $r$ on annuli and using the uniform analytic estimates of §1. Every subsequential limit in scaled variables is analytic, and zero on the interior real wedge by Theorem E. Therefore any arc joining a small endpoint to the central ray contributes $o(1)$ in (A5) at that mode. The exponential majorant permits summation on smaller angular strips. This proves the stated limits at zero.

Write
$$
 \mathcal L(z_1,z_2)
   =\tfrac14\left(1+\frac{\partial_\theta^2+1/4}
                               {(b+(z_1+z_2)/2)^2}\right).
$$
In particular $\mathcal W$ is the solution of the Goursat equation
$$
 \mathcal W(z_1,z_2)
   = f(z_1)+f(z_2)-
       \int_0^{z_1}\int_0^{z_2}\mathcal L(s,t)\mathcal W(s,t)
                            \,dt\,ds .                         \tag{A6}
$$
Here the angular argument is suppressed. Integrate (A4) with the just established limits to obtain this formula. Conversely, for bounded holomorphic $f$ on a sector times a strip, tending to zero at the vertex on smaller sets, (A6) defines the symmetric solution on the sector product after a small strip loss if the radius is sufficiently small. The Fourier construction for each mode has the same denominator $(j!)^2$ as for $R$. If the strip is narrowed by $\delta$, a radius $r_0\le c\delta$ suffices for summation on the narrower strip by the exponential bound. Uniqueness follows for each mode by iteration of the homogeneous integral equation. This construction also works in a full disk for holomorphic data at zero. Only the characteristic data, and not the norms of these reconstructed two-variable solutions, will be iterated.

## 3. The exact quarter-turn

Complexify the positive wall by
$$
 z=e^{i\pi/4}(u-ih(u,\theta)),\qquad
 g(z,\theta)=e^{-i\pi/4}(u+ih(u,\theta)).
$$
It is analytic with $g(z,\theta)=-iz+O(z^2)$. The inverse in $z$ is also analytic uniformly on a fixed disk and fixed angular strip. On smaller disks and strips
$$
 g_z\ne0,\qquad
 g_\theta/g_z=O(z^2),\qquad
 g^{-1}(\zeta,\theta)=i\zeta+O(\zeta^2).                     \tag{A7}
$$
The inverse corresponds to the reflected face by symmetry. The Dirichlet equality gives
$$
                \mathcal W(z,g(z,\theta),\theta)=0            \tag{A8}
$$
near the ray $\arg z=\pi/4$. Indeed both arguments are inside $S_0$ in a fixed angular band about that ray at small radius. For real $\theta$ the holomorphic function in $z$ is zero on the real parameter curve of the face. Continue first in $z$, then in $\theta$. This uses no presupposition about a buried wall.

We describe one rotation to the sector centered a quarter-turn clockwise. Let $S=S(\gamma,L,r_*)$ have $L$ in a fixed closed subinterval of $(\pi/4,\pi/2)$ containing all widths to be used. Suppose the bounded data $f$ are known on $S\times\Theta_d$, and their (A6) solution satisfies (A8) on the overlap about $\arg z=\gamma+\pi/4$. Take
$$
 Y(z,w,\theta)=\mathcal W(z,g(w,\theta),\theta)
$$
where both arguments are initially defined. At fixed second physical argument the angular derivative becomes
$$
       D_\theta=\partial_\theta-\frac{g_\theta(w,\theta)}
                                       {g_w(w,\theta)}\partial_w .
$$
Consequently
$$
 Y_{zw}=-\mathcal P(z,w) Y,\qquad
 \mathcal P(z,w)=\frac{g_w(w,\theta)}4
 \left(1+\frac{D_\theta^2+1/4}{(b+(z+g(w,\theta))/2)^2}\right).
$$
The fraction denotes multiplication by the reciprocal after applying the numerator. We have $Y(z,0)=f(z)$ and $Y(w,w)=0$ for $w$ in the overlap band. Integrating over the two independent segments gives
$$
 Y(z,w)=f(z)-f(w)+\mathcal K Y(z,w),\qquad
 \mathcal K Y(z,w)=-\int_0^w\int_w^z
                     \mathcal P(s,t)Y(s,t)\,ds\,dt .           \tag{A9}
$$
For $w$ in a slightly narrower overlap band, $g(t,\theta)$ stays in $S$ for the entire radial segment to $w$ by (A7). The lower bound on the $s$ integral is the **outer parameter $w$**, independent of $t$.

### Estimate for the integral operator

A narrowing by $\delta$ means decreasing the sector half-width and strip half-width by $\delta$ and multiplying the radial bound by $1-\delta$, where $0<\delta<\delta_0$ is small. Constants in what follows are uniform for all the rotated sectors. If $F$ is bounded holomorphic on $S\times S\times\Theta_d$, write $D(z,w)=|w|+|z-w|$. On a narrowing by $\delta$,
$$
 |\mathcal K^j F(z,w,\theta)|
 \le \|F\|_\infty
       \frac{(C j^2/\delta^2)^j}{(j!)^2}
                   |w|^j D(z,w)^j,\qquad j\ge1 .              \tag{A10}
$$
To see this, take $j$ successive intermediate domains with losses $\delta/j$ in the angular widths and $\delta r_*/j$ in the radius at each step. On the smaller domain Cauchy circles in $t$ of radius $c\delta |t|/j$ and in $\theta$ of radius $c\delta/j$ fit inside the preceding one. If $|t' - t|\le c\delta |t|/j$, then
$$
 |t'|\le(1+c\delta/j)|t|,\qquad
 D(s,t')\le(1+2c\delta/j) D(s,t).
$$
Thus the previous weight $|t|^l D(s,t)^l$ for $0\le l<j$ grows by at most a uniform factor on these circles. By (A7), in the expansion of $D_\theta^2$ the coefficients multiplying $\partial_t,\partial_t\partial_\theta$ are $O(|t|^2)$ and that multiplying $\partial_t^2$ is $O(|t|^4)$. All other coefficients are bounded. The resulting derivative cost of $\mathcal P$ is at most $C j^2/\delta^2$ times the previous weighted bound. The segments lie in the convex sector, and on them
$$
 D(s,t)=|t|+|s-t|
       \le |w|+|s-w|.
$$
The $t$ integration of $|t|^l$ gives $|w|^{l+1}/(l+1)$ and the $s$ integration of $(|w|+|s-w|)^l$ is at most $D(z,w)^{l+1}/(l+1)$. This proves (A10). Integrals touching zero are understood by a limit. Local uniform convergence there follows from the same bounds, and holomorphy follows by parameterizing the segments on fixed real intervals. The estimate uses both factorials. A one-variable Volterra estimate with a single factorial would not pay for the angular derivative.

Since $D\le3r_*$, the bound in (A10) is at most $\|F\|_\infty(C_4 r_*^2/\delta^2)^j$. For $r_*\le c_4\delta$ with sufficiently small $c_4$, the series
$$
 Y=\sum_{j\ge0}\mathcal K^j(f(z)-f(w))                         \tag{A11}
$$
defines a solution on the narrowed sector product, by local uniform convergence also of derivatives on smaller sets. Cauchy bounds on $t$ with radius proportional to $|t|$ and (A7) justify taking the operator through the sum even at the integrable endpoint. The limit $Y(0,w)$ exists. For each term its integrals admit that limit by the same bounds, and the zeroth term has it since $f(0)=0$. This gives the crucial estimate
$$
 |Y(0,w)+f(w)|\le C_5(r_*/\delta)^2\|f\|_\infty .              \tag{A12}
$$
The same proof with the radius restricted to a fixed multiple of $|w|$ shows the error is $O(|w|^2)$ on smaller sets for a fixed loss. In particular $Y(0,w)$ tends to zero at the vertex. For a bounded solution of (A9) on a product with the second variable restricted to a subband, the same estimate (A10) applies to the remainder after iteration on a narrower subband. Indeed the $t$ variable stays in that band and the $s$ variable stays in the full first sector. Hence (A11) agrees with the original solution wherever (A9) was obtained, initially on a narrower overlap band.

### Gluing and iteration

Choose the next sector $S'$ centered at $\gamma-\pi/2$, with slightly smaller radius and half-width. Define
$$
 f_{\rm new}(\zeta,\theta)
       =Y(0,g^{-1}(\zeta,\theta),\theta),\qquad \zeta\in S'.    \tag{A13}
$$
Here the inverse uses the argument sheet shifted by $+\pi/2$. The inclusion of $g^{-1}(S')$ in the narrowed old sector is assured by (A7) with an extra narrowing by $\delta$ if $r_*/\delta$ is small. The agreement on the overlap just proved gives $f_{\rm new}=f$ near the middle of $S\cap S'$, hence on the full common sector by the identity theorem. The next (A6) solution $\mathcal W_{\rm new}$ again satisfies (A8) near the upper overlap ray of $S'$.

We spell out that last step to avoid assuming a boundary identity on a new sheet. For $z,\zeta$ both in the common sector, the two (A6) solutions agree by identical characteristic values and the radial integral equation. On a smaller open portion there, $Y(z,g^{-1}(\zeta))$ also agrees with them by (A9)–(A11). For $z$ in the common sector the identity
$$
             \mathcal W_{\rm new}(z,\zeta)=Y(z,g^{-1}(\zeta))
$$
therefore continues in $\zeta$ over $S'$. In this assertion one uses $z$ in the narrowed old sector as well, so it lies in the domain of (A11). In particular for $z$ near the ray $\gamma-\pi/4$ and $\zeta=g(z)$, it gives zero by the diagonal condition in (A9). Equality on a uniform band about this ray follows by holomorphy since both arguments are interior by the fixed half-width margin over $\pi/4$. The argument holds first at each real $\theta$ and then on the smaller strip by the identity theorem. This proves the required input for the next turn. Counterclockwise turns follow by the same proof with $g^{-1}$ using the symmetry of the original $\mathcal W$.

For clarity on the domain losses, keep $L-\pi/4$ and $d$ bounded below by positive constants. One may use a fixed overlap band of half-width less than one fourth of the lower bound on $L-\pi/4$ and take $\delta$ less than one tenth of that band width. Reconstruction (A6) uses one strip loss $\delta$. Formula (A11) and comparison in the overlap use another narrowing by $\delta$ on that strip and sector or subband. The inverse substitution in (A13) and the next (A6) solution can use two further losses. Taking the next bounds $L-8\delta,d-8\delta,(1-8\delta)r_*$ leaves room for all these restrictions, provided $r_*/\delta$ is sufficiently small. In the comparison for $z$ one uses the interior part of the old sector containing the ray $\gamma-\pi/4$. It need not contain all points in the new sector. The next band is recovered anew as above. Only (A12) enters the bound propagated from one sector to the next. Thus it grows by at most the factor
$$
                       1+C_5(r_*/\delta)^2 .                 \tag{A14}
$$

For any positive integer $P$ use $\delta=\delta_1/P$ with $\delta_1$ sufficiently small and initial radius $r_*=r_1 P^{-2}$ with fixed small $r_1$. The losses through $P$ turns preserve a fixed positive strip, a half-width strictly larger than $\pi/4$ and a radius at least $r_*/2$. The product of the factors in (A14) is bounded independently of $P$. The two directions of continuation with increasing $P$ agree by uniqueness on shared sectors on the argument covering, since they start with the same $f$ and each successive overlap has interior. Consequently the lift
$$
      F(\lambda,\theta)=f(e^{-\lambda},\theta),
                 \quad \arg z=-\Im\lambda
$$
continues boundedly, on a fixed strip in $\theta$, to a domain including
$$
           \Re\lambda>D(1+\sqrt{|\Im\lambda|})                  \tag{A15}
$$
for some $D$. Indeed one can take $P$ of size $2+2|\Im\lambda|/\pi$, for which the required lower bound on $\Re\lambda$ from $r_*/2$ is only a constant plus $2\log P$. No single-valuedness in $z$ is used in this construction.

## 4. What absence of logarithms gives

Assume now that all the physical obstructions vanish. Write the resulting formal series from Theorem E as $\mathscr W(z_1,z_2,\theta)$, in homogeneous polynomials after the complex linear change of variables. Its formal characteristic series is $\mathscr f(z,\theta)=\mathscr W(z,0,\theta)$. We have the formal identities
$$
 \partial_{z_1}\partial_{z_2}\mathscr W=-\mathcal L\mathscr W,
 \qquad \mathscr W(z,g(z,\theta),\theta)=0 .                  \tag{A16}
$$
The second follows by analytic inversion of the wall parameter in its vanishing trace series. The corresponding equation with $g^{-1}$ follows from symmetry.

Each finite list of coefficients is holomorphic on some angular strip, possibly depending on the list. Indeed replace the graph and the flattened solution by their angular translates by a real parameter. The graph translates are analytic in every finite mixed norm. The Cartesian bound (A2) makes the translates of the pulled back solution analytic in $H^1$ on a smaller tube, by the Taylor remainder estimate for translations. Theorem E applied to this family shows that all coefficients through any prescribed finite order have analytic translates with values in $C^0(S^1)$. Evaluating at fixed real angles gives the claimed angular analyticity.

On any closed subsector strictly inside $|\arg z|<\pi/4$, $f$ has the pure-power asymptotic expansion $\mathscr f$ to arbitrary finite order, uniformly on a sufficiently small angular strip for that order. Here are details of the passage from the real slice. For an integer $n\ge2$ solve (A6) in a full disk with data the polynomial $\mathscr f_{\le n}$. The coefficient analyticity and the last assertion of §2 give an actual holomorphic solution there. By (A16) its Taylor polynomial through order $n$ agrees with $\mathscr W_{\le n}$, since the mixed coefficients are fixed recursively by integration and the two axis values. Subtract its real slice from $W$. For the difference of each Fourier mode, the value and radius times its first derivative are bounded both by $C_n r^{n+1/2}$ on the closed interior subsector by (E2), and by $C_n e^{-c_n|\ell|}$ there by (A1) and analyticity of the subtracted solution. Thus they are bounded by
$$
                 C_n r^{n/2+1/4} e^{-c_n|\ell|/2}.
$$
Apply (A5) to this difference with $\beta=0$ using just the ray to $\alpha=z$. The differentiated field costs one inverse radius inside an integrable radial power. The exponential kernel bound is absorbed by the Fourier exponential at sufficiently small radius, also allowing a small angular strip. We obtain
$$
         f(z,\theta)-\mathscr f_{\le n}(z,\theta)
                        =O_n(|z|^{n/2+1/4}).
$$
Taking $n$ large compared with a requested order and truncating gives that order, with the usual next-power remainder.

The same formal series propagates from a central subsector to a central subsector of each successive sector. For this assertion only a fixed finite number of turns is needed. To justify it, fix an order $m$ and apply (A11) with a fixed narrower sector about its central ray and a fixed smaller angular strip, chosen within the sets of the preceding asymptotic estimate. Each application of $\mathcal K$ raises total order by at least two. Indeed on input $O((|z|+|w|)^a)$, Cauchy circles as in (A10) with fixed margins give that same order after $\mathcal P$, because every $w$ derivative comes with at least one compensating factor of $w$. Both integrations then supply the two powers. For the infinite tail of (A11) use (A10) with the sector radius restricted to a fixed multiple of $\max(|z|,|w|)$. Starting at index $j_0$ this tail is $O((|z|+|w|)^{2j_0})$ for fixed $j_0$ as the radius tends to zero. In the finitely many earlier terms one may therefore substitute the expansion of $f$, Taylor expand the analytic coefficients of $\mathcal P$ and integrate the polynomials. The finitely many sector and strip losses for a fixed order can be chosen inside any positive available margin. This proves the asserted expansion for $Y$ up to any prescribed order, also at $z=0$ by the uniform estimates and limits.

Formally (A9) is uniquely solvable degree by degree since $\mathcal K$ raises the order. But $\mathscr W(z,g(w,\theta),\theta)$ satisfies that very equation by (A16). Therefore the series at $Y(0,w)$ is $\mathscr f(g(w,\theta),\theta)$. On applying (A13) we recover $\mathscr f$ on the new central subsector. All compositions are valid there by (A7) after shrinking the radius. This argument uses no convergence assumption on $\mathscr W$.

In particular after four clockwise turns the expansion is the same to every finite order. Both extensions are taken from the initial data by uniqueness, so on the positive ray, for real $\theta$,
$$
    F(x+2\pi i,\theta)-F(x,\theta)=O_m(e^{-m x})
           \qquad(x\longrightarrow+\infty)                   \tag{A17}
$$
for every integer $m$. It is enough that the constants and the radius threshold may depend on $m$. A merely formal choice of $f$ would not imply (A17) for the function constructed in §2.

## 5. Single-valuedness

Fix a real $\theta$. The left side of (A17), with $x$ replaced by $\lambda$, is bounded and holomorphic on (A15) with a larger $D$. Compose it with
$$
           \lambda=\mu+A\sqrt{1+\mu}+B,\qquad \Re\mu>0,
$$
using the principal square root and sufficiently large positive constants $A,B$. This maps the right half-plane inside that domain. In fact with $\sqrt{1+\mu}=s+it$ one has $|t|\le s$, $|\Im\mu|=2s|t|\le2s^2$, so $\sqrt{|\Im\lambda|}\le \sqrt2\,s+\sqrt{A s}$. Take $A$ large, then $B$ large, to obtain the inclusion. After division by a constant the composed function $H$ is bounded by one. On the positive real axis $H(x)=O_m(e^{-mx})$ for every $m$.

We include the elementary uniqueness argument, in the form of the half-plane slit estimate used in MT, normal-continuation. For $R>0$ put
$$
 b_R(\mu)=\int_1^2\log\left|\frac{\mu+Rt}{\mu-Rt}\right|dt .
$$
It is positive harmonic off the slit $[R,2R]$ in the half-plane, continuous up to the slit with a uniformly bounded value there, zero on the imaginary axis and tending to zero at infinity. These assertions follow by scaling and integrability of the one-dimensional logarithm at the slit. For any fixed $m$ and all sufficiently large $R$, the function $-\log|H|$ is at least $mR$ on $[R,2R]$ by the estimate with $m+1$. It is nonnegative superharmonic elsewhere, with value $+\infty$ permitted at zeros. Comparison on the slit half-plane gives
$$
              -\log|H(\mu)|\ge c\,m R\, b_R(\mu)
$$
with an absolute $c>0$. For example apply the minimum principle on bounded truncations and use the vanishing of the comparison function at infinity and the imaginary axis. At any fixed point of the half-plane $R b_R(\mu)\to2(\log 2)\Re\mu$. Let $R$ and then $m$ tend to infinity. This forces $H=0$ identically.

The identity theorem therefore gives zero one-turn difference on (A15) with the increased constant, first for every real $\theta$ and then on the fixed smaller complex strip. In particular the sectors over one complete turn and their overlap glue to a bounded single-valued holomorphic function of $z,\theta$ on a punctured disk times a strip. The singularity at $z=0$ is removable, also jointly by the contour formula, and its value is zero. The full-disk version of (A6) now gives a holomorphic solution in both characteristic variables and an angular strip. It agrees with the original one by the uniqueness of the characteristic construction. Restricting to the real slice and multiplying by $\sqrt{b/\rho}$ proves the analytic continuation of $Z$. The converse follows at once from the Taylor series of a real analytic continuation and uniqueness of finite expansions in powers and powers times logarithms.

## 6. The side forced on a matched material

In a physical mirror match $U_A-U_B$ is outgoing with zero far field. Rellich and interior continuation give equality on the connected $E$. The common total has zero trace on $M\Sigma$ from $A$, and on $\Sigma$ from $B$, hence on the whole Lipschitz boundary in the trace sense since the edge has surface measure zero. The common total therefore agrees with $Z$ by outgoing exterior Dirichlet uniqueness. It is smooth up to its own full wall. Its one-sided Taylor estimates on the interior sectors exclude a first nonzero logarithm of any finite degree, for example on the central ray where the cosine in (E5) equals one. Thus Theorem A applies. The extended field agrees with $U_A$ in the fluid side of a smaller tube by interior uniqueness, since that local side is connected to the common wedge. One may use a small rectangular graph collar in $u,a$ with a uniform top above both graphs. Hence the extended field has zero trace on the actual graph, including the buried side.

For clarity let $H(u,\theta)$ denote the actual smooth full wall and $h$ the analytic continuation of the positive graph on a connected strip $|u|<\epsilon$ about the edge. The analytic extension of $W$ has zero trace on $a=h$ by the real analytic identity theorem. It factors locally, and on a uniform smaller graph neighborhood, as
$$
          W(u,a,\theta)=(a-h(u,\theta))G(u,a,\theta)
$$
with $G$ real analytic, by integrating $\partial_a W$ along the segment from the graph. On the open set $D$ where $H\ne h$ we have $G(u,H,\theta)=0$. If $D$ is nonempty, the interior of the agreement set is a nonempty proper open subset of the connected strip since the positive arm is known. Take a relative boundary point of this interior. It is approached both by open agreement and by $D$. Thus all derivatives of $H-h$ are zero there, and all derivatives of $G(u,H,\theta)$ are zero there. The chain rule gives vanishing of every jet of the analytic function $G(u,h,\theta)$ at that point. By analyticity it is identically zero in a neighborhood. This gives zero Cauchy data for the field on an analytic open patch, forcing it to vanish identically, impossible for the physical unit incidence and an outgoing scattered field. Therefore $D$ is empty. No division by a leading pressure coefficient was used, including at angles where one or both phases vanish.

The proof relies on analytic coefficients of the actual exposed graph, not on having fixed finitely many graph coefficients or on the formal PC12 recursion alone. The normal-disk necessity for a smooth matched graph in MT does not by itself give the analytic input of Theorem A.


## B1. Scope and results

Use (E1), the axes $u,a$, reflection $M$, and the physical convention of Theorem E. Write $H_+$ for the positive arm. All real fields and pressures refer to the unit incident plane in the one-chamber geometry. The symbol $\Theta_d$ denotes the periodic strip $|\Im\theta|<d$.

**Proposition B.** The exterior calibration of Theorem S can be performed with the following stronger complex estimates. There are fixed $r_b>0$, $\epsilon>0$, $d>0$ with
$$
 0<|u|<r_b,\qquad |\arg u|<\pi/2+\epsilon,\qquad
                         \theta\in\Theta_d .                  \tag{B1}
$$
On this product $H_+$ is holomorphic and $H_+=O(|u|^2)$. It has its complete power asymptotics on smaller such products with all fixed-order differentiated estimates. This is a **fixed** angular strip through all scales. The positive motions can be made arbitrarily small in the sector norm of S9 on the fixed reference chart with this strip. At each finite step a smaller sector or strip may be used for estimates of an individual quantity, but there is no cumulative loss of the working strip.

**Theorem B.** For an actual exterior satisfying (B1) and the stated bounds, $W=\sqrt{\rho/b}\,Z$ extends as a solution to the entire real angular region
$$
 0<r<r_1,\qquad |\varphi|<3\pi/4+\epsilon_1                  \tag{B2}
$$
for some fixed $\epsilon_1,r_1>0$. The extension crosses both prospective buried tangent rays. In fact it comes from a holomorphic function of $z_1=t+ix,\ z_2=t-ix$ independently in the sectors (B2), with the same bound on each argument, and with $\theta$ in a fixed smaller strip. No monodromy assertion around a whole turn is required. The same extension statement and the leading estimate below use only (B1), $H_+=O(u^2)$ there, and the real smooth geometry, without requiring the higher complex asymptotics.

In (B2), locally uniformly on closed smaller angular sectors,
$$
     W=2c(\theta)ua+O(r^{5/2}),\qquad c=c_2,                  \tag{B3}
$$
with scaled derivatives. If all physical logarithms vanish and the full complex power asymptotics of the graph hold, then the same ordinary formal series as in E holds to all orders, with differentiable remainders, on (B2).

Suppose $\xi_0$ is a fixed complex number for which $\Re(\bar\xi_0 c(\theta))$ is strictly positive on the circle. This can be arranged in the construction by (O.4). For real small negative $u$ there is exactly one small-slope branch
$$
       a=H_-(u,\theta),\qquad
       \Re\big(\bar\xi_0 W(u,H_-(u,\theta),\theta)\big)=0 .     \tag{B4}
$$
It is real analytic there. Define the physical residual
$$
       \mathcal R(u,\theta)=
       \Im\big(\bar\xi_0 W(u,H_-(u,\theta),\theta)\big).          \tag{B5}
$$
A mirror match for **any** smooth completion of this exterior requires (B5) to vanish identically throughout that entire interval and circle. Under the all-order assumptions above, $\mathcal R$ is flat at $u=0$ and $H_-$ continues $H_+$ smoothly through zero. In that case vanishing of (B5) is also sufficient for local common zero traces on a negative collar with the correct seam jets. It does not by itself solve the global chamber problem.

The next chapter computes nonzero and compensable values of (B5) on actual exteriors. In particular (B5) is not just an alternative formulation of passing the edge Taylor tests.

## B3. A sector through both prospective negative faces

We now prove Theorem B. The following details on uniformity will be used for the physical calculation. We use §§1–3 of the analytic continuation chapter, in particular the Riemann formula (A5), the characteristic reconstruction (A6) and one application of (A9)–(A13) on each side. A priori analyticity of the graph through the vertex is not needed in those steps if we work in the sector of (B1). We give the required adaptations.

### Initial estimates using a polar chart

Parameterize the positive face by its real radius $r$ and angular coordinate $\theta$ as $\varphi=\alpha(r,\theta)$, with the reflected face at $-\alpha$. The relations are
$$
 r=u(1+(H_+/u)^2)^{1/2},\qquad
             \alpha=\pi/4-\arctan(H_+/u).
$$
They extend to a smaller product sector with angular half-width in $r$ still greater than $\pi/2$. This follows from the analytic inverse close to $u=r$ using $H_+=O(u^2)$ and Cauchy bounds on smaller sectors. Thus $\alpha-\pi/4=O(r)$ with analytic bounds after scaled derivatives. In the strip $w=-\log r$, use $\varphi=4\alpha(r,\theta)\psi/\pi$ with $|\psi|<\pi/4$.

Here is the angular energy argument independently of any shape variation. Put $l=4\alpha/\pi$. With original polar angle $\varphi=l\psi$ the derivatives at fixed remaining physical variables are represented by
$$
 \partial_r-(\psi l_r/l)\partial_\psi,\qquad
 (rl)^{-1}\partial_\psi,\qquad
 \partial_\theta-(\psi l_\theta/l)\partial_\psi .
$$
The density multiplier is $l$ against $r\,dr\,d\psi\,d\theta$ in the equation for $W$, with the smooth factor $\rho^{-2}$ in the angular energy. Relative to $D=(\partial_r,r^{-1}\partial_\psi,\partial_\theta)$ these coefficient matrices and the potential are uniformly bounded, have uniformly elliptic principal part on the real collar, and admit $\theta$ derivatives of size $\le K^{j+1}j!$ there, by the sector bounds on $l,1/l,r l_r,l_\theta$ and Cauchy's formula. The energy space of the pullback $V$ uses $D$ and the indicated polar measure. Face traces are zero. Circular difference quotients commute with $D$ and preserve those traces. Test each differentiated equation with the cutoff square times its differentiated solution. On the nested radial tubes of (A2) differentiation of the cutoff costs $C n$, while the $L^2$ norm at order $j$ is controlled by the preceding energy on the larger tube, since $\partial_\theta$ is a component of $D$. The matrix terms with $i$ derivatives on coefficients then contribute at most
$\binom ji K^{i+1}i! B_{j-i}$ times the sum of the localized new gradient norm and $CnB_{j-1}$ before absorption. The potential terms have the same bound. This proves (A2) here with the polar norm, first for difference quotients and then by weak limits (for quotients of order one on the equation already differentiated $j-1$ times one uses translation invariance of the underlying norm). No inner boundary term is involved, since these are cutoff tests in the original weak energy space via the bi-Lipschitz chart. Consequently the norms on a half collar satisfy $B_j\le C^{j+1}j!$ as in (A2). The translation series in $\theta$ converges in the energy space on a fixed strip, agrees with actual real translations by Taylor's remainder there and solves the translated equation by analytic continuation. Shrink that strip to retain uniform coercivity of the principal part.

For every unit strip far enough down the tube the equation has uniformly elliptic principal part in $(\partial_w,\partial_\psi,e^{-w_0}\partial_\theta)$ around $w=w_0$, and analytic bounds for all coefficients in the unweighted variables. In fact the physical polar measure contributes $e^{-2w}$ to the form, the radial and transverse angular gradient components contain $e^w$, and $e^{-w}/e^{-w_0}$ is uniformly bounded above and below. The new multiplier $4\alpha/\pi$ and its inverse and derivatives have uniform analytic bounds on these strips. After multiplying the physical equation by $r^2$ the form corresponding to (E9) has error coefficients $O(e^{-w})$, with all fixed scaled derivatives, by $\alpha-\pi/4=O(r)$. These observations apply as well at the complex angular translations, by smallness and accretivity.

The same energy and transverse estimates as in (E11) and the strip extraction (E12) through the weights $1/2,3/2,5/2$ apply. The energy inputs for angular derivatives are supplied by the translation argument. This gives (B3) in the real wedge with the scaled strip remainder, uniformly under small angular translations. In particular the $H^1$ norm on a scaled strip is $O(r^2)$ with any fixed number of angular derivatives. The proof of (A1) now gives analytic estimates of this size on angularly enlarged annuli, since the angular energy inputs have bounds $Cr^2 A^j j!$ by Cauchy estimates for those translations. More explicitly, in the tangential cutoff induction on nested strips the initial scaled energy on a larger strip at order zero and the initial pure angular estimates carry the same factor $r^2$, where $r$ here may be fixed at the center radius. The normal recursion and Taylor continuation in that proof retain this factor.

The same argument works for the order-$5/2$ remainder after subtracting a local holomorphic solution with just the degree-two characteristic polynomial as data in (A6). This solution has leading term $2cua$ and hence the two face traces of the difference are $O(r^3)$ with analytic estimates in strip variables. Subtract an equal-trace lift constant in $\psi$. Its scaled equation has source of analytic size $O(r^3)$ by two scaled differentiations. The energy and angular inputs for the new remainder are $O(r^{5/2})$ as just obtained. In the cutoff induction a source derivative of order $j$ adds at most $C r^3 A^j j!$ to the right side, and similarly in the normal recursion. Thus the same bounds and angular enlargement follow with the factor $r^{5/2}$. This proves the enlarged-sector estimates needed for (A5). In particular the physical sectors and angular strip can be taken uniform under the following controls.

* Use uniform bounds in (B1) and a uniform smaller collar, together with a uniform angular-translation disk for the energy estimates on that collar.
* For upper bounds on the extension it suffices to have the energy bounds of the angular translations there. The field estimates are linear in this energy bound. In a scaled equation with lower operator $\delta^2 L(\delta T)$ all the estimates still hold, since after those angular energy bounds have been supplied only transverse ellipticity and upper coefficient bounds are needed. For the weighted strip proof one can either use $\delta e^{-w_0}\partial_\theta$ in the energy for the scaled angular direction, or move the angular terms to the right in (E11). The strip $L^2$ bound comes from the zero-trace Poincaré inequality in $\psi$.

Under the higher power asymptotics, subtraction works at every compatible finite order $N$. Indeed the induction (E13)–(E14) in the polar chart uses only the full asymptotics to finite order with scaled bounds, the same ODEs in the physical angular variable, and the same zero-trace strip estimate. Thus it gives order $N+1/2$ for the remaining strip norm, also for the small complex angular translates. For this assertion one can first perform the induction retaining the logarithmic terms under translation. The coefficients are holomorphic in the translation on a smaller disk by the extraction limits (E12), and each vanishing log coefficient at real angles remains zero by the identity theorem. Subtract the local (A6) solution with polynomial characteristic data equal to that formal series through order $N$. Its Taylor polynomial agrees by the characteristic recursion, and its face traces are $O(r^{N+1})$ with analytic estimates in strip variables. Indeed each finite-order remainder bound on a slightly larger complex product sector gives factorial bounds of that same order by the Cauchy estimates in $(w,\theta)$. The preceding analytic lift argument gives $O(r^{N+1/2})$ for the remainder on an enlarged real sector. In this assertion the angles of enlargement can be made independent of $N$ if needed by using the fixed initial coefficient neighborhoods and bounds for the normalized order-$N$ analytic estimates, increasing the constant in front for each $N$. In more detail, a power $r^N$ on enlarged complex $w$ strips costs at most a fixed factor to the power $N$ on comparison with the real center radius. This changes the prefactor, not the factorial rate in derivative order. Likewise the strip estimates for any individual extracted coefficient as a function of angular translation hold on the same smaller disk, with a different prefactor. The polynomial characteristic reconstruction uses the same angular strip via (A6), at a common smaller disk radius. The induction on the differentiated equation can therefore use fixed strip widths for every finite $N$.

### One clockwise and one counterclockwise turn

Use (A5) on the enlarged sector. In the preceding remainder estimates the power can be kept exactly. Indeed the field difference after the local polynomial-data subtraction has size $O(r^{N+1/2})$ on the enlarged sector with a positive angular strip and one scaled derivative. Its Fourier coefficients obey this power times an exponential in the frequency by that strip. The radial integral with the inverse radius arising from an ordinary derivative is integrable and has the same final power, and angular arcs of length $O(r)$ have the same bound. The kernel exponential is absorbed after shrinking the radius. In particular $f(z,\theta)$ on the initial sector has leading term $c z^2/2$ with $O(|z|^{5/2})$ error and the higher expansion as applicable.

The analytic function $g$ of (A7) is now available on a sector centered at $\pi/4$ of half-width strictly greater than $\pi/2$, and $g^{-1}$ on its reflection. This is because the positive parameter curve is analytic on (B1) and differs from its linear part by $O(u^2)$ with scaled estimates. Thus $g$ is available on an initial sector centered at zero with half-width strictly greater than $\pi/4$, chosen inside the previous sector. The same holds for $g^{-1}$. All estimates needed for (A9)–(A13) hold there, since $g_\theta/g_z=O(z^2)$ and its first $z$ derivative is $O(z)$ by Cauchy on smaller sectors. Equality (A8) follows from the real wall as before. Use just one turn in each direction with small fixed losses. This gives bounded holomorphic data $f$ in (B2) with some $\epsilon_1>0$ and a smaller fixed angular strip. The characteristic formula (A6) reconstructs the function on the product of two such sectors. Even though the enlarged sector is no longer convex, radial segments from the vertex stay inside, which suffices for (A6) and its absolute estimates.

For the leading order, $Y(0,w)=-f(w)+O(w^4)$ in (A11) because $f=O(w^2)$ on disks of radius comparable to $|w|$ inside the sector. Composing with $g^{-1}(\zeta)=i\zeta+O(\zeta^2)$ preserves the leading coefficient and the $5/2$ remainder. Formula (A6) then proves (B3) through both turns. At any higher compatible order the proof of formal transport following (A16) applies unchanged. Only finitely many substitutions are needed at a given order. For each fixed truncation the Taylor expansions of $g,g^{-1}$ on the needed sectors are valid with the required remainders by (B1) and the stated higher asymptotics. This proves the full power expansion of the continuation. Cauchy estimates on smaller sectors give the differentiated versions.

The continuation on compact subsets of this punctured region depends locally real analytically on small reference perturbations in the norms of B2, even at the finite regularity used there. To justify this detail, the finite-norm inputs include bounded holomorphy with weight $|u|^2$ in the reference sector. The inverse graph parameter in (S3) and the inverse from radius to $u$ are holomorphic in a small complex ball of such perturbations on smaller product sectors by uniform contraction or Cauchy inversion. The angular variable is held fixed. The first-derivative smallness and the energy inversion hold on that ball. Use a fixed smooth extension of the polar pullback at the outer end of the collar, joining to the reference boundary parametrization as described next.

Both boundary parametrizations are analytic in the reference meridian variable on a fixed joining annulus lying within the sector collar. In fact both refer to (S3), one using the inverse of the new radius there and the other the inverse of the reference radius. Interpolate these two reference meridian labels by a fixed smooth cutoff on that annulus *before* evaluating (S3), keeping the azimuth. They stay in its holomorphic domain and are close in first derivatives. On the real wall this is precisely a reparametrization of the displaced face. Extend the resulting boundary displacements by smooth tubular extensions on the joining annulus. One may correct a preliminary interpolation of the interior maps by extension of the difference in their face values there. This yields the exact polar chart on the inner collar, the reference extension outside and an analytic dependence of the weak coefficients on the finite-norm perturbation. Localize the angular translation inside the exact polar chart.

All analytic estimates in the initial strip proof hold for this complexified parameter family by uniform accretivity, and the Taylor continuation in $(w,\psi,\theta)$ is analytic in parameters by local uniform convergence. The passage from these variables to the physical ones on expanded annuli uses the analytic inverse for the angular multiplier $\alpha$. Identities such as the physical PDE persist from real parameters. Equations (A5), (A6) and the uniformly convergent series (A11)–(A13) therefore give analytic dependence on every smaller compact product, also for any fixed number of derivatives. These assertions for finite-norm input require only the leading bounds and their analytic strip estimates. No assumptions on higher regularity of a hypothetical chamber are involved.

## B4. The negative graph

Set $a=u z$ for real negative $u$, with $|z|$ small here. Then $z_1,z_2$ in the complexified coordinates are close to the rays of arguments $-3\pi/4,3\pi/4$, respectively, and stay inside the two sectors for complex $u$ in a small angular neighborhood of the negative ray and small complex $z$. With $F=\Re(\bar\xi_0 W)$ on the real slice, use its holomorphic continuation in these local variables by conjugation of the reflected arguments. Equation (B3) gives
$$
      u^{-2}F(u,uz,\theta)
        =2\Re(\bar\xi_0 c(\theta))\,z+O(|u|^{1/2})             \tag{B6}
$$
also with fixed scaled derivatives. Here on complex angles the real part of the coefficient is continued by $\#$. The coefficient stays away from zero on a fixed smaller strip. The analytic implicit equation, or Rouché on a fixed small $z$ disk and uniqueness of the simple root, gives the unique graph of (B4). It satisfies
$$
 |H_-|\le C|u|^{3/2},\qquad
 |\partial_u H_-|\le C|u|^{1/2},\qquad
 |\partial_\theta H_-|\le C|u|^{3/2}.                         \tag{B7}
$$
The derivative estimates follow by Cauchy on the smaller product sectors. Uniformly positive leading projection and the controls of B3 give a uniform interval for (B6)–(B7). The residual values at fixed points of this interval are real analytic functions of the reference displacements just described.

Under all-order compatibility the formal trace vanishes on the full power series of $H_+$, with both phases. The coefficient of $z$ in (B6) is invertible. Hence the root $H_-$ has exactly the same Taylor coefficients as $H_+$ to every finite order. Indeed substitute the corresponding truncation in (B6), use the order of its residual and the uniform lower bound on the derivative, and differentiate the error by Cauchy on smaller sectors. This gives smooth joining at zero. Substitution in the other real equation proves flatness of $\mathcal R$. The use of the fixed physical phase in (B4) is legitimate since the two plane-wave quadratures are evaluated in the same actual field.

If a smooth matching buried wall exists, $U_A$ agrees with $Z$ on $E$. In the real region (B2) it therefore agrees with its continuation wherever one can reach the point from $E$ through that region inside $G_A$. This includes the fluid side of the actual negative graph near zero. Indeed for fixed small meridional radius the true smooth graph of $A$ cuts the transverse circle at just two points near the positive and negative tangent rays of that graph, by the inverse function theorem on its two arms. The connected angular interval on its fluid side includes the positive diagonal and lies in (B2) at small radii because the negative ray is strictly inside the enlarged sector. Thus its trace from that interval is the actual zero trace. The graph has slope tending to zero and so must agree with (B4) on a sufficiently small negative interval. Both phases vanish there. By real analyticity along the negative interval, $\mathcal R$ must vanish on the entire interval of (B4), regardless of how far the proposed buried wall itself stays in the continuation tube. This proves the test.

Conversely, under the all-order assumptions, if (B5) vanishes then both traces vanish on the smoothly joined collar just constructed. This statement is a local consequence of the actual continuation and the unique first-phase graph. It says nothing about reaching the remote part of the chamber or maintaining regularity of the continuation there. In particular a zero at finitely many negative arguments does not imply the test.
## G2. Wider sectors and two turns

Work on the argument covering near $u=0$ and strengthen the holomorphic sectors used in S and B to half-width $\pi+\epsilon$, with a fixed small $\epsilon>0$, rather than only $\pi/2+\epsilon$. The change is explicit. Replace the smoothing scalar of (S2) by $E_x=\exp(-x^{-1/3})$, the function in (S5) by
$$
 \zeta_*(s)=\exp(-s^{1/3}\exp(-s^{-1/3})),
$$
and the rapidly decreasing factor in (S10) by
$$
                       \chi_*(s)=\exp(-s^{1/3}-s^{-1/3}).
$$
The full pulse profile there is still $(a_0+a_2s^2)\chi_*(s)$ with the two exact real moments of (P.1). Use the branches given by the real positive ray. All these factors are holomorphic on sectors of half-width strictly below $3\pi/2$ and have the same sector estimates with cube roots. In particular $\Re(s^{\pm1/3})$ is bounded below by a positive constant times $|s|^{\pm1/3}$ on any fixed smaller closed sector. In (S2) the square roots for $\rho_*$ and $U_*$ near the seam are the ones obtained by expanding about the nonzero real-axis leading terms, after factoring $u$ in the latter expression. Thus $U_*=u+\text{flat}$ on this wider covering sector with the same scaled estimates, now with exponential factor $\exp(-c|u|^{-1/3})$. For the open positive face at real points nothing changes concerning the signs or regularization at the axis.

Use $B\ge4$ in the frequency scales of (S5). The damping is now $\exp(-c(1+|l|)^{B/3}(|u|/\tau)^{1/3})$, which still absorbs the growth from the flat factor $(\rho/\rho_*)^{|l|}$ and the extra Cauchy disks after compensation by the Fourier coefficient bound on the fixed angular strip of B2. In the proof of (S7) the small-argument error has $\exp(-c(\eta_l/u)^{1/3})$ in absolute-value notation for positive $u$, again absorbing any fixed inverse powers of the ratio. All bounds (S7)–(S9) follow with the same polynomial powers. The pulse estimates use only exact real moments, rapid decay at both ends and the scaled derivative bounds, which persist. The sector norms and their derivative versions are taken on the argument covering, reserving a small margin exactly as in S and B. Thus the stronger sector is available in the same construction.

Now $g$ from (A7) is available in a sector about $\pi/4$ of half-width larger than $\pi$, and the same holds for $g^{-1}$ about $-\pi/4$. In addition to the first turn clockwise from the initial sector about zero, the whole input sector about $-\pi/2$ of half-width a little greater than $\pi/4$ fits in the domain of $g$. This permits a second clockwise turn by (A9)–(A14). Similarly the reflected inverse map permits two counterclockwise turns. Each step works on an individual convex sector. Use small fixed angular losses throughout. Consequently the independent complex characteristic variables admit the argument range
$$
             -5\pi/4-\epsilon_2 <\arg z_i<5\pi/4+\epsilon_2 ,
                    \qquad i=1,2,                             \tag{G2}
$$
at sufficiently small positive radii, with some $\epsilon_2>0$. The orders, bounds and parameter dependence of B3 hold also through this finite number of turns. As there, reconstruction (A6) uses radial segments within each sheet.

For $u<0$ and $a/u$ small, the physical-side arguments of $z_1=e^{i\pi/4}(u-ia)$ and $z_2=e^{-i\pi/4}(u+ia)$ are near $-3\pi/4,3\pi/4$ respectively. Denote by $W^\downarrow$ the evaluation with the second argument decreased by $2\pi$, and by $W^\uparrow$ that with the first increased by $2\pi$. The round evaluation changes both. We have the exact identity
$$
              W^{\rm round}=W^\downarrow+W^\uparrow-W .       \tag{G3}
$$
Indeed the characteristic solution (A6) is linear and additive in its two independent axis data, which vanish at zero. Comparing branches uses the same analytic coefficients and the same projected radial segments in each complex plane. Equivalently subtract the four integral equations, whose alternating sum has zero data and hence vanishes by uniqueness. The two separate branches have zero value along the clockwise and counterclockwise continuations, respectively, of the positive graph to negative $u$. Continue the Dirichlet identity along $u$ through angles $-\pi$ and $+\pi$, respectively. The characteristic arguments differ by $O(|u|)$ from their linear values and lie inside (G2) for this entire motion.

For orientation, if the round difference vanishes on an **open real region** of this overlap, then the edge does have an analytic continuation through zero. Indeed on the overlap the two arguments near $-3\pi/4,3\pi/4$ admit independent increases and decreases as above. By analytic uniqueness on the real slice the difference vanishes on a complex product near any open real patch, and hence on the connected product of the corresponding overlapping sectors at small radii. This uses the angular variable as well if the original patch has only a small interval of angles. Letting the second variable tend to zero shows that the characteristic data agree with the branch one turn above in their overlap. They now define a bounded single-valued function on a punctured disk, removable at zero. Formula (A6) gives the analytic solution. Conversely such an analytic continuation gives single-valuedness. Under the strictly positive fixed-phase leading projection, this also forces joint analyticity of the graph germ. Apply the analytic implicit function theorem to the projection of $u^{-2}W(u,uz,\theta)$ using its quadratic start and the simple root at $z=0$. In particular the local common negative zero condition follows in that case. This stronger open-region argument is distinct from a statement about a discrepancy measured only on a wall.



# From a common buried collar to single-valuedness at the circular edge

## M1. What the real two-phase test forces

Use E, A and B. Let $W=\sqrt{\rho/b}\,Z$ be the physical even exterior field. Use (E7) through order five, with all the actual logarithms absent. Use the wide-sector hypothesis of G2 on the positive arm, including its power asymptotics on smaller sectors with a fixed angular strip. For the proof it also suffices to assume directly the **conclusion** of G2 for the physical field with its power asymptotics in the characteristic variables. Suppose there is a constant $\xi_0\ne0$ such that
$$
 c_1=\Re(\bar\xi_0 c)>0,\qquad c_2=\Im(\bar\xi_0 c),\qquad
 \omega=c_1 c_2'-c_2 c_1'
$$
on the real circle, and $\omega$ has at least one simple real zero. Here $c$ is the degree-two amplitude of E. The indices $1,2$ in this chapter label real phases. In particular $c_2$ **in this chapter** denotes the second real component. Primes are angular derivatives. The hypotheses hold in the wide-sector version of the calibrated construction in G and R.

**Theorem M.** The following conditions are equivalent.

1. The residual $\mathcal R$ in (B5) vanishes on a nonempty open subset of the small connected negative collar.
2. Both real phases have single-valued, bounded holomorphic characteristic data on a full punctured disk times a fixed angular strip at the vertex. These agree with the original data on their initial sector.
3. The physical $W$ is real analytic across the circular edge.
4. The positive graph $H_+$ is real analytic at the circular edge.

Condition 1 means an open set of the surface, with both its coordinates free. By real analyticity in the open negative collar it gives the entire collar. Neither the selected common sites of G nor the infinitely many complete rings of R entail this condition.

In particular **any** genuinely nonanalytic positive germ satisfying these hypotheses rules out a match for **every** choice of smooth buried completion. It is enough that the positive germ fail to be jointly analytic at one point of the edge. No lower bound on the size of a real residual at an individual site enters this criterion. Conversely, in the analytic case all the actual log conditions suffice for a common local negative wall, namely the unique continuation of that germ. They do not ensure that it closes into a global physical chamber.

Only the implication from 1 to 2 needs a substantial new argument. We prove it below. The difficulty is that the physical residual of B, even if flat to every order, can be nonzero. Also a single zero wall need not transmit both phases after a turn. We use **two** real zero walls together with a simple angular zero of $\omega$. The proof derives a transport equation for a primitive of the exact one-turn difference. Its higher angular derivatives obey a cancellation estimate in the radial integral kernel. We give that estimate and the uniqueness argument for flat solutions explicitly.

## M2. The two exact graph identities

Let $z=t+ix$, $w=t-ix$ denote independent complex variables in this chapter. The Cartesian axial coordinate does not occur as a free variable in the proof. Let $W_1,W_2$ be the analytic continuations of the real and imaginary parts of $\bar\xi_0 W$ on the real slice. Thus no pointwise real or imaginary part is taken after complexification. The domains and the equation are invariant under complex conjugation with interchange of $z,w$, and both components are even under $z,w$ interchange. Equations (A6), (G2) give
$$
 \begin{split}
 W_i(z,w)&=f_i(z)+f_i(w)-
     \int_0^z\int_0^w L(s,h) W_i(s,h)\,dh\,ds,\\
 L(s,h)&=\alpha(s,h)\partial_\theta^2+\beta(s,h),\qquad
 \alpha=\frac{1}{4(b+(s+h)/2)^2},\qquad
 \beta=\tfrac14+\tfrac14\alpha .
 \end{split}                                                    \tag{M1}
$$
Each argument ranges over $(-5\pi/4-\epsilon,5\pi/4+\epsilon)$ on the covering for small radii, and $\theta$ belongs to a fixed strip. Angular strips and closed subsectors may always be narrowed by fixed positive margins. The same formal power series applies on different sheets. The data $f_i$ have zero constant term and admit these asymptotics by restriction to the characteristic axes as in B3. Substitution of the data into (M1) gives the corresponding two-variable bounds by the double Volterra estimate of (A6). In particular, writing $L_0=1+b^{-2}(\partial_\theta^2+1/4)$,
$$
 W_i=\tfrac12 c_i(z^2+w^2)
       -\tfrac1{24}(L_0 c_i)zw(z^2+w^2)
       +h_3 c_i(z^4+w^4)+O((|z|+|w|)^5),                      \tag{M2}
$$
where $h_3=1/(4b^2)$. This follows from (E1) and the side condition through degree four. In particular the coefficient of $zw(z^2+w^2)$ comes from integrating the full $L(0,0)$ against the quadratic term.

Consider a small convex sector of the plane about the **negative real** $z$-ray, and use the two lifts with arguments near $-\pi$ and $+\pi$, called low and high respectively. For each lift there are simple roots of $W_1$ on the two $w$-sectors near $+iz$ and $-iz$. Use the $w$ arguments near $-\pi/2$ and $+\pi/2$ respectively for both lifts. In detail, divide $W_1(z,zv)$ by $z^2$. Its leading expression $\frac12 c_1(1+v^2)$ is uniformly simple at $v=\pm i$ on a smaller angular strip. The analytic implicit function theorem or Rouché's theorem on fixed small disks gives the two root graphs $w=\pm iz+O(z^3)$. Their expansions on the two lifts coincide to every algebraic order by (M1)–(M2) and implicit substitution.

**Both** roots on **both** lifts are common roots of the two phases. To check the continuation, fix a lifted difference $\delta$ of arguments near which the graph is taken. The possible center differences on the four lifts just used are
$$
                  \delta=\pi/2,\ 3\pi/2,\ -3\pi/2,\ -\pi/2.
$$
Use the connected interval in $\arg z$ joining the indicated lift to $-\delta/2$, with fixed small margins. Both $\arg z$ and $\arg z+\delta$ stay strictly inside the sectors of (M1). At the real-slice end one has a physical common arm near $\arg z=-\delta/2$, by the exposed Dirichlet conditions for the two smaller differences and by condition 1 and evenness for the other two. For fixed real $\theta$, the holomorphic restriction of $W_2$ to the graph vanishes along that arm and hence identically. Continue next in $\theta$.

Write $g_\pm(z,\theta)$ for the two high root graphs. Near each low root the quotient $W_{2,\rm low}/W_{1,\rm low}$ extends holomorphically by cancellation of that simple root. Let $m_\pm$ be its value at $w=g_\pm$. These values are well-defined even where the two lifts' roots coincide, and
$$
 m_\pm=m\mp\frac{i z^2\omega'}{12b^2 c_1^2}+O(z^3),
 \qquad m=\frac{c_2}{c_1},\qquad m'=\frac{\omega}{c_1^2}.       \tag{M3}
$$
Indeed the quotient at the low root is the ratio of the $w$ derivatives there. By (M2) the derivative of component $i$ divided by $w$ at that root is
$$
       c_i\mp i z^2 (L_0 c_i)/12-4h_3 c_i z^2+O(z^3).
$$
The displacements of the roots are flat. The quotient is uniformly bounded on smaller fixed disks in $v$ by simple division, so these displacements do not affect the displayed orders. All bounds hold with any fixed number of angular derivatives upon narrowing the strip. In particular $\partial_z m_\pm=O(z)$ by Cauchy estimates.

Take the differences between the high and low lifts in **$z$ alone**, with $w$ fixed. Write $d_i=f_{i,\rm high}-f_{i,\rm low}$, $D_i=W_{i,\rm high}-W_{i,\rm low}$. Each $d_i$ is flat in this $z$-sector with angular strip bounds. The common $f_i(w)$ cancels in (M1), so $D_i$ extends in $w$ to a full disk about zero by (A6) with zero data on $z=0$. In particular
$$
 \partial_w D_i=A(w)D_i,\qquad
 (A(w)v)(z)=-\int_0^z L(s,w)v(s)\,ds,\qquad D_i(z,0)=d_i(z).
                                                                    \tag{M4}
$$
Every radial integral below is along the straight segment with limiting value at zero. The graph identities just proved give the exact linear constraints
$$
             D_2(z,g_\pm)=m_\pm(z)D_1(z,g_\pm).                \tag{M5}
$$
Suppressing the $\theta$ argument in evaluations does not suppress its differentiation in (M4).

## M3. Propagation of a multiplier specified on a graph

Fix one graph $g=g_\pm$ and put $m_g=m_\pm$. Consider a variable operator
$$
 (M_g(w)v)(z)=m_g(z)v(z)+\int_0^z K(z,s,w)v(s)\,ds              \tag{M6}
$$
where $K$ acts by angular differentiation with coefficients on the left. We seek
$$
            \partial_w M_g=[A,M_g],\qquad K(z,s,g(z))=0 .
$$
In the terminal condition evaluation in $w$ is **after** differentiation of the input, without differentiating the substituted graph. For the kernel recursion write
$$
 \begin{split}
 K&=\sum_{j\ge1} K^{[j]},\qquad
 K^{[j]}=\sum_{l=0}^{2j} K_{jl}(z,s,w,\theta)\partial_\theta^l,\\
 K^{[1]}&=\int_{g(z)}^w\left[
   (m_g(z)-m_g(s))L(s,h)
    -2\alpha(s,h)m_{g,\theta}(s)\partial_\theta
    -\alpha(s,h)m_{g,\theta\theta}(s)\right]dh,\\
 K^{[j+1]}&=\int_{g(z)}^w\int_s^z
   [K^{[j]}(z,t,h)L(s,h)-L(t,h)K^{[j]}(t,s,h)]\,dt\,dh .
 \end{split}                                                     \tag{M7}
$$
Here and below $g(z)$ and $m_g(s)$ include their angular dependence. These are ordinary compositions of differential operators in $\theta$ at fixed $h$. The recursion follows by the product rule and interchange on the triangular radial domain. In particular no derivative of a kernel coefficient containing $g$ is dropped.

### Kernel estimates

Use a fixed sufficiently small convex sector about the negative ray and a fixed smaller strip. For $z$ in that sector with $|z|=r$ sufficiently small, $s$ between $0$ and $z$, $|w|\le C_0r$, and $h_*=|z-s|/r$, we claim
$$
 |K_{jl}|\le \frac{C^j}{l!}\,r^{2j-1}
                  h_*^{\max(j-1,l-1)} .                         \tag{M8}
$$
Here $C_0$ can be taken to be any fixed sufficiently large constant with adjusted $C$ and radius. Estimates for $0<|s|<r$ after one $\partial_s$ cost an additional $C^j/\min(|s|,|z-s|)$, which can be absorbed by enlarging the exponential constant except for the denominator. For $j=1$ we also have at $w=0$, writing $\alpha_0=1/(4b^2)$,
$$
 \begin{split}
 K_{12}&=O(r^2|z-s|),\\
 K_{11}&=\pm 2i\alpha_0 m' z+O(r^2),\\
 K_{10}&=\pm i\alpha_0 m'' z+O(r^2).
 \end{split}                                                     \tag{M9}
$$
The last two remainders after $\partial_s$ are bounded by $Cr^2/|s|$. The first bound follows from $\partial_s m_g(s)=O(s)$. The other two are immediate from (M7), with the signs referring to $g_\pm$. The derivative bound for the remainders follows by Cauchy's inequality on disks of radius comparable to $|s|$, since their size estimate holds for all $s$ in the slightly larger sector of radius $2r$.

Here is a proof of (M8). It is important that the exponent at order $l$ can be as large as $l-1$. Estimating the two highest-order terms separately without a cancellation would lose this property.

Fix a terminal index $N\ge1$. Use nested convex $z,s$ sectors with radii between $2R$ and $R$, with angular widths shrunk by equal steps of order $1/N$ through a fixed margin. Use the same narrowing scheme for the strip in $\theta$. Take $|w|\le C_0 R$ throughout with $C_0$ large enough to contain $g(z)$ on all these sets. In this proof $z,s$ can be arbitrary nonzero points in the same sector and the $t$ integrals are on their segment. Set
$$
 \Delta=|z-s|,\qquad \mu=\min_{t\in[s,z]}|t|,\qquad
 \eta=\min(1,\Delta/\mu),\qquad
 \Lambda=R+|w-g(z)|+C_1\Delta .
$$
The graph has bounded $z$ derivative on the chosen sets, and $C_1$ exceeds that bound. We show for $1\le n\le N$ on the corresponding sets that
$$
 |K_{nl}|
 \le C^n N^{2n-l}\frac{N^{n-1}}{(n-1)!}\,
       \frac{\Lambda^n \Delta^{n-1}}{n!(n-1)!}\,
       \eta^{(l-n)_+} .                                          \tag{M10}
$$
Vanishing powers on the diagonal are interpreted by continuity, with zeroth power one. The first line of the recursion at $n=1$ has the claim by boundedness of $m_g$, its first two angular derivatives and the estimate on its radial derivative.

In either term of the recursion, a subsegment has $\eta_{\rm sub}\le\eta$, and at the integration point $h$ the new $\Lambda$ is bounded by $R+|h-g(z)|+C_1\Delta$. Thus integration of that $n$-th power from $g(z)$ to $w$ costs at most $\Lambda^{n+1}/(n+1)$. Integration of the $(n-1)$-st power of a subgap along the segment costs $\Delta^n/n$. For a term that adds $p=0$ or $1$ to the order of differentiation of the input, the product rule costs at most $C N^{2-p}$ by Cauchy's inequality in $\theta$. Indeed the graph changes by at most $C R/N$ on those Cauchy disks, so the $n$-th power of $\Lambda$ increases by at most a fixed factor. The $\eta$ exponent needed for the new order is no larger than the old exponent. These bounds prove the desired step for these terms, using $N/n\ge1$ for the extra factor in (M10).

For $p=2$ no angular derivative hits a coefficient. The same direct bound suffices when $\Delta\ge\mu$, as then $\eta=1$. When $\Delta<\mu$ we must gain one power of $\eta$. Reflect $t\mapsto z+s-t$ in the first term of the inner integral in (M7). For a fixed old order $l$ the difference now reads
$$
       \alpha(s,h)K_{nl}(z,z+s-t,h)
         -\alpha(t,h)K_{nl}(t,s,h).                             \tag{M11}
$$
The two pairs have the **same gap** $t-s$. Interpolate by simultaneous translation of the two variables by $z-t$. Every intermediate pair bounds a subsegment of $[s,z]$ of the same length $|t-s|$. Its $\Lambda$ is bounded by $R+|h-g(z)|+C_1\Delta$, since the displacement of its first endpoint from $z$ plus the new gap is at most $\Delta$. For the derivative in the translation direction take a complex Cauchy disk of radius $c\mu/N$, staying within the preceding domain. This leaves the gap unchanged and changes $\mu_{\rm sub}$ by at most a fraction $c/N$ and $\Lambda$ by at most $C R/N$. Thus in the estimate for the difference of the kernel values the previous bound with this common gap is multiplied by at most $C N |z-t|/\mu$. Since
$$
 \int_{[s,z]} |z-t|\,|t-s|^{n-1}|dt|
                       =\frac{\Delta^{n+1}}{n(n+1)},
$$
the additional cost relative to the usual radial integral is at most $C (N/n)\eta$. The remaining difference of the two $\alpha$'s costs $C\Delta\le C\eta$ on the small domain. This proves the step $p=2$, with exactly the available ratio $N/n$ and the necessary extra power of $\eta$. Only a bounded number of terms enter each new order. This completes (M10).

Put $N=n=j$. Elementary factorial bounds give
$$
 \frac{j^{j-1}}{(j-1)!}\le C^j,\qquad
 \frac{j^{2j-l}}{j!(j-1)!}\le C^j/l!,\qquad 0\le l\le2j .
$$
Use $R$ comparable to $|z|$ and large enough to include $|s|$ and small relative disks about it. For $\Delta<|z|/2$ one has $\mu\ge |z|/2$. Otherwise $\Delta/R$ is bounded below. Hence (M10) gives (M8), including on $s$ disks of radius a fixed small multiple of $\min(|s|,|z-s|)$ with an enlarged constant. The asserted derivative estimates follow. For general $|z|,|s|\le R$, (M10) without the $\eta$ gain gives the simpler bound $C^j R^{2j-1}/l!$.

### Validity of the propagated multiplier

On inputs bounded and holomorphic in a fixed angular strip the last simpler estimate sums on a smaller strip for sufficiently small $R$. Indeed the $l!$ from the angular derivative cancels, and the strip loss to the power $-l$ is at most exponential in $j$. Use positive intermediate margins to differentiate the sum and to apply $A$ on either side. Thus rearranging (M7) gives the claimed commutator on such inputs. In particular $V=D_2-M_g(w)D_1$ satisfies $\partial_w V=A(w)V$ on a slightly smaller strip and $V(z,g(z))=0$ by (M5). We verify uniqueness here to account for the variable terminal graph.

In $|z|<R$, $|w|<C_0 R$ the function $V$ is bounded and
$$
 V(z,w)=-\int_{g(z)}^w\int_0^z L(t,h)V(t,h)\,dt\,dh.
$$
Set $\Lambda_*=R+|w-g(z)|+C_1|z|$. For each $N$ apply this equality $N$ times with angular strip margins of size $c/N$. After $n\le N$ applications the upper bound starting from the uniform bound $B_0$ is
$$
 B_0\,(C N^2)^n\,|z|^n\Lambda_*^n/(n!)^2 .
$$
For the induction the Cauchy cost is $CN^2$, with changes of $g$ of size $O(R/N)$ inside the weight. On $t\in[0,z]$ the weight at $(t,h)$ is at most $R+|h-g(z)|+C_1|z|$. This supplies one factorial in $h$ and one in $t$. At $n=N$ the bound tends to zero for sufficiently small fixed $R$, by $N^N/N!\le e^N$. We have proved $D_2=M_g(w)D_1$ for both graphs. At $w=0$ they therefore give
$$
  (m_+-m_-)d_1(z)
       +\int_0^z [K_+(z,s,0)-K_-(z,s,0)]d_1(s)\,ds=0.          \tag{M12}
$$
This identity is exact and uses the evolution of the **same** characteristic difference in the two graph equations.

## M4. The transport equation and its error bounds

Define the flat primitive
$$
             I(z,\theta)=\int_0^z \frac{d_1(s,\theta)}{c_1(\theta)}\,ds .
$$
The strip is chosen such that $c_1$ stays nonzero. Multiply (M12) by $6 i b^2 c_1/z$. By (M3) its first term is $(\omega'+O(z))z I_z$. The contribution from the displayed leading terms of $K_{11}$ and $K_{10}$ in (M9) is
$$
       -3 c_1(2m'\partial_\theta+m'')(c_1 I)
             =-3\omega'I-6\omega I_\theta .
$$
In particular the $I$ term uses the derivative of $c_1^2m'$ and cannot be discarded. Let $\theta_*$ be a simple zero of $\omega$. On a complex disk about that point divide by the exact coefficient $\omega'+O(z)$, which is bounded away from zero. Transfer the resulting errors in the two displayed lower terms to the other side. Use the local analytic coordinate $y=\omega(\theta)$ on a disk about zero with inverse $\theta(y)$. On the negative $z$-ray put
$$
 z=-e^{-\tau},\qquad r=e^{-\tau},\qquad F(\tau,y)=I(z,\theta(y)).
$$
Then for all sufficiently large real $\tau$,
$$
         F_\tau+3F+6y F_y=\mathcal E(\tau,y).                  \tag{M13}
$$

We specify the bounds on $\mathcal E$. Its signs will not matter. There are local terms with coefficients $O(r)$ multiplying $I$ and $I_\theta$ at $z$. In addition it has the form of an integral
$$
 \int_0^1\sum_{l\ge0} e_l(z,\sigma,\theta)
       \frac{\partial_\theta^l(c_1 I(\sigma z,\theta))}{l!}
                                      \frac{d\sigma}{\sigma},
 \qquad \theta=\theta(y),                                       \tag{M14}
$$
where with $h_*=1-\sigma$ the uniform bounds are
$$
 |e_l|\le Cr\quad(l=0,1),\qquad
 |e_l|\le C^{l+1}r(\sqrt r\,h_*)^{l-2}\quad(l\ge2).              \tag{M15}
$$
These are bounds of holomorphic functions on a fixed complex disk, also for the local coefficients.

To see this, subtract the displayed leading terms of (M9), and integrate each remaining kernel by parts in $s$ using $d_1=c_1 I_s$. At zero there is no term by flatness. At $s=z$ (M8) leaves only $j=1$, $l=0,1$, giving local errors of size $O(r)$ after the factor $1/z$. In the integral put $s=\sigma z$. For $j=1$, $l=0,1$ use the derivative bound following (M9). For $j=1$, $l=2$ the improved bound on $K_{12}$ also holds on the relative disks, and after differentiation, the factor $1/z$ and conversion to $d\sigma/\sigma$ the coefficient is $O(r^2)$. For $j\ge2$ (M8) with one derivative gives a bound after factoring out $1/l!$ of
$$
      C^j r^{2j-2} h_*^{\max(j-1,l-1)-1}.
$$
For $l\ge2$, $2j-2\ge1+(l-2)/2$ whenever $j\ge2$ and $l\le2j$. Summing the resulting geometric tails proves (M15). These estimates and flatness justify the integrations and sums, for instance on strictly smaller angular disks.

## M5. Analytic estimates that rule out a flat difference

Here $\tau$ is a real variable tending to $+\infty$ and $\lambda$ denotes the log of an angular disk radius in the coordinate $y$. Expand $F(\tau,y)=\sum_{n\ge0} F_n(\tau)y^n$. For $j=0,1,2,3$ use the moments
$$
 T_j(\tau,\lambda)=\sum_{n\ge0}(1+n)^j |F_n(\tau)| e^{n\lambda}.
$$
Let $E_j$ be the corresponding moments for $\mathcal E$. Choose any nontrivial compact interval $[a_0,b_0]$ of log radii strictly within the analytic disk, with a fixed margin above $b_0$ on which all functions and coefficients used below are analytic. Every $T_j$ on a slightly enlarged interval decreases faster than every exponential by flatness and Cauchy bounds. The same holds for the differentiated inputs at any fixed order on smaller disks.

We first show, uniformly for $\lambda$ in the interval and a small enlargement, for $j=0,1$,
$$
 \begin{split}
 E_j(\tau,\lambda)\le C e^{-\tau}\bigg[ T_{j+1}(\tau,\lambda)
   +\int_\tau^\infty T_{j+2}\big(
          v,\lambda+C e^{-\tau/2}(1-e^{-(v-\tau)})\big)\,dv\bigg].
 \end{split}                                                     \tag{M16}
$$
To verify this, for a power series in $y$ let $\|\cdot\|_d$ be the sum of absolute coefficient values times $d^n$, $d=e^\lambda$. This norm is submultiplicative. The first moment is the sum of this norm and the norm after $y\partial_y$. Analytic coefficient bounds on a larger disk give the same bounds up to constants in both norms. For small complex $\zeta$ we have
$$
          \|\omega(\theta(y)+\zeta)\|_d\le d+C|\zeta|,
$$
since $\omega(\theta(y))=y$ and the $\zeta$ derivative has a uniform analytic bound on a larger disk. As $d$ is bounded below, the second $\zeta$ derivative of
$$
       c_1(\theta(y)+\zeta)\,\omega(\theta(y)+\zeta)^n
$$
has $j$-th moment at most $C(1+n)^{2+j}d^n\exp(C|\zeta|n)$ for $j=0,1$, by the product rule. For the $l$-th angular derivative with $l\ge2$ use Cauchy's formula for the remaining $l-2$ derivatives in $\zeta$ on a circle of radius $K\sqrt r\,h_*$. Take $K$ fixed large compared with the constant in (M15). For sufficiently large $\tau$ this fits in the reserved margin, and the sum over $l$ is geometric by (M15), including the factor $(l-2)!/l!$. For $l=0,1$ and the local terms use just the ordinary product rule at $\zeta=0$. Apply the estimates to each monomial of $F(v,y)$ with $v=\tau-\log\sigma$. This proves (M16).

The loss of radius and the two extra powers of the index inside the integral in (M16) require care. We next show
$$
                E_0(\tau,\lambda)\le C e^{-\tau} T_1(\tau,\lambda)
                \qquad (a_0\le\lambda\le b_0).                  \tag{M17}
$$
Fix $\tau,\lambda$ and choose the path
$$
 \lambda(s)=\lambda+\kappa(1-e^{-(s-\tau)/2}),\qquad s\ge\tau ,
$$
with a sufficiently small fixed $\kappa>0$ inside the margin. By (M13), coefficientwise absolute values give almost everywhere
$$
 \frac{d}{ds} T_1(s,\lambda(s))+c T_2(s,\lambda(s))
                         \le E_1(s,\lambda(s))                  \tag{M18}
$$
for some $c>0$, since $3+6n-\lambda'(s)n\ge c(1+n)$. These differentiations are valid by local absolute continuity, with sums controlled on any larger disk in the margin. At zeros of a complex coefficient the absolute-value inequality holds almost everywhere as well.

Integrate (M18) to infinity and apply (M16) at $(s,\lambda(s))$. The local error costs at most $C e^{-\tau}\int_\tau^\infty T_2(s,\lambda(s))ds$. For $v\ge s\ge\tau$,
$$
 \lambda(v)-\lambda(s)\ge
          (\kappa/2)e^{-(s-\tau)/2}(1-e^{-(v-s)}).
$$
For large enough $\tau$ this absorbs the radius shift in (M16) with at least half the displayed gap left. For $n\ge0$ and $v\ge\tau$,
$$
 \int_\tau^v e^{-s}(1+n)
    \exp\big[-c_0 n e^{-(s-\tau)/2}(1-e^{-(v-s)})\big]\,ds
                       \le C e^{-\tau}                         \tag{M19}
$$
for fixed $c_0>0$. Indeed on $v-s\ge1$ the substitution $q=e^{-(s-\tau)/2}$ bounds this integral divided by $e^{-\tau}$ by $2(1+n)\int_0^1 q e^{-c_2^* n q}\,dq$. On $v-s\le1$ put $q_0=e^{-(v-\tau)/2}$ and bound the corresponding contribution by
$$
      C(1+n) q_0^2\int_0^1 e^{-c_3^* n q_0 h}\,dh .
$$
Both expressions are uniformly bounded for positive constants $c_2^*,c_3^*$. By interchanging nonnegative sums and integrals, (M19) controls the integrated $T_3$ term by $C e^{-\tau}\int_\tau^\infty T_2(v,\lambda(v))dv$. Absorb both errors in the left side of (M18) after integration, using finiteness and the zero limit of $T_1$ at infinity. Thus
$$
             \int_\tau^\infty T_2(v,\lambda(v))\,dv
                      \le C T_1(\tau,\lambda).
$$
The same path dominates the shifted radius at $s=\tau$ in (M16), proving (M17).

Suppose $F$ is nonzero at some sufficiently large $\tau_0$ as a function of $y$. Until it next vanishes identically as a function of $y$, let
$$
                   P(\tau,\lambda)=\log T_0(\tau,\lambda).
$$
This function is increasing in the non-strict sense and convex in $\lambda$, by the positive sum of exponentials. The coefficient equations of (M13) in both directions for absolute values and (M17) imply for each fixed radius almost everywhere in $\tau$
$$
            |P_\tau+3+6P_\lambda|
                  \le \epsilon_\tau (1+P_\lambda),
                 \qquad \epsilon_\tau=C e^{-\tau}.              \tag{M20}
$$
In fact $T_1/T_0=1+P_\lambda$. Write
$$
      D(\tau)=P(\tau,b_0)-P(\tau,a_0)\ge0 .
$$
Take $\tau_0$ sufficiently large that $\epsilon_\tau<6$. By (M20) and convexity,
$$
 \begin{split}
 D' &\le -(6-\epsilon_\tau)P_\lambda(\tau,b_0)
               +(6+\epsilon_\tau)P_\lambda(\tau,a_0)+2\epsilon_\tau \\
    &\le 2\epsilon_\tau\left(1+\frac{D}{b_0-a_0}\right).
 \end{split}
$$
The error is integrable, hence $D$ stays bounded from this starting time. Consequently $P_\lambda(\tau,a_0)\le D/(b_0-a_0)$ is bounded. The lower bound on $P_\tau(\tau,a_0)$ in (M20) excludes a zero at any finite later time and implies a lower bound for $P(\tau,a_0)$ decreasing at most linearly as $\tau\to\infty$. This contradicts flatness. Therefore $F$ vanishes identically for all sufficiently large $\tau$.

## M6. Return to the physical wall

The identity theorem first in $z$ and then in $\theta$ now yields $I=0$ on a small sector and the connected angular strip. Thus $d_1=0$ and (M6) at $w=0$ gives $d_2=0$. The analytic data $f_i$ glue around the full punctured disk. They are bounded with a uniform strip and hence extend holomorphically across zero by the removable singularity theorem, also jointly by Cauchy's integral formula. This proves 1 implies 2. If one starts directly from condition 2, the stated boundedness on the entire punctured disk and a fixed angular strip gives removability by the same Cauchy argument. The values at the origin are zero by the initial sector asymptotics. Thus (A6) on the full disk proves 2 implies 3 without invoking condition 1.

Under 3, substitute $a=u v$ in the first phase and divide by $u^2$. The result is analytic with leading term $2c_1 v$. Its zero near $v=0$ is simple, uniformly in real $\theta$. Therefore the positive graph is analytic at the edge, proving 4. Under 4, Theorem A applies because the actual exterior is log-free. The analytic continuation of the graph through the edge is a common zero graph by the identity theorem. Its first-phase zero is (B4) on the negative side, proving 1.

This finishes the equivalence. In a physical mirror match (B5) must vanish by Theorem B, which uses the actual exterior and Cauchy uniqueness inside the adjacent fluid. The argument does not identify fields in hidden common fluid, does not select arbitrary corner amplitudes and does not assume a global continuation of the chamber field. It leaves open the analytic-germ case and geometries without the sector, leading-phase or simple-zero hypotheses.


# Multiplication and integration after characteristic propagation

## X1. The analytic algebra

This chapter supplies a local tool for continuing the physical field in the first characteristic coordinate when two simple common zero graphs are available. It concerns the equation
$$
      \partial_\zeta\partial_\eta U+
             \frac{\varepsilon}{(1-\varepsilon\zeta\eta)^2}
                                    \partial_y^2 U=0,           \tag{X1}
$$
where $\varepsilon$ can be complex. The scalar potential will be incorporated separately. The fractional-linear changes giving exactly (X1) for the principal operator are made in the application. No angular truncation is used.

For fixed positive $l,d$ and $0<A\le1$, use the Banach space $\mathcal B$ of power series in $\zeta,y$ with absolute coefficient norm and weights
$$
 \begin{split}
 W_{kn}&=l^k d^n B_{kn}(1+k+n)^4 S_k(A n^2)^2,\qquad
 B_{kn}=\max_{0\le t\le1/2}t^k(1-t)^n,\\
 S_k(x^2)&=\sum_{j\ge0}\frac{k! x^{2j}}{j!(k+j)!}.
 \end{split}                                                     \tag{X2}
$$
Use the convention $0^0=1$. Since $2^{-k-n}\le B_{kn}\le1$ and $1\le S_k(A n^2)\le e^{2\sqrt A n}$, the space embeds into holomorphic germs and contains all functions analytic on sufficiently larger disks. The weight $B_{kn}$ is submultiplicative by its definition. If $J$ denotes $\int_0^\zeta$, then
$$
                  \|J\|\le C l,\qquad
                  \|J\partial_y\|\le C l/d .                    \tag{X3}
$$
Indeed $S_{k+1}\le S_k$ at the same nonnegative argument, and
$B_{k+1,n-1}/B_{kn}\le C(k+1)/n$ for $n\ge1$. For $n\le2(k+1)$ the ratio is at most one by $t/(1-t)\le1$. For larger $n$ use the maximizing $t=(k+1)/(k+n)$ of the numerator.

For data $f(\zeta,y)$ denote by $T_\eta f$ the solution of (X1) with $U(\zeta,0)=f(\zeta)$ and $U(0,\eta)=f(0)$. We will use both $T_\eta$ and its formal inverse at fixed $\eta$, which are triangular with unit diagonal in $\zeta$. In particular $T_\eta$ commutes with $\partial_y$. The following is the multiplication statement. All constants may depend on $d,A$ when not specified otherwise.

**Theorem X.** For fixed $A,d$, there are constants $C_*,C$ independent of $l$ such that
$$
 f*_\eta g=T_\eta^{-1}\big((T_\eta f)(T_\eta g)\big)
   =\sum_{q\ge0}(\varepsilon\eta)^q P_q(f,g),\qquad P_0(f,g)=fg,
 \qquad
 \|P_q(f,g)\|_{\mathcal B}
       \le C(C_* l)^q\|f\|_{\mathcal B}\|g\|_{\mathcal B}.      \tag{X4}
$$
In particular, on every fixed bounded $\eta$ disk and for sufficiently small $|\varepsilon|l$ this defines an associative, commutative, unital, holomorphically varying multiplication on the **same** Banach space. Also $T_\eta^{-1} J T_\eta$ acts boundedly there, with norm $O(l)$, analytically in the same parameters after a possible further reduction. The analytic claims refer to the resulting operations, without asserting boundedness of $T_\eta$ or its inverse separately on this same space.

We prove (X4) first. The point is to control the cancellation of the highest angular derivatives in a product transported back from a **common** value of the second characteristic. Using unrelated second characteristics on the two factors would not give the formula below.

## X2. Exact coefficient formulas

For an angular exponential $e^{i\lambda y}$, with $\lambda$ complex, put
$$
 Q_j(\lambda)=\prod_{a=0}^{j-1}(\lambda^2-(a+1/2)^2+1/4),
 \qquad Q_0=1 .
$$
Thus $Q_j=\prod_{a<j}(\lambda^2-a(a+1))$. Define
$$
 F_{k,\lambda}(v)=
 \sum_{j\ge0}\frac{Q_j(\lambda)}{j!(k+1)_j}
                  \left(\frac v{1-v}\right)^j,                 \tag{X5}
$$
where $(x)_j=x(x+1)\cdots(x+j-1)$. Then
$$
 T_\eta(\zeta^k e^{i\lambda y})
   =\zeta^k e^{i\lambda y} F_{k,\lambda}(\varepsilon\zeta\eta).
$$
Indeed the equation for $F$ is
$v F''+(k+1)F'-\lambda^2 F/(1-v)^2=0$.
With $t=v/(1-v)$ the derivative terms after division by $(1+t)^2$ are $t(1+t)F_{tt}+(k+1+2t)F_t$, giving (X5).

We need the inverse coefficients, which use a **different** numerator in (X5). Write $p^{\underline h}=p(p-1)\cdots(p-h+1)$ and set
$$
 Q_0^*=1,\qquad Q_h^*(\lambda)=\lambda^2 Q_{h-1}(\lambda)\quad (h\ge1),
 \qquad
 G_{p,\lambda}(v)=
 \sum_{h=0}^p \frac{(-1)^h Q_h^*(\lambda)}{h!\,p^{\underline h}}
                   \left(\frac v{1-v}\right)^h .
$$
Then, for $0\le k\le p$,
$$
          [v^{p-k}] F_{k,\lambda}G_{p,\lambda}
                         =\mathbf 1_{\{k=p\}}.                 \tag{X6}
$$
Indeed $\partial_\eta T_\eta=-\varepsilon J (1-\varepsilon\zeta\eta)^{-2}
\partial_y^2 T_\eta$, with the displayed multiplication inside $J$. Thus if $G_j$ is the inverse coefficient from degree $p-j$ to $p$ with $(\varepsilon\eta)^j$ removed, differentiation of the inverse gives $G_0=1$ and
$$
          jG_j=-\lambda^2\sum_{a=0}^{j-1}
                       \frac{j-a}{p-a}G_a .
$$
For a fixed $j$ this recurrence is rational in $p$. For nonintegral $p$, the series $(1-v\partial_v/p)F_{-p,\lambda}$ has precisely that recurrence by the differential equation in (X5). Expanding $v\partial_v=t(1+t)\partial_t$ with $t=v/(1-v)$, its coefficient at $t^h$ has numerator
$(-1)^h(Q_h+h(h-1)Q_{h-1})=(-1)^h Q_h^*$ over $h!\,p^{\underline h}$ for $h\ge1$. Through degree $p$ the resulting expressions and the recurrence are regular at each positive integer $p$, proving (X6) also there. Degree zero is immediate.

For inputs $\zeta^{k_i} e^{i\lambda_i y}$, $i=1,2$, put $K=k_1+k_2$, $\lambda=\lambda_1+\lambda_2$. Their $P_q$ in (X4) is
$$
     \zeta^{K+q} e^{i\lambda y} C_q,\qquad
 C_q=[v^q] F_{k_1,\lambda_1} F_{k_2,\lambda_2} G_{K+q,\lambda}.
                                                                    \tag{X7}
$$
This follows by triangular inversion. In particular $C_q$ is a polynomial of total degree at most $2q$ in the two frequencies.

Define formal series
$$
 \mathcal P_\lambda(s)=\sum_{j\ge0}Q_j(\lambda)s^j/j!,\qquad
 \mathcal P_\lambda^*(s)=\sum_{h\ge0}Q_h^*(\lambda)s^h/h!.
$$
They will be used only to finite order. For $q\ge1$ the formula needed below is
$$
 \begin{split}
 A^q C_q
   &= k_1!k_2!\sum_{j=1}^q {q-1\choose j-1}\frac{A^{q-j}}{(K+j)!}
      [u^{k_1}s^j] (1+u)^K
       \mathcal P_{\lambda_1}\big(A(1+1/u)s\big)
       \mathcal P_{\lambda_2}\big(A(1+u)s\big)\\
   &\hspace{33mm}{}\cdot
       \left(\prod_{a=1}^{q-j}
           \left(1-\frac{s\partial_s}{K+j+a}\right)\right)
                                   \mathcal P_\lambda^*(-A s).
 \end{split}                                                       \tag{X8}
$$
The differential operator acts on the last factor alone. To verify it, first expand (X7) in $t=v/(1-v)$, using $[v^q] t^j={q-1\choose j-1}$ for $1\le j\le q$. If the three powers of $t$ are $a_1,a_2,h$ summing to $j$, the Laurent coefficient in $u$ is
$$
    [u^{k_1}](1+u)^K(1+1/u)^{a_1}(1+u)^{a_2}
       =\frac{(K+j-h)!}{(k_1+a_1)!(k_2+a_2)!}.
$$
The product of differential factors gives $(K+j)^{\underline h}/(K+q)^{\underline h}$, yielding exactly the three denominators of (X7). The coefficient in $s^j$ contributes $A^j$. The outside factor $A^{q-j}$ supplies the remaining degree of $A^q$.

## X3. A bound for the formal factors

Put $\delta=s\partial_s$ and $H=\delta\log\mathcal P_\lambda$. The recurrence for $Q_j$ gives
$$
   H=s\lambda^2-s(H^2+H+\delta H),\qquad
   \mathcal P_\lambda^*=\mathcal P_\lambda(1+sH).
$$
We use analytic representatives of these series **through degree $q$**. For $|s|(|\lambda|+q)\le c$ with $c$ an absolute small constant there are such representatives of the form
$$
 \exp\{\lambda\psi_q(\lambda s)+R_{\lambda,q}(s)\},
 \qquad
 \exp\{\lambda\psi_q(\lambda s)+R^*_{\lambda,q}(s)\},            \tag{X9}
$$
where $\psi_q$ is odd, with its first two derivatives uniformly bounded on this disk of arguments, and both remainders are bounded by an absolute constant.

Here are details justifying (X9) without a convergence claim for the full formal series. The coefficient $H_j$ obeys $H_1=\lambda^2$ and for $j\ge2$
$$
 H_j=-j H_{j-1}-\sum_{a+b=j-1,\ a,b\ge1} H_a H_b .
$$
Its possible top degree $j+1$ term comes from the quadratic recursion alone. It is $h_j\lambda^{j+1}$ where the generating series of $h_j$ solves $h(t)=t-t h(t)^2$, hence is odd and analytic near zero. For the other terms one has
$$
 |H_j-h_j\lambda^{j+1}|\le C^j (|\lambda|+j)^j .
$$
For instance, expand by the recurrence in ordered trees with unary and binary nodes and leaves. A node consumes one unit of $j$ and the tree has exactly $j$ nodes. A tree with $a$ unary nodes contributes at most $j^a|\lambda|^{j+1-a}$ since each leaf contributes $\lambda^2$. For $a\ge1$ this is bounded by $j(|\lambda|+j)^j$. There are at most $3^j$ such trees by the preorder list of arities. Integrate the truncation of $H$ using $\delta^{-1}$ on positive powers. The leading polynomial is as in (X9) with $\psi_q=\sum_{j\le q}h_j t^j/j$, and the remainder is bounded by a geometric sum. For the second representative multiply the first by $1+s\sum_{j=1}^q H_j s^j$. Its logarithm contributes a bounded analytic remainder for sufficiently small $c$ since $|s\sum H_j s^j|\le C(|s\lambda|^2+|s|)$. This proves (X9).

The key cancellation is the following. Take complex frequencies with $|\lambda_i|=n_i$ nonnegative integers. Set
$$
 \begin{gathered}
 x_i=\sqrt A\,n_i,\quad x=x_1+x_2,\qquad
 p_i^0=\frac{k_i+\sqrt{k_i^2+4x_i^2}}{2},\quad
 p_i=p_i^0+q,\qquad P=p_1+p_2,\quad r=p_1/p_2,\\
 D=(x_1/\sqrt r-x_2\sqrt r)^2 .
 \end{gathered}                                                    \tag{X10}
$$
Assume $q\ge1$. Use $u=r e^{i\varphi}$ with $|\varphi|\le\pi$ and choose
$$
                    |s|=\tau=c_0(K+q)/P^2 ,
$$
with $c_0>0$ sufficiently small. All three representatives in (X8) are valid with a fixed multiplicative margin in $s$. Indeed $x_i\le p_i$, $q\le p_i$, $A\le1$ and $K+q\le P$. If the differential product is omitted temporarily, the product of the three representatives is bounded by
$$
 C\exp\left(C\tau \frac{|z_1-z_2 u|^2}{r}\right),
                   \qquad z_i=\sqrt A\,\lambda_i .              \tag{X11}
$$
To prove this, put $t=A(\lambda_1+\lambda_2)s$. The arguments of $\psi_q$ in the first two terms differ from $t$ by $A s(\lambda_1-\lambda_2u)/u$ and $-A s(\lambda_1-\lambda_2u)$. The constant terms of the expansion at $t$ cancel the third leading term by oddness. The sum of the linear terms is
$A s\psi_q'(t)(\lambda_1-\lambda_2u)^2/u$. The quadratic error is bounded by
$$
 C A^2\tau^2(n_1/r^2+n_2)|\lambda_1-\lambda_2u|^2
                \le C\tau^2 P |z_1-z_2u|^2/r.
$$
This proves (X11).

The omitted product in (X8) costs at most an extra factor
$$
                         C^q\left(\frac{P}{K+q}\right)^{q-j}.
                                                                    \tag{X12}
$$
In fact the last representative $B(s)$ in (X9), evaluated with the indicated argument $-A s$, is nonzero. For $1\le a\le q$, apply Cauchy's inequality to $B(se^\xi)/B(s)$ on $|\xi|=c a/(q+\tau P^2)$. The leading exponent changes by at most $C\tau P^2 |\xi|$, while the two remainder values are bounded. This proves
$$
          |\delta^a B(s)/B(s)|\le [C(q+\tau P^2)]^a .
$$
Expansion of the product and the lower bound
$\prod_{a=1}^{q-j}(K+j+a)\ge ((K+q)/e)^{q-j}$ give (X12). The latter bound follows by averaging the logarithms over the last $q-j$ terms of a factorial.

## X4. Coefficient norms and the two factors $S_k$

If both $n_i>0$, write $\Delta\in[-\pi,\pi]$ for the argument difference of the frequencies. When one vanishes take $\Delta=0$. On the above circles
$$
 \frac{|z_1-z_2u|^2}{r}
 \le D+C x_1x_2(\varphi^2+\Delta^2),\qquad
 |1+u|^K\le(1+r)^K\exp\left(-c K p_1p_2\varphi^2/P^2\right).
$$
Choose $c_0$ in $\tau$ small enough that the $K$ part of the $\varphi^2$ term in (X11) is absorbed. The $q$ part costs at most $C^q$. Apply Cauchy's formula in (X8), using (X11)–(X12) and $A^{q-j}\le 1$. Since $(K+q)!/(K+j)!\le(K+q)^{q-j}$ and $\tau^{-1}=P^2/(c_0(K+q))\ge P$,
$$
 \begin{split}
 |A^q C_q|
 &\le C^q \frac{k_1! k_2!}{(K+q)!}
       \frac{P^K}{p_1^{k_1}p_2^{k_2}}
       \left(\frac{P^2}{K+q}\right)^q
 \exp\left(\frac{D}{2P}+C c_0\frac{x_1x_2}{P}\Delta^2\right).
 \end{split}                                                       \tag{X13}
$$
The constant $C$ multiplying $c_0$ in the exponent can be taken independent of small $c_0$.

We pass to inputs $\zeta^{k_i}y^{n_i}$ by taking coefficients in $e^{i\lambda_i y}$ on the same two circles $|\lambda_i|=n_i$, multiplying by $n_i! i^{-n_i}$. For $n_i=0$ use evaluation at zero. Put $N=n_1+n_2$. Only output powers $y^m$ with $N-2q\le m\le N$ can occur. For each $m$ the additional absolute factor is
$$
 \frac{n_1!n_2!}{n_1^{n_1}n_2^{n_2}}\frac{|\lambda_1+\lambda_2|^m}{m!}
 \le C\sqrt{1+\min(n_1,n_2)}
    \left(\frac{|\lambda_1+\lambda_2|}{N}\right)^m .            \tag{X14}
$$
Here and below the last factor is one when $N=0$. Indeed $N^m/m!\le N^N/N!$ and the factorial bounds give (X14). For $m\ge N/2>0$ the last factor is bounded by $\exp(-c n_1n_2\Delta^2/N)$ and hence absorbs the last exponential involving $\Delta$ in (X13) after reduction of $c_0$, since $x_1x_2/P\le n_1n_2/N$. Otherwise $N\le4q$ and that exponential costs at most $C^q$.

It remains to check the $S_k$ factors. For $a\ge0$ and an integer $h\ge0$ let $p=(h+\sqrt{h^2+4a^2})/2$. We have the estimates
$$
 \begin{split}
 S_h(a^2)&\le C\frac{h!\,\exp(R+a^2/R)}{R^h\sqrt{1+R}}
                                     && (R>0),\\
 S_h(a^2)&\ge c\frac{h!\,\exp(p+a^2/p)}{p^h\sqrt{1+p}}
                                     && (p>0).
 \end{split}                                                       \tag{X15}
$$
For the upper bound use $S_h=h![v^h]\exp(v+a^2/v)$ on the circle of radius $R$ and integrate $\exp(-(R+a^2/R)(1-\cos\varphi))$. For the lower bound, after removing the prefactor $h!\exp(p+a^2/p)p^{-h}$ the remaining sum is the probability that the difference of two independent Poisson variables of means $p$ and $p-h=a^2/p$ equals $h$. This is bounded below by $c/\sqrt{1+p}$. Indeed in the sum take indices for the second variable between $\lfloor p-h\rfloor$ and $\lfloor p-h\rfloor+\lfloor\sqrt{p-h}\rfloor$. Each probability for this variable is bounded below by $c/\sqrt{1+p-h}$ and each for the first at the corresponding index plus $h$ by $c/\sqrt{1+p}$, by the elementary Stirling bounds for indices within one plus a square root of the mean. For mean below one the chosen index is zero. The case $p=0$ has $S_0(0)=1$.

Apply the upper bound at $R=P$ and the lower bounds for the two inputs. Replacing $p_i^0$ by $p_i=p_i^0+q$ on the right of the lower bound costs at most $e^q$, since $a^2/R$ and $R^{-h}/\sqrt{1+R}$ decrease. This also works from $p_i^0=0$ by a limit. The exponent difference is
$$
       \frac{x^2}{P}-\frac{x_1^2}{p_1}-\frac{x_2^2}{p_2}
                              =-\frac{D}{P}.
$$
Consequently
$$
 \frac{ S_{K+q}(A m^2)}{ S_{k_1}(x_1^2) S_{k_2}(x_2^2)}
 \le C^{q+1}\sqrt{1+\min(p_1,p_2)}\,
    \frac{(K+q)!}{k_1!k_2!}
      \frac{p_1^{k_1}p_2^{k_2}}{P^{K+q}} e^{-D/P}.              \tag{X16}
$$
One copy of this bound in (X13) leaves the factor $(P/(K+q))^q$ apart from constants, the square root and the decaying exponential. For the second copy, use
$$
 {K\choose k_1}(p_1/P)^{k_1}(p_2/P)^{k_2}\le1,\qquad
             (K+q)!/K!\le (K+q)^q .
$$
It gives exactly the needed opposite estimate $((K+q)/P)^q$. The zeroth case $q=0$ of (X4) is immediate by the same estimate (X16) for ordinary multiplication, using the limit in any zero $p_i$.

Finally $B_{K+q,m}\le 2^{N-m} B_{k_1,n_1} B_{k_2,n_2}$ by its maximum formula. The ratio of the polynomial weights in (X2) is bounded above by
$$
 \left(\frac{2+q}{1+\min(k_1+n_1,k_2+n_2)}\right)^4 .
$$
This absorbs both square roots in (X16), the square root in (X14), and the at most polynomial dependence on $q$ is harmless. The factors from $l^k d^n$ are bounded by $l^q \max(1,d^{-2q})$. There are at most $2q+1$ choices of $m$. Combining the estimates proves (X4) first on monomials and then by absolute summation. Associativity and the unit follow from the triangular definition, first coefficientwise and then by continuity.

## X5. A radial primitive in the same algebra

Write $M_\zeta$ for $T_\eta^{-1}\zeta T_\eta$. This is the product in (X4) with $\zeta$ since $T_\eta\zeta=\zeta$, and has norm $O(l)$. On formal data set $D_\eta=T_\eta^{-1}\partial_\zeta T_\eta$. When $f(0,y)=0$, we claim
$$
  (1-\varepsilon^2\eta^2 M_\zeta^2)D_\eta f
      =(1-\varepsilon^2\eta^2\zeta^2)\partial_\zeta f
                           -\varepsilon^2\eta^2 J\partial_y^2 f .
                                                                    \tag{X17}
$$
Indeed both vector fields
$$
      X=\partial_\zeta-\varepsilon\eta^2\partial_\eta,\qquad
      Y=\partial_\eta-\varepsilon\zeta^2\partial_\zeta
$$
preserve solutions of (X1). For example the change
$(\zeta,\eta)\mapsto(\zeta+a,\eta/(1+\varepsilon a\eta))$
preserves that equation by the chain rule and has generator $X$. For $U=T_\eta f$ with zero value at $\zeta=0$ one has
$$
       XU=T_\eta(\partial_\zeta f),\qquad
       YU=-\varepsilon T_\eta(J\partial_y^2 f+\zeta^2\partial_\zeta f).
$$
These identities follow by the two axis values. In particular $\partial_\zeta U(0,\eta)=\partial_\zeta f(0)$ since $\partial_y^2 U(0,\eta)=0$, and $\partial_\eta U(\zeta,0)=-\varepsilon J\partial_y^2 f$. Eliminate $\partial_\eta U$ and apply $T_\eta^{-1}$ to get (X17). Put $f=Jh$. By (X3), (X4) and ordinary multiplication the two operators
$$
 I-\varepsilon^2\eta^2 M_\zeta^2,\qquad
 I-\varepsilon^2\eta^2(\zeta^2+J^2\partial_y^2)
$$
are bounded and invertible for sufficiently small $|\varepsilon\eta|l$. Hence $D_\eta J$ has a bounded inverse. The unique zero-initial-value primitive after transformation is
$$
               \mathcal J_\eta=T_\eta^{-1}JT_\eta
                        =J(D_\eta J)^{-1}.                      \tag{X18}
$$
This follows first formally since the transformation preserves the value at $\zeta=0$. It proves the remaining assertions of Theorem X.

## X6. Passage between symbols and actual holomorphic germs

For later use we record the domains needed to apply the algebra. For fixed $d,A$ and any fixed bound $M$ on $|\eta|$, take $|\varepsilon|l$ sufficiently small. If $f$ belongs to $\mathcal B$, $T_\eta f$ is a genuine holomorphic function on
$$
              |\zeta|<l/4,\qquad |y|<d/4,\qquad |\eta|<M,
$$
with norm there bounded by $C\|f\|_{\mathcal B}$. Indeed $f$ is bounded on $|\zeta|<l/2,\ |y|<d/2$. The integral equation for (X1) is
$$
 T_\eta f=f-
   \varepsilon\int_0^\zeta\int_0^\eta
     (1-\varepsilon s h)^{-2}\partial_y^2 T_h f(s)\,dh\,ds .
$$
In the iterated expansion the $j$-th term has the factor
$(C|\varepsilon\zeta\eta|)^j/(j!)^2$ times the bound on $2j$ angular derivatives on a smaller disk, since the coefficients are independent of $y$. This converges with the stated margins and agrees coefficientwise with (X5).

Conversely, if a known input $H(\zeta,y)$ is holomorphic and bounded on $|\zeta|<L_0,\ |y|<D_0$ with $L_0>2l$, $D_0>2 e^{4\sqrt A}d$, then $T_\eta^{-1}H$ belongs to $\mathcal B$ with norm bounded by $C\sup |H|$ on the larger disks, for sufficiently small $|\varepsilon|$. In fact solve the same integral equation backward from $\eta$, replacing the inner integration limits by $\eta$ and the variable second coordinate, with data $H$ at $\eta$ and axis value $H(0,y)$ at $\zeta=0$. The iterated estimates give a bounded holomorphic function at zero on the disks of radii $L_0/2,D_0/2$. Cauchy estimates and the upper bounds following (X2) give the assertion. This operation is analytic in $\varepsilon,\eta$ by the same convergent series, also on holomorphically varying inputs. It can be used pointwise for known functions $H(\zeta,\eta,y)$ with $\eta$ a parameter. Neither assertion requires a solution already defined across any unknown zero graph. Formal identities such as (X4) and (X18) now hold on actual smaller products by equality of analytic series.


# Two common graphs continue the physical data through the missing sector

## N1. A smaller sector suffices

Use E, A, B and M. We prove the following strengthening of M using the analytic algebra in X.

**Theorem N.** The equivalence in M holds with the wide-sector hypothesis of G2 replaced by (B1) and its full power asymptotics on smaller products. Thus the positive arm need have angular half-width only **strictly larger than $\pi/2$** in $u$, with a fixed complex strip in the circular variable. The true field and its characteristic data then initially need only the corresponding half-width strictly larger than $3\pi/4$. All other assumptions of M remain. Condition 2 is the bounded single-valued extension on the entire punctured disk times a fixed angular strip. Single-valuedness without that boundedness is not asserted to suffice. In particular the first phase has positive degree-two coefficient and the angular Wronskian has a simple real zero. Under these assumptions a positive arm genuinely nonanalytic at the edge rules out every smooth matching completion.

The hypothesis on $u$ approaches the angles of the tangent disk in (NC1). We do not replace the strict inequality by that disk and do not deduce the fixed complex strip from smooth physical matching. The proof needs the two real negative arms to be common on an open collar, as would be necessary in a match. It then continues the characteristic data through a fixed number of additional sectors. This uses the two phases together. The characteristic data of an arbitrary log-free solution on a single given wall are not asserted to extend this far.

Here is a local version. Suppose $W_i,f_i$ in (M1) are initially holomorphic on independent characteristic sectors of half-width
$$
                         T_0>3\pi/4                            \tag{N1}
$$
and for the angle near $\theta_*$ where $c_1\ne0,\ \omega=0,\ \omega'\ne0$. Assume the power asymptotics of (M1)–(M2) and both common negative arms in addition to the exposed arms. Then the data admit an angular neighborhood, possibly smaller, and **full disks** in the two characteristic variables near zero. We prove this first. In the setting of the theorem, angular propagation to the whole edge then follows separately.

We may reduce $T_0$ to $3\pi/4+\sigma$ with $\sigma>0$ small, retaining a fixed margin to the initial sectors. Write $y=\theta-\theta_*$. The angular disks below are in $y$. The required asymptotic and strip bounds follow from B3 and (A6) under the hypotheses of Theorem N. As in M, the components of the actual exterior field are first taken on the real slice and analytically continued.

## N2. Uniform local geometry for further continuation

Consider a ray with argument $\gamma$ between $3\pi/4$ and $5\pi/4+\sigma/4$ along which $f_i$ are already available in an open sector. For $z$ near the ray the two target graphs have
$$
                w\simeq iz,\qquad w\simeq -iz .
$$
For the first use the mark $\arg z-3\pi/2$, for the second $\arg z-\pi/2$. Both $w$ marks stay in the **initial** sectors with a fixed margin on the whole stated range. By the root and identity arguments in M2, $W_1$ and $W_2$ vanish on both graphs, initially near $\gamma=3\pi/4$ and then wherever the continuation has reached. Indeed the first graph starts on the physical negative arm and the second continues from the exposed arm. The same reasoning holds on the lower range by conjugation, or by using the opposite marks. The two graphs are simple for $W_1$. At each, the ratio of $w$ derivatives of component two to component one is
$$
      m_\pm(z)=m\mp\frac{i z^2\omega'}{12b^2 c_1^2}+O(z^3),
                 \qquad m=c_2/c_1,                              \tag{N2}
$$
by the calculation of (M3) on a single sheet. In particular these ratios are distinct for small nonzero $z$ on an angular neighborhood of $y=0$.

Fix $z_0$ on the ray with small radius. Use
$$
 \begin{split}
 a&=\frac{z_0}{2b+z_0},\qquad \varepsilon=a^2,\qquad
 z=z_0\left(1+\frac{\zeta}{1-a\zeta}\right),\qquad
 w=z_0\frac{\eta}{1-a\eta},\\
 U_i(\zeta,\eta,y)&=W_i(z,w,\theta_*+y)/z_0^2 .
 \end{split}                                                    \tag{N3}
$$
Indeed
$$
  2b+z+w=\frac{(2b+z_0)(1-\varepsilon\zeta\eta)}
                    {(1-a\zeta)(1-a\eta)}.
$$
Consequently (M1) yields
$$
 \begin{split}
 \partial_\zeta\partial_\eta U_i
  +\varepsilon (1-\varepsilon\zeta\eta)^{-2}\partial_y^2 U_i
  +\varepsilon V U_i&=0,\\
 V&=\frac{1}{4(1-\varepsilon\zeta\eta)^2}
           +\frac{(2b+z_0)^2}{4(1-a\zeta)^2(1-a\eta)^2}.
 \end{split}                                                     \tag{N4}
$$
Here $z_0=2ba/(1-a)$ when $a$ is used as an independent parameter.

Choose disjoint fixed disks $\mathcal D_\pm$ about $\pm i$ of radius $\rho>0$ sufficiently small depending on the retained sector margin. Their radial segments from zero in $\eta$, and slightly larger disks, remain in the known $w$ sectors in (N3). Thus
$$
            G_i(\eta,y)=U_i(0,\eta,y)
$$
are known on this set, including limiting values at zero, with uniform bounds for fixed numbers of derivatives on smaller sets. For example the characteristic data have power asymptotics with differentiated estimates on closed subsectors. Formula (M1) and these estimates give the same bounds for fixed derivatives in $\eta$ down to zero. For the first derivative differentiate the endpoint of the second characteristic integral, using bounded angular derivatives on smaller disks. The remainder after polynomial subtraction follows the same way, using the corresponding expansion of $f_i'$.

The leading common geometry gives a decomposition
$$
 \begin{split}
 B_a(\zeta,\eta)&=\tfrac12\left[
     \left(1+\frac{\zeta}{1-a\zeta}\right)^2+
                           \left(\frac{\eta}{1-a\eta}\right)^2\right],\\
 G_i(\eta)&=c_i B_a(0,\eta)+\varepsilon E_i(\eta).
 \end{split}                                                     \tag{N5}
$$
There is no cubic term in (M2). As $z_0\to0$, the $E_i$ with their first $\eta$ derivatives converge uniformly in smaller products to $D_i(0,\eta)$, where the notation $D_i$ in this chapter is for the quartic polynomial
$$
 D_i(\zeta,\eta)=4b^2\left[
 -\tfrac1{24}(L_0 c_i)(1+\zeta)\eta((1+\zeta)^2+\eta^2)
       +h_3 c_i((1+\zeta)^4+\eta^4)\right].                     \tag{N6}
$$
We will use $a,E_i$ as independent nearby parameters in a local analytic map. No analyticity of the actual dependence $E_i$ on $a$ at zero is assumed.

## N3. Unknown characteristic data and exact division

Let $l>0$ be sufficiently small compared with $\rho$ and let $d>0$ be sufficiently small compared with the available angular radius. The choices of $l$ below can be made **independent of how small $d$ is**, for $d$ below a fixed upper bound. Constants controlling the permissible $|a|$ may depend on $d$. Work in $\mathcal B$ of X with $A$ fixed, for example $A=1/16$. Let $\mathcal B_0$ be the closed subspace of functions vanishing on $\zeta=0$ and $\Pi_0 f=f-f(0,y)$.

For unknowns $F,V_0\in\mathcal B_0$ prescribe
$$
 \begin{split}
 H_1(\zeta)&=G_1(0)+F(\zeta),\\
 H_2(\zeta)&=G_2(0)+m F(\zeta)+\varepsilon V_0(\zeta),
                   \qquad U_i(\zeta,0)=H_i(\zeta).
 \end{split}                                                     \tag{N7}
$$
The products here are ordinary. With $\widehat U_i=T_\eta^{-1}U_i$ solve
$$
 \widehat U_i(\eta)=H_i+\int_0^\eta \left[
   T_h^{-1}G_i'(h)
       -\varepsilon\mathcal J_h\big((T_h^{-1}V(\cdot,h))
                                 *_h\widehat U_i(h)\big)\right]dh .
                                                                    \tag{N8}
$$
Here $G_i'$ denotes the $\eta$ derivative. It is constant in the $\zeta$ variable for the operation $T_h^{-1}$. Formula (N8) follows by integrating (N4) in $\zeta$ from zero and conjugating the evolution by $T_\eta$, which solves the angular principal equation. Conversely (N8) constructs actual solutions of (N4) by X6. Differentiation is justified on smaller sets, or first in each triangular coefficient and then by analyticity. The trace at $\zeta=0$ is $G_i$ because $T_\eta$ preserves that trace and the transformed primitive has zero trace.

All operations in (N8) are bounded in $\mathcal B$ by X, uniformly on the disks and their radial segments. For $E_i$ take the supremum norms of the functions and their first derivatives in $\eta$ on the closed slightly enlarged $\eta$ regions with an angular disk of radius $>2e^{4\sqrt A}d$. Use the space of continuous functions with these continuous derivatives, holomorphic on the interiors and with common limiting values at zero. Keep the angular disk and sector margins for (N5). For the known coefficient $V$ in (N4) and the $G_i'$ use X6. Successive substitutions in (N8) converge by the Volterra bound $C^j|\eta|^j/j!$, hence give holomorphic dependence on $F,V_0,a,E_i$ as well as holomorphy in $\eta$ in each disk.

On each disk divide by the first phase using the product in X. Determine $\widehat R_\pm$ holomorphic in $\eta$ with values in $\mathcal B$, continuous on the closed disk, and $r_\pm\in\mathcal B$ independent of $\eta$, by
$$
        \widehat U_2=\widehat U_1 *_\eta \widehat R_\pm+r_\pm .
                                                                    \tag{N9}
$$
This is legitimate near the base point $a=0$, $F=F^*$ with
$$
 F^*=\tfrac12 c_1((1+\zeta)^2-1).
$$
Indeed there $\widehat U_1=\tfrac12 c_1((1+\zeta)^2+\eta^2)$. At $l$ small its multiplication differs by $O(l)$ in operator norm from multiplication by $\tfrac12 c_1(1+\eta^2)$. The latter division with a constant remainder has bounded inverse on the indicated disk algebra. Evaluate at the center for the remainder, then divide the difference, using the boundary norm and the maximum principle. Multiplication by $1/c_1$ is bounded by ordinary multiplication in X since $c_1$ is nonzero on the chosen larger angular neighborhood. The small perturbation and then (X4) give a bounded analytic inverse for (N9) near the base point. Here and below the norm of an ordinary analytic multiplier on fixed larger coordinate disks is uniformly bounded as $l,d$ decrease.

At $a=0$ we have $U_2=m U_1$. The first variations with $a$ alone at zero also obey this proportionality since the only linear geometric change in (N5) is parallel and terms in $T_\eta$, the potential correction and the deformation of multiplication start with $\varepsilon$. Thus the map
$$
     \mathcal C_\pm(F,V_0,a,E_1,E_2)=\varepsilon^{-1}\Pi_0 r_\pm
                                                                    \tag{N10}
$$
is holomorphic including at zero by power series division in $a$. This holds for all nearby values of the other arguments.

For the **actual** $G_i$, if (N10) vanishes then $r_\pm=0$. Indeed at $\zeta=0$ the transformed product is the ordinary product, the two actual $G_i$ have a common simple first-phase root in each disk, and (N9) evaluated there gives $r_\pm(0,y)=0$. This is the only initial compatibility needed for this inference. Applying $T_\eta$ to (N9) now gives $U_2=U_1 R_\pm$ with $R_\pm=T_\eta\widehat R_\pm$ holomorphic in smaller products. The first phase has a simple root in each disk for sufficiently small $|\zeta|$ by closeness to (N5) and the interior bounds of X6. Thus (N10) supplies the actual two common graph identities.

## N4. The two residuals have an invertible derivative

Put $E_i^*(\eta)=D_i(0,\eta)$. We claim $\mathcal C_\pm=0$ at
$$
          (F,V_0,a,E_1,E_2)=(F^*,0,0,E_1^*,E_2^*)
$$
and compute the derivative in the two unknowns there. The calculation can be done in actual functions on smaller products, because the Taylor coefficients in (N10) are already known to be $\mathcal B$-valued and identities of germs determine them.

For checking the value and the derivative at $a=0$ follow the path
$$
  E_i=E_i^*,\quad V_0=0,\qquad
  F=c_1(B_a(\zeta,0)-B_a(0,0))
                +\varepsilon(D_1(\zeta,0)-D_1(0,0)).
$$
Along it
$$
         U_i=c_i B_a+\varepsilon D_i+O(a^3).                  \tag{N11}
$$
Indeed (N7) has the prescribed expansion since $D_2(\zeta,0)=mD_1(\zeta,0)$. The expansion agrees on the other axis by (N5). Substitution in (N4) gives equality through order two in $a$ by (N6) or directly by the differential equation of (M2). The two-axis integral recursion determines these coefficients uniquely. In particular
$$
 D_2-m D_1=-\frac{\omega'}{6 c_1}
                (1+\zeta)\eta\big((1+\zeta)^2+\eta^2\big).
$$
This difference vanishes on both leading roots $\eta=\pm i(1+\zeta)$. Applying $T_\eta$ to (N9) and evaluating at the actual first-phase roots along this path gives
$$
             (T_\eta r_\pm)|_{\text{root}}=U_2|_{\text{root}}.
$$
Since $r_\pm=O(\varepsilon)$, its coefficient at order $\varepsilon$ on the left is unchanged by $T_\eta$ and is independent of $\eta$. By (N11) this coefficient is zero. This proves the claim on the value, and also $r_\pm=O(a^3)$ along the path.

For the derivative let $\delta F=h,\ \delta V_0=v$, both in $\mathcal B_0$. Varying (N4) and (N7) at fixed $a,E_i$ gives
$$
 \begin{split}
 \delta U_1 &= h-\varepsilon\eta J L_* h+O(a^3),\\
 \delta U_2 &= m h+\varepsilon(v-\eta J L_*(m h))+O(a^3),
              \qquad L_*=\partial_y^2+\tfrac14+b^2 .
 \end{split}                                                     \tag{N12}
$$
In fact the variations have zero trace at $\zeta=0$ and the two-axis integral equation gives exactly these orders. By (N11) the derivative ratio at the perturbed first-phase roots, evaluated on the base path, is
$$
 \frac{\partial_\eta U_2}{\partial_\eta U_1}\bigg|_{\text{root}}
     =m\mp i\varepsilon\frac{(1+\zeta)^2\omega'}{3c_1^2}
                                  +O(a^3).
$$
This also follows directly by differentiating $D_2-mD_1$ above. The derivative of $U_2$ evaluated at the moving first-phase root is
$\delta U_2-(\partial_\eta U_2/\partial_\eta U_1)\delta U_1$ there. Differentiating the left side $(T_\eta r_\pm)|_{\text{root}}$ gives $\delta r_\pm$ through order two, because $r_\pm=O(a^3)$ along the path and $\delta r_\pm=O(\varepsilon)$. Thus (N12) gives
$$
 \mathrm d_{F,V_0}\mathcal C_\pm[h,v]
    =v\ \pm i\left[
           \frac{(1+\zeta)^2\omega'}{3c_1^2}\,h
       -(1+\zeta)J\big(m''h+2m'\partial_y h\big)
                     \right].                                   \tag{N13}
$$
Every displayed term has zero $\zeta=0$ trace so the projection in (N10) leaves it unchanged.

The sum in (N13) determines $v$. In the difference, the first multiplier has bounded inverse since $\omega'(\theta_*)\ne0$ and $c_1(\theta_*)\ne0$. Its norm and inverse norm are uniformly bounded for small $l,d$. We have $m'(\theta_*)=0$, so the norm of the multiplier $m'$ in $\mathcal B$ is $O(d)$ and that of $m''$ is $O(1)$ by the larger initial angular disk and (X2). Since $J$ commutes with multiplication by functions of $y$ only, (X3) gives
$$
              \|J(m''h+2m'\partial_y h)\|\le C l\|h\| .
$$
This is the estimate uniform as $d$ decreases. Ordinary multiplication in (X4) has constant independent of $d,l$ directly from its proof at $q=0$. Choose $l$ sufficiently small, depending on the initial coefficients and $\rho$ but independent of subsequent angular reductions. A Neumann series proves invertibility of (N13) on $\mathcal B_0^2$.

It follows by the analytic implicit function theorem that (N10) is solvable for $F,V_0$ near $F^*,0$ for all parameters near the base point. By (N5) this includes the actual initial data for all sufficiently small radii of $z_0$. The neighborhoods may be chosen at each step after $d$ is fixed. In particular the resulting $H_i$ are bounded on $|\zeta|<l/4$, $|y|<d/4$. They have the two common graphs by (N9)–(N10). All these operations kept the full potential and the full angular equation.

## N5. Identification with the physical data and uniform continuation

The data just obtained are new holomorphic functions on a fixed relative disk, constructed using an axis trace of the physical solution. They coincide with the physical germs at its center. To prove this, compare any two analytic-in-$\zeta$ solutions of (N4) with the same $G_i$ on the radial regions, each with two common simple-root graphs near the initial ones. At degree zero in $\zeta$ they agree. If they agree through order $j-1$, $j\ge1$, then the differences at order $j$ are constants $b_i(y)$ in $\eta$, since their $\eta$ derivatives are determined by (N4). The constants are the same on the two regions since each solution has one trace at $\eta=0$. The differences in the first-phase root positions then have coefficient $-b_1/\partial_\eta G_1$ at order $j$. The second-phase equations give
$$
       b_2=\left(\partial_\eta G_2/\partial_\eta G_1\right)b_1
             \quad\hbox{at both initial roots}.
$$
The two ratios are distinct by (N2) for the actual $z_0\ne0$. Thus $b_1=b_2=0$. This proves equality of the analytic germs. In particular it applies to the original solution on any existing neighborhood of the ray. This identification does not require that the original solution already have a norm bound on the larger $\zeta$ disk.

By (N3), (N7) the physical $f_i$ now continue to
$$
              |z-z_0|<\delta |z_0|,\qquad |y|<d/4
                                                                    \tag{N14}
$$
with $|f_i|\le C|z_0|^2$, for some $\delta>0$ independent of the reductions of $d$. For instance one can take a sufficiently small fixed multiple of $l$. Here we used $W_i(z,0)=f_i(z)$ and the normalization by $z_0^2$. Vary $z_0$ along the ray. The disks glue by the identity theorem since any two that overlap also overlap along the ray. Work on the argument covering when there are other earlier marks of the same planar numbers.

All power asymptotics are retained on smaller disks in (N14). To see this, in the scaled coordinate $(z-z_0)/z_0$ an inner disk of some fixed radius belongs to the old sector around the ray. For a truncation $P_M$ of the old power series, $f_i-P_M$ there has size $O_M(|z_0|^{M+1/2})$. On a disk up to, for instance, $3\delta/4$ the bound is $O_M(|z_0|^2)$. The three-circle inequality between these disks gives a bound with exponent at least $2+\nu(M-2)$ on the disk of radius $\delta/2$, for some fixed $\nu>0$. The inner radius and $\nu$ may be chosen independent of $M$ by the fixed-sector asymptotics. Taking $M$ large compared with the desired order proves the original expansion to that order on the new smaller disk. Angular and scaled derivatives follow on further smaller sets by Cauchy estimates. The estimates are uniform in $y$ on a fixed smaller disk.

Reconstruct $W_i$ by (M1) on the enlarged sectors. This is justified by the double integral series on smaller angular disks, using the same two factorials as in X6, with coefficients now $L(s,h)$ independent of the angular variable. The old fields agree by uniqueness in (M1). The joint power expansions follow by inserting the finite series and estimating the remainder using the same convergent construction with smaller disks. In particular the simple-root graphs and their two common identities continue by the argument in N2. The radius permitted in $z,w$ may be reduced at each step.

We may now increase the center angle $\gamma$ by a fixed positive amount below a small multiple of $\delta$, retaining margins on both sides of the ray. The size of this increment is independent of the reductions of $d$, by (N13). The target $\eta$ disks lie inside the initial $w$ sectors with a fixed margin all the way from $3\pi/4$ to $5\pi/4+\sigma/4$. A **finite** number of steps gives half-width greater than $5\pi/4$ on both sides. If using conjugation, the reality of either component on the real slice and symmetry in $z,w$ give the required conjugate relation for its data. There remains some positive angular disk and a sufficiently small common radius after these finitely many reductions.

All the hypotheses used in M2–M5 are now available locally in the angle. Those arguments on a complex disk about $\theta_*$ use only angular Cauchy estimates on smaller disks and the simple zero there. In M2 the $w$-disk for the difference can equivalently be supplied by the iterated integral estimate of X6 instead of the periodic Fourier estimate of (A6). Thus both characteristic jumps vanish on a smaller angular disk. Removable singularities and reconstruction as in M6 prove the claimed local continuation.

## N6. Propagation around the circle

We include the elementary propagation step for the angular variable. Suppose $f(z,\theta)$ is bounded and holomorphic on the original sector in $z$ for all $\theta$ in a fixed strip around the real circle. Suppose that near some real $\theta_0$ it already extends to a full $z$ disk. Take angular radii $d_0<D$ about $\theta_0$, the first in this local disk of continuation and the second strictly inside the original strip. For the Taylor coefficients $a_n(z)$ in $\theta-\theta_0$ one has
$$
 |a_n(z)|\le C d_0^{-n}\quad\hbox{in the full small disk},\qquad
 |a_n(z)|\le C D^{-n}\quad\hbox{in the original small sector}.
$$
Choose two rays strictly in the original sector with the complement between them having aperture $\beta<2\pi$. Call its bisector argument $\gamma_*$. On this complementary sector in $|z|<r_0$ use the harmonic function
$$
       B(z)=\frac{(|z|/r_0)^\alpha
                     \cos(\alpha(\arg z-\gamma_*))}
                    {\cos(\alpha\beta/2)},\qquad 0<\alpha<\pi/\beta .
$$
It is nonnegative and at least one on the outer arc. The maximum principle for $\log|a_n|$ gives
$$
        |a_n(z)|\le C D^{-n}\exp(n\log(D/d_0) B(z)).
$$
The vertex presents no difficulty since the coefficients are already continuous there with the stronger bound by approach in the original sector. Thus on a smaller full disk the coefficients obey $C (D')^{-n}$ for any $d_0<D'<D$. Their series enlarges the angular disk of continuation. Apply this to each $f_i$ and advance the real center by a fixed fraction of an initial strip radius. Only finitely many steps are needed for the circle, with agreement by the identity theorem on the common initial sector.

Finally (M1) reconstructs the true analytic field through the whole edge, and the first-phase implicit function argument in M6 gives the analytic positive graph. For the remaining implications one can start directly from condition 2 as strengthened here. Its full-disk boundedness yields removable characteristic data by Cauchy's integral formula on any smaller angular strip, with value zero at the origin by (N1). Reconstruction by (M1) proves condition 3, without requiring any common negative arm. The implication from 3 to 4 follows by the implicit function theorem as in M6. From 4, Theorem A and the analytic continuation of the positive graph give 1. This proves Theorem N. The result identifies a necessary local property of true matches in the stated class. It neither constructs a globally closing analytic buried surface nor excludes the analytic case in general.


# A critical angle of any finite order, including a zero of the leading field

## Y1. The stationary condition

We strengthen Theorem N for actual mirror matches. Keep the circular geometry of E with (E7). Assume (B1) and its full power asymptotics. Let $c$ be the actual complex degree-two coefficient, with no imposed phase rotation. Put
$$
                     \omega=\Im(\bar c\,c') .
$$
In all complex angular calculations the two real components and their real determinant are extended holomorphically from the real circle. No complex conjugation is applied pointwise thereafter.

**Theorem Y.** In a physical mirror match, $\omega$ cannot vanish identically. If it vanishes at **any** real angle, the positive wall is jointly real analytic at the whole edge and the two physical phases extend analytically there from the common exterior. The same holds if $c$ has any real zero. In particular a genuinely nonanalytic positive germ satisfying the sector assumptions can have a match only if $c$ is nowhere zero and its phase has strictly one-signed nonvanishing derivative, hence nonzero winding number.

This result requires no bound on the order of the angular zero, no global first-phase sign and no a priori nonvanishing of $c$ there. In the nowhere-zero case with winding zero, stationary phase is automatic by integrating the logarithmic derivative on the circle. The proof does not rule out the nonzero winding case with no stationary point. It does not deduce (B1) from the original physical problem.

Here are the dependencies. A match identifies the field $Z$ on the unbounded common exterior as in B. In particular its expansion is free of logarithms, since the full physical field of either smooth obstacle is smooth up to its own boundary. Taylor expansion in that local fluid agrees in the wedge with (E2). The Taylor identification follows by uniqueness of each order with polynomial logarithms. By B3, the characteristic data are holomorphic in the products (N1), with a fixed angular strip and the actual power expansions. Wherever a local first-phase coefficient is nonzero, a match gives both common negative arms. To see it one can repeat B4 locally, since its implicit-root argument needs only a nonzero coefficient on that angular neighborhood. The field coming from the common exterior continues across the exposed open face as the true field of the obstacle with this face in its fluid. In the adjacent fluid it is that field by analytic uniqueness. At the true buried wall its trace therefore vanishes. The other negative arm follows by reflection. This uses no agreement of two fields in hidden fluid.

## Y2. Elimination of an identically stationary leading phase

We first show that a real component with identically zero degree-two coefficient is impossible in a match. By (T3) it would have zero degree-six coefficient, since compatibility at ten with all lower data zero has a nonzero scalar multiplier on that degree. Inductively any first nonzero coefficient at $m=6,10,\ldots$ is excluded by compatibility at $m+4$. Thus the component would be flat at the whole circle. This reasoning applies to every fixed nonzero real linear combination of the actual two phases, since all local equations are real linear for the given graph.

For completeness we justify that a flat real solution at this corner, with zero Dirichlet traces, must vanish. Return to the unweighted Helmholtz field, so that for a real component $v$ the lift $e^s v$ is harmonic in three space variables and the extra real coordinate $s$. In coordinates $(u,a,\theta,s)$ the metric is
$$
       du^2+da^2+\rho^2 d\theta^2+ds^2,\qquad
                 \rho=b+(u+a)/\sqrt2 .
$$
Use local straight quadrant coordinates $(U,A,\theta,s)$. Near the side $A=0$ take the first three components of the coordinate change to be
$$
 (U,h(U,\theta),\theta)
   +A\big(-h_u(U,\theta),1,-\rho(U,h(U,\theta))^{-2}h_\theta(U,\theta)\big)
$$
and preserve $s$. This makes the derivative in $A$ at the side orthogonal to both side tangents. Near $U=0$ use its reflected version with the two axes interchanged. Splice the two expressions in the open quadrant by a smooth degree-zero cutoff in $(U,A)$ equal to one near the first side and zero near the second. Each correction to the identity in the splice region is $O(r^3)$ with derivatives of order $j\le2$ bounded by $C r^{3-j}$, $r=(U^2+A^2)^{1/2}$, using (E7). The map is $C^{1,1}$ and invertible in a sufficiently small corner, with the actual two sides as images and fluid on the indicated side. For example extend the formulas a little past either axis using smooth extensions and choose a full circular cutoff interpolating the same formulas outside the quadrant as well. This gives a local perturbation of the identity with uniformly small first derivative of the correction.

In these coordinates the harmonic lift satisfies a symmetric uniformly elliptic divergence equation with Lipschitz matrix $B$ and no lower-order term. Its mixed entries with each normal vanish along that side by the orthogonality just proved. Reflect the function oddly in each side, and the matrix by conjugation with the diagonal orthogonal reflection of that side. The matrix is still Lipschitz by the mixed-entry condition. The extension is a weak solution in a full neighborhood. Indeed folding a test function back with the odd differences gives a test of zero trace on both sides, permissible by density in the Dirichlet energy space. The function is flat at the lifted center by the original corner expansion and the nonsingular coordinate change.

We give the short frequency argument to avoid any need for a boundary continuation assertion. After a linear change center the point at the origin and take $B(0)=I$ in dimension $n=4$. Denote the extended solution by $v_*$, put $r=|X|$, $\nu=X/r$, $\mu=\nu\cdot B\nu$ and $T=B X/\mu$. Then $T=X+O(r^2)$, $D T=I+O(r)$ almost everywhere, $T\cdot\nu=r$, $\mu=1+O(r)$ and $|\nabla\mu|=O(1)$. Define
$$
   H(r)=\int_{\partial B_r}\mu v_*^2,\qquad
   D(r)=\int_{B_r}\nabla v_*\cdot B\nabla v_*
          =\int_{\partial B_r} v_* B\nabla v_*\cdot\nu .
$$
If $H$ vanishes on any small sphere the solution is zero inside by the weak energy identity. Otherwise, for almost all small radii,
$$
 \begin{split}
 H'&=((n-1)/r+O(1))H+2D,\\
 rD'&=(n-2+O(r))D
        +2r\int_{\partial B_r}(B\nabla v_*\cdot\nu)^2/\mu .
 \end{split}                                                       \tag{Y1}
$$
For the first equality replace $\mu\partial_\nu v_*$ by the conormal derivative minus the tangential part of $B\nu$ applied to $v_*$. That tangential vector has size $O(r)$ and surface divergence $O(1)$, so integration by parts contributes $O(H)$. For the second integrate the divergence of
$$
 T(\nabla v_*\cdot B\nabla v_*)-
                    2(T\cdot\nabla v_*) B\nabla v_* .
$$
The second derivatives cancel, and the estimates for $B,T$ give the displayed volume term. These identities are valid in the Lipschitz setting by local $H^2$ estimates and integration on almost every ball. In this particular construction one can also work separately on the reflected quadrants where the lift is smooth up to the sides away from the corner. The odd reflection has continuous first derivatives across a side since its tangential derivatives vanish there, and the bounded second derivatives in each quadrant give local $H^2$.

By Cauchy–Schwarz the frequency $rD/H$ has derivative at least $-C rD/H$. It is therefore bounded above as $r\downarrow0$. The first equation of (Y1) then gives $H(r)\ge c r^C$ by integration, contradicting flatness. This proves the zero assertion.

Interior continuation would now make the given real component vanish throughout the connected common exterior. That contradicts the unit plane incidence and the decaying scattered part, for instance along an axial sequence on which the incident real combination attains its positive maximum. Thus $c$ is not identically zero. If $\omega$ vanished identically, the ratio of the two real components would be constant on an interval where one is nonzero, and angular analyticity would make a nontrivial real combination vanish identically as a degree-two coefficient. This is impossible by what was just proved.

## Y3. Continuing across sectors on an angular annulus

Let $\theta_*$ be any real zero of $\omega$. Put $s=\theta-\theta_*$. By a constant phase rotation choose the first component of $c$ to have the minimum vanishing order $k$ of the two components at this point. Write
$$
 c_1=s^k a_1,\quad c_2=s^k a_2,\quad
 m=c_2/c_1,\quad m'=s^j a_3,\quad
 \omega=s^\nu a_1^2 a_3,\qquad \nu=2k+j>0,                        \tag{Y2}
$$
where $a_1,a_3$ are analytic units at zero. This is possible by Y2, and includes $k=0$.

On each small punctured angular disk the initial common-root argument of N2 is valid on closed subannuli. More precisely fix a sufficiently small $\delta>0$ and consider $\delta/2\le |s|\le2\delta$. The first component is bounded away from zero there for this fixed $\delta$. On this complex annulus the two roots are simple for sufficiently small spatial radii, uniformly in the angle. The two-phase identities follow first on real angular intervals there, then by the identity theorem throughout the annulus. Under further continuation the same argument applies.

We explain why the continuation step of N2–N5 can be taken with a spatial increment independent of $\delta$. This matters since the available angular disk is reduced at each step. At every angular center $s_0$ on $|s|=\delta$ work in a disk of radius a fixed small multiple of $\delta$. Use $y=s-s_0$ as the local angular coordinate of X, with $d=c\delta$ for a sufficiently small fixed $c>0$. Scale both components $W_i$ by the common factor $\delta^{-k}$. Their rescaled leading components are uniformly bounded and the first is bounded away from zero. The equation and the structure of the two graph identities are unchanged. In (N13) the multiplier
$$
                   \omega'/c_1^2
$$
is unchanged by the common scaling and has size comparable to $\delta^{j-1}$ with an analytic inverse after dividing out that factor. Indeed
$\omega'/c_1^2=m''+2(c_1'/c_1)m'$ and the leading coefficient is $\nu a_3(0)$. On the same disks the multipliers $m'$ and $m''$ have norms at most $C\delta^j$ and $C\delta^{j-1}$ respectively, by analyticity on slightly larger disks and (X2). Thus after normalizing the difference equation in (N13) by $\delta^{1-j}$, (X3) again bounds the integrated term by $C l\|h\|$, uniformly at all centers and scales. The sum still determines $v$. The initial algebraic division in (N9) uses a uniformly bounded inverse as well, by the common phase scaling. All these estimates include $j=0$. Thus one can take the same $l$ at every step. The smallness required of the spatial radius can depend on $\delta$ and on the angular reduction, as in N.

Cover $|s|=\delta$ by finitely many of the output disks of this argument. Their continued characteristic data glue by identification with the known data on smaller spatial sectors. They extend to the full angular disk $|s|<\delta$ by Cauchy's formula on the circle. Indeed the negative Laurent coefficients vanish on the old spatial sector, hence everywhere on the enlarged one by analyticity in the spatial variable. Uniform bounds and all power asymptotics are preserved on smaller angular disks by that formula. Reconstruct by (M1). For the next step take a smaller $\delta$ inside this filled disk. The uniform spatial increment just proved gives the finite number of steps of N5 and thus half-width $>5\pi/4$, with some positive remaining angular disk centered at the critical angle. At subsequent stages the common roots on a new annulus follow by the same identity argument starting on the original real arms. They need not pass through a root at the central angle itself.

## Y4. The angular transport with a possible pole in the primitive

Use the angular coordinate
$$
                   y=s(a_1^2 a_3)^{1/\nu}
$$
near zero, choosing a local holomorphic determination of the root. It has nonzero derivative and gives $\omega=y^\nu$. The coordinate is allowed to be complex on the original real line. Now $c_1=y^k b_1(y)$ with $b_1$ an analytic unit.

Run M2–M4 on a fixed closed annulus $0<d_-< |y|<d_+$ with slightly larger margins inside the available punctured disk. The common root identities are still valid by angular continuation from a real interval. The quotient and all kernel estimates use only holomorphy on slightly larger angular neighborhoods. They therefore hold uniformly on this annulus by a finite covering. In particular (M12) is available. Write $d_1$ for the first characteristic difference as in M2. The function
$$
         J_0(z,y)=y^k I(z,\theta(y))
           =\int_0^z \frac{d_1(t,\theta(y))}{b_1(y)}\,dt
$$
is analytic on the **whole** angular disk and flat in $z$. In (M12) divide by the exact coefficient $\omega'+O(z)$ on the annulus, as in M4. This is legitimate there, irrespective of the multiplicity at the center. Multiply the resulting equation by $y^k$. Its principal part is
$$
        z\partial_z J_0-\frac{3j}{\nu}J_0
                                -\frac{6}{\nu}y\partial_y J_0 .
$$
Indeed $\omega\partial_\theta/\omega'=y\partial_y/\nu$ and $3-6k/\nu=3j/\nu$.

Let $F(\tau,y)=J_0(-e^{-\tau},y)$. We thus have (M13) with constants replaced by
$$
                   \alpha=3j/\nu,\qquad \beta=6/\nu
$$
in place of $3,6$. The bounds (M15) persist with constants depending on the fixed annulus. In the integrand the differentiated input $c_1 I=b_1 J_0$ is analytic in the full disk. Local terms involving $I$ and $I_\theta$, after multiplying by $y^k$, are analytic annular coefficients of size $O(e^{-\tau})$ times $F,F_y$. Project all right-hand sides to nonnegative angular Taylor powers on the annulus. This leaves the left side unchanged because it is analytic through zero. In the proof of (M16) use for each annular coefficient the sum of absolute Laurent coefficients times $d^n$ over **all integers** $n$, and its first moment with weight $1+|n|$. Both are bounded on a smaller closed annulus by the holomorphic estimates on the two larger boundary circles. Multiplication has the same norm bounds and the projection is a contraction in both norms. In the angular Cauchy shift replace $\omega(\theta(y)+\zeta)$ by the new coordinate $y(\theta(y)+\zeta)$, analytic on the full disk for small $\zeta$. It has the same norm bound $d+C|\zeta|$. Thus the entire proof of (M16) applies, with the log radii taken strictly between $\log d_-$ and $\log d_+$.

For $\alpha>0$ all the remaining estimates of M5 hold by taking $0<\kappa<\beta$, with the new positive constants. We give the adjustment for $\alpha=0$. Along the path $\lambda(s)$ of M5 one now has (M18) with the damping term $c(T_2-|F_0|)$ instead of $cT_2$. But the constant coefficient satisfies $F_0'=\mathcal E_0$ where $\mathcal E_0$ is the corresponding coefficient of the error. By flatness,
$$
 \int_\tau^\infty |F_0(s)|\,ds
              \le \int_\tau^\infty (v-\tau)E_0(v,\lambda(v))\,dv .
$$
Apply (M16) at $(v,\lambda(v))$. The shifted radius at a future time $u\ge v$ is no larger than $\lambda(u)$ by the same path estimate as in M5. Both the local term and the integral term are therefore bounded after integration by
$$
                 C e^{-\tau}\int_\tau^\infty T_2(u,\lambda(u))\,du ,
$$
using $(v-\tau)e^{-v}\le C e^{-\tau}$ for the local term and $\int_\tau^\infty(v-\tau)e^{-v}dv=e^{-\tau}$ for the other. Absorb this term together with the integrated $E_1$ error of M5. This proves (M17) also in this case. The logarithmic convexity proof in (M20) requires $\beta>0$ and any fixed $\alpha$, so it again forces $F=0$.

Consequently $d_1=0$ and then $d_2=0$ by (M6) on the annulus. They vanish through the angular disk by analyticity. We obtain the full spatial disks as in M6 and continue around the whole circle as in N6. This proves real analyticity of the true field through the edge.

## Y5. Recovering analyticity of the wall at a missing leading coefficient

The analytic continuation vanishes on the smooth graph of the actual wall on both sides of the edge in a full collar. Indeed on its fluid side the continuation agrees with the actual physical field by interior uniqueness from the common exterior, and the physical trace is zero. To include points where the quadratic coefficient vanishes we give the local graph argument.

Let a smooth graph $t=h(X)$ through zero be contained in the zero set of a nontrivial real analytic function $G(X,t)$. After a linear change choose the vertical direction transverse to the graph and with $G(0,t)$ not identically zero. This is possible by avoiding the zero set of the first nonzero homogeneous term as well as the tangent plane. The smooth graph remains a graph in the new coordinates. Its formal Taylor series $H(X)$ satisfies $G(X,H)=0$. We prove convergence and agreement.

For each real vector $v$, the one-variable formal series $H(sv)$ is a root of $G(sv,t)$, which is nontrivial since $G(0,t)$ is nontrivial. Differentiate in $t$ as many times as necessary to obtain an analytic equation $Q(s,t)=0$ still having this formal root and with $Q_t(s,H(sv))$ not the zero series. Such a derivative exists since the first nonzero derivative of $G(0,t)$ at zero gives a unit. Let $p$ be the order of $Q_t$ on the root and $T$ the truncation of $H(sv)$ through degree $p$. Then $Q_t(s,T)$ has order $p$ and $Q(s,T)$ has order at least $2p+1$ by formal Taylor expansion. Substituting $t=T+s^{p+1}L$ and dividing by $s^{2p+1}$ gives an analytic equation for $L$ with nonzero derivative in $L$ at $s=0$. The implicit function theorem and formal uniqueness give convergence of $H(sv)$.

Write $H=\sum H_n$ in homogeneous polynomials. Each $v$ in a closed real ball has $|H_n(v)|\le M^{n+1}$ for some integer $M$ and every $n$. These countably many closed sets cover the ball. By Baire's theorem there is a real box with one uniform $M$. A polynomial of degree at most $n$ on such a box has supremum on any fixed complex polydisk bounded by $C^{n+1}$ times its supremum on the box. For instance interpolate at $n+1$ equally spaced nodes in each variable. In one variable the denominator of the $j$-th interpolation factor has modulus $(L/n)^n j!(n-j)!$ with $L$ the interval length, and the numerator is bounded by a constant to the $n$-th power. Summing and using the factorial bound proves the estimate, then iterate over the fixed number of variables. By homogeneity this gives convergence on a neighborhood of zero. Denote the analytic sum by $h_0$.

Finally $G(X,h_0(X))=0$. Factor
$$
 G(X,t)=(t-h_0(X))^a G_1(X,t)
$$
with the largest such integer $a$, so $G_1(X,h_0(X))$ is analytic and not identically zero. If the open set $h\ne h_0$ approached zero, then $G_1(X,h(X))$ and all its derivatives would vanish there and hence at zero. Since the Taylor series of $h,h_0$ agree, this would force every derivative of $G_1(X,h_0(X))$ at zero to vanish, a contradiction. This proves the analytic graph claim, also after changing back coordinates.

Apply this argument to a nontrivial real component of the continued field at each edge point. It gives the required wall regularity without dividing by a vanishing coefficient. Finally if $\omega$ has no zero then $c$ has no zero and the phase differential is $\omega/|c|^2$ on the real circle. Its integral is a nonzero integer multiple of $2\pi$. This proves Theorem Y and specifies the remaining angular case.


# From a vanishing excess over the critical angle to a full analytic germ

## Z1. Statement

Keep the actual circular mirror geometry of E and the five coefficients (E7), writing
$$
             h_3=\frac1{4b^2},\qquad
             \beta=-h_4=\frac{\sqrt2}{192b^3}>0 .
$$
We strengthen the opening condition in N and Y. Work with a fixed angular strip $|\Im\theta|<d_0$ as in B. Assume that on the positive arm $H_+$ is holomorphic for
$$
 0<|u|<r_0,\qquad
                  |\arg u|<\pi/2+C_0 |u|^3,\qquad C_0>\beta ,
                                                                    \tag{Z1}
$$
with its complete power asymptotics there on decreasing $C_0$ and strip width by arbitrary fixed positive margins. The radius may also decrease. These bounds imply the corresponding differentiated estimates on slightly smaller sets by Cauchy estimates and subtraction to sufficiently high order. Indeed near the angular limits one can take disks of radius comparable to $|u|^4$. A fixed angular excess as in (B1) is unnecessary.

**Theorem Z.** Under (Z1) a physical match and a real zero of $\omega=\Im(\bar c c')$ imply that the positive graph is real analytic at the entire edge. The true common exterior field extends analytically through it. As in Y, if the positive germ fails to be analytic then a match requires a nowhere vanishing degree-two coefficient with strictly monotone lifted phase and nonzero winding.

This gives a test at the critical limiting half-width $\pi/2$ with an explicit cubic correction. The exponent and constant in (Z1) here suffice for continuation. We do not assert optimality. In particular (Z1) is still stronger than the tangent disk (NC1). The proof does not assume that an opening shrinking to the critical one can simply be treated as a fixed opening.

The inputs are E, T, A §§1–3, B3, M, X, N and Y. The new step is an amplification estimate for analytic domains near the two negative roots. Each step costs a fixed constant in an error norm. Starting with a polynomially small angular margin, a logarithmic number of steps suffices. This costs a power of the inverse radius, paid for by the all-order expansions of the **same** field.

## Z2. The initial curved sectors

Use the physical components of (M1) and the characteristic variables $z,w$ there. By the match the logarithms vanish and both common arms are present, as in Y1. In the current hypotheses B3 up to the initial sector $|\arg z|,|\arg w|<\pi/4+\epsilon$ still applies. In fact that part of B3 uses the positive graph only in a fixed relative complex neighborhood of the positive real ray, to get the uniform translated estimates and the local analytic enlargement of the real wedge. The same holds for all power remainders. The further turning in B3 is replaced by the next argument.

Put
$$
       \varphi(r)=3\pi/4+h_3 r^2+\beta r^3,\qquad
       \mathcal S_a=\{0<|z|<r_1,\ |\arg z|<\varphi(|z|)+a |z|^3\}.
                                                                    \tag{Z2}
$$
For a sufficiently small fixed $a_0>0$ with $\beta+4a_0<C_0$, the data $f_i$ extend to $\mathcal S_{2a_0}$, with a fixed angular strip and their full power asymptotics on $\mathcal S_{a_0}$. We show this on the upper side. The lower follows by the corresponding inverse turn or conjugation.

The positive arm gives
$$
  z=e^{i\pi/4}(u-iH_+(u,\theta)),\qquad
  g(z,\theta)=e^{-i\pi/4}(u+iH_+(u,\theta)).
$$
Consider the sector between $\arg z=\pi/4-\epsilon'$ and the upper limit of $\mathcal S_{2a_0}$ for sufficiently small fixed $\epsilon'>0$. The map to $z$ has a holomorphic inverse on a slightly larger such set. Indeed writing $v=e^{-i\pi/4}z$, the proposed inverse through fourth order is
$$
            u=v+i h_3 v^3+i h_4 v^4+O(v^5).
$$
At the upper angular limit, $\arg v=\pi/2+h_3r^2+(\beta+2a_0)r^3$. The angular change to $u$ is
$h_3\Re v^2+h_4\Re v^3+O(r^4)=-h_3r^2+O(r^4)$ there. Its leading modulus is $r(1+O(r^2))$. Thus the fourth-order approximation lies inside (Z1) with clearance at least $c r^4$ for small $r$. This holds throughout the indicated angular interval since the approximate angular map is increasing with derivative $1+O(r^2)$ and the radial variation in the limiting angle is of higher order. Equivalently the derivative in the argument of the approximate angle minus $C_0|u|^3$ is $1+O(r^2)$. Apply Rouché on a disk of radius a sufficiently small fixed multiple of $r^4$ around the approximation. The residual at the center is $O(r^5)$ and the derivative of the correction to the identity is $O(r^2)$ there by the stated power estimates. This gives the simple root, holomorphic on the whole indicated sector, with its full asymptotics by substitution. Thus $g=-iz+O(z^3)$ and $g_z$ is bounded. The image in $w$ lies strictly inside the initial fixed sectors after reducing $\epsilon'$.

For completeness, to continue on this turn use the integral equation for the new values at first variable $z$ and second variable $w$ in a fixed convex sector inside the known one and containing all these $g(z)$. For either component the equation is
$$
 Y(z,w)=f(w)-f(g(z))-
                   \int_{g(z)}^w\int_0^z L(s,h)Y(s,h)\,ds\,dh .
                                                                    \tag{Z3}
$$
Here $L$ is the full operator of (M1) and the angular argument is suppressed. Paths from zero in the first variable stay in the curved sector and have length $\le C|z|$. For instance follow a fixed fraction of the angular interval at each radius. Such paths have speed bounded by a fixed constant when parametrized by the radius. They may be truncated on reaching a subpoint. Integrals of bounded holomorphic functions from the vertex are path independent on this simply connected sector, by joining small endpoints with arcs of vanishing length.

Equation (Z3) follows by integrating the differential equation with $Y(z,g(z))=0$ and $Y(0,w)=f(w)$. It can be solved by iteration exactly as in the uniqueness estimate following (M9)–(M11). In detail, if the maximum radius is $R$, use the weights $|z|^j$ and $(R+|w-g(z)|+C_1|z|)^j$. On the truncated radial path the displacement of $g$ is at most $C_1(|z|-|s|)$ by the speed bound. Angular Cauchy disks of radius $c/N$ change the second weight base by at most $C R/N$. After $j\le N$ iterations the bound from a uniform initial bound $B$ is
$$
 B (C N^2)^j |z|^j(R+|w-g(z)|+C_1|z|)^j/(j!)^2 .
$$
The factorials come from the two integrations. Take $j=N$ and $R$ sufficiently small on fixed smaller angular strips for normal convergence and uniqueness. All these estimates can use a slightly larger sector with the same fixed angular clearance in $w$ so that $g$ for the angular Cauchy disks remains inside. Agreement in the initial overlap follows by uniqueness in (Z3) on a fixed narrow $z$ band about $\pi/4$, using paths in that band. Taking $w=0$ by a limit gives the continued characteristic data. The same proof after subtraction of any finite characteristic polynomial solution from (A6) gives the full asymptotics. More explicitly, the difference has known input $f(w)$ minus that polynomial datum, together with the negative graph trace of the subtracted solution, both $O(R^{M+1/2})$ on disks of scale $R$ for truncation at $M$. The latter trace estimate uses the formal wall identities of E, valid under analytic inversion of the finite jet. Iteration with $R$ a fixed multiple of the point radius preserves this bound. This proves the assertion on (Z2). Reconstruct by (M1) on both curved sectors together, using paths as above in each variable and the usual two factorials for fixed angular loss. In particular all of (M2) and the two-variable power asymptotics hold uniformly there.

## Z3. Geometry of a growing margin

Take a small complex angular patch where $c_1$ and $\omega'$ are bounded away from zero. We will apply this on finite covers of an annulus as in Y3. On the original curved sectors both root graphs are common near the upper negative arm on this patch. Indeed first work with real angles near the critical one but away from its center. At real radius $r$, the actual negative arm of upper argument has argument
$$
                     \varphi(r)+O(r^4)
$$
by (E7) and the smooth continuation through the edge. Its complex conjugate has the opposite argument. Thus these points lie inside the initial sectors with margin at least $c r^3$ in argument. For varying complex angle, the same power localization follows from the implicit root calculation below. The two-phase identities follow first from the real arm and the identity theorem in the spatial variable, then by continuation in the angular annulus. For the other root use the connected continuation from the exposed arm as in N2.

Let $r>0$ be small and consider the upper-side centers
$$
       z_0=r e^{i(\varphi(r)+t)},\qquad
       D=t+a_0 r^3,\qquad 0\le t\le t_* ,                       \tag{Z4}
$$
where $t_*>0$ is a sufficiently small **fixed** constant to be chosen. We use $D$ as a positive number measuring the available angular margin. Work in (N3) with $a=z_0/(2b+z_0)$ and $\varepsilon=a^2$. For the second variable retain a **fixed physical set** at this radius throughout the steps,
$$
         \mathcal W_r=\{w\in\mathcal S_{a_0}: |w|<2r\}.
$$
Its images in the $\eta$ coordinate are bounded independently of the small radius and center, with paths from zero of uniformly bounded length and common limits at zero for the fields used here.

Fix an arbitrarily high finite order $M$. Let $\Pi_i$ be the joint power polynomials through order $M$ in (M1). The local analytic polynomial comparison is
$$
 P=\Pi_1/z_0^2,\qquad Q=(\Pi_2-m\Pi_1)/(\varepsilon z_0^2),
                  \qquad m=c_2/c_1,                             \tag{Z5}
$$
with substitution (N3). For fixed $M$ the pair is bounded holomorphic on fixed larger scaled polydisks in $\zeta,\eta$ and angular patches. Indeed the second numerator starts in degree four. Its limit pair is
$$
 \begin{split}
 P^0 &= \tfrac12 c_1((1+\zeta)^2+\eta^2),\\
 Q^0 &= P^0 R^0,\qquad
 R^0=-\frac{\omega'}{3c_1^2}(1+\zeta)\eta .
 \end{split}                                                      \tag{Z6}
$$
Thus near either simple limiting root, on fixed small disks in $\eta$ about $\pm i$ and sufficiently small fixed $\zeta$ disks,
$$
                Q=P R_\pm+e_\pm,\qquad
       R_\pm=R^0+O_M(r),\qquad e_\pm=O_M(r^{M-3}).              \tag{Z7}
$$
Here the quotient is analytic and the remainder is independent of $\eta$. To check the error, at the polynomial first-phase root the formal common wall through the available orders gives trace $O_M(r^{M+1})$ for each unscaled polynomial. More explicitly invert the wall polynomial to obtain $w(z)$ to order $M-1$ on the two graphs, by the two tangent directions and reflection. The formal restrictions of both $\Pi_i$ are then zero through degree $M$. The first-phase root in the scaled $\eta$ variable differs from this approximate root by $O_M(r^{M-1})$ since $P_\eta$ is bounded away from zero. This gives the stated bound for $Q$ there. Subtract its root value and divide by $P$ to obtain (Z7), with the bound on the quotient by simple division on fixed slightly larger disks.

At $\zeta=0$, choose centers $\eta_\pm$ at the roots of $P$ for the central angle of the patch. For sufficiently small $r$, all angle-dependent roots for this patch are within $O_M(r^4)$ of these centers. Indeed their $w/z_0$ expansions through order three are angle independent by (E7) and formal inversion. At $t=0$ the upper-to-lower root has $|w|/r=1+O_M(r^4)$ and $\arg w=-\varphi(r)+O_M(r^4)$ by the real arm expansion and the same finite jets. When $t$ varies, the root as a function of $z_0$ is $i z_0+O_M(z_0^3)$ with derivative $i+O_M(z_0^2)$, on the indicated mark. Thus for the upper-to-lower root
$$
 \frac{|w|}{r}=1+O_M(r^4+r^2t),\qquad
         \arg w=-\varphi(r)+t+O_M(r^4+r^2t).
$$
The other root has its argument in a fixed interior part of the initial sector. It follows that the disks
$$
                |\eta-\eta_\pm|<2c_0D                            \tag{Z8}
$$
lie in the image of $\mathcal W_r$, with $c_0>0$ fixed sufficiently small. This verifies the claimed common-root neighborhoods at the starting value $t=0$ as well. For the actual first-phase roots there use the power error and Rouché on smaller disks in (Z8).

All constants multiplying the output error at the next step will be independent of $M$. The comparison quantities in (Z5)–(Z8) that are used as bounded inputs have fixed limits as $r\to0$ on larger products. Their uniform bounds can therefore be chosen independently of $M$ by reducing the starting radius for each $M$. The constants in additive errors $O_M(r^{M-3})$ may depend on $M$.

## Z4. Norms with a summably small angular loss

For $d$ in a fixed compact subinterval of $(0,\infty)$ small enough inside the angular patch, let
$$
         |f|_d=\sum_{n\ge0}(1+n)^4 d^n |[y^n] f|
$$
where $y$ is displacement from its center. At one step take
$$
 \kappa=D^{1/4},\qquad l=c_1^*D,\qquad A=\kappa^2,
               \qquad d_1=d(1-10\kappa) .
$$
Here $c_1^*>0$ will be small compared with $c_0$ in (Z8), and $\kappa$ is taken sufficiently small throughout. In (X2) use $d_1$ for the angular radius and now take
$$
               B_{kn}=\max_{0\le s\le1/2}s^k(1-\kappa s)^n .
$$
Call this norm $\|\cdot\|$. We specify the uniform estimates needed from X.

* The new $B_{kn}$ is submultiplicative and $B_{K+q,m}\le 2^{N-m} B_{k_1,n_1}B_{k_2,n_2}$ for $m\le N$, just as in X4. In (X3) the norms of $J$ and $J\partial_y$ are bounded respectively by $C l$ and $C l/\kappa$. Indeed the maximizing $s$ for the numerator in $B_{k+1,n-1}/B_{kn}$ is at most $(k+1)/(\kappa(k+n))$ or is the endpoint $1/2$ when this value is larger. Use $s/(1-\kappa s)$ at that maximizer.
* Ordinary multiplication has uniformly bounded norm. For $|\eta|$ bounded as here the difference between $*_\eta$ and ordinary multiplication has norm at most $C|\varepsilon| l/\kappa^2$. To see the constants, (X13) estimates $A^q C_q$ with absolute exponential constants independent of $0<A\le1$. All subsequent bounds in X4 until the final use of the scale factors are uniform in $A$. Thus one may take $C_*=C/A$ in (X4) for angular radii in our compact interval. The bound follows by summation.
* The transformed primitive $\mathcal J_\eta$ of (X18) and $\mathcal J_\eta\partial_y$ have norms $C l$ and $C l/\kappa$ as upper bounds. Indeed the norm of the correction to the identity involving $J^2\partial_y^2$ in (X17) is at most $C|\varepsilon|^2 l^2/\kappa^2$, and $M_\zeta$ costs $O(l)$. The two factors after $J$ in (X18) commute with $\partial_y$ since their coefficients and the transformations $T_\eta$ are independent of $y$.
* For any input $G(\eta,y)$ independent of $\zeta$,
$$
 \|T_\eta^{-1}\partial_y^j G\|\le C\kappa^{-j}|G|_d,\quad
      0\le j\le2,\qquad
 \sup_{|\zeta|\le l/4}|T_\eta f|_{d(1-20\kappa)}
                                      \le C\|f\| .              \tag{Z9}
$$
The inverse bound holds also for known functions of $\zeta$ analytic on $|\zeta|\le 2l$ with the corresponding supremum on the right. Here $T_\eta^{-1}$ acts separately at each $\eta$. For the proof use the forward and backward double integral series of X6. Between angular radii with gap at least $c\kappa$ each $a$-th derivative costs at most $a!(C/\kappa)^a$ in the indicated angular norm, by the coefficient formula. In the inverse estimate use the radius $d(1-4\kappa)$ after integration. The series converges uniformly since $|\varepsilon| l/\kappa^2$ is small. For $j\le2$ the extra derivatives give the stated factors, with a polynomial in the integration index absorbed by the geometric sum. Cauchy estimates on $|\zeta|\le 2l$ give a summable factor $2^{-k}(1+k)^4$ after conversion to the $\mathcal B$ norm, since $S_k(A n^2)^2\le e^{4\kappa n}$ and $e^{4\kappa}d_1<d(1-4\kappa)$. In the forward estimate $B_{kn}\ge 2^{-k}(1-\kappa/2)^n$ supplies the starting bound for $|\zeta|\le l/4$ at radius $d_1(1-\kappa/2)$. The remaining angular gap pays for the series. For known inputs analytic on fixed larger disks in both variables the same estimates with fixed angular margins show $T_\eta^{-1}f-f=O(|\varepsilon|l)$ in $\mathcal B$, by dropping the zeroth term.

## Z5. The step estimate for the two phases

Normalize the actual functions at $z_0$ by
$$
          U=W_1/z_0^2,\qquad
          Y=(W_2-m W_1)/(\varepsilon z_0^2)
$$
in (N3). They obey, with $a_*=(1-\varepsilon\zeta\eta)^{-2}$ and $V$ as in (N4),
$$
 \begin{split}
  \mathscr L U&=0,\qquad
  \mathscr L Y=-a_*\big(2\partial_y(m'U)-m''U\big),\\
  \mathscr L&=\partial_\zeta\partial_\eta+
                              \varepsilon(a_*\partial_y^2+V).
 \end{split}                                                      \tag{Z10}
$$
This change of the dependent variables avoids a repeated loss of two powers of $r$. The comparison pair $P,Q$ satisfies (Z10) up to residuals $O_M(r^{M-3})$ on fixed larger products, by the physical formal recursion through order $M$ before the displayed scaling.

Suppose the center traces $G=U(0,\eta)$ and $H=Y(0,\eta)$ on the image of $\mathcal W_r$ are available with
$$
       \sup_\eta\big(|G-P(0,\eta)|_d+|H-Q(0,\eta)|_d\big)\le E .
                                                                    \tag{Z11}
$$
We assume the germ at the center has two actual common roots in (Z8). The data and this germ will always come from the preceding step or from Z2. We prove that, for
$$
             E+C_M r^{M-3}\le c D^2                              \tag{Z12}
$$
with a sufficiently small constant and sufficiently large $C_M$, the actual germ continues to $|\zeta|<l/4$ and throughout this product
$$
  |U-P|_{d(1-20\kappa)}+|Y-Q|_{d(1-20\kappa)}
                                  \le C(E+C_M r^{M-3}).         \tag{Z13}
$$
The constant $C$ is independent of the step, $r,D,M$.

### Axis lifting

Use a hat for $T_\eta^{-1}$ and prescribe
$$
          U(\zeta,0)=G(0)+F(\zeta),\qquad
          Y(\zeta,0)=H(0)+F_2(\zeta)
$$
for $F,F_2$ in the zero-at-$\zeta=0$ subspace $\mathcal B_0$. The unknowns $\widehat{U-G},\widehat{Y-H}$ start at $F,F_2$ when $\eta=0$. Their derivatives in $\eta$ are given by
$$
 \begin{split}
 \partial_\eta\widehat{U-G}
 &=-\varepsilon\mathcal J_\eta
       \big(\widehat{a_*}*_\eta\widehat{G_{yy}}
                                 +\widehat V *_\eta\widehat U\big),\\
 \partial_\eta\widehat{Y-H}
 &=-\varepsilon\mathcal J_\eta
       \big(\widehat{a_*}*_\eta\widehat{H_{yy}}
                                 +\widehat V *_\eta\widehat Y\big)\\
 &\quad-2\mathcal J_\eta\partial_y
                    \big(\widehat{a_*m'}*_\eta\widehat U\big)
           +\mathcal J_\eta\big(\widehat{a_*m''}*_\eta\widehat U\big).
 \end{split}                                                       \tag{Z14}
$$
Indeed apply (Z10) to the differences with the lifts $G,H$, then integrate in $\zeta$ and conjugate as in (N8). There are no derivatives of the center traces in $\eta$. Integrate (Z14) on paths from zero in the image of $\mathcal W_r$. The right-hand sides are bounded affine maps of the unknowns in the supremum of the $\mathcal B$ norm. Path lengths are uniformly bounded and the operators multiplying the unknowns have norm at most $C(l/\kappa+|\varepsilon|l)$. Thus the integrated equation is a contraction on the space of bounded holomorphic pairs with limits at the vertex. Path independence follows by holomorphy and boundedness, and (Z9) makes evaluation on smaller products legitimate. The functions constructed solve (Z10).

Use the trial data
$$
           F^*=P(\zeta,0)-P(0,0),\qquad
           F_2^*=Q(\zeta,0)-Q(0,0).
$$
Subtract the equations with the polynomial inputs and their residuals, using (Z9). The $\mathcal B$ error of the hatted pair $\widehat U,\widehat Y$ from $\widehat P,\widehat Q$ at the trial data is at most
$$
                        C(E+C_M r^{M-3}).                       \tag{Z15}
$$
Indeed terms from the hatted lifts cost $CE$, those from their two derivatives cost at most $C|\varepsilon| l\kappa^{-2} E$, and the integrated polynomial residuals cost $C_M l r^{M-3}$. For changes $h,v$ of the two trial data the linear response, independent of the base point, satisfies uniformly
$$
       \|\delta\widehat U-h\|+\|\delta\widehat Y-v\|
                    \le C(l/\kappa)(\|h\|+\|v\|) .              \tag{Z16}
$$

### Division on the moving small disks

On each $\eta$ disk of radius $c_0D$ in (Z8) use (N9) in the form
$$
        \widehat Y=\widehat U *_\eta R + s,\qquad s\in\mathcal B
               \quad\hbox{independent of }\eta .                \tag{Z17}
$$
Measure the output of division by $\|s\|+D\sup_\eta\|R\|$ on the closed disk algebra. For multiplication by $\widehat P$ the division inverse has uniformly bounded norm in this measurement. Here are details.

With ordinary multiplication by $(\eta-\eta_\pm)c_1(y)(\pm i)$ this follows by evaluation at the center followed by division and the maximum principle. On the current disks the difference from that multiplier, in the norm of the *multiplication operator* in (Z17), is bounded by
$$
     C(l+D^2)+O_M(rD+r^4)+C|\varepsilon| l/\kappa^2 .
$$
For the ordinary polynomial use Taylor expansion about the center, with $P(0,\eta_\pm)=O_M(r^4)$ uniformly and $\partial_\eta P(0,\eta_\pm)=c_1(y)(\pm i)+O_M(r)$. The angular multiplier estimates there are uniform on larger patches. The $\zeta$ terms cost $O(l)$ and the two changes from the hat and the product are bounded by Z4. Since $D\ge a_0r^3$, choose $c_1^*$ in $l=c_1^*D$ small compared with the disk constant and then $D,r$ small. The operator error divided by $D$ is small. Thus the inverse is uniformly bounded by a Neumann series. It remains so for any $\widehat U$ within $cD$ of $\widehat P$, using a sufficiently small constant.

In particular at the trial data, (Z7), (Z15) and (Z17) give
$$
    \|s\|+D\sup_\eta\|R-\widehat{R_\pm}\|
                           \le C(E+C_M r^{M-3}).                \tag{Z18}
$$
Here $\widehat{R_\pm}$ is the transform of the analytic comparison quotient of (Z7), uniformly bounded by Z4, and $\widehat e_\pm$ has the same size bound as the comparison error. It follows also for trial data changed by an amount $b_*$, with the addition of $C b_*$ on the right as long as the above smallness holds.

### Uniform solution of the two equations

Write $s_\pm$ for the two remainders. We solve $\Pi_0 s_\pm=0$ as in N3. At the trial pair and in a ball of radius $c D^2$ around it, the derivative in the variables $F,F_2$ differs by a uniformly small amount from
$$
                  (h,v)\ \longmapsto\
                \big(v-b_+(y) h,\ v-b_-(y) h\big),
       \qquad b_\pm(y)=\mp \frac{i\omega'}{3c_1^2}.             \tag{Z19}
$$
To see this differentiate (Z17). The divided input is
$\delta\widehat Y-\delta\widehat U *_\eta R$. By (Z16), (Z18), (Z6)–(Z7) and (Z12), this differs from the constant-in-$\eta$ input $v-b_\pm h$ by at most
$$
      C\big(l/\kappa+D+|\varepsilon| l/\kappa^2\big)
                         (\|h\|+\|v\|)+O_M(r)(\|h\|+\|v\|).
$$
Indeed $R^0$ on the small disks differs from $b_\pm$ by $O(D+l)+O_M(r)$ in norm, while the quotient error in (Z18) is bounded by $C D$ after division by $D$. The inverse for (Z17) returns an $\eta$-independent input unchanged as its remainder, including in the deformed product. Its bounded remainder norm proves the derivative claim.

Since $\omega'$ is bounded away from zero here, (Z19) is uniformly invertible on $\mathcal B_0^2$. By (Z18) the residual at the trial pair is $O(E+C_M r^{M-3})$. Apply the contraction mapping theorem, subtracting from the input the residual acted on by the inverse in (Z19). The derivative bound makes this map a contraction with constant, say, $1/2$. It maps the ball of radius $cD^2$ into itself by reducing the constant in (Z12) and taking $C_M$ large enough. Thus the change of the trial pair is bounded by $C(E+C_M r^{M-3})$.

The actual two common roots at $\zeta=0$ give $s_\pm(0,y)=0$ by evaluation there, as in N3. Thus these solutions have both common graphs. The identification argument of N5 applies to (Z10) as well. At equal lower orders the two new differences have constant coefficients in $\eta$, and the two derivative ratios for $Y$ over $U$ are distinct at the initial roots by closeness to $b_\pm$. To check the latter, (Z11) gives errors in the $\eta$ derivatives of at most $C E/D$ on smaller disks by Cauchy estimates, while (Z6)–(Z8) give the indicated limits for the comparison pair. Alternatively one can return to the two original components with their nonzero ratio difference at each fixed nonzero $z_0$. Consequently the functions agree with the actual germs. Equation (Z13) now follows from (Z15)–(Z16) and the forward estimate in (Z9).

## Z6. Iteration and passage to an opening of fixed size

Fix the angular patch initially with radius $d_{\rm in}$ in the norm $|\cdot|_d$, allowing fixed margins on a larger patch for all the analytic inputs. Use the uniform estimates in Z4–Z5 for $d\in[d_{\rm in}/2,d_{\rm in}]$. Choose a small constant $\lambda>0$ and advance
$$
       t_{j+1}=t_j+\lambda D_j,\qquad
       D_j=t_j+a_0 r^3,\qquad t_0=0 .                            \tag{Z20}
$$
Shorten the final step if necessary to stop at $t_*$. For each step the next center is within $|\zeta|<l/8$ in the current chart by (N3), taking $\lambda$ sufficiently small compared with $c_1^*$. Its common simple roots remain inside the current disks of (Z17). Indeed the roots of $P$ vary by $O(l)$ there, the angular variation at the center is $O_M(r^4)$, and the true perturbation from (Z13) is small compared with $D_j$ by (Z12). Use the lower bound on $P_\eta$ and Rouché on the smaller disks. The zero remainders in (Z17) give the common identities for those roots after applying $T_\eta$. After switching charts the roots are the ones near the comparison roots of the new center by the same estimates. All comparisons use the same $\Pi_i$ in the physical variables.

Before any shortened last step the margins in (Z20) increase geometrically by the factor $1+\lambda$. Thus the number of steps is at most $C_2+C_3\log(1/r)$ and
$$
            \sum_j D_j^{1/4}\le C_\lambda(t_*+a_0 r^3)^{1/4}.
$$
Choose $t_*$ small enough and then $r$ small. The cumulative reductions $d\mapsto d(1-20D_j^{1/4})$ leave $d\ge d_{\rm in}/2$. This choice is consistent since all constants used to fix $\lambda$ were uniform on the indicated compact angular interval and for all sufficiently small $D$.

Keep the same physical $\mathcal W_r$ through all these changes of center. Evaluation at the next center gives the traces in (Z11). The rescaling factors in (Z5) and in the definition of $U,Y$ change by bounded ratios since the modulus $r$ is fixed. Thus (Z13) gives
$$
                   E_{j+1}\le C_4(E_j+C_M r^{M-3}).            \tag{Z21}
$$
The initial error $E_0$ is at most $C_M r^{M-3}$ by Z2 and angular Cauchy estimates on a slightly larger angular patch. The constants $C_2,C_3,C_4$ can be fixed independently of $M$ as explained in Z3. For all these steps (Z21) therefore gives $E_j\le C'_M r^{M-3-C_5}$ for some fixed $C_5$. This is first an induction as long as (Z12) holds. Choosing $M>10+C_5$ and reducing $r$ ensures that the error is small compared with $D_j^2\ge a_0^2 r^6$, so the induction never stops early.

This proves continuation of the actual data $f_i$ along every path (Z4) to $t=t_*$. Indeed one evaluates the continued functions at $w=0$ and undoes the physical normalization. The germs agree along the path by identification in Z5. They glue also as the radius $r$ varies. For each given radius the finite chain of open disks along the whole compact path is valid also for sufficiently close radii, with overlaps and initial germs in the original curved sector. By uniqueness of continuation along a given path, the chains for those nearby radii give the same germs on the common parameter neighborhood. This supplies a holomorphic continuation on an open angular sector of half-width strictly larger than $3\pi/4$ after carrying out the corresponding construction on the lower side. The lower side uses the reflected argument or conjugation of the original components and angular patches. The same data retain their full power expansions on smaller sectors. In fact one may run the argument for arbitrarily high $M$ with the same sector and angular margins and smaller starting radius. The germs are independent of $M$ by the same uniqueness. Inequality (Z21) then gives arbitrary prescribed orders by comparison with the corresponding higher truncations. Scaled derivatives follow on smaller sectors. Reconstruct the two-variable functions as in N5.

Finally, an identically zero $\omega$ is excluded as in Y2. At any other real zero use (Y2) and a sufficiently small fixed angular annulus about it. On this annulus $c_1,\omega'$ are nonzero. The preceding continuation to a strictly larger half-width can be performed on finitely many angular patches covering a circle in the annulus. Use their minimum positive spatial increment and fill the enclosed angular disk by the Cauchy argument of Y3. On the resulting product the hypotheses needed for N and Y3–Y5 are satisfied. The true negative roots are common by the original match, and the angular strip at the initial spatial sector of B3 is available around the whole circle for N6. These results give full analyticity at the edge and prove Theorem Z.

The argument used a margin of order $r^3$ past the prospective common roots in the **characteristic** variables. The positive-wall hypothesis (Z1) provides this margin with the sign of the quartic coefficient included. Merely reaching the tangent disk of (NC1) does not supply it, and the proof has not converted a smooth physical match into (Z1).


# A test using angular Fourier coefficients only on real fluid circles

## W1. Statement without a complex sector hypothesis on the wall

Consider the one-room circular mirror geometry of E with (E7). There is no hidden common fluid. Assume a physical match, so the two actual fields agree on their overlap and determine one physical field on the union of the two own exteriors. Use $W=\sqrt{\rho/b}$ times this field. In the notation $z=t+ix=r e^{i\phi}$ the local union of the fluids has
$$
         -\alpha(r,\theta)<\phi<\alpha(r,\theta),\qquad
         \mu(r)=\min_{\theta\in S^1}\alpha(r,\theta).
$$
Both arms of this union are buried walls. The sector containing $\phi=0$ is used. Smooth inversion at the two arms and (E7) give
$$
        \alpha(r,\theta)=3\pi/4+h_3 r^2-h_4 r^3+O(r^4).
$$

**Theorem W.** Suppose there is a first angularly nonconstant coefficient of the Taylor series of $\alpha(r,\theta)$ in $r$, at any finite order $p$. Suppose also that $\omega=\Im(\bar c\,c')$ has a real zero, with $c$ the physical degree-two coefficient. If for some $a,C>0$, $N\ge0$ the actual field has
$$
 \left|\frac{1}{2\pi}\int_0^{2\pi}
          W(r,\phi,\theta)e^{-in\theta}\,d\theta\right|
       \le C r^{-N} e^{-a |n|}
   \qquad(0<r<r_0,\ |\phi|<\mu(r),\ n\in\mathbb Z),              \tag{W1}
$$
then the wall is jointly real analytic at the entire seam, and the field admits analytic continuation there.

Only complete **real** circles in the glued fluid enter (W1). In particular neither a positive-arm sector wider than (NC1) nor an analytic continuation through either buried wall is a hypothesis. There is no derivative bound in (W1). The fixed exponential rate and at most power loss in the radius are assumptions, and are not established here for arbitrary smooth matches. The proof combines the physical interval where the true fluid extends deeper than the last complete circle with propagation of angular analytic estimates, then applies the growing-margin argument of Z.

Equivalently, in this class a genuine failure of analyticity at the seam requires failure of (W1) for **every** $a,N$ if a match exists. The conditions on the first varying coefficient can be checked in the original graph since the map from the wall graph to the polar argument uses inversion of $r=|u|(1+(H/u)^2)^{1/2}$ and $\arctan(H/u)$. A first varying coefficient of $H$ in degree $j$ gives such a coefficient in degree $j-1$ with a nonzero multiplier. In particular the present theorem leaves open the case of angular variation flat to every order.

## W2. Uniform angular bounds and the initial characteristic sectors

Let $\mathcal S$ denote the real meridian set $0<r<r_0$, $|\phi|<\mu(r)$, identified with the corresponding complex $z$ domain. The minimum need not be smooth. It is Lipschitz with local slope $O(r)$ by the uniform bounds for the smooth $\alpha$. In particular there is a uniform interior cone of length comparable with $r$ from each point of $\mathcal S$ at small radii. One can use a fixed narrow cone towards smaller absolute angles near either limiting side and an ordinary ball away from the sides. This follows also by scaling the annulus to radius one, on which the angular derivative bound for the bounding graphs as functions of scaled radius is $O(r^2)$.

All real transverse derivatives of the field of any fixed order are bounded up to the sides by smoothness of the original physical fields up to their own walls. The two sets of jets at the seam agree since the fields coincide in the common fluid. Thus the real expansion in homogeneous polynomials to any fixed order, with remainders and their differentiated estimates, is uniform on $\mathcal S$ and on the angular circle. This can be seen by local smooth extensions of the two physical fields and Taylor's theorem. In particular there are no logarithms. We show that a fixed angular strip works also for these estimates.

Let $W_n(X)$ denote the coefficients in (W1), here with $X=(t,x)$ the real meridian point. A one-sided finite difference of step $c r e^{-a|n|/2}$ along each of two independent interior cone directions and a bound on two real derivatives show
$$
          |\nabla_X W_n(X)|\le C r^{-N-1} e^{-a|n|/2}.
$$
The interpolating intervals have radii comparable with $r$ and the direction pairs can have determinant bounded below uniformly.

Each degree $j$ Taylor coefficient of $W$ on the circle has Fourier coefficients bounded by $C_j e^{-a|n|/2}$. Indeed for any $m\ge j$ extract that degree along a fixed interior radial line by polynomial interpolation through order $m$ at a fixed finite list of radii comparable with $r$. The coefficient is bounded by
$$
              C_m\left(r^{-N-j} e^{-a|n|}+r^{m+1-j}\right).
$$
Use $r=c e^{-a|n|/(m+1+N)}$ and then $m$ sufficiently large compared with $N+j$. A finite set of such directions recovers the whole homogeneous polynomial by interpolation. Consequently any fixed remainder after subtracting through degree $m$ has its Fourier coefficients bounded both by $C_m r^{m+1}$ and by $C_m r^{-N}e^{-a|n|/2}$. An analogous bound for its gradient costs $r^{-1}$. Taking geometric means and using arbitrarily high $m$ gives full power asymptotics with these first derivatives on a **fixed** smaller angular strip.

Use (A4)–(A5) on the sector $\mathcal S$. It is simply connected, symmetric under conjugation and the path of the two angular arcs and a positive central radius remains available. The proof there applies literally with the just established harmonic bounds, giving holomorphic continuation to $z,w\in\mathcal S$ independently and a fixed angular strip. The power expansions persist. For instance, subtract a solution of (A6) with polynomial characteristic data of the finite Taylor expansion as in B3. The remainder and its first derivatives on the real slice have the above uniform estimates, and the path bound in (A5) at scale $r$ preserves their order for the function after multiplication by $\exp(C(1+|n|)r)$ and a polynomial in $|n|$, absorbed on a smaller fixed angular strip. The polynomial solution can be constructed on a disk with that strip by reducing the spatial radius, since its finitely many coefficients have the same available strip for every order. We obtain (M1) with its power bounds throughout this initial product. This step inferred angular analyticity from (W1) only on complete fluid circles.

## W3. Beyond the last complete circle

Write
$$
 \alpha(r,\theta)=P(r)+a_p(\theta)r^p+O(r^{p+1}),\qquad
 \mu(r)=P(r)+a_{\min}r^p+O(r^{p+1}),\quad
 a_{\min}=\min_\theta a_p(\theta).
$$
Here $P$ is the common polynomial of degree $<p$ including the constant angle. Since $a_p$ is nonconstant, on a fixed open real interval $I$ and for small $r$,
$$
                      \alpha(r,\theta)-\mu(r)>c r^p .
$$
For a small fixed $\lambda>0$ choose
$$
      z_c=r e^{i(\mu(r)-\lambda r^p)},\qquad w_c=\bar z_c .
$$
The same argument will apply at the lower end. For real $\theta\in I$ the physical points at this center are at distance at least $c_1 r^{p+1}$ from the boundary of the glued fluid. Indeed the angular gap in the real meridian plane gives that distance in the plane by the uniform slope bound. In three dimensions angular displacements of size $O(r^{p+1})$ remain in a slightly larger interval with the same strict inequality after first shortening $I$, and radial and meridian displacements of that size change the gap by at most a fixed small multiple of $r^p$ if the displacement constant is small. The local description of the fluid then gives the ball inclusion. One can also obtain the bound directly from the graph defining the wall with transverse derivative bounded below and full gradient bounded above.

It follows that the holomorphic function
$$
                    Y(z,\theta)=W(z,w_c,\theta)
$$
initially given by W2 continues for each real $\theta\in I$ to $|z-z_c|<b_1 r^{p+1}$ with a uniform bound, where $b_1>0$ is independent of small $\lambda,r$. To see this, lift the unweighted physical solution times an extra exponential to a harmonic function. The ball Poisson formula extends it to a complex ball of a fixed fraction of the real radius with a constant times the supremum bound, by expansion of the kernel or since its denominator stays away from zero after scaling. Restrict to the complex meridian with $w=w_c$ and multiply by the analytic radial weight. Agreement with W2 follows by uniqueness on the real meridian slice for each fixed $\theta$. No complex angular neighborhood of the deeper-fluid part has been assumed.

On a fixed angular strip, W2 already supplies $Y$ on $|z-z_c|<b_0\lambda r^{p+1}$ with a uniform bound for some $b_0>0$. This is a disk inside $\mathcal S$ by the slope estimate. We explain how the larger disk for the real angular interval improves the radius on the **whole** circle.

If a holomorphic periodic function is bounded by $B$ on a strip and by $b\le B$ on a fixed open real interval, then it is bounded by $B^{1-\delta} b^\delta$ on a fixed smaller strip, for some $\delta>0$ depending only on the strip and interval. Indeed the maximum principle for the logarithm on a half-disk over a subinterval gives this estimate on a smaller interior disk, by positive harmonic measure of the diameter there. For an explicit lower bound one may instead use a rectangle over a subinterval $(x_0,x_0+L)$ with height $H$, and the harmonic function
$$
 \sin(\pi(x-x_0)/L)\,
       \frac{\sinh(\pi(H-y)/L)}{\sinh(\pi H/L)} .
$$
It is at most one on the base and zero on the other sides, and is positive on an interior closed disk. Then use a finite chain of overlapping disks and the three-circle inequality to reach the smaller closed strip modulo periods. Only fixed sets are used in this argument.

Apply this estimate to every Taylor coefficient of $Y$ in $z-z_c$. The two Cauchy bounds are $C(b_0\lambda r^{p+1})^{-n}$ and $C(b_1r^{p+1})^{-n}$ at degree $n$, decreasing the two constants $b_0,b_1$ by fixed factors for interior estimates. Thus the radius on a smaller fixed angular strip is at least
$$
                     (b_0\lambda)^{1-\delta} b_1^\delta r^{p+1}.
$$
Take $\lambda$ so small that this exceeds $10\lambda r^{p+1}$. We obtain uniform boundedness on the disk of radius $8\lambda r^{p+1}$. The complete expansion of W2 holds on a smaller disk of radius $5\lambda r^{p+1}$. Indeed the difference from the degree-$M$ polynomial has order $O_M(r^{M+1/2})$ on the inner disk from W2 and is uniformly bounded for each $M$ on the larger disk. A three-circle inequality with the fixed ratios of the three radii gives arbitrary prescribed orders on the intermediate disk upon starting with sufficiently large $M$.

It is important here that the second characteristic was kept at $w_c$. We return to the characteristic axis by solving
$$
 \widetilde W(z,w)=Y(z)+W(z_c,w)-Y(z_c)
         -\int_{z_c}^z\int_{w_c}^w L(s,h)\widetilde W(s,h)\,dh\,ds .
                                                                    \tag{W2}
$$
Use the disk just obtained and $w\in\mathcal S$, $|w|<2r$, with paths of length $\le C r$. These paths exist by W2's initial geometry. As in (A6), iteration gives convergence on a fixed smaller angular strip because the lengths in the two variables are bounded by $C r^{p+1},C r$, and the two factorials control all angular derivatives in the iteration. The solution agrees in the original product by uniqueness. It admits a limit at $w=0$ by boundedness, the input limits and the integral formula. This limit is the extended $f(z)$. The same subtraction of a characteristic polynomial solution as in W2 gives full power asymptotics. Here no derivative of a high angular mode has been transferred through a distance of order $r$ using only a strip of order $r^{p+1}$.

These continuations for varying $r$ glue along the angular arcs out from the central sector. For example the endpoint at each radius is obtained by a path in the new disk from $z_c$. The same continuation agrees for nearby radii because the center path is continuous, the new disk overlaps for nearby radii with a common open part of the initial sector, and the endpoint arcs with a smaller fixed margin stay in both disks. We therefore have characteristic data on
$$
               |\arg z|<\mu(|z|)+c_2 |z|^p                     \tag{W3}
$$
for some fixed $c_2>0$, with a fixed angular strip and all power asymptotics on decreasing $c_2$. Use both sides and reconstruct the product by (M1) on paths of length comparable with the radii. This proves a genuine continuation beyond the last complete fluid circles. The use of the deeper physical angular interval was essential.

## W4. From the power margin to a fixed sector

We give details of the use of Z, because the power $p$ and angular variation at that same order must be accounted for. By Y2, $\omega$ is not identically zero. It is real analytic by W2 and has a real zero by hypothesis, so neither $\omega'$ nor the nontrivial degree-two coefficient is identically zero. Choose an angular patch about a real point $\theta_0$ where $\omega'\ne0$ and $c$ is nonzero, arbitrarily near a minimizer of $a_p$. Rotate the components by a fixed phase so that $c_1\ne0$ there. These two nonvanishing properties hold on a sufficiently small complex angular disk.

On this disk the first-phase formal zero graph in either direction is analytic in the angular variable coefficient by coefficient. Indeed after dividing by the quadratic scaling its leading meridian root is simple. The coefficients determined by the formal implicit equations agree on the real line with the Taylor coefficients of the smooth physical wall, which is a common zero wall. In particular all terms of the arm angle of order $<p$ on this disk are the constants in $P$, and $a_p$ has its analytic extension there. Choose $\theta_0$ so that $a_p(\theta_0)-a_{\min}$ is a sufficiently small fraction of $c_2$, and then the disk sufficiently small so the variation of $a_p$ there is arbitrarily small. This latter reduction can be made after the root locations at the central angle have been fixed.

Apply Z3–Z6 with the following changes.

1. The initial geometry is (W3), with $\varphi(r)$ there replaced by $\mu(r)$ and $a_0 r^3$ replaced by $a_0 r^p$ with a sufficiently small fixed fraction $a_0$ of $c_2$. The center has upper argument $\mu(r)+t$ and $D=t+a_0r^p$. At $t=0$ the actual common root at the real arm is inside this margin by the choice of $\theta_0$ and the real angular interval around it. The identities continue in $z$ locally and then in the angular disk by simplicity. The opposite root continues from the exposed arm. For the latter continuation the second characteristic has a fixed interior margin when the first approaches the upper negative arm.
2. At the center of the angle patch the comparison root for the second characteristic on the lower side has argument
$$
              -\mu(r)+t+O(\delta r^p+r^{p+1}+r^2 t)
$$
and modulus divided by $r$ equal to $1+O(\delta r^p+r^{p+1}+r^2t)$, with $\delta$ as small as required by choosing $\theta_0$ near the minimizing set. To see this at $t=0$, evaluate the root first at $z=r e^{i\alpha(r,\theta_0)}$, where the conjugate point is a root through the available orders. The displacement to $r e^{i\mu(r)}$ divided by $r$ is $O(\delta r^p+r^{p+1})$. For increasing $t$ the derivative of the root in $z$ is $i+O(r^2)$ as in Z3. The other root remains in a fixed interior angular region. Consequently the disks of (Z8) lie in the fixed physical $w$ domain of (W3) at scale $r$. The slope of $\mu$ is $O(r)$ locally, which suffices for the radial changes in this check.
3. The variation of the comparison roots in the **complex angular patch** at fixed $z_0$, in the scaled $\eta$ variable, is $O(\delta' r^p)+O_M(r^{p+1})$, with $\delta'$ as small as needed by decreasing the patch. Indeed the first varying coefficient of the normalized root maps has degree $p$ by inversion of the two formal arm parametrizations. Its variation tends to zero with the angular disk radius. This estimate also holds in the angular norm used in Z4 by taking the working radius a fixed small fraction of the holomorphy disk. The same argument applies to both signs since the two walls are reflections. In Z5, the error $O_M(r^4)$ in the small-disk multiplier estimate is therefore replaced by this bound. Divided by $D$ it is as small as needed. More explicitly, before choosing the final angular radius the leading ordinary divisor $(\eta-\eta_\pm)c_1(y)(\pm i)$ has an inverse estimate bounded using just the nonzero value of $c_1$ at the center and a fixed fraction of the angular neighborhood. Thus the permitted size of this perturbation divided by $D$ can be fixed before the variation is made small. The other perturbations are made small subsequently by the choice of $l/D$ and the spatial scale.

3a. We give the strengthened multiplication estimate needed here, since the crude last error in Z5 divided by $D$ would not suffice for arbitrary $p$. On the small disks $\sup_\eta\|P\|_{\mathcal B}\le C D$: the linear multiplier has that bound and the ordinary Taylor errors from step 3, of sizes $O(l+D^2)+O_M(r D+\delta' r^p+r^{p+1})$, do as well. The fixed-domain analytic input estimate at the end of Z4 applies to the polynomial $P$ on larger disks in the two variables and angular patch, giving
$$
   \sup_\eta\|\widehat P-P\|_{\mathcal B}\le C|\varepsilon|l,
            \qquad \sup_\eta\|\widehat P\|_{\mathcal B}\le C D.
$$
Consequently the **bilinear** product estimate of Z4, retaining the divisor norm, gives
$$
 \|\widehat P *_\eta R-P R\|_{\mathcal B}
  \le C\left(\frac{|\varepsilon|l D}{\kappa^2}
                   +|\varepsilon|l\right)\|R\|_{\mathcal B}.
$$
Relative to the quotient weight $D$ in (Z17) the cost is $O(r^2\sqrt D+r^2)$ uniformly, since $l=c_1^*D$ and $\kappa=D^{1/4}$. Thus the ordinary small errors from step 3 after division by $D$ and this product error together permit the Neumann series, regardless of $p$. By (Z12), (Z15) and (Z16) the replacement of $\widehat P$ by $\widehat U$ throughout the trial ball has size $O(D^2)$ in norm before division, so this adds only $O(D)$ in the weighted estimate. The comparison in (Z18) uses the **exact** conjugated identity for the analytic comparison (Z7) and the bounded inverse just obtained. In subsequent root changes use the angular variation in step 3 throughout in place of the original $O_M(r^4)$ in normalized coordinates.

4. The rest of the estimates use $D$ itself. The step (Z13) and the constant in (Z21) have no other lower bound requirement on $D$ except (Z12). The number of steps in (Z20) is now at most $C_2+C_3 p\log(1/r)$ and the sum of $D_j^{1/4}$ has the same geometric bound. Consequently the cost remains a fixed power of $1/r$. Since $D_j^2\ge a_0^2 r^{2p}$, take $M$ sufficiently large compared with $2p$ plus that power. All powers are available on the same smaller initial products by W2–W3. This gives a fixed additional angle on a nonempty angular patch, uniformly at small radii, with full power asymptotics.

In particular $f_i$ on that patch are available for $|\arg z|<3\pi/4+c_3$ for some $c_3>0$. This patch need not contain a stationary point of the leading phase. To pass to the full angular circle use once more the coefficient argument of W3. This time apply it directly to $f_i$ at centers $z_c=r e^{i(3\pi/4-\lambda)}$. The original sector from W2 gives a disk of radius $b_0\lambda r$ on the whole angular strip, and the improved sector gives a disk of radius $b_1 r$ for an open real subinterval of the patch. The same estimate in $\theta$ for the $z$ Taylor coefficients gives extension beyond $3\pi/4$ by a fixed positive angle, with a fixed smaller strip, taking $\lambda$ sufficiently small. Use the lower centers as well. The three-circle interpolation and gluing in W3 retain all power asymptotics. Reconstruction by (M1) now gives (N1) for both characteristics with the necessary expansions.

Apply Y3–Y5, including N2–N6 and M, at any real zero of $\omega$. The common graph identities needed there follow from physical matching, as in Y1. This proves Theorem W. Its opening step uses only the physical two-phase identities and the assumed angular regularity (W1) on complete circles. It does not assign a value of the field in any hidden common fluid.

## W5. Scope of the improvement

The projection of the actual field on complete circles is not known here to satisfy (W1) near their limiting negative angles even when each individual circle is contained in the open real fluid and has an analytic field. The theorem requires a **uniform** exponential rate. It supplies a proof with no complex meridian domain assumed and still needs that angular regularity. It does not turn an analytic collar into a globally closing chamber. The angularly flat nonrotational case and monotone winding without stationary points are not decided by this result.


# The last complete circle and the angular condition of W

Use the assumptions of Theorem W except for (W1). It suffices in that theorem to have numbers $a>0,C>0,N\ge0$ with
$$
  \left|[e^{in\theta}]\,W(r,\mu(r),\theta)\right|
                         \le C r^{-N} e^{-a|n|}                 \tag{W4}
$$
on the **single family at the upper angular limit**. Here the coefficient is the Fourier coefficient with integration against $e^{-in\theta}$ and factor $1/(2\pi)$. Values at contacts with the physical wall are obtained by the smooth trace from the fluid and equal zero. No radial differentiability of $\mu$ is requested. In fact (W4), (W1), and analyticity of the wall germ at the entire seam are equivalent under the other assumptions of W and the physical match.

Indeed (W1) implies (W4) by continuity. The actual solution has size $O(r^2)$ uniformly at the seam by its smooth real expansion. The geometric interpolation of this bound with (W4), with weights $N/(N+2)$ and $2/(N+2)$, respectively, gives the uniform bound
$$
                 C' e^{-a' |n|},\qquad a'=2a/(N+2)
$$
at the upper limit. It holds at the lower limit as well by reflection. In the meridian region $0<r<R$, $|\phi|<\mu(r)$ each Fourier coefficient $W_n$ satisfies
$$
 (-\Delta_{t,x}+V_n)W_n=0,\qquad
                 V_n=\frac{n^2-1/4}{(b+t)^2}-1
$$
by the equation on complete circles and the circular weight. Thus $V_n\ge c n^2$ for all sufficiently large $|n|$. Take $R$ fixed and small. A positive supersolution for these indices is
$$
        P_n=C_1\left(e^{-a'|n|}
                     +e^{-\lambda |n|(R^2-r^2)}\right)
$$
with $\lambda>0$ small, since the Laplacian of the second exponential is that exponential times $4\lambda|n|+4\lambda^2 n^2 r^2$. The first term handles the two side limits and the second handles the outer circle by the elementary uniform bound on the field there. At the vertex $W_n$ tends to zero. The maximum principle applied to each real projection gives $|W_n|\le P_n$ throughout the region. For instance one may take a positive interior maximum of the difference with the supersolution, since the quantities extend continuously to the compact closure. Hence (W1) holds on $r<R/2$ with $N=0$ and a possibly smaller uniform angular rate. The finitely many remaining indices are harmless. Theorem W now gives analyticity.

Conversely, if the positive graph is jointly analytic at the seam, the actual physical match gives absence of all logarithms and hence analytic continuation by A. This analytic field agrees throughout the local glued fluid by interior uniqueness. It has a uniform angular strip at small spatial radii, by compactness, so (W4) follows by shifting the Fourier contour.

This equivalence does not show that the real-fluid Fourier bound is automatic. In particular smoothness gives rapid decay in $|n|$ but does not by itself give (W4).


Use AGENTS.md to verify the above proof for the statement.