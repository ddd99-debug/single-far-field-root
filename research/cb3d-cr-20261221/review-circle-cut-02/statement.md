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

